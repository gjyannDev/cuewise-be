"""Sync the repo's prompts to Langfuse Prompt Management, by hand:

    uv run python -m app.ai.prompts.prompts_sync                 push every servable version Langfuse lacks, labelled staging
    uv run python -m app.ai.prompts.prompts_sync --promote <v>   move production to registry version <v> (after its evals)
    uv run python -m app.ai.prompts.prompts_sync --seed          push, then promote today's routed versions (the U0 baseline)
    uv run python -m app.ai.prompts.prompts_sync --check         report drift, change nothing, exit 1 on any

One Langfuse text prompt per route (`interviews/<task>[/<variant>]`, `profile/profile_extract`); its Langfuse versions are
the registry versions pushed to that route over time, found again by the `registry_version` in their config. Archived
versions are never pushed. `production` moves only with `--promote` or `--seed`: a new version never reaches it unasked.
Output names routes, versions and labels, never prompt text.
"""

import argparse
from collections.abc import Callable, Sequence
from typing import Any, NamedTuple, Protocol

from app.ai.prompts.prompts_registry import (
    PromptEntry,
    PromptRegistry,
    Status,
    prompt_registry,
    text_sha256,
)
from app.ai.tracing.tracing_tracer import Tracer

STAGING, PRODUCTION = "staging", "production"


class RemoteVersion(NamedTuple):
    version: int
    text: str
    labels: tuple[str, ...]
    registry_version: str | None


class Remote(Protocol):
    def versions(self, name: str) -> list[RemoteVersion]: ...

    def create(self, name: str, entry: PromptEntry, text: str, labels: Sequence[str]) -> None: ...

    def add_labels(self, name: str, version: int, labels: Sequence[str]) -> None: ...


class SdkRemote:
    """The Langfuse SDK behind `Remote`. A label lives on one version of a prompt, so adding it moves it."""

    def __init__(self, client: Any):
        self._client = client

    def versions(self, name: str) -> list[RemoteVersion]:
        rows = self._client.api.prompts.list(name=name).data
        meta = next((m for m in rows if m.name == name), None)
        if meta is None:
            return []
        found = []
        for number in sorted(meta.versions):
            prompt = self._client.get_prompt(name, version=number, type="text", cache_ttl_seconds=0)
            config = prompt.config or {}
            found.append(RemoteVersion(number, prompt.prompt, tuple(prompt.labels), config.get("registry_version")))
        return found

    def create(self, name: str, entry: PromptEntry, text: str, labels: Sequence[str]) -> None:
        self._client.create_prompt(
            name=name,
            prompt=text,
            labels=list(labels),
            type="text",
            config={"registry_version": entry.name, "sha256": entry.sha256},
        )

    def add_labels(self, name: str, version: int, labels: Sequence[str]) -> None:
        self._client.update_prompt(name=name, version=version, new_labels=list(labels))


class SyncError(Exception):
    """A refusal (exit 2): the message says what to do."""


def _routes(registry: PromptRegistry) -> list[str]:
    return [registry.langfuse_name(path, variant) for path, variant in registry.routes()]


def _servable(registry: PromptRegistry, name: str) -> list[PromptEntry]:
    """The versions of one route Langfuse may hold: not archived, oldest first so the newest ends up `staging`."""
    entries = [e for e in registry.versions.values() if e.route == name and e.status is not Status.archived]
    return sorted(entries, key=lambda e: (e.date, e.name))


def _remote_of(remote_versions: Sequence[RemoteVersion], version: str) -> RemoteVersion | None:
    return next((rv for rv in remote_versions if rv.registry_version == version), None)


def push(registry: PromptRegistry, remote: Remote) -> list[str]:
    """Create every servable version the route's Langfuse prompt lacks, labelled `staging` (never `production`)."""
    lines = []
    for name in _routes(registry):
        have = remote.versions(name)
        for entry in _servable(registry, name):
            if _remote_of(have, entry.name) is None:
                remote.create(name, entry, registry.text(entry.name), [STAGING])
                lines.append(f"pushed {name}: {entry.name} [{STAGING}]")
                have = remote.versions(name)
    return lines or ["nothing to push: every servable version is already in Langfuse"]


def promote(registry: PromptRegistry, remote: Remote, version: str, *, labels: Sequence[str] = (PRODUCTION,)) -> str:
    """Move `labels` (default production) to the Langfuse version of registry version `version`."""
    entry = registry.versions.get(version)
    if entry is None:
        raise SyncError(f"{version} is not in the registry")
    if entry.status is not Status.live:
        raise SyncError(f"{version} is {entry.status}: only a live version can be promoted to {PRODUCTION}")
    remote_version = _remote_of(remote.versions(entry.route), version)
    if remote_version is None:
        raise SyncError(f"{version} is not in Langfuse yet: run the sync without --promote to push it as {STAGING} first")
    missing = [label for label in labels if label not in remote_version.labels]
    if missing:
        remote.add_labels(entry.route, remote_version.version, missing)
    return f"promoted {entry.route}: {version} (Langfuse v{remote_version.version}) [{', '.join(labels)}]"


def seed(registry: PromptRegistry, remote: Remote) -> list[str]:
    """Push everything, then label each route's routed version: production + staging for a live route, staging for an
    experiment route. The U4 seed: today's live versions become Langfuse's production."""
    lines = push(registry, remote)
    for path, variant in registry.routes():
        version = registry.route(path, variant)
        if registry.is_experiment_route(path):
            entry = registry.entry(version)
            remote_version = _remote_of(remote.versions(entry.route), version)
            if remote_version is not None and STAGING not in remote_version.labels:
                remote.add_labels(entry.route, remote_version.version, [STAGING])
                lines.append(f"labelled {entry.route}: {version} [{STAGING}]")
            continue
        lines.append(promote(registry, remote, version, labels=(PRODUCTION, STAGING)))
    return lines


def check(registry: PromptRegistry, remote: Remote) -> list[str]:
    """One line per routed version that is not in Langfuse or whose text there differs from the repo file. Read-only."""
    drift = []
    for path, variant in registry.routes():
        version = registry.route(path, variant)
        entry = registry.entry(version)
        remote_version = _remote_of(remote.versions(entry.route), version)
        if remote_version is None:
            drift.append(f"{entry.route}: {version} is not in Langfuse")
        elif text_sha256(remote_version.text) != entry.sha256:
            drift.append(f"{entry.route}: {version} differs in Langfuse (v{remote_version.version}) from its repo file")
    return drift


def main(
    argv: Sequence[str] | None = None,
    *,
    tracer: Tracer | None = None,
    registry: PromptRegistry | None = None,
    out: Callable[[str], None] = print,
) -> int:
    parser = argparse.ArgumentParser(prog="prompt_sync", description=(__doc__ or "").split("\n\n")[0])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--seed", action="store_true", help="push everything, then promote the routed versions")
    mode.add_argument("--promote", metavar="VERSION", help="move production to this registry version")
    mode.add_argument("--check", action="store_true", help="report drift and exit 1; change nothing")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exit_:
        return int(exit_.code or 0)

    if tracer is None:
        from app.ai.ai_config import ai_settings
        from app.ai.tracing.tracing_tracer import build_tracer
        from app.core.config import settings

        tracer = build_tracer(ai_settings, environment=settings.app_env)
    if not tracer.enabled:
        out("Langfuse tracing is off: set LANGFUSE_PUBLIC_KEY and LANGFUSE_SECRET_KEY (the sync talks to Langfuse).")
        return 2
    registry = registry or prompt_registry()
    problems = registry.validate()
    if problems:
        out("The registry is inconsistent; fix it first:\n" + "\n".join(problems))
        return 2
    remote = SdkRemote(tracer.sdk_client)
    try:
        if args.check:
            drift = check(registry, remote)
            out("\n".join(drift) if drift else "no drift: every routed version matches its repo file")
            return 1 if drift else 0
        if args.promote:
            out(promote(registry, remote, args.promote))
        elif args.seed:
            out("\n".join(seed(registry, remote)))
        else:
            out("\n".join(push(registry, remote)))
    except SyncError as exc:
        out(str(exc))
        return 2
    except Exception as exc:  # noqa: BLE001  an SDK or network failure is a refusal (2), never "drift" (--check's 1)
        out(f"Langfuse request failed ({type(exc).__name__}); the sync stopped. Check the keys and the network, then run it again.")
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

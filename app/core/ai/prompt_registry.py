"""The prompt registry: `app/prompts/prompt_registry.json` describes every prompt file and which version each route sends.

Data only. The `.md` files hold the prompt text; the JSON holds, per version, its file, sha256, date, note, declared
variables, status and route, and, per route (the Langfuse prompt name, `<feature>/<task>[/<variant>]`), the version it
sends. Nothing here renders a prompt or talks to Langfuse.

Adding a version (never edit a shipped .md in place: stored replies, logs and traces name the version):
1. Copy the current file to `<name>_v<N+1>.md` and change the copy.
2. Add its entry (sha256 of the LF text, sorted `{{variables}}`, status, route) and point the route at it.
`validate()` (guard tests and the startup check) names every disagreement between files, entries and routes.
"""

import hashlib
import json
import re
from collections import defaultdict
from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from functools import cache
from pathlib import Path

PROMPTS_DIR = Path(__file__).resolve().parents[2] / "prompts"
REGISTRY_FILE = "prompt_registry.json"
_PLACEHOLDER = re.compile(r"\{\{(\w+)\}\}")


class Status(StrEnum):
    # A request can send it today.
    live = "live"
    # Only the eval runner sends it, as a baseline to compare against.
    experiment = "experiment"
    # Never routed or pushed; kept so stored replies stay explained and old eval runs can be repeated (`--prompt`).
    archived = "archived"


@dataclass(frozen=True)
class PromptEntry:
    name: str
    file: str
    sha256: str
    date: str
    note: str
    variables: tuple[str, ...]
    status: Status
    route: str


def text_sha256(text: str) -> str:
    """The hash the registry stores: of the LF text, so a CRLF checkout hashes the same."""
    return hashlib.sha256(text.replace("\r\n", "\n").encode("utf-8")).hexdigest()


def placeholders(text: str) -> tuple[str, ...]:
    return tuple(sorted(set(_PLACEHOLDER.findall(text))))


@cache
def _read(path: Path) -> str:
    # Universal newlines: a CRLF checkout reads as LF, which is what the model receives.
    return path.read_text(encoding="utf-8")


@dataclass(frozen=True)
class PromptRegistry:
    folder: Path
    versions: Mapping[str, PromptEntry]
    _routes: Mapping[str, str | Mapping[str, str]]
    experiment_routes: frozenset[str]

    def entry(self, name: str) -> PromptEntry:
        return self.versions[name]

    def text(self, name: str) -> str:
        return _read(self.folder / self.versions[name].file)

    def route(self, path: str, variant: str | None = None) -> str:
        """The version `path` (and, for a variant route, `variant`) sends. KeyError for an unknown route."""
        target = self._routes[path]
        if isinstance(target, str):
            if variant is not None:
                raise KeyError(f"{path} has no variants")
            return target
        return target[str(variant)]

    def routes(self) -> list[tuple[str, str | None]]:
        """Every (path, variant) pair, variant None for a single route."""
        return [
            (path, None) if isinstance(target, str) else (path, variant)
            for path, target in self._routes.items()
            for variant in ([None] if isinstance(target, str) else target)
        ]

    def is_experiment_route(self, path: str) -> bool:
        return path in self.experiment_routes

    @staticmethod
    def langfuse_name(path: str, variant: str | None = None) -> str:
        return f"{path}/{variant}" if variant else path

    def validate(self) -> list[str]:
        """Every problem, each naming the version or route: files, hashes, variables, routes."""
        problems: list[str] = []
        for entry in self.versions.values():
            path = self.folder / entry.file
            if not path.is_file():
                problems.append(f"{entry.name}: {entry.file} is missing")
                continue
            text = path.read_text(encoding="utf-8")
            if text_sha256(text) != entry.sha256:
                problems.append(f"{entry.name}: {entry.file} does not match its sha256 (edited in place?)")
            found = set(placeholders(text))
            problems += [f"{entry.name}: declares {{{{{v}}}}} but {entry.file} lacks it" for v in sorted(set(entry.variables) - found)]
            problems += [f"{entry.name}: {entry.file} uses {{{{{v}}}}} but it is not declared" for v in sorted(found - set(entry.variables))]
        listed = {entry.file for entry in self.versions.values()}
        problems += [f"{p.name} has no registry entry" for p in sorted(self.folder.glob("*.md")) if p.name not in listed]

        names = {self.langfuse_name(path, variant) for path, variant in self.routes()}
        for path, variant in self.routes():
            name, version = self.langfuse_name(path, variant), self.route(path, variant)
            entry = self.versions.get(version)
            if entry is None:
                problems.append(f"{name} routes to {version}, which is not in the registry")
            elif entry.status is Status.archived or (entry.status is Status.experiment and not self.is_experiment_route(path)):
                problems.append(f"{name} routes to {version}, which is {entry.status}")
            elif entry.route != name:
                problems.append(f"{name} routes to {version}, whose route is {entry.route}")

        servable: dict[str, list[PromptEntry]] = defaultdict(list)
        for entry in self.versions.values():
            if entry.route not in names:
                problems.append(f"{entry.name}: route {entry.route} is not in routes")
            elif entry.status is not Status.archived:
                servable[entry.route].append(entry)
        for route, entries in servable.items():
            if len({e.variables for e in entries}) > 1:
                problems.append(f"{route}: versions declare different variables ({', '.join(sorted(e.name for e in entries))})")
        return problems


def load_registry(folder: Path = PROMPTS_DIR) -> PromptRegistry:
    data = json.loads((folder / REGISTRY_FILE).read_text(encoding="utf-8"))
    versions = {
        name: PromptEntry(
            name=name,
            file=v["file"],
            sha256=v["sha256"],
            date=v["date"],
            note=v["note"],
            variables=tuple(v["variables"]),
            status=Status(v["status"]),
            route=v["route"],
        )
        for name, v in data["versions"].items()
    }
    return PromptRegistry(folder, versions, data["routes"], frozenset(data.get("experiment_routes", ())))


@cache
def prompt_registry() -> PromptRegistry:
    """The app's registry, loaded once per process."""
    return load_registry(PROMPTS_DIR)

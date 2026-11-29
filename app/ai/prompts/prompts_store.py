"""Which text each route sends: Langfuse's, when it matches a registry version of that route, else the repo file (U4).

`resolve()` is memory-only, so a request (and the async stream path, which builds its context on the event loop) never
waits on Langfuse. A daemon thread calls `refresh()` at start-up and then every TTL; it fetches each route's label from
Langfuse and keeps, per route, the last text that matched. Langfuse text is untrusted until its sha256 equals a registry
entry of the *same route*: a route's reply format and inputs are fixed in code, so only that route's versions fit.

Fallback order, everywhere: this route's last good Langfuse text, else the repo file of its routed version.
Logs name the route, label and Langfuse version, never any text.
"""

import threading
from dataclasses import dataclass
from functools import cache
from typing import Any, Literal

from app.ai.ai_config import AiSettings
from app.ai.prompts.prompts_registry import (
    PromptRegistry,
    Status,
    prompt_registry,
    text_sha256,
)
from app.ai.tracing.tracing_tracer import Tracer
from app.core.logging import get_logger

logger = get_logger("app.llm")

type PromptSource = Literal["repo", "staging", "production"]
type Origin = Literal["repo", "langfuse"]


@dataclass(frozen=True)
class ResolvedPrompt:
    version: str  # the registry version name (what the DB rows, logs and trace metadata record)
    text: str
    source: Origin
    link: Any | None  # the Langfuse prompt client, for the generation's prompt link; None for repo text


class PromptStore:
    def __init__(
        self,
        registry: PromptRegistry,
        tracer: Tracer,
        *,
        source: PromptSource,
        ttl_seconds: float,
        timeout_seconds: float,
    ):
        self._registry = registry
        self._tracer = tracer
        self._source = source
        self._ttl = ttl_seconds
        self._timeout = timeout_seconds
        self._last_good: dict[tuple[str, str | None], ResolvedPrompt] = {}
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None

    @property
    def registry(self) -> PromptRegistry:
        return self._registry

    def resolve(self, path: str, variant: str | None = None) -> ResolvedPrompt:
        """The route's last good Langfuse text, else its routed repo version. Never does network I/O."""
        good = self._last_good.get((path, variant))
        if good is not None:
            return good
        version = self._registry.route(path, variant)
        return ResolvedPrompt(version, self._registry.text(version), "repo", None)

    def pinned(self, version: str) -> ResolvedPrompt:
        """Exactly this registry version's repo file (an eval's `--prompt`, or a test), never Langfuse's."""
        return ResolvedPrompt(version, self._registry.text(version), "repo", None)

    def refresh(self) -> None:
        """Fetch every served route's label once. A failure or an unmatched text leaves that route's last good as it was."""
        if self._source == "repo" or not self._tracer.enabled:
            return
        for path, variant in self._registry.routes():
            if self._registry.is_experiment_route(path):
                continue  # only the eval runner sends it, and that reads the repo
            self._refresh_route(path, variant)

    def _refresh_route(self, path: str, variant: str | None) -> None:
        name = self._registry.langfuse_name(path, variant)
        prompt = self._tracer.get_prompt(
            name, self._source, cache_ttl_seconds=0, timeout_seconds=self._timeout
        )
        if prompt is None:
            logger.warning("prompt_refresh_failed", route=name, label=self._source)
            return
        digest = text_sha256(prompt.prompt)
        match = next(
            (
                entry
                for entry in self._registry.versions.values()
                if entry.route == name and entry.status is not Status.archived and entry.sha256 == digest
            ),
            None,
        )
        if match is None:
            logger.warning(
                "prompt_unmatched", route=name, label=self._source, langfuse_version=getattr(prompt, "version", None)
            )
            return
        self._last_good[(path, variant)] = ResolvedPrompt(match.name, self._registry.text(match.name), "langfuse", prompt)

    def start(self) -> None:
        """Refresh now and every TTL in a daemon thread; returns at once. Does nothing in repo mode or with tracing off."""
        if self._source == "repo" or not self._tracer.enabled or self._thread is not None:
            return
        self._thread = threading.Thread(target=self._loop, name="prompt-refresh", daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=self._timeout + 1)

    def _loop(self) -> None:
        while not self._stop.is_set():
            try:
                self.refresh()
            except Exception as exc:  # noqa: BLE001  the refresh thread must outlive any one failure
                logger.warning("prompt_refresh_failed", error=type(exc).__name__)
            self._stop.wait(self._ttl)


def build_prompt_store(settings: AiSettings, tracer: Tracer, registry: PromptRegistry) -> PromptStore:
    return PromptStore(
        registry,
        tracer,
        source=settings.prompts.source,
        ttl_seconds=settings.prompts.cache_ttl_seconds,
        timeout_seconds=settings.prompts.fetch_timeout_seconds,
    )


@cache
def repo_prompt_store() -> PromptStore:
    """A store that only ever sends the repo files: the default for strategies built without the app's store (tests,
    evals) and for requests when the app's lifespan didn't run. Stateless, so one is shared."""
    return PromptStore(prompt_registry(), Tracer(None), source="repo", ttl_seconds=60, timeout_seconds=2)

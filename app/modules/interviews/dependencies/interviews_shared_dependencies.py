import time
from collections.abc import Callable
from datetime import UTC, datetime

from fastapi import Request

# Shared with every feature; re-exported so the interviews imports and test overrides stay the same objects.
from app.ai.ai_dependencies import (  # noqa: F401
    get_synthesizer,
    get_tracer,
    get_transcriber,
)
from app.ai.embeddings.embeddings_contract import Embedder
from app.ai.prompts.prompts_context import ContextManager

from ..ai.context.interviews_context import CONTEXT_MANAGER


def get_embedder(request: Request) -> Embedder | None:
    """Built once at startup (app lifespan); None without the Google key or when the lifespan didn't run."""
    return getattr(request.app.state, "embedder", None)


def get_clock() -> Callable[[], float]:
    """Monotonic clock for the per-turn LLM time budget; tests swap in a fake one."""
    return time.monotonic


def _utc_now() -> datetime:
    return datetime.now(UTC)


def get_now() -> Callable[[], datetime]:
    """Wall-clock time for stored timestamps (the feedback claim and its stale takeover); tests swap in a fake one."""
    return _utc_now


def get_context_manager(request: Request) -> ContextManager:
    """Decides what each LLM call sends: the one the app's lifespan built on its prompt store (so Langfuse's text can be
    served); the repo-only default when the lifespan didn't run. Tests swap in one with a tiny limit."""
    return getattr(request.app.state, "context_manager", None) or CONTEXT_MANAGER

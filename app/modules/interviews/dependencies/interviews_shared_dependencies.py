import time
from collections.abc import Callable
from datetime import UTC, datetime
from typing import Annotated

from fastapi import Depends, Request

# Shared with every feature; re-exported so the interviews imports and test overrides stay the same objects.
from app.ai.ai_dependencies import (  # noqa: F401
    get_agent_dispatcher,
    get_room_token_issuer,
    get_synthesizer,
    get_tracer,
    get_transcriber,
)
from app.ai.embeddings.embeddings_contract import Embedder
from app.ai.prompts.prompts_context import ContextManager
from app.core.errors import RateLimitedError
from app.core.rate_limit import RateLimiter
from app.modules.auth.constants.auth_constants import Permission
from app.modules.auth.dependencies.auth_dependencies import require_permissions
from app.modules.auth.models.auth_model import User

from ..ai.context.interviews_context import CONTEXT_MANAGER


def per_user_limit(get_limiter: Callable[[], RateLimiter], message: str) -> Callable[..., None]:
    """A route dependency that charges the signed-in user one hit on `get_limiter()`'s limiter, checked before anything
    that costs money; over the limit it is a 429 with Retry-After."""

    def dependency(
        user: Annotated[User, require_permissions(Permission.interviews_answer)],
        limiter: Annotated[RateLimiter, Depends(get_limiter)],
    ) -> None:
        retry_after = limiter.hit(str(user.id))
        if retry_after is not None:
            raise RateLimitedError(message, headers={"Retry-After": str(retry_after)})

    return dependency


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

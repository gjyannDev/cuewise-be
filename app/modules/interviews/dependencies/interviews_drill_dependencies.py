from collections.abc import Callable
from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.ai.ai_config import ai_settings
from app.ai.ai_dependencies import get_chat_model
from app.ai.llm.llm_chat import ChatModel
from app.ai.prompts.prompts_context import ContextManager
from app.ai.tracing.tracing_tracer import Tracer
from app.core.errors import RateLimitedError
from app.core.rate_limit import RateLimiter
from app.db.session import get_db
from app.modules.auth.constants.auth_constants import Permission
from app.modules.auth.dependencies.auth_dependencies import require_permissions
from app.modules.auth.models.auth_model import User
from app.modules.interviews.constants.interviews_config import feedback_settings

from ..constants.interviews_constants import DRILL_ATTEMPTS_PER_MINUTE
from ..controllers.interviews_drill_controller import DrillController
from ..dependencies.interviews_shared_dependencies import (
    get_clock,
    get_context_manager,
    get_tracer,
)
from ..dependencies.interviews_start_dependencies import get_retrieval_service
from ..repositories.interviews_repository import InterviewsRepository
from ..services.interviews_drill_service import DrillService
from ..services.interviews_retrieval_service import RetrievalService

# One per process: every request shares the counts (see core/rate_limit.py for the multi-instance caveat).
DRILL_ATTEMPT_LIMITER = RateLimiter(limit=DRILL_ATTEMPTS_PER_MINUTE, window_seconds=60)


def get_drill_attempt_limiter() -> RateLimiter:
    """Tests swap in a fresh limiter so counts never leak between them."""
    return DRILL_ATTEMPT_LIMITER


def limit_drill_attempt(
    user: Annotated[User, require_permissions(Permission.interviews_answer)],
    limiter: Annotated[RateLimiter, Depends(get_drill_attempt_limiter)],
) -> None:
    """Per-user cap on drill attempts (each one is a paid marking call), checked before anything is stored or called."""
    retry_after = limiter.hit(str(user.id))
    if retry_after is not None:
        raise RateLimitedError(
            "Too many drill attempts. Wait a moment and try again.",
            headers={"Retry-After": str(retry_after)},
        )


def get_drill_service(
    db: Annotated[Session, Depends(get_db)],
    chat_model: Annotated[ChatModel, Depends(get_chat_model)],
    clock: Annotated[Callable[[], float], Depends(get_clock)],
    context: Annotated[ContextManager, Depends(get_context_manager)],
    tracer: Annotated[Tracer, Depends(get_tracer)],
    retrieval: Annotated[RetrievalService, Depends(get_retrieval_service)],
) -> DrillService:
    return DrillService(
        InterviewsRepository(db),
        chat_model,
        ai_settings.llm.max_tokens,
        llm_budget_seconds=ai_settings.llm.total_budget_seconds,
        clock=clock,
        context=context,
        tracer=tracer,
        retrieval=retrieval,
        mark_max_tokens=feedback_settings.score_max_tokens,
    )


def get_drill_controller(
    service: Annotated[DrillService, Depends(get_drill_service)],
) -> DrillController:
    return DrillController(service)


DrillControllerDep = Annotated[DrillController, Depends(get_drill_controller)]

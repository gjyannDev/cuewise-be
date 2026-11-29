import random
from collections.abc import Callable
from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.ai.ai_config import ai_settings
from app.ai.ai_dependencies import get_chat_model
from app.ai.llm.llm_chat import ChatModel
from app.ai.prompts.prompts_context import ContextManager
from app.ai.tracing.tracing_tracer import Tracer
from app.db.session import get_db
from app.modules.profile.dependencies.profile_dependencies import get_profile_service
from app.modules.profile.services.profile_service import ProfileService

from ..controllers.interviews_answer_controller import AnswerController
from ..dependencies.interviews_shared_dependencies import (
    get_clock,
    get_context_manager,
    get_tracer,
)
from ..repositories.interviews_repository import InterviewsRepository
from ..services.interviews_answer_service import AnswerService


def get_answer_service(
    db: Annotated[Session, Depends(get_db)],
    chat_model: Annotated[ChatModel, Depends(get_chat_model)],
    clock: Annotated[Callable[[], float], Depends(get_clock)],
    context: Annotated[ContextManager, Depends(get_context_manager)],
    tracer: Annotated[Tracer, Depends(get_tracer)],
    profiles: Annotated[ProfileService, Depends(get_profile_service)],
) -> AnswerService:
    return AnswerService(
        InterviewsRepository(db),
        random.Random(),
        chat_model,
        ai_settings.llm.max_tokens,
        llm_budget_seconds=ai_settings.llm.total_budget_seconds,
        clock=clock,
        context=context,
        tracer=tracer,
        profiles=profiles,
    )


def get_answer_controller(service: Annotated[AnswerService, Depends(get_answer_service)]) -> AnswerController:
    return AnswerController(service)


AnswerControllerDep = Annotated[AnswerController, Depends(get_answer_controller)]

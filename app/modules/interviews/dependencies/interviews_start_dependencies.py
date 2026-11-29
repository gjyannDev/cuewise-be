from collections.abc import Callable
from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.ai.ai_config import ai_settings
from app.ai.ai_dependencies import get_chat_model
from app.ai.embeddings.embeddings_contract import Embedder
from app.ai.llm.llm_chat import ChatModel
from app.ai.prompts.prompts_context import ContextManager
from app.ai.tracing.tracing_tracer import Tracer
from app.db.session import get_db
from app.modules.profile.dependencies.profile_dependencies import get_profile_service
from app.modules.profile.services.profile_service import ProfileService

from ..controllers.interviews_controller import InterviewsController
from ..dependencies.interviews_shared_dependencies import (
    get_clock,
    get_context_manager,
    get_embedder,
    get_tracer,
)
from ..repositories.interviews_knowledge_repository import KnowledgeRepository
from ..repositories.interviews_repository import InterviewsRepository
from ..services.interviews_retrieval_service import RetrievalService
from ..services.interviews_service import InterviewsService


def get_retrieval_service(
    db: Annotated[Session, Depends(get_db)],
    embedder: Annotated[Embedder | None, Depends(get_embedder)],
    clock: Annotated[Callable[[], float], Depends(get_clock)],
    tracer: Annotated[Tracer, Depends(get_tracer)],
) -> RetrievalService:
    return RetrievalService(KnowledgeRepository(db), embedder, tracer=tracer, clock=clock)


def get_interviews_service(
    db: Annotated[Session, Depends(get_db)],
    chat_model: Annotated[ChatModel, Depends(get_chat_model)],
    clock: Annotated[Callable[[], float], Depends(get_clock)],
    context: Annotated[ContextManager, Depends(get_context_manager)],
    tracer: Annotated[Tracer, Depends(get_tracer)],
    retrieval: Annotated[RetrievalService, Depends(get_retrieval_service)],
    profiles: Annotated[ProfileService, Depends(get_profile_service)],
) -> InterviewsService:
    return InterviewsService(
        InterviewsRepository(db),
        chat_model,
        ai_settings.llm.max_tokens,
        llm_budget_seconds=ai_settings.llm.total_budget_seconds,
        clock=clock,
        context=context,
        tracer=tracer,
        retrieval=retrieval,
        profiles=profiles,
    )


def get_interviews_controller(
    service: Annotated[InterviewsService, Depends(get_interviews_service)],
) -> InterviewsController:
    return InterviewsController(service)


InterviewsControllerDep = Annotated[InterviewsController, Depends(get_interviews_controller)]

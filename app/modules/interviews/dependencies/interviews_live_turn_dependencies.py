"""Builds the live turn service for the agent worker, with no FastAPI request around it.

What `get_answer_service` and its `Depends` chain do per request, the returned `open_unit` does per call or turn: a
session of its own, the repositories, the services. The agent never imports a repository: it imports this builder.
The model, tracer, context manager and prompt store are built once per worker and passed in.
"""

import random
from collections.abc import Callable

from sqlalchemy.orm import Session

from app.ai.ai_config import ai_settings
from app.ai.llm.llm_chat import ChatModel
from app.ai.prompts.prompts_context import ContextManager
from app.ai.prompts.prompts_store import PromptStore
from app.ai.tracing.tracing_tracer import Tracer
from app.db.session import SessionLocal
from app.modules.auth.dependencies.auth_dependencies import (
    get_service as get_auth_service,
)
from app.modules.interviews.constants.interviews_config import feedback_settings
from app.modules.profile.dependencies.profile_dependencies import (
    get_profile_clock,
    get_profile_now,
    get_profile_service,
)

from ..repositories.interviews_repository import InterviewsRepository
from ..services.interviews_answer_service import AnswerService
from ..services.interviews_drill_service import DrillService
from ..services.interviews_live_turn_service import LiveTurnService, LiveUnit


def build_live_turn_service(
    *,
    chat_model: ChatModel,
    tracer: Tracer,
    context: ContextManager,
    prompt_store: PromptStore,
    session_factory: Callable[[], Session] = SessionLocal,
) -> LiveTurnService:
    def open_unit() -> LiveUnit:
        db = session_factory()
        try:
            repo = InterviewsRepository(db)
            profiles = get_profile_service(
                db, chat_model, get_profile_clock(), get_profile_now(), prompt_store
            )
            answers = AnswerService(
                repo,
                random.Random(),
                chat_model,
                ai_settings.llm.max_tokens,
                llm_budget_seconds=ai_settings.llm.total_budget_seconds,
                context=context,
                tracer=tracer,
                profiles=profiles,
            )
            # Drills only call `attempt` and `next` here, so no retrieval is wired (only `start` uses it).
            drills = DrillService(
                repo,
                chat_model,
                ai_settings.llm.max_tokens,
                llm_budget_seconds=ai_settings.llm.total_budget_seconds,
                context=context,
                tracer=tracer,
                mark_max_tokens=feedback_settings.score_max_tokens,
            )
            return LiveUnit(repo, get_auth_service(db), answers, drills, db.close)
        except BaseException:
            db.close()
            raise

    return LiveTurnService(open_unit, random.Random())

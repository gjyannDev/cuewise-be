from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.ai.realtime.realtime_contract import AgentDispatcher, RoomTokenIssuer
from app.ai.realtime.realtime_limits import LIVE_TOKEN_LIMITER
from app.core.rate_limit import RateLimiter
from app.db.session import get_db

from ..controllers.interviews_live_controller import LiveController
from ..dependencies.interviews_shared_dependencies import (
    get_agent_dispatcher,
    get_room_token_issuer,
    per_user_limit,
)
from ..repositories.interviews_repository import InterviewsRepository
from ..services.interviews_live_service import LiveService


def get_live_token_limiter() -> RateLimiter:
    """Tests swap in a fresh limiter so counts never leak between them."""
    return LIVE_TOKEN_LIMITER


limit_live_tokens = per_user_limit(get_live_token_limiter, "Too many requests. Wait a moment and try again.")


def get_live_service(
    db: Annotated[Session, Depends(get_db)],
    issuer: Annotated[RoomTokenIssuer | None, Depends(get_room_token_issuer)],
    dispatcher: Annotated[AgentDispatcher | None, Depends(get_agent_dispatcher)],
) -> LiveService:
    return LiveService(InterviewsRepository(db), issuer, dispatcher)


def get_live_controller(service: Annotated[LiveService, Depends(get_live_service)]) -> LiveController:
    return LiveController(service)


LiveControllerDep = Annotated[LiveController, Depends(get_live_controller)]

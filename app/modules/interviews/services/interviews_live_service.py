"""The live voice adapter: the only interview code that hands out access to a LiveKit room. Nothing is stored.

Only the interview rules live here (ownership, in progress); the token itself is the issuer's, in `app/ai/realtime/`.
"""

import uuid

from app.ai.realtime.realtime_contract import (
    AgentDispatcher,
    AgentDispatchError,
    RoomAccess,
    RoomTokenError,
    RoomTokenIssuer,
)
from app.core.errors import LiveVoiceUnavailableError, SessionNotInProgressError
from app.core.logging import bind_log_context, get_logger
from app.modules.auth.models.auth_model import User

from ..constants.interviews_constants import SessionStatus
from ..repositories.interviews_repository import InterviewsRepository
from ..utils.interviews_session_utils import owned_session, refuse_drill

logger = get_logger("app.realtime")

_UNAVAILABLE = "Live voice isn't available right now"


class LiveService:
    def __init__(
        self,
        repo: InterviewsRepository,
        issuer: RoomTokenIssuer | None,
        dispatcher: AgentDispatcher | None,
    ):
        self.repo = repo
        # None = LiveKit is not configured: the route answers 503.
        self.issuer = issuer
        self.dispatcher = dispatcher

    def issue_token(self, user: User, session_id: uuid.UUID) -> RoomAccess:
        """A token that lets the owner of an interview in progress join that interview's room, and no other. Sync DB
        read (the route runs it in the threadpool); the read ends before the token is signed. Never logs the token."""
        bind_log_context(session=str(session_id))
        if self.issuer is None or self.dispatcher is None:
            raise LiveVoiceUnavailableError(_UNAVAILABLE)
        session = owned_session(self.repo, user, session_id)
        refuse_drill(session)
        if session.status != SessionStatus.in_progress:
            raise SessionNotInProgressError("This interview is not in progress")
        room, identity = str(session.id), str(user.id)
        self.repo.release()
        # A token's own dispatch only fires when the room is created, so a rejoin would get no agent: dispatch on
        # every join, before the token, so a failed dispatch never hands out a token for a room with no agent.
        try:
            self.dispatcher.dispatch(room)
        except AgentDispatchError as exc:
            raise LiveVoiceUnavailableError(_UNAVAILABLE) from exc
        logger.info("agent_dispatched")
        try:
            access = self.issuer.issue(room, identity)
        except RoomTokenError as exc:
            raise LiveVoiceUnavailableError(_UNAVAILABLE) from exc
        logger.info("live_token_issued", expires_at=access.expires_at.isoformat())
        return access

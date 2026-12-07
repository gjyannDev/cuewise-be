"""The live voice adapter, HTTP side: request -> LiveService, domain result -> response."""

import uuid

from fastapi import Response

from app.modules.auth.models.auth_model import User

from ..schemas.interviews_schema import LiveTokenOut
from ..services.interviews_live_service import LiveService


class LiveController:
    def __init__(self, service: LiveService):
        self.service = service

    def issue_token(self, user: User, session_id: uuid.UUID, response: Response) -> LiveTokenOut:
        """`private, no-store`: the body is a credential, so no cache may keep it."""
        access = self.service.issue_token(user, session_id)
        response.headers["Cache-Control"] = "private, no-store"
        return LiveTokenOut(url=access.url, token=access.token, room=access.room, expires_at=access.expires_at)

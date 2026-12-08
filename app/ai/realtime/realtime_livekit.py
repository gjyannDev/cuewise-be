"""LiveKit room tokens, signed locally (no network call). The grant is the least a candidate needs: join one room,
send the microphone, hear audio. Defaults that would give more (data publishing, a 6 hour life) are set explicitly."""

import asyncio
from collections.abc import Callable
from datetime import UTC, datetime, timedelta

from livekit.api import AccessToken, LiveKitAPI, VideoGrants
from livekit.protocol.agent_dispatch import CreateAgentDispatchRequest

from app.core.logging import get_logger

from .realtime_contract import AgentDispatchError, RoomAccess, RoomTokenError
from .realtime_limits import DISPATCH_TIMEOUT_SECONDS

logger = get_logger("app.realtime")


class LiveKitTokenIssuer:
    def __init__(self, *, url: str, api_key: str, api_secret: str, ttl: timedelta) -> None:
        self.url = url
        self._api_key = api_key
        self._api_secret = api_secret
        self.ttl = ttl

    def issue(self, room: str, identity: str) -> RoomAccess:
        # Before signing, truncated to whole seconds: the library stamps `exp` from its own, later clock reading.
        expires_at = (datetime.now(UTC) + self.ttl).replace(microsecond=0)
        try:
            token = (
                AccessToken(self._api_key, self._api_secret)
                .with_identity(identity)
                .with_ttl(self.ttl)
                .with_grants(
                    VideoGrants(
                        room_join=True,
                        room=room,
                        can_publish=True,
                        can_publish_sources=["microphone"],
                        can_subscribe=True,
                        can_publish_data=False,
                    )
                )
                .to_jwt()
            )
        except Exception as exc:
            logger.error("room_token_failed", error=type(exc).__name__)
            raise RoomTokenError("The room token could not be built") from exc
        return RoomAccess(url=self.url, token=token, room=room, expires_at=expires_at)


class LiveKitAgentDispatcher:
    """Asks LiveKit to send the named agent into a room (explicit dispatch). A token's own dispatch only fires when
    the room is first created, so a rejoin would get no agent; this call is made on every join instead."""

    def __init__(
        self,
        *,
        url: str,
        api_key: str,
        api_secret: str,
        agent_name: str,
        timeout_seconds: float = DISPATCH_TIMEOUT_SECONDS,
        client_factory: Callable[..., LiveKitAPI] = LiveKitAPI,
    ) -> None:
        self._url = url
        self._api_key = api_key
        self._api_secret = api_secret
        self.agent_name = agent_name
        self._timeout = timeout_seconds
        self._client_factory = client_factory

    def dispatch(self, room: str) -> None:
        try:
            # The caller is a worker thread with no running loop, so a fresh loop per call is safe.
            asyncio.run(asyncio.wait_for(self._create(room), self._timeout))
        except Exception as exc:
            logger.error("agent_dispatch_failed", error=type(exc).__name__)
            raise AgentDispatchError("The agent could not be dispatched") from exc

    async def _create(self, room: str) -> None:
        async with self._client_factory(url=self._url, api_key=self._api_key, api_secret=self._api_secret) as api:
            await api.agent_dispatch.create_dispatch(CreateAgentDispatchRequest(agent_name=self.agent_name, room=room))

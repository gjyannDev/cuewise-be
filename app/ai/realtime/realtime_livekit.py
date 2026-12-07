"""LiveKit room tokens, signed locally (no network call). The grant is the least a candidate needs: join one room,
send the microphone, hear audio. Defaults that would give more (data publishing, a 6 hour life) are set explicitly."""

from datetime import UTC, datetime, timedelta

from livekit.api import AccessToken, VideoGrants
from livekit.protocol.agent_dispatch import RoomAgentDispatch
from livekit.protocol.room import RoomConfiguration

from app.core.logging import get_logger

from .realtime_contract import RoomAccess, RoomTokenError

logger = get_logger("app.realtime")


class LiveKitTokenIssuer:
    def __init__(self, *, url: str, api_key: str, api_secret: str, agent_name: str, ttl: timedelta) -> None:
        self.url = url
        self._api_key = api_key
        self._api_secret = api_secret
        self.agent_name = agent_name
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
                .with_room_config(RoomConfiguration(agents=[RoomAgentDispatch(agent_name=self.agent_name)]))
                .to_jwt()
            )
        except Exception as exc:
            logger.error("room_token_failed", error=type(exc).__name__)
            raise RoomTokenError("The room token could not be built") from exc
        return RoomAccess(url=self.url, token=token, room=room, expires_at=expires_at)

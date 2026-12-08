from datetime import timedelta

from app.ai.ai_config import AiSettings
from app.ai.realtime.realtime_livekit import LiveKitAgentDispatcher, LiveKitTokenIssuer
from app.core.logging import get_logger

logger = get_logger("app.realtime")


def build_room_token_issuer(settings: AiSettings) -> LiveKitTokenIssuer | None:
    """Room tokens for live voice; None unless the LiveKit URL, key and secret are all set (the app still starts and
    the live-token route answers 503)."""
    live = settings.realtime
    if live.url is None or live.api_key is None or live.api_secret is None:
        logger.warning("Live voice disabled (LIVEKIT_URL, LIVEKIT_API_KEY or LIVEKIT_API_SECRET is empty)")
        return None
    return LiveKitTokenIssuer(
        url=live.url,
        api_key=live.api_key.get_secret_value(),
        api_secret=live.api_secret.get_secret_value(),
        ttl=timedelta(minutes=live.token_ttl_minutes),
    )


def build_agent_dispatcher(settings: AiSettings) -> LiveKitAgentDispatcher | None:
    """Sends the interviewer agent into a room on every join; None unless the LiveKit URL, key and secret are set
    (then the live-token route answers 503, like a missing issuer)."""
    live = settings.realtime
    if live.url is None or live.api_key is None or live.api_secret is None:
        return None
    return LiveKitAgentDispatcher(
        url=live.url,
        api_key=live.api_key.get_secret_value(),
        api_secret=live.api_secret.get_secret_value(),
        agent_name=live.agent_name,
    )

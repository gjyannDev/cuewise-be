import pytest

from app.ai.realtime.realtime_factory import build_room_token_issuer
from app.ai.realtime.realtime_livekit import LiveKitTokenIssuer

FULL = {"LIVEKIT_URL": "wss://lk.example", "LIVEKIT_API_KEY": "k", "LIVEKIT_API_SECRET": "s" * 40}


@pytest.mark.parametrize("missing", ["LIVEKIT_URL", "LIVEKIT_API_KEY", "LIVEKIT_API_SECRET"])
def test_any_missing_livekit_setting_means_no_issuer(settings_with, missing):  # EC7
    env = {k: v for k, v in FULL.items() if k != missing}

    assert build_room_token_issuer(settings_with(**env)) is None


def test_a_blank_setting_counts_as_missing(settings_with):  # EC7
    assert build_room_token_issuer(settings_with(**FULL | {"LIVEKIT_API_KEY": ""})) is None


def test_all_three_settings_build_an_issuer_with_the_configured_agent_and_ttl(settings_with):
    issuer = build_room_token_issuer(
        settings_with(**FULL | {"LIVEKIT_AGENT_NAME": "agent-x", "LIVEKIT_TOKEN_TTL_MINUTES": "7"})
    )

    assert isinstance(issuer, LiveKitTokenIssuer)
    assert issuer.agent_name == "agent-x"
    assert issuer.ttl.total_seconds() == 7 * 60

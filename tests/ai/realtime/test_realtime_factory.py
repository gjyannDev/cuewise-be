import pytest

from app.ai.realtime.realtime_factory import (
    build_agent_dispatcher,
    build_room_token_issuer,
)
from app.ai.realtime.realtime_livekit import LiveKitAgentDispatcher, LiveKitTokenIssuer

FULL = {"LIVEKIT_URL": "wss://lk.example", "LIVEKIT_API_KEY": "k", "LIVEKIT_API_SECRET": "s" * 40}


@pytest.mark.parametrize("missing", ["LIVEKIT_URL", "LIVEKIT_API_KEY", "LIVEKIT_API_SECRET"])
def test_any_missing_livekit_setting_means_no_issuer(settings_with, missing):  # EC7
    env = {k: v for k, v in FULL.items() if k != missing}

    assert build_room_token_issuer(settings_with(**env)) is None


def test_a_blank_setting_counts_as_missing(settings_with):  # EC7
    assert build_room_token_issuer(settings_with(**FULL | {"LIVEKIT_API_KEY": ""})) is None


def test_all_three_settings_build_an_issuer_with_the_configured_ttl(settings_with):
    issuer = build_room_token_issuer(
        settings_with(**FULL | {"LIVEKIT_TOKEN_TTL_MINUTES": "7"})
    )

    assert isinstance(issuer, LiveKitTokenIssuer)
    assert issuer.ttl.total_seconds() == 7 * 60


@pytest.mark.parametrize("missing", ["LIVEKIT_URL", "LIVEKIT_API_KEY", "LIVEKIT_API_SECRET"])
def test_any_missing_livekit_setting_means_no_dispatcher(settings_with, missing):  # EC15
    env = {k: v for k, v in FULL.items() if k != missing}

    assert build_agent_dispatcher(settings_with(**env)) is None


def test_all_three_settings_build_a_dispatcher_with_the_configured_agent(settings_with):  # AC2
    dispatcher = build_agent_dispatcher(settings_with(**FULL | {"LIVEKIT_AGENT_NAME": "agent-x"}))

    assert isinstance(dispatcher, LiveKitAgentDispatcher)
    assert dispatcher.agent_name == "agent-x"

"""The token the issuer signs, decoded with the test secret the way LiveKit would read it (seam: `issue`)."""

import datetime
from uuid import uuid4

import jwt
import pytest
from livekit.api import TokenVerifier

from app.ai.realtime import realtime_livekit
from app.ai.realtime.realtime_contract import RoomTokenError
from app.ai.realtime.realtime_livekit import LiveKitTokenIssuer

API_KEY = "lkkey-test"
API_SECRET = "lk-test-secret-0123456789-abcdefghijklmnop"
AGENT = "agent-test"
TTL = datetime.timedelta(minutes=10)


@pytest.fixture
def issuer() -> LiveKitTokenIssuer:
    return LiveKitTokenIssuer(
        url="wss://lk.example", api_key=API_KEY, api_secret=API_SECRET, agent_name=AGENT, ttl=TTL
    )


def decode(token: str):
    return TokenVerifier(API_KEY, API_SECRET).verify(token)


def test_identity_is_the_given_uuid_with_no_name_or_metadata(issuer):  # AC2
    room, identity = str(uuid4()), str(uuid4())

    access = issuer.issue(room, identity)
    claims = decode(access.token)

    assert (claims.identity, claims.name, claims.metadata) == (identity, "", "")
    assert not claims.attributes
    assert (access.url, access.room) == ("wss://lk.example", room)


def test_the_grant_joins_only_the_given_room(issuer):  # AC2, EC11
    room = str(uuid4())

    video = decode(issuer.issue(room, str(uuid4())).token).video

    assert video.room_join is True
    assert video.room == room


def test_publishing_is_the_microphone_only_and_data_is_off(issuer):  # AC2
    video = decode(issuer.issue(str(uuid4()), str(uuid4())).token).video

    assert video.can_publish_sources == ["microphone"]
    assert video.can_subscribe is True
    assert video.can_publish_data is False


def test_no_create_list_admin_or_record_rights(issuer):  # AC2
    video = decode(issuer.issue(str(uuid4()), str(uuid4())).token).video

    assert not (video.room_create or video.room_list or video.room_admin or video.room_record)
    assert not (video.recorder or video.agent or video.hidden or video.ingress_admin)


def test_the_token_asks_for_the_configured_agent(issuer):  # AC3
    config = decode(issuer.issue(str(uuid4()), str(uuid4())).token).room_config

    assert [a.agent_name for a in config.agents] == [AGENT]


def test_expiry_is_the_ttl_after_issue_and_expires_at_is_never_later(issuer):  # AC2, AC11
    before = datetime.datetime.now(datetime.UTC)

    access = issuer.issue(str(uuid4()), str(uuid4()))

    exp = datetime.datetime.fromtimestamp(
        jwt.decode(access.token, options={"verify_signature": False})["exp"], datetime.UTC
    )
    assert abs((exp - before - TTL).total_seconds()) < 5
    assert access.expires_at.tzinfo is datetime.UTC
    assert access.expires_at <= exp
    assert (exp - access.expires_at).total_seconds() <= 2
    assert access.expires_at.microsecond == 0


def test_a_signing_failure_is_the_realtime_error_without_the_library_text(issuer, monkeypatch, app_logs):  # AC8, AC12, EC12
    def boom(self):
        raise ValueError("secret-library-text lkkey-test")

    monkeypatch.setattr(realtime_livekit.AccessToken, "to_jwt", boom)

    with pytest.raises(RoomTokenError) as caught:
        issuer.issue(str(uuid4()), str(uuid4()))

    assert "secret-library-text" not in str(caught.value)
    assert API_KEY not in str(caught.value)
    assert "secret-library-text" not in app_logs.text
    assert API_SECRET not in app_logs.text

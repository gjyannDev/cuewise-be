"""POST /interviews/{id}/live-token: a short-lived LiveKit token for one interview's room (U8b1).

Seam: the HTTP route, with a fake room token issuer and a fresh per-test limiter. What the real token holds is
proved in tests/ai/realtime/test_realtime_livekit.py.
"""

import uuid

import pytest

from app.modules.interviews.dependencies.models.interviews_model import InterviewSession
from tests.fakes.fakes_clients import FakeRoomTokenIssuer


@pytest.fixture
def started(make_user, start_interview):
    """An owner with a started backend interview: (owner, session_id)."""
    owner = make_user(email="owner@example.com")
    return owner, start_interview(owner, question_count=3).json()["session"]["id"]


def code(response) -> str:
    return response.json()["error"]["code"]


def test_the_owner_of_an_interview_in_progress_gets_a_token_for_its_room(live_token, started, live):  # AC1, AC11
    owner, session_id = started

    r = live_token(owner, session_id)

    assert r.status_code == 200
    assert r.json() == {
        "url": "wss://fake.livekit.example",
        "token": FakeRoomTokenIssuer.TOKEN,
        "room": session_id,
        "expires_at": "2030-01-01T12:10:00Z",
    }
    assert live.fake.calls == [(session_id, str(owner.id))]
    assert r.headers["cache-control"] == "private, no-store"


def test_a_foreign_and_a_missing_interview_are_the_same_404(live_token, started, make_user, live):  # EC1, EC2, AC4
    _, session_id = started
    stranger = make_user(email="stranger@example.com")

    foreign = live_token(stranger, session_id)
    missing = live_token(stranger, uuid.uuid7())

    assert foreign.status_code == missing.status_code == 404
    assert (foreign.json()["error"]["code"], foreign.json()["error"]["message"]) == (
        missing.json()["error"]["code"],
        missing.json()["error"]["message"],
    )
    assert FakeRoomTokenIssuer.TOKEN not in foreign.text
    assert live.fake.calls == []


def test_a_malformed_session_id_is_422(live_token, started, live):  # EC3
    owner, _ = started

    assert live_token(owner, "not-a-uuid").status_code == 422
    assert live.fake.calls == []


@pytest.mark.parametrize("ending", ["abandoned", "completed"])
def test_an_interview_not_in_progress_is_409_without_a_token(live_token, started, db, live, ending):  # EC4, AC4
    owner, session_id = started
    db.get(InterviewSession, uuid.UUID(session_id)).status = ending
    db.commit()

    r = live_token(owner, session_id)

    assert r.status_code == 409
    assert code(r) == "SESSION_NOT_IN_PROGRESS"
    assert FakeRoomTokenIssuer.TOKEN not in r.text
    assert live.fake.calls == []


def test_no_login_is_401(live_token, started, live):  # EC5, AC5
    _, session_id = started

    assert live_token(None, session_id, headers={}).status_code == 401
    assert live_token(None, session_id, headers={"Authorization": "Bearer nope"}).status_code == 401
    assert live.fake.calls == []


def test_a_caller_without_the_answer_permission_is_403(live_token, started, make_user, live):  # EC6, AC5
    _, session_id = started
    outsider = make_user(email="odd@example.com", role="superuser")

    assert live_token(outsider, session_id).status_code == 403
    assert live.fake.calls == []


def test_live_voice_not_configured_is_503_and_other_routes_work(live_token, started, live, client, auth_header):  # EC7, AC6
    owner, session_id = started
    live.disable()

    r = live_token(owner, session_id)

    assert r.status_code == 503
    assert code(r) == "LIVE_VOICE_UNAVAILABLE"
    assert client.get(f"/api/v1/interviews/{session_id}", headers=auth_header(owner)).status_code == 200


def test_a_token_building_failure_is_a_generic_503(live_token, started, live):  # EC12, AC12
    owner, session_id = started
    live.fail()

    r = live_token(owner, session_id)

    assert r.status_code == 503
    assert code(r) == "LIVE_VOICE_UNAVAILABLE"
    assert "token could not be built" not in r.text


def test_the_11th_request_in_a_minute_is_429_and_another_user_is_not_affected(
    live_token, started, make_user, start_interview, live
):  # EC8, AC7
    owner, session_id = started
    for _ in range(10):
        assert live_token(owner, session_id).status_code == 200

    r = live_token(owner, session_id)

    assert r.status_code == 429
    assert code(r) == "RATE_LIMITED"
    assert 1 <= int(r.headers["retry-after"]) <= 60
    assert len(live.fake.calls) == 10

    other = make_user(email="other@example.com")
    assert live_token(other, start_interview(other).json()["session"]["id"]).status_code == 200


def test_the_limiter_is_charged_before_the_interview_is_looked_up(live_token, started, live):  # EC8
    owner, _ = started
    for _ in range(10):
        assert live_token(owner, uuid.uuid7()).status_code == 404

    assert live_token(owner, uuid.uuid7()).status_code == 429


def test_the_logs_of_a_successful_call_hold_neither_the_token_nor_the_secret(live_token, started, live, app_logs):  # AC8
    owner, session_id = started

    assert live_token(owner, session_id).status_code == 200

    assert FakeRoomTokenIssuer.TOKEN not in app_logs.text
    assert "wss://fake.livekit.example" not in app_logs.text
    [line] = [r.line for r in app_logs.records if r.line["event"] == "live_token_issued"]
    assert (line["session"], line["user"]) == (session_id, str(owner.id))


def test_every_successful_request_dispatches_the_agent_into_the_sessions_room(live_token, started, live):  # AC2
    owner, session_id = started

    assert live_token(owner, session_id).status_code == 200
    assert live_token(owner, session_id).status_code == 200

    assert live.dispatcher.rooms == [session_id, session_id]


def test_a_dispatch_failure_is_a_generic_503_without_a_token(live_token, started, live):  # EC15
    owner, session_id = started
    live.fail_dispatch()

    r = live_token(owner, session_id)

    assert r.status_code == 503
    assert code(r) == "LIVE_VOICE_UNAVAILABLE"
    assert FakeRoomTokenIssuer.TOKEN not in r.text
    assert "could not be dispatched" not in r.text
    assert live.fake.calls == []


def test_no_dispatcher_configured_is_503(live_token, started, live):  # EC15
    owner, session_id = started
    live.disable_dispatch()

    assert live_token(owner, session_id).status_code == 503


def test_404_409_and_429_never_dispatch(live_token, started, db, live):  # AC2
    owner, session_id = started
    assert live_token(owner, uuid.uuid7()).status_code == 404
    db.get(InterviewSession, uuid.UUID(session_id)).status = "completed"
    db.commit()
    assert live_token(owner, session_id).status_code == 409
    assert live.dispatcher.rooms == []

"""AF4a step 4: POST /interviews/drills creates a drill session with its first typed question.

Seam: the HTTP endpoint with the scripted LLM, reading the stored rows.
"""

import uuid

import pytest
from sqlalchemy import func, select

from app.modules.interviews.constants.interviews_constants import InterviewType
from app.modules.interviews.constants.interviews_formats import (
    DRILL_INTERVIEW_TYPE,
    TYPE_CATEGORY,
    QuestionType,
)
from app.modules.interviews.dependencies.models.interviews_model import (
    InterviewQuestion,
    InterviewSession,
)
from app.modules.interviews.repositories.interviews_repository import (
    InterviewsRepository,
)


def _sessions(db, user=None):
    query = select(InterviewSession).order_by(InterviewSession.id)
    if user is not None:
        query = query.where(InterviewSession.user_id == user.id)
    return db.scalars(query).all()


def _questions(db, session_id):
    return db.scalars(
        select(InterviewQuestion).where(InterviewQuestion.session_id == uuid.UUID(session_id)).order_by(InterviewQuestion.position)
    ).all()


def test_a_drill_is_created_with_its_session_and_first_typed_question(start_drill, make_user, db, llm):  # AC2
    r = start_drill(make_user(), drill_type="hypothetical")

    assert r.status_code == 201
    body = r.json()
    assert body["session"] | {"id": None, "created_at": None} == {
        "id": None,
        "role": "backend",
        "level": "junior",
        "interview_type": "behavioral",
        "question_count": 3,
        "duration_minutes": None,
        "job_description": None,
        "use_profile": False,
        "show_format_hint": False,
        "mode": "generated",
        "practice_style": "drill",
        "drill_type": "hypothetical",
        "status": "in_progress",
        "created_at": None,
    }
    question = body["current_question"]
    assert (question["question_type"], question["category"], question["main_number"], question["question_kind"]) == (
        "hypothetical",
        "behavioral",
        1,
        "main",
    )
    [row] = _questions(db, body["session"]["id"])
    assert row.question_type == "hypothetical"
    assert "This question's type: hypothetical." in llm.fake.calls[0][-1].content


def test_no_decide_call_runs_when_a_drill_starts(start_drill, make_user, llm):  # AC3
    start_drill(make_user())

    assert llm.decide.calls == []
    assert len(llm.fake.calls) == 1


@pytest.mark.parametrize("drill_type", list(QuestionType))
def test_each_type_derives_its_interview_type_and_category(start_drill, make_user, db, drill_type):  # AC2
    body = start_drill(make_user(), drill_type=drill_type.value).json()

    assert body["session"]["interview_type"] == DRILL_INTERVIEW_TYPE[drill_type].value
    assert DRILL_INTERVIEW_TYPE[drill_type] in (InterviewType.behavioral, InterviewType.technical)
    assert body["current_question"]["question_type"] == drill_type.value
    assert body["current_question"]["category"] == TYPE_CATEGORY[drill_type].value


def test_the_stored_type_is_the_drills_even_when_the_writer_words_it_off_type(start_drill, make_user, db, llm, reply_json):  # EC24
    llm.script(reply_json("Explain what a mutex is.", "technical"))

    body = start_drill(make_user(), drill_type="opinion").json()

    [row] = _questions(db, body["session"]["id"])
    assert (row.question_type, row.category) == ("opinion", "behavioral")


@pytest.mark.parametrize(
    "overrides",
    [
        pytest.param({"drill_type": "riddle"}, id="unknown-type"),
        pytest.param({"drill_type": None}, id="missing-type"),
        pytest.param({"role": None}, id="missing-role"),
        pytest.param({"question_count": 5}, id="question-count"),
        pytest.param({"interview_type": "technical"}, id="interview-type"),
        pytest.param({"duration_minutes": 10}, id="duration"),
        pytest.param({"job_description": "A long text"}, id="job-description"),
        pytest.param({"status": "completed"}, id="server-field"),
    ],
)
def test_a_bad_create_request_is_422_and_creates_nothing(start_drill, make_user, db, overrides):  # EC1
    assert start_drill(make_user(), **overrides).status_code == 422
    assert _sessions(db) == []


@pytest.mark.parametrize("field", [{"drill_type": "story"}, {"practice_style": "drill"}])
def test_the_realistic_and_custom_create_requests_refuse_drill_fields(start_interview, start_custom, make_user, db, field):  # EC2
    user = make_user()

    assert start_interview(user, **field).status_code == 422
    assert start_custom(user, **field).status_code == 422
    assert _sessions(db) == []


def test_starting_a_drill_abandons_the_users_active_session(start_interview, start_drill, make_user, db):  # EC3
    user = make_user()
    first = start_interview(user).json()["session"]

    second = start_drill(user).json()["session"]

    statuses = {str(s.id): s.status for s in _sessions(db, user)}
    assert statuses == {first["id"]: "abandoned", second["id"]: "in_progress"}


def test_losing_a_concurrent_start_is_409_and_creates_nothing(start_drill, make_user, db, monkeypatch):  # EC3
    user = make_user()
    first = start_drill(user).json()["session"]
    monkeypatch.setattr(InterviewsRepository, "_abandon_in_progress", lambda self, user_id: None)

    r = start_drill(user)

    assert r.status_code == 409
    [only] = _sessions(db, user)
    assert str(only.id) == first["id"]
    assert db.scalar(select(func.count()).select_from(InterviewQuestion)) == 1


def test_an_unusable_writer_reply_fails_the_start_and_saves_nothing(start_drill, make_user, db, llm):
    llm.script("Fake reply.", "Fake reply.")

    r = start_drill(make_user())

    assert r.status_code == 503
    assert r.json()["error"]["code"] == "INTERVIEWER_UNAVAILABLE"
    assert _sessions(db) == []


def test_creating_a_drill_needs_a_signed_in_user(client):
    assert client.post("/api/v1/interviews/drills", json={}).status_code == 401

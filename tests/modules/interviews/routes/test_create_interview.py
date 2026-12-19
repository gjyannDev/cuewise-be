import uuid

import pytest
from sqlalchemy import func, select
from sqlalchemy import text as sql_text
from sqlalchemy.exc import IntegrityError

from app.modules.auth.models.auth_model import User
from app.modules.interviews.constants.interviews_formats import (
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

INTERVIEWS = "/api/v1/interviews"


def _sessions(db, user=None):
    query = select(InterviewSession).order_by(InterviewSession.id)
    if user is not None:
        query = query.where(InterviewSession.user_id == user.id)
    return db.scalars(query).all()


def _questions(db, session_id):
    query = select(InterviewQuestion).where(InterviewQuestion.session_id == uuid.UUID(session_id))
    return db.scalars(query.order_by(InterviewQuestion.position)).all()


def _question_count(db):
    return db.scalar(select(func.count()).select_from(InterviewQuestion))


# --- happy path ---


# --- resume-aware-interview: the use_profile flag ---


@pytest.mark.parametrize(
    ("overrides", "expected"),
    [
        pytest.param({}, False, id="omitted-is-false"),
        pytest.param({"use_profile": False}, False, id="false"),
    ],
)
def test_use_profile_is_stored_and_returned(start_interview, make_user, db, overrides, expected):  # AC1, AC3, EC2
    user = make_user()

    r = start_interview(user, **overrides)

    assert r.status_code == 201
    assert r.json()["session"]["use_profile"] is expected
    [saved] = _sessions(db, user)
    assert saved.use_profile is expected


def test_session_written_without_the_flag_reads_as_false(db, make_user):  # AC3, EC11
    user = make_user()
    # A row as an older release wrote it: the INSERT names no use_profile column, so the server default fills it.
    db.execute(
        sql_text(
            "INSERT INTO interview_sessions (id, user_id, role, level, interview_type, question_count) "
            "VALUES (:id, :user_id, 'backend', 'junior', 'behavioral', 3)"
        ),
        {"id": uuid.uuid7().hex, "user_id": user.id.hex},
    )
    db.commit()

    [saved] = _sessions(db, user)
    assert saved.use_profile is False


# --- AF3a: the show_format_hint flag ---


@pytest.mark.parametrize(
    ("overrides", "expected"),
    [
        pytest.param({}, False, id="omitted-is-false"),
        pytest.param({"show_format_hint": False}, False, id="false"),
        pytest.param({"show_format_hint": True}, True, id="true"),
    ],
)
def test_show_format_hint_is_stored_and_returned(start_interview, make_user, db, overrides, expected):  # AC2, EC1
    user = make_user()

    r = start_interview(user, **overrides)

    assert r.status_code == 201
    assert r.json()["session"]["show_format_hint"] is expected
    [saved] = _sessions(db, user)
    assert saved.show_format_hint is expected


@pytest.mark.parametrize("value", ["true", 1, 0, "yes"], ids=["string", "one", "zero", "word"])
def test_a_non_boolean_show_format_hint_is_422(start_interview, make_user, db, value):  # AC2, EC2
    user = make_user()

    assert start_interview(user, show_format_hint=value).status_code == 422
    assert _sessions(db, user) == []


def test_a_null_show_format_hint_is_422(client, auth_header, make_user, db):  # AC2, EC2
    user = make_user()
    body = {"role": "backend", "level": "junior", "interview_type": "behavioral", "question_count": 3}

    r = client.post(INTERVIEWS, json=body | {"show_format_hint": None}, headers=auth_header(user))

    assert r.status_code == 422
    assert _sessions(db, user) == []


def test_session_written_before_the_hint_column_reads_false(db, make_user):  # AC1, EC4
    user = make_user()
    db.execute(
        sql_text(
            "INSERT INTO interview_sessions (id, user_id, role, level, interview_type, question_count) "
            "VALUES (:id, :user_id, 'backend', 'junior', 'behavioral', 3)"
        ),
        {"id": uuid.uuid7().hex, "user_id": user.id.hex},
    )
    db.commit()

    [saved] = _sessions(db, user)
    assert saved.show_format_hint is False


def test_start_creates_saved_session_and_returns_only_the_first_question(start_interview, make_user, db):  # AC2
    user = make_user()

    r = start_interview(user, job_description="Build APIs with FastAPI.")

    assert r.status_code == 201
    body = r.json()
    assert set(body) == {"session", "current_question"}
    session = body["session"]
    assert set(session) == {
        "id",
        "role",
        "level",
        "interview_type",
        "question_count",
        "duration_minutes",
        "job_description",
        "use_profile",
        "show_format_hint",
        "mode",
        "practice_style",
        "drill_type",
        "status",
        "created_at",
    }
    assert session["role"] == "backend"
    assert session["level"] == "junior"
    assert session["interview_type"] == "behavioral"
    assert session["question_count"] == 3
    assert session["job_description"] == "Build APIs with FastAPI."
    assert session["status"] == "in_progress"

    [saved] = _sessions(db, user)
    assert str(saved.id) == session["id"]
    # llm-interviewer: questions are created one per turn, so only question 1 exists after the start.
    [stored] = _questions(db, session["id"])
    assert stored.position == 1

    current = body["current_question"]
    assert set(current) == {"id", "position", "text", "category", "question_type", "question_kind", "main_number"}  # AC16: no internal ids
    assert current["position"] == 1
    assert current["id"] == str(stored.id)
    assert current["text"] == stored.text


def test_the_first_question_fits_the_setup(start_interview, make_user, db):  # AC3, EC11
    user = make_user()
    for _ in range(10):
        r = start_interview(user, interview_type="technical", question_count=5)

        [stored] = _questions(db, r.json()["session"]["id"])
        assert (stored.source, stored.category) == ("llm", "technical")


def test_mixed_session_starts_with_the_category_of_its_planned_type(
    start_interview, make_user, db
):  # AC4, EC9; AF1
    r = start_interview(make_user(), interview_type="mixed", question_count=5)

    # Before AF1 the model chose the category and the test model chose behavioral; now the plan's first type does.
    [first] = _questions(db, r.json()["session"]["id"])
    assert first.category == TYPE_CATEGORY[QuestionType(first.question_type)].value


# --- validation ---


@pytest.mark.parametrize(
    "overrides",
    [
        pytest.param({"role": "sre"}, id="unknown-role"),
        pytest.param({"level": "Junior"}, id="wrong-case-level"),
        pytest.param({"interview_type": "system_design"}, id="unknown-type"),
        pytest.param({"question_count": 0}, id="count-0"),
        pytest.param({"question_count": 11}, id="count-11"),
        pytest.param({"question_count": -1}, id="count-negative"),
        pytest.param({"question_count": 2.5}, id="count-fraction"),
        pytest.param({"question_count": "3"}, id="count-string"),
        pytest.param({"question_count": None}, id="count-missing"),
        # time-based setup (T1): exactly one of duration_minutes / question_count, minutes strict and from the choices.
        pytest.param({"question_count": None, "duration_minutes": 7}, id="minutes-not-a-choice"),
        pytest.param({"question_count": None, "duration_minutes": 0}, id="minutes-0"),
        pytest.param({"question_count": None, "duration_minutes": -5}, id="minutes-negative"),
        pytest.param({"question_count": None, "duration_minutes": 20}, id="minutes-20"),
        pytest.param({"question_count": None, "duration_minutes": 10.0}, id="minutes-float"),
        pytest.param({"question_count": None, "duration_minutes": "10"}, id="minutes-string"),
        pytest.param({"duration_minutes": 10}, id="minutes-and-count"),
        pytest.param({"role": None}, id="role-missing"),
        pytest.param({"status": "abandoned"}, id="server-field-status"),
        pytest.param({"user_id": str(uuid.uuid4())}, id="server-field-user-id"),
        pytest.param({"job_description": "x" * 2001}, id="description-too-long"),
        pytest.param({"job_description": "  " + "x" * 2001 + "  "}, id="description-too-long-after-trim"),
        # resume-aware-interview AC1: strict boolean, no coercion of look-alikes.
        pytest.param({"use_profile": "true"}, id="use-profile-string"),
        pytest.param({"use_profile": 1}, id="use-profile-int"),
        pytest.param({"use_profile": "yes"}, id="use-profile-word"),
        pytest.param({"use_profile": True, "profile": {}}, id="use-profile-with-unknown-field"),
    ],
)
def test_invalid_setup_is_422_and_creates_nothing(start_interview, make_user, db, overrides):  # AC6, EC3-EC6
    r = start_interview(make_user(), **overrides)

    assert r.status_code == 422
    assert r.json()["error"]["code"] == "VALIDATION_ERROR"
    assert _sessions(db) == []


@pytest.mark.parametrize(("minutes", "count"), [(5, 3), (10, 6), (15, 10)])
def test_minutes_are_turned_into_main_questions_and_both_are_saved(
    start_interview, make_user, db, minutes, count
):  # AC2, EC1, EC10
    user = make_user()

    r = start_interview(user, question_count=None, duration_minutes=minutes)

    assert r.status_code == 201
    session = r.json()["session"]
    assert (session["question_count"], session["duration_minutes"]) == (count, minutes)
    row = _sessions(db, user)[0]
    assert (row.question_count, row.duration_minutes) == (count, minutes)


def test_question_count_alone_keeps_today_and_stores_no_minutes(start_interview, make_user, db):  # AC3, EC7
    user = make_user()

    r = start_interview(user, question_count=3)

    assert r.status_code == 201
    assert r.json()["session"]["question_count"] == 3
    assert r.json()["session"]["duration_minutes"] is None
    assert _sessions(db, user)[0].duration_minutes is None


@pytest.mark.parametrize(
    ("sent", "stored"),
    [
        pytest.param("x" * 2000, "x" * 2000, id="exactly-2000"),
        pytest.param("  " + "x" * 2000 + "\n", "x" * 2000, id="2000-after-trim"),
        pytest.param("   ", None, id="whitespace-only"),
        pytest.param("", None, id="empty"),
        pytest.param(None, None, id="omitted"),
    ],
)
def test_job_description_is_trimmed_and_blank_becomes_null(
    start_interview, make_user, db, sent, stored
):  # AC6, EC6, EC7
    user = make_user()

    r = start_interview(user, job_description=sent)

    assert r.status_code == 201
    assert r.json()["session"]["job_description"] == stored
    assert _sessions(db, user)[0].job_description == stored


# --- one in-progress session per user ---


def test_starting_again_abandons_the_previous_session(start_interview, make_user, db):  # AC7, EC13
    user = make_user()
    first = start_interview(user).json()["session"]

    second = start_interview(user).json()["session"]

    statuses = {str(s.id): s.status for s in _sessions(db, user)}
    assert statuses == {first["id"]: "abandoned", second["id"]: "in_progress"}


def test_different_users_each_keep_their_own_in_progress_session(
    start_interview, make_user, db
):  # inferred: per-user, not global
    ana, ben = make_user(email="ana@example.com"), make_user(email="ben@example.com")

    start_interview(ana)
    start_interview(ben)

    assert [s.status for s in _sessions(db, ana)] == ["in_progress"]
    assert [s.status for s in _sessions(db, ben)] == ["in_progress"]


def test_failure_while_saving_questions_rolls_everything_back(start_interview, make_user, db, monkeypatch):  # AC8, EC15
    user = make_user()
    first = start_interview(user).json()["session"]

    def fail(*args, **kwargs):
        raise RuntimeError("disk full")

    monkeypatch.setattr(db, "add_all", fail)
    r = start_interview(user)

    assert r.status_code == 500
    assert r.json()["error"]["code"] == "INTERNAL_ERROR"
    [only] = _sessions(db, user)
    assert str(only.id) == first["id"]
    assert only.status == "in_progress"
    assert _question_count(db) == 1


def test_database_rejects_two_in_progress_sessions_for_one_user(db, make_user):  # AC9, EC14
    user = make_user()

    def session_for(owner: User):
        return InterviewSession(
            user_id=owner.id, role="backend", level="junior", interview_type="behavioral", question_count=1
        )

    db.add(session_for(user))
    db.commit()
    db.add(session_for(user))
    with pytest.raises(IntegrityError):
        db.commit()


def test_losing_a_concurrent_start_is_409_conflict(start_interview, make_user, db, monkeypatch):  # AC9, EC14
    user = make_user()
    first = start_interview(user).json()["session"]
    # Simulate the race: another request created an in-progress session after this one's abandon step ran.
    monkeypatch.setattr(InterviewsRepository, "_abandon_in_progress", lambda self, user_id: None)

    r = start_interview(user)

    assert r.status_code == 409
    assert r.json()["error"]["code"] == "CONFLICT"
    [only] = _sessions(db, user)
    assert str(only.id) == first["id"]
    assert _question_count(db) == 1


# --- auth ---


def test_start_without_token_is_401(client, db):  # AC12, EC1
    r = client.post(
        INTERVIEWS, json={"role": "backend", "level": "junior", "interview_type": "mixed", "question_count": 1}
    )

    assert r.status_code == 401
    assert r.json()["error"]["code"] == "TOKEN_MISSING"


def test_start_without_permission_is_403(start_interview, make_user, db):  # AC12, EC2
    r = start_interview(make_user(role="superuser"))

    assert r.status_code == 403
    assert _sessions(db) == []


# --- new roles (new-interview-roles G1, G2) ---


@pytest.mark.parametrize("level", ["intern", "senior"])
@pytest.mark.parametrize("role", ["designer", "qa", "devops"])
def test_a_new_role_starts_a_technical_interview(client, auth_header, make_user, role, level):
    # The role needs no per-role question data: the LLM writes for whichever role the setup names.
    user = make_user()
    body = {"role": role, "level": level, "interview_type": "technical", "question_count": 3}

    r = client.post(INTERVIEWS, json=body, headers=auth_header(user))

    assert r.status_code == 201
    assert r.json()["session"]["role"] == role


@pytest.mark.parametrize("role", ["designer", "qa", "devops"])
def test_a_new_role_is_returned_by_get_and_list(start_interview, make_user, client, auth_header, role):
    user = make_user()
    session_id = start_interview(user, role=role).json()["session"]["id"]

    got = client.get(f"{INTERVIEWS}/{session_id}", headers=auth_header(user))
    listed = client.get(INTERVIEWS, headers=auth_header(user))

    assert got.json()["session"]["role"] == role
    assert [item["role"] for item in listed.json()["items"]] == [role]


# --- privacy ---


def test_job_description_never_appears_in_logs(start_interview, make_user, app_logs):  # AC17
    user = make_user()
    secret = "Confidential-JD-acme-payments-team"

    start_interview(user, job_description=secret)
    start_interview(user, job_description=secret, question_count=99)

    assert app_logs.records
    assert all(secret not in record.getMessage() for record in app_logs.records)

"""AF4a step 6: POST /interviews/{id}/drill/next moves a drill on (or completes it); GET /interviews/{id}/drill reads it.

Seam: the HTTP endpoints with the scripted LLM fakes, reading the stored rows.
"""

import uuid

import pytest
from sqlalchemy import select

from app.modules.interviews.constants.interviews_constants import MAX_DRILL_ATTEMPTS
from app.modules.interviews.constants.interviews_formats import FormatPart
from app.modules.interviews.dependencies.models.interviews_model import (
    InterviewQuestion,
    InterviewSession,
)
from app.modules.interviews.repositories.interviews_repository import (
    InterviewsRepository,
)
from tests.modules.interviews.conftest import parts_reply

APPROACH, STEPS, VALIDATION = FormatPart.approach, FormatPart.steps, FormatPart.validation


def questions(db, session_id):
    db.expire_all()
    return db.scalars(
        select(InterviewQuestion).where(InterviewQuestion.session_id == uuid.UUID(session_id)).order_by(InterviewQuestion.position)
    ).all()


def session_row(db, session_id):
    db.expire_all()
    return db.get(InterviewSession, uuid.UUID(session_id))


def finish_drill(owner, session_id, question, attempt, next_drill_question, llm, *, until=3):
    """Answer once and move on, until `until` questions have been answered; returns the last `next` response."""
    llm.script_parts(*[parts_reply({APPROACH})] * until)
    response = None
    for _ in range(until):
        assert attempt(owner, session_id, question["id"]).status_code == 201
        response = next_drill_question(owner, session_id)
        assert response.status_code == 200
        question = response.json()["current_question"]
    return response


def test_next_needs_an_attempt_on_the_current_question(drill, next_drill_question, llm, db):  # EC12
    owner, session_id, _ = drill

    r = next_drill_question(owner, session_id)

    assert r.status_code == 409 and r.json()["error"]["code"] == "DRILL_ANSWER_NEEDED"
    assert len(questions(db, session_id)) == 1
    assert len(llm.fake.calls) == 1


def test_next_writes_the_next_typed_question_from_the_history_and_no_decide_call(drill, attempt, next_drill_question, llm, db):  # AC7, AC3
    owner, session_id, question = drill
    llm.script_parts(parts_reply({APPROACH}))
    attempt(owner, session_id, question["id"], text="my distinctive first answer zebra-17")

    r = next_drill_question(owner, session_id)

    assert r.status_code == 200
    body = r.json()
    assert body["session"]["status"] == "in_progress"
    current = body["current_question"]
    assert (current["position"], current["main_number"], current["question_kind"], current["question_type"], current["category"]) == (
        2,
        2,
        "main",
        "hypothetical",
        "behavioral",
    )
    assert current["id"] != question["id"]
    assert [q.question_type for q in questions(db, session_id)] == ["hypothetical", "hypothetical"]
    assert llm.decide.calls == []
    assert len(llm.fake.calls) == 2
    sent = "\n".join(message.content for message in llm.fake.calls[1])
    assert "my distinctive first answer zebra-17" in sent and question["text"] in sent
    assert "This question's type: hypothetical." in llm.fake.calls[1][-1].content


def test_a_new_question_takes_its_own_attempts(drill, attempt, next_drill_question, llm):  # AC7
    owner, session_id, question = drill
    llm.script_parts(parts_reply({APPROACH}), parts_reply({APPROACH, STEPS}))
    attempt(owner, session_id, question["id"])
    second = next_drill_question(owner, session_id).json()["current_question"]

    r = attempt(owner, session_id, second["id"])

    assert r.status_code == 201 and r.json()["attempt_number"] == 1
    assert attempt(owner, session_id, question["id"]).status_code == 409  # the first question is no longer current


def test_a_write_failure_keeps_the_drill_on_the_question_and_next_can_be_sent_again(drill, attempt, next_drill_question, llm, db):  # EC13
    owner, session_id, question = drill
    llm.script_parts(parts_reply({APPROACH}))
    attempt(owner, session_id, question["id"])
    llm.script("Fake reply.", "Fake reply.")

    failed = next_drill_question(owner, session_id)

    assert failed.status_code == 503 and failed.json()["error"]["code"] == "INTERVIEWER_UNAVAILABLE"
    assert session_row(db, session_id).current_position == 1
    assert len(questions(db, session_id)) == 1
    retried = next_drill_question(owner, session_id)
    assert retried.status_code == 200 and retried.json()["current_question"]["position"] == 2


def test_next_on_the_last_question_completes_the_drill_without_writing(drill, attempt, next_drill_question, llm, db):  # EC14, EC15
    owner, session_id, question = drill
    last = finish_drill(owner, session_id, question, attempt, next_drill_question, llm, until=2).json()["current_question"]
    llm.script_parts(parts_reply({APPROACH}))
    attempt(owner, session_id, last["id"])
    writer_calls = len(llm.fake.calls)

    done = next_drill_question(owner, session_id)

    assert done.status_code == 200
    assert done.json()["current_question"] is None and done.json()["session"]["status"] == "completed"
    assert len(questions(db, session_id)) == 3
    assert len(llm.fake.calls) == writer_calls
    again = next_drill_question(owner, session_id)
    assert again.status_code == 409 and again.json()["error"]["code"] == "SESSION_NOT_IN_PROGRESS"
    assert attempt(owner, session_id, last["id"]).status_code == 409


def test_another_users_drill_is_404_for_next_and_read(drill, next_drill_question, read_drill, make_user):  # EC20, AC10
    _, session_id, _ = drill
    stranger = make_user(email="other@example.com")

    assert next_drill_question(stranger, session_id).status_code == 404
    assert read_drill(stranger, session_id).status_code == 404


def test_an_interview_is_not_a_drill_for_next_and_read(start_interview, next_drill_question, read_drill, make_user):
    owner = make_user()
    session_id = start_interview(owner).json()["session"]["id"]

    assert next_drill_question(owner, session_id).json()["error"]["code"] == "NOT_A_DRILL"
    assert read_drill(owner, session_id).json()["error"]["code"] == "NOT_A_DRILL"


def test_next_and_read_need_a_signed_in_user(client):
    session_id = uuid.uuid4()

    assert client.post(f"/api/v1/interviews/{session_id}/drill/next").status_code == 401
    assert client.get(f"/api/v1/interviews/{session_id}/drill").status_code == 401


def test_a_drill_in_progress_can_be_resumed(drill, attempt, read_drill, llm):  # AC9
    owner, session_id, question = drill
    llm.script_parts(parts_reply({APPROACH}))
    first = attempt(owner, session_id, question["id"]).json()

    r = read_drill(owner, session_id)

    assert r.status_code == 200
    body = r.json()
    assert body["session"]["practice_style"] == "drill" and body["current_question"]["id"] == question["id"]
    [shown] = body["questions"]
    assert shown["question"]["id"] == question["id"]
    assert (shown["attempts_left"], shown["best_attempt"]) == (MAX_DRILL_ATTEMPTS - 1, 1)
    [stored] = shown["attempts"]
    assert stored == {
        "attempt_number": 1,
        "marked": True,
        "parts": first["parts"],
        "tip": first["tip"],
    }


def test_the_summary_lists_every_question_with_its_attempts_and_best_attempt(drill, attempt, next_drill_question, read_drill, llm):  # AC9, EC18, EC19
    owner, session_id, question = drill
    llm.script_parts(
        parts_reply({APPROACH}),  # question 1, attempt 1: one required part
        parts_reply({APPROACH, STEPS}),  # attempt 2: two, the best
        parts_reply({APPROACH}),  # question 2, attempt 1
        parts_reply({APPROACH}),  # attempt 2: a tie, so the later one is best
        "not json",  # question 3: the only attempt is not marked (two reply tries)
        "not json",
    )
    for _ in range(2):
        attempt(owner, session_id, question["id"])
    q2 = next_drill_question(owner, session_id).json()["current_question"]
    for _ in range(2):
        attempt(owner, session_id, q2["id"])
    q3 = next_drill_question(owner, session_id).json()["current_question"]
    attempt(owner, session_id, q3["id"])
    next_drill_question(owner, session_id)

    body = read_drill(owner, session_id).json()

    assert body["session"]["status"] == "completed" and body["current_question"] is None
    assert [q["question"]["main_number"] for q in body["questions"]] == [1, 2, 3]
    assert [q["best_attempt"] for q in body["questions"]] == [2, 2, None]
    assert [len(q["attempts"]) for q in body["questions"]] == [2, 2, 1]
    assert [q["attempts_left"] for q in body["questions"]] == [0, 0, 0]
    assert body["questions"][2]["attempts"][0]["marked"] is False and body["questions"][2]["attempts"][0]["parts"] is None
    first_parts = body["questions"][0]["attempts"][1]["parts"]
    assert [(p["part"], p["state"]) for p in first_parts] == [
        ("approach", "present"),
        ("steps", "present"),
        ("validation", "missing"),
    ]


def test_a_second_advance_from_the_same_position_loses_the_swap(drill, db):  # EC11: the guarded advance
    _, session_id, _ = drill
    sid = uuid.UUID(session_id)
    repo = InterviewsRepository(db)

    def following(text):
        return InterviewQuestion(position=2, main_number=2, text=text, category="behavioral", question_type="hypothetical")

    assert repo.advance_drill(sid, following("winner"), 1, completes=False) is True
    assert repo.advance_drill(sid, following("loser"), 1, completes=False) is False

    assert [q.text for q in questions(db, session_id) if q.position == 2] == ["winner"]
    assert session_row(db, session_id).current_position == 2


@pytest.mark.parametrize("new_status", ["abandoned", "completed"])
def test_a_drill_that_is_not_in_progress_cannot_be_advanced(drill, db, new_status):
    _, session_id, _ = drill
    sid = uuid.UUID(session_id)
    db.get(InterviewSession, sid).status = new_status
    db.commit()

    assert InterviewsRepository(db).advance_drill(sid, None, 1, completes=True) is False

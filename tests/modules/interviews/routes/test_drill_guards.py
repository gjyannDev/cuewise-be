"""AF4a step 7: a drill is refused by the realistic answer and feedback paths (AFP1: the live token is issued), and shows up in the history list.

Seam: the HTTP endpoints with the scripted LLM fakes; the stored rows are read back where a guard must change nothing.
"""

import pytest
from sqlalchemy import func, select

from app.modules.interviews.constants.interviews_formats import FormatPart
from app.modules.interviews.dependencies.models.interviews_model import (
    InterviewFeedback,
    InterviewMessage,
)
from tests.modules.interviews.conftest import parts_reply

INTERVIEWS = "/api/v1/interviews"


def code(response) -> str:
    return response.json()["error"]["code"]


def complete_drill(
    owner, session_id, question, attempt, next_drill_question, llm
) -> None:
    """Answer once per question and move on until the drill is completed."""
    llm.script_parts(*[parts_reply({FormatPart.approach})] * 3)
    for _ in range(3):
        assert attempt(owner, session_id, question["id"]).status_code == 201
        response = next_drill_question(owner, session_id)
        assert response.status_code == 200
        question = response.json()["current_question"]


def count(db, model) -> int:
    db.expire_all()
    return db.scalar(select(func.count()).select_from(model))


# --- EC16: the realistic answer endpoints ---


def test_a_realistic_answer_to_a_drill_is_refused_before_any_model_call(
    drill, answer, llm, db
):  # EC16
    owner, session_id, question = drill
    calls = len(llm.fake.calls)

    r = answer(owner, session_id, question["id"])

    assert r.status_code == 409 and code(r) == "DRILL_SESSION"
    assert len(llm.fake.calls) == calls and not llm.decide.calls
    assert count(db, InterviewMessage) == 0


def test_a_streamed_answer_to_a_drill_is_refused_as_plain_http(
    client, auth_header, drill, llm, db
):  # EC16
    owner, session_id, question = drill
    calls = len(llm.fake.calls)

    r = client.post(
        f"{INTERVIEWS}/{session_id}/messages/stream",
        json={"question_id": question["id"], "answer": "I would test it first."},
        headers=auth_header(owner),
    )

    assert r.status_code == 409 and code(r) == "DRILL_SESSION"
    assert r.headers["content-type"].startswith("application/json")
    assert len(llm.fake.calls) == calls
    assert count(db, InterviewMessage) == 0


# --- EC17: feedback ---


def test_feedback_for_a_drill_in_progress_is_refused(
    client, auth_header, drill, llm, db
):  # EC17
    owner, session_id, _ = drill
    calls = len(llm.fake.calls)

    r = client.post(f"{INTERVIEWS}/{session_id}/feedback", headers=auth_header(owner))

    assert r.status_code == 409 and code(r) == "DRILL_SESSION"
    assert len(llm.fake.calls) == calls
    assert count(db, InterviewFeedback) == 0


def test_feedback_for_a_completed_drill_is_refused_and_none_exists(
    client, auth_header, drill, attempt, next_drill_question, llm, db
):  # EC17
    owner, session_id, question = drill
    complete_drill(owner, session_id, question, attempt, next_drill_question, llm)
    calls = len(llm.fake.calls) + len(llm.parts.calls)

    posted = client.post(
        f"{INTERVIEWS}/{session_id}/feedback", headers=auth_header(owner)
    )
    read = client.get(f"{INTERVIEWS}/{session_id}/feedback", headers=auth_header(owner))

    assert posted.status_code == 409 and code(posted) == "DRILL_SESSION"
    assert read.status_code == 404
    assert len(llm.fake.calls) + len(llm.parts.calls) == calls
    assert count(db, InterviewFeedback) == 0


# --- EC-L1 (AFP1: lifted for the token, kept for answers and feedback): live voice ---


def test_the_owner_of_a_drill_in_progress_gets_a_live_token_and_the_agent_is_dispatched(
    live_token, drill, live
):  # AFP1 AC1
    owner, session_id, _ = drill

    r = live_token(owner, session_id)

    assert r.status_code == 200
    assert live.dispatcher.rooms == [session_id]


def test_a_live_token_for_a_completed_drill_is_refused_without_a_dispatch(
    live_token, drill, attempt, next_drill_question, llm, live
):  # AFP1 EC10
    owner, session_id, question = drill
    complete_drill(owner, session_id, question, attempt, next_drill_question, llm)

    r = live_token(owner, session_id)

    assert r.status_code == 409 and code(r) == "SESSION_NOT_IN_PROGRESS"
    assert live.dispatcher.rooms == []


def test_a_strangers_live_token_request_for_a_drill_is_still_a_404(
    live_token, drill, make_user, live
):  # EC-L1
    _, session_id, _ = drill
    stranger = make_user(email="stranger@example.com")

    assert live_token(stranger, session_id).status_code == 404


# --- EC25: the history list ---


def history(client, auth_header, user):
    return client.get(INTERVIEWS, headers=auth_header(user))


def test_the_history_lists_drills_and_interviews_with_their_style(
    client, auth_header, make_user, start_drill, start_interview
):  # EC25
    owner = make_user()
    interview = start_interview(owner, question_count=3).json()["session"]["id"]
    drill_id = start_drill(owner, drill_type="design").json()["session"]["id"]

    items = {i["id"]: i for i in history(client, auth_header, owner).json()["items"]}

    assert set(items) == {interview, drill_id}
    assert (
        items[interview]["practice_style"] == "interview"
        and items[interview]["drill_type"] is None
    )
    assert (
        items[drill_id]["practice_style"] == "drill"
        and items[drill_id]["drill_type"] == "design"
    )
    assert items[drill_id]["question_count"] == 3


def test_a_drills_answered_count_is_the_questions_with_an_attempt(
    client, auth_header, drill, attempt, next_drill_question, llm
):  # EC25
    owner, session_id, question = drill
    llm.script_parts(*[parts_reply({FormatPart.approach})] * 4)

    def answered() -> int:
        [item] = history(client, auth_header, owner).json()["items"]
        return item["answered_count"]

    assert answered() == 0
    assert attempt(owner, session_id, question["id"]).status_code == 201
    assert attempt(owner, session_id, question["id"]).status_code == 201
    assert answered() == 1  # two attempts on one question count once
    second = next_drill_question(owner, session_id).json()["current_question"]
    assert answered() == 1  # moved on, not yet answered
    assert attempt(owner, session_id, second["id"]).status_code == 201
    assert answered() == 2


def test_a_completed_drills_count_is_the_questions_attempted_not_the_question_count(
    client, auth_header, drill, attempt, next_drill_question, llm
):  # EC25
    owner, session_id, question = drill
    complete_drill(owner, session_id, question, attempt, next_drill_question, llm)

    [item] = history(client, auth_header, owner).json()["items"]

    assert item["status"] == "completed" and item["answered_count"] == 3


@pytest.mark.parametrize("answered_questions", [0, 1])
def test_an_interviews_answered_count_is_unchanged(
    client, auth_header, make_user, start_interview, answer, llm, answered_questions
):  # AC13
    owner = make_user()
    created = start_interview(owner, question_count=3).json()
    llm.script_decide()
    if answered_questions:
        assert (
            answer(
                owner, created["session"]["id"], created["current_question"]["id"]
            ).status_code
            == 201
        )

    [item] = history(client, auth_header, owner).json()["items"]

    assert item["practice_style"] == "interview"
    assert item["answered_count"] == answered_questions


def test_a_drill_of_another_user_is_not_listed(
    client, auth_header, drill, make_user
):  # EC25
    stranger = make_user(email="stranger@example.com")

    assert history(client, auth_header, stranger).json()["items"] == []

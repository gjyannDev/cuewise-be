"""AF3a: `show_format_hint` is display only. The interviewer and feedback calls get the same messages with it on and off.

Seam: the HTTP endpoints with the scripted LLM, reading the messages each fake model recorded.
"""

import uuid

import pytest

from app.modules.interviews.constants.interviews_formats import QuestionType
from app.modules.interviews.dependencies.models.interviews_model import InterviewSession
from app.modules.interviews.utils import interviews_plan_utils
from tests.modules.interviews.routes.test_feedback_typed import (
    score_json,
    url,
    write_text,
)

FIXED_SEED = uuid.UUID("01a28734-d4b2-76a4-9b1c-55bbcd1c2632")


@pytest.fixture(autouse=True)
def same_plan_for_every_session(monkeypatch):
    """The mix of types is seeded by the session id; pin it so two sessions plan the same questions."""
    real = interviews_plan_utils.plan_questions
    pinned = lambda interview_type, count, _seed: real(interview_type, count, FIXED_SEED)
    for module in (
        "interviews_service",
        "interviews_answer_service",
        "interviews_feedback_service",
    ):
        monkeypatch.setattr(f"app.modules.interviews.services.{module}.plan_questions", pinned)


def contents(calls):
    return [[message.content for message in call] for call in calls]


def test_the_interviewer_gets_the_same_messages_with_the_hint_on_and_off(
    start_interview, make_user, answer, llm, reply_json
):  # AF3a AC5, EC13
    seen = {}
    for flag in (False, True):
        # Scripting replaces the fake, so each run records its own calls, with the same question text in both.
        llm.script(reply_json("First question?"), reply_json("Second question?"))
        owner = make_user(email=f"hint-{flag}@example.com")
        created = start_interview(owner, interview_type="mixed", question_count=3, show_format_hint=flag).json()
        answer(owner, created["session"]["id"], created["current_question"]["id"])
        seen[flag] = contents(llm.fake.calls)

    assert len(seen[False]) == 2
    assert seen[False] == seen[True]


def test_the_score_and_write_calls_get_the_same_messages_with_the_hint_on_and_off(
    client, auth_header, make_user, typed_interview, llm, db
):  # AF3a AC5, EC13
    types = [QuestionType.hypothetical, QuestionType.story]
    seen = {}
    for flag in (False, True):
        owner = make_user(email=f"fb-{flag}@example.com")
        llm.script_score(score_json(types))
        llm.script_write(write_text(2))
        session_id = typed_interview(owner, types)
        db.get(InterviewSession, session_id).show_format_hint = flag
        db.commit()

        assert client.post(url(session_id), headers=auth_header(owner)).status_code == 201

        seen[flag] = (contents(llm.score.calls), contents(llm.write.calls))

    assert seen[False][0] and seen[False][1]
    assert seen[False] == seen[True]

"""AF2 end to end: feedback for a typed interview uses feedback_score_v4 and rubric v2; an interview without types
(older ones, custom ones) keeps v3 and rubric v1 (test_feedback_endpoint.py covers that path)."""

import json
import uuid

import pytest
from sqlalchemy import select

from app.modules.interviews.ai.calls.interviews_feedback import WriteText
from app.modules.interviews.constants.interviews_constants import (
    FEEDBACK_RUBRIC_V2_VERSION,
    FeedbackStatus,
    MessageRole,
    QuestionKind,
)
from app.modules.interviews.constants.interviews_formats import (
    TYPE_CATEGORY,
    TYPE_CRITERIA,
    QuestionType,
)
from app.modules.interviews.dependencies.models.interviews_model import (
    InterviewFeedback,
    InterviewMessage,
    InterviewQuestion,
    InterviewSession,
)

QUOTE = "reproduce the failure in staging first"
ANSWER = f"I would {QUOTE}, then read the logs around the first error, and add a test that fails the same way."
EMPTY = "Not sure."


def url(session_id):
    return f"/api/v1/interviews/{session_id}/feedback"


@pytest.fixture
def typed_interview(db):
    def _make(user, types, answers=None):
        answers = answers or [ANSWER] * len(types)
        session = InterviewSession(
            id=uuid.uuid7(),
            user_id=user.id,
            role="backend",
            level="junior",
            interview_type="mixed",
            question_count=len(types),
            status="completed",
            mode="generated",
        )
        db.add(session)
        db.flush()
        for number, (question_type, answer) in enumerate(zip(types, answers, strict=True), start=1):
            question = InterviewQuestion(
                id=uuid.uuid7(),
                session_id=session.id,
                position=number,
                main_number=number,
                kind=QuestionKind.main,
                text=f"Typed question {number}?",
                category=TYPE_CATEGORY[question_type].value,
                question_type=question_type.value,
            )
            db.add(question)
            db.flush()
            db.add(
                InterviewMessage(
                    session_id=session.id, question_id=question.id, role=MessageRole.candidate, content=answer
                )
            )
        session.current_position = len(types)
        db.commit()
        return session.id

    return _make


def score_json(types):
    questions = [
        {
            "main_number": number,
            "scores": {c.value: 4 for c in TYPE_CRITERIA[question_type]},
            "evidence": [
                {"criterion": TYPE_CRITERIA[question_type][0].value, "quote": QUOTE, "reason": "States the first step."}
            ],
        }
        for number, question_type in enumerate(types, start=1)
    ]
    return json.dumps({"enough_evidence": True, "questions": questions})


def write_text(count):
    return WriteText(
        "You gave clear plans.",
        ("You started with a check.", "You named a test."),
        ("Say how you would roll back.", "Name one alternative."),
        ("Practise a rollback answer.",),
        {n: f"Good plan for question {n}." for n in range(1, count + 1)},
    ).render()


@pytest.fixture
def owner(make_user):
    return make_user()


def test_a_typed_interview_is_scored_on_each_types_criteria_with_v4_and_rubric_v2(
    client, auth_header, owner, typed_interview, llm, db
):  # AC2
    types = [QuestionType.hypothetical, QuestionType.story]
    llm.script_score(score_json(types))
    llm.script_write(write_text(2))
    session_id = typed_interview(owner, types)

    r = client.post(url(session_id), headers=auth_header(owner))

    assert r.status_code == 201
    body = r.json()
    assert body["rubric_version"] == FEEDBACK_RUBRIC_V2_VERSION
    assert list(body["questions"][0]["scores"]) == [c.value for c in TYPE_CRITERIA[QuestionType.hypothetical]]
    assert "judgment" in body["questions"][0]["scores"] and "ownership" not in body["questions"][0]["scores"]
    assert list(body["questions"][1]["scores"]) == [c.value for c in TYPE_CRITERIA[QuestionType.story]]
    db.expire_all()
    stored = db.scalar(select(InterviewFeedback).where(InterviewFeedback.session_id == session_id))
    assert stored.status == FeedbackStatus.generated
    assert stored.rubric_version == FEEDBACK_RUBRIC_V2_VERSION
    assert stored.score_prompt_version == "feedback_score_v4" and stored.write_prompt_version == "feedback_write_v2"


def test_the_write_call_is_told_each_questions_type(client, auth_header, owner, typed_interview, llm):  # AC6
    types = [QuestionType.hypothetical, QuestionType.opinion]
    llm.script_score(score_json(types))
    llm.script_write(write_text(2))

    r = client.post(url(typed_interview(owner, types)), headers=auth_header(owner))

    assert r.status_code == 201
    user_text = "\n".join(m.content for m in llm.write.calls[0] if m.role == "user")
    assert "Main question 1 (behavioral, hypothetical)" in user_text
    assert "Main question 2 (behavioral, opinion)" in user_text


def test_a_score_reply_with_another_types_criteria_is_retried_then_the_feedback_fails(
    client, auth_header, owner, typed_interview, llm, db
):  # AC4, EC4
    types = [QuestionType.hypothetical]
    wrong = json.dumps(
        {
            "enough_evidence": True,
            "questions": [
                {
                    "main_number": 1,
                    "scores": {"structure": 4, "specificity": 4, "ownership": 4, "outcome": 4},
                    "evidence": [{"criterion": "structure", "quote": QUOTE, "reason": "x"}],
                }
            ],
        }
    )
    score = llm.script_score(wrong, wrong)
    llm.script_write(write_text(1))
    session_id = typed_interview(owner, types)

    r = client.post(url(session_id), headers=auth_header(owner))

    assert r.status_code >= 400
    assert len(score.calls) == 2
    db.expire_all()
    stored = db.scalar(select(InterviewFeedback).where(InterviewFeedback.session_id == session_id))
    assert stored.status == FeedbackStatus.failed


def test_a_typed_interview_with_no_real_answers_makes_no_score_call(
    client, auth_header, owner, typed_interview, llm, db
):  # EC11
    types = [QuestionType.opinion, QuestionType.story]
    session_id = typed_interview(owner, types, answers=[EMPTY, EMPTY])

    r = client.post(url(session_id), headers=auth_header(owner))

    assert r.status_code == 201 and r.json()["enough_evidence"] is False
    assert llm.score.calls == [] and llm.write.calls == []
    db.expire_all()
    stored = db.scalar(select(InterviewFeedback).where(InterviewFeedback.session_id == session_id))
    assert stored.rubric_version == FEEDBACK_RUBRIC_V2_VERSION

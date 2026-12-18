"""AF3 step 6 end to end: after the score is stored, each typed thread with an answer is marked and the marks are stored in
the feedback JSON; marking never fails the feedback (scripted LLM fakes, interviews inserted as stored rows)."""

import json
import uuid
from datetime import UTC, datetime, timedelta
from types import SimpleNamespace

import pytest
from sqlalchemy import select

from app.main import app
from app.modules.interviews.ai.calls.interviews_feedback import StoredResult
from app.modules.interviews.constants.interviews_constants import (
    CATEGORY_CRITERIA,
    FeedbackStatus,
    InterviewType,
    MessageRole,
    QuestionKind,
)
from app.modules.interviews.constants.interviews_formats import (
    FORMAT_PARTS,
    TYPE_CATEGORY,
    TYPE_CRITERIA,
    FormatPart,
    LensTip,
    PartState,
    QuestionType,
    VariantHint,
)
from app.modules.interviews.dependencies.interviews_shared_dependencies import get_now
from app.modules.interviews.dependencies.models.interviews_model import (
    InterviewFeedback,
    InterviewMessage,
    InterviewQuestion,
    InterviewSession,
)
from app.modules.interviews.utils.interviews_plan_utils import plan_questions
from tests.modules.interviews.routes.test_feedback_typed import (
    QUOTE,
    score_json,
    write_text,
)

ANSWER = f"I would {QUOTE}, then read the logs around the first error, and add a test that fails the same way."
COUNT = 10  # two blocks of the five types: the second story is asked from the challenge lens
START = datetime(2026, 11, 5, 10, 0, tzinfo=UTC)


def url(session_id):
    return f"/api/v1/interviews/{session_id}/feedback"


@pytest.fixture
def owner(make_user):
    return make_user()


@pytest.fixture
def wall():
    state = SimpleNamespace(now=START)
    app.dependency_overrides[get_now] = lambda: lambda: state.now
    yield state
    app.dependency_overrides.pop(get_now, None)


@pytest.fixture
def interview(db):
    """A completed mixed interview of COUNT questions whose types follow the app's own plan; `answers` maps a main
    number to its answers (main, then follow-ups), default one real answer each."""

    def _make(user, *, typed=True, answers=None):
        answers = answers or {}
        session_id = uuid.uuid7()
        plan = plan_questions(InterviewType.mixed, COUNT, session_id)
        db.add(
            InterviewSession(
                id=session_id,
                user_id=user.id,
                role="backend",
                level="junior",
                interview_type="mixed",
                question_count=COUNT,
                status="completed",
                mode="generated",
            )
        )
        db.flush()
        position = 0
        for number, planned in enumerate(plan, start=1):
            main_id = None
            for turn, answer in enumerate(answers.get(number, [ANSWER])):
                position += 1
                question = InterviewQuestion(
                    id=uuid.uuid7(),
                    session_id=session_id,
                    position=position,
                    main_number=number,
                    kind=QuestionKind.main if turn == 0 else QuestionKind.follow_up,
                    parent_question_id=main_id,
                    text=f"Main question {number}?" if turn == 0 else f"Follow-up on {number}?",
                    category=TYPE_CATEGORY[planned.question_type].value,
                    question_type=planned.question_type.value if typed else None,
                )
                main_id = main_id or question.id
                db.add(question)
                db.flush()
                db.add(
                    InterviewMessage(
                        session_id=session_id, question_id=question.id, role=MessageRole.candidate, content=answer
                    )
                )
        db.commit()
        return session_id, plan

    return _make


def parts_reply(question_type: QuestionType, present: set[FormatPart] = frozenset()) -> str:
    return json.dumps(
        {
            "parts": [
                {"part": s.part.value, "present": s.part in present, "quote": QUOTE if s.part in present else None}
                for s in FORMAT_PARTS[question_type]
            ]
        }
    )


def types_of(plan) -> list[QuestionType]:
    return [p.question_type for p in plan]


def script_all(llm, plan, present=frozenset({FormatPart.context, FormatPart.approach, FormatPart.point, FormatPart.what})):
    llm.script_parts(*(parts_reply(t, present) for t in types_of(plan)))


def stored(db, session_id) -> StoredResult:
    db.expire_all()
    row = db.scalar(select(InterviewFeedback).where(InterviewFeedback.session_id == session_id))
    return StoredResult.model_validate(row.result)


def run(client, auth_header, owner, llm, plan):
    llm.script_score(score_json(types_of(plan)))
    llm.script_write(write_text(COUNT))
    return plan


def test_every_typed_thread_with_an_answer_is_marked_and_stored_in_the_types_order(
    client, auth_header, owner, interview, llm, db
):  # AC1
    session_id, plan = interview(owner)
    run(client, auth_header, owner, llm, plan)
    script_all(llm, plan)

    r = client.post(url(session_id), headers=auth_header(owner))

    assert r.status_code == 201 and len(llm.parts.calls) == COUNT
    first = r.json()["questions"][0]  # AC14: the API carries the type, the labelled parts and (for a story) the tip
    assert first["question_type"] == plan[0].question_type.value
    assert all(p["label"] and p["state"] in ("present", "missing") for p in first["format_parts"])
    for question, planned in zip(stored(db, session_id).questions, plan, strict=True):
        assert [p.part for p in question.format_parts] == [s.part for s in FORMAT_PARTS[planned.question_type]]
        assert {p.state for p in question.format_parts} <= {PartState.present, PartState.missing}
        assert all((p.quote == QUOTE) == (p.state is PartState.present) for p in question.format_parts)


def test_a_failed_marking_still_returns_generated_with_scores_and_text(client, auth_header, owner, interview, llm, db):  # AC5, EC5
    session_id, plan = interview(owner)
    run(client, auth_header, owner, llm, plan)  # parts unscripted: every marking reply is invalid

    r = client.post(url(session_id), headers=auth_header(owner))

    assert r.status_code == 201 and r.json()["status"] == "generated" and r.json()["summary"]
    result = stored(db, session_id)
    assert all(q.format_parts is None and q.lens_tip is None for q in result.questions)
    assert all(q.scores for q in result.questions)


def test_one_failed_thread_does_not_cost_the_others_their_marks(client, auth_header, owner, interview, llm, db):  # EC14
    session_id, plan = interview(owner)
    run(client, auth_header, owner, llm, plan)
    llm.script_parts("not json", "not json", *(parts_reply(t) for t in types_of(plan)[1:]))

    assert client.post(url(session_id), headers=auth_header(owner)).status_code == 201

    questions = stored(db, session_id).questions
    assert questions[0].format_parts is None
    assert all(q.format_parts for q in questions[1:])


def test_an_untyped_interview_makes_no_marking_call_and_stores_no_breakdown(client, auth_header, owner, interview, llm, db):  # AC8, EC1
    session_id, plan = interview(owner, typed=False)
    llm.script_score(
        json.dumps(
            {
                "enough_evidence": True,
                "questions": [
                    {
                        "main_number": n,
                        "scores": {c.value: 3 for c in CATEGORY_CRITERIA[TYPE_CATEGORY[t]]},
                        "evidence": [
                            {
                                "criterion": CATEGORY_CRITERIA[TYPE_CATEGORY[t]][0].value,
                                "quote": QUOTE,
                                "reason": "Names the first step.",
                            }
                        ],
                    }
                    for n, t in enumerate(types_of(plan), start=1)
                ],
            }
        )
    )
    llm.script_write(write_text(COUNT))

    r = client.post(url(session_id), headers=auth_header(owner))

    assert llm.parts.calls == []
    assert all(q["question_type"] is None and q["format_parts"] is None for q in r.json()["questions"])
    row = db.scalar(select(InterviewFeedback).where(InterviewFeedback.session_id == session_id))
    assert row.status == FeedbackStatus.generated
    assert all(not q.get("format_parts") for q in row.result["questions"])


def test_a_follow_up_answer_is_read_with_the_main_answer(client, auth_header, owner, interview, llm, db):  # AC4
    follow_up = "To check it worked I would watch the error dashboard for a day and keep a rollback ready."
    session_id, plan = interview(owner, answers={2: [ANSWER, follow_up]})
    run(client, auth_header, owner, llm, plan)
    llm.script_parts(*(parts_reply(t) for t in types_of(plan)))

    client.post(url(session_id), headers=auth_header(owner))

    second = llm.parts.calls[1][-1].content
    assert follow_up in second and ANSWER in second


def test_the_story_tip_is_stored_for_a_challenge_story_without_an_obstacle(client, auth_header, owner, interview, llm, db):  # AC10
    session_id, plan = interview(owner)
    run(client, auth_header, owner, llm, plan)
    llm.script_parts(*(parts_reply(t, {FormatPart.context} if t is QuestionType.story else set()) for t in types_of(plan)))

    client.post(url(session_id), headers=auth_header(owner))

    tips = {
        q.main_number: q.lens_tip
        for q in stored(db, session_id).questions
        if q.question_type is QuestionType.story
    }
    expected = {
        n: {VariantHint.challenge: LensTip.soar, VariantHint.failure: LensTip.share}.get(p.variant)
        for n, p in enumerate(plan, start=1)
        if p.question_type is QuestionType.story
    }
    assert tips == expected and LensTip.soar in tips.values()


def test_no_answer_or_quote_text_reaches_the_logs(client, auth_header, owner, interview, llm, app_logs):  # AC14
    session_id, plan = interview(owner)
    run(client, auth_header, owner, llm, plan)
    script_all(llm, plan)

    client.post(url(session_id), headers=auth_header(owner))

    logged = " ".join(r.getMessage() for r in app_logs.records)
    assert QUOTE not in logged and "read the logs around" not in logged
    assert "feedback_summary" in logged


def old_result(count: int) -> dict:
    return {
        "questions": [
            {
                "main_number": n,
                "category": "behavioral",
                "question": f"Main question {n}?",
                "scores": {"structure": 4, "specificity": 4, "ownership": 4, "outcome": 4},
                "evidence": [{"criterion": "structure", "quote": QUOTE, "reason": "Names the change."}],
                "note": None,
            }
            for n in range(1, count + 1)
        ],
        "summary": None,
        "strengths": [],
        "improvements": [],
        "next_steps": [],
    }


def test_a_result_stored_before_af3_reads_without_the_new_fields():  # AC9, EC2
    result = StoredResult.model_validate(old_result(2))

    assert all(q.format_parts is None and q.lens_tip is None for q in result.questions)


def test_a_retry_reuses_a_stored_breakdown_and_marks_only_the_threads_without_one(
    client, auth_header, owner, interview, llm, db, wall
):  # AC9, EC13
    session_id, plan = interview(owner)
    result = {
        "questions": [
            {
                "main_number": n,
                "category": TYPE_CATEGORY[p.question_type].value,
                "question_type": p.question_type.value,
                "question": f"Main question {n}?",
                "scores": {"structure": 4},
                "evidence": [],
                "note": None,
            }
            for n, p in enumerate(plan, start=1)
        ],
    }
    first_part = FORMAT_PARTS[plan[0].question_type][0].part.value
    result["questions"][0]["format_parts"] = [{"part": first_part, "state": "present", "quote": QUOTE}]
    for q, p in zip(result["questions"], plan, strict=True):
        q["scores"] = {c.value: 4 for c in TYPE_CRITERIA[p.question_type]}
    db.add(
        InterviewFeedback(
            session_id=session_id,
            status="generating",
            rubric_version="feedback_rubric_v2",
            enough_evidence=True,
            overall=4.0,
            result=result,
            started_at=START - timedelta(seconds=91),
        )
    )
    db.commit()
    llm.script_write(write_text(COUNT))
    llm.script_parts(*(parts_reply(t) for t in types_of(plan)[1:]))

    r = client.post(url(session_id), headers=auth_header(owner))

    assert r.status_code == 201 and llm.score.calls == []
    assert len(llm.parts.calls) == COUNT - 1
    questions = stored(db, session_id).questions
    assert [p.part.value for p in questions[0].format_parts] == [first_part]  # kept as it was stored
    assert all(q.format_parts for q in questions[1:])
    assert stored(db, session_id).summary

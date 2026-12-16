"""AF2 step 7b: the answer turn hands the decide call the CURRENT thread's planned type (not the next question's).

Seam: the HTTP endpoints with the scripted LLM, reading the stored rows.
"""

import json
import uuid

from sqlalchemy import select

from app.modules.interviews.constants.interviews_constants import (
    FollowUpGap,
    InterviewType,
)
from app.modules.interviews.dependencies.models.interviews_model import (
    InterviewQuestion,
    InterviewSession,
)
from app.modules.interviews.utils.interviews_plan_utils import plan_questions
from app.modules.interviews.utils.interviews_type_rules_utils import allowed_gaps


def rows(db, session_id):
    query = select(InterviewQuestion).where(InterviewQuestion.session_id == uuid.UUID(session_id))
    return db.scalars(query.order_by(InterviewQuestion.position)).all()


def plan_of(db, created):
    session = db.get(InterviewSession, uuid.UUID(created["session"]["id"]))
    return plan_questions(InterviewType(session.interview_type), session.question_count, session.id)


def start_mixed(start_interview, owner):
    return start_interview(owner, interview_type="mixed", question_count=5).json()


def illegal_gap(entry) -> str:
    allowed = allowed_gaps(entry.question_type, entry.variant)
    return next(gap.value for gap in FollowUpGap if gap not in allowed)


def test_a_typed_turn_decides_with_v2_and_the_threads_type(
    start_interview, make_user, answer, llm, reply_json, decision_json, db
):  # AC7
    llm.script(reply_json(), json.dumps({"question": "And what did you learn?"}))
    llm.script_decide(decision_json("follow_up", "partial_answer"))
    owner = make_user()
    created = start_mixed(start_interview, owner)
    thread_type = plan_of(db, created)[0].question_type

    answer(owner, created["session"]["id"], created["current_question"]["id"])

    _, follow_up = rows(db, created["session"]["id"])
    assert follow_up.decision_prompt_version == "follow_up_decision_v2"
    assert f"This question's type: {thread_type.value}." in llm.decide.calls[-1][-1].content


def test_a_gap_the_threads_type_may_not_name_is_a_failed_decision(
    start_interview, make_user, answer, llm, decision_json, db, app_logs
):  # EC6: same outcome as any decision that breaks its contract: 503, nothing saved, the answer can be sent again
    owner = make_user()
    created = start_mixed(start_interview, owner)
    gap = illegal_gap(plan_of(db, created)[0])
    llm.script_decide(decision_json("follow_up", gap), decision_json("follow_up", gap))

    r = answer(owner, created["session"]["id"], created["current_question"]["id"])

    assert r.status_code == 503
    assert "fallback=decide_failed" in "\n".join(rec.getMessage() for rec in app_logs.records)
    assert len(rows(db, created["session"]["id"])) == 1


def test_an_untyped_interview_decides_with_v1_and_cannot_use_a_new_gap(
    start_interview, make_user, answer, llm, decision_json, db
):  # AC3, EC8
    owner = make_user()
    created = start_mixed(start_interview, owner)
    [first] = rows(db, created["session"]["id"])
    first.question_type = None  # as a row from before AF1
    db.commit()
    llm.script_decide(decision_json("follow_up", "no_approach"), decision_json("follow_up", "no_approach"))

    r = answer(owner, created["session"]["id"], created["current_question"]["id"])

    assert r.status_code == 503
    assert "This question's type" not in llm.decide.calls[-1][-1].content

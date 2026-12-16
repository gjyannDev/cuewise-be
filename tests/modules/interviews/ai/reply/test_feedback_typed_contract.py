"""AF2: a typed thread is scored on its type's criteria (feedback_rubric_v2), an untyped one on its category's."""

import json
import uuid

import pytest

from app.modules.interviews.ai.calls.interviews_feedback import (
    FeedbackThread,
    QuestionScore,
    StoredResult,
    ThreadTurn,
    build_threads,
    parse_score_reply,
    stored_scores,
    template_text,
)
from app.modules.interviews.ai.reply.interviews_reply import InvalidReplyError
from app.modules.interviews.constants.interviews_constants import (
    CATEGORY_CRITERIA,
    Criterion,
    MessageRole,
    QuestionCategory,
    QuestionKind,
)
from app.modules.interviews.constants.interviews_formats import (
    TYPE_CRITERIA,
    QuestionType,
)
from app.modules.interviews.dependencies.models.interviews_model import (
    InterviewMessage,
    InterviewQuestion,
)

ANSWER = "First I would reproduce the failure in staging, then read the logs around the first error."
B = QuestionCategory.behavioral


def typed_thread(question_type=QuestionType.hypothetical, answer=ANSWER):
    turn = ThreadTurn("What would you do?", answer, QuestionKind.main)
    return FeedbackThread(1, B, "What would you do?", (turn,), question_type)


def reply_for(criteria, quote="reproduce the failure in staging", evidence_criterion=None):
    first = evidence_criterion or criteria[0]
    return json.dumps(
        {
            "enough_evidence": True,
            "questions": [
                {
                    "main_number": 1,
                    "scores": {c.value: 4 for c in criteria},
                    "evidence": [{"criterion": first.value, "quote": quote, "reason": "Starts with a check."}],
                }
            ],
        }
    )


def reason_of(call):
    with pytest.raises(InvalidReplyError) as raised:
        call()
    return raised.value.reason


@pytest.mark.parametrize("question_type", list(QuestionType))
def test_a_typed_thread_needs_exactly_its_types_criteria(question_type):
    criteria = list(TYPE_CRITERIA[question_type])
    result = parse_score_reply(reply_for(criteria), [typed_thread(question_type)])
    assert list(result.questions[0].scores) == criteria


def test_a_hypothetical_reply_with_a_story_criterion_is_invalid():  # EC4
    criteria = [*TYPE_CRITERIA[QuestionType.hypothetical][:3], Criterion.ownership]
    assert reason_of(lambda: parse_score_reply(reply_for(criteria), [typed_thread()])) == "criteria"


def test_a_hypothetical_reply_missing_judgment_is_invalid():  # EC4
    criteria = [c for c in TYPE_CRITERIA[QuestionType.hypothetical] if c is not Criterion.judgment]
    assert reason_of(lambda: parse_score_reply(reply_for(criteria), [typed_thread()])) == "criteria"


def test_a_typed_thread_cannot_be_scored_with_its_categorys_v1_criteria():
    criteria = list(CATEGORY_CRITERIA[B])
    assert reason_of(lambda: parse_score_reply(reply_for(criteria), [typed_thread()])) == "criteria"


def test_evidence_must_name_a_criterion_of_the_type():
    criteria = list(TYPE_CRITERIA[QuestionType.hypothetical])
    raw = reply_for(criteria, evidence_criterion=Criterion.ownership)
    assert reason_of(lambda: parse_score_reply(raw, [typed_thread()])) == "evidence_criterion"


def test_an_untyped_thread_is_checked_by_category_as_before():
    thread = typed_thread(question_type=None)
    criteria = list(CATEGORY_CRITERIA[B])
    assert list(parse_score_reply(reply_for(criteria), [thread]).questions[0].scores) == criteria
    judgment_set = list(TYPE_CRITERIA[QuestionType.hypothetical])
    assert reason_of(lambda: parse_score_reply(reply_for(judgment_set), [thread])) == "criteria"


def _rows(main_type, follow_up_type, session_id):
    return [
        InterviewQuestion(
            id=uuid.uuid7(),
            session_id=session_id,
            position=position,
            main_number=1,
            kind=kind,
            text=f"Q{position}?",
            category="behavioral",
            question_type=question_type,
        )
        for position, kind, question_type in [
            (1, QuestionKind.main, main_type),
            (2, QuestionKind.follow_up, follow_up_type),
        ]
    ]


def test_a_thread_takes_its_type_from_the_main_question_and_follow_ups_share_it():  # EC10
    session_id = uuid.uuid7()
    rows = _rows("hypothetical", "hypothetical", session_id)
    messages = [
        InterviewMessage(session_id=session_id, question_id=q.id, role=MessageRole.candidate, content="A")
        for q in rows
    ]
    threads = build_threads(rows, messages)
    assert len(threads) == 1
    assert threads[0].question_type is QuestionType.hypothetical
    assert len(threads[0].turns) == 2


def test_an_untyped_main_question_gives_an_untyped_thread():
    session_id = uuid.uuid7()
    rows = _rows(None, None, session_id)
    assert build_threads(rows, [])[0].question_type is None


def test_stored_scores_keep_the_type_and_old_stored_rows_still_load():  # EC3
    thread = typed_thread()
    criteria = list(TYPE_CRITERIA[QuestionType.hypothetical])
    score = QuestionScore(1, {c: 4 for c in criteria}, ())
    stored = stored_scores([thread], [score])
    assert stored.questions[0].question_type is QuestionType.hypothetical

    old = {
        "questions": [
            {
                "main_number": 1,
                "category": "behavioral",
                "question": "Tell me about a time you led.",
                "scores": {"structure": 3, "specificity": 3, "ownership": 3, "outcome": 3},
                "evidence": [],
            }
        ]
    }
    assert StoredResult.model_validate(old).questions[0].question_type is None


def test_the_template_text_names_the_new_criteria_in_words():  # AC6
    scores = {Criterion.structure: 4, Criterion.judgment: 2, Criterion.trade_offs: 4, Criterion.clarity: 4}
    rendered = template_text([QuestionScore(1, scores, ())], 3.5).render()

    assert "judgment" in rendered.lower()
    assert "trade_offs" not in rendered

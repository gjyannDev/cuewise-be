"""The planned question type reaches the interviewer through the status block (AF1 step 3; AC9)."""

from app.modules.interviews.ai.context.interviews_context import (
    InterviewerInputs,
    build_context_manager,
)
from app.modules.interviews.constants.interviews_constants import (
    INTERVIEWER_TASK,
    FollowUpAction,
    FollowUpGap,
    InterviewType,
    JobRole,
    Level,
)
from app.modules.interviews.constants.interviews_formats import (
    QuestionType,
    VariantHint,
)
from app.modules.interviews.utils.interviews_plan_utils import PlannedQuestion
from app.modules.interviews.utils.interviews_utils import QuestionTurn

CONTEXT = build_context_manager()


def turn(i: int) -> QuestionTurn:
    return QuestionTurn(
        f"Question {i} about topic {i}?", "behavioral", f"Answer {i} text.", None
    )


def build(n_turns: int, **overrides):
    values = {
        "role": JobRole.backend,
        "level": Level.mid,
        "interview_type": InterviewType.mixed,
        "question_count": 5,
        "job_description": "Payments APIs in Python.",
        "turns": [turn(i) for i in range(1, n_turns + 1)],
    }
    return CONTEXT.build(INTERVIEWER_TASK, InterviewerInputs(**(values | overrides)))


def last_message(built) -> str:
    return built.messages[-1].content


def test_a_typed_next_question_names_its_type_in_the_status_block():
    sent = last_message(build(2, planned=PlannedQuestion(QuestionType.hypothetical)))

    assert "This question's type: hypothetical." in sent
    assert (
        sent.index("<interview_status>")
        < sent.index("This question's type")
        < sent.index("</interview_status>")
    )


def test_the_first_question_gets_the_type_too():
    built = build(0, planned=PlannedQuestion(QuestionType.design))

    assert "This question's type: design." in last_message(built)


def test_the_variant_line_appears_only_with_a_hint():
    without = last_message(build(2, planned=PlannedQuestion(QuestionType.story)))
    with_hint = last_message(
        build(2, planned=PlannedQuestion(QuestionType.story, VariantHint.failure))
    )

    assert "variant" not in without.lower()
    assert "failure" in with_hint and "This question's type: story." in with_hint


def test_a_follow_up_write_has_no_type_line():
    built = build(
        2,
        planned=PlannedQuestion(QuestionType.opinion),
        mode=FollowUpAction.follow_up,
        gap=FollowUpGap.partial_answer,
    )

    assert "type:" not in last_message(built)


def test_no_planned_entry_sends_what_it_sent_before():
    untyped = build(2)

    assert untyped.messages == build(2, planned=None).messages
    assert "type:" not in last_message(untyped)
    assert "type:" not in last_message(build(0))

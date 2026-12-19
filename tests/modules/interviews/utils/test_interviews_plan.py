import uuid

import pytest

from app.modules.interviews.constants.interviews_constants import InterviewType
from app.modules.interviews.constants.interviews_formats import (
    QuestionType,
    VariantHint,
)
from app.modules.interviews.utils.interviews_plan_utils import plan_questions

ALLOWED = {
    InterviewType.behavioral: {
        QuestionType.story,
        QuestionType.hypothetical,
        QuestionType.opinion,
    },
    InterviewType.technical: {QuestionType.concept, QuestionType.design},
    InterviewType.mixed: set(QuestionType),
}
COUNTS = range(1, 11)


def _types(plan):
    return [entry.question_type for entry in plan]


@pytest.mark.parametrize("interview_type", list(InterviewType))
@pytest.mark.parametrize("count", COUNTS)
def test_plan_has_one_entry_per_question_with_only_allowed_types(interview_type, count):
    plan = plan_questions(interview_type, count, uuid.uuid4())

    assert len(plan) == count
    assert set(_types(plan)) <= ALLOWED[interview_type]


def test_mixed_five_questions_use_each_type_exactly_once():
    plan = plan_questions(InterviewType.mixed, 5, uuid.uuid4())

    assert sorted(_types(plan)) == sorted(QuestionType)


@pytest.mark.parametrize("interview_type", list(InterviewType))
@pytest.mark.parametrize("count", COUNTS)
def test_spread_covers_every_type_or_repeats_none_and_never_runs_three(
    interview_type, count
):
    for _ in range(25):
        types = _types(plan_questions(interview_type, count, uuid.uuid4()))
        allowed = ALLOWED[interview_type]
        if count >= len(allowed):
            assert set(types) == allowed
        else:
            assert len(set(types)) == count
        assert all(
            not (types[i] == types[i + 1] == types[i + 2])
            for i in range(len(types) - 2)
        )


def test_behavioral_two_questions_are_two_different_types():
    types = _types(plan_questions(InterviewType.behavioral, 2, uuid.uuid4()))

    assert len(set(types)) == 2


def test_count_one_gives_a_single_allowed_type_and_the_seed_picks_it():
    picked = {
        _types(plan_questions(InterviewType.mixed, 1, uuid.uuid4()))[0]
        for _ in range(60)
    }

    assert len(picked) > 1


def test_same_session_id_gives_the_same_plan():
    session_id = uuid.uuid4()

    assert plan_questions(InterviewType.mixed, 5, session_id) == plan_questions(
        InterviewType.mixed, 5, session_id
    )


def test_different_session_ids_give_different_orders():
    orders = {
        tuple(_types(plan_questions(InterviewType.mixed, 5, uuid.uuid4())))
        for _ in range(30)
    }

    assert len(orders) >= 2


def test_variant_hints_only_on_later_story_questions_and_alternate():
    for _ in range(25):
        plan = plan_questions(InterviewType.behavioral, 10, uuid.uuid4())
        stories = [entry for entry in plan if entry.question_type is QuestionType.story]
        assert all(
            entry.variant is None
            for entry in plan
            if entry.question_type is not QuestionType.story
        )
        assert stories[0].variant is None
        expected = [VariantHint.challenge, VariantHint.failure] * 5
        assert [entry.variant for entry in stories[1:]] == expected[: len(stories) - 1]


@pytest.mark.parametrize("question_type", list(QuestionType))
def test_a_drill_plan_has_only_its_one_type(question_type):  # AC3
    plan = plan_questions(InterviewType.behavioral, 3, uuid.uuid4(), drill_type=question_type)

    assert _types(plan) == [question_type] * 3


def test_a_story_drill_plan_alternates_the_angles_as_an_interview_does():  # AC3, EC5
    plan = plan_questions(InterviewType.behavioral, 3, uuid.uuid4(), drill_type=QuestionType.story)

    assert [entry.variant for entry in plan] == [None, VariantHint.challenge, VariantHint.failure]


def test_a_non_story_drill_plan_has_no_variants():
    plan = plan_questions(InterviewType.technical, 3, uuid.uuid4(), drill_type=QuestionType.design)

    assert all(entry.variant is None for entry in plan)

import pytest

from app.modules.interviews.constants.interviews_constants import (
    CRITERION_LABELS,
    CRITERION_TIPS,
    Criterion,
    FollowUpGap,
)
from app.modules.interviews.constants.interviews_formats import (
    GAP_MEANINGS,
    TYPE_CRITERIA,
    UNTYPED_GAPS,
    QuestionType,
    VariantHint,
)
from app.modules.interviews.utils.interviews_type_rules_utils import allowed_gaps

NEW_GAPS = {
    FollowUpGap.no_approach,
    FollowUpGap.no_validation,
    FollowUpGap.no_reason,
    FollowUpGap.missing_context,
    FollowUpGap.no_why,
    FollowUpGap.no_obstacle,
}


def test_untyped_gets_exactly_the_seven_old_gaps():
    assert allowed_gaps(None) == UNTYPED_GAPS
    assert UNTYPED_GAPS == set(FollowUpGap) - NEW_GAPS
    assert len(UNTYPED_GAPS) == 7


@pytest.mark.parametrize("question_type", [QuestionType.hypothetical, QuestionType.opinion])
def test_situation_and_result_gaps_never_apply_to_hypothetical_or_opinion(question_type):
    gaps = allowed_gaps(question_type)
    assert FollowUpGap.missing_situation not in gaps
    assert FollowUpGap.missing_result not in gaps


@pytest.mark.parametrize("question_type", list(QuestionType))
def test_every_type_can_ask_for_a_partial_answer_and_no_type_is_empty(question_type):
    assert FollowUpGap.partial_answer in allowed_gaps(question_type)


def test_new_gaps_belong_to_their_type():
    assert {FollowUpGap.no_approach, FollowUpGap.no_validation} <= allowed_gaps(QuestionType.hypothetical)
    assert FollowUpGap.no_reason in allowed_gaps(QuestionType.opinion)
    assert FollowUpGap.missing_context in allowed_gaps(QuestionType.design)
    assert FollowUpGap.no_why in allowed_gaps(QuestionType.concept)
    assert FollowUpGap.no_reason not in allowed_gaps(QuestionType.story)


def test_no_obstacle_only_when_the_story_question_invited_soar():
    assert FollowUpGap.no_obstacle not in allowed_gaps(QuestionType.story)
    assert FollowUpGap.no_obstacle not in allowed_gaps(QuestionType.story, VariantHint.failure)
    assert FollowUpGap.no_obstacle in allowed_gaps(QuestionType.story, VariantHint.challenge)
    assert FollowUpGap.no_obstacle not in allowed_gaps(QuestionType.hypothetical, VariantHint.challenge)


def test_every_new_gap_has_a_meaning_and_old_gaps_have_none():
    assert set(GAP_MEANINGS) == NEW_GAPS


@pytest.mark.parametrize("question_type", list(QuestionType))
def test_every_type_has_four_criteria_with_structure_first(question_type):
    criteria = TYPE_CRITERIA[question_type]
    assert len(criteria) == 4
    assert len(set(criteria)) == 4
    assert criteria[0] is Criterion.structure


def test_new_criteria_have_labels_and_tips():
    for criterion in (Criterion.judgment, Criterion.reasoning, Criterion.example):
        assert CRITERION_LABELS[criterion]
        assert CRITERION_TIPS[criterion]

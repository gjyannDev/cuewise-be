"""AF2: the decide parser accepts only the gaps the question's type may name."""

import json

import pytest

from app.modules.interviews.ai.reply.interviews_reply import (
    InvalidReplyError,
    parse_decision_reply,
)
from app.modules.interviews.constants.interviews_constants import FollowUpGap
from app.modules.interviews.constants.interviews_formats import (
    QuestionType,
    VariantHint,
)
from app.modules.interviews.utils.interviews_type_rules_utils import allowed_gaps


def decision(gap: str) -> str:
    return json.dumps({"action": "follow_up", "gap": gap, "note": "Covered the first step."})


def reason_of(call):
    with pytest.raises(InvalidReplyError) as raised:
        call()
    return raised.value.reason


@pytest.mark.parametrize(
    ("question_type", "gap"),
    [
        (QuestionType.hypothetical, "no_validation"),
        (QuestionType.hypothetical, "no_approach"),
        (QuestionType.opinion, "no_reason"),
        (QuestionType.concept, "no_why"),
        (QuestionType.design, "missing_context"),
        (QuestionType.story, "missing_result"),
    ],
)
def test_a_gap_of_the_questions_type_is_accepted(question_type, gap):
    result = parse_decision_reply(decision(gap), allowed_gaps(question_type))

    assert result.gap == FollowUpGap(gap)


@pytest.mark.parametrize("question_type", [QuestionType.hypothetical, QuestionType.opinion])
@pytest.mark.parametrize("gap", ["missing_situation", "missing_result"])
def test_a_situation_or_result_gap_on_a_hypothetical_or_opinion_is_invalid(question_type, gap):  # EC6
    assert reason_of(lambda: parse_decision_reply(decision(gap), allowed_gaps(question_type))) == "gap_not_allowed"


def test_no_obstacle_needs_a_story_question_that_invited_soar():  # EC7
    assert reason_of(lambda: parse_decision_reply(decision("no_obstacle"), allowed_gaps(QuestionType.story))) == "gap_not_allowed"
    assert reason_of(
        lambda: parse_decision_reply(decision("no_obstacle"), allowed_gaps(QuestionType.story, VariantHint.failure))
    ) == "gap_not_allowed"
    result = parse_decision_reply(decision("no_obstacle"), allowed_gaps(QuestionType.story, VariantHint.challenge))
    assert result.gap == FollowUpGap.no_obstacle


@pytest.mark.parametrize("gap", ["no_approach", "no_validation", "no_reason", "missing_context", "no_why", "no_obstacle"])
def test_without_a_type_none_of_the_new_gaps_is_accepted(gap):  # EC8
    assert reason_of(lambda: parse_decision_reply(decision(gap))) == "gap_not_allowed"


def test_without_a_type_the_old_gaps_still_parse():
    assert parse_decision_reply(decision("no_tradeoff")).gap == FollowUpGap.no_tradeoff


def test_next_question_has_no_gap_to_check():
    raw = json.dumps({"action": "next_question", "gap": None, "note": None})

    assert parse_decision_reply(raw, allowed_gaps(QuestionType.opinion)).gap is None

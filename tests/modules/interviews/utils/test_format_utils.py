from app.modules.interviews.constants.interviews_formats import (
    FormatPart,
    LensTip,
    PartState,
    QuestionType,
    VariantHint,
)
from app.modules.interviews.utils.interviews_format_utils import lens_tip

S = QuestionType.story


def test_a_challenge_story_without_an_obstacle_gets_the_soar_tip():  # EC9
    marks = {FormatPart.context: PartState.present, FormatPart.obstacle: PartState.missing}

    assert lens_tip(S, VariantHint.challenge, marks) is LensTip.soar


def test_a_challenge_story_with_an_obstacle_gets_no_tip():
    assert lens_tip(S, VariantHint.challenge, {FormatPart.obstacle: PartState.present}) is None


def test_a_failure_story_without_a_lesson_gets_the_share_tip():
    assert lens_tip(S, VariantHint.failure, {FormatPart.lesson: PartState.missing}) is LensTip.share


def test_a_failure_story_with_a_lesson_gets_no_tip():
    assert lens_tip(S, VariantHint.failure, {FormatPart.lesson: PartState.present}) is None


def test_a_story_without_a_hint_gets_no_tip():  # EC10
    marks = {FormatPart.obstacle: PartState.missing, FormatPart.lesson: PartState.missing}

    assert lens_tip(S, None, marks) is None


def test_a_hypothetical_gets_no_tip_whatever_the_marks():
    marks = {FormatPart.approach: PartState.missing, FormatPart.obstacle: PartState.missing}

    assert lens_tip(QuestionType.hypothetical, VariantHint.challenge, marks) is None


def test_a_not_confirmed_part_gives_no_tip():
    assert lens_tip(S, VariantHint.challenge, {FormatPart.obstacle: PartState.not_confirmed}) is None
    assert lens_tip(S, VariantHint.failure, {FormatPart.lesson: PartState.not_confirmed}) is None


def test_no_marks_gives_no_tip():
    assert lens_tip(S, VariantHint.challenge, {}) is None

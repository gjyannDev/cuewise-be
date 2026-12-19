from app.modules.interviews.constants.interviews_format_copy import (
    LENS_TIP_TEXTS,
    MISSING_SENTENCES,
)
from app.modules.interviews.constants.interviews_formats import (
    FORMAT_PARTS,
    FormatPart,
    LensTip,
    PartState,
    QuestionType,
    VariantHint,
)
from app.modules.interviews.utils.interviews_format_utils import (
    best_attempt,
    drill_tip,
    lens_tip,
)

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


# AF4a: the drill tip and the best attempt.
H = QuestionType.hypothetical


def test_the_drill_tip_is_the_note_of_the_first_missing_required_part_in_format_order():  # EC6
    states = {
        FormatPart.approach: PartState.present,
        FormatPart.validation: PartState.missing,
        FormatPart.steps: PartState.missing,
    }

    assert drill_tip(H, None, states) == MISSING_SENTENCES[H, FormatPart.steps]


def test_no_part_tip_when_every_required_part_is_present():  # EC7
    states = {part.part: PartState.present for part in FORMAT_PARTS[H]}

    assert drill_tip(H, None, states) is None


def test_a_story_with_every_required_part_gets_the_lens_tip_for_its_angle():  # EC7, EC5
    states = {part.part: PartState.present for part in FORMAT_PARTS[S]}
    states[FormatPart.obstacle] = PartState.missing

    assert drill_tip(S, VariantHint.challenge, states) == LENS_TIP_TEXTS[LensTip.soar]


def test_a_missing_optional_part_alone_gives_no_part_tip():  # EC7
    states = {part.part: PartState.present for part in FORMAT_PARTS[S]}
    states[FormatPart.lesson] = PartState.missing

    assert drill_tip(S, None, states) is None
    assert drill_tip(S, VariantHint.challenge, states) is None


def test_a_missing_required_part_beats_the_lens_tip():  # EC5
    states = {FormatPart.context: PartState.present, FormatPart.action: PartState.missing, FormatPart.obstacle: PartState.missing}

    assert drill_tip(S, VariantHint.challenge, states) == MISSING_SENTENCES[S, FormatPart.action]


def test_a_not_confirmed_required_part_gives_no_tip():  # EC8
    states = {
        FormatPart.approach: PartState.present,
        FormatPart.steps: PartState.not_confirmed,
        FormatPart.validation: PartState.present,
    }

    assert drill_tip(H, None, states) is None


def _marks(**states: PartState):
    return {FormatPart(part): state for part, state in states.items()}


def test_the_best_attempt_has_the_most_required_parts_present():
    attempts = [
        _marks(approach=PartState.present, steps=PartState.missing, validation=PartState.missing),
        _marks(approach=PartState.present, steps=PartState.present, validation=PartState.missing),
        _marks(approach=PartState.present, steps=PartState.missing, validation=PartState.missing),
    ]

    assert best_attempt(H, attempts) == 1


def test_the_later_attempt_is_best_on_a_tie():  # EC19
    same = _marks(approach=PartState.present, steps=PartState.present, validation=PartState.missing)

    assert best_attempt(H, [same, dict(same)]) == 1


def test_unmarked_attempts_are_never_best_and_all_unmarked_has_no_best():  # EC18
    marked = _marks(approach=PartState.missing, steps=PartState.missing, validation=PartState.missing)

    assert best_attempt(H, [marked, None]) == 0
    assert best_attempt(H, [None, None]) is None
    assert best_attempt(H, []) is None


def test_optional_parts_do_not_count_toward_the_best_attempt():
    fewer = _marks(context=PartState.present, action=PartState.present, result=PartState.present)
    more = {**fewer, FormatPart.obstacle: PartState.present, FormatPart.lesson: PartState.present}

    assert best_attempt(S, [more, fewer]) == 1

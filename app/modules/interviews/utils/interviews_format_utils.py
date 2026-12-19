"""AF3: pure helpers for the format breakdown."""

from collections.abc import Mapping, Sequence

from ..constants.interviews_format_copy import LENS_TIP_TEXTS, MISSING_SENTENCES
from ..constants.interviews_formats import (
    FORMAT_PARTS,
    FormatPart,
    LensTip,
    PartState,
    QuestionType,
    VariantHint,
)

# A story question asked from a lens hints at the part its format would have named: SOAR the obstacle, SHARE the lesson.
_TIP_RULES = {
    VariantHint.challenge: (FormatPart.obstacle, LensTip.soar),
    VariantHint.failure: (FormatPart.lesson, LensTip.share),
}


def lens_tip(
    question_type: QuestionType,
    variant: VariantHint | None,
    states: Mapping[FormatPart, PartState],
) -> LensTip | None:
    """The tip only for a story asked from a lens whose part is really missing; `not_confirmed` is no evidence."""
    if question_type is not QuestionType.story or variant not in _TIP_RULES:
        return None
    part, tip = _TIP_RULES[variant]
    return tip if states.get(part) is PartState.missing else None


def drill_tip(
    question_type: QuestionType,
    variant: VariantHint | None,
    states: Mapping[FormatPart, PartState],
) -> str | None:
    """AF4a: at most one tip. The note of the first missing required part in format order; else the story's lens tip;
    else none. `not_confirmed` and a missing optional part never give a part tip."""
    for spec in FORMAT_PARTS[question_type]:
        if spec.required and states.get(spec.part) is PartState.missing:
            return MISSING_SENTENCES[question_type, spec.part]
    tip = lens_tip(question_type, variant, states)
    return LENS_TIP_TEXTS[tip] if tip else None


def best_attempt(
    question_type: QuestionType, attempts: Sequence[Mapping[FormatPart, PartState] | None]
) -> int | None:
    """AF4a: the index of the attempt with the most required parts present, the later one on a tie. An unmarked
    attempt (None) is never best; None when no attempt was marked."""
    required = [spec.part for spec in FORMAT_PARTS[question_type] if spec.required]
    best: int | None = None
    best_count = -1
    for index, states in enumerate(attempts):
        if states is None:
            continue
        count = sum(states.get(part) is PartState.present for part in required)
        if count >= best_count:
            best, best_count = index, count
    return best

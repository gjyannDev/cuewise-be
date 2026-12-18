"""AF3: pure helpers for the format breakdown."""

from collections.abc import Mapping

from ..constants.interviews_formats import (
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

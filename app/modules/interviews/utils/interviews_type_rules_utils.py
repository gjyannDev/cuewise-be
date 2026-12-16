"""The type-specific rules the parsers and prompts share (AF2): which follow-up gaps a question's type may name."""

from ..constants.interviews_constants import FollowUpGap
from ..constants.interviews_formats import (
    TYPE_GAPS,
    UNTYPED_GAPS,
    QuestionType,
    VariantHint,
)


def allowed_gaps(
    question_type: QuestionType | None, variant: VariantHint | None = None
) -> frozenset[FollowUpGap]:
    """The gaps a follow-up on this question may name. None (an untyped question) keeps today's seven. A story whose
    question invited SOAR (the `challenge` hint) may also ask for the obstacle."""
    if question_type is None:
        return UNTYPED_GAPS
    gaps = TYPE_GAPS[question_type]
    if question_type is QuestionType.story and variant is VariantHint.challenge:
        return gaps | {FollowUpGap.no_obstacle}
    return gaps

"""The status lines that carry a planned question's type and variant hint to the interviewer (AF1).

Kept in its own file so `interviews_context.py` only gains a call. The lines are built from the app's enums, never from
user text, so nothing a candidate writes can change them.
"""

from ...constants.interviews_formats import VariantHint
from ...utils.interviews_plan_utils import PlannedQuestion

_VARIANT_LINES = {
    VariantHint.challenge: "Story angle: ask about a challenge or obstacle the candidate had to overcome.",
    VariantHint.failure: "Story angle: ask about a mistake or a failure and what the candidate took from it.",
}


def type_status_lines(planned: PlannedQuestion | None) -> list[str]:
    """Empty when the question is untyped, so an untyped interview sends exactly what it sent before AF1."""
    if planned is None:
        return []
    lines = [f"This question's type: {planned.question_type}."]
    if planned.variant is not None:
        lines.append(_VARIANT_LINES[planned.variant])
    return lines

"""The planned mix of question types for a generated interview (AF1).

Pure and deterministic: the same session id always gives the same plan, so every turn can recompute it.
"""

import random
import uuid
from typing import NamedTuple

from ..constants.interviews_constants import InterviewType
from ..constants.interviews_formats import QuestionType, VariantHint


class PlannedQuestion(NamedTuple):
    question_type: QuestionType
    variant: VariantHint | None = None


ALLOWED_TYPES: dict[InterviewType, tuple[QuestionType, ...]] = {
    InterviewType.behavioral: (
        QuestionType.story,
        QuestionType.hypothetical,
        QuestionType.opinion,
    ),
    InterviewType.technical: (QuestionType.concept, QuestionType.design),
    InterviewType.mixed: tuple(QuestionType),
}
_STORY_VARIANTS = (VariantHint.challenge, VariantHint.failure)


def plan_questions(
    interview_type: InterviewType,
    question_count: int,
    session_id: uuid.UUID,
    drill_type: QuestionType | None = None,
) -> list[PlannedQuestion]:
    """One entry per main question. Shuffled blocks that hold every allowed type once are joined and cut to the
    count, so a big count covers all types, a small one has all-different types, and a type never runs three times.
    AF4a: `drill_type` set plans only that type; a story still alternates its angles."""
    allowed = list(ALLOWED_TYPES[interview_type])
    rng = random.Random(session_id.int)
    order: list[QuestionType] = [drill_type] * question_count if drill_type else []
    while len(order) < question_count:
        block = allowed.copy()
        rng.shuffle(block)
        order.extend(block)
    plan: list[PlannedQuestion] = []
    stories = 0
    for question_type in order[:question_count]:
        variant = None
        if question_type is QuestionType.story:
            variant = _STORY_VARIANTS[(stories - 1) % 2] if stories else None
            stories += 1
        plan.append(PlannedQuestion(question_type, variant))
    return plan

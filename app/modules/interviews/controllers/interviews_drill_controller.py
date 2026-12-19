"""Drill requests -> DrillService, domain result -> response schema."""

import uuid

from app.modules.auth.models.auth_model import User

from ..constants.interviews_format_copy import MISSING_SENTENCES, PART_LABELS
from ..constants.interviews_formats import FormatPart, PartState, QuestionType
from ..schemas.interviews_schema import (
    DrillAttemptIn,
    DrillAttemptItemOut,
    DrillAttemptOut,
    DrillCreateIn,
    DrillOut,
    DrillQuestionOut,
    FeedbackPartOut,
    InterviewOut,
    QuestionOut,
    SessionOut,
)
from ..services.interviews_drill_service import DrillService
from .interviews_controller import question_out


class DrillController:
    def __init__(self, service: DrillService):
        self.service = service

    def start(self, user: User, data: DrillCreateIn) -> InterviewOut:
        state = self.service.start(user, data)
        return InterviewOut(
            session=SessionOut.model_validate(state.session),
            current_question=question_out(state.current_question),
        )

    def next(self, user: User, session_id: uuid.UUID) -> InterviewOut:
        state = self.service.next(user, session_id)
        return InterviewOut(
            session=SessionOut.model_validate(state.session),
            current_question=question_out(state.current_question),
        )

    def get(self, user: User, session_id: uuid.UUID) -> DrillOut:
        read = self.service.get(user, session_id)
        return DrillOut(
            session=SessionOut.model_validate(read.session),
            current_question=question_out(read.current_question),
            questions=[
                DrillQuestionOut(
                    question=QuestionOut.model_validate(item.question),
                    attempts=[
                        DrillAttemptItemOut(
                            attempt_number=a.attempt_number,
                            marked=a.marked,
                            parts=parts_out(
                                QuestionType(item.question.question_type), a.parts
                            ),
                            tip=a.tip,
                        )
                        for a in item.attempts
                    ],
                    best_attempt=item.best_attempt,
                    attempts_left=item.attempts_left,
                )
                for item in read.questions
            ],
        )

    def attempt(
        self, user: User, session_id: uuid.UUID, data: DrillAttemptIn
    ) -> DrillAttemptOut:
        result = self.service.attempt(user, session_id, data)
        return DrillAttemptOut(
            attempt_number=result.attempt_number,
            attempts_left=result.attempts_left,
            marked=result.marked,
            parts=parts_out(result.question_type, result.parts),
            tip=result.tip,
            previous_parts=parts_out(result.question_type, result.previous_parts),
        )


def parts_out(
    question_type: QuestionType, parts: list[dict] | None
) -> list[FeedbackPartOut] | None:
    """The stored parts with the app's own labels and notes (the model writes none of that text)."""
    if parts is None:
        return None
    return [
        FeedbackPartOut(
            part=FormatPart(p["part"]),
            label=PART_LABELS[question_type, FormatPart(p["part"])],
            state=PartState(p["state"]),
            quote=p["quote"] if p["state"] == PartState.present else None,
            note=MISSING_SENTENCES[question_type, FormatPart(p["part"])]
            if p["state"] == PartState.missing
            else None,
        )
        for p in parts
    ]

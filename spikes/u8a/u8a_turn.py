"""Run B: the real interviewer turn (`AnswerService.stream_answer`) run from the agent, outside any HTTP request.

What FastAPI's `Depends` chain does per request is done here by hand, per turn: its own `SessionLocal()` session,
the repository, the service (production provider chain, tracer, no profile service: the test interviews are
job-description-only), `prepare_answer` in a worker thread, then the event stream. Nothing is spoken before
`TurnSaved` (the hold-back); then the saved reaction and next question go to TTS in one piece.
"""

import random
import time
from collections.abc import AsyncGenerator
from contextlib import aclosing

import anyio.to_thread
from sqlalchemy.orm import Session

from app.ai.ai_config import ai_settings
from app.ai.llm.llm_factory import build_chat_model
from app.ai.tracing.tracing_tracer import build_tracer
from app.db.session import SessionLocal
from app.modules.auth.repositories.auth_repository import AuthRepository
from app.modules.interviews.ai.turn.interviews_turn_types import (
    Delta,
    PhaseChanged,
    Reset,
)
from app.modules.interviews.constants.interviews_constants import (
    HistorySortColumn,
    SessionStatus,
    SortDirection,
    TurnPhase,
)
from app.modules.interviews.repositories.interviews_repository import (
    InterviewsRepository,
)
from app.modules.interviews.schemas.interviews_schema import AnswerIn
from app.modules.interviews.services.interviews_answer_service import (
    AnswerService,
    TurnContext,
    TurnFailed,
    TurnResult,
    TurnSaved,
)
from spikes.u8a.u8a_config import CLOSING_LINE, FIXED_LINE, NO_INTERVIEW_LINE
from spikes.u8a.u8a_timings import TurnRecord


def _ms(later: float, earlier: float) -> float:
    return (later - earlier) * 1000


class _NoInterview(LookupError):
    """The test user has no in-progress interview (EC4: the last one just completed): say so, don't sound broken."""

    code = "NO_INTERVIEW"


class _TurnEndedBadly(Exception):
    """The stream ended without TurnSaved; `code` is TurnFailed's stable code (never text from a library)."""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


def _spoken(result: TurnResult) -> str:
    """The saved reaction, then the next question (or the closing line when the answer completed the interview)."""
    question = result.current_question.text if result.current_question else CLOSING_LINE
    return f"{result.reaction.text} {question}" if result.reaction else question


class RealTurns:
    def __init__(self, test_user_email: str) -> None:
        self._email = test_user_email
        tracer = build_tracer(ai_settings, environment="spike")
        self._chat_model = build_chat_model(ai_settings, tracer=tracer)
        self._tracer = tracer

    def _prepare(self, answer: str) -> tuple[AnswerService, TurnContext, Session]:
        """Blocking (sync SQLAlchemy): runs in a worker thread. The session is closed here if anything fails."""
        db = SessionLocal()
        try:
            repo = InterviewsRepository(db)
            user = AuthRepository(db).get_by_email(self._email)
            if user is None:
                raise LookupError("test user not found")
            rows = repo.list_for_user(
                user.id, SessionStatus.in_progress, HistorySortColumn.created_at, SortDirection.desc, 1, 0
            )
            if not rows:
                raise _NoInterview("no in-progress interview for the test user")
            session = rows[0][0]
            question = repo.get_question(session.id, session.current_position)
            if question is None:
                raise LookupError("the interview has no current question")
            service = AnswerService(
                repo,
                random.Random(),
                self._chat_model,
                ai_settings.llm.max_tokens,
                llm_budget_seconds=ai_settings.llm.total_budget_seconds,
                tracer=self._tracer,
                profiles=None,
            )
            ctx = service.prepare_answer(user, session.id, AnswerIn(question_id=question.id, answer=answer))
            return service, ctx, db
        except BaseException:
            db.close()
            raise

    async def reply(self, answer: str, record: TurnRecord) -> AsyncGenerator[str]:
        started = time.perf_counter()
        stage, db = "prepare", None
        try:
            service, ctx, db = await anyio.to_thread.run_sync(self._prepare, answer)
            stage = "stream"
            received_at = deciding_at = writing_at = first_delta_at = last_write_at = None
            last_event_at, saved_at, spoken, failed_code = started, None, None, None
            async with aclosing(service.stream_answer(ctx, started_at=started)) as events:
                async for event in events:
                    now = time.perf_counter()
                    match event:
                        case PhaseChanged(phase=TurnPhase.received):
                            received_at = now
                        case PhaseChanged(phase=TurnPhase.deciding):
                            deciding_at = now
                        case PhaseChanged(phase=TurnPhase.writing):
                            writing_at = now
                        case Delta():
                            first_delta_at = first_delta_at or now
                            last_write_at = now
                        case Reset():
                            record.resets += 1
                            last_write_at = now
                        case TurnSaved(result=result):
                            saved_at, spoken = now, _spoken(result)
                        case TurnFailed(code=code):
                            failed_code = code
                    if saved_at is None and failed_code is None:
                        last_event_at = now
            if writing_at is not None:
                decide_from = deciding_at or received_at or started
                record.decide_ms = _ms(writing_at, decide_from)
                if first_delta_at is not None:
                    record.first_delta_ms = _ms(first_delta_at, writing_at)
                if last_write_at is not None:
                    record.full_write_ms = _ms(last_write_at, writing_at)
            if saved_at is not None and spoken is not None:
                record.save_ms = _ms(saved_at, last_event_at)
                record.turn_to_saved_ms = _ms(saved_at, started)
                yield spoken
                return
            raise _TurnEndedBadly(failed_code or "NO_TERMINAL_EVENT")
        except Exception as exc:  # noqa: BLE001  any failure must become a recorded failed turn, not a dead agent
            # EC1/EC7/EC8: a failed turn is recorded with its stage and a code (an AppError's `code`, else the
            # exception's class name), never any text
            record.outcome, record.failed_stage = "failed", stage
            record.error_code = getattr(exc, "code", type(exc).__name__)
            yield NO_INTERVIEW_LINE if isinstance(exc, _NoInterview) else FIXED_LINE
        finally:
            if db is not None:
                await anyio.to_thread.run_sync(db.close)

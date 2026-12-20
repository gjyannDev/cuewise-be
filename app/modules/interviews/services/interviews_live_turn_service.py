"""The voice turn of the live interviewer agent: one spoken answer in, what to say out, built on
`AnswerService.stream_answer` so a live interview is saved exactly like a typed one (U8b2a).

The agent is not a request: no `Depends` chain and no request session. Each turn opens its own DB session (a
`LiveUnit`), runs the blocking work in a worker thread, and closes the session in `finally`. Nothing the model wrote is
spoken before `TurnSaved`: deltas and resets are consumed silently, so a draft the write step takes back is never heard.
"""

import random
import time
import uuid
from collections.abc import AsyncGenerator, Callable
from contextlib import aclosing
from dataclasses import dataclass, replace
from typing import NamedTuple

import anyio.to_thread

from app.core.errors import (
    DrillAttemptsUsedError,
    QuestionNotCurrentError,
    SessionNotInProgressError,
)
from app.core.logging import bind_log_context, get_logger
from app.modules.auth.models.auth_model import User
from app.modules.auth.services.auth_service import AuthService

from ..ai.turn.interviews_turn_types import Delta, PhaseChanged
from ..constants.interviews_constants import (
    ACKNOWLEDGEMENTS,
    DRILL_ALL_PARTS_LINE,
    DRILL_CHOICE_LINE,
    DRILL_CLOSING_LINE,
    DRILL_GO_AHEAD_LINE,
    DRILL_MOVE_ON_LINE,
    DRILL_TRY_FIRST_LINE,
    DRILL_UNMARKED_LINE,
    MAX_ANSWER_LENGTH,
    DrillReply,
    MessageRole,
    PracticeStyle,
    SessionStatus,
    TurnPhase,
)
from ..repositories.interviews_repository import InterviewsRepository
from ..schemas.interviews_schema import AnswerIn, DrillAttemptIn
from ..utils.interviews_job_url_utils import truncate_on_word
from ..utils.interviews_utils import classify_drill_reply, is_repeat_request
from .interviews_answer_service import (
    AnswerService,
    ReactionChosen,
    TurnFailed,
    TurnResult,
    TurnSaved,
)
from .interviews_drill_service import DrillService

logger = get_logger("app.live_agent")

_QUESTION_NOT_CURRENT = QuestionNotCurrentError.code


class LiveUnit(NamedTuple):
    """What one call or turn works with, over one DB session; `close` ends that session."""

    repo: InterviewsRepository
    auth: AuthService
    answers: AnswerService
    drills: DrillService
    close: Callable[[], None]


@dataclass(frozen=True)
class CallOpened:
    """The room's interview as the agent needs it: who owns it and the question it is on, as saved."""

    owner_id: uuid.UUID
    session_id: uuid.UUID
    question_id: uuid.UUID
    question_text: str
    # AFP1: a drill's call, answered with marked attempts instead of an interview turn.
    drill: bool = False


@dataclass(frozen=True)
class CallRefused:
    """The agent can't run this room. `reason`: `bad_room`, `not_found` or `not_in_progress`."""

    reason: str
    # Set when the session exists (the owner may be in the room to be told); None for a bad or unknown room.
    owner_id: uuid.UUID | None = None


@dataclass(frozen=True)
class Acknowledge:
    """Spoken at once when an answer is submitted; never saved."""

    text: str


@dataclass(frozen=True)
class TurnStages:
    """Where one turn's time went, in ms (None when the turn never reached that stage). Numbers only, for the timing
    record: `prepare_ms` unit + user + `prepare_answer`; `decide_ms` prepared to the first written word (or to the end
    when nothing is written); `write_ms` first to last written word; `save_ms` last written word to the saved turn."""

    prepare_ms: int | None = None
    decide_ms: int | None = None
    write_ms: int | None = None
    save_ms: int | None = None
    # AFP1, a drill turn: `mark_ms` the attempt call (the marking), `next_ms` the call that writes the next question.
    mark_ms: int | None = None
    next_ms: int | None = None


@dataclass(frozen=True)
class SpeakAfterSave:
    """The turn is saved: the saved reaction and the next question, or on completion the saved closing alone."""

    text: str
    completed: bool
    # The question the interview is on now (None once completed): the next answer is submitted against it.
    question_id: uuid.UUID | None = None
    # That question alone, without the reaction `text` starts with: what a repeat request speaks again.
    question_text: str | None = None
    stages: TurnStages | None = None


@dataclass(frozen=True)
class QuestionMoved:
    """The question was answered elsewhere (a lost race): the current question, or the closing if now completed."""

    text: str
    completed: bool
    question_id: uuid.UUID | None = None
    question_text: str | None = None
    stages: TurnStages | None = None


@dataclass(frozen=True)
class Outage:
    """The turn failed and nothing was saved. `code` is a stable code, never text from a library."""

    code: str
    stages: TurnStages | None = None


@dataclass(frozen=True)
class RepeatRequested:
    """The candidate asked to hear the question again: speak `question_text` (the question alone) once more. Nothing
    is acknowledged, asked of the model or saved."""

    question_text: str


VoiceEvent = Acknowledge | RepeatRequested | SpeakAfterSave | QuestionMoved | Outage


class LiveTurnService:
    def __init__(self, open_unit: Callable[[], LiveUnit], rng: random.Random):
        self._open_unit = open_unit
        self._rng = rng
        self._last_acknowledgement: str | None = None

    def open_call(self, room: str) -> CallOpened | CallRefused:
        """The interview behind a room name. Sync DB read: the agent runs it in a worker thread."""
        try:
            session_id = uuid.UUID(room)
        except ValueError:
            return CallRefused("bad_room")
        bind_log_context(session=str(session_id))
        unit = self._open_unit()
        try:
            session = unit.repo.get_session(session_id)
            if session is None:
                return CallRefused("not_found")
            if session.status != SessionStatus.in_progress:
                return CallRefused("not_in_progress", session.user_id)
            question = unit.repo.get_question(session.id, session.current_position)
            if question is None:
                return CallRefused("not_found")
            return CallOpened(
                session.user_id,
                session.id,
                question.id,
                question.text,
                drill=session.practice_style == PracticeStyle.drill,
            )
        finally:
            unit.close()

    async def voice_turn(
        self, call: CallOpened, answer_text: str
    ) -> AsyncGenerator[VoiceEvent]:
        """Yields `Acknowledge` first, then exactly one closing event; a repeat request yields `RepeatRequested` alone.
        Never raises: a failure is `Outage`."""
        if call.drill:
            async with aclosing(self._drill_turn(call, answer_text)) as events:
                async for event in events:
                    yield event
            return
        if is_repeat_request(answer_text):
            logger.info("live_repeat")
            yield RepeatRequested(call.question_text)
            return
        yield Acknowledge(self._acknowledgement())
        text, truncated = truncate_on_word(answer_text.strip(), MAX_ANSWER_LENGTH)
        marks = _Marks(time.perf_counter())
        try:
            closing = await self._run(call, text, marks)
        except Exception as exc:
            logger.exception("live_turn_failed")
            closing = Outage(getattr(exc, "code", type(exc).__name__))
        closing = replace(closing, stages=marks.stages(time.perf_counter()))
        logger.info("live_turn", outcome=type(closing).__name__, truncated=truncated)
        yield closing

    def _acknowledgement(self) -> str:
        acknowledgement = self._rng.choice(
            [a for a in ACKNOWLEDGEMENTS if a != self._last_acknowledgement]
        )
        self._last_acknowledgement = acknowledgement
        return acknowledgement

    async def _drill_turn(
        self, call: CallOpened, answer_text: str
    ) -> AsyncGenerator[VoiceEvent]:
        """AFP1: a drill call's turn. A reply that asks to retry, move on or repeat is handled without an
        acknowledgement and saves nothing; any other reply is an answer: `Acknowledge`, then the attempt. Yields one
        closing event; never raises."""
        # The two readings only differ for the words the retry and repeat lists share, never for an answer, so an
        # answer is known (and acknowledged) before any database read.
        answering = (
            classify_drill_reply(answer_text, has_attempt=True) is DrillReply.answer
            and classify_drill_reply(answer_text, has_attempt=False)
            is DrillReply.answer
        )
        if answering:
            yield Acknowledge(self._acknowledgement())
        text, truncated = truncate_on_word(answer_text.strip(), MAX_ANSWER_LENGTH)
        marks = _DrillMarks()
        try:
            closing = await self._drill_run(call, text, answering, marks)
        except Exception as exc:
            logger.exception("live_drill_turn_failed")
            closing = Outage(getattr(exc, "code", type(exc).__name__))
        if not isinstance(closing, RepeatRequested):
            closing = replace(closing, stages=marks.stages())
        logger.info(
            "live_turn", outcome=type(closing).__name__, truncated=truncated, drill=True
        )
        yield closing

    async def _drill_run(
        self, call: CallOpened, text: str, answering: bool, marks: _DrillMarks
    ) -> VoiceEvent:
        unit = await anyio.to_thread.run_sync(self._open_unit)
        try:
            user = await anyio.to_thread.run_sync(unit.auth.get_user, call.owner_id)
            if user is None or not user.is_active:
                return Outage("USER_UNAVAILABLE")
            if answering:
                return await self._drill_attempt(unit, user, call, text, marks)
            attempts = await anyio.to_thread.run_sync(self._attempts_on, unit, call)
            if not isinstance(attempts, int):
                return attempts
            reply = classify_drill_reply(text, has_attempt=attempts > 0)
            if reply is DrillReply.repeat:
                return RepeatRequested(call.question_text)
            if reply is DrillReply.retry:
                return _same_question(call, DRILL_GO_AHEAD_LINE)
            if attempts == 0:
                return _same_question(call, DRILL_TRY_FIRST_LINE)
            return await self._drill_next(unit, user, call, "", marks)
        finally:
            await anyio.to_thread.run_sync(unit.close)

    async def _drill_attempt(
        self,
        unit: LiveUnit,
        user: User,
        call: CallOpened,
        text: str,
        marks: _DrillMarks,
    ) -> VoiceEvent:
        started = time.perf_counter()
        try:
            result = await anyio.to_thread.run_sync(
                unit.drills.attempt,
                user,
                call.session_id,
                DrillAttemptIn(question_id=call.question_id, answer=text),
            )
        except DrillAttemptsUsedError:
            # The three tries were used before this reply (a retried call): nothing is stored, the drill moves on.
            return await self._drill_next(unit, user, call, "", marks)
        except QuestionNotCurrentError, SessionNotInProgressError:
            return await anyio.to_thread.run_sync(self._moved, unit, call.session_id)
        marks.mark_ms = _ms(started, time.perf_counter())
        spoken = result.tip or (
            DRILL_ALL_PARTS_LINE if result.marked else DRILL_UNMARKED_LINE
        )
        if result.attempts_left == 0:
            return await self._drill_next(
                unit, user, call, f"{spoken} {DRILL_MOVE_ON_LINE}", marks
            )
        return _same_question(call, f"{spoken} {DRILL_CHOICE_LINE}")

    async def _drill_next(
        self,
        unit: LiveUnit,
        user: User,
        call: CallOpened,
        lead: str,
        marks: _DrillMarks,
    ) -> VoiceEvent:
        """Moves the drill on and speaks `lead` (what was said about the last attempt, or nothing) then the next question,
        or the closing line after the last one."""
        started = time.perf_counter()
        try:
            state = await anyio.to_thread.run_sync(
                unit.drills.next, user, call.session_id
            )
        except QuestionNotCurrentError, SessionNotInProgressError:
            return await anyio.to_thread.run_sync(self._moved, unit, call.session_id)
        marks.next_ms = _ms(started, time.perf_counter())
        question = state.current_question
        if question is None:
            return SpeakAfterSave(
                f"{lead} {DRILL_CLOSING_LINE}".strip(), completed=True
            )
        return SpeakAfterSave(
            f"{lead} {question.text}".strip(),
            completed=False,
            question_id=question.id,
            question_text=question.text,
        )

    @staticmethod
    def _attempts_on(unit: LiveUnit, call: CallOpened) -> int | VoiceEvent:
        """How many attempts the call's question has, or `QuestionMoved`/`Outage` when the drill is no longer on it (the
        candidate answered in another tab)."""
        session = unit.repo.get_session(call.session_id)
        question = (
            unit.repo.get_question(session.id, session.current_position)
            if session is not None and session.status == SessionStatus.in_progress
            else None
        )
        if question is None or question.id != call.question_id:
            return LiveTurnService._moved(unit, call.session_id)
        return len(unit.repo.list_attempts(question.id))

    async def _run(self, call: CallOpened, text: str, marks: _Marks) -> VoiceEvent:
        unit = await anyio.to_thread.run_sync(self._open_unit)
        try:
            user = await anyio.to_thread.run_sync(unit.auth.get_user, call.owner_id)
            if user is None or not user.is_active:
                return Outage("USER_UNAVAILABLE")
            try:
                ctx = await anyio.to_thread.run_sync(
                    unit.answers.prepare_answer,
                    user,
                    call.session_id,
                    AnswerIn(question_id=call.question_id, answer=text),
                )
            except QuestionNotCurrentError:
                return await anyio.to_thread.run_sync(
                    self._moved, unit, call.session_id
                )
            marks.prepared = time.perf_counter()
            async with aclosing(
                unit.answers.stream_answer(ctx, started_at=time.perf_counter())
            ) as events:
                async for event in events:
                    match event:
                        case PhaseChanged(phase=TurnPhase.writing):
                            marks.writing = time.perf_counter()
                        case Delta() | ReactionChosen():
                            marks.last_word = time.perf_counter()
                        case TurnSaved(result=result):
                            return _after_save(result)
                        case TurnFailed(code=code) if code == _QUESTION_NOT_CURRENT:
                            return await anyio.to_thread.run_sync(
                                self._moved, unit, call.session_id
                            )
                        case TurnFailed(code=code):
                            return Outage(code)
            return Outage("NO_TERMINAL_EVENT")
        finally:
            await anyio.to_thread.run_sync(unit.close)

    @staticmethod
    def _moved(unit: LiveUnit, session_id: uuid.UUID) -> VoiceEvent:
        """The interview as it stands after another submit won: its current question, or the closing if it is done."""
        unit.repo.release()
        session = unit.repo.get_session(session_id)
        if session is None:
            return Outage("NOT_FOUND")
        if session.status == SessionStatus.completed:
            if session.practice_style == PracticeStyle.drill:
                return QuestionMoved(DRILL_CLOSING_LINE, completed=True)
            closing = [
                m.content
                for m in unit.repo.list_messages(session_id)
                if m.role == MessageRole.interviewer
            ]
            return QuestionMoved(closing[-1] if closing else "", completed=True)
        question = unit.repo.get_question(session.id, session.current_position)
        if session.status != SessionStatus.in_progress or question is None:
            return Outage("SESSION_NOT_IN_PROGRESS")
        return QuestionMoved(
            question.text,
            completed=False,
            question_id=question.id,
            question_text=question.text,
        )


def _ms(start: float | None, end: float | None) -> int | None:
    return None if start is None or end is None else max(0, round((end - start) * 1000))


@dataclass
class _Marks:
    """`time.perf_counter()` stamps of one turn, set as its events arrive."""

    start: float
    prepared: float | None = None
    writing: float | None = None
    last_word: float | None = None

    def stages(self, end: float) -> TurnStages:
        decided = self.writing or self.last_word or end
        return TurnStages(
            prepare_ms=_ms(self.start, self.prepared),
            decide_ms=_ms(self.prepared, decided),
            write_ms=_ms(self.writing, self.last_word),
            save_ms=_ms(self.last_word, end),
        )


@dataclass
class _DrillMarks:
    """The timings of one drill turn, set as its calls return."""

    mark_ms: int | None = None
    next_ms: int | None = None

    def stages(self) -> TurnStages:
        return TurnStages(mark_ms=self.mark_ms, next_ms=self.next_ms)


def _same_question(call: CallOpened, text: str) -> SpeakAfterSave:
    """A drill line spoken on the question the call is on, which a repeat request still speaks again."""
    return SpeakAfterSave(
        text,
        completed=False,
        question_id=call.question_id,
        question_text=call.question_text,
    )


def _after_save(result: TurnResult) -> SpeakAfterSave:
    reaction = result.reaction.text if result.reaction else None
    question = result.current_question
    if question is None:
        return SpeakAfterSave(reaction or "", completed=True)
    return SpeakAfterSave(
        f"{reaction} {question.text}" if reaction else question.text,
        completed=False,
        question_id=question.id,
        question_text=question.text,
    )

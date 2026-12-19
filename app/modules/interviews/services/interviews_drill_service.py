"""AF4a: the drill, a short generated session of one question type with retries (create, attempt, next, read).

Every drill question comes from the interviewer's write call alone (no decide call, no follow-ups); answers are marked
one by one with AF3's format-parts call. Kept apart from `InterviewsService` and `AnswerService`: the drill has its own
rules, and services never import each other (shared plain values live in `utils/interviews_session_utils.py`).
"""

import time
import uuid
from collections.abc import Callable
from typing import NamedTuple

from app.ai.llm.llm_chat import ChatModel
from app.ai.prompts.prompts_context import ContextManager
from app.ai.tracing.tracing_tracer import Tracer
from app.core.errors import (
    DrillAnswerNeededError,
    DrillAttemptsUsedError,
    InterviewerUnavailableError,
    NotADrillError,
    QuestionNotCurrentError,
    SessionNotInProgressError,
)
from app.core.logging import bind_log_context
from app.modules.auth.models.auth_model import User

from ..ai.calls.interviews_format_parts import FormatPartsOutcome, mark_format_parts
from ..ai.context.interviews_context import CONTEXT_MANAGER
from ..ai.turn.interviews_turn import Interviewer
from ..ai.turn.interviews_turn_log import llm_logger, sum_known
from ..ai.turn.interviews_turn_rows import interviewer_inputs, llm_question
from ..ai.turn.interviews_turn_types import InterviewerFailedError
from ..constants.interviews_constants import (
    DRILL_QUESTION_COUNT,
    FIRST_POSITION,
    INTERVIEWER_UNAVAILABLE_MESSAGE,
    MAX_DRILL_ATTEMPTS,
    InterviewType,
    JobRole,
    Level,
    PracticeStyle,
    SessionStatus,
)
from ..constants.interviews_formats import (
    DRILL_INTERVIEW_TYPE,
    FormatPart,
    PartState,
    QuestionType,
)
from ..dependencies.models.interviews_knowledge_model import InterviewSessionChunk
from ..dependencies.models.interviews_model import (
    InterviewDrillAttempt,
    InterviewQuestion,
    InterviewSession,
)
from ..repositories.interviews_repository import InterviewsRepository
from ..schemas.interviews_schema import DrillAttemptIn, DrillCreateIn
from ..services.interviews_retrieval_service import RetrievalService
from ..utils.interviews_format_utils import best_attempt, drill_tip
from ..utils.interviews_plan_utils import plan_questions
from ..utils.interviews_session_utils import InterviewSetup, owned_session
from ..utils.interviews_utils import QuestionTurn


class DrillState(NamedTuple):
    session: InterviewSession
    # None once the drill is completed.
    current_question: InterviewQuestion | None


class AttemptResult(NamedTuple):
    """One stored attempt as plain values; `parts` are the stored dicts (part, state, quote), None when not marked."""

    question_type: QuestionType
    attempt_number: int
    attempts_left: int
    marked: bool
    parts: list[dict] | None
    tip: str | None
    previous_parts: list[dict] | None


class DrillQuestionRead(NamedTuple):
    question: InterviewQuestion
    attempts: list[InterviewDrillAttempt]
    # The attempt number of the best attempt, None when no attempt was marked.
    best_attempt: int | None
    attempts_left: int


class DrillRead(NamedTuple):
    session: InterviewSession
    current_question: InterviewQuestion | None
    questions: list[DrillQuestionRead]


def _states(parts: list[dict] | None) -> dict[FormatPart, PartState] | None:
    return (
        None
        if parts is None
        else {FormatPart(p["part"]): PartState(p["state"]) for p in parts}
    )


class DrillService:
    def __init__(
        self,
        repo: InterviewsRepository,
        chat_model: ChatModel,
        llm_max_tokens: int = 800,
        *,
        llm_budget_seconds: float = 30,
        clock: Callable[[], float] = time.monotonic,
        context: ContextManager = CONTEXT_MANAGER,
        tracer: Tracer | None = None,
        retrieval: RetrievalService | None = None,
        mark_max_tokens: int = 6000,
    ):
        self.repo = repo
        self.chat_model = chat_model
        self.clock = clock
        self.mark_max_tokens = mark_max_tokens
        self.retrieval = retrieval
        self.tracer = tracer or Tracer(None)
        self.interviewer = Interviewer(
            chat_model,
            context,
            max_tokens=llm_max_tokens,
            budget_seconds=llm_budget_seconds,
            clock=clock,
        )

    def start(self, user: User, data: DrillCreateIn) -> DrillState:
        interview_type = DRILL_INTERVIEW_TYPE[data.drill_type]
        session = InterviewSession(
            id=uuid.uuid7(),
            user_id=user.id,
            role=data.role,
            level=data.level,
            interview_type=interview_type,
            question_count=DRILL_QUESTION_COUNT,
            practice_style=PracticeStyle.drill,
            drill_type=data.drill_type,
        )
        bind_log_context(session=str(session.id))
        setup = InterviewSetup(
            session.id,
            data.role,
            data.level,
            interview_type,
            DRILL_QUESTION_COUNT,
            None,
        )
        trace = self.tracer.trace(
            "start-drill",
            user_id=str(user.id),
            session_id=str(session.id),
            input=data.model_dump(mode="json"),
        )
        planned = plan_questions(
            interview_type, DRILL_QUESTION_COUNT, session.id, data.drill_type
        )[0]
        with trace:
            self.repo.release()
            note_refs: list[InterviewSessionChunk] = []
            if self.retrieval is not None:
                # No job description and no profile: the notes come from the role and level alone. Never fails the start.
                retrieval = self.retrieval.retrieve(
                    setup.session_id,
                    setup.role,
                    setup.level,
                    summary=None,
                    job_description=None,
                    profile_query=None,
                )
                setup = setup._replace(reference_notes=tuple(retrieval.notes))
                note_refs = [
                    InterviewSessionChunk(
                        chunk_id=note.chunk_id,
                        rank=note.rank,
                        score=note.score,
                        mode=retrieval.mode,
                    )
                    for note in retrieval.notes
                ]
            try:
                written = self.interviewer.first_question(
                    setup.session_id, interviewer_inputs(setup, [], planned)
                )
            except InterviewerFailedError as exc:
                raise InterviewerUnavailableError(
                    INTERVIEWER_UNAVAILABLE_MESSAGE
                ) from exc
            first = llm_question(
                written,
                written.results,
                FIRST_POSITION,
                1,
                question_type=planned.question_type,
            )
            self.repo.start(session, [first], note_refs)
            return DrillState(session, first)

    def attempt(
        self, user: User, session_id: uuid.UUID, data: DrillAttemptIn
    ) -> AttemptResult:
        """Mark and store one answer to the current question. Every check and read comes first (no model call, nothing
        stored when one refuses); the read transaction ends before the marking call."""
        bind_log_context(session=str(session_id))
        session = self._owned_drill(user, session_id)
        if session.status != SessionStatus.in_progress:
            raise SessionNotInProgressError("This drill is not in progress")
        position = session.current_position
        question = self.repo.get_question(session.id, position)
        # One response for every mismatch (stale, future, foreign, random id), so ids can't be probed.
        if question is None or question.id != data.question_id:
            raise QuestionNotCurrentError(
                "This is not the current question of the drill"
            )
        previous = self.repo.list_attempts(question.id)
        if len(previous) >= MAX_DRILL_ATTEMPTS:
            raise DrillAttemptsUsedError("No attempts are left on this question")
        # The stored type is the drill's, whatever the writer's wording (EC24); the story angle comes from the plan.
        question_type = QuestionType(question.question_type)
        plan = plan_questions(
            InterviewType(session.interview_type),
            session.question_count,
            session.id,
            QuestionType(session.drill_type),
        )
        variant = plan[question.main_number - 1].variant
        question_id, question_text = question.id, question.text
        number = len(previous) + 1
        previous_parts = previous[-1].parts if previous else None
        self.repo.release()

        trace = self.tracer.trace(
            "drill-attempt",
            user_id=str(user.id),
            session_id=str(session_id),
            input={"question_id": str(question_id)},
        )
        with trace:
            outcome = self._mark(question_type, question_text, data.answer)
        result = outcome.result if outcome else None
        parts = (
            [
                {"part": m.part.value, "state": m.state.value, "quote": m.quote}
                for m in result.marks
            ]
            if result
            else None
        )
        tip = (
            drill_tip(question_type, variant, {m.part: m.state for m in result.marks})
            if result
            else None
        )
        calls = outcome.llm_results if outcome else []
        row = InterviewDrillAttempt(
            session_id=session_id,
            question_id=question_id,
            attempt_number=number,
            answer=data.answer,
            marked=result is not None,
            parts=parts,
            tip=tip,
            model=calls[-1].model if calls else None,
            prompt_version=outcome.prompt_version if outcome else None,
            prompt_tokens=sum_known([c.prompt_tokens for c in calls]),
            completion_tokens=sum_known([c.completion_tokens for c in calls]),
            latency_ms=sum(c.latency_ms for c in calls) if calls else None,
        )
        # False: a rival attempt took this number, or `next` moved the drill on while the model was marking.
        if not self.repo.record_attempt(row, position):
            raise QuestionNotCurrentError(
                "This is not the current question of the drill"
            )
        return AttemptResult(
            question_type,
            number,
            MAX_DRILL_ATTEMPTS - number,
            result is not None,
            parts,
            tip,
            previous_parts,
        )

    def _mark(
        self, question_type: QuestionType, question: str, answer: str
    ) -> FormatPartsOutcome | None:
        """AF3's marking call on this one answer, unchanged. It never raises; a surprise is stored as not marked."""
        try:
            return mark_format_parts(
                self.chat_model,
                question_type,
                question,
                [answer],
                max_tokens=self.mark_max_tokens,
                clock=self.clock,
            )
        except Exception as exc:  # noqa: BLE001  a marking surprise must not cost the candidate the attempt
            llm_logger.warning("mark_failed", error=type(exc).__name__)
            return None

    def _owned_drill(self, user: User, session_id: uuid.UUID) -> InterviewSession:
        session = owned_session(self.repo, user, session_id)
        if session.practice_style != PracticeStyle.drill:
            raise NotADrillError("This interview is not a drill")
        return session

    def next(self, user: User, session_id: uuid.UUID) -> DrillState:
        """Move to the next question (written with the drill's type, no decide call), or complete after the last. It
        needs an attempt on the current question. A failed write moves nothing, so `next` can be sent again."""
        bind_log_context(session=str(session_id))
        session = self._owned_drill(user, session_id)
        if session.status != SessionStatus.in_progress:
            raise SessionNotInProgressError("This drill is not in progress")
        position = session.current_position
        question = self.repo.get_question(session.id, position)
        assert (
            question is not None
        )  # an in-progress drill always has its current question
        attempts = self.repo.list_session_attempts(session.id)
        if not any(a.question_id == question.id for a in attempts):
            raise DrillAnswerNeededError(
                "Answer the question at least once before moving on"
            )
        main_number = question.main_number
        if main_number >= session.question_count:
            if not self.repo.advance_drill(session_id, None, position, completes=True):
                raise QuestionNotCurrentError(
                    "This is not the current question of the drill"
                )
            self.repo.refresh(session)
            return DrillState(session, None)

        interview_type = InterviewType(session.interview_type)
        setup = InterviewSetup(
            session_id,
            JobRole(session.role),
            Level(session.level),
            interview_type,
            session.question_count,
            None,
            None,
            tuple(self.repo.reference_notes(session_id)),
        )
        # What the writer sees: each earlier question with the candidate's latest answer to it, so it does not repeat.
        latest = {a.question_id: a.answer for a in attempts}
        turns = [
            QuestionTurn(q.text, q.category, latest[q.id], kind=q.kind)
            for q in self.repo.list_questions(session_id, position)
            if q.id in latest
        ]
        planned = plan_questions(
            interview_type,
            session.question_count,
            session_id,
            QuestionType(session.drill_type),
        )[main_number]
        self.repo.release()

        trace = self.tracer.trace(
            "drill-next", user_id=str(user.id), session_id=str(session_id), input={}
        )
        with trace:
            try:
                written = self.interviewer.first_question(
                    session_id, interviewer_inputs(setup, turns, planned)
                )
            except InterviewerFailedError as exc:
                raise InterviewerUnavailableError(
                    INTERVIEWER_UNAVAILABLE_MESSAGE
                ) from exc
        following = llm_question(
            written,
            written.results,
            position + 1,
            main_number + 1,
            question_type=planned.question_type,
        )
        if not self.repo.advance_drill(
            session_id, following, position, completes=False
        ):
            raise QuestionNotCurrentError(
                "This is not the current question of the drill"
            )
        self.repo.refresh(session, following)
        return DrillState(session, following)

    def get(self, user: User, session_id: uuid.UUID) -> DrillRead:
        """The drill as it stands: every question shown so far with its attempts and best attempt."""
        session = self._owned_drill(user, session_id)
        current = (
            None
            if session.status == SessionStatus.completed
            else self.repo.get_question(session.id, session.current_position)
        )
        attempts = self.repo.list_session_attempts(session.id)
        shown = []
        for question in self.repo.list_questions(session.id, session.current_position):
            mine = [a for a in attempts if a.question_id == question.id]
            best = best_attempt(
                QuestionType(question.question_type), [_states(a.parts) for a in mine]
            )
            is_current = current is not None and question.id == current.id
            shown.append(
                DrillQuestionRead(
                    question,
                    mine,
                    mine[best].attempt_number if best is not None else None,
                    MAX_DRILL_ATTEMPTS - len(mine) if is_current else 0,
                )
            )
        return DrillRead(session, current, shown)

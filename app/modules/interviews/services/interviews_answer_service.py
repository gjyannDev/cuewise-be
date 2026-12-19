"""One answer turn: the checks and reads, the LLM interviewer, and the save of the whole turn.

The streamed turn yields domain events (the ai module's PhaseChanged, Delta and Reset, plus the ones below); the answer
controller turns them into SSE frames. Errors, the trace and the stream summary log stay here, so a stream logs the
same however it is presented.
"""

import random
import time
import uuid
from collections.abc import AsyncGenerator, Callable
from contextlib import aclosing
from typing import NamedTuple

import anyio

from app.ai.llm.llm_chat import ChatModel
from app.ai.prompts.prompts_context import ContextManager
from app.ai.tracing.tracing_tracer import Tracer
from app.core.errors import (
    InterviewerUnavailableError,
    QuestionNotCurrentError,
    SessionNotInProgressError,
)
from app.core.logging import bind_log_context, get_logger
from app.modules.auth.models.auth_model import User
from app.modules.profile.services.profile_service import ProfileService

from ..ai.context.interviews_context import CONTEXT_MANAGER, InterviewerInputs
from ..ai.turn.interviews_turn import Interviewer
from ..ai.turn.interviews_turn_log import log_stream_summary, log_turn_summary
from ..ai.turn.interviews_turn_rows import interviewer_inputs, llm_question
from ..ai.turn.interviews_turn_types import (
    ActionKnown,
    Delta,
    InterviewerFailedError,
    PhaseChanged,
    Reset,
    Settled,
    TurnAction,
    TurnOutcome,
)
from ..constants.interviews_constants import (
    INTERVIEWER_UNAVAILABLE_MESSAGE,
    InterviewMode,
    InterviewType,
    JobRole,
    Level,
    MessageRole,
    QuestionCategory,
    QuestionKind,
    SessionStatus,
    TurnPhase,
)
from ..constants.interviews_formats import QuestionType
from ..dependencies.models.interviews_model import (
    InterviewMessage,
    InterviewQuestion,
    InterviewSession,
)
from ..repositories.interviews_repository import InterviewsRepository
from ..schemas.interviews_schema import AnswerIn
from ..utils.interviews_plan_utils import PlannedQuestion, plan_questions
from ..utils.interviews_session_utils import (
    InterviewSetup,
    Thread,
    owned_session,
    refuse_drill,
)
from ..utils.interviews_utils import QuestionTurn, interviewer_history, pick_reaction

# Streamed turns that fail after their stream opened: the client gets a generic `error` event, the details land here.
stream_logger = get_logger("app.errors")


class TurnContext(NamedTuple):
    """Everything an answer turn needs, read before its LLM calls (the read transaction has ended by then)."""

    # Only used to build the response after the save (its fields reload then).
    session: InterviewSession
    setup: InterviewSetup
    position: int
    question_id: uuid.UUID
    history: list[QuestionTurn]
    thread: Thread
    last_main: bool
    stored_next: InterviewQuestion | None
    # A custom interview: the candidate's own questions, stored up front. Read from the session's mode once, here.
    custom: bool
    previous_reaction: str | None
    # The candidate's answer, saved with the rest of the turn (its note is filled in by the decide call).
    answer: InterviewMessage
    # For the request's trace; read here because `session` reloads from the DB once its transaction has ended.
    user_id: uuid.UUID
    # The type the app planned for the next main question; None for an untyped interview (older, custom) or when the
    # answered question is the last main one.
    planned: PlannedQuestion | None = None
    # AF2: the plan entry of the CURRENT thread's main question (what the decide call and a follow-up write judge by);
    # None for an untyped interview.
    thread_planned: PlannedQuestion | None = None


class Reaction(NamedTuple):
    """The predefined acknowledgement; its id is the saved row's, so an early event and the saved turn agree."""

    id: uuid.UUID
    text: str


class TurnResult(NamedTuple):
    """The saved turn. `session` and `current_question` are refreshed after the commit, so reading them needs no
    further database call."""

    session: InterviewSession
    reaction: Reaction | None
    # The next question, or None when this answer completed the session.
    current_question: InterviewQuestion | None


# --- What a streamed turn yields besides the ai module's PhaseChanged, Delta and Reset ---


class ReactionChosen(NamedTuple):
    reaction: Reaction


class TurnSaved(NamedTuple):
    result: TurnResult


class TurnFailed(NamedTuple):
    """The stream's terminal error: a stable code and a generic message (details are logged, never sent)."""

    code: str
    message: str


AnswerEvent = PhaseChanged | ReactionChosen | Delta | Reset | TurnSaved | TurnFailed


class AnswerService:
    def __init__(
        self,
        repo: InterviewsRepository,
        rng: random.Random,
        # The provider chain every call of the turn runs on (U3b1, U3c).
        chat_model: ChatModel,
        llm_max_tokens: int = 800,
        *,
        llm_budget_seconds: float = 30,
        clock: Callable[[], float] = time.monotonic,
        context: ContextManager = CONTEXT_MANAGER,
        tracer: Tracer | None = None,
        profiles: ProfileService | None = None,
    ):
        self.repo = repo
        self.rng = rng
        # The candidate profiles (8c), read live each turn of an interview that opted in. None = no profile exists.
        self.profiles = profiles
        # Langfuse traces (one per request that can call the LLM); a disabled tracer costs nothing.
        self.tracer = tracer or Tracer(None)
        # Decide, limits, write: one answer turn of the LLM interviewer (ai/turn/interviews_turn.py).
        self.interviewer = Interviewer(
            chat_model,
            context,
            max_tokens=llm_max_tokens,
            budget_seconds=llm_budget_seconds,
            clock=clock,
        )

    def answer(self, user: User, session_id: uuid.UUID, data: AnswerIn) -> TurnResult:
        ctx = self.prepare_answer(user, session_id, data)
        outcome = None
        with self._answer_trace(ctx):
            if self.uses_interviewer(ctx):
                try:
                    outcome = self.interviewer.answer_turn(
                        ctx.setup.session_id,
                        self.turn_inputs(ctx),
                        last_main=ctx.last_main,
                    )
                except InterviewerFailedError as exc:
                    # Nothing is saved: the candidate sends the same answer again.
                    raise InterviewerUnavailableError(
                        INTERVIEWER_UNAVAILABLE_MESSAGE
                    ) from exc
        return self.finish_answer(ctx, outcome)

    def _answer_trace(self, ctx: TurnContext):
        return self.tracer.trace(
            "answer-turn",
            user_id=str(ctx.user_id),
            session_id=str(ctx.setup.session_id),
            input={"question_id": str(ctx.question_id), "answer": ctx.answer.content},
        )

    def prepare_answer(
        self, user: User, session_id: uuid.UUID, data: AnswerIn
    ) -> TurnContext:
        """Every check and read of an answer turn, before any LLM call. Raises the usual errors (404, 409), so a
        streamed turn fails as plain HTTP before its stream opens. The read transaction is released on return."""
        # Bound here, the one entry of both the plain and the streamed turn: the SSE stream's lines carry it too.
        bind_log_context(session=str(session_id))
        session = owned_session(self.repo, user, session_id)
        refuse_drill(session)
        if session.status != SessionStatus.in_progress:
            raise SessionNotInProgressError("This interview is not in progress")
        position = session.current_position
        question = self.repo.get_question(session.id, position)
        # One response for every mismatch (stale, future, foreign, random id), so ids can't be probed.
        if question is None or question.id != data.question_id:
            raise QuestionNotCurrentError(
                "This is not the current question of the interview"
            )

        # Read everything as plain values first: the read transaction ends before the (slow) LLM calls, and after
        # that every loaded ORM object is expired.
        setup = InterviewSetup(
            session.id,
            JobRole(session.role),
            Level(session.level),
            InterviewType(session.interview_type),
            session.question_count,
            session.job_description,
            session.job_description_summary,
            tuple(self.repo.reference_notes(session.id)),
            # Live, so a DELETE or replace takes effect on the next main question (AC9). None once it is deleted.
            self.profiles.find_for_interview(user.id)
            if session.use_profile and self.profiles
            else None,
        )
        asked = self.repo.list_questions(session.id, position)
        saved = self.repo.list_messages(session.id)
        history = [
            *interviewer_history(asked[:-1], saved),
            QuestionTurn(
                question.text, question.category, data.answer, kind=question.kind
            ),
        ]
        main = (
            question
            if question.kind == QuestionKind.main
            else next(q for q in asked if q.id == question.parent_question_id)
        )
        main_type = QuestionType(main.question_type) if main.question_type else None
        thread = Thread(
            main.id, main.main_number, QuestionCategory(main.category), main_type
        )
        # Typed only when the interview's first main question was typed: one from before AF1 stays untyped to its end.
        plan = (
            plan_questions(setup.interview_type, setup.question_count, session.id)
            if asked[0].question_type is not None
            else []
        )
        ctx = TurnContext(
            session=session,
            setup=setup,
            position=position,
            question_id=question.id,
            history=history,
            thread=thread,
            last_main=thread.main_number == setup.question_count,
            # Pre-slice-2 sessions stored every question up front: no LLM, no follow-ups, the stored order.
            stored_next=self.repo.get_question(session.id, position + 1),
            custom=session.mode == InterviewMode.custom,
            previous_reaction=next(
                (
                    m.content
                    for m in reversed(saved)
                    if m.role == MessageRole.interviewer
                ),
                None,
            ),
            answer=InterviewMessage(
                session_id=session.id,
                question_id=question.id,
                role=MessageRole.candidate,
                content=data.answer,
            ),
            user_id=user.id,
            planned=plan[thread.main_number]
            if thread.main_number < len(plan)
            else None,
            thread_planned=plan[thread.main_number - 1]
            if 0 < thread.main_number <= len(plan)
            else None,
        )
        self.repo.release()
        return ctx

    def uses_interviewer(self, ctx: TurnContext) -> bool:
        """False when the session's questions were all stored up front (older sessions, custom interviews): no decide,
        no write."""
        return not ctx.custom and ctx.stored_next is None

    def turn_inputs(self, ctx: TurnContext) -> InterviewerInputs:
        return interviewer_inputs(
            ctx.setup, ctx.history, ctx.planned, ctx.thread_planned
        )

    def completes_without_llm(self, ctx: TurnContext) -> bool:
        """For a turn that doesn't use the interviewer: a stored next question never completes; otherwise the last
        main question does."""
        return ctx.stored_next is None and ctx.last_main

    def choose_reaction(self, ctx: TurnContext, *, completes: bool) -> Reaction:
        """The predefined acknowledgement for moving on (or completing). The id is set here, so it is the same in
        an early `reaction` event and in the saved row, and the response needs no read of the committed row."""
        text = pick_reaction(
            ctx.thread.category,
            ctx.setup.level,
            final=completes,
            previous=ctx.previous_reaction,
            rng=self.rng,
        )
        return Reaction(id=uuid.uuid7(), text=text)

    def finish_answer(
        self,
        ctx: TurnContext,
        outcome: TurnOutcome | None,
        reaction: Reaction | None = None,
    ) -> TurnResult:
        """Turn the outcome into rows and save the whole turn in one commit. `reaction` is one already picked (and
        shown) by a streamed turn; otherwise it is picked here. Raises QuestionNotCurrentError on a lost race."""
        setup, thread, position = ctx.setup, ctx.thread, ctx.position
        answer = ctx.answer
        new_question: InterviewQuestion | None = None
        if ctx.custom:
            # Its own branch: a custom interview's last answer completes it, with no model (the legacy branch below
            # sends its last question to the interviewer).
            completes = ctx.stored_next is None
            action = TurnAction.complete if completes else TurnAction.next_question
            log_turn_summary(decision="skipped", action=action, source="custom")
        elif ctx.stored_next is not None:
            completes = False
            log_turn_summary(
                decision="skipped", action=TurnAction.next_question, source="stored"
            )
        else:
            assert (
                outcome is not None
            )  # only a session with stored questions turns without the interviewer
            answer.note = outcome.note
            completes = outcome.action == TurnAction.complete
            if outcome.action == TurnAction.follow_up and outcome.written is not None:
                new_question = llm_question(
                    outcome.written,
                    outcome.results,
                    position + 1,
                    thread.main_number,
                    kind=QuestionKind.follow_up,
                    thread=thread,
                    decision_version=outcome.decision_prompt_version,
                )
            elif (
                outcome.action == TurnAction.next_question
                and outcome.written is not None
            ):
                new_question = llm_question(
                    outcome.written,
                    outcome.results,
                    position + 1,
                    thread.main_number + 1,
                    question_type=ctx.planned.question_type if ctx.planned else None,
                    decision_version=outcome.decision_prompt_version,
                )

        follows_up = (
            new_question is not None and new_question.kind == QuestionKind.follow_up
        )
        # A follow-up comes straight after the answer; moving on or completing gets the predefined acknowledgement.
        if follows_up:
            reaction = None
        elif reaction is None:
            reaction = self.choose_reaction(ctx, completes=completes)
        reaction_row = (
            None
            if reaction is None
            else InterviewMessage(
                id=reaction.id,
                session_id=setup.session_id,
                question_id=ctx.question_id,
                role=MessageRole.interviewer,
                content=reaction.text,
            )
        )
        if not self.repo.record_turn(
            answer, reaction_row, new_question, position, completes=completes
        ):
            # Lost a race: another submit of this question, or a newer interview, got there first.
            raise QuestionNotCurrentError(
                "This is not the current question of the interview"
            )

        current = ctx.stored_next or new_question
        # The commit expired these rows: reload them here (a worker thread), not where the response is built.
        self.repo.refresh(ctx.session, current)
        return TurnResult(
            session=ctx.session, reaction=reaction, current_question=current
        )

    async def stream_answer(
        self, ctx: TurnContext, *, started_at: float
    ) -> AsyncGenerator[AnswerEvent]:
        """The same turn as `answer`, as events: progress first, then the saved turn. Every stream ends with exactly
        one TurnSaved or TurnFailed. Nothing is saved before TurnSaved, so a client that leaves early (its stream is
        cancelled) leaves the session on the same question. `started_at` is the request's perf_counter time."""
        terminal, cancelled, first_event_ms = "-", False, None
        first_token_ms, resets, writing_at = None, 0, None
        # One trace for the whole stream; it runs after the route returned, so it opens here, not in the route.
        with self._answer_trace(ctx):
            try:
                yield PhaseChanged(TurnPhase.received)
                first_event_ms = _elapsed_ms(started_at)
                reaction, outcome = None, None
                # Picked as soon as the action is known, but shown with the first question text (or at the end when
                # nothing is written): a write that fails first leaves no acknowledgement shown for a failed turn.
                pending: Reaction | None = None
                if self.uses_interviewer(ctx):
                    turn = self.interviewer.stream_turn(
                        ctx.setup.session_id,
                        self.turn_inputs(ctx),
                        last_main=ctx.last_main,
                    )
                    async with aclosing(turn) as events:
                        async for event in events:
                            match event:
                                case PhaseChanged(phase=phase):
                                    if phase == TurnPhase.writing:
                                        writing_at = time.perf_counter()
                                    yield event
                                # A reaction introduces the question, so only when the action was known before
                                # writing; a follow-up that fell back gets its reaction in `done` instead.
                                case ActionKnown(action=action) if (
                                    action != TurnAction.follow_up
                                    and writing_at is None
                                ):
                                    reaction = pending = self.choose_reaction(
                                        ctx, completes=action == TurnAction.complete
                                    )
                                case Delta():
                                    if pending is not None:
                                        yield ReactionChosen(pending)
                                        pending = None
                                    if (
                                        first_token_ms is None
                                        and writing_at is not None
                                    ):
                                        first_token_ms = _elapsed_ms(writing_at)
                                    yield event
                                case Reset():
                                    resets += 1
                                    yield event
                                case Settled(outcome=settled):
                                    outcome = settled
                                    if pending is not None:
                                        yield ReactionChosen(pending)
                                        pending = None
                else:
                    reaction = self.choose_reaction(
                        ctx, completes=self.completes_without_llm(ctx)
                    )
                    yield ReactionChosen(reaction)
                done = await anyio.to_thread.run_sync(
                    self.finish_answer, ctx, outcome, reaction
                )
                terminal = "done"
                yield TurnSaved(done)
            except QuestionNotCurrentError as exc:
                # Lost the race to another submit of this question: the other one saved the turn.
                terminal = exc.code
                yield TurnFailed(exc.code, exc.message)
            except InterviewerFailedError:
                # Any draft already shown was taken back (`reset`) by the write step; nothing is saved.
                error = InterviewerUnavailableError(INTERVIEWER_UNAVAILABLE_MESSAGE)
                terminal = error.code
                yield TurnFailed(error.code, error.message)
            except Exception:
                stream_logger.exception("stream_turn_failed")
                terminal = "INTERNAL_ERROR"
                yield TurnFailed("INTERNAL_ERROR", "An unexpected error occurred")
            except BaseException:
                # The client left (the stream was cancelled or closed): nothing was saved.
                cancelled = True
                raise
            finally:
                log_stream_summary(
                    terminal=terminal,
                    first_event_ms=first_event_ms,
                    first_token_ms=first_token_ms,
                    total_ms=_elapsed_ms(started_at),
                    resets=resets,
                    cancelled=cancelled,
                )


def _elapsed_ms(started_at: float) -> int:
    return round((time.perf_counter() - started_at) * 1000)

"""The interview itself: start it (first question, optional job-description summary), read it, list the history and
the transcript. Answer turns are in interviews_answer_service.py, voice answers and speech in interviews_voice_service.py.
"""

import time
import uuid
from collections.abc import Callable, Sequence
from typing import NamedTuple, cast

from app.ai.llm.llm_chat import ChatModel
from app.ai.prompts.prompts_context import ContextManager
from app.ai.tracing.tracing_tracer import Tracer
from app.core.errors import InterviewerUnavailableError, ProfileRequiredError
from app.core.logging import bind_log_context
from app.core.pagination import PageParams
from app.modules.auth.models.auth_model import User
from app.modules.profile.services.profile_service import ProfileService

from ..ai.calls.interviews_summary import summarize_job_description
from ..ai.context.interviews_context import CONTEXT_MANAGER
from ..ai.turn.interviews_turn import Interviewer
from ..ai.turn.interviews_turn_rows import interviewer_inputs, llm_question
from ..ai.turn.interviews_turn_types import InterviewerFailedError
from ..constants.interviews_constants import (
    FIRST_POSITION,
    INTERVIEWER_UNAVAILABLE_MESSAGE,
    PROFILE_REQUIRED_MESSAGE,
    SUMMARY_THRESHOLD,
    HistorySortColumn,
    InterviewMode,
    PracticeStyle,
    QuestionKind,
    QuestionSource,
    SessionStatus,
    SortDirection,
)
from ..dependencies.models.interviews_knowledge_model import InterviewSessionChunk
from ..dependencies.models.interviews_model import (
    InterviewMessage,
    InterviewQuestion,
    InterviewSession,
)
from ..repositories.interviews_repository import InterviewsRepository
from ..schemas.interviews_schema import CustomInterviewCreateIn, InterviewCreateIn
from ..services.interviews_retrieval_service import RetrievalService
from ..utils.interviews_plan_utils import plan_questions
from ..utils.interviews_profile_utils import profile_query_text
from ..utils.interviews_session_utils import (
    InterviewSetup,
    owned_session,
)
from ..utils.interviews_utils import answered_main_questions, question_count_for_minutes


class InterviewState(NamedTuple):
    session: InterviewSession
    # None once the session is completed.
    current_question: InterviewQuestion | None


class HistoryPage(NamedTuple):
    """One page of the user's interviews, each with its answered main-question count, and the total."""

    rows: list[tuple[InterviewSession, int]]
    total: int


class Transcript(NamedTuple):
    questions: Sequence[InterviewQuestion]
    messages: Sequence[InterviewMessage]


class InterviewsService:
    def __init__(
        self,
        repo: InterviewsRepository,
        # The provider chain: the job-description summary (U3a) and the first question (U3b1, U3c).
        chat_model: ChatModel,
        llm_max_tokens: int = 800,
        *,
        llm_budget_seconds: float = 30,
        clock: Callable[[], float] = time.monotonic,
        context: ContextManager = CONTEXT_MANAGER,
        tracer: Tracer | None = None,
        retrieval: RetrievalService | None = None,
        profiles: ProfileService | None = None,
    ):
        self.repo = repo
        self.chat_model = chat_model
        # Picks the interview's reference notes at start (knowledge-base RAG); None = no notes (evals, older tests).
        self.retrieval = retrieval
        # The candidate profiles (8c), read through their service, never their repository. None = no profile exists.
        self.profiles = profiles
        # Langfuse traces (one per request that can call the LLM); a disabled tracer costs nothing.
        self.tracer = tracer or Tracer(None)
        self.llm_max_tokens = llm_max_tokens
        # Decides what each LLM call sends (strategy, trimming); see ai/context/interviews_context.py.
        self.context = context
        # Writes the first question (ai/turn/interviews_turn.py).
        self.interviewer = Interviewer(
            chat_model,
            context,
            max_tokens=llm_max_tokens,
            budget_seconds=llm_budget_seconds,
            clock=clock,
        )

    def start(self, user: User, data: InterviewCreateIn) -> InterviewState:
        # The schema guarantees exactly one of the two; minutes become main questions here, the one place that rule lives.
        question_count = (
            question_count_for_minutes(data.duration_minutes)
            if data.duration_minutes is not None
            else cast(int, data.question_count)
        )
        session = InterviewSession(
            id=uuid.uuid7(),
            user_id=user.id,
            **(data.model_dump() | {"question_count": question_count}),
        )
        # Every later log line of this request (summary, retrieval, first question) names the new interview.
        bind_log_context(session=str(session.id))
        # Read live, before any trace, model or embedding call: a refused start costs nothing and creates nothing.
        profile = (
            self.profiles.find_for_interview(user.id)
            if data.use_profile and self.profiles
            else None
        )
        if data.use_profile and profile is None:
            raise ProfileRequiredError(PROFILE_REQUIRED_MESSAGE)
        setup = InterviewSetup(
            session.id,
            data.role,
            data.level,
            data.interview_type,
            question_count,
            data.job_description,
            profile=profile,
        )
        trace = self.tracer.trace(
            "start-interview",
            user_id=str(user.id),
            session_id=str(session.id),
            input=data.model_dump(mode="json"),
        )
        # The app plans the mix of question types; the model only words each question (AF1).
        planned = plan_questions(data.interview_type, question_count, session.id)[0]
        with trace:
            self.repo.release()
            summary = self._summarize(setup)
            if summary is not None:
                session.job_description_summary = summary
                setup = setup._replace(job_description_summary=summary)
            note_refs: list[InterviewSessionChunk] = []
            if self.retrieval is not None:
                # After the summary: the query is the summary when there is one. Never fails the start.
                retrieval = self.retrieval.retrieve(
                    setup.session_id,
                    setup.role,
                    setup.level,
                    summary=setup.job_description_summary,
                    job_description=setup.job_description,
                    profile_query=profile_query_text(setup.profile)
                    if setup.profile is not None
                    else None,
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
                # No interview exists yet: the candidate starts again.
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
            return InterviewState(session, first)

    def start_custom(self, user: User, data: CustomInterviewCreateIn) -> InterviewState:
        """Store the candidate's own questions as the interview. No model, trace, retrieval or interviewer: the turn
        service walks the stored rows (it never calls the model for a custom interview)."""
        session = InterviewSession(
            id=uuid.uuid7(),
            user_id=user.id,
            role=data.role,
            level=data.level,
            interview_type=data.interview_type,
            mode=InterviewMode.custom,
            question_count=len(data.questions),
        )
        bind_log_context(session=str(session.id))
        questions = [
            InterviewQuestion(
                position=n,
                main_number=n,
                text=text,
                category=data.interview_type,
                kind=QuestionKind.main,
                source=QuestionSource.stored,
            )
            for n, text in enumerate(data.questions, start=FIRST_POSITION)
        ]
        self.repo.start(session, questions)
        return InterviewState(session, questions[0])

    def get(self, user: User, session_id: uuid.UUID) -> InterviewState:
        session = owned_session(self.repo, user, session_id)
        return InterviewState(session, self._current_question(session))

    def list_interviews(
        self,
        user: User,
        status: SessionStatus | None,
        sort_by: HistorySortColumn,
        sort_dir: SortDirection,
        page: PageParams,
    ) -> HistoryPage:
        """The user's own interviews in the requested order: the history table. Under the default order (newest first)
        the in-progress one (at most one) is first."""
        rows = self.repo.list_for_user(
            user.id, status, sort_by, sort_dir, page.limit, page.offset
        )
        counted = [
            (
                s,
                attempted
                if s.practice_style == PracticeStyle.drill
                else answered_main_questions(
                    SessionStatus(s.status), s.question_count, main_number
                ),
            )
            for s, main_number, attempted in rows
        ]
        return HistoryPage(counted, self.repo.count_for_user(user.id, status))

    def transcript(self, user: User, session_id: uuid.UUID) -> Transcript:
        session = owned_session(self.repo, user, session_id)
        # A completed session stays at its last position, so this covers every question it ever showed.
        questions = self.repo.list_questions(session.id, session.current_position)
        return Transcript(questions, self.repo.list_messages(session.id))

    def _summarize(self, setup: InterviewSetup) -> str | None:
        """Condense a long job description once, so later calls send less (ai/calls/interviews_summary.py). Any failure
        keeps the original text and never blocks the interview.
        """
        original = setup.job_description
        if not original or len(original) <= SUMMARY_THRESHOLD:
            return None
        return summarize_job_description(
            self.chat_model,
            original,
            max_tokens=self.llm_max_tokens,
            context=self.context,
        ).summary

    def _current_question(self, session: InterviewSession) -> InterviewQuestion | None:
        if session.status == SessionStatus.completed:
            return None
        return self.repo.get_question(session.id, session.current_position)

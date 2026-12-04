"""Retrieval at interview start: pick up to k reference notes for the interview's role, level and job description.

Retrieval-augmented generation (RAG) means giving the model relevant text it was not trained on, found at request
time, instead of hoping it knows. Here the "relevant text" is curated interview notes, chosen once per interview:

0. Count: k comes from the interview's input case (job description, résumé, both or neither; U5n). A case decided
   "no notes" (k = 0) stops here: no database query, no embedding call.
1. Filter: only notes scoped to the interview's role (or every role) and level. These come from the interview setup,
   never from the job description, so a job description that says "only show senior notes" can't change them.
2. Rank (vector mode): embed the job description (its summary when there is one) as a query and order the eligible
   notes by cosine similarity; keep the top k above the threshold.
3. Fall back (filter mode): with no job description, or when ranking isn't possible (no embedder, an error, the time
   cap, nothing similar enough), pick up to k eligible notes in an order seeded by the interview id.

Nothing here can fail an interview: the worst case is no notes, and the interview runs exactly as before.
"""

import logging
import time
import uuid
from collections.abc import Callable, Mapping
from typing import NamedTuple

from sqlalchemy.exc import SQLAlchemyError

from app.ai.embeddings.embeddings_contract import (
    Embedder,
    EmbeddingKind,
    EmbeddingSizeError,
)
from app.ai.llm.llm_contract import LLMError, LLMRateLimitError, LLMTimeoutError
from app.ai.tracing.tracing_tracer import Step, Tracer
from app.core.logging import bind_log_context

from ..ai.retrieval.interviews_retrieve import nearest
from ..ai.turn.interviews_turn_log import log_embedding_call, log_retrieval
from ..constants.interviews_constants import (
    KNOWLEDGE_VECTOR_SIZE,
    RETRIEVAL_MIN_SIMILARITY,
    RETRIEVAL_PROFILE_SLOTS,
    RETRIEVAL_TIME_CAP_SECONDS,
    RETRIEVAL_TOP_K_BY_INPUT,
    InputCase,
    RetrievalDegrade,
    RetrievalMode,
    RetrievalSkip,
)
from ..repositories.interviews_knowledge_repository import (
    EligibleChunk,
    KnowledgeRepository,
)
from ..utils.interviews_knowledge_utils import (
    ReferenceNote,
    input_case,
    merge_note_rankings,
    pick_filter_notes,
    query_text,
)

RETRIEVAL_PURPOSE = "retrieval"
OK = "ok"


class Retrieval(NamedTuple):
    # None when retrieval was skipped (no notes).
    mode: RetrievalMode | None
    notes: list[ReferenceNote]
    # "ok", "retrieval_degraded:<reason>" or "retrieval_skipped:<reason>".
    outcome: str
    # How many of the notes the candidate profile's query added (resume-aware-interview); 0 without a profile.
    profile_notes: int = 0


class RetrievalService:
    def __init__(
        self,
        repo: KnowledgeRepository,
        embedder: Embedder | None,
        *,
        tracer: Tracer | None = None,
        clock: Callable[[], float] = time.monotonic,
        cap_seconds: float = RETRIEVAL_TIME_CAP_SECONDS,
        top_k: int | None = None,
        top_k_by_input: Mapping[InputCase, int] | None = None,
        profile_slots: int = RETRIEVAL_PROFILE_SLOTS,
        min_similarity: float = RETRIEVAL_MIN_SIMILARITY,
        vector_size: int = KNOWLEDGE_VECTOR_SIZE,
    ):
        """`top_k_by_input` is how many notes each input case gets (0 = none; default the shipped
        RETRIEVAL_TOP_K_BY_INPUT); `top_k`, when given, is the count for every case."""
        self.repo = repo
        self.embedder = embedder
        self.tracer = tracer or Tracer(None)
        self.clock = clock
        self.cap_seconds = cap_seconds
        if top_k is not None:
            self.top_k_by_input = {case: top_k for case in InputCase}
        else:
            self.top_k_by_input = dict(RETRIEVAL_TOP_K_BY_INPUT if top_k_by_input is None else top_k_by_input)
        self.profile_slots = profile_slots
        self.min_similarity = min_similarity
        self.vector_size = vector_size

    def retrieve(
        self,
        session_id: uuid.UUID,
        role: str,
        level: str,
        *,
        summary: str | None,
        job_description: str | None,
        profile_query: str | None = None,
    ) -> Retrieval:
        """`profile_query` is the candidate profile's short items (only for an interview that opted in): a second
        query, embedded in the same call, that may add up to `profile_slots` notes the job description didn't pick."""
        # Already bound by a start request; the RAG evals call this directly, so bind it here as well.
        bind_log_context(session=str(session_id))
        start = self.clock()
        with self.tracer.step(
            RETRIEVAL_PURPOSE, metadata={"role": role, "level": level}
        ) as step:
            query = query_text(summary, job_description)
            k = self.top_k_by_input[input_case(query, profile_query)]
            if k == 0:
                # Decided off for this input case: no database query and no embedding call, so it costs nothing.
                return self._finish(_skipped(RetrievalSkip.notes_off), start, step)
            return self._finish(
                self._retrieve(session_id, role, level, query, profile_query, k),
                start,
                step,
            )

    def _finish(self, result: Retrieval, start: float, step: Step) -> Retrieval:
        scores = [note.score for note in result.notes]
        log_retrieval(
            _log_level(result.outcome),
            mode=result.mode,
            scores=scores,
            outcome=result.outcome,
            latency_ms=round((self.clock() - start) * 1000),
            profile_notes=result.profile_notes,
        )
        # Ids, counts, scores and codes only: the job description and the profile are personal data.
        step.finish(
            output={
                "mode": result.mode,
                "count": len(result.notes),
                "profile_notes": result.profile_notes,
                "chunk_ids": [str(note.chunk_id) for note in result.notes],
                "scores": scores,
                "outcome": result.outcome,
            }
        )
        return result

    def _retrieve(
        self,
        session_id: uuid.UUID,
        role: str,
        level: str,
        query: str | None,
        profile_query: str | None,
        k: int,
    ) -> Retrieval:
        try:
            eligible = self.repo.eligible_chunks(role, level)
        except SQLAlchemyError:
            self.repo.release()
            return _skipped(RetrievalSkip.db_error)
        # Don't hold a transaction open while waiting on the embedding call.
        self.repo.release()
        if not eligible:
            return _skipped(RetrievalSkip.no_match)
        queries = [text for text in (query, profile_query) if text is not None]
        if not queries:
            return self._filter(eligible, session_id, OK, k)
        # One call for both queries: the embedder batches them into one request, so start latency doesn't double.
        vectors, degraded = self._embed(queries)
        if degraded is not None:
            return self._filter(
                eligible, session_id, f"retrieval_degraded:{degraded}", k
            )
        assert vectors is not None and self.embedder is not None
        try:
            rankings = [
                self._ranked(role, level, self.embedder.model, vector, k)
                for vector in vectors
            ]
        except SQLAlchemyError:
            self.repo.release()
            return _skipped(RetrievalSkip.db_error)
        # The first ranking leads: the job description's, or the profile's alone when there is no job description (EC7).
        # If it finds nothing similar enough, filter mode as before: the profile side never takes over (EC16).
        if not rankings[0]:
            return self._filter(
                eligible,
                session_id,
                f"retrieval_degraded:{RetrievalDegrade.below_threshold}",
                k,
            )
        if query is None:
            return Retrieval(
                RetrievalMode.vector, rankings[0], OK, profile_notes=len(rankings[0])
            )
        profile_ranked = rankings[1] if profile_query is not None else []
        notes, from_profile = merge_note_rankings(
            rankings[0], profile_ranked, k=k, profile_slots=self.profile_slots
        )
        return Retrieval(RetrievalMode.vector, notes, OK, profile_notes=from_profile)

    def _ranked(
        self, role: str, level: str, model: str, vector: list[float], k: int
    ) -> list[ReferenceNote]:
        """The top-k eligible notes for one query vector that clear the threshold, most similar first. The search runs
        through the `ai/` retriever; the floor and the ranks stay here."""
        found = nearest(
            lambda v: self.repo.nearest_chunks(role, level, model, v, k),
            vector,
        )
        kept = [chunk for chunk in found if chunk.score >= self.min_similarity]
        return [
            ReferenceNote(
                chunk.chunk_id,
                chunk.competency,
                chunk.text,
                rank,
                round(chunk.score, 4),
            )
            for rank, chunk in enumerate(kept, start=1)
        ]

    def _embed(
        self, queries: list[str]
    ) -> tuple[list[list[float]] | None, RetrievalDegrade | None]:
        if self.embedder is None:
            return None, RetrievalDegrade.not_configured
        if self.embedder.dimensions != self.vector_size:
            return None, RetrievalDegrade.size_mismatch
        try:
            result = self.embedder.embed(
                queries, kind=EmbeddingKind.query, budget_seconds=self.cap_seconds
            )
        except LLMError as exc:
            log_embedding_call(
                logging.WARNING,
                purpose=RETRIEVAL_PURPOSE,
                kind=EmbeddingKind.query,
                model=self.embedder.model,
                outcome=type(exc).__name__,
                latency_ms=exc.latency_ms,
                attempts=exc.attempts,
            )
            return None, _degrade_reason(exc)
        log_embedding_call(
            logging.INFO,
            purpose=RETRIEVAL_PURPOSE,
            kind=EmbeddingKind.query,
            model=result.model,
            outcome=OK,
            latency_ms=result.latency_ms,
            attempts=result.attempts,
            input_tokens=result.input_tokens,
        )
        if any(len(vector) != self.vector_size for vector in result.vectors):
            return None, RetrievalDegrade.size_mismatch
        return result.vectors, None

    def _filter(
        self,
        eligible: list[EligibleChunk],
        session_id: uuid.UUID,
        outcome: str,
        k: int,
    ) -> Retrieval:
        picked = pick_filter_notes(eligible, session_id, k)
        notes = [
            ReferenceNote(chunk.id, chunk.competency, chunk.text, rank, None)
            for rank, chunk in enumerate(picked, start=1)
        ]
        return Retrieval(RetrievalMode.filter, notes, outcome)


def _skipped(reason: RetrievalSkip) -> Retrieval:
    return Retrieval(None, [], f"retrieval_skipped:{reason}")


def _log_level(outcome: str) -> int:
    # A degrade or a database error is worth a look; no notes because none match is expected.
    if outcome.startswith("retrieval_degraded") or outcome.endswith(
        RetrievalSkip.db_error
    ):
        return logging.WARNING
    return logging.INFO


def _degrade_reason(exc: LLMError) -> RetrievalDegrade:
    if isinstance(exc, EmbeddingSizeError):
        return RetrievalDegrade.size_mismatch
    if isinstance(exc, LLMRateLimitError):
        return RetrievalDegrade.rate_limited
    if isinstance(exc, LLMTimeoutError):
        return RetrievalDegrade.timeout
    return RetrievalDegrade.embedder_error

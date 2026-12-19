from datetime import datetime
from typing import Annotated, Literal, NamedTuple, Self
from urllib.parse import urlsplit
from uuid import UUID

from pydantic import (
    AfterValidator,
    BaseModel,
    ConfigDict,
    Field,
    StringConstraints,
    field_validator,
    model_validator,
)

from app.core.pagination import Page

from ..constants.interviews_constants import (
    CATEGORY_CRITERIA,
    CUSTOM_QUESTION_MAX_LENGTH,
    CUSTOM_QUESTIONS_MAX_ITEMS,
    DURATION_MINUTES_CHOICES,
    JOB_DESCRIPTION_MAX_LENGTH,
    JOB_PASTE_MAX_CHARS,
    JOB_URL_MAX_LENGTH,
    MAX_ANSWER_LENGTH,
    MAX_QUESTION_COUNT,
    MIN_QUESTION_COUNT,
    SCORE_MAX,
    SCORE_MIN,
    V1_CRITERIA,
    Criterion,
    FeedbackStatus,
    InterviewMode,
    InterviewType,
    JobRole,
    JobTextFormat,
    Level,
    LevelGroup,
    MessageKind,
    MessageRole,
    PracticeStyle,
    QuestionCategory,
    QuestionKind,
    SessionStatus,
    StreamEvent,
    TurnPhase,
)
from ..constants.interviews_formats import (
    TYPE_CRITERIA,
    FormatPart,
    PartState,
    QuestionType,
)

NonBlankStr = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class RubricEntry(BaseModel):
    """What one criterion asks, an anchor per score, and what each level group needs."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    question: NonBlankStr
    levels: dict[int, NonBlankStr]
    expectations: dict[LevelGroup, NonBlankStr]

    @model_validator(mode="after")
    def _complete(self) -> Self:
        if sorted(self.levels) != list(range(SCORE_MIN, SCORE_MAX + 1)):
            raise ValueError(f"needs one anchor for each score {SCORE_MIN}-{SCORE_MAX}")
        if set(self.expectations) != set(LevelGroup):
            raise ValueError("needs an expectation for every level group")
        return self


class RubricCriterion(RubricEntry):
    """One criterion of the v1 feedback rubric, which belongs to a category."""

    category: QuestionCategory


class Rubric(BaseModel):
    """The feedback rubric file: ground truth for every score, versioned like a prompt."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    version: NonBlankStr
    criteria: dict[Criterion, RubricCriterion]

    @model_validator(mode="after")
    def _covers_every_criterion(self) -> Self:
        if set(self.criteria) != V1_CRITERIA:
            raise ValueError(
                f"missing criteria: {sorted(V1_CRITERIA - set(self.criteria))}"
            )
        wrong = [
            c
            for c, entry in self.criteria.items()
            if c not in CATEGORY_CRITERIA[entry.category]
        ]
        if wrong:
            raise ValueError(f"criteria in the wrong category: {wrong}")
        return self


class TypedRubric(BaseModel):
    """The v2 feedback rubric file (AF2): the criteria of each question type, with that type's own anchors."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    version: NonBlankStr
    types: dict[QuestionType, dict[Criterion, RubricEntry]]

    @model_validator(mode="after")
    def _each_type_has_exactly_its_criteria(self) -> Self:
        if set(self.types) != set(QuestionType):
            raise ValueError(
                f"needs every question type: {sorted(set(QuestionType) - set(self.types))}"
            )
        for question_type, entries in self.types.items():
            if set(entries) != set(TYPE_CRITERIA[question_type]):
                raise ValueError(
                    f"{question_type.value} needs exactly {[c.value for c in TYPE_CRITERIA[question_type]]}"
                )
        return self


class InterviewCreateIn(BaseModel):
    # forbid: server-owned fields like status or user_id can never come from the client.
    model_config = ConfigDict(extra="forbid")

    role: JobRole
    level: Level
    interview_type: InterviewType
    # Exactly one length field (checked below). strict: reject "3", 2.5 and 10.0 instead of coercing them.
    duration_minutes: int | None = Field(default=None, strict=True)
    question_count: int | None = Field(
        default=None, ge=MIN_QUESTION_COUNT, le=MAX_QUESTION_COUNT, strict=True
    )
    # Untrusted text a later story puts into prompts: trimmed, bounded, blank stored as null.
    job_description: Annotated[
        str | None,
        StringConstraints(strip_whitespace=True, max_length=JOB_DESCRIPTION_MAX_LENGTH),
        AfterValidator(lambda v: v or None),
    ] = None
    # Opt-in: send the stored résumé profile to the model on main questions. strict: "true" and 1 are refused.
    use_profile: bool = Field(default=False, strict=True)
    # AF3a: show the question's format card in Join Now. Display only; strict like use_profile.
    show_format_hint: bool = Field(default=False, strict=True)

    @field_validator("duration_minutes")
    @classmethod
    def _minutes_are_a_choice(cls, v: int | None) -> int | None:
        if v is not None and v not in DURATION_MINUTES_CHOICES:
            raise ValueError(
                f"duration_minutes must be one of {DURATION_MINUTES_CHOICES}"
            )
        return v

    @model_validator(mode="after")
    def _exactly_one_length(self) -> Self:
        if (self.duration_minutes is None) == (self.question_count is None):
            raise ValueError("send exactly one of duration_minutes and question_count")
        return self


def _clean_questions(questions: list[str]) -> list[str]:
    # The messages name the limit, never the pasted text (it is untrusted and personal).
    kept = [q for q in questions if q]
    if not MIN_QUESTION_COUNT <= len(kept) <= MAX_QUESTION_COUNT:
        raise ValueError(f"send {MIN_QUESTION_COUNT} to {MAX_QUESTION_COUNT} questions")
    return kept


class CustomInterviewCreateIn(BaseModel):
    """An interview made of the candidate's own questions. One category for the whole list (no `mixed`)."""

    model_config = ConfigDict(extra="forbid")

    role: JobRole
    level: Level
    interview_type: Literal[InterviewType.behavioral, InterviewType.technical]
    # Each item is trimmed and bounded (its index shows in a 422); blanks are dropped, then the count is checked. The raw
    # list is capped first, so blank padding is refused without work. A NUL character is refused too: Postgres can't
    # store it, so it would otherwise surface as a 500.
    questions: Annotated[
        list[
            Annotated[
                str,
                StringConstraints(
                    strict=True,
                    strip_whitespace=True,
                    max_length=CUSTOM_QUESTION_MAX_LENGTH,
                    pattern=r"^[^\x00]*$",
                ),
            ]
        ],
        Field(max_length=CUSTOM_QUESTIONS_MAX_ITEMS),
        AfterValidator(_clean_questions),
    ]


class DrillCreateIn(BaseModel):
    """AF4a: a drill is one question type; its length, interview type and every other setting are fixed by the server."""

    model_config = ConfigDict(extra="forbid")

    role: JobRole
    level: Level
    drill_type: QuestionType


class SessionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    role: JobRole
    level: Level
    interview_type: InterviewType
    question_count: int
    duration_minutes: int | None
    job_description: str | None
    use_profile: bool
    show_format_hint: bool
    mode: InterviewMode
    # AF4a: `interview` for every realistic interview and every session from before drills.
    practice_style: PracticeStyle
    drill_type: QuestionType | None
    status: SessionStatus
    created_at: datetime


class QuestionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    position: int
    text: str
    category: QuestionCategory
    # AF3a: the format card's type. Null for questions from before AF1 and for custom interviews.
    question_type: QuestionType | None = None
    # Read from the row's `kind`; named so it can't be confused with a transcript item's kind.
    question_kind: QuestionKind = Field(validation_alias="kind")
    # The main question this belongs to ("Question 3 of 5"); a follow-up shares its main question's number.
    main_number: int


class InterviewOut(BaseModel):
    session: SessionOut
    # None once the session is completed.
    current_question: QuestionOut | None


class InterviewListItemOut(BaseModel):
    """One row of the history table. No job description or interview content: the row is all the table needs."""

    id: UUID
    role: JobRole
    level: Level
    interview_type: InterviewType
    mode: InterviewMode
    status: SessionStatus
    question_count: int
    duration_minutes: int | None
    # Main questions finished, 0..question_count; follow-ups don't count ("answered 2 of 5").
    answered_count: int
    created_at: datetime
    practice_style: PracticeStyle
    drill_type: QuestionType | None


class InterviewListOut(Page[InterviewListItemOut]):
    pass


class AnswerIn(BaseModel):
    model_config = ConfigDict(extra="forbid")

    # The question being answered; must be the session's current one, so a double-click can't answer the next.
    question_id: UUID
    # Untrusted text that goes to the LLM: trimmed and bounded (it is resent on every later turn).
    answer: Annotated[
        str,
        StringConstraints(
            strip_whitespace=True, min_length=1, max_length=MAX_ANSWER_LENGTH
        ),
    ]


class ReactionOut(BaseModel):
    id: UUID
    text: str


class AnswerOut(BaseModel):
    session: SessionOut
    # A predefined acknowledgement when the interview moves to the next main question or completes; None when the
    # next question is a follow-up (it comes straight away, with nothing in between).
    reaction: ReactionOut | None
    # The next question, or None when this answer completed the session.
    current_question: QuestionOut | None


class TranscriptItemOut(BaseModel):
    """One line of the chat as the user saw it. Usage metadata (model, tokens) is never part of it."""

    id: UUID
    question_id: UUID
    position: int
    role: MessageRole
    kind: MessageKind
    text: str
    # None for questions: they are stored when the session starts, not when they are shown.
    created_at: datetime | None
    # Of the question this item belongs to (answers and reactions share their question's).
    question_kind: QuestionKind
    main_number: int


class TranscriptOut(BaseModel):
    # Bounded by the 10-question cap and 2 follow-ups each (at most 90 items), so deliberately not paginated.
    items: list[TranscriptItemOut]


class TranscriptionOut(BaseModel):
    """POST /interviews/{id}/transcriptions: what the candidate said, for them to review. Not saved as an answer."""

    model_config = ConfigDict(extra="forbid")

    text: str


class LiveTokenOut(BaseModel):
    """POST /interviews/{id}/live-token: what the call screen needs to join the interview's LiveKit room. `token` is a
    credential: never log it. `expires_at` (UTC) is the last moment it can be used to join."""

    model_config = ConfigDict(extra="forbid")

    url: str
    token: str
    room: str
    expires_at: datetime


def _job_url(value: str) -> str:
    """Shape only: http(s), a host, a valid port, no credentials. Whether the address may be reached is the fetcher's
    job (it re-checks every redirect too). Messages never echo the URL."""
    parts = urlsplit(value)
    try:
        parts.port  # noqa: B018 - raises on a non-numeric or out-of-range port
    except ValueError as exc:
        raise ValueError("the port is not valid") from exc
    if parts.scheme.lower() not in {"http", "https"}:
        raise ValueError("only http and https links are accepted")
    if not parts.hostname:
        raise ValueError("the link has no host")
    if "@" in parts.netloc:
        raise ValueError("links with a user name or password are not accepted")
    return value


class JobUrlIn(BaseModel):
    """POST /interviews/job-url: a job posting link to read the job description from."""

    model_config = ConfigDict(extra="forbid")

    url: Annotated[
        str,
        StringConstraints(
            strip_whitespace=True, min_length=1, max_length=JOB_URL_MAX_LENGTH
        ),
        AfterValidator(_job_url),
    ]


class JobTextIn(BaseModel):
    """POST /interviews/job-text: a whole posting page the candidate copied from their own browser (for sites that
    block our fetch). Send the clipboard's HTML copy when there is one, else its plain text."""

    model_config = ConfigDict(extra="forbid")

    content: Annotated[
        str,
        StringConstraints(
            strip_whitespace=True, min_length=1, max_length=JOB_PASTE_MAX_CHARS
        ),
    ]
    format: JobTextFormat


class JobUrlOut(BaseModel):
    """The posting's text for the candidate to review and edit, then send as `job_description` when starting. Also the
    response of POST /interviews/job-text (same shape, same rules)."""

    model_config = ConfigDict(extra="forbid")

    text: str
    truncated: bool = Field(
        description=f"True when the text was cut to {JOB_DESCRIPTION_MAX_LENGTH} characters."
    )


# --- End-of-interview feedback (POST and GET /interviews/{id}/feedback) ---


class FeedbackEvidenceOut(BaseModel):
    criterion: Criterion
    # Verified by the code: these exact words appear in the candidate's answers to this question.
    quote: str
    reason: str


class FeedbackPartOut(BaseModel):
    """One part of the question type's format. The wording is the app's own; the model writes none of it."""

    part: FormatPart
    label: str
    state: PartState
    # Only for a present part: the candidate's own words, verified against the answers.
    quote: str | None
    # Only for a missing part: one plain sentence on what the answer lacked.
    note: str | None


class DrillAttemptIn(AnswerIn):
    """AF4a: one answer to the drill's current question; the same limits as an interview answer."""


class DrillAttemptOut(BaseModel):
    """The marked attempt. `parts` and `tip` are null when marking was not available (the attempt still counts)."""

    attempt_number: int
    attempts_left: int
    marked: bool
    parts: list[FeedbackPartOut] | None
    # At most one, fixed text built by the code (the note of the first missing required part, or the story's lens tip).
    tip: str | None
    # The attempt before this one, for the before/after view; null on the first, or when it was not marked.
    previous_parts: list[FeedbackPartOut] | None


class DrillAttemptItemOut(BaseModel):
    """One stored attempt in the drill read: its parts and tip, never the answer text."""

    attempt_number: int
    marked: bool
    parts: list[FeedbackPartOut] | None
    tip: str | None


class DrillQuestionOut(BaseModel):
    question: QuestionOut
    attempts: list[DrillAttemptItemOut]
    # The attempt number with the most required parts present (the later one on a tie); null when none was marked.
    best_attempt: int | None
    # Only the current question of a drill in progress can still take attempts; 0 for every other question.
    attempts_left: int


class DrillOut(BaseModel):
    """A drill as it stands: resume it while in progress, or read its summary once completed."""

    session: SessionOut
    # None once the drill is completed.
    current_question: QuestionOut | None
    # Every question the drill has shown so far, in order.
    questions: list[DrillQuestionOut]


class FeedbackQuestionOut(BaseModel):
    main_number: int
    category: QuestionCategory
    # The main question's text.
    question: str
    # Every criterion of the question's category, each 1 to 5.
    scores: dict[Criterion, int]
    note: str | None
    evidence: list[FeedbackEvidenceOut]
    # AF3: null for an untyped question; `format_parts` is also null when the answers were blank or marking failed.
    question_type: QuestionType | None = None
    format_parts: list[FeedbackPartOut] | None = None
    lens_tip: str | None = None


class FeedbackOut(BaseModel):
    """The stored feedback. Scores and text only once `generated`; `enough_evidence` false = nothing was scored.

    Never returned: token usage, prompt versions, the model, who wrote the text (model or template), failure details,
    the job description, the user id.
    """

    id: UUID
    interview_id: UUID
    status: FeedbackStatus
    enough_evidence: bool | None
    # Out of 5, one decimal, computed by the app (the mean of every criterion score).
    overall: float | None
    summary: str | None
    strengths: list[str]
    improvements: list[str]
    next_steps: list[str]
    questions: list[FeedbackQuestionOut]
    rubric_version: str
    created_at: datetime


# --- Streamed answer turn (POST /interviews/{id}/messages/stream): the `data` of each SSE event ---
# The reaction event's data is a ReactionOut (the same id and text `done` returns), and `done` carries an AnswerOut.


class _StreamEventData(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class StatusEventOut(_StreamEventData):
    phase: TurnPhase


class QuestionDeltaOut(_StreamEventData):
    """The next chunk of the question being written; the client appends it to the text so far."""

    text: str


class ResetOut(_StreamEventData):
    """Discard the question text streamed so far: that draft failed and another one follows (or the turn fails)."""


class StreamErrorOut(_StreamEventData):
    """Terminal. A generic message and a code the client can act on; never exception, LLM or answer text."""

    code: str
    message: str
    request_id: str | None


class StreamEventOut(NamedTuple):
    """One event of a streamed turn as the controller yields it; the route encodes it as SSE."""

    event: StreamEvent
    data: BaseModel

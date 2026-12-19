import time
import uuid
from typing import Annotated, Any

from fastapi import APIRouter, Depends, Query, Response, UploadFile, status
from fastapi.concurrency import run_in_threadpool
from sse_starlette.sse import EventSourceResponse

from app.ai.speech.speech_audio import TRANSCRIPTION_MAX_BYTES
from app.core.errors import ErrorResponse
from app.core.pagination import PageDep
from app.modules.auth.constants.auth_constants import Permission
from app.modules.auth.dependencies.auth_dependencies import require_permissions
from app.modules.auth.models.auth_model import User

from ..constants.interviews_constants import (
    STREAM_PING_SECONDS,
    HistorySortColumn,
    SessionStatus,
    SortDirection,
)
from ..dependencies.interviews_answer_dependencies import AnswerControllerDep
from ..dependencies.interviews_drill_dependencies import (
    DrillControllerDep,
    limit_drill_attempt,
)
from ..dependencies.interviews_feedback_dependencies import (
    FeedbackControllerDep,
    limit_feedback,
)
from ..dependencies.interviews_job_url_dependencies import (
    JobUrlControllerDep,
    limit_job_imports,
)
from ..dependencies.interviews_live_dependencies import (
    LiveControllerDep,
    limit_live_tokens,
)
from ..dependencies.interviews_start_dependencies import InterviewsControllerDep
from ..dependencies.interviews_voice_dependencies import (
    VoiceControllerDep,
    limit_speech,
    limit_transcriptions,
)
from ..schemas.interviews_schema import (
    AnswerIn,
    AnswerOut,
    CustomInterviewCreateIn,
    DrillAttemptIn,
    DrillAttemptOut,
    DrillCreateIn,
    DrillOut,
    FeedbackOut,
    InterviewCreateIn,
    InterviewListOut,
    InterviewOut,
    JobTextIn,
    JobUrlIn,
    JobUrlOut,
    LiveTokenOut,
    TranscriptionOut,
    TranscriptOut,
)
from ..utils.interviews_utils import sse_frames

router = APIRouter(
    prefix="/interviews",
    tags=["interviews"],
    responses={
        401: {"model": ErrorResponse},
        403: {"model": ErrorResponse},
        422: {"model": ErrorResponse},
        500: {"model": ErrorResponse},
    },
)

# The contract for the client, shown in the OpenAPI docs of the stream route.
STREAM_DESCRIPTION = """\
Server-Sent Events, one per line pair (`event:` name, `data:` one line of JSON), in this order:

- `status` `{"phase": "received"}` at once, then `{"phase": "deciding"}` and `{"phase": "writing"}` as the turn runs
- `reaction` (a ReactionOut) with the first text of the next question (or at the end when none is written), when the interview moves on or completes
- `question.delta` `{"text": ...}` chunks of the next question (append them)
- `reset` `{}`: discard the question text so far; another draft or the final question follows
- `done` (an AnswerOut, the same body POST /messages returns): the turn is saved
- `error` `{"code", "message", "request_id"}`: a generic message; nothing was saved
  (`QUESTION_NOT_CURRENT`: another submit of this question won, reload the interview;
  `INTERVIEWER_UNAVAILABLE`: the question could not be written, send the same answer again; any text shown was
  taken back with a `reset` first)

Every stream ends with exactly one `done` or `error`. Comment lines (`: ping`) keep an idle connection open.
Closing the connection before `done` saves nothing: the same question is still current.
Errors before the stream opens (401, 403, 404, 409, 422) are plain JSON, like POST /messages."""


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    responses={
        409: {
            "model": ErrorResponse,
            "description": "PROFILE_REQUIRED: use_profile is set and no résumé is stored.",
        },
        503: {
            "model": ErrorResponse,
            "description": "INTERVIEWER_UNAVAILABLE: the first question could not be written; no interview was created, start again.",
        },
    },
)
def start_interview(
    data: InterviewCreateIn,
    user: Annotated[User, require_permissions(Permission.interviews_create)],
    ctrl: InterviewsControllerDep,
) -> InterviewOut:
    return ctrl.start(user, data)


@router.post(
    "/custom",
    status_code=status.HTTP_201_CREATED,
)
def start_custom_interview(
    data: CustomInterviewCreateIn,
    user: Annotated[User, require_permissions(Permission.interviews_create)],
    ctrl: InterviewsControllerDep,
) -> InterviewOut:
    """Start an interview from the candidate's own questions (1 to 10). No model runs, now or on any turn."""
    return ctrl.start_custom(user, data)


@router.post(
    "/drills",
    status_code=status.HTTP_201_CREATED,
    responses={
        409: {
            "model": ErrorResponse,
            "description": "CONFLICT: another start won the race; start again.",
        },
        503: {
            "model": ErrorResponse,
            "description": "INTERVIEWER_UNAVAILABLE: the first question could not be written; no drill was created, start again.",
        },
    },
)
def start_drill(
    data: DrillCreateIn,
    user: Annotated[User, require_permissions(Permission.interviews_create)],
    ctrl: DrillControllerDep,
) -> InterviewOut:
    """Start a drill: 3 generated questions of one type, each answer marked at once, retries allowed. Replaces the
    user's in-progress interview, like any start."""
    return ctrl.start(user, data)


@router.post(
    "/{session_id}/drill/attempts",
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(limit_drill_attempt)],
    responses={
        404: {"model": ErrorResponse},
        409: {
            "model": ErrorResponse,
            "description": "DRILL_ATTEMPTS_USED, QUESTION_NOT_CURRENT, SESSION_NOT_IN_PROGRESS or NOT_A_DRILL.",
        },
        429: {"model": ErrorResponse},
    },
)
def drill_attempt(
    session_id: uuid.UUID,
    data: DrillAttemptIn,
    user: Annotated[User, require_permissions(Permission.interviews_answer)],
    ctrl: DrillControllerDep,
) -> DrillAttemptOut:
    """Mark one answer to the drill's current question (up to 3 per question). The request waits for the marking; if
    marking is not available the attempt is still stored and counted (`marked` false, no parts)."""
    return ctrl.attempt(user, session_id, data)


@router.post(
    "/{session_id}/drill/next",
    status_code=status.HTTP_200_OK,
    responses={
        404: {"model": ErrorResponse},
        409: {
            "model": ErrorResponse,
            "description": "DRILL_ANSWER_NEEDED, QUESTION_NOT_CURRENT, SESSION_NOT_IN_PROGRESS or NOT_A_DRILL.",
        },
        503: {
            "model": ErrorResponse,
            "description": "INTERVIEWER_UNAVAILABLE: the next question could not be written; the drill did not move, send `next` again.",
        },
    },
)
def drill_next(
    session_id: uuid.UUID,
    user: Annotated[User, require_permissions(Permission.interviews_answer)],
    ctrl: DrillControllerDep,
) -> InterviewOut:
    """Move the drill to its next question (needs an attempt on the current one). After the third question it
    completes the drill (`current_question` null)."""
    return ctrl.next(user, session_id)


@router.get(
    "/{session_id}/drill",
    status_code=status.HTTP_200_OK,
    responses={
        404: {"model": ErrorResponse},
        409: {"model": ErrorResponse, "description": "NOT_A_DRILL."},
    },
)
def read_drill(
    session_id: uuid.UUID,
    user: Annotated[User, require_permissions(Permission.interviews_read_self)],
    ctrl: DrillControllerDep,
) -> DrillOut:
    """The drill as it stands: its questions with their attempts and best attempt, to resume it or show its summary."""
    return ctrl.get(user, session_id)


@router.post(
    "/job-url",
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(limit_job_imports)],
    responses={429: {"model": ErrorResponse}},
)
def import_job_url(
    data: JobUrlIn,
    user: Annotated[User, require_permissions(Permission.interviews_create)],
    ctrl: JobUrlControllerDep,
) -> JobUrlOut:
    """Read the job description from a posting link, for the candidate to review before starting an interview.

    Nothing is stored. Send the (edited) text as `job_description` in POST /interviews. 422 `JOB_URL_UNREACHABLE`:
    the link could not be opened (or is not allowed); 422 `JOB_URL_UNREADABLE`: no job description could be read from
    the page (not HTML, too large, or a page that needs JavaScript or a login). Both ask the candidate to paste the
    text instead. `truncated` is true when the text was cut to fit the job description."""
    return ctrl.import_job_text(user, data)


@router.post(
    "/job-text",
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(limit_job_imports)],
    responses={429: {"model": ErrorResponse}},
)
def import_job_text_paste(
    data: JobTextIn,
    user: Annotated[User, require_permissions(Permission.interviews_create)],
    ctrl: JobUrlControllerDep,
) -> JobUrlOut:
    """Clean a whole posting page the candidate copied from their own browser: the fallback for sites that refuse
    POST /interviews/job-url. Send the clipboard's HTML (`format: html`) when the browser has it, else its plain text.

    Same response and rules as POST /interviews/job-url; nothing is stored. 422 `JOB_TEXT_UNREADABLE`: no job
    description was found in the paste, so ask the candidate to paste just the description into the job description
    box. Shares the job import rate limit with POST /interviews/job-url."""
    return ctrl.import_pasted_text(user, data)


@router.get("", status_code=status.HTTP_200_OK)
def list_interviews(
    user: Annotated[User, require_permissions(Permission.interviews_read_self)],
    ctrl: InterviewsControllerDep,
    page: PageDep,
    # Named apart from `fastapi.status`; the client still sends `?status=`.
    status_filter: Annotated[SessionStatus | None, Query(alias="status")] = None,
    sort_by: HistorySortColumn = HistorySortColumn.created_at,
    sort_dir: SortDirection = SortDirection.desc,
) -> InterviewListOut:
    """The caller's own interviews (every status), newest first by default. `sort_by` / `sort_dir` sort the whole
    history, not just the page; ties are newest first. Under the default order the `in_progress` one, if any, is the
    first item; it can be continued with GET /interviews/{id} and its /messages."""
    return ctrl.list_interviews(user, status_filter, sort_by, sort_dir, page)


@router.get(
    "/{session_id}",
    status_code=status.HTTP_200_OK,
    responses={404: {"model": ErrorResponse}},
)
def get_interview(
    session_id: uuid.UUID,
    user: Annotated[User, require_permissions(Permission.interviews_read_self)],
    ctrl: InterviewsControllerDep,
) -> InterviewOut:
    return ctrl.get(user, session_id)


@router.post(
    "/{session_id}/messages",
    status_code=status.HTTP_201_CREATED,
    responses={
        404: {"model": ErrorResponse},
        409: {"model": ErrorResponse},
        503: {
            "model": ErrorResponse,
            "description": "INTERVIEWER_UNAVAILABLE: the next question could not be written; nothing was saved, send the same answer again.",
        },
    },
)
def answer_question(
    session_id: uuid.UUID,
    data: AnswerIn,
    user: Annotated[User, require_permissions(Permission.interviews_answer)],
    ctrl: AnswerControllerDep,
) -> AnswerOut:
    return ctrl.answer(user, session_id, data)


@router.post(
    "/{session_id}/messages/stream",
    status_code=status.HTTP_200_OK,
    response_class=EventSourceResponse,
    responses={
        200: {"description": STREAM_DESCRIPTION, "content": {"text/event-stream": {}}},
        404: {"model": ErrorResponse},
        409: {"model": ErrorResponse},
    },
)
async def answer_question_stream(
    session_id: uuid.UUID,
    data: AnswerIn,
    user: Annotated[User, require_permissions(Permission.interviews_answer)],
    ctrl: AnswerControllerDep,
) -> EventSourceResponse:
    started_at = time.perf_counter()
    # The checks (and the sync DB reads) run before the stream opens, so they fail as plain JSON errors.
    ctx = await run_in_threadpool(ctrl.prepare_answer, user, session_id, data)
    return EventSourceResponse(
        sse_frames(ctrl.stream_answer(ctx, started_at=started_at)),
        ping=STREAM_PING_SECONDS,
    )


@router.get(
    "/{session_id}/messages",
    status_code=status.HTTP_200_OK,
    responses={404: {"model": ErrorResponse}},
)
def get_transcript(
    session_id: uuid.UUID,
    user: Annotated[User, require_permissions(Permission.interviews_read_self)],
    ctrl: InterviewsControllerDep,
) -> TranscriptOut:
    return ctrl.transcript(user, session_id)


@router.post(
    "/{session_id}/feedback",
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(limit_feedback)],
    responses={
        200: {
            "model": FeedbackOut,
            "description": "Already generated: the stored feedback, no new LLM call.",
        },
        404: {"model": ErrorResponse},
        409: {"model": ErrorResponse},
        429: {"model": ErrorResponse},
        502: {"model": ErrorResponse},
    },
)
def generate_feedback(
    session_id: uuid.UUID,
    response: Response,
    user: Annotated[User, require_permissions(Permission.interviews_feedback)],
    ctrl: FeedbackControllerDep,
) -> FeedbackOut:
    """Score and write the feedback on a completed interview, once; the request waits for it (several seconds).

    201: generated now (or too few answers to assess: `enough_evidence` false, no scores). 200: already generated,
    the same body. 409 `INTERVIEW_NOT_COMPLETED` or `FEEDBACK_IN_PROGRESS`. 502 `FEEDBACK_FAILED`: no scores could be
    produced, POST again to retry."""
    feedback, created = ctrl.generate(user, session_id)
    if not created:
        response.status_code = status.HTTP_200_OK
    return feedback


@router.get(
    "/{session_id}/feedback",
    status_code=status.HTTP_200_OK,
    responses={404: {"model": ErrorResponse}},
)
def get_feedback(
    session_id: uuid.UUID,
    user: Annotated[User, require_permissions(Permission.interviews_feedback)],
    ctrl: FeedbackControllerDep,
) -> FeedbackOut:
    """The stored feedback in any status (`generating`, `generated`, `failed`); never calls the LLM. Scores and text
    appear only once `generated`. 404 `FEEDBACK_NOT_FOUND` when none was requested yet."""
    return ctrl.get(user, session_id)


@router.post(
    "/{session_id}/transcriptions",
    status_code=status.HTTP_200_OK,
    response_model=TranscriptionOut,
    dependencies=[Depends(limit_transcriptions)],
    responses={
        404: {"model": ErrorResponse},
        409: {"model": ErrorResponse},
        413: {"model": ErrorResponse},
        415: {"model": ErrorResponse},
        429: {"model": ErrorResponse},
        503: {"model": ErrorResponse},
    },
)
async def transcribe_answer(
    session_id: uuid.UUID,
    audio: UploadFile,
    user: Annotated[User, require_permissions(Permission.interviews_answer)],
    ctrl: VoiceControllerDep,
) -> TranscriptionOut:
    """A recorded answer (multipart part `audio`: WebM, OGG, MP4 or WAV, up to 3 MB) as text for the candidate to
    review. Nothing is saved; the text becomes an answer only if they send it to /messages."""
    role = await run_in_threadpool(ctrl.prepare_transcription, user, session_id)
    # One byte past the cap is enough to know it's too large, and the rest is never held in memory.
    data = await audio.read(TRANSCRIPTION_MAX_BYTES + 1)
    return await ctrl.transcribe(user, session_id, role, data, audio.content_type or "")


@router.post(
    "/{session_id}/live-token",
    status_code=status.HTTP_200_OK,
    response_model=LiveTokenOut,
    dependencies=[Depends(limit_live_tokens)],
    responses={
        404: {"model": ErrorResponse},
        409: {"model": ErrorResponse},
        429: {"model": ErrorResponse},
        503: {"model": ErrorResponse},
    },
)
async def issue_live_token(
    session_id: uuid.UUID,
    response: Response,
    user: Annotated[User, require_permissions(Permission.interviews_answer)],
    ctrl: LiveControllerDep,
) -> LiveTokenOut:
    """A short-lived LiveKit token for the live voice call of an interview in progress: it joins only this interview's
    room, with the microphone only, and asks LiveKit to send the interviewer agent in. Nothing is saved. Ask again after
    a reload (a new token replaces the old connection)."""
    return await run_in_threadpool(ctrl.issue_token, user, session_id, response)


# The interviewer's lines, spoken. Two routes because questions and reactions live in two tables; the text is always
# read from the database (the request carries none). Every "not yours / not shown / not speakable / wrong route" case
# is the same 404. The clip's Content-Type is the synthesizer's, audio/mpeg by default.
_SPEECH_RESPONSES: dict[int | str, dict[str, Any]] = {
    200: {
        "content": {"audio/mpeg": {}},
        "description": "The line as one audio clip (read the Content-Type).",
    },
    404: {"model": ErrorResponse},
    429: {"model": ErrorResponse},
    503: {"model": ErrorResponse},
}


@router.get(
    "/{session_id}/questions/{question_id}/speech",
    status_code=status.HTTP_200_OK,
    response_class=Response,
    dependencies=[Depends(limit_speech)],
    responses=_SPEECH_RESPONSES,
)
async def speak_question(
    session_id: uuid.UUID,
    question_id: uuid.UUID,
    user: Annotated[User, require_permissions(Permission.interviews_answer)],
    ctrl: VoiceControllerDep,
) -> Response:
    """A question or follow-up the candidate has already been shown, spoken. Works on finished interviews too
    (replays)."""
    line = await run_in_threadpool(
        ctrl.prepare_question_speech, user, session_id, question_id
    )
    return await ctrl.speak(user, line)


@router.get(
    "/{session_id}/messages/{message_id}/speech",
    status_code=status.HTTP_200_OK,
    response_class=Response,
    dependencies=[Depends(limit_speech)],
    responses=_SPEECH_RESPONSES,
)
async def speak_reaction(
    session_id: uuid.UUID,
    message_id: uuid.UUID,
    user: Annotated[User, require_permissions(Permission.interviews_answer)],
    ctrl: VoiceControllerDep,
) -> Response:
    """An interviewer reaction, spoken. A candidate answer is never spoken (404)."""
    line = await run_in_threadpool(
        ctrl.prepare_reaction_speech, user, session_id, message_id
    )
    return await ctrl.speak(user, line)

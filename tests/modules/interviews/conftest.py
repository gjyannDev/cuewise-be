import json
import re
import uuid
from collections.abc import Iterable
from datetime import UTC, datetime
from typing import Any, NamedTuple

import pytest
from langchain_core.messages import BaseMessage
from langchain_core.outputs import ChatResult
from pydantic import PrivateAttr
from sqlalchemy import delete

from app.ai.ai_dependencies import (
    get_agent_dispatcher,
    get_chat_model,
    get_room_token_issuer,
)
from app.ai.prompts.prompts_registry import prompt_registry
from app.ai.realtime.realtime_limits import LIVE_TOKENS_PER_MINUTE
from app.ai.speech.speech_limits import SPEECH_PER_MINUTE, TRANSCRIPTIONS_PER_MINUTE
from app.core.rate_limit import RateLimiter
from app.main import app
from app.modules.interviews.constants import interviews_format_copy as format_copy
from app.modules.interviews.constants.interviews_constants import (
    MessageRole,
    QuestionKind,
)
from app.modules.interviews.constants.interviews_formats import (
    FORMAT_PARTS,
    TYPE_CATEGORY,
    FormatPart,
    QuestionType,
)
from app.modules.interviews.dependencies.interviews_drill_dependencies import (
    get_drill_attempt_limiter,
)
from app.modules.interviews.dependencies.interviews_live_dependencies import (
    get_live_token_limiter,
)
from app.modules.interviews.dependencies.interviews_shared_dependencies import (
    get_clock,
    get_synthesizer,
    get_transcriber,
)
from app.modules.interviews.dependencies.interviews_voice_dependencies import (
    get_speech_limiter,
    get_transcription_limiter,
)
from app.modules.interviews.dependencies.models.interviews_model import (
    InterviewMessage,
    InterviewQuestion,
    InterviewSession,
)
from tests.fakes.fakes_chat import FakeChatModel
from tests.fakes.fakes_clients import (
    FakeAgentDispatcher,
    FakeRoomTokenIssuer,
    FakeSynthesizer,
    FakeTranscriber,
)

PROFILE_VERSION = prompt_registry().route("profile/profile_extract")
from app.modules.profile.models.profile_model import CandidateProfileRow
from app.modules.profile.schemas.profile_schema import CandidateProfile
from tests.fakes.fakes_provider import FakeProvider
from tests.fakes.fakes_provider_chat import ProviderChatModel


@pytest.fixture
def store_profile(db):
    """Store (or replace) a user's résumé profile as 8c would, straight into the test DB. Synthetic data only."""

    def _store(user, profile: CandidateProfile) -> None:
        db.execute(delete(CandidateProfileRow).where(CandidateProfileRow.user_id == user.id))
        db.add(
            CandidateProfileRow(
                user_id=user.id,
                profile=profile.model_dump(mode="json"),
                prompt_version=PROFILE_VERSION,
                model="fake",
                updated_at=datetime.now(UTC),
            )
        )
        db.commit()

    return _store


@pytest.fixture
def delete_profile(db):
    def _delete(user) -> None:
        db.execute(delete(CandidateProfileRow).where(CandidateProfileRow.user_id == user.id))
        db.commit()

    return _delete


QUOTE = "reproduce the failure in staging first"
ANSWER = f"I would {QUOTE}, then read the logs around the first error, and add a test that fails the same way."


@pytest.fixture
def typed_interview(db):
    """A completed generated interview with one answered main question per given type (feedback tests)."""
    def _make(user, types, answers=None):
        answers = answers or [ANSWER] * len(types)
        session = InterviewSession(
            id=uuid.uuid7(),
            user_id=user.id,
            role="backend",
            level="junior",
            interview_type="mixed",
            question_count=len(types),
            status="completed",
            mode="generated",
        )
        db.add(session)
        db.flush()
        for number, (question_type, answer) in enumerate(zip(types, answers, strict=True), start=1):
            question = InterviewQuestion(
                id=uuid.uuid7(),
                session_id=session.id,
                position=number,
                main_number=number,
                kind=QuestionKind.main,
                text=f"Typed question {number}?",
                category=TYPE_CATEGORY[question_type].value,
                question_type=question_type.value,
            )
            db.add(question)
            db.flush()
            db.add(
                InterviewMessage(
                    session_id=session.id, question_id=question.id, role=MessageRole.candidate, content=answer
                )
            )
        session.current_position = len(types)
        db.commit()
        return session.id

    return _make


@pytest.fixture
def start_interview(client, auth_header):
    """POST a setup for `user`; any field can be overridden, or dropped by passing None."""

    def _start(user, **overrides):
        body = {
            "role": "backend",
            "level": "junior",
            "interview_type": "behavioral",
            "question_count": 3,
        }
        body = {k: v for k, v in (body | overrides).items() if v is not None}
        return client.post("/api/v1/interviews", json=body, headers=auth_header(user))

    return _start


@pytest.fixture
def start_custom(client, auth_header):
    """POST a custom interview (the candidate's own questions) for `user`; any field can be overridden."""

    def _start(user, **overrides):
        body = {
            "role": "backend",
            "level": "junior",
            "interview_type": "behavioral",
            "questions": ["Tell me about a bug you fixed.", "Why do you want this job?", "Describe a conflict."],
        }
        body = {k: v for k, v in (body | overrides).items() if v is not None}
        return client.post("/api/v1/interviews/custom", json=body, headers=auth_header(user))

    return _start


@pytest.fixture
def start_drill(client, auth_header):
    """POST a drill for `user`; any field can be overridden, or dropped by passing None."""

    def _start(user, **overrides):
        body = {"role": "backend", "level": "junior", "drill_type": "hypothetical"}
        body = {k: v for k, v in (body | overrides).items() if v is not None}
        return client.post("/api/v1/interviews/drills", json=body, headers=auth_header(user))

    return _start


def parts_reply(
    present: Iterable[FormatPart] = frozenset(),
    question_type: QuestionType = QuestionType.hypothetical,
) -> str:
    """A marking reply (AF3's format-parts shape) claiming `present` parts with a quote that is in `ANSWER`."""
    return json.dumps(
        {
            "parts": [
                {"part": spec.part.value, "present": spec.part in present, "quote": QUOTE if spec.part in present else None}
                for spec in FORMAT_PARTS[question_type]
            ]
        }
    )


@pytest.fixture(autouse=True)
def fresh_drill_limiter():
    """A roomy per-test drill-attempt limiter, so counts never leak between tests (one test makes it tight)."""
    limiter = RateLimiter(limit=100, window_seconds=60)
    app.dependency_overrides[get_drill_attempt_limiter] = lambda: limiter
    yield limiter
    app.dependency_overrides.pop(get_drill_attempt_limiter, None)


@pytest.fixture
def drill(start_drill, make_user):
    """A started hypothetical drill: (owner, session id, first question as the API shows it)."""
    owner = make_user()
    created = start_drill(owner, drill_type="hypothetical").json()
    return owner, created["session"]["id"], created["current_question"]


@pytest.fixture
def attempt(client, auth_header):
    def _attempt(user, session_id, question_id, text=ANSWER, **overrides):
        body = {"question_id": str(question_id), "answer": text} | overrides
        return client.post(f"/api/v1/interviews/{session_id}/drill/attempts", json=body, headers=auth_header(user))

    return _attempt


@pytest.fixture
def next_drill_question(client, auth_header):
    def _next(user, session_id):
        return client.post(f"/api/v1/interviews/{session_id}/drill/next", headers=auth_header(user))

    return _next


@pytest.fixture
def read_drill(client, auth_header):
    def _read(user, session_id):
        return client.get(f"/api/v1/interviews/{session_id}/drill", headers=auth_header(user))

    return _read


@pytest.fixture
def answer(client, auth_header):
    """POST an answer; `question_id` defaults to whatever the caller passes, body fields can be overridden."""

    def _answer(
        user,
        session_id,
        question_id,
        text="I built a prototype to compare both options.",
        **overrides,
    ):
        body = {"question_id": str(question_id), "answer": text} | overrides
        return client.post(
            f"/api/v1/interviews/{session_id}/messages",
            json=body,
            headers=auth_header(user),
        )

    return _answer


class StreamedTurn(NamedTuple):
    status_code: int
    headers: dict[str, str]
    # (event name, parsed JSON data) in arrival order; comment lines (heartbeats) are counted, not listed.
    events: list[tuple[str, dict]]
    comments: int
    # The JSON body, for a request that failed before any stream opened.
    body: dict | None

    def names(self) -> list[str]:
        return [name for name, _ in self.events]

    def flow(self) -> list[str]:
        """Event names with each run of question.delta shown once: the shape of the stream, whatever the chunking."""
        return [name for i, name in enumerate(self.names()) if name != "question.delta" or self.names()[i - 1 : i] != [name]]

    def question(self) -> str:
        """The streamed question as the client shows it: deltas appended, a reset clearing them."""
        text = ""
        for name, data in self.events:
            text = "" if name == "reset" else text + data["text"] if name == "question.delta" else text
        return text

    def data(self, name: str) -> list[dict]:
        return [data for event, data in self.events if event == name]


def parse_sse(text: str) -> tuple[list[tuple[str, dict]], int]:
    """Split a text/event-stream body into (event, data) pairs; returns them and the number of comment frames."""
    events, comments = [], 0
    for frame in text.replace("\r\n", "\n").split("\n\n"):
        lines = [line for line in frame.split("\n") if line]
        if not lines:
            continue
        if all(line.startswith(":") for line in lines):
            comments += 1
            continue
        fields = dict(line.split(": ", 1) for line in lines if not line.startswith(":"))
        events.append((fields.get("event", "message"), json.loads(fields["data"])))
    return events, comments


@pytest.fixture
def stream_answer(client, auth_header):
    """POST an answer to the streaming endpoint and read the whole stream (or the JSON error that replaced it)."""

    def _stream(user, session_id, question_id, text="I built a prototype to compare both options.", **overrides):
        body = {"question_id": str(question_id), "answer": text} | overrides
        with client.stream(
            "POST",
            f"/api/v1/interviews/{session_id}/messages/stream",
            json=body,
            headers=auth_header(user),
        ) as response:
            raw = response.read().decode()
            headers = dict(response.headers)
            status = response.status_code
        if headers.get("content-type", "").startswith("text/event-stream"):
            events, comments = parse_sse(raw)
            return StreamedTurn(status, headers, events, comments, None)
        return StreamedTurn(status, headers, [], 0, json.loads(raw))

    return _stream


@pytest.fixture
def llm():
    """Swap the LLM for a scripted fake: `llm.script(...)` queues replies/errors; `llm.fake.calls` records inputs.

    Once the script runs out, every call returns a new valid behavioral question (allowed for behavioral and mixed
    interviews), so a test only scripts the turns it cares about.

    Decide calls (follow-ups) go to their own fake, `llm.decide`, scripted with `llm.script_decide(...)`; by default
    every decision is "next_question", so tests that only script questions behave as before follow-ups existed.

    The job-description summary runs on the LangChain chat model (U3a): `llm.summary` is a `FakeChatModel`, scripted
    with `llm.script_summary(...)` (text, `fake_reply(...)` or an exception); unscripted, it replies "Fake reply.".

    Every call runs on the LangChain chat model (U3b1). The app gets `llm.chat`, which routes each call by its system
    prompt to the scripted fakes above (`tests/fakes/fakes_provider_chat.py`), so the scripts, `llm.<name>.calls`, `.budgets`,
    `.cancelled` and `on_call` keep working.
    """
    counter = iter(range(1, 1000))

    def unique_question() -> str:
        return _reply_json(f"Generated question number {next(counter)}?", "behavioral")

    class _TypedWriter(FakeProvider):
        """Unscripted, it writes a valid question for the interview's own type (the write prompt names it)."""

        def _next(self, messages, budget_seconds, reasoning_effort):
            match = re.search(r"mock (\w+) interview", messages[0].content if messages else "")
            category = "technical" if match and match.group(1) == "technical" else "behavioral"
            self._default = lambda: _reply_json(f"Generated question number {next(counter)}?", category)
            return super()._next(messages, budget_seconds, reasoning_effort)

    class _LLM:
        fake = _TypedWriter(default=unique_question, stream_format=as_v5_text)
        decide = FakeProvider(default=_decision_json())
        # End-of-interview feedback: unscripted, both reply with text that breaks their contract.
        score = FakeProvider()
        write = FakeProvider()
        # AF3 marking of a typed answer's format parts: unscripted, it replies with an invalid marking (no breakdown).
        parts = FakeProvider()
        summary = FakeChatModel()
        # The chat model the app gets (set below, once the handle exists: it routes each call through `route`).
        chat: _RoutedChatModel

        def script_summary(self, *replies):
            self.summary = FakeChatModel(replies)
            return self.summary

        def script(self, *replies, on_call=None):
            self.fake = _TypedWriter(replies, on_call=on_call, default=unique_question, stream_format=as_v5_text)
            return self.fake

        def script_decide(self, *replies, on_call=None, default=None):
            self.decide = FakeProvider(
                replies, on_call=on_call, default=default or _decision_json()
            )
            return self.decide

        def script_score(self, *replies, on_call=None):
            self.score = FakeProvider(replies, on_call=on_call)
            return self.score

        def script_write(self, *replies, on_call=None):
            self.write = FakeProvider(replies, on_call=on_call)
            return self.write

        def script_parts(self, *replies, on_call=None):
            self.parts = FakeProvider(replies, on_call=on_call)
            return self.parts

        def route(self, system: str) -> FakeProvider:
            if _PARTS_MARKER in system:
                return self.parts
            if _SCORE_MARKER in system:
                return self.score
            if _WRITE_MARKER in system:
                return self.write
            return self.decide if _DECISION_MARKER in system else self.fake

    handle = _LLM()
    handle.chat = _RoutedChatModel(handle.route)  # pyright: ignore[reportCallIssue]  (its __init__ takes the route)
    handle.chat._handle = handle
    app.dependency_overrides[get_chat_model] = lambda: handle.chat
    yield handle
    app.dependency_overrides.pop(get_chat_model, None)


@pytest.fixture(autouse=True)
def _one_marking_worker(monkeypatch):
    """One marking thread at a time, so scripted replies are consumed in thread order."""
    monkeypatch.setattr(format_copy, "MARK_MAX_WORKERS", 1)


@pytest.fixture(autouse=True)
def _llm_by_default(llm):
    """There is no LLM-off mode: every interviews test has the scripted LLM, which writes valid questions unless the
    test scripts a failure."""


# A phrase only the decide prompt has (its role line, before the first placeholder), read from the prompt file.
_DECISION_MARKER = prompt_registry().text("follow_up_decision_v1").splitlines()[1].split("{{")[0]
_SCORE_MARKER = prompt_registry().text("feedback_score_v3").splitlines()[1].split("{{")[0]
_WRITE_MARKER = prompt_registry().text("feedback_write_v2").splitlines()[1].split("{{")[0]
_PARTS_MARKER = prompt_registry().text("format_parts_v1").splitlines()[1].split("{{")[0]
_SUMMARY_MARKER = prompt_registry().text("job_description_summary_v2").splitlines()[1].split("{{")[0]


class _RoutedChatModel(ProviderChatModel):
    """The chat model of the `llm` fixture: the summary goes to `llm.summary`; every other call is served by the same
    scripted `FakeProvider` the old-style route uses (`llm.route`)."""

    _handle: Any = PrivateAttr(default=None)

    def _generate(
        self, messages: list[BaseMessage], stop: list[str] | None = None, run_manager: Any = None, **kwargs: Any
    ) -> ChatResult:
        if messages and _SUMMARY_MARKER in messages[0].text:
            limits = {"temperature": self.temperature, "timeout": self.timeout, "max_output_tokens": self.max_output_tokens}
            return self._handle.summary.model_copy(update=limits)._generate(messages, stop, run_manager, **kwargs)
        return super()._generate(messages, stop, run_manager, **kwargs)


def as_v5_text(reply: str) -> str:
    """A write reply scripted in v4's JSON, as interviewer_v5 streams it (a CATEGORY line for main questions, then the
    text). Anything else (broken JSON, plain text) streams unchanged, so an invalid script stays invalid."""
    try:
        data = json.loads(reply)
    except ValueError:
        return reply
    if not isinstance(data, dict) or not isinstance(data.get("question"), str) or set(data) - {"question", "category"}:
        return reply
    return f"CATEGORY: {data['category']}\n{data['question']}" if "category" in data else data["question"]


def _decision_json(action="next_question", gap=None, note=None) -> str:
    # Every field present (`note` null when none), as the decide schema `ModelDecision` makes the model reply (U3b1).
    return json.dumps({"action": action, "gap": gap, "note": note})


@pytest.fixture
def decision_json():
    """Builds a reply in the exact shape the decide call must produce."""
    return _decision_json


def _reply_json(
    question="How would you design a rate limiter for a public API?",
    category="technical",
) -> str:
    return json.dumps({"question": question, "category": category})


@pytest.fixture
def reply_json():
    """Builds a reply in the exact shape the interviewer LLM must produce."""
    return _reply_json


@pytest.fixture
def clock():
    """Fake monotonic clock for the per-turn LLM budget; tests advance it (e.g. inside a fake provider's on_call)."""

    class _Clock:
        now = 1000.0

        def __call__(self) -> float:
            return self.now

        def advance(self, seconds: float) -> None:
            self.now += seconds

    fake = _Clock()
    app.dependency_overrides[get_clock] = lambda: fake
    yield fake
    app.dependency_overrides.pop(get_clock, None)


@pytest.fixture
def anyio_backend():
    """Async tests (`pytest.mark.anyio`, anyio's own pytest plugin) run on asyncio only, like the app."""
    return "asyncio"


WEBM_AUDIO = b"\x1a\x45\xdf\xa3" + b"\x00" * 256


class _Stt:
    """The speech-to-text seam of a test: a scripted transcriber and a fresh per-test rate limiter."""

    def __init__(self):
        self.fake: FakeTranscriber | None = FakeTranscriber()
        self.limiter = RateLimiter(limit=TRANSCRIPTIONS_PER_MINUTE, window_seconds=60)

    def script(self, *replies, duration: float | None = 12.5) -> None:
        self.fake = FakeTranscriber(replies, duration=duration)

    def fail_dispatch(self) -> None:
        """LiveKit refuses to send the agent."""
        self.dispatcher.fail = True

    def disable_dispatch(self) -> None:
        """No LiveKit configured for dispatching."""
        self.dispatcher = None

    def disable(self) -> None:
        """No transcriber configured (DEEPGRAM_API_KEY blank)."""
        self.fake = None


@pytest.fixture
def stt():
    state = _Stt()
    app.dependency_overrides[get_transcriber] = lambda: state.fake
    app.dependency_overrides[get_transcription_limiter] = lambda: state.limiter
    yield state
    app.dependency_overrides.pop(get_transcriber, None)
    app.dependency_overrides.pop(get_transcription_limiter, None)


@pytest.fixture
def transcribe(client, auth_header, stt):
    """POST a recording to the transcription endpoint; `audio=None` sends no file part at all."""

    def _transcribe(user, session_id, audio=WEBM_AUDIO, content_type="audio/webm;codecs=opus", headers=None):
        files = None if audio is None else {"audio": ("answer.webm", audio, content_type)}
        return client.post(
            f"/api/v1/interviews/{session_id}/transcriptions",
            files=files,
            headers=auth_header(user) if headers is None else headers,
        )

    return _transcribe


class _Live:
    """The live-voice seam of a test: a fake room token issuer, a fake agent dispatcher and a fresh per-test token
    limiter."""

    def __init__(self):
        self.fake: FakeRoomTokenIssuer | None = FakeRoomTokenIssuer()
        self.dispatcher: FakeAgentDispatcher | None = FakeAgentDispatcher()
        self.limiter = RateLimiter(limit=LIVE_TOKENS_PER_MINUTE, window_seconds=60)

    def fail(self) -> None:
        """The vendor library fails to build the token."""
        self.fake = FakeRoomTokenIssuer(fail=True)

    def fail_dispatch(self) -> None:
        """LiveKit refuses to send the agent."""
        self.dispatcher.fail = True

    def disable_dispatch(self) -> None:
        """No LiveKit configured for dispatching."""
        self.dispatcher = None

    def disable(self) -> None:
        """No LiveKit configured."""
        self.fake = None


@pytest.fixture
def live():
    state = _Live()
    app.dependency_overrides[get_room_token_issuer] = lambda: state.fake
    app.dependency_overrides[get_agent_dispatcher] = lambda: state.dispatcher
    app.dependency_overrides[get_live_token_limiter] = lambda: state.limiter
    yield state
    app.dependency_overrides.pop(get_room_token_issuer, None)
    app.dependency_overrides.pop(get_agent_dispatcher, None)
    app.dependency_overrides.pop(get_live_token_limiter, None)


@pytest.fixture
def live_token(client, auth_header, live):
    """POST for a live-voice token of one interview."""

    def _live_token(user, session_id, headers=None):
        return client.post(
            f"/api/v1/interviews/{session_id}/live-token",
            headers=auth_header(user) if headers is None else headers,
        )

    return _live_token


class _Tts:
    """The text-to-speech seam of a test: a scripted synthesizer and a fresh per-test speech limiter."""

    def __init__(self):
        self.fake: FakeSynthesizer | None = FakeSynthesizer()
        self.limiter = RateLimiter(limit=SPEECH_PER_MINUTE, window_seconds=60)

    def script(self, *replies, content_type: str = "audio/mpeg") -> None:
        self.fake = FakeSynthesizer(replies, content_type=content_type)

    def fail_dispatch(self) -> None:
        """LiveKit refuses to send the agent."""
        self.dispatcher.fail = True

    def disable_dispatch(self) -> None:
        """No LiveKit configured for dispatching."""
        self.dispatcher = None

    def disable(self) -> None:
        """No synthesizer configured (DEEPGRAM_API_KEY blank)."""
        self.fake = None


@pytest.fixture
def tts():
    state = _Tts()
    app.dependency_overrides[get_synthesizer] = lambda: state.fake
    app.dependency_overrides[get_speech_limiter] = lambda: state.limiter
    yield state
    app.dependency_overrides.pop(get_synthesizer, None)
    app.dependency_overrides.pop(get_speech_limiter, None)


@pytest.fixture
def speak(client, auth_header, tts):
    """GET the spoken audio of one transcript line; `route` is "questions" or "messages"."""

    def _speak(user, session_id, line_id, route="questions", headers=None):
        return client.get(
            f"/api/v1/interviews/{session_id}/{route}/{line_id}/speech",
            headers=auth_header(user) if headers is None else headers,
        )

    return _speak

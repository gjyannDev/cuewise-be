"""The worst-case number of HTTP calls one logical call can make, across both retry layers (U2 AC10, EC14, EC15).

Transport retries (`RetryPolicy`, inside the call helper or each vendor adapter) and content retries (`ReplyAttempts`,
in the interview reply loops) multiply: one LLM task makes at most (LLM_MAX_RETRIES + 1) x MAX_REPLY_ATTEMPTS calls.
The decide cases run on the fake chat model behind the LangChain call helper (U3b1 FR12), each scripted vendor error
or reply standing for one HTTP call; the embedder and Deepgram cases drive the real adapters on a mock transport. A
new retry layer, or a changed limit, makes them fail loudly.
"""

import json
import uuid

import httpx
import pytest
from google.api_core import exceptions as gx

from app.ai.ai_config import ai_settings
from app.ai.embeddings.embeddings_contract import EmbeddingKind
from app.ai.embeddings.embeddings_google import GoogleEmbedder
from app.ai.llm.llm_chain import ChatChain, as_chain
from app.ai.llm.llm_contract import LLMServerError
from app.ai.speech.stt.stt_deepgram import DeepgramTranscriber
from app.ai.speech.tts.tts_deepgram import DeepgramSynthesizer
from app.modules.interviews.ai.calls.interviews_decide import decide
from app.modules.interviews.ai.context.interviews_context import (
    InterviewerInputs,
    build_context_manager,
)
from app.modules.interviews.ai.turn.interviews_turn_limits import Deadline
from app.modules.interviews.constants.interviews_constants import (
    MAX_REPLY_ATTEMPTS,
    InterviewType,
    JobRole,
    Level,
)
from app.modules.interviews.utils.interviews_utils import QuestionTurn
from tests.fakes.fakes_chat import FakeChatModel

LLM_WORST_CASE = (ai_settings.llm.max_retries + 1) * MAX_REPLY_ATTEMPTS


@pytest.fixture
def anyio_backend():
    return "asyncio"


class Clock:
    """Fake time: only the retry waits move it, so the HTTP calls themselves are instant."""

    def __init__(self):
        self.now = 0.0

    def __call__(self) -> float:
        return self.now

    def sleep(self, seconds: float) -> None:
        self.now += seconds

    async def async_sleep(self, seconds: float) -> None:
        self.now += seconds


def counting(responses):
    """A transport handler that answers from `responses` in turn and counts the requests."""
    calls = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(request)
        return responses(len(calls))

    return handler, calls


# A reply whose text the decide schema rejects: a content failure, so the reply loop asks again.
MALFORMED_REPLY = json.dumps({"action": "dance"})


def run_decide(script, clock: Clock, members: tuple[tuple[str, FakeChatModel], ...] | None = None):
    # More than the worst case is scripted, so a new retry layer would show up as extra calls, not as a short script.
    model = ChatChain(members) if members else FakeChatModel(script, default=MALFORMED_REPLY)
    inputs = InterviewerInputs(
        role=JobRole.backend,
        level=Level.mid,
        interview_type=InterviewType.technical,
        question_count=5,
        job_description=None,
        turns=[QuestionTurn("How would you shard it?", "technical", "By user id.", None)],
    )
    outcome = decide(
        model,
        build_context_manager(),
        uuid.uuid4(),
        inputs,
        Deadline(clock, ai_settings.llm.total_budget_seconds),
        max_tokens=200,
        clock=clock,
        sleep=clock.sleep,
    )
    return outcome, [call for _, member in as_chain(model).members for call in member.calls]


def test_the_chain_multiplies_the_worst_case_by_the_provider_count_and_no_more():  # AC6, EC16, U3c FR chain
    clock = Clock()
    transport = [gx.ServiceUnavailable("503")]
    rounds = ai_settings.llm.max_retries + 1  # each reply attempt: this many passes over the chain
    # Every provider fails every pass, except the last provider of the last pass, which gets a malformed reply.
    first = FakeChatModel(transport * rounds * (MAX_REPLY_ATTEMPTS + 1), default=MALFORMED_REPLY)
    second = FakeChatModel(
        (transport * (rounds - 1) + [MALFORMED_REPLY]) * (MAX_REPLY_ATTEMPTS + 1), default=MALFORMED_REPLY
    )

    (decision, results, _), calls = run_decide(None, clock, (("a", first), ("b", second)))

    assert decision is None and len(results) == MAX_REPLY_ATTEMPTS
    assert len(calls) == LLM_WORST_CASE * 2 == 12  # (retries + 1) x reply attempts x providers


def test_both_layers_fully_used_never_exceed_the_worst_case():  # EC15, U3b1 FR12
    clock = Clock()
    # Every reply attempt: transport failures until its last transport attempt, which gets a malformed reply.
    per_reply = [gx.ServiceUnavailable("503")] * ai_settings.llm.max_retries + [MALFORMED_REPLY]

    (decision, results, _), calls = run_decide(per_reply * (MAX_REPLY_ATTEMPTS + 1), clock)

    assert decision is None
    assert len(results) == MAX_REPLY_ATTEMPTS
    assert len(calls) == LLM_WORST_CASE == 6  # 6 with today's defaults: (2 + 1) x 2


def test_a_transport_error_stops_the_reply_loop():  # EC14: the two layers never multiply on the same failure
    clock = Clock()

    (decision, results, _), calls = run_decide([gx.ServiceUnavailable("503")] * LLM_WORST_CASE, clock)

    assert decision is None and results == []
    assert len(calls) == ai_settings.llm.max_retries + 1


def test_the_embedder_makes_at_most_its_retries_plus_one_calls():  # AC10
    clock = Clock()
    handler, calls = counting(lambda n: httpx.Response(503))
    embedder = GoogleEmbedder(
        api_key="test-key",
        model="gemini-embedding-001",
        dimensions=4,
        base_url="https://google.test/v1beta",
        timeout_seconds=ai_settings.embeddings.timeout_seconds,
        max_retries=ai_settings.embeddings.max_retries,
        transport=httpx.MockTransport(handler),
        sleep=clock.sleep,
        clock=clock,
    )

    with pytest.raises(LLMServerError):
        embedder.embed(["a"], kind=EmbeddingKind.query)

    assert len(calls) == ai_settings.embeddings.max_retries + 1 == 2


@pytest.mark.anyio
@pytest.mark.parametrize("direction", ["transcribe", "synthesize"])
async def test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction(direction):  # AC10
    clock = Clock()
    calls = []

    async def handler(request: httpx.Request) -> httpx.Response:
        calls.append(request)
        return httpx.Response(503)

    common = {
        "api_key": "test-key",
        "base_url": "https://dg.test/",
        "transport": httpx.MockTransport(handler),
        "sleep": clock.async_sleep,
        "clock": clock,
    }
    with pytest.raises(LLMServerError):
        if direction == "transcribe":
            stt = ai_settings.speech.stt
            adapter = DeepgramTranscriber(
                model="nova-3",
                timeout_seconds=stt.timeout_seconds,
                max_retries=stt.max_retries,
                total_budget_seconds=stt.total_budget_seconds,
                **common,
            )
            expected = stt.max_retries + 1
            await adapter.transcribe(b"audio", content_type="audio/webm")
        else:
            tts = ai_settings.speech.tts
            adapter = DeepgramSynthesizer(
                model="aura-2-thalia-en",
                encoding="mp3",
                timeout_seconds=tts.timeout_seconds,
                max_retries=tts.max_retries,
                total_budget_seconds=tts.total_budget_seconds,
                **common,
            )
            expected = tts.max_retries + 1
            await adapter.synthesize("Hello.")

    assert len(calls) == expected == 2

import pytest

from app.ai.embeddings.embeddings_contract import EmbeddingKind
from app.ai.llm.llm_contract import (
    ChatMessage,
    LLMRateLimitError,
    LLMResult,
    LLMTimeoutError,
)
from tests.fakes.fakes_clients import FakeEmbedder
from tests.fakes.fakes_provider import FakeProvider


def test_fake_records_messages_and_returns_scripted_replies():  # test double used by endpoint tests
    fake = FakeProvider(["First.", LLMTimeoutError("slow")])
    messages = [ChatMessage(role="user", content="hello there")]

    first = fake.complete(messages, max_tokens=10)
    with pytest.raises(LLMTimeoutError):
        fake.complete(messages, max_tokens=10)
    default = fake.complete(messages, max_tokens=10)

    assert isinstance(first, LLMResult)
    assert first.text == "First."
    assert first.prompt_tokens and first.prompt_tokens > 0
    assert default.text == FakeProvider.DEFAULT_REPLY
    assert fake.calls == [messages, messages, messages]


def test_fake_runs_the_on_call_hook_at_call_time():
    seen = []
    fake = FakeProvider(on_call=lambda: seen.append("called"))

    fake.complete([ChatMessage(role="user", content="hi")], max_tokens=10)

    assert seen == ["called"]


def test_fake_records_the_budget_it_was_given():  # llm-interviewer AC7
    fake = FakeProvider()

    fake.complete([ChatMessage(role="user", content="hi")], max_tokens=10, budget_seconds=12.5)
    fake.complete([ChatMessage(role="user", content="hi")], max_tokens=10)

    assert fake.budgets == [12.5, None]


def test_fake_records_the_reasoning_effort():  # context-management AC18
    fake = FakeProvider()

    fake.complete([ChatMessage(role="user", content="hi")], max_tokens=10, reasoning_effort="high")
    fake.complete([ChatMessage(role="user", content="hi")], max_tokens=10)

    assert fake.reasoning_efforts == ["high", None]


def test_fake_embedder_is_deterministic_and_records_texts_kinds_and_budgets():  # AC9, AC10
    fake = FakeEmbedder(dimensions=8)

    first = fake.embed(["a note", "another note"], kind=EmbeddingKind.document)
    again = fake.embed(["a note"], kind=EmbeddingKind.query, budget_seconds=5)

    assert len(first.vectors) == 2 and all(len(v) == 8 for v in first.vectors)
    assert first.vectors[0] != first.vectors[1]
    assert again.vectors[0] == first.vectors[0]
    assert (first.model, first.attempts) == ("fake-embedding", 1)
    assert [(c.texts, c.kind, c.budget_seconds) for c in fake.calls] == [
        (("a note", "another note"), EmbeddingKind.document, None),
        (("a note",), EmbeddingKind.query, 5),
    ]


def test_fake_embedder_honors_scripted_vectors_and_errors():  # AC9: tests fix the geometry they need
    fake = FakeEmbedder({"backend": [1.0, 0.0]}, dimensions=2, errors=[LLMRateLimitError("slow down")])

    with pytest.raises(LLMRateLimitError):
        fake.embed(["backend"], kind=EmbeddingKind.query)
    result = fake.embed(["backend"], kind=EmbeddingKind.query)

    assert result.vectors == [[1.0, 0.0]]
    assert len(fake.calls) == 2


def test_a_slow_fake_embedder_waits_at_most_its_budget_then_times_out():  # AC19
    waited: list[float] = []
    fake = FakeEmbedder(delay=30, sleep=waited.append)

    with pytest.raises(LLMTimeoutError):
        fake.embed(["a"], kind=EmbeddingKind.query, budget_seconds=5)
    fake.embed(["a"], kind=EmbeddingKind.document)

    assert waited == [5, 30]

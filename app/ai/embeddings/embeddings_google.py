"""Gemini embeddings through Google's native `batchEmbedContents` endpoint, over plain httpx (no SDK).

The native endpoint, not the OpenAI-compatible one the chat calls use: only the native one was shown to accept the
retrieval task types (`RETRIEVAL_QUERY` / `RETRIEVAL_DOCUMENT`) and a reduced vector size (`outputDimensionality`).
Below the model's full 3072 numbers the vectors are not normalised to length 1; cosine similarity ignores length, so
that doesn't matter for ranking.

The key goes in the `x-goog-api-key` header, never the URL (httpx logs request URLs). Nothing here logs: callers log
the result's metadata, never the input text.

It is also a LangChain `Embeddings` (U3b2), so LangChain retrievers and U6 can use it. Not `GoogleGenerativeAIEmbeddings`:
that class sends no per-call timeout and its Google client retries 503s on its own for up to 60 s, so the caller's time
cap and our retry budget could not hold (docs/features/u3b2-retrieval/learnings.md).
"""

import time
from collections.abc import Callable, Sequence
from typing import Any

import httpx
from langchain_core.embeddings import Embeddings

from app.ai.embeddings.embeddings_contract import (
    EmbeddingKind,
    EmbeddingResult,
    EmbeddingSizeError,
)
from app.ai.llm.llm_contract import LLMBadResponseError, LLMServerError, LLMTimeoutError
from app.ai.resilience.resilience_retry import RetryPolicy, raise_for_status
from app.core.logging import get_logger

TASK_TYPES = {EmbeddingKind.query: "RETRIEVAL_QUERY", EmbeddingKind.document: "RETRIEVAL_DOCUMENT"}


class GoogleEmbedder(Embeddings):
    def __init__(
        self,
        *,
        api_key: str,
        model: str,
        dimensions: int,
        base_url: str,
        timeout_seconds: float,
        # The settings' `EMBEDDING_MAX_RETRIES` in the app; 1 is its default.
        max_retries: int = 1,
        # Injected so tests can script responses and run retries without real waiting.
        transport: httpx.BaseTransport | None = None,
        sleep: Callable[[float], None] = time.sleep,
        clock: Callable[[], float] = time.perf_counter,
    ):
        self._model = model
        self._dimensions = dimensions
        self._timeout = timeout_seconds
        self._retry = RetryPolicy(
            max_retries=max_retries, task="embed", logger=get_logger("app.rag"), clock=clock, sleep=sleep
        )
        self._path = f"models/{model}:batchEmbedContents"
        self._client = httpx.Client(
            base_url=base_url.rstrip("/") + "/", headers={"x-goog-api-key": api_key}, transport=transport
        )

    @property
    def model(self) -> str:
        return self._model

    @property
    def dimensions(self) -> int:
        return self._dimensions

    def close(self) -> None:
        self._client.close()

    # LangChain's `Embeddings` interface: one batched call each, under the same retry rules and errors as `embed`.
    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return self.embed(texts, kind=EmbeddingKind.document).vectors

    def embed_query(self, text: str) -> list[float]:
        return self.embed([text], kind=EmbeddingKind.query).vectors[0]

    def embed(
        self, texts: Sequence[str], *, kind: EmbeddingKind, budget_seconds: float | None = None
    ) -> EmbeddingResult:
        body = {
            "requests": [
                {
                    "model": f"models/{self._model}",
                    "content": {"parts": [{"text": text}]},
                    "taskType": TASK_TYPES[kind],
                    "outputDimensionality": self._dimensions,
                }
                for text in texts
            ]
        }
        budget = self._timeout if budget_seconds is None else budget_seconds
        done = self._retry.call(lambda remaining: self._attempt(body, len(texts), remaining=remaining), budget=budget)
        return EmbeddingResult(
            vectors=done.value,
            model=self._model,
            input_tokens=None,
            latency_ms=done.latency_ms,
            attempts=done.attempts,
        )

    def _attempt(self, body: dict[str, Any], count: int, *, remaining: float) -> list[list[float]]:
        try:
            # Never wait past the caller's budget, even on the last attempt.
            response = self._client.post(self._path, json=body, timeout=min(self._timeout, remaining))
        except httpx.TimeoutException as exc:
            raise LLMTimeoutError("Embedding request timed out") from exc
        except httpx.TransportError as exc:
            raise LLMServerError("Embedding connection failed") from exc
        raise_for_status(response.status_code, response.headers.get("retry-after"))
        return self._parse(response, count)

    def _parse(self, response: httpx.Response, count: int) -> list[list[float]]:
        try:
            vectors = [item["values"] for item in response.json()["embeddings"]]
        except (ValueError, KeyError, TypeError) as exc:
            raise LLMBadResponseError("Embedding response has no usable vectors") from exc
        if len(vectors) != count or not all(
            isinstance(v, list) and all(isinstance(x, int | float) and not isinstance(x, bool) for x in v)
            for v in vectors
        ):
            raise LLMBadResponseError("Embedding response has no usable vectors")
        if any(len(v) != self._dimensions for v in vectors):
            raise EmbeddingSizeError("Embedding has a different size than configured")
        return [[float(x) for x in v] for v in vectors]

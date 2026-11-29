"""What the Deepgram speech-to-text and text-to-speech adapters share.

Deliberately no SDK: plain httpx, so the requests and the response fields read here are all visible. Both adapters only
build their request and parse their response; the attempt loop is the adapter's `RetryPolicy`.
"""

import time
from collections.abc import Awaitable, Callable
from typing import Any

import anyio
import httpx

from app.ai.llm.llm_contract import LLMServerError, LLMTimeoutError
from app.ai.resilience.resilience_retry import Attempted, RetryPolicy, raise_for_status
from app.core.logging import get_logger


class _DeepgramAdapter:
    """What both Deepgram adapters share: one authenticated client, the retry policy and the mapping of request
    failures to `LLMError`s. Each adapter only builds its request and parses its response.

    Each adapter keeps its own client (connection pool): they are built, closed and timed out independently, and a
    second pool to the same host costs a couple of idle connections at most.
    """

    # The retry events' task label and logger; each adapter sets its own.
    _task: str
    _logger_name: str

    def __init__(
        self,
        *,
        api_key: str,
        model: str,
        base_url: str,
        timeout_seconds: float,
        max_retries: int,
        total_budget_seconds: float,
        # Injected so tests can script responses and run retries without real waiting.
        transport: httpx.AsyncBaseTransport | None = None,
        sleep: Callable[[float], Awaitable[None]] = anyio.sleep,
        clock: Callable[[], float] = time.perf_counter,
    ):
        self._model = model
        self._timeout = timeout_seconds
        self._budget = total_budget_seconds
        self._retry = RetryPolicy(
            max_retries=max_retries, task=self._task, logger=get_logger(self._logger_name), clock=clock, async_sleep=sleep
        )
        self._client = httpx.AsyncClient(
            base_url=base_url.rstrip("/") + "/",
            headers={"Authorization": f"Token {api_key}"},
            transport=transport,
        )

    @property
    def model(self) -> str:
        return self._model

    async def aclose(self) -> None:
        await self._client.aclose()

    async def _with_retries[T](self, attempt: Callable[[float], Awaitable[T]]) -> Attempted[T]:
        return await self._retry.acall(attempt, budget=self._budget)

    async def _post(self, path: str, what: str, *, remaining: float, **request: Any) -> httpx.Response:
        """One POST that never waits past the total budget; a non-2xx or failed request becomes a typed `LLMError`."""
        try:
            response = await self._client.post(path, timeout=min(self._timeout, remaining), **request)
        except httpx.TimeoutException as exc:
            raise LLMTimeoutError(f"{what} request timed out") from exc
        # Every other request failure (a dropped connection, a body that can't be decoded, ...), not only transport
        # ones: anything unmapped would escape the gateway as an unhandled 500.
        except httpx.RequestError as exc:
            raise LLMServerError(f"{what} request failed") from exc
        raise_for_status(response.status_code, response.headers.get("retry-after"))
        return response

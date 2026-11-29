"""Deepgram pre-recorded speech-to-text over plain httpx (`POST /v1/listen`, Nova models).

The audio is sent exactly as recorded; Deepgram detects the container (WebM, OGG, MP4, WAV), so no `encoding` is
passed.
"""

from collections.abc import Sequence
from typing import Any

import httpx

from app.ai.llm.llm_contract import LLMBadResponseError
from app.ai.speech.speech_deepgram import _DeepgramAdapter
from app.ai.speech.stt.stt_contract import TranscriptionResult

LISTEN_PATH = "v1/listen"


class DeepgramTranscriber(_DeepgramAdapter):
    _task, _logger_name = "transcribe", "app.stt"

    def __init__(self, *, model: str, **adapter: Any):
        super().__init__(model=model, **adapter)
        # `mip_opt_out` is not sent: v1 stays in Deepgram's Model Improvement Program (opting out costs more).
        # A tuple, not a list: httpx's params type accepts it (tuples are covariant, lists aren't).
        self._params: tuple[tuple[str, str], ...] = (
            ("model", model),
            ("language", "en"),
            ("smart_format", "true"),
            ("filler_words", "false"),
        )

    async def transcribe(
        self, audio: bytes, *, content_type: str, keyterms: Sequence[str] = ()
    ) -> TranscriptionResult:
        # Keyterms (Nova-3 only) go on the URL, one repeated `keyterm` param per term; none sends none.
        params = (*self._params, *(("keyterm", term) for term in keyterms))

        async def attempt(remaining: float) -> tuple[str, float | None]:
            response = await self._post(
                LISTEN_PATH,
                "Transcription",
                remaining=remaining,
                params=params,
                content=audio,
                headers={"Content-Type": content_type},
            )
            return _parse(response)

        done = await self._with_retries(attempt)
        text, duration = done.value
        return TranscriptionResult(
            text=text,
            duration_seconds=duration,
            model=self._model,
            latency_ms=done.latency_ms,
            attempts=done.attempts,
        )


def _parse(response: httpx.Response) -> tuple[str, float | None]:
    """The first channel's best transcript (blank for silence) and the reported audio duration."""
    try:
        data: dict[str, Any] = response.json()
        transcript = data["results"]["channels"][0]["alternatives"][0]["transcript"]
    except (ValueError, KeyError, IndexError, TypeError) as exc:
        raise LLMBadResponseError("Transcription response has no usable transcript") from exc
    if not isinstance(transcript, str):
        raise LLMBadResponseError("Transcription response has no usable transcript")
    duration = (data.get("metadata") or {}).get("duration")
    return transcript.strip(), float(duration) if isinstance(duration, int | float) else None

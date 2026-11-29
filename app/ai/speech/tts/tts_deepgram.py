"""Deepgram Aura text-to-speech over plain httpx (`POST /v1/speak`)."""

from typing import Any

from app.ai.ai_config import SpeechEncoding
from app.ai.llm.llm_contract import LLMBadResponseError
from app.ai.speech.speech_deepgram import _DeepgramAdapter
from app.ai.speech.tts.tts_contract import SynthesisResult

SPEAK_PATH = "v1/speak"
# Aura `encoding` -> the media type its audio is, used only when the response doesn't say (Aura's default containers).
# Keyed by the settings' `SpeechEncoding`, so the two lists can't drift (a test checks they match).
SPEAK_CONTENT_TYPES: dict[SpeechEncoding, str] = {
    "mp3": "audio/mpeg",
    "opus": "audio/ogg",
    "aac": "audio/aac",
    "flac": "audio/flac",
    "linear16": "audio/wav",
}


class DeepgramSynthesizer(_DeepgramAdapter):
    """Aura text-to-speech: the text goes in a JSON body, the voice (`model`) and `encoding` on the URL, and the
    whole clip comes back as the response body (buffered: the caller needs it whole for its replay cache)."""

    _task, _logger_name = "synthesize", "app.tts"

    def __init__(self, *, model: str, encoding: SpeechEncoding, **adapter: Any):
        super().__init__(model=model, **adapter)
        self._fallback_type = SPEAK_CONTENT_TYPES[encoding]
        self._params: tuple[tuple[str, str], ...] = (("model", model), ("encoding", encoding))

    async def synthesize(self, text: str) -> SynthesisResult:
        async def attempt(remaining: float) -> tuple[bytes, str]:
            response = await self._post(SPEAK_PATH, "Speech", remaining=remaining, params=self._params, json={"text": text})
            content_type = response.headers.get("content-type", "").split(";", 1)[0].strip().lower()
            content_type = content_type or self._fallback_type
            # A 200 that isn't audio (an error page, JSON) or has no body would play as silence or noise: not retried.
            if not response.content or not content_type.startswith("audio/"):
                raise LLMBadResponseError("Speech response has no usable audio")
            return response.content, content_type

        done = await self._with_retries(attempt)
        audio, content_type = done.value
        return SynthesisResult(
            audio=audio,
            content_type=content_type,
            model=self._model,
            characters=len(text),
            latency_ms=done.latency_ms,
            attempts=done.attempts,
        )

"""Opt-in: real calls to Deepgram Aura text-to-speech (interview-room Phase 0 spike). Costs real characters, so it
never runs by default.

Run it with:  SPEECH_LIVE_TEST=1 uv run pytest tests/live/test_deepgram_aura_live.py -q -s
(needs DEEPGRAM_API_KEY in .env). It confirms the voice, the encoding and its Content-Type, and prints the latency and
size of a short reaction, a typical question and the longest question, for the record in task.md.
"""

import os

import pytest

from app.ai.ai_config import ai_settings
from app.ai.speech.speech_factory import build_synthesizer
from app.ai.speech.tts.tts_deepgram import SPEAK_CONTENT_TYPES
from app.modules.interviews.constants.interviews_constants import REACTION_POOLS

# Two sample interviewer questions, a short one and a long one (the old bank file is gone).
SAMPLE_QUESTIONS = [
    "Tell me about a time you disagreed with a teammate.",
    (
        "Walk me through how you would design a rate limiter for a public API that serves several thousand clients, "
        "including how you would store the counters, what happens when the store is unavailable, and how you would "
        "test it."
    ),
]

pytestmark = [
    pytest.mark.anyio,
    pytest.mark.skipif(
        os.getenv("SPEECH_LIVE_TEST") != "1" or ai_settings.speech.api_key is None,
        reason="real Aura call: set SPEECH_LIVE_TEST=1 and DEEPGRAM_API_KEY",
    ),
]


@pytest.fixture
def anyio_backend():
    return "asyncio"


def _lines() -> dict[str, str]:
    reaction = next(iter(REACTION_POOLS.values()))[0]
    questions = sorted(SAMPLE_QUESTIONS, key=len)
    return {"reaction": reaction, "typical question": questions[len(questions) // 2], "longest question": questions[-1]}


async def test_aura_speaks_each_kind_of_line_in_the_configured_format():
    synthesizer = build_synthesizer(ai_settings)
    assert synthesizer is not None
    try:
        for label, text in _lines().items():
            result = await synthesizer.synthesize(text)

            assert result.audio
            assert result.content_type == SPEAK_CONTENT_TYPES[ai_settings.speech.tts.encoding]
            print(
                f"\n[aura] {label}: chars={result.characters} latency_ms={result.latency_ms} "
                f"bytes={len(result.audio)} attempts={result.attempts} type={result.content_type} model={result.model}"
            )
    finally:
        await synthesizer.aclose()

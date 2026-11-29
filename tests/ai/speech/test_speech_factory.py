import logging

import pytest

from app.ai.speech.speech_factory import build_synthesizer, build_transcriber
from app.ai.speech.stt.stt_deepgram import DeepgramTranscriber
from app.ai.speech.tts.tts_deepgram import DeepgramSynthesizer


@pytest.fixture
def anyio_backend():
    return "asyncio"


def test_no_deepgram_key_means_no_transcriber_and_one_warning(settings_with, app_logs):  # voice AC6, EC22
    assert build_transcriber(settings_with()) is None

    [warning] = [r for r in app_logs.records if r.name == "app.stt"]
    assert warning.levelno == logging.WARNING
    assert "voice answers are off" in warning.getMessage()


def test_no_deepgram_key_means_no_synthesizer_and_one_warning(settings_with, app_logs):  # interview-room EC3
    assert build_synthesizer(settings_with()) is None

    [warning] = [r for r in app_logs.records if r.name == "app.tts"]
    assert warning.levelno == logging.WARNING
    assert "interviewer voice is off" in warning.getMessage()


@pytest.mark.anyio
async def test_a_deepgram_key_builds_an_aura_synthesizer_with_the_configured_voice(settings_with, app_logs):
    synthesizer = build_synthesizer(
        settings_with(DEEPGRAM_API_KEY="dg-secret-123", DEEPGRAM_TTS_MODEL="aura-2-orion-en")
    )

    assert isinstance(synthesizer, DeepgramSynthesizer)
    assert synthesizer.model == "aura-2-orion-en"
    assert not [r for r in app_logs.records if r.name == "app.tts"]
    assert all("dg-secret-123" not in r.getMessage() for r in app_logs.records)
    await synthesizer.aclose()


@pytest.mark.anyio
async def test_a_deepgram_key_builds_a_deepgram_transcriber(settings_with, app_logs):  # voice AC8
    transcriber = build_transcriber(settings_with(DEEPGRAM_API_KEY="dg-secret-123", DEEPGRAM_MODEL="nova-3-medical"))

    assert isinstance(transcriber, DeepgramTranscriber)
    assert transcriber.model == "nova-3-medical"
    assert not [r for r in app_logs.records if r.name == "app.stt"]
    assert all("dg-secret-123" not in r.getMessage() for r in app_logs.records)
    await transcriber.aclose()

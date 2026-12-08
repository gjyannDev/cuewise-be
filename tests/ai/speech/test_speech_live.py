"""The Deepgram plugins for the live call (seam: the two builders)."""

import pytest
from livekit.plugins import deepgram

from app.ai.speech.speech_live import build_live_stt, build_live_tts


def test_no_deepgram_key_means_no_live_plugins(settings_with):
    settings = settings_with()

    assert build_live_stt(settings) is None
    assert build_live_tts(settings) is None


@pytest.mark.anyio
async def test_the_stt_uses_the_configured_model_and_opts_out_of_model_improvement(settings_with):  # AC16, privacy
    stt = build_live_stt(settings_with(DEEPGRAM_API_KEY="dg-secret-123", DEEPGRAM_MODEL="nova-x"))

    assert isinstance(stt, deepgram.STT)
    assert stt.model == "nova-x"
    assert stt._opts.mip_opt_out is True


@pytest.mark.anyio
async def test_the_tts_uses_the_configured_voice_and_opts_out_of_model_improvement(settings_with):  # AC16, privacy
    tts = build_live_tts(settings_with(DEEPGRAM_API_KEY="dg-secret-123", DEEPGRAM_TTS_MODEL="aura-2-orion-en"))

    assert isinstance(tts, deepgram.TTS)
    assert tts.model == "aura-2-orion-en"
    assert tts._opts.mip_opt_out is True

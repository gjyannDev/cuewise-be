"""The Deepgram plugins the live agent worker plugs into its LiveKit session: streaming speech-to-text and
text-to-speech. Built here so the vendor plugin stays inside `app/ai` (the agent folder never imports `livekit.plugins`).

Same key and model settings as the REST adapters, which stay for the old voice flow. `mip_opt_out=True` keeps the
candidate's audio out of Deepgram's model-improvement program (privacy: answers are personal data). The TTS keeps the
plugin's raw PCM output: LiveKit plays audio frames, so `speech.tts.encoding` (a web media type) does not apply.
"""

from livekit.plugins import deepgram

from app.ai.ai_config import AiSettings


def build_live_stt(settings: AiSettings) -> deepgram.STT | None:
    """Streaming transcription for the call; None without a Deepgram key."""
    speech = settings.speech
    if speech.api_key is None:
        return None
    return deepgram.STT(api_key=speech.api_key.get_secret_value(), model=speech.stt.model, mip_opt_out=True)


def build_live_tts(settings: AiSettings) -> deepgram.TTS | None:
    """The interviewer's voice for the call; None without a Deepgram key."""
    speech = settings.speech
    if speech.api_key is None:
        return None
    return deepgram.TTS(api_key=speech.api_key.get_secret_value(), model=speech.tts.model, mip_opt_out=True)

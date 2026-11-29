from app.ai.ai_config import AiSettings
from app.ai.speech.stt.stt_deepgram import DeepgramTranscriber
from app.ai.speech.tts.tts_deepgram import DeepgramSynthesizer
from app.core.logging import get_logger

stt_logger = get_logger("app.stt")
tts_logger = get_logger("app.tts")


def build_transcriber(settings: AiSettings) -> DeepgramTranscriber | None:
    """Speech-to-text for voice answers; None without a key. Never traced: audio and transcripts stay out of Langfuse.
    """
    speech = settings.speech
    if speech.api_key is None:
        stt_logger.warning("Transcription disabled (DEEPGRAM_API_KEY is empty): voice answers are off")
        return None
    return DeepgramTranscriber(
        api_key=speech.api_key.get_secret_value(),
        model=speech.stt.model,
        base_url=speech.base_url,
        timeout_seconds=speech.stt.timeout_seconds,
        max_retries=speech.stt.max_retries,
        total_budget_seconds=speech.stt.total_budget_seconds,
    )


def build_synthesizer(settings: AiSettings) -> DeepgramSynthesizer | None:
    """Text-to-speech for the interviewer's voice; None without a key (the interview still works, as text). Never
    traced, like the transcriber."""
    speech = settings.speech
    if speech.api_key is None:
        tts_logger.warning("Speech disabled (DEEPGRAM_API_KEY is empty): the interviewer voice is off")
        return None
    return DeepgramSynthesizer(
        api_key=speech.api_key.get_secret_value(),
        model=speech.tts.model,
        encoding=speech.tts.encoding,
        base_url=speech.base_url,
        timeout_seconds=speech.tts.timeout_seconds,
        max_retries=speech.tts.max_retries,
        total_budget_seconds=speech.tts.total_budget_seconds,
    )

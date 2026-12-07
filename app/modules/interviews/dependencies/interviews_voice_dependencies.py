from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.ai.speech.speech_limits import SPEECH_LIMITER, TRANSCRIPTION_LIMITER
from app.ai.speech.stt.stt_contract import Transcriber
from app.ai.speech.tts.tts_contract import SpeechSynthesizer
from app.core.rate_limit import RateLimiter
from app.db.session import get_db

from ..controllers.interviews_voice_controller import VoiceController
from ..dependencies.interviews_shared_dependencies import (
    get_synthesizer,
    get_transcriber,
    per_user_limit,
)
from ..repositories.interviews_repository import InterviewsRepository
from ..services.interviews_voice_service import VoiceService

# The limiter instances are generic (ai/speech); these dependencies apply them, because they need the signed-in user
# from auth and core never imports app.modules.


def get_transcription_limiter() -> RateLimiter:
    """Tests swap in a fresh limiter so counts never leak between them."""
    return TRANSCRIPTION_LIMITER


def get_speech_limiter() -> RateLimiter:
    """Tests swap in a fresh limiter so counts never leak between them."""
    return SPEECH_LIMITER


limit_transcriptions = per_user_limit(get_transcription_limiter, "Too many recordings. Wait a moment and try again.")
# Shared by both speech routes.
limit_speech = per_user_limit(get_speech_limiter, "Too many replays. Wait a moment and try again.")


def get_voice_service(
    db: Annotated[Session, Depends(get_db)],
    transcriber: Annotated[Transcriber | None, Depends(get_transcriber)],
    synthesizer: Annotated[SpeechSynthesizer | None, Depends(get_synthesizer)],
) -> VoiceService:
    return VoiceService(InterviewsRepository(db), transcriber, synthesizer)


def get_voice_controller(
    service: Annotated[VoiceService, Depends(get_voice_service)],
) -> VoiceController:
    return VoiceController(service)


VoiceControllerDep = Annotated[VoiceController, Depends(get_voice_controller)]

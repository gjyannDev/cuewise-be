"""Request dependencies for the AI services every feature shares, built once at startup (app lifespan)."""

from fastapi import Request

from app.ai.llm.llm_chat import ChatModel
from app.ai.prompts.prompts_store import PromptStore, repo_prompt_store
from app.ai.realtime.realtime_contract import AgentDispatcher, RoomTokenIssuer
from app.ai.speech.stt.stt_contract import Transcriber
from app.ai.speech.tts.tts_contract import SpeechSynthesizer
from app.ai.tracing.tracing_tracer import Tracer


def get_chat_model(request: Request) -> ChatModel:
    """The provider chain, built once at startup (app lifespan). Tests override this dependency."""
    return request.app.state.chat_model


def get_tracer(request: Request) -> Tracer:
    """Built once at startup (app lifespan); a disabled tracer when the lifespan didn't run."""
    return getattr(request.app.state, "tracer", None) or Tracer(None)


def get_prompt_store(request: Request) -> PromptStore:
    """Built once at startup (app lifespan); when the lifespan didn't run, a repo-only store (the repo files, no Langfuse)."""
    store = getattr(request.app.state, "prompt_store", None)
    return store or repo_prompt_store()


def get_transcriber(request: Request) -> Transcriber | None:
    """Built once at startup (app lifespan); None when no Deepgram key is configured or the lifespan didn't run."""
    return getattr(request.app.state, "transcriber", None)


def get_synthesizer(request: Request) -> SpeechSynthesizer | None:
    """Built once at startup (app lifespan); None when no Deepgram key is configured or the lifespan didn't run."""
    return getattr(request.app.state, "synthesizer", None)


def get_room_token_issuer(request: Request) -> RoomTokenIssuer | None:
    """Built once at startup (app lifespan); None when LiveKit is not configured or the lifespan didn't run."""
    return getattr(request.app.state, "room_token_issuer", None)


def get_agent_dispatcher(request: Request) -> AgentDispatcher | None:
    """Built once at startup (app lifespan); None when LiveKit is not configured or the lifespan didn't run."""
    return getattr(request.app.state, "agent_dispatcher", None)

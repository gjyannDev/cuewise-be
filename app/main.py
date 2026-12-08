import asyncio
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import APIRouter, FastAPI

from app.ai.ai_config import AiSettings, ai_settings
from app.ai.embeddings.embeddings_factory import build_embedder
from app.ai.llm.llm_factory import build_chat_model
from app.ai.prompts.prompts_registry import prompt_registry
from app.ai.prompts.prompts_store import build_prompt_store
from app.ai.realtime.realtime_factory import (
    build_agent_dispatcher,
    build_room_token_issuer,
)
from app.ai.speech.speech_factory import build_synthesizer, build_transcriber
from app.ai.tracing.tracing_tracer import build_tracer
from app.core.config import Settings, settings
from app.core.exception_handlers import register_exception_handlers
from app.core.logging import setup_logging
from app.core.middleware import RequestContextMiddleware
from app.core.settings_base import check_env_file, env_names
from app.modules.auth.routes.auth_route import router as auth_router
from app.modules.interviews.ai.context.interviews_context import build_context_manager
from app.modules.interviews.constants.interviews_config import (
    FeedbackSettings,
    LiveAgentSettings,
)
from app.modules.interviews.routes.interviews_route import router as interviews_router
from app.modules.interviews.utils.interviews_prompt_utils import check_prompts
from app.modules.profile.routes.profile_route import router as profile_router
from app.modules.users.routes.users_route import router as users_router

setup_logging(settings.debug)


def known_env_names() -> set[str]:
    """Every variable some settings group reads: core, AI and the interviews feedback and live-agent settings. Only `main` may see all
    three (`app/core` never imports `app/ai`, nor `app/ai` the modules)."""
    return env_names(Settings) | env_names(AiSettings) | env_names(FeedbackSettings) | env_names(LiveAgentSettings)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    # A misspelled key in .env would be ignored by every group, so it stops startup here, naming the key. The dev CLIs
    # (evals, ingest, prompt sync) don't run this lifespan and skip the check.
    check_env_file(known_env_names())
    # A missing or broken routed prompt stops startup instead of failing mid-interview.
    check_prompts()
    tracer = build_tracer(ai_settings, environment=settings.app_env)
    # Which text each route sends: Langfuse's when PROMPT_SOURCE asks for it and it matches a registry version, else the
    # repo file. The refresh runs in the background, so startup never waits on Langfuse.
    prompt_store = build_prompt_store(ai_settings, tracer, prompt_registry())
    # The provider chain every LLM task runs on (U3a, U3b1, U3c), shared by all requests.
    chat_model = build_chat_model(ai_settings, tracer=tracer)
    transcriber = build_transcriber(ai_settings)
    synthesizer = build_synthesizer(ai_settings)
    embedder = build_embedder(ai_settings)
    app.state.tracer = tracer
    app.state.prompt_store = prompt_store
    app.state.context_manager = build_context_manager(store=prompt_store)
    app.state.chat_model = chat_model
    app.state.transcriber = transcriber
    app.state.synthesizer = synthesizer
    app.state.room_token_issuer = build_room_token_issuer(ai_settings)
    app.state.agent_dispatcher = build_agent_dispatcher(ai_settings)
    app.state.embedder = embedder
    prompt_store.start()
    try:
        yield
    finally:
        # `stop()` joins the refresh thread (up to the fetch timeout + 1 s): off the event loop.
        await asyncio.to_thread(prompt_store.stop)
        if transcriber is not None:
            await transcriber.aclose()
        if synthesizer is not None:
            await synthesizer.aclose()
        if embedder is not None:
            embedder.close()
        # Last: every call is recorded by now, so this flush sends them too.
        tracer.close()


app = FastAPI(title="Cuewise API", version="1.0.0", lifespan=lifespan)

app.add_middleware(RequestContextMiddleware)
register_exception_handlers(app)

api_v1 = APIRouter(prefix="/api/v1")
api_v1.include_router(auth_router)
api_v1.include_router(users_router)
api_v1.include_router(interviews_router)
api_v1.include_router(profile_router)
app.include_router(api_v1)


@app.get("/health")
def health_check():
    return {"status": "healthy"}

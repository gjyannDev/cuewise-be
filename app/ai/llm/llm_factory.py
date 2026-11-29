from langchain_core.language_models import BaseChatModel

from app.ai.llm.llm_chain import ChatChain
from app.ai.tracing.tracing_chat import TracerHandle
from app.ai.tracing.tracing_tracer import Tracer
from app.core.config import ProviderConfig, Settings


def build_chat_model(settings: Settings, *, model: str | None = None, tracer: Tracer | None = None) -> ChatChain:
    """The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in order, primary first.

    Retries belong to `RetryPolicy` in the call helpers (`llm_chat.py`), so the vendor SDK's own are off. With an enabled
    `tracer`, every model carries it (`TracerHandle`) and the helper records one generation per call. `model`
    overrides the primary's model (the eval runner's --model). `Settings` guarantees at least one provider.
    """
    members = []
    for index, config in enumerate(settings.llm_provider_configs):
        chat_model = _CHAT_MODELS[config.name](config, settings, (model if index == 0 else None) or config.model)
        if tracer is not None and tracer.enabled:
            chat_model.callbacks = [TracerHandle(tracer)]
        members.append((config.name, chat_model))
    return ChatChain(tuple(members))


def _google_chat_model(config: ProviderConfig, settings: Settings, model: str) -> BaseChatModel:
    # Imported here: the vendor SDK (gRPC and all) loads only when Gemini is the configured provider.
    from langchain_google_genai import ChatGoogleGenerativeAI

    return ChatGoogleGenerativeAI(
        model=model,
        google_api_key=config.api_key,
        timeout=settings.llm_timeout_seconds,
        # The SDK counts attempts, so 1 is a single call: RetryPolicy is the only retry owner.
        max_retries=1,
        **settings.llm_chat_params(config.name),  # pyright: ignore[reportArgumentType]
    )


# One builder per vendor in LLM_VENDORS; a vendor without one fails loudly at startup instead of running without LLM.
_CHAT_MODELS = {"google": _google_chat_model}

from app.ai.ai_config import AiSettings
from app.ai.embeddings.embeddings_google import GoogleEmbedder
from app.core.logging import get_logger

rag_logger = get_logger("app.rag")


def build_embedder(settings: AiSettings) -> GoogleEmbedder | None:
    """Embeddings for reference-note retrieval; None without the Google key (notes are then picked by role and level
    only). Never traced: the query is the candidate's job description."""
    key = settings.llm.google.api_key
    if key is None:
        rag_logger.warning(
            "Embeddings disabled (LLM_GOOGLE_API_KEY is empty): reference notes are picked by role and level only"
        )
        return None
    return GoogleEmbedder(
        api_key=key.get_secret_value(),
        model=settings.embeddings.model,
        dimensions=settings.embeddings.dimensions,
        base_url=settings.embeddings.base_url,
        timeout_seconds=settings.embeddings.timeout_seconds,
        max_retries=settings.embeddings.max_retries,
    )

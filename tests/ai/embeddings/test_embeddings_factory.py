import logging

from app.ai.embeddings.embeddings_factory import build_embedder
from app.ai.embeddings.embeddings_google import GoogleEmbedder


def test_no_google_key_means_no_embedder_and_one_warning(settings_with, app_logs):  # knowledge-base-rag EC7
    # Settings refuses a listed google provider without its key, so the key is removed after the settings are built.
    no_key = settings_with().model_copy(update={"llm_google_api_key": None})

    assert build_embedder(no_key) is None

    [warning] = [r for r in app_logs.records if r.name == "app.rag"]
    assert warning.levelno == logging.WARNING
    assert "role and level" in warning.getMessage()


def test_the_google_key_builds_a_google_embedder_with_the_configured_model_and_size(settings_with, app_logs):  # AC10
    embedder = build_embedder(
        settings_with(LLM_GOOGLE_API_KEY="embed-secret-123", EMBEDDING_MODEL="gemini-embedding-x", EMBEDDING_DIMENSIONS="256")
    )

    assert isinstance(embedder, GoogleEmbedder)
    assert (embedder.model, embedder.dimensions) == ("gemini-embedding-x", 256)
    assert not [r for r in app_logs.records if r.name == "app.rag"]
    assert all("embed-secret-123" not in r.getMessage() for r in app_logs.records)
    embedder.close()


def test_the_embedder_gets_its_retry_count_from_settings(settings_with, monkeypatch):  # U2 AC8
    built = {}
    monkeypatch.setattr("app.ai.embeddings.embeddings_factory.GoogleEmbedder", lambda **kwargs: built.update(kwargs))

    build_embedder(settings_with(LLM_GOOGLE_API_KEY="embed-secret-123", EMBEDDING_MAX_RETRIES="3"))

    assert built["max_retries"] == 3

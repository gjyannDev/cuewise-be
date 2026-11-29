import os

import pytest

from app.core.config import Settings

LLM_DEFAULTS = {  # the app refuses to start without a provider, so every settings object here has one
    "LLM_PROVIDERS": "google",
    "LLM_GOOGLE_API_KEY": "default-test-key",
    "LLM_GOOGLE_MODEL": "gemini-test",
}


@pytest.fixture
def settings_with(monkeypatch):
    """`Settings` built from the env vars given, on top of a valid default provider; other app env vars are cleared."""

    def _settings(**env):
        for name in list(os.environ):
            if name.upper().startswith(("LLM_", "OPENROUTER_", "DEEPGRAM_", "TRANSCRIPTION_", "SPEECH_", "EMBEDDING_")):
                monkeypatch.delenv(name, raising=False)
        for name, value in (LLM_DEFAULTS | env).items():
            monkeypatch.setenv(name, value)
        return Settings(_env_file=None)  # pyright: ignore[reportCallIssue]

    return _settings

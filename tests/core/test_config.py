"""Core settings: app, database and auth only. The AI groups are tested in tests/ai/test_ai_config.py, the feedback
settings in tests/modules/interviews/constants/test_interviews_config.py, the variable names in tests/test_env_contract.py."""

import os
import subprocess
import sys
from pathlib import Path

import pytest
from pydantic import ValidationError

from app.core.config import Settings

ROOT = Path(__file__).resolve().parents[2]


def _settings() -> Settings:
    return Settings.load(env_file=None)


def _example_keys() -> set[str]:
    with open(".env.example", encoding="utf-8") as f:
        return {line.split("=", 1)[0] for line in f if "=" in line and not line.startswith("#")}


def test_core_holds_only_app_database_and_auth_settings():  # AC1
    assert set(Settings.model_fields) == {
        "database_url",
        "direct_url",
        "debug",
        "app_env",
        "jwt_secret_key",
        "jwt_algorithm",
        "jwt_issuer",
        "jwt_audience",
        "access_token_expire_minutes",
    }


def test_core_imports_without_any_llm_variable_set(tmp_path):  # EC9: only core is needed for tokens, logging, errors
    clean = {k: v for k, v in os.environ.items() if not k.upper().startswith(("LLM_", "OPENROUTER_"))}
    code = "import app.core.tokens, sys; print('app.ai' in sys.modules or 'app.ai.ai_config' in sys.modules)"
    result = subprocess.run(
        [sys.executable, "-c", code],
        cwd=tmp_path,  # no .env here
        env={**clean, "PYTHONPATH": str(ROOT)},
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.stdout.strip() == "False", result.stderr


def test_settings_refuse_missing_jwt_secret(monkeypatch):  # AC12, EC18
    monkeypatch.delenv("JWT_SECRET_KEY", raising=False)

    with pytest.raises(ValidationError) as exc:
        _settings()

    assert "jwt_secret_key" in str(exc.value)


def test_settings_refuse_short_jwt_secret(monkeypatch):  # AC12, inferred: weak key
    monkeypatch.setenv("JWT_SECRET_KEY", "too-short")

    with pytest.raises(ValidationError):
        _settings()


def test_app_env_defaults_to_development(monkeypatch):  # AC8, EC1 (moved from the langfuse cases)
    monkeypatch.delenv("APP_ENV", raising=False)

    assert _settings().app_env == "development"


def test_env_example_lists_every_jwt_setting():  # AC12
    assert {
        "JWT_SECRET_KEY",
        "JWT_ALGORITHM",
        "JWT_ISSUER",
        "JWT_AUDIENCE",
        "ACCESS_TOKEN_EXPIRE_MINUTES",
    } <= _example_keys()


def test_env_example_lists_the_embedding_retries():  # U2 AC8
    assert "EMBEDDING_MAX_RETRIES" in _example_keys()


def test_env_example_lists_every_llm_setting():  # AC16, sse-streaming Step 0
    keys = _example_keys()

    assert {
        "LLM_PROVIDERS",
        "LLM_GOOGLE_API_KEY",
        "LLM_GOOGLE_MODEL",
        "LLM_TIMEOUT_SECONDS",
        "LLM_MAX_RETRIES",
        "LLM_TOTAL_BUDGET_SECONDS",
        "LLM_MAX_TOKENS",
    } <= keys
    assert not keys & {"OPENROUTER_API_KEY", "LLM_MODEL", "LLM_BASE_URL"}


def test_env_example_explains_the_reasoning_model_token_cap():  # llm-interviewer AC18
    with open(".env.example", encoding="utf-8") as f:
        text = f.read()

    assert "LLM_MAX_TOKENS=800" in text
    assert "reasoning" in text.lower()


def test_env_example_lists_langfuse_and_app_env():  # AC14
    with open(".env.example", encoding="utf-8") as f:
        text = f.read()

    for name in ("LANGFUSE_PUBLIC_KEY", "LANGFUSE_SECRET_KEY", "LANGFUSE_BASE_URL", "APP_ENV"):
        assert name in text


def test_env_example_lists_every_speech_setting():
    assert {
        "DEEPGRAM_TTS_MODEL",
        "DEEPGRAM_TTS_ENCODING",
        "SPEECH_TIMEOUT_SECONDS",
        "SPEECH_MAX_RETRIES",
        "SPEECH_TOTAL_BUDGET_SECONDS",
    } <= _example_keys()


def test_env_example_lists_every_transcription_setting():  # voice AC8
    assert {
        "DEEPGRAM_API_KEY",
        "DEEPGRAM_MODEL",
        "DEEPGRAM_BASE_URL",
        "TRANSCRIPTION_TIMEOUT_SECONDS",
        "TRANSCRIPTION_MAX_RETRIES",
        "TRANSCRIPTION_TOTAL_BUDGET_SECONDS",
    } <= _example_keys()


def test_env_example_lists_every_embedding_setting():  # AC27
    keys = _example_keys()

    assert {"EMBEDDING_MODEL", "EMBEDDING_DIMENSIONS", "EMBEDDING_BASE_URL", "EMBEDDING_TIMEOUT_SECONDS"} <= keys
    assert "EMBEDDING_API_KEY" not in keys


def test_env_example_lists_every_prompt_setting():  # AC16
    assert {"PROMPT_SOURCE", "PROMPT_CACHE_TTL_SECONDS", "PROMPT_FETCH_TIMEOUT_SECONDS"} <= _example_keys()

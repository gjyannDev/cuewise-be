"""Every environment variable name `.env.example` listed before the settings refactor is still read, with the same
type and value. `INPUT` is what is set; `EXPECTED` is what the old flat `Settings` made of it (measured before the
change, so it is an independent source of truth), now looked up through the new groups."""

import os

import pytest
from pydantic import BaseModel, SecretStr

from app.ai.ai_config import AiSettings
from app.core.config import Settings
from app.core.settings_base import env_names
from app.main import known_env_names
from app.modules.interviews.constants.interviews_config import (
    FeedbackSettings,
    LiveAgentSettings,
)

INPUT = {
    "DATABASE_URL": "postgresql+psycopg://u:p@h:1/d",
    "DIRECT_URL": "postgresql+psycopg://u:p@h:1/d",
    "DEBUG": "true",
    "APP_ENV": "staging-x",
    "JWT_SECRET_KEY": "k" * 40,
    "JWT_ALGORITHM": "HS384",
    "JWT_ISSUER": "iss-x",
    "JWT_AUDIENCE": "aud-x",
    "ACCESS_TOKEN_EXPIRE_MINUTES": "17",
    "LLM_PROVIDERS": "google",
    "LLM_GOOGLE_API_KEY": "gkey-x",
    "LLM_GOOGLE_MODEL": "gmodel-x",
    "LLM_GOOGLE_THINKING_BUDGET": "123",
    "LLM_TIMEOUT_SECONDS": "11",
    "LLM_MAX_RETRIES": "5",
    "LLM_TOTAL_BUDGET_SECONDS": "33",
    "LLM_MAX_TOKENS": "777",
    "FEEDBACK_TOTAL_BUDGET_SECONDS": "61",
    "FEEDBACK_STALE_MARGIN_SECONDS": "31",
    "FEEDBACK_SCORE_MAX_TOKENS": "6001",
    "FEEDBACK_WRITE_MAX_TOKENS": "2001",
    "FEEDBACK_SCORE_TEMPERATURE": "0.7",
    "LIVE_AGENT_ANSWER_SILENCE_SECONDS": "2.5",
    "LIVE_AGENT_OWNER_WAIT_SECONDS": "61",
    "LIVE_AGENT_TURN_DRAIN_SECONDS": "46",
    "LIVE_AGENT_EARLY_SPEECH_SECONDS": "3",
    "LIVE_AGENT_PREDECESSOR_WAIT_SECONDS": "21",
    "LIVE_AGENT_INTERRUPTION_MIN_WORDS": "2",
    "LIVE_AGENT_END_OF_TURN_MIN_DELAY_SECONDS": "0.4",
    "LIVE_AGENT_END_OF_TURN_MAX_DELAY_SECONDS": "5.5",
    "LIVE_AGENT_WAIT_HOLD_SECONDS": "16",
    "EMBEDDING_MODEL": "emb-x",
    "EMBEDDING_DIMENSIONS": "512",
    "EMBEDDING_BASE_URL": "https://emb.example/",
    "EMBEDDING_TIMEOUT_SECONDS": "12",
    "EMBEDDING_MAX_RETRIES": "3",
    "DEEPGRAM_API_KEY": "dgkey-x",
    "DEEPGRAM_MODEL": "nova-x",
    "DEEPGRAM_BASE_URL": "https://dg.example/",
    "TRANSCRIPTION_TIMEOUT_SECONDS": "16",
    "TRANSCRIPTION_MAX_RETRIES": "4",
    "TRANSCRIPTION_TOTAL_BUDGET_SECONDS": "21",
    "DEEPGRAM_TTS_MODEL": "aura-x",
    "DEEPGRAM_TTS_ENCODING": "opus",
    "SPEECH_TIMEOUT_SECONDS": "9",
    "SPEECH_MAX_RETRIES": "6",
    "SPEECH_TOTAL_BUDGET_SECONDS": "13",
    "LIVEKIT_URL": "wss://lk.example",
    "LIVEKIT_API_KEY": "lkkey-x",
    "LIVEKIT_API_SECRET": "lksecret-x",
    "LIVEKIT_AGENT_NAME": "agent-x",
    "LIVEKIT_TOKEN_TTL_MINUTES": "7",
    "LANGFUSE_PUBLIC_KEY": "lfpub-x",
    "LANGFUSE_SECRET_KEY": "lfsec-x",
    "LANGFUSE_BASE_URL": "https://lf.example",
    "PROMPT_SOURCE": "staging",
    "PROMPT_CACHE_TTL_SECONDS": "61",
    "PROMPT_FETCH_TIMEOUT_SECONDS": "3",
}

EXPECTED = {
    "ACCESS_TOKEN_EXPIRE_MINUTES": "17",
    "APP_ENV": "staging-x",
    "DATABASE_URL": "postgresql+psycopg://u:p@h:1/d",
    "DEBUG": "True",
    "DEEPGRAM_API_KEY": "dgkey-x",
    "DEEPGRAM_BASE_URL": "https://dg.example/",
    "DEEPGRAM_MODEL": "nova-x",
    "DEEPGRAM_TTS_ENCODING": "opus",
    "DEEPGRAM_TTS_MODEL": "aura-x",
    "DIRECT_URL": "postgresql+psycopg://u:p@h:1/d",
    "EMBEDDING_BASE_URL": "https://emb.example/",
    "EMBEDDING_DIMENSIONS": "512",
    "EMBEDDING_MAX_RETRIES": "3",
    "EMBEDDING_MODEL": "emb-x",
    "EMBEDDING_TIMEOUT_SECONDS": "12.0",
    "FEEDBACK_SCORE_MAX_TOKENS": "6001",
    "FEEDBACK_SCORE_TEMPERATURE": "0.7",
    "FEEDBACK_STALE_MARGIN_SECONDS": "31.0",
    "FEEDBACK_TOTAL_BUDGET_SECONDS": "61.0",
    "FEEDBACK_WRITE_MAX_TOKENS": "2001",
    "LIVE_AGENT_ANSWER_SILENCE_SECONDS": "2.5",
    "LIVE_AGENT_OWNER_WAIT_SECONDS": "61.0",
    "LIVE_AGENT_TURN_DRAIN_SECONDS": "46.0",
    "LIVE_AGENT_EARLY_SPEECH_SECONDS": "3.0",
    "LIVE_AGENT_PREDECESSOR_WAIT_SECONDS": "21.0",
    "LIVE_AGENT_INTERRUPTION_MIN_WORDS": "2",
    "LIVE_AGENT_END_OF_TURN_MIN_DELAY_SECONDS": "0.4",
    "LIVE_AGENT_END_OF_TURN_MAX_DELAY_SECONDS": "5.5",
    "LIVE_AGENT_WAIT_HOLD_SECONDS": "16.0",
    "JWT_ALGORITHM": "HS384",
    "JWT_AUDIENCE": "aud-x",
    "JWT_ISSUER": "iss-x",
    "JWT_SECRET_KEY": "k" * 40,
    "LANGFUSE_BASE_URL": "https://lf.example",
    "LANGFUSE_PUBLIC_KEY": "lfpub-x",
    "LANGFUSE_SECRET_KEY": "lfsec-x",
    "LIVEKIT_AGENT_NAME": "agent-x",
    "LIVEKIT_API_KEY": "lkkey-x",
    "LIVEKIT_API_SECRET": "lksecret-x",
    "LIVEKIT_TOKEN_TTL_MINUTES": "7",
    "LIVEKIT_URL": "wss://lk.example",
    "LLM_GOOGLE_API_KEY": "gkey-x",
    "LLM_GOOGLE_MODEL": "gmodel-x",
    "LLM_GOOGLE_THINKING_BUDGET": "123",
    "LLM_MAX_RETRIES": "5",
    "LLM_MAX_TOKENS": "777",
    "LLM_PROVIDERS": "google",
    "LLM_TIMEOUT_SECONDS": "11.0",
    "LLM_TOTAL_BUDGET_SECONDS": "33.0",
    "PROMPT_CACHE_TTL_SECONDS": "61.0",
    "PROMPT_FETCH_TIMEOUT_SECONDS": "3.0",
    "PROMPT_SOURCE": "staging",
    "SPEECH_MAX_RETRIES": "6",
    "SPEECH_TIMEOUT_SECONDS": "9.0",
    "SPEECH_TOTAL_BUDGET_SECONDS": "13.0",
    "TRANSCRIPTION_MAX_RETRIES": "4",
    "TRANSCRIPTION_TIMEOUT_SECONDS": "16.0",
    "TRANSCRIPTION_TOTAL_BUDGET_SECONDS": "21.0",
}

CORE = {
    "DATABASE_URL",
    "DIRECT_URL",
    "DEBUG",
    "APP_ENV",
    "JWT_SECRET_KEY",
    "JWT_ALGORITHM",
    "JWT_ISSUER",
    "JWT_AUDIENCE",
    "ACCESS_TOKEN_EXPIRE_MINUTES",
}


def _text(value: object) -> str:
    if isinstance(value, SecretStr):
        return value.get_secret_value()
    return ",".join(value) if isinstance(value, list) else str(value)


def env_values(group: BaseModel) -> dict[str, str]:
    """Each variable a group reads, with the value the group holds for it (walks into sub-groups). Test-only."""
    prefix = type(group).model_config.get("env_prefix", "")
    values: dict[str, str] = {}
    for name, info in type(group).model_fields.items():
        value = getattr(group, name)
        if isinstance(value, BaseModel):
            values |= env_values(value)
        else:
            alias = info.validation_alias if isinstance(info.validation_alias, str) else f"{prefix}{name}"
            values[alias.upper()] = _text(value)
    return values


def problems(expected: dict[str, str], values: dict[str, str]) -> list[str]:
    """Which variables are not read by any group, or read into a different value."""
    return [
        f"{name}: not read" if name not in values else f"{name}: {values[name]!r} != {value!r}"
        for name, value in expected.items()
        if values.get(name) != value
    ]


@pytest.fixture
def full_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    for name in list(os.environ):
        if name.upper() in INPUT or name.upper().startswith(("OPENROUTER_", "LLM_")):
            monkeypatch.delenv(name)
    for name, value in INPUT.items():
        monkeypatch.setenv(name, value)


def test_every_variable_is_still_read_into_the_same_value(full_environment: None) -> None:  # AC4, EC14
    core = {k: v for k, v in env_values(Settings(_env_file=None)).items() if k in CORE}  # pyright: ignore[reportCallIssue]
    values = (
        core
        | env_values(AiSettings.load(env_file=None))
        | env_values(FeedbackSettings.load(env_file=None))
        | env_values(LiveAgentSettings.load(env_file=None))
    )

    assert problems(EXPECTED, values) == []


def test_the_contract_names_a_variable_that_no_group_reads_or_reads_wrongly() -> None:  # EC14
    values = dict(EXPECTED)
    del values["SPEECH_TIMEOUT_SECONDS"]
    values["LLM_MAX_TOKENS"] = "1"

    assert problems(EXPECTED, values) == [
        "LLM_MAX_TOKENS: '1' != '777'",
        "SPEECH_TIMEOUT_SECONDS: not read",
    ]


def test_the_groups_read_no_variable_outside_the_contract() -> None:
    known = env_names(AiSettings) | env_names(FeedbackSettings) | env_names(LiveAgentSettings) | CORE

    assert known == set(EXPECTED)


def _example_names() -> set[str]:
    with open(".env.example", encoding="utf-8") as f:
        return {line.split("=", 1)[0] for line in f if "=" in line and not line.startswith("#")}


def test_env_example_lists_exactly_the_variables_the_groups_read() -> None:  # AC12
    listed = _example_names()

    assert listed == set(EXPECTED), "`.env.example` and the pre-refactor names differ"
    assert listed == {name.upper() for name in known_env_names()}, "`.env.example` and the groups differ"

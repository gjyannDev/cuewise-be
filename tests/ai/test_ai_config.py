import os
import subprocess
import sys
from pathlib import Path

import pytest
from pydantic import ValidationError

from app.ai.ai_config import (
    LLM_VENDORS,
    AiSettings,
    EmbeddingsSettings,
    GoogleSettings,
    LlmSettings,
    ProviderConfig,
    TtsSettings,
)
from app.core.settings_base import env_names
from app.modules.interviews.constants.interviews_constants import KNOWLEDGE_VECTOR_SIZE

GOOGLE = {
    "LLM_PROVIDERS": "google",
    "LLM_GOOGLE_API_KEY": "google-test-secret",
    "LLM_GOOGLE_MODEL": "gemini-test",
}
_PREFIXES = ("LLM_", "OPENROUTER_", "EMBEDDING_", "DEEPGRAM_", "TRANSCRIPTION_", "SPEECH_", "LANGFUSE_", "PROMPT_")


@pytest.fixture
def env(monkeypatch: pytest.MonkeyPatch) -> pytest.MonkeyPatch:
    """A clean AI environment, so a developer's real keys (shell or .env) never leak into these tests."""
    for name in list(os.environ):
        if name.upper().startswith(_PREFIXES) or name.upper() in {"STT", "TTS"}:
            monkeypatch.delenv(name, raising=False)
    return monkeypatch


def _google(env: pytest.MonkeyPatch, **overrides: str) -> None:
    for name, value in {**GOOGLE, **overrides}.items():
        env.setenv(name, value)


def _load() -> AiSettings:
    return AiSettings.load(env_file=None)


def test_the_google_vendor_group_reads_its_own_variables(env: pytest.MonkeyPatch) -> None:  # AC2, shape check
    _google(env, LLM_GOOGLE_THINKING_BUDGET="128")

    google = _load().llm.google

    assert google.api_key is not None and google.api_key.get_secret_value() == "google-test-secret"
    assert (google.model, google.thinking_budget) == ("gemini-test", 128)


@pytest.mark.parametrize("group_name", ["LLM_GOOGLE", "STT", "TTS"])
def test_a_variable_named_like_a_group_is_not_read_as_json(env: pytest.MonkeyPatch, group_name: str) -> None:
    _google(env)
    env.setenv(group_name, '{"model": "from-json"')  # not even valid JSON: must not break startup

    ai = _load()

    assert ai.llm.google.model == "gemini-test"


# --- llm: defaults, limits and the LLM_PROVIDERS rules (copied from tests/core/test_config.py, new paths) ---


def test_llm_providers_are_required_and_the_limits_have_documented_defaults(env: pytest.MonkeyPatch) -> None:  # EC5
    _google(env)
    llm = _load().llm

    assert llm.providers == ["google"]
    assert (llm.timeout_seconds, llm.max_retries, llm.total_budget_seconds, llm.max_tokens) == (15, 2, 30, 4000)


def test_listed_provider_with_its_block_is_configured(env: pytest.MonkeyPatch) -> None:
    _google(env)

    [config] = _load().llm.provider_configs

    assert isinstance(config, ProviderConfig)
    assert (config.name, config.model) == ("google", "gemini-test")
    assert config.api_key.get_secret_value() == "google-test-secret"


def test_provider_list_is_trimmed_lowercased_and_ignores_blanks(env: pytest.MonkeyPatch) -> None:
    _google(env, LLM_PROVIDERS=" Google , ")

    assert _load().llm.providers == ["google"]


@pytest.mark.parametrize("blank", [None, "", "  ", " , "])
def test_an_empty_or_blank_provider_list_refuses_to_start(env: pytest.MonkeyPatch, blank: str | None) -> None:  # EC5
    for name, value in GOOGLE.items():
        env.setenv(name, value)  # a vendor block alone does not turn it on: the list decides
    if blank is None:
        env.delenv("LLM_PROVIDERS")
    else:
        env.setenv("LLM_PROVIDERS", blank)

    with pytest.raises(ValidationError) as exc:
        _load()

    assert "LLM_PROVIDERS" in str(exc.value)
    assert "google-test-secret" not in str(exc.value)


@pytest.mark.parametrize("missing", ["LLM_GOOGLE_API_KEY", "LLM_GOOGLE_MODEL"])
def test_a_listed_provider_needs_its_key_and_model(env: pytest.MonkeyPatch, missing: str) -> None:  # EC5
    _google(env)
    env.delenv(missing)

    with pytest.raises(ValidationError) as exc:
        _load()

    assert missing in str(exc.value)


def test_blank_vendor_values_count_as_missing(env: pytest.MonkeyPatch) -> None:  # EC6: blank is unset
    _google(env, LLM_GOOGLE_API_KEY="  ")

    with pytest.raises(ValidationError) as exc:
        _load()

    assert "LLM_GOOGLE_API_KEY" in str(exc.value)


def test_unknown_provider_name_is_refused(env: pytest.MonkeyPatch) -> None:  # EC5
    _google(env, LLM_PROVIDERS="google,mystery")

    with pytest.raises(ValidationError) as exc:
        _load()

    assert "mystery" in str(exc.value)


def test_duplicate_provider_name_is_refused(env: pytest.MonkeyPatch) -> None:  # EC5
    _google(env, LLM_PROVIDERS="google,google")

    with pytest.raises(ValidationError) as exc:
        _load()

    assert "more than once" in str(exc.value)


def test_api_key_never_shows_in_repr_or_errors(env: pytest.MonkeyPatch) -> None:  # EC13
    _google(env)

    ai = _load()

    assert "google-test-secret" not in repr(ai)
    assert "google-test-secret" not in str(ai.model_dump())
    assert "google-test-secret" not in repr(ai.llm.provider_configs)

    env.delenv("LLM_GOOGLE_MODEL")
    with pytest.raises(ValidationError) as exc:
        _load()
    assert "google-test-secret" not in str(exc.value)


@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("LLM_TIMEOUT_SECONDS", "0"),
        ("LLM_MAX_RETRIES", "-1"),
        ("LLM_TOTAL_BUDGET_SECONDS", "0"),
        ("LLM_MAX_TOKENS", "0"),
        ("LLM_GOOGLE_THINKING_BUDGET", "-2"),
    ],
)
def test_llm_limits_must_be_in_range(env: pytest.MonkeyPatch, name: str, value: str) -> None:  # inferred: zero budget
    _google(env)
    env.setenv(name, value)

    with pytest.raises(ValidationError) as exc:
        _load()

    assert name.removeprefix("LLM_GOOGLE_").removeprefix("LLM_").lower() in str(exc.value)


# --- vendors: chat parameters and the list that names them (AC14) ---


def test_every_listed_vendor_is_a_typed_attribute_with_a_key_and_a_model() -> None:  # AC14
    assert LLM_VENDORS == ("google",)
    for name in LLM_VENDORS:
        assert {"api_key", "model"} <= set(LlmSettings.model_fields[name].annotation.model_fields)


def test_a_blank_thinking_budget_is_unset_and_left_out_of_the_chat_params(env: pytest.MonkeyPatch) -> None:  # EC6
    _google(env, LLM_GOOGLE_THINKING_BUDGET="")
    llm = _load().llm

    assert llm.google.thinking_budget is None
    assert llm.chat_params("google") == {}


@pytest.mark.parametrize("budget", [0, -1, 256])
def test_a_thinking_budget_reaches_the_chat_params(env: pytest.MonkeyPatch, budget: int) -> None:
    _google(env, LLM_GOOGLE_THINKING_BUDGET=str(budget))

    assert _load().llm.chat_params("google") == {"thinking_budget": budget}


# --- langfuse (copied: AC8, EC1, EC2) ---


def test_langfuse_is_off_when_unset_and_blank_keys_count_as_unset(env: pytest.MonkeyPatch) -> None:  # EC6
    _google(env)
    assert _load().langfuse.enabled is False

    for name in ("LANGFUSE_PUBLIC_KEY", "LANGFUSE_SECRET_KEY", "LANGFUSE_BASE_URL"):
        env.setenv(name, "")
    langfuse = _load().langfuse

    assert langfuse.enabled is False
    assert (langfuse.public_key, langfuse.secret_key, langfuse.base_url) == (None, None, None)


def test_langfuse_is_on_only_with_both_keys(env: pytest.MonkeyPatch) -> None:
    _google(env)
    env.setenv("LANGFUSE_PUBLIC_KEY", "pk-test")
    assert _load().langfuse.enabled is False

    env.setenv("LANGFUSE_SECRET_KEY", "sk-test")
    assert _load().langfuse.enabled is True


def test_langfuse_secret_key_is_not_echoed(env: pytest.MonkeyPatch) -> None:  # EC13
    _google(env)
    env.setenv("LANGFUSE_SECRET_KEY", "sk-very-secret")

    assert "sk-very-secret" not in repr(_load())


# --- prompts (copied: AC16, EC17) ---


def test_prompt_settings_default_to_the_repo_source(env: pytest.MonkeyPatch) -> None:
    _google(env)
    prompts = _load().prompts

    assert (prompts.source, prompts.cache_ttl_seconds, prompts.fetch_timeout_seconds) == ("repo", 60, 2)


@pytest.mark.parametrize("source", ["repo", "staging", "production"])
def test_prompt_source_accepts_the_three_sources(env: pytest.MonkeyPatch, source: str) -> None:
    _google(env, PROMPT_SOURCE=source)

    assert _load().prompts.source == source


@pytest.mark.parametrize("value", ["prod", "Production ", "", "langfuse"])
def test_an_invalid_prompt_source_refuses_to_start(env: pytest.MonkeyPatch, value: str) -> None:
    _google(env, PROMPT_SOURCE=value)

    with pytest.raises(ValidationError):
        _load()


@pytest.mark.parametrize("name", ["PROMPT_CACHE_TTL_SECONDS", "PROMPT_FETCH_TIMEOUT_SECONDS"])
def test_prompt_timings_must_be_positive(env: pytest.MonkeyPatch, name: str) -> None:
    _google(env, **{name: "0"})

    with pytest.raises(ValidationError):
        _load()


# --- embeddings: the key is the Google key of the llm group (EC8) ---


def test_embedding_defaults(env: pytest.MonkeyPatch) -> None:
    _google(env)
    e = _load().embeddings

    assert (e.model, e.dimensions, e.base_url, e.timeout_seconds, e.max_retries) == (
        "gemini-embedding-001",
        768,
        "https://generativelanguage.googleapis.com/v1beta/",
        10,
        1,
    )


def test_embedding_dimensions_match_the_vector_column() -> None:  # a mismatch needs a migration
    assert EmbeddingsSettings.model_fields["dimensions"].default == KNOWLEDGE_VECTOR_SIZE


def test_embeddings_have_no_secret_of_their_own() -> None:  # EC8: no second key
    assert not [name for name in env_names(EmbeddingsSettings) if name.endswith("API_KEY")]


@pytest.mark.parametrize(
    ("name", "value"),
    [("EMBEDDING_DIMENSIONS", "0"), ("EMBEDDING_TIMEOUT_SECONDS", "0"), ("EMBEDDING_MAX_RETRIES", "-1")],
)
def test_embedding_limits_must_be_in_range(env: pytest.MonkeyPatch, name: str, value: str) -> None:
    _google(env, **{name: value})

    with pytest.raises(ValidationError) as exc:
        _load()

    assert name.removeprefix("EMBEDDING_").lower() in str(exc.value)


# --- speech: one key for both directions, stt and tts groups (EC6, EC11) ---


def test_speech_is_off_without_a_key_with_the_documented_defaults(env: pytest.MonkeyPatch) -> None:  # EC11
    _google(env)
    speech = _load().speech

    assert speech.api_key is None
    assert speech.base_url == "https://api.deepgram.com/"
    assert (speech.stt.model, speech.stt.timeout_seconds, speech.stt.max_retries, speech.stt.total_budget_seconds) == (
        "nova-3",
        15,
        1,
        20,
    )
    assert (speech.tts.model, speech.tts.encoding) == ("aura-asteria-en", "mp3")
    assert (speech.tts.timeout_seconds, speech.tts.max_retries, speech.tts.total_budget_seconds) == (8, 1, 10)


def test_speech_groups_read_the_existing_variable_names(env: pytest.MonkeyPatch) -> None:
    _google(
        env,
        DEEPGRAM_API_KEY="dg-very-secret",
        DEEPGRAM_MODEL="nova-3-medical",
        DEEPGRAM_BASE_URL="https://dg.example/",
        DEEPGRAM_TTS_MODEL="aura-2-orion-en",
        DEEPGRAM_TTS_ENCODING="opus",
        TRANSCRIPTION_TIMEOUT_SECONDS="12",
        TRANSCRIPTION_MAX_RETRIES="3",
        TRANSCRIPTION_TOTAL_BUDGET_SECONDS="21",
        SPEECH_TIMEOUT_SECONDS="9",
        SPEECH_MAX_RETRIES="4",
        SPEECH_TOTAL_BUDGET_SECONDS="13",
    )

    speech = _load().speech

    assert speech.api_key is not None and speech.api_key.get_secret_value() == "dg-very-secret"
    assert speech.base_url == "https://dg.example/"
    assert (speech.stt.model, speech.stt.timeout_seconds, speech.stt.max_retries, speech.stt.total_budget_seconds) == (
        "nova-3-medical",
        12,
        3,
        21,
    )
    assert (speech.tts.model, speech.tts.encoding) == ("aura-2-orion-en", "opus")
    assert (speech.tts.timeout_seconds, speech.tts.max_retries, speech.tts.total_budget_seconds) == (9, 4, 13)
    assert "dg-very-secret" not in repr(speech)


def test_a_blank_deepgram_key_counts_as_unset(env: pytest.MonkeyPatch) -> None:  # EC11
    _google(env, DEEPGRAM_API_KEY="  ")

    assert _load().speech.api_key is None


@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("TRANSCRIPTION_TIMEOUT_SECONDS", "0"),
        ("TRANSCRIPTION_MAX_RETRIES", "-1"),
        ("TRANSCRIPTION_TOTAL_BUDGET_SECONDS", "0"),
        ("SPEECH_TIMEOUT_SECONDS", "0"),
        ("SPEECH_MAX_RETRIES", "-1"),
        ("SPEECH_TOTAL_BUDGET_SECONDS", "0"),
        ("DEEPGRAM_TTS_ENCODING", "wav"),
    ],
)
def test_speech_limits_must_be_in_range_and_the_encoding_known(env: pytest.MonkeyPatch, name: str, value: str) -> None:
    _google(env, DEEPGRAM_API_KEY="dg-very-secret", **{name: value})

    with pytest.raises(ValidationError) as exc:
        _load()

    assert "dg-very-secret" not in str(exc.value)


# --- the whole: precedence, mutability, the import, and the names it reads ---

ROOT = Path(__file__).resolve().parents[2]


def test_the_os_environment_wins_over_the_env_file(env: pytest.MonkeyPatch, tmp_path: Path) -> None:  # EC7
    path = tmp_path / ".env"
    path.write_text("LLM_PROVIDERS=google\nLLM_GOOGLE_API_KEY=k\nLLM_GOOGLE_MODEL=from-file\nLLM_MAX_TOKENS=11\n")
    env.setenv("LLM_MAX_TOKENS", "22")

    llm = AiSettings.load(env_file=path).llm

    assert (llm.google.model, llm.max_tokens) == ("from-file", 22)


def test_an_unknown_key_in_the_env_file_does_not_fail_the_load(env: pytest.MonkeyPatch, tmp_path: Path) -> None:  # EC4
    path = tmp_path / ".env"
    path.write_text("LLM_MAX_TOKNES=1\n")
    _google(env)

    assert AiSettings.load(env_file=path).llm.max_tokens == 4000


def test_groups_are_mutable_and_a_later_read_sees_the_new_value(env: pytest.MonkeyPatch) -> None:  # EC12
    _google(env)
    ai = _load()

    env.setattr(ai.llm, "max_retries", 0)
    env.setattr(ai.llm.google, "model", "patched")

    assert ai.llm.max_retries == 0
    assert ai.llm.provider_configs[0].model == "patched"


def _import_ai_config(tmp_path: Path, **env: str) -> subprocess.CompletedProcess[str]:
    """Import the module in a clean process from a directory with no .env (a developer's own file never counts)."""
    clean = {k: v for k, v in os.environ.items() if not k.upper().startswith(_PREFIXES)}
    return subprocess.run(
        [sys.executable, "-c", "import app.ai.ai_config as c; print(c.ai_settings.llm.max_tokens)"],
        cwd=tmp_path,
        env={**clean, "PYTHONPATH": str(ROOT), **env},
        capture_output=True,
        text=True,
        check=False,
    )


def test_ai_settings_load_when_the_module_is_imported(tmp_path: Path) -> None:
    result = _import_ai_config(tmp_path, **GOOGLE)

    assert result.stdout.strip() == "4000", result.stderr


def test_an_invalid_llm_environment_fails_the_import_with_the_same_message(tmp_path: Path) -> None:  # EC10
    result = _import_ai_config(tmp_path, LLM_PROVIDERS="", LLM_GOOGLE_API_KEY="google-test-secret")

    assert result.returncode != 0
    assert "LLM_PROVIDERS is empty: list at least one provider (e.g. LLM_PROVIDERS=google)" in result.stderr
    assert "google-test-secret" not in result.stderr


def test_env_names_cover_every_group_including_the_unprefixed_ones() -> None:
    names = env_names(AiSettings)

    assert {
        "LLM_PROVIDERS",
        "LLM_MAX_TOKENS",
        "LLM_GOOGLE_API_KEY",
        "LLM_GOOGLE_MODEL",
        "LLM_GOOGLE_THINKING_BUDGET",
        "EMBEDDING_MODEL",
        "DEEPGRAM_API_KEY",
        "DEEPGRAM_BASE_URL",
        "DEEPGRAM_MODEL",
        "TRANSCRIPTION_TIMEOUT_SECONDS",
        "TRANSCRIPTION_MAX_RETRIES",
        "TRANSCRIPTION_TOTAL_BUDGET_SECONDS",
        "DEEPGRAM_TTS_MODEL",
        "DEEPGRAM_TTS_ENCODING",
        "SPEECH_TIMEOUT_SECONDS",
        "SPEECH_MAX_RETRIES",
        "SPEECH_TOTAL_BUDGET_SECONDS",
        "LANGFUSE_PUBLIC_KEY",
        "PROMPT_SOURCE",
    } <= names
    assert not names & {"LLM", "LLM_GOOGLE", "STT", "TTS", "SPEECH"}  # group names are not variables


def test_a_group_can_be_built_from_values_for_tests_that_script_the_settings(env: pytest.MonkeyPatch) -> None:
    env.setenv("LLM_MAX_TOKENS", "999")  # a constructor value beats the environment

    llm = LlmSettings(
        providers=["google"], max_tokens=5, google=GoogleSettings(api_key="k", model="m", thinking_budget=0)
    )

    assert (llm.max_tokens, llm.provider_configs[0].model, llm.chat_params("google")) == (
        5,
        "m",
        {"thinking_budget": 0},
    )


def test_an_aliased_group_is_built_by_its_variable_name_and_a_field_name_is_ignored() -> None:  # R4: known trap
    assert TtsSettings(SPEECH_TIMEOUT_SECONDS=3).timeout_seconds == 3  # pyright: ignore[reportCallIssue]
    # populate_by_name stays off on purpose (it would also read unprefixed names such as TIMEOUT_SECONDS from the
    # environment), so tests that need other values patch the attribute on the instance instead.
    assert TtsSettings(timeout_seconds=3).timeout_seconds == 8  # pyright: ignore[reportCallIssue]

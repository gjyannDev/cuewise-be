from typing import Annotated, Literal, Self

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    SecretStr,
    field_validator,
    model_validator,
)
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict

# Vendors the app knows, each with an `LLM_<NAME>_API_KEY / _MODEL` block below. Adding one = its name here, its two
# fields, and a chat-model builder in `ai/llm/llm_factory.py`.
LLM_VENDORS = ("google",)
_VENDOR_FIELDS = ("api_key", "model")
# Per vendor, the chat-model settings LangChain doesn't unify across vendors (reasoning/thinking), each read from
# `llm_<vendor>_<param>` when set. The LangChain factory passes them to that vendor's chat model; unset = the vendor's
# default. Google: only `thinking_budget` (the bundled SDK has no `thinking_level` yet; test_langchain_behaviour.py).
LLM_VENDOR_CHAT_PARAMS: dict[str, tuple[str, ...]] = {"google": ("thinking_budget",)}
# Replaced by LLM_PROVIDERS + the vendor blocks; still read only so a stale .env fails loudly instead of running
# without the LLM.
_REMOVED_LLM_SETTINGS = ("OPENROUTER_API_KEY", "LLM_MODEL", "LLM_BASE_URL")


class ProviderConfig(BaseModel):
    """One listed provider, resolved from its vendor block."""

    model_config = ConfigDict(frozen=True)

    name: str
    api_key: SecretStr
    model: str


# Aura output encodings the app can serve (each maps to a media type in `ai/speech/tts/tts_deepgram.py`).
SpeechEncoding = Literal["mp3", "opus", "aac", "flac", "linear16"]


class _SpeechPart(BaseModel):
    model_config = ConfigDict(frozen=True)

    model: str
    timeout_seconds: float
    max_retries: int
    total_budget_seconds: float


class SttSettings(_SpeechPart):
    """Speech-to-text (voice answers)."""


class TtsSettings(_SpeechPart):
    """Text-to-speech (the interviewer's voice)."""

    encoding: SpeechEncoding


class SpeechSettings(BaseModel):
    """The speech vendor's settings, grouped (see `Settings.speech`). One key and base URL serve both directions."""

    model_config = ConfigDict(frozen=True)

    api_key: SecretStr | None
    base_url: str
    stt: SttSettings
    tts: TtsSettings


class Settings(BaseSettings):
    database_url: str
    debug: bool = False
    # Labels every Langfuse trace (development / production ...), so environments stay apart in one project.
    app_env: str = "development"

    # No default: the app must not start with a guessable signing key.
    jwt_secret_key: str = Field(min_length=32)
    jwt_algorithm: str = "HS256"
    jwt_issuer: str = "cuewise-api"
    jwt_audience: str = "cuewise-client"
    access_token_expire_minutes: int = Field(default=60, gt=0)

    # LLM providers in order, primary first; the later ones are the fallback chain. Required (at least one).
    llm_providers: Annotated[list[str], NoDecode] = Field(default_factory=list)
    llm_google_api_key: SecretStr | None = None
    llm_google_model: str | None = None
    # Gemini's thinking token budget for the LangChain chat model (0 = off, -1 = dynamic); unset = the model default.
    llm_google_thinking_budget: int | None = Field(default=None, ge=-1)
    llm_timeout_seconds: float = Field(default=15, gt=0)
    llm_max_retries: int = Field(default=2, ge=0)
    llm_total_budget_seconds: float = Field(default=30, gt=0)
    llm_max_tokens: int = Field(default=4000, gt=0)
    # End-of-interview feedback: one budget for both calls (each still within the per-call limits above); a
    # `generating` row older than budget + margin is taken over by the next request (a crashed one left it behind).
    feedback_total_budget_seconds: float = Field(default=60, gt=0)
    feedback_stale_margin_seconds: float = Field(default=30, ge=0)
    # The score reply of the largest interview is about 4,000 tokens; a reply cut off by the cap is invalid JSON.
    feedback_score_max_tokens: int = Field(default=6000, gt=0)
    feedback_write_max_tokens: int = Field(default=2000, gt=0)
    # Low, so the same interview scores (nearly) the same twice.
    feedback_score_temperature: float = Field(default=0.2, ge=0, le=2)

    # Embeddings for reference-note retrieval (Gemini's native endpoint: only it takes the query/document task types
    # and a reduced size). The key is LLM_GOOGLE_API_KEY, so there is no second secret; without it, notes are picked
    # by role and level alone. The dimensions must equal the vector column's size (a new migration to change it).
    embedding_model: str = "gemini-embedding-001"
    embedding_dimensions: int = Field(default=768, gt=0)
    embedding_base_url: str = "https://generativelanguage.googleapis.com/v1beta/"
    # Per attempt. At interview start the whole embedding step is also capped (RETRIEVAL_TIME_CAP_SECONDS).
    embedding_timeout_seconds: float = Field(default=10, gt=0)
    # One retry, for a 429 or 5xx: at interview start the whole call has a 5-second cap, so more would rarely fit.
    embedding_max_retries: int = Field(default=1, ge=0)

    # Speech-to-text for voice answers (Deepgram). No key = voice answers off; everything else still works.
    deepgram_api_key: SecretStr | None = None
    deepgram_model: str = "nova-3"
    deepgram_base_url: str = "https://api.deepgram.com/"
    transcription_timeout_seconds: float = Field(default=15, gt=0)
    transcription_max_retries: int = Field(default=1, ge=0)
    # Kept under the web app's 25 s forwarder timeout, so a slow transcription fails here with a clean 503.
    transcription_total_budget_seconds: float = Field(default=20, gt=0)
    # Text-to-speech for the interviewer's voice (Deepgram Aura, same key). Aura 1 "asteria" won the Phase 0 spike
    # (2026-11-15): ~0.3-0.5 s per clip warm, against ~0.9-2 s for Aura 2 "thalia" (see interview-room/task.md).
    deepgram_tts_model: str = "aura-asteria-en"
    deepgram_tts_encoding: SpeechEncoding = "mp3"
    speech_timeout_seconds: float = Field(default=8, gt=0)
    speech_max_retries: int = Field(default=1, ge=0)
    # Under the web app's forwarder budget for the speech routes, so a slow clip fails here with a clean 503.
    speech_total_budget_seconds: float = Field(default=10, gt=0)

    # Langfuse tracing: both keys set = on, anything less = off (see `langfuse_enabled`).
    langfuse_public_key: SecretStr | None = None
    langfuse_secret_key: SecretStr | None = None
    langfuse_base_url: str | None = None

    # Where routed prompt text comes from (U4): `repo` sends app/prompts/ files with no Langfuse prompt call; `staging` /
    # `production` serve that Langfuse label, refreshed in the background, with the repo as fallback. Separate from APP_ENV
    # so the Langfuse path can be tried locally.
    prompt_source: Literal["repo", "staging", "production"] = "repo"
    # How often the background refresh re-reads every route from Langfuse, and how long one fetch may take.
    prompt_cache_ttl_seconds: float = Field(default=60, gt=0)
    prompt_fetch_timeout_seconds: float = Field(default=2, gt=0)
    removed_openrouter_api_key: SecretStr | None = Field(default=None, validation_alias="OPENROUTER_API_KEY")
    removed_llm_model: str | None = Field(default=None, validation_alias="LLM_MODEL")
    removed_llm_base_url: str | None = Field(default=None, validation_alias="LLM_BASE_URL")

    # Validation errors would otherwise echo every input value, API keys included.
    model_config = SettingsConfigDict(env_file=".env", hide_input_in_errors=True)

    @field_validator("llm_providers", mode="before")
    @classmethod
    def _split_providers(cls, value: object) -> object:
        if isinstance(value, str):
            return [name.strip().lower() for name in value.split(",") if name.strip()]
        return value

    @field_validator(
        "llm_google_api_key",
        "llm_google_model",
        "llm_google_thinking_budget",
        "deepgram_api_key",
        "langfuse_public_key",
        "langfuse_secret_key",
        "langfuse_base_url",
        "removed_openrouter_api_key",
        "removed_llm_model",
        "removed_llm_base_url",
        mode="before",
    )
    @classmethod
    def _blank_is_unset(cls, value: object) -> object:
        # .env.example ships these blank; an empty value means "not configured", not "empty key".
        return None if isinstance(value, str) and not value.strip() else value

    @model_validator(mode="after")
    def _providers_are_complete(self) -> Self:
        removed = [
            name
            for name, value in zip(
                _REMOVED_LLM_SETTINGS,
                (self.removed_openrouter_api_key, self.removed_llm_model, self.removed_llm_base_url),
                strict=True,
            )
            if value is not None
        ]
        if removed:
            raise ValueError(
                f"{', '.join(removed)} no longer exist: set LLM_PROVIDERS (e.g. google) and that vendor's "
                "LLM_<VENDOR>_API_KEY, LLM_<VENDOR>_MODEL and LLM_<VENDOR>_BASE_URL instead"
            )
        if not self.llm_providers:
            raise ValueError("LLM_PROVIDERS is empty: list at least one provider (e.g. LLM_PROVIDERS=google)")
        unknown = [name for name in self.llm_providers if name not in LLM_VENDORS]
        if unknown:
            raise ValueError(f"LLM_PROVIDERS has unknown names {unknown}; known: {', '.join(LLM_VENDORS)}")
        if len(set(self.llm_providers)) != len(self.llm_providers):
            raise ValueError("LLM_PROVIDERS lists a provider more than once")
        missing = [
            f"LLM_{name.upper()}_{field.upper()}"
            for name in self.llm_providers
            for field in _VENDOR_FIELDS
            if getattr(self, f"llm_{name}_{field}") is None
        ]
        if missing:
            # Half a config would leave the interviewer without a model; fail at startup instead.
            raise ValueError(f"LLM_PROVIDERS lists a provider whose settings are missing: {', '.join(missing)}")
        return self

    @property
    def llm_provider_configs(self) -> list[ProviderConfig]:
        return [
            ProviderConfig(name=name, **{field: getattr(self, f"llm_{name}_{field}") for field in _VENDOR_FIELDS})
            for name in self.llm_providers
        ]

    def llm_chat_params(self, vendor: str) -> dict[str, object]:
        """The vendor's chat-model settings from `LLM_VENDOR_CHAT_PARAMS` that are set (unset ones are left out)."""
        params = {name: getattr(self, f"llm_{vendor}_{name}") for name in LLM_VENDOR_CHAT_PARAMS.get(vendor, ())}
        return {name: value for name, value in params.items() if value is not None}

    @property
    def langfuse_enabled(self) -> bool:
        return self.langfuse_public_key is not None and self.langfuse_secret_key is not None

    @property
    def transcription_configured(self) -> bool:
        return self.deepgram_api_key is not None

    @property
    def speech(self) -> SpeechSettings:
        """Every speech setting in one read-only group, so the speech factories depend on one object. The env var
        names stay flat (a nested model would rename them, e.g. `DEEPGRAM__API_KEY`, and break existing .env files)."""
        return SpeechSettings(
            api_key=self.deepgram_api_key,
            base_url=self.deepgram_base_url,
            stt=SttSettings(
                model=self.deepgram_model,
                timeout_seconds=self.transcription_timeout_seconds,
                max_retries=self.transcription_max_retries,
                total_budget_seconds=self.transcription_total_budget_seconds,
            ),
            tts=TtsSettings(
                model=self.deepgram_tts_model,
                encoding=self.deepgram_tts_encoding,
                timeout_seconds=self.speech_timeout_seconds,
                max_retries=self.speech_max_retries,
                total_budget_seconds=self.speech_total_budget_seconds,
            ),
        )

    @property
    def embedding_configured(self) -> bool:
        return self.llm_google_api_key is not None


# Values come from env vars / .env at runtime, which Pyright can't see.
settings = Settings()  # pyright: ignore[reportCallIssue]

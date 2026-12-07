
from pathlib import Path
from typing import Annotated, Literal, Self

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    SecretStr,
    field_validator,
    model_validator,
)
from pydantic_settings import NoDecode, SettingsConfigDict

from app.core.settings_base import BlankIsUnset, SettingsGroup, load_subgroups

# Vendors the app knows. Each is an attribute of `LlmSettings` with the same name, holding its `LLM_<NAME>_*` variables.
# Adding one = its settings class and attribute here, its name in this tuple, and a builder in `llm/llm_factory.py`.
LLM_VENDORS = ("google",)
_VENDOR_FIELDS = ("api_key", "model")


class ProviderConfig(BaseModel):
    """One listed provider, resolved from its vendor settings."""

    model_config = ConfigDict(frozen=True)

    name: str
    api_key: SecretStr
    model: str


class GoogleSettings(SettingsGroup):
    """Google AI Studio (Gemini): `LLM_GOOGLE_*`."""

    model_config = SettingsConfigDict(env_prefix="LLM_GOOGLE_")

    api_key: BlankIsUnset[SecretStr] = None
    model: BlankIsUnset[str] = None
    # Gemini's thinking token budget (0 = off, -1 = dynamic); unset = the model default.
    thinking_budget: BlankIsUnset[Annotated[int, Field(ge=-1)]] = None

    def chat_params(self) -> dict[str, object]:
        """The chat-model settings LangChain doesn't unify across vendors, only the ones that are set."""
        return {} if self.thinking_budget is None else {"thinking_budget": self.thinking_budget}


class LlmSettings(SettingsGroup):
    model_config = SettingsConfigDict(env_prefix="LLM_")

    # In order, primary first; the later ones are the fallback chain. Required (at least one).
    providers: Annotated[list[str], NoDecode] = Field(default_factory=list)
    timeout_seconds: float = Field(default=15, gt=0)
    max_retries: int = Field(default=2, ge=0)
    total_budget_seconds: float = Field(default=30, gt=0)
    max_tokens: int = Field(default=4000, gt=0)
    google: Annotated[GoogleSettings, NoDecode] = Field(default_factory=GoogleSettings)

    @field_validator("providers", mode="before")
    @classmethod
    def _split_providers(cls, value: object) -> object:
        if isinstance(value, str):
            return [name.strip().lower() for name in value.split(",") if name.strip()]
        return value

    @model_validator(mode="after")
    def _providers_are_complete(self) -> Self:
        if not self.providers:
            raise ValueError("LLM_PROVIDERS is empty: list at least one provider (e.g. LLM_PROVIDERS=google)")
        unknown = [name for name in self.providers if name not in LLM_VENDORS]
        if unknown:
            raise ValueError(f"LLM_PROVIDERS has unknown names {unknown}; known: {', '.join(LLM_VENDORS)}")
        if len(set(self.providers)) != len(self.providers):
            raise ValueError("LLM_PROVIDERS lists a provider more than once")
        missing = [
            f"LLM_{name.upper()}_{field.upper()}"
            for name in self.providers
            for field in _VENDOR_FIELDS
            if getattr(getattr(self, name), field) is None
        ]
        if missing:
            # Half a config would leave the interviewer without a model; fail at startup instead.
            raise ValueError(f"LLM_PROVIDERS lists a provider whose settings are missing: {', '.join(missing)}")
        return self

    @property
    def provider_configs(self) -> list[ProviderConfig]:
        return [
            ProviderConfig(name=name, **{field: getattr(getattr(self, name), field) for field in _VENDOR_FIELDS})
            for name in self.providers
        ]

    def chat_params(self, vendor: str) -> dict[str, object]:
        return getattr(self, vendor).chat_params()


class EmbeddingsSettings(SettingsGroup):
    """Reference-note retrieval, through Gemini's native endpoint. The key is `LLM_GOOGLE_API_KEY` (no second secret)."""

    model_config = SettingsConfigDict(env_prefix="EMBEDDING_")

    model: str = "gemini-embedding-001"
    # Must equal the vector column's size (a new migration to change it).
    dimensions: int = Field(default=768, gt=0)
    base_url: str = "https://generativelanguage.googleapis.com/v1beta/"
    timeout_seconds: float = Field(default=10, gt=0)
    max_retries: int = Field(default=1, ge=0)


# Aura output encodings the app can serve (each maps to a media type in `speech/tts/tts_deepgram.py`).
SpeechEncoding = Literal["mp3", "opus", "aac", "flac", "linear16"]


class SttSettings(SettingsGroup):
    """Speech-to-text (voice answers). The names do not share a prefix, so each field names its variable."""

    model: str = Field(default="nova-3", validation_alias="DEEPGRAM_MODEL")
    timeout_seconds: float = Field(default=15, gt=0, validation_alias="TRANSCRIPTION_TIMEOUT_SECONDS")
    max_retries: int = Field(default=1, ge=0, validation_alias="TRANSCRIPTION_MAX_RETRIES")
    # Under the web app's 25 s forwarder timeout, so a slow transcription fails here with a clean 503.
    total_budget_seconds: float = Field(default=20, gt=0, validation_alias="TRANSCRIPTION_TOTAL_BUDGET_SECONDS")


class TtsSettings(SettingsGroup):
    """Text-to-speech (the interviewer's voice)."""

    model: str = Field(default="aura-asteria-en", validation_alias="DEEPGRAM_TTS_MODEL")
    encoding: SpeechEncoding = Field(default="mp3", validation_alias="DEEPGRAM_TTS_ENCODING")
    timeout_seconds: float = Field(default=8, gt=0, validation_alias="SPEECH_TIMEOUT_SECONDS")
    max_retries: int = Field(default=1, ge=0, validation_alias="SPEECH_MAX_RETRIES")
    total_budget_seconds: float = Field(default=10, gt=0, validation_alias="SPEECH_TOTAL_BUDGET_SECONDS")


class SpeechSettings(SettingsGroup):
    """The speech vendor (Deepgram): one key and base URL serve both directions. No key = speech off."""

    api_key: BlankIsUnset[SecretStr] = Field(default=None, validation_alias="DEEPGRAM_API_KEY")
    base_url: str = Field(default="https://api.deepgram.com/", validation_alias="DEEPGRAM_BASE_URL")
    stt: Annotated[SttSettings, NoDecode] = Field(default_factory=SttSettings)
    tts: Annotated[TtsSettings, NoDecode] = Field(default_factory=TtsSettings)


class PromptsSettings(SettingsGroup):
    """Where routed prompt text comes from: `repo` sends the app/prompts/ files with no Langfuse prompt call;
    `staging` / `production` serve that Langfuse label, refreshed in the background, with the repo as fallback."""

    model_config = SettingsConfigDict(env_prefix="PROMPT_")

    source: Literal["repo", "staging", "production"] = "repo"
    cache_ttl_seconds: float = Field(default=60, gt=0)
    fetch_timeout_seconds: float = Field(default=2, gt=0)


class LangfuseSettings(SettingsGroup):
    """Tracing: both keys set = on, anything less = off."""

    model_config = SettingsConfigDict(env_prefix="LANGFUSE_")

    public_key: BlankIsUnset[SecretStr] = None
    secret_key: BlankIsUnset[SecretStr] = None
    base_url: BlankIsUnset[str] = None

    @property
    def enabled(self) -> bool:
        return self.public_key is not None and self.secret_key is not None


class RealtimeSettings(SettingsGroup):
    """LiveKit (live voice): the room URL and the key pair that signs room tokens. Any of the three blank = off."""

    model_config = SettingsConfigDict(env_prefix="LIVEKIT_")

    url: BlankIsUnset[str] = None
    api_key: BlankIsUnset[SecretStr] = None
    api_secret: BlankIsUnset[SecretStr] = None
    # The name the interviewer agent registers under; the token asks LiveKit to dispatch it into the room.
    agent_name: str = "cuewise-interviewer"
    # How long a token can be used to join. A call already connected continues past it.
    token_ttl_minutes: int = Field(default=10, gt=0)


class AiSettings(BaseModel):
    llm: LlmSettings = Field(default_factory=LlmSettings)
    embeddings: EmbeddingsSettings = Field(default_factory=EmbeddingsSettings)
    speech: SpeechSettings = Field(default_factory=SpeechSettings)
    realtime: RealtimeSettings = Field(default_factory=RealtimeSettings)
    prompts: PromptsSettings = Field(default_factory=PromptsSettings)
    langfuse: LangfuseSettings = Field(default_factory=LangfuseSettings)

    @classmethod
    def load(cls, env_file: str | Path | None = ".env") -> Self:
        """Build every group from the environment and `env_file` (`None`: the environment only, for tests)."""
        return cls(**load_subgroups(cls, env_file))


# Values come from env vars / .env at runtime; an invalid LLM environment stops the import, as the old Settings did.
ai_settings = AiSettings.load()

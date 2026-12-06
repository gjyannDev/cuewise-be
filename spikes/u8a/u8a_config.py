"""Spike-only settings, read from spikes/u8a/.env (never the app's .env, whose lifespan rejects unknown keys)."""

from pathlib import Path

from pydantic import SecretStr, ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict

_ENV_FILE = Path(__file__).parent / ".env"

# What the agent says when a turn fails, and when the answer completed the interview
FIXED_LINE = "Sorry, could you say that again?"
NO_INTERVIEW_LINE = "There is no interview in progress. Please start a new one, then talk to me again."
CLOSING_LINE = "That was the last question. Thank you, the interview is complete."


class U8aSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=_ENV_FILE, extra="ignore")

    livekit_url: str
    livekit_api_key: SecretStr
    livekit_api_secret: SecretStr
    deepgram_api_key: SecretStr
    u8a_test_user_email: str


def load_settings() -> U8aSettings:
    """Fail at start naming the missing variables, never their values (EC6)."""
    try:
        return U8aSettings()
    except ValidationError as exc:
        names = ", ".join(str(err["loc"][0]).upper() for err in exc.errors())
        raise SystemExit(f"U8a spike: missing or invalid in {_ENV_FILE}: {names}") from None

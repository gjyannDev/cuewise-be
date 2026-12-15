from pydantic import Field

from app.core.settings_base import SettingsGroup


class Settings(SettingsGroup):
    """App, database and auth settings. Every other group lives with its owner: the AI groups in `app/ai/ai_config.py`,
    the interview feedback settings in the interviews module."""

    database_url: str
    direct_url: str
    debug: bool = False
    # Labels every Langfuse trace (development / production ...), so environments stay apart in one project.
    app_env: str = "development"

    # No default: the app must not start with a guessable signing key.
    jwt_secret_key: str = Field(min_length=32)
    jwt_algorithm: str = "HS256"
    jwt_issuer: str = "cuewise-api"
    jwt_audience: str = "cuewise-client"
    access_token_expire_minutes: int = Field(default=60, gt=0)


settings = Settings.load()

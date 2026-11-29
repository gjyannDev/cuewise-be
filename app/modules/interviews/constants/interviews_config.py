from pydantic import Field
from pydantic_settings import SettingsConfigDict

from app.core.settings_base import SettingsGroup


class FeedbackSettings(SettingsGroup):
    """End-of-interview feedback: a score call, then a write call, under one budget (each call still obeys the
    per-call limits of the llm group). A `generating` row older than budget + margin is taken over by the next request
    (a crashed one left it behind)."""

    model_config = SettingsConfigDict(env_prefix="FEEDBACK_")

    total_budget_seconds: float = Field(default=60, gt=0)
    stale_margin_seconds: float = Field(default=30, ge=0)
    # The score reply of the largest interview is about 4,000 tokens; a reply cut off by the cap is invalid JSON.
    score_max_tokens: int = Field(default=6000, gt=0)
    write_max_tokens: int = Field(default=2000, gt=0)
    # Low, so the same interview scores (nearly) the same twice.
    score_temperature: float = Field(default=0.2, ge=0, le=2)


# Values come from env vars / .env at runtime; a bad value stops the import, as the old Settings did.
feedback_settings = FeedbackSettings.load()

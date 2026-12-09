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


class LiveAgentSettings(SettingsGroup):
    """The live interviewer agent (U8b2a). The silence and the owner wait are estimates, not measurements; U8c tunes
    the silence."""

    model_config = SettingsConfigDict(env_prefix="LIVE_AGENT_")

    # How long the candidate must stay silent before the gathered speech is submitted as one answer (decided range
    # 1.5 to 2.5 s). Our own timer, not LiveKit's endpointing, so it can be tested.
    answer_silence_seconds: float = Field(default=2.0, gt=0)
    # How long the agent waits for the owner to join the room before it leaves.
    owner_wait_seconds: float = Field(default=60, gt=0)
    # How long a leaving agent waits for a turn already submitted to be saved: the LLM total budget (30 s) + margin.
    turn_drain_seconds: float = Field(default=45, gt=0)
    # A transcript that arrives this soon after a question line started, with no sign of when its speech began, is
    # speech from before the line (a "yeah?" at the join), not an answer. Real answers come later than this.
    early_speech_seconds: float = Field(default=2.0, gt=0)
    # How long a new agent waits for a previous agent of the same room to finish leaving (a candidate who leaves and
    # rejoins within seconds meets it still shutting down) before it gives up and leaves itself.
    predecessor_wait_seconds: float = Field(default=20, gt=0)
    # Words STT must hear before the candidate's speech may interrupt the interviewer. LiveKit's default (0) pauses the
    # speech on about half a second of any sound, so room noise or the speakers' own echo stopped the question mid-line
    # (live run 2026-12-09). 1 means a real word is needed; 0 gives LiveKit's behavior back.
    interruption_min_words: int = Field(default=1, ge=0)


# Values come from env vars / .env at runtime; a bad value stops the import, as the old Settings did.
feedback_settings = FeedbackSettings.load()
live_agent_settings = LiveAgentSettings.load()

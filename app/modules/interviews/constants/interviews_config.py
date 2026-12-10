from typing import Self

from pydantic import Field, model_validator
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
    """The live interviewer agent (U8b2a). The owner wait is an estimate, not a measurement. U8c1: LiveKit's end-of-turn
    model decides when an answer ends; the two end-of-turn waits below bound how long it may wait."""

    model_config = SettingsConfigDict(env_prefix="LIVE_AGENT_")

    # An extra silence on top of LiveKit's end of turn, before the gathered speech is submitted as one answer. 0 (the
    # default) submits at once: the end-of-turn waits below already decide when the answer ends. Our own timer, so it
    # can be tested; raise it only if the end-of-turn model cuts answers short.
    answer_silence_seconds: float = Field(default=0, ge=0)
    # LiveKit's end-of-turn waits after the candidate stops speaking (fixed mode). The shortest applies when the sentence
    # sounds finished; the longest when it sounds unfinished, so it must cover a pause for thought mid-sentence (5 s).
    end_of_turn_min_delay_seconds: float = Field(default=0.3, gt=0)
    end_of_turn_max_delay_seconds: float = Field(default=6.0, gt=0)
    # How long the agent keeps listening after a wait phrase ("let me think") before it submits what was gathered.
    wait_hold_seconds: float = Field(default=15, gt=0)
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

    @model_validator(mode="after")
    def _shortest_wait_not_above_longest(self) -> Self:
        if self.end_of_turn_min_delay_seconds > self.end_of_turn_max_delay_seconds:
            raise ValueError("LIVE_AGENT_END_OF_TURN_MIN_DELAY_SECONDS must not exceed LIVE_AGENT_END_OF_TURN_MAX_DELAY_SECONDS")
        return self


# Values come from env vars / .env at runtime; a bad value stops the import, as the old Settings did.
feedback_settings = FeedbackSettings.load()
live_agent_settings = LiveAgentSettings.load()

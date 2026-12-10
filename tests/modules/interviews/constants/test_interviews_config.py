import os
from pathlib import Path

import pytest
from pydantic import ValidationError

from app.modules.interviews.constants.interviews_config import (
    FeedbackSettings,
    LiveAgentSettings,
)

_NAMES = (
    "FEEDBACK_TOTAL_BUDGET_SECONDS",
    "FEEDBACK_STALE_MARGIN_SECONDS",
    "FEEDBACK_SCORE_MAX_TOKENS",
    "FEEDBACK_WRITE_MAX_TOKENS",
    "FEEDBACK_SCORE_TEMPERATURE",
)


@pytest.fixture
def env(monkeypatch: pytest.MonkeyPatch) -> pytest.MonkeyPatch:
    for name in list(os.environ):
        if name.upper().startswith("FEEDBACK_"):
            monkeypatch.delenv(name)
    return monkeypatch


def test_the_five_feedback_settings_have_their_documented_defaults(env: pytest.MonkeyPatch) -> None:  # AC3
    feedback = FeedbackSettings.load(env_file=None)

    assert (
        feedback.total_budget_seconds,
        feedback.stale_margin_seconds,
        feedback.score_max_tokens,
        feedback.write_max_tokens,
        feedback.score_temperature,
    ) == (60, 30, 6000, 2000, 0.2)


def test_each_setting_reads_its_existing_variable_name(env: pytest.MonkeyPatch) -> None:
    for name, value in zip(_NAMES, ("61", "31", "6001", "2001", "0.7"), strict=True):
        env.setenv(name, value)

    feedback = FeedbackSettings.load(env_file=None)

    assert (
        feedback.total_budget_seconds,
        feedback.stale_margin_seconds,
        feedback.score_max_tokens,
        feedback.write_max_tokens,
        feedback.score_temperature,
    ) == (61, 31, 6001, 2001, 0.7)


def test_the_env_file_is_read_and_unrelated_keys_in_it_are_ignored(env: pytest.MonkeyPatch, tmp_path: Path) -> None:
    path = tmp_path / ".env"
    path.write_text("LLM_MAX_TOKENS=1\nFEEDBACK_SCORE_MAX_TOKENS=7000\n", encoding="utf-8")

    assert FeedbackSettings.load(env_file=path).score_max_tokens == 7000


@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("FEEDBACK_TOTAL_BUDGET_SECONDS", "0"),
        ("FEEDBACK_STALE_MARGIN_SECONDS", "-1"),
        ("FEEDBACK_SCORE_MAX_TOKENS", "0"),
        ("FEEDBACK_WRITE_MAX_TOKENS", "0"),
        ("FEEDBACK_SCORE_TEMPERATURE", "-0.1"),
        ("FEEDBACK_SCORE_TEMPERATURE", "2.1"),
    ],
)
def test_a_value_out_of_bounds_refuses_to_start(env: pytest.MonkeyPatch, name: str, value: str) -> None:
    env.setenv(name, value)

    with pytest.raises(ValidationError) as exc:
        FeedbackSettings.load(env_file=None)

    assert name.removeprefix("FEEDBACK_").lower() in str(exc.value)


@pytest.mark.parametrize(("name", "value"), [("FEEDBACK_STALE_MARGIN_SECONDS", "0"), ("FEEDBACK_SCORE_TEMPERATURE", "2")])
def test_the_bounds_themselves_are_allowed(env: pytest.MonkeyPatch, name: str, value: str) -> None:
    env.setenv(name, value)

    FeedbackSettings.load(env_file=None)


def test_the_live_agent_settings_have_their_documented_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    for name in list(os.environ):
        if name.upper().startswith("LIVE_AGENT_"):
            monkeypatch.delenv(name)

    live = LiveAgentSettings.load(env_file=None)

    assert (live.answer_silence_seconds, live.owner_wait_seconds, live.turn_drain_seconds) == (0, 60, 45)
    assert (live.early_speech_seconds, live.predecessor_wait_seconds) == (2.0, 20)
    assert live.interruption_min_words == 1
    assert (live.end_of_turn_min_delay_seconds, live.end_of_turn_max_delay_seconds, live.wait_hold_seconds) == (
        0.3,
        6.0,
        15,
    )


@pytest.mark.parametrize(
    "name",
    [
        "LIVE_AGENT_OWNER_WAIT_SECONDS",
        "LIVE_AGENT_TURN_DRAIN_SECONDS",
        "LIVE_AGENT_EARLY_SPEECH_SECONDS",
        "LIVE_AGENT_PREDECESSOR_WAIT_SECONDS",
        "LIVE_AGENT_END_OF_TURN_MIN_DELAY_SECONDS",
        "LIVE_AGENT_END_OF_TURN_MAX_DELAY_SECONDS",
        "LIVE_AGENT_WAIT_HOLD_SECONDS",
    ],
)
def test_a_live_agent_setting_must_be_above_zero(monkeypatch: pytest.MonkeyPatch, name: str) -> None:
    monkeypatch.setenv(name, "0")

    with pytest.raises(ValidationError):
        LiveAgentSettings.load(env_file=None)


def test_the_extra_answer_silence_may_be_zero_but_not_negative(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LIVE_AGENT_ANSWER_SILENCE_SECONDS", "0")
    assert LiveAgentSettings.load(env_file=None).answer_silence_seconds == 0

    monkeypatch.setenv("LIVE_AGENT_ANSWER_SILENCE_SECONDS", "-0.5")
    with pytest.raises(ValidationError):
        LiveAgentSettings.load(env_file=None)


def test_the_shortest_end_of_turn_wait_may_not_exceed_the_longest(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LIVE_AGENT_END_OF_TURN_MIN_DELAY_SECONDS", "7")
    monkeypatch.setenv("LIVE_AGENT_END_OF_TURN_MAX_DELAY_SECONDS", "6")

    with pytest.raises(ValidationError):
        LiveAgentSettings.load(env_file=None)


def test_the_interruption_word_count_may_be_zero_but_not_negative(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LIVE_AGENT_INTERRUPTION_MIN_WORDS", "0")
    assert LiveAgentSettings.load(env_file=None).interruption_min_words == 0

    monkeypatch.setenv("LIVE_AGENT_INTERRUPTION_MIN_WORDS", "-1")
    with pytest.raises(ValidationError):
        LiveAgentSettings.load(env_file=None)

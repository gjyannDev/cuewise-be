"""The live run summary (U8b2b Step 5). Seam: `summarize_live(events)` over parsed fixture lines, and `render`."""

import json
from typing import Any

from app.modules.interviews.tooling.reports.interviews_live_summary import (
    MIN_MEASURED_TURNS,
    STAGES,
    Stat,
    lines_since,
    main,
    render,
    summarize_live,
)
from app.modules.interviews.tooling.reports.interviews_log import parse_log

S1, S2 = "01a2582b-9eea-717f-a86d-73476867f39b", "01a2582b-9eea-717f-a86d-000000000002"


def log_line(event: str, *, request: str = "-", logger: str = "app.live_agent", **fields) -> str:
    return json.dumps(
        {"event": event, "logger": logger, "level": "info", "timestamp": "2026-12-09T08:00:00Z", "request_id": request}
        | fields
    )


def turn(session: str = S1, **overrides) -> str:
    """One answer turn with every stage field; each stage is 100 ms unless overridden."""
    fields: dict[str, Any] = {name: 100 for name, _ in STAGES} | {
        "kind": "answer", "outcome": "SpeakAfterSave", "interrupted": False, "completed": False,
        "outage": False, "ack_missing": False,
    }  # fmt: skip
    return log_line("live_turn_timing", session=session, **(fields | overrides))


def summary(*lines: str, **kwargs):
    return summarize_live(parse_log(lines), **kwargs)


def test_p50_and_p90_per_stage_are_nearest_rank_values_that_were_measured():  # AC12
    result = summary(*(turn(decide_ms=ms) for ms in (100, 200, 300, 400)))

    assert result.measured == 4 and result.records == 4
    assert result.stages["decide_ms"] == Stat(p50=200, p90=400, n=4)
    assert result.stages["write_ms"] == Stat(p50=100, p90=100, n=4)


def test_a_stage_some_turns_never_reached_is_counted_over_the_turns_that_have_it():  # AC12
    result = summary(turn(write_ms="-"), turn(write_ms=300), turn(write_ms=500))

    assert result.stages["write_ms"] == Stat(p50=300, p90=500, n=2)
    assert result.stages["decide_ms"].n == 3


def test_interrupted_repeat_outage_and_ack_missing_turns_are_left_out_and_counted_by_reason():  # EC21
    result = summary(
        turn(decide_ms=100),
        turn(decide_ms=300),
        turn(decide_ms=9000, kind="repeat", outcome="RepeatRequested"),
        turn(decide_ms=9000, outage=True),
        turn(decide_ms=9000, interrupted=True),
        turn(decide_ms=9000, ack_missing=True),
        turn(decide_ms=9000, kind="repeat", interrupted=True),  # one reason only: the first that applies
    )

    assert result.records == 7 and result.measured == 2
    assert result.left_out == {"repeat": 2, "outage": 1, "interrupted": 1, "ack missing": 1}
    assert result.stages["decide_ms"] == Stat(p50=100, p90=300, n=2)


def test_a_completed_turn_is_kept_and_marked():  # EC21
    result = summary(turn(), turn(completed=True, outcome="SpeakAfterSave"))

    assert result.measured == 2 and result.completed_kept == 1


def test_fewer_than_the_wanted_turns_is_shown_as_a_count_not_an_error():  # EC22
    result = summary(*(turn() for _ in range(MIN_MEASURED_TURNS - 1)))

    assert not result.enough
    assert f"{MIN_MEASURED_TURNS - 1} measured" in render(result)
    assert summary(*(turn() for _ in range(MIN_MEASURED_TURNS))).enough


def test_a_log_with_no_live_turns_summarizes_to_zero_and_renders():  # EC22
    result = summary(log_line("live_turn_submitted", chars=40))

    assert result.records == 0 and result.measured == 0 and result.stages == {} and result.usage is None
    assert "0 measured" in render(result)


def test_only_the_asked_session_is_summarized():
    result = summary(turn(S1, decide_ms=100), turn(S2, decide_ms=900), session=S2)

    assert result.records == 1 and result.stages["decide_ms"].p50 == 900


def test_usage_per_minute_counts_the_calls_own_llm_lines_and_nothing_else():  # AC14
    result = summary(
        log_line("live_call_usage", session=S1, call_seconds=120.0, stt_audio_seconds=100.0, stt_models="['deepgram/nova-3']",
                 tts_characters=600, tts_audio_seconds=40.0, tts_models="['deepgram/aura-2']"),
        log_line("llm_call", session=S1, logger="app.llm", model="gemini-x", prompt_tokens=600, completion_tokens=40),
        log_line("llm_call", session=S1, logger="app.llm", model="gemini-x", prompt_tokens=400, completion_tokens=20),
        # Not the call's: an API request (the start or the feedback) and a session that had no call.
        log_line("llm_call", session=S1, logger="app.llm", request="r-1", model="gemini-x", prompt_tokens=9000, completion_tokens=900),
        log_line("llm_call", session=S2, logger="app.llm", model="gemini-x", prompt_tokens=7000, completion_tokens=700),
    )  # fmt: skip

    usage = result.usage
    assert usage is not None and usage.calls == 1 and usage.call_minutes == 2.0
    assert usage.stt_audio_seconds_per_minute == 50.0
    assert usage.tts_characters_per_minute == 300.0 and usage.tts_audio_seconds_per_minute == 20.0
    assert usage.llm_prompt_tokens_per_minute == 500.0 and usage.llm_completion_tokens_per_minute == 30.0
    assert usage.stt_models == ("deepgram/nova-3",) and usage.tts_models == ("deepgram/aura-2",)
    assert usage.llm_models == ("gemini-x",)


def test_the_rendered_table_has_a_p50_p90_row_per_stage_and_no_text():  # AC12
    text = render(summary(*(turn() for _ in range(3))))

    for _, label in STAGES:
        assert label in text
    assert "p50" in text and "p90" in text


def test_since_keeps_only_the_stamped_lines_at_or_after_the_time():  # code-derived: --since
    early = log_line("live_turn_timing").replace("2026-12-09T08:00:00Z", "2026-12-09T07:59:59Z")
    late = log_line("live_turn_timing")

    kept = list(lines_since([early, late, "Traceback (most recent call last):", "2026-12-08 07:00:00 INFO [-] x: y"], "2026-12-09T08:00"))

    assert kept == [late]


def test_the_command_reads_the_log_files_and_prints_the_summary(tmp_path, capsys):  # code-derived: main
    log = tmp_path / "app.log"
    log.write_text("\n".join([turn(), turn(outage=True)]), encoding="utf-8")

    main([str(log)])

    printed = capsys.readouterr().out
    assert "2 turns logged, 1 measured, 1 left out (outage 1)" in printed

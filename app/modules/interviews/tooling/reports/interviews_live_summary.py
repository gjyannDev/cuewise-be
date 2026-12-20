"""Summary of a live interview run: p50 and p90 per stage of the voice turn, and the usage per conversation minute (U8b2b).

Reads the numbers-only lines the worker writes to `logs/app.log`: one `live_turn_timing` per turn and one
`live_call_usage` per call (which also holds U8c1's counts: `wait_phrases`, `repeat_restarts`, `turn_detector_timeouts`,
`turn_detector_fallbacks`, `discarded_speech`, and U8c2's `questions_spoken`, `questions_interrupted`),
plus the `llm_call` lines the worker's turns wrote (no request id: they ran in the worker,
not in an API request). Nothing read here holds what anyone said.

    uv run python -m app.modules.interviews.tooling.reports.interviews_live_summary logs/app.log --since 2026-12-09T08:00

The stage table is laid out like U8a's (`p50 / p90` per stage) so the two runs compare stage by stage.
"""

import argparse
import re
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import NamedTuple

from app.modules.interviews.tooling.reports.interviews_log import LogEvent, parse_log
from app.modules.interviews.utils.interviews_utils import percentile

_TIMESTAMP = re.compile(r'"timestamp":\s*"(?P<at>[^"]+)"')
MIN_MEASURED_TURNS = 10

# The timing record's stages, in the order a turn goes through them, with the label the table shows.
STAGES: tuple[tuple[str, str], ...] = (
    ("speech_end_to_stt_ms", "Speech end to STT final"),
    ("stt_to_submit_ms", "STT final to submitted (gathering silence)"),
    ("submit_to_ack_audio_ms", "Submitted to acknowledgement audio"),
    ("ack_tts_ttfb_ms", "  of which TTS first byte"),
    ("prepare_ms", "Prepare (unit, user, prepare_answer)"),
    ("decide_ms", "Decide"),
    ("write_ms", "Write"),
    ("save_ms", "Save"),
    ("mark_ms", "Drill: marking the answer"),
    ("next_ms", "Drill: writing the next question"),
    ("submit_to_question_audio_ms", "Submitted to question audio"),
    ("question_tts_ttfb_ms", "  of which TTS first byte"),
    ("speech_end_to_ack_audio_ms", "Speech end to acknowledgement audio"),
    ("speech_end_to_question_audio_ms", "Speech end to question audio"),
)


class Stat(NamedTuple):
    p50: int
    p90: int
    n: int


class TurnTakingCounts(NamedTuple):
    """Summed over the calls that logged `live_call_usage` (U8c1): wait phrases heard, question lines a repeat request
    restarted, times LiveKit's end-of-turn model timed out, times its cloud detector failed (and fell back), and speech
    discarded (over a question's first moments, or while a turn ran: an answer cut off by an early end of turn shows
    here). A call logged before a field existed adds 0.

    U8c2: `questions_spoken` is the question lines the agent spoke and `questions_interrupted` the ones the candidate cut
    short; a line cut short and then repeated is also in `repeat_restarts`."""

    calls: int
    wait_phrases: int
    repeat_restarts: int
    turn_detector_timeouts: int
    turn_detector_fallbacks: int = 0
    discarded_speech: int = 0
    questions_spoken: int = 0
    questions_interrupted: int = 0


@dataclass(frozen=True)
class LiveUsage:
    """What the measured calls used, per conversation minute (call seconds from the owner joining to the end)."""

    calls: int
    call_minutes: float
    stt_audio_seconds_per_minute: float
    tts_characters_per_minute: float
    tts_audio_seconds_per_minute: float
    llm_prompt_tokens_per_minute: float
    llm_completion_tokens_per_minute: float
    stt_models: tuple[str, ...] = ()
    tts_models: tuple[str, ...] = ()
    llm_models: tuple[str, ...] = ()


@dataclass(frozen=True)
class LiveSummary:
    records: int  # every `live_turn_timing` line read
    measured: int  # the turns the p50/p90 are over
    left_out: dict[str, int] = field(
        default_factory=dict
    )  # reason -> turns, each turn counted once
    completed_kept: int = 0  # measured turns that completed the interview (their question line is the closing)
    stages: dict[str, Stat] = field(default_factory=dict)
    usage: LiveUsage | None = None
    counts: TurnTakingCounts | None = None

    @property
    def enough(self) -> bool:
        return self.measured >= MIN_MEASURED_TURNS


def summarize_live(
    events: Iterable[LogEvent], *, session: str | None = None
) -> LiveSummary:
    """p50/p90 per stage over the turns that ran undisturbed. A turn that was a repeat, hit an outage, was talked over
    or had no acknowledgement is kept in the log but left out here and counted once, by the first reason that applies
    (a repeat has no acknowledgement and a different shape; an outage ends the call; the rest follow)."""
    mine = [e for e in events if session is None or e.fields.get("session") == session]
    timings = [e.fields for e in mine if e.event == "live_turn_timing"]
    measured: list[dict[str, str]] = []
    left_out: dict[str, int] = {}
    for fields in timings:
        if reason := _left_out_reason(fields):
            left_out[reason] = left_out.get(reason, 0) + 1
        else:
            measured.append(fields)
    stages = {}
    for name, _ in STAGES:
        values = sorted(v for f in measured if (v := _ms(f.get(name))) is not None)
        if values:
            stages[name] = Stat(
                percentile(values, 50), percentile(values, 90), len(values)
            )
    return LiveSummary(
        records=len(timings),
        measured=len(measured),
        left_out=left_out,
        completed_kept=sum(1 for f in measured if f.get("completed") == "true"),
        stages=stages,
        usage=_usage(mine),
        counts=_counts(mine),
    )


def _counts(events: list[LogEvent]) -> TurnTakingCounts | None:
    calls = [e.fields for e in events if e.event == "live_call_usage"]
    if not calls:
        return None

    def total(name: str) -> int:
        return sum(_ms(f.get(name)) or 0 for f in calls)

    return TurnTakingCounts(
        len(calls),
        total("wait_phrases"),
        total("repeat_restarts"),
        total("turn_detector_timeouts"),
        total("turn_detector_fallbacks"),
        total("discarded_speech"),
        total("questions_spoken"),
        total("questions_interrupted"),
    )


def _left_out_reason(fields: dict[str, str]) -> str | None:
    if fields.get("kind") == "repeat":
        return "repeat"
    if fields.get("kind") == "drill_choice":
        return "drill choice"
    for flag, reason in (
        ("outage", "outage"),
        ("interrupted", "interrupted"),
        ("ack_missing", "ack missing"),
    ):
        if fields.get(flag) == "true":
            return reason
    return None


def _ms(value: str | None) -> int | None:
    """A numeric field as a number; "-" (the stage did not happen) is None."""
    try:
        return round(float(value)) if value is not None else None
    except ValueError:
        return None


def _usage(events: list[LogEvent]) -> LiveUsage | None:
    """Usage per conversation minute over the calls that logged `live_call_usage`. LLM tokens count only the worker's own
    `llm_call` lines (no request id) of those calls' sessions: the interview's start and its feedback ran in API requests,
    not in the call."""
    calls = [e.fields for e in events if e.event == "live_call_usage"]
    minutes = sum(_ms(f.get("call_seconds")) or 0 for f in calls) / 60
    if not calls or minutes <= 0:
        return None
    sessions = {f.get("session") for f in calls}
    llm = [
        f
        for e in events
        if e.event == "llm_call"
        and e.request == "-"
        and (f := e.fields).get("session") in sessions
    ]

    def per_minute(fields: list[dict[str, str]], name: str) -> float:
        return round(sum(_ms(f.get(name)) or 0 for f in fields) / minutes, 1)

    return LiveUsage(
        calls=len(calls),
        call_minutes=round(minutes, 1),
        stt_audio_seconds_per_minute=per_minute(calls, "stt_audio_seconds"),
        tts_characters_per_minute=per_minute(calls, "tts_characters"),
        tts_audio_seconds_per_minute=per_minute(calls, "tts_audio_seconds"),
        llm_prompt_tokens_per_minute=per_minute(llm, "prompt_tokens"),
        llm_completion_tokens_per_minute=per_minute(llm, "completion_tokens"),
        stt_models=_models(calls, "stt_models"),
        tts_models=_models(calls, "tts_models"),
        llm_models=tuple(sorted({m for f in llm if (m := f.get("model", "-")) != "-"})),
    )


def _models(calls: list[dict[str, str]], name: str) -> tuple[str, ...]:
    """The log writes a list as its text, `['deepgram/nova-3']`; read the names back."""
    return tuple(
        sorted({m for f in calls for m in re.findall(r"'([^']+)'", f.get(name, ""))})
    )


def render(summary: LiveSummary) -> str:
    """Plain text, like U8a's summary: one `p50 / p90` row per stage, so the two runs compare stage by stage."""
    left = (
        ", ".join(f"{reason} {count}" for reason, count in summary.left_out.items())
        or "none"
    )
    lines = [
        (
            f"{summary.records} turns logged, {summary.measured} measured, "
            f"{sum(summary.left_out.values())} left out ({left}), {summary.completed_kept} completed turn(s) kept"
        )
    ]
    if not summary.enough:
        lines.append(
            f"Fewer than {MIN_MEASURED_TURNS} measured turns ({summary.measured}): "
            "run more interviews before these go in the learnings."
        )
    lines += ["", f"{'Stage (ms)':<46}{'p50 / p90':>14}{'n':>5}"]
    for name, label in STAGES:
        stat = summary.stages.get(name)
        lines.append(
            f"{label:<46}{f'{stat.p50} / {stat.p90}' if stat else 'n/a':>14}{stat.n if stat else 0:>5}"
        )
    if usage := summary.usage:
        stt, tts, llm = (
            ", ".join(models) or "-"
            for models in (usage.stt_models, usage.tts_models, usage.llm_models)
        )
        lines += [
            "",
            f"Usage per conversation minute ({usage.calls} call(s), {usage.call_minutes} min):",
            f"  STT audio     {usage.stt_audio_seconds_per_minute} s  ({stt})",
            (
                f"  TTS           {usage.tts_characters_per_minute} characters, "
                f"{usage.tts_audio_seconds_per_minute} s audio  ({tts})"
            ),
            (
                f"  LLM           {usage.llm_prompt_tokens_per_minute} prompt + "
                f"{usage.llm_completion_tokens_per_minute} completion tokens  ({llm})"
            ),
        ]
    if counts := summary.counts:
        share = (
            f"interrupted questions {counts.questions_interrupted} of {counts.questions_spoken} "
            f"({int(100 * counts.questions_interrupted / counts.questions_spoken + 0.5)}%)"
            if counts.questions_spoken
            else "interrupted questions n/a"
        )
        lines += [
            "",
            (
                f"Turn-taking over {counts.calls} call(s): wait phrases {counts.wait_phrases}, "
                f"repeat restarts {counts.repeat_restarts}, "
                f"end-of-turn model timeouts {counts.turn_detector_timeouts}, "
                f"cloud detector fallbacks {counts.turn_detector_fallbacks}, "
                f"discarded speech {counts.discarded_speech}"
            ),
            f"  {share}, over the calls that logged it (one repeated after being cut short is also in repeat restarts)",
        ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="p50/p90 per stage and usage per minute of the live interview runs."
    )
    parser.add_argument("logs", nargs="*", type=Path, default=[Path("logs/app.log")])
    parser.add_argument(
        "--since",
        help="only lines at or after this UTC time, as in the log (e.g. 2026-12-09T08:00)",
    )
    parser.add_argument("--session", help="only this interview's session id")
    args = parser.parse_args(argv)
    lines = [
        line
        for path in args.logs
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines()
    ]
    print(
        render(
            summarize_live(
                parse_log(lines_since(lines, args.since) if args.since else lines),
                session=args.session,
            )
        )
    )


def lines_since(lines: Iterable[str], since: str) -> Iterator[str]:
    """JSON log lines stamped at or after `since` (ISO text compares in time order). A line with no stamp, a traceback
    line or an old text-format line, is left out: those predate the live runs."""
    for line in lines:
        if (match := _TIMESTAMP.search(line)) and match["at"] >= since:
            yield line


if __name__ == "__main__":
    main()

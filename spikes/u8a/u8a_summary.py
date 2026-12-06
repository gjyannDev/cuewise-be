"""Per-stage p50/p90 of one or more run files, measured turns only (saved and not interrupted).

`uv run python -m spikes.u8a.u8a_summary spikes/u8a/runs/a-1.jsonl spikes/u8a/runs/b-1.jsonl`
"""

import json
import statistics
import sys
from pathlib import Path

TARGET_MS = 1500
MIN_TURNS = 20
_STAGES = (
    "stt_final_to_turn_ms",
    "llm_first_token_ms",
    "decide_ms",
    "first_delta_ms",
    "full_write_ms",
    "save_ms",
    "turn_to_saved_ms",
    "tts_first_byte_ms",
    "end_to_end_ms",
)


def _p50(values: list[float]) -> float:
    return statistics.median(values)


def _p90(values: list[float]) -> float:
    # Inclusive: linear interpolation between the sorted values, so it can be checked by hand.
    return statistics.quantiles(values, n=10, method="inclusive")[8] if len(values) > 1 else values[0]


def summarize(path: Path) -> str:
    records = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    failed = sum(r["outcome"] == "failed" for r in records)
    interrupted = sum(r["interrupted"] for r in records)
    measured = [r for r in records if r["outcome"] == "saved" and not r["interrupted"]]
    lines = [
        f"{path.stem}: {len(records)} records, {len(measured)} measured (saved, not interrupted), "
        f"{failed} failed, {interrupted} interrupted"
        + ("" if len(measured) >= MIN_TURNS else f"  [below {MIN_TURNS} measured turns]"),
        f"  {'stage':<22}{'n':>4}{'p50 ms':>9}{'p90 ms':>9}",
    ]
    for stage in _STAGES:
        values = [r[stage] for r in measured if r[stage] is not None]
        if values:
            lines.append(f"  {stage:<22}{len(values):>4}{_p50(values):>9.0f}{_p90(values):>9.0f}")
    end_to_end = [r["end_to_end_ms"] for r in measured if r["end_to_end_ms"] is not None]
    if end_to_end:
        verdict = "within" if _p50(end_to_end) <= TARGET_MS else "above"
        lines.append(f"  end-to-end p50 {_p50(end_to_end):.0f} ms is {verdict} the {TARGET_MS} ms target")
    else:
        lines.append("  no end-to-end figure yet")
    return "\n".join(lines)


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("usage: python -m spikes.u8a.u8a_summary <runs/file.jsonl> [...]")
    print("\n\n".join(summarize(Path(arg)) for arg in sys.argv[1:]))


if __name__ == "__main__":
    main()

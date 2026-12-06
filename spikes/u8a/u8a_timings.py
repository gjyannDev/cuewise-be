"""One numbers-only record per turn, appended as a JSON line to runs/<run>.jsonl (AC8: no field can hold text)."""

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Literal

_RUNS_DIR = Path(__file__).parent / "runs"


@dataclass
class TurnRecord:
    mode: Literal["a", "b"]
    outcome: Literal["saved", "failed"] = "saved"
    error_code: str | None = None
    failed_stage: str | None = None
    resets: int = 0
    interrupted: bool = False
    # FR5 stage times in ms; None where a stage does not apply to the mode or did not happen
    stt_final_to_turn_ms: float | None = None
    llm_first_token_ms: float | None = None
    decide_ms: float | None = None
    first_delta_ms: float | None = None
    full_write_ms: float | None = None
    save_ms: float | None = None
    turn_to_saved_ms: float | None = None
    tts_first_byte_ms: float | None = None
    end_to_end_ms: float | None = None


class TimingRecorder:
    def __init__(self, run_name: str) -> None:
        _RUNS_DIR.mkdir(exist_ok=True)
        self._path = _RUNS_DIR / f"{run_name}.jsonl"

    def write(self, record: TurnRecord) -> None:
        with self._path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(asdict(record)) + "\n")

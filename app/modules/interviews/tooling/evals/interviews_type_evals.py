"""AF1's type adherence eval: a blind sheet of the model's typed questions, and a scorer for the maintainer's labels.

There is no AI judge here. The write, stream and generation runs add each typed main question to a sheet under a neutral
id, in a seeded shuffled order, with the planned type left out. The maintainer writes the type each question really is
after `Type:`. The planned types, cases and repeats live in a separate key file, so labelling stays blind. Then:

    uv run python -m app.modules.interviews.tooling.evals.interviews_evals --task type_labels --sheet <labelled sheet>

reads the sheet and the key beside it (`<sheet>.key.json`) and reports adherence overall and per type. A question that
misses its type is accepted at runtime (EC9); this is where the miss rate is measured.
"""

import argparse
import json
import random
import re
from collections import Counter
from pathlib import Path
from typing import NamedTuple

from app.modules.interviews.constants.interviews_formats import QuestionType

OVERALL_MIN = 0.90
PER_TYPE_MIN = 0.80

_ROW = re.compile(r"^## (\S+)\s*$")
_LABEL = re.compile(r"^Type:(.*)$")

_HEADER = """# Question type sheet

After each `Type:`, write the type the question really is: story, hypothetical, opinion, concept or design.
Judge what the question asks, not what you expect it to be. Leave nothing blank.

- story: asks for one real past experience
- hypothetical: asks what the candidate would do in a described situation
- opinion: asks for a position and reasons on a debatable practice
- concept: asks how something works or when to use it
- design: asks how to design or approach part of a system or a technical problem
"""


class SheetEntry(NamedTuple):
    case: str
    repeat: int
    planned: QuestionType
    question: str


class TypeReport(NamedTuple):
    overall: float | None
    per_type: dict[QuestionType, float]
    labelled: int
    unlabelled: list[str]
    invalid: list[str]
    passed: bool


def build_sheet(entries: list[SheetEntry], seed: int) -> tuple[str, dict[str, dict[str, str | int]]]:
    """The blind sheet text and its key (row id -> planned type, case, repeat). Rows are shuffled by `seed`."""
    order = list(entries)
    random.Random(seed).shuffle(order)
    parts, key = [_HEADER], {}
    for number, entry in enumerate(order, start=1):
        row_id = f"q{number}"
        key[row_id] = {"type": entry.planned.value, "case": entry.case, "repeat": entry.repeat}
        parts.append(f"## {row_id}\nQuestion: {' '.join(entry.question.split())}\nType:\n")
    return "\n".join(parts), key


def write_sheet(entries: list[SheetEntry], path: Path, seed: int) -> Path:
    """Write the sheet and, beside it, its key; returns the key's path."""
    sheet, key = build_sheet(entries, seed)
    path.write_text(sheet, encoding="utf-8")
    key_path = path.with_suffix(".key.json")
    key_path.write_text(json.dumps(key, indent=2), encoding="utf-8")
    return key_path


def sheet_question(raw: str) -> str:
    """The question text of a reply: the blocking writer replies in JSON, the streamed one in plain text."""
    try:
        data = json.loads(raw)
    except ValueError:
        return raw
    return data["question"] if isinstance(data, dict) and isinstance(data.get("question"), str) else raw


# `--sheet` defaults to the ranking sheet's name; a run that has no sheet of its own then writes its type sheets here.
DEFAULT_SHEET = "blind_ranking.md"
TYPE_SHEET = "type_sheet.md"


def type_sheet_base(sheet: str) -> Path:
    """The base path of a run's type sheets: `--sheet` when it was given, else `type_sheet.md`."""
    return Path(TYPE_SHEET if sheet == DEFAULT_SHEET else sheet)


def write_run_sheet(entries: list[SheetEntry], base: Path, label: str, seed: int) -> Path | None:
    """One run's sheet, `<base stem>.<label><suffix>`, with its key beside it; None when the run had no typed question."""
    if not entries:
        return None
    path = base.with_name(f"{base.stem}.{label}{base.suffix}")
    write_sheet(entries, path, seed)
    return path


def _labels(sheet_text: str) -> dict[str, str]:
    labels, row = {}, None
    for line in sheet_text.splitlines():
        if heading := _ROW.match(line):
            row = heading.group(1)
        elif row is not None and (label := _LABEL.match(line)):
            labels[row] = label.group(1).strip().lower()
    return labels


def score_labels(sheet_text: str, key: dict[str, dict[str, str | int]]) -> TypeReport:
    """Adherence of the maintainer's labels to the planned types. A blank label is `unlabelled` and a label that is not
    one of the five types, or a row the key doesn't know, is `invalid`: neither counts as a match or a miss, and either
    one stops the run from passing, since the comparison can't be finished."""
    labels = _labels(sheet_text)
    valid = {t.value for t in QuestionType}
    unlabelled, invalid = [], [row for row in labels if row not in key]
    asked, matched = Counter(), Counter()
    for row, info in key.items():
        label = labels.get(row, "")
        if not label:
            unlabelled.append(row)
        elif label not in valid:
            invalid.append(row)
        else:
            asked[info["type"]] += 1
            matched[info["type"]] += label == info["type"]
    labelled = sum(asked.values())
    per_type = {QuestionType(t): matched[t] / n for t, n in asked.items()}
    overall = sum(matched.values()) / labelled if labelled else None
    passed = (
        overall is not None
        and not unlabelled
        and not invalid
        and overall >= OVERALL_MIN
        and all(score >= PER_TYPE_MIN for score in per_type.values())
    )
    return TypeReport(overall, per_type, labelled, unlabelled, invalid, passed)


def run_type_labels(args: argparse.Namespace) -> int:
    """`--task type_labels`: score a labelled sheet against its key. Exit 0 when it meets the floors, else 1."""
    sheet_path = Path(args.sheet)
    key_path = sheet_path.with_suffix(".key.json")
    if not (sheet_path.is_file() and key_path.is_file()):
        print(f"need the labelled sheet {sheet_path} and its key {key_path}")
        return 2
    report = score_labels(sheet_path.read_text(encoding="utf-8"), json.loads(key_path.read_text(encoding="utf-8")))
    overall = "-" if report.overall is None else f"{report.overall:.2f}"
    print(f"type adherence: {overall} over {report.labelled} labelled rows (need >= {OVERALL_MIN:.2f} overall)")
    for question_type, score in sorted(report.per_type.items()):
        flag = "" if score >= PER_TYPE_MIN else f"  < {PER_TYPE_MIN:.2f}"
        print(f"  {question_type.value:<13}{score:.2f}{flag}")
    if report.unlabelled:
        print(f"unlabelled: {len(report.unlabelled)} ({', '.join(report.unlabelled)})")
    if report.invalid:
        print(f"invalid: {len(report.invalid)} ({', '.join(report.invalid)})")
    print("PASS" if report.passed else "FAIL")
    return 0 if report.passed else 1

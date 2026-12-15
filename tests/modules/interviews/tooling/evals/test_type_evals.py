"""The type sheet and its scorer (AF1 step 6; AC10): a blind sheet the maintainer labels, a separate key, and the
adherence of the labels to the planned types, overall and per type."""

import json
from collections.abc import Collection

import pytest

from app.modules.interviews.constants.interviews_formats import QuestionType
from app.modules.interviews.tooling.evals.interviews_evals import main
from app.modules.interviews.tooling.evals.interviews_type_evals import (
    OVERALL_MIN,
    PER_TYPE_MIN,
    SheetEntry,
    build_sheet,
    score_labels,
    write_sheet,
)

S, H, O, C, D = (
    QuestionType.story,
    QuestionType.hypothetical,
    QuestionType.opinion,
    QuestionType.concept,
    QuestionType.design,
)


def entries(*planned: QuestionType) -> list[SheetEntry]:
    return [
        SheetEntry(f"case{i}", 1, t, f"Question number {i} about a payments service?")
        for i, t in enumerate(planned)
    ]


def labelled(sheet: str, labels: dict[str, str]) -> str:
    """The maintainer's pass over the sheet: fill each `Type:` line, keyed by the row id."""
    out, row = [], None
    for line in sheet.splitlines():
        if line.startswith("## "):
            row = line[3:].strip()
        out.append(
            f"Type: {labels[row]}"
            if line.startswith("Type:") and row in labels
            else line
        )
    return "\n".join(out)


def sheet_and_key(*planned: QuestionType):
    return build_sheet(entries(*planned), seed=8)


def label_all(
    sheet, key, wrong: Collection[int] = frozenset(), skip: Collection[int] = frozenset()
):
    """Label every row with its planned type, except `wrong` (the next type over) and `skip` (left blank)."""
    types = list(QuestionType)
    labels = {}
    for number, (row_id, info) in enumerate(sorted(key.items())):
        planned = QuestionType(info["type"])
        if number in skip:
            continue
        labels[row_id] = (
            types[(types.index(planned) + 1) % len(types)]
            if number in wrong
            else planned
        )
    return labelled(sheet, {k: str(v) for k, v in labels.items()})


def test_all_labels_matching_gives_full_adherence_and_passes():
    sheet, key = sheet_and_key(S, H, O, C, D, S, C)

    report = score_labels(label_all(sheet, key), key)

    assert report.overall == 1.0 and report.passed
    assert report.per_type == {t: 1.0 for t in {S, H, O, C, D}}
    assert report.unlabelled == [] and report.invalid == []


def test_one_mismatch_lowers_its_own_type_only():
    sheet, key = sheet_and_key(*([S] * 4 + [C] * 4))
    wrong = {
        next(
            n
            for n, (_, info) in enumerate(sorted(key.items()))
            if info["type"] == "story"
        )
    }

    report = score_labels(label_all(sheet, key, wrong=wrong), key)

    assert report.per_type[S] == 0.75 and report.per_type[C] == 1.0
    assert report.overall == pytest.approx(7 / 8)


def test_unlabelled_rows_are_counted_and_not_matched():
    sheet, key = sheet_and_key(S, H, O, C)

    report = score_labels(label_all(sheet, key, skip={0, 1}), key)

    assert len(report.unlabelled) == 2 and report.labelled == 2
    assert not report.passed  # the comparison can't be finished with rows left to label


def test_a_label_that_is_not_a_type_is_invalid_not_a_miss():
    sheet, key = sheet_and_key(S, C)
    [first, second] = sorted(key)

    report = score_labels(
        labelled(sheet, {first: "storyy", second: str(key[second]["type"])}), key
    )

    assert report.invalid == [first] and not report.passed


def test_a_type_under_its_floor_fails_while_overall_still_passes():
    sheet, key = sheet_and_key(*([S] * 30 + [O] * 10))
    opinion_rows = [
        n
        for n, (_, info) in enumerate(sorted(key.items()))
        if info["type"] == "opinion"
    ]

    report = score_labels(label_all(sheet, key, wrong=set(opinion_rows[:3])), key)

    assert report.overall is not None and report.overall >= OVERALL_MIN
    assert report.per_type[O] < PER_TYPE_MIN
    assert not report.passed


def test_labels_are_read_whatever_their_case_or_spacing():
    sheet, key = sheet_and_key(S, C)
    [first, second] = sorted(key)

    report = score_labels(
        labelled(
            sheet,
            {
                first: f"  {str(key[first]['type']).upper()} ",
                second: str(key[second]["type"]),
            },
        ),
        key,
    )

    assert report.overall == 1.0


def test_the_sheet_hides_the_planned_type_and_the_key_holds_it_apart():
    sheet, key = sheet_and_key(S, H, O, C, D, S)

    assert all(
        line == "Type:" for line in sheet.splitlines() if line.startswith("Type:")
    )
    assert "planned" not in sheet.lower() and "case" not in sheet.lower()
    assert sorted(key) == [f"q{n}" for n in range(1, 7)]
    assert json.loads(json.dumps(key)) == key  # the key is plain JSON


def test_the_row_order_follows_the_seed_not_the_plan_order():
    planned = [S, H, O, C, D, S, C, D]

    same = [build_sheet(entries(*planned), seed=3)[0] for _ in range(2)]
    other = build_sheet(entries(*planned), seed=4)[0]

    assert same[0] == same[1] and same[0] != other


@pytest.mark.parametrize(("wrong", "exit_code"), [(set(), 0), ({0, 1, 2, 3}, 1)])
def test_the_type_labels_task_reads_the_sheet_and_its_key_and_exits_by_the_verdict(
    tmp_path, capsys, wrong, exit_code
):
    path = tmp_path / "type_sheet.md"
    write_sheet(entries(*([S, C] * 10)), path, seed=8)
    key = json.loads(path.with_suffix(".key.json").read_text(encoding="utf-8"))
    path.write_text(
        label_all(path.read_text(encoding="utf-8"), key, wrong=wrong), encoding="utf-8"
    )

    assert main(["--task", "type_labels", "--sheet", str(path)]) == exit_code
    assert ("PASS" if exit_code == 0 else "FAIL") in capsys.readouterr().out


def test_the_type_labels_task_needs_the_key_beside_the_sheet(tmp_path, capsys):
    sheet = tmp_path / "type_sheet.md"
    sheet.write_text("## q1\nType: story\n", encoding="utf-8")

    assert main(["--task", "type_labels", "--sheet", str(sheet)]) == 2
    assert "key" in capsys.readouterr().out

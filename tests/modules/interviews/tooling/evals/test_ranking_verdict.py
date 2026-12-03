"""The blind ranking's verdict (U5a, seam S3): the notes arm (C) wins only when it is ranked first in strictly more
setups than the no-notes arm (A); a tie or a loss is "not shown"; fewer than 8 ranked setups gives no verdict."""

import json

import pytest

from app.ai.tracing.tracing_tracer import Tracer
from app.modules.interviews.tooling.evals.interviews_rag_evals import (
    RankingReport,
    ranking_verdict,
    run_ranking,
)


def report(first, graded=8):
    return RankingReport(first, graded, {}, {}, {})


def test_the_notes_arm_wins_with_strictly_more_first_places_than_no_notes():
    verdict = ranking_verdict(report({"A": 3, "B": 0, "C": 5}))

    assert verdict.outcome == "shown"
    assert "5" in verdict.message and "3" in verdict.message


@pytest.mark.parametrize("first", [{"A": 4, "B": 0, "C": 4}, {"A": 5, "B": 0, "C": 3}])
def test_a_tie_or_a_loss_is_not_shown(first):
    assert ranking_verdict(report(first)).outcome == "not shown"


def test_fewer_than_eight_ranked_setups_gives_no_verdict():
    verdict = ranking_verdict(report({"A": 1, "B": 0, "C": 6}, graded=7))

    assert verdict.outcome == "no verdict"
    assert "at least 8" in verdict.message


@pytest.mark.parametrize("first", [{"A": 4, "B": 4}, {"B": 4, "C": 4}])
def test_without_both_a_and_c_on_the_sheet_there_is_no_verdict(first):
    assert ranking_verdict(report(first)).outcome == "no verdict"


def test_run_ranking_prints_the_verdict_and_each_setups_order(tmp_path, capsys):
    key = {f"s{i}": {"X": "A", "Y": "B", "Z": "C"} for i in range(8)}
    sheet = tmp_path / "blind.md"
    sheet.with_suffix(".key.json").write_text(json.dumps(key), encoding="utf-8")
    sheet.write_text(
        "".join(f"## Setup s{i}\nRanking: Z > X > Y\n" for i in range(8)),
        encoding="utf-8",
    )

    assert run_ranking(sheet, tracer=Tracer(None)) == 0

    out = capsys.readouterr().out
    assert "shown" in out and "not shown" not in out
    assert "s0: C > A > B" in out

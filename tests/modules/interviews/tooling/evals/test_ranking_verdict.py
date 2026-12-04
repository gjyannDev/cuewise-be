"""The blind ranking's verdict (U5a, seam S3): the notes arm (C) wins only when it is ranked first in strictly more
setups than the no-notes arm (A); a tie or a loss is "not shown"; fewer than 8 ranked setups gives no verdict."""

import json

import pytest

from app.ai.tracing.tracing_tracer import Tracer
from app.modules.interviews.tooling.evals.interviews_rag_evals import (
    GroupVariety,
    RankingReport,
    group_verdicts,
    ranking_verdict,
    run_ranking,
    variety_summary,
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


# --- U5n Step 6: a verdict per input case, with topic variety (AC2, AC5, EC2, EC3, EC7, EC13, EC14) ---


def comps(*repeats: str) -> list[list[str]]:
    """One setup's per-repeat competencies, written "ab" for ["a", "b"]."""
    return [list(r) for r in repeats]


def test_variety_is_the_group_mean_of_distinct_competencies_and_a_margin_is_its_repeat_spread():
    groups = {"s1": "neither", "s2": "neither", "j1": "jd"}
    competencies = {
        "A": {"s1": comps("ab", "a"), "s2": comps("a", "a"), "j1": comps("a", "a")},
        "P": {"s1": comps("abc", "d"), "s2": comps("ab", "a"), "j1": comps("a", "b")},
    }

    summary = variety_summary(groups, competencies)

    # s1: A has {a, b} = 2 across both repeats, P {a, b, c, d} = 4; s2: A 1, P 2. A's repeats differ by 1 on s1, 0 on s2.
    assert summary["neither"] == GroupVariety({"A": 1.5, "P": 3.0}, 0.5)
    assert summary["jd"] == GroupVariety({"A": 1.0, "P": 2.0}, 0.0)


def test_with_one_repeat_there_is_no_noise_margin():
    summary = variety_summary({"s1": "resume"}, {"A": {"s1": comps("ab")}, "P": {"s1": comps("abc")}})

    assert summary["resume"].margin is None


def ids(group: str, n: int) -> dict[str, str]:
    return {f"{group}{i}": group for i in range(n)}


def firsts(group: str, a: int, notes: int, arm: str = "P") -> dict[str, str]:
    """`a` setups of the group with A first, then `notes` with the notes arm first."""
    return {f"{group}{i}": "A" if i < a else arm for i in range(a + notes)}


FLAT = {group: GroupVariety({"A": 3.0, "P": 3.0}, 0.5) for group in ("jd", "jd_resume", "resume", "neither")}


@pytest.mark.parametrize(
    ("a", "notes", "outcome"),
    [(2, 5, "shown"), (4, 4, "not shown"), (5, 3, "not shown")],  # EC2: a tie is not shown
)
def test_with_a_job_description_the_notes_arm_must_be_first_in_strictly_more_setups(a, notes, outcome):
    verdicts = group_verdicts(firsts("jd", a, notes), ids("jd", 8), FLAT, arm="P")

    assert verdicts["jd"].outcome == outcome
    assert f"P first in {notes}" in verdicts["jd"].message and f"A first in {a}" in verdicts["jd"].message


@pytest.mark.parametrize(("group", "minimum"), [("jd", 6), ("resume", 3), ("neither", 3), ("jd_resume", 2)])
def test_too_few_ranked_setups_in_a_group_gives_no_verdict(group, minimum):  # EC7, EC14
    ranked = firsts(group, 0, minimum - 1)

    verdict = group_verdicts(ranked, ids(group, 8), FLAT, arm="P")[group]

    assert verdict.outcome == "no verdict" and f"at least {minimum}" in verdict.message


@pytest.mark.parametrize("group", ["resume", "neither"])
@pytest.mark.parametrize(
    ("a", "notes", "variety", "outcome"),
    [
        (3, 1, GroupVariety({"A": 3.0, "P": 3.2}, 0.5), "notes off"),  # A wins and the notes add no variety
        (3, 1, GroupVariety({"A": 3.0, "P": 3.6}, 0.5), "notes stay"),  # A wins but the notes add variety
        (2, 2, GroupVariety({"A": 3.0, "P": 2.0}, 0.5), "notes stay"),  # a tie keeps the notes
        (1, 3, GroupVariety({"A": 3.0, "P": 2.0}, 0.5), "notes stay"),
    ],
)
def test_resume_only_and_neither_keep_the_notes_unless_a_wins_and_they_add_no_variety(group, a, notes, variety, outcome):
    verdict = group_verdicts(firsts(group, a, notes), ids(group, 5), FLAT | {group: variety}, arm="P")[group]

    assert verdict.outcome == outcome
    assert "variety" in verdict.message and "margin" in verdict.message


def test_the_variety_rule_needs_a_margin_when_a_wins():
    no_margin = GroupVariety({"A": 3.0, "P": 3.0}, None)

    verdict = group_verdicts(firsts("resume", 3, 0), ids("resume", 3), FLAT | {"resume": no_margin}, arm="P")["resume"]

    assert verdict.outcome == "no verdict" and "2 repeats" in verdict.message


@pytest.mark.parametrize(
    ("jd", "both", "outcome", "applies"),
    [
        ((2, 6), (1, 2), "check passes", "P"),  # with a JD the notes win; they are first at least as often with both
        ((2, 6), (2, 1), "check fails", None),  # EC13: the with-JD decision does not reach both; keep 4 + 2
        ((6, 2), (1, 2), "check fails", None),  # with a JD no notes is decided; with both the notes win
        ((6, 2), (2, 1), "check passes", "A"),
    ],
)
def test_the_both_group_only_checks_the_with_jd_decision(jd, both, outcome, applies):
    ranked = firsts("jd", *jd) | firsts("jd_resume", *both)

    verdict = group_verdicts(ranked, ids("jd", 8) | ids("jd_resume", 3), FLAT, arm="P")["jd_resume"]

    assert verdict.outcome == outcome
    if applies is None:
        assert "today's 4 + 2" in verdict.message
    else:
        assert f"arm {applies}" in verdict.message


def test_the_both_group_has_no_check_without_a_with_jd_verdict():
    ranked = firsts("jd", 1, 2) | firsts("jd_resume", 1, 2)

    verdict = group_verdicts(ranked, ids("jd", 8) | ids("jd_resume", 3), FLAT, arm="P")["jd_resume"]

    assert verdict.outcome == "no verdict"


def test_each_group_is_judged_on_its_own_setups():  # EC3: a win with a JD, a loss without one
    ranked = firsts("jd", 1, 6) | firsts("neither", 4, 1)
    groups = ids("jd", 7) | ids("neither", 5)
    no_variety = GroupVariety({"A": 3.0, "P": 3.0}, 0.5)

    verdicts = group_verdicts(ranked, groups, FLAT | {"neither": no_variety}, arm="P")

    assert (verdicts["jd"].outcome, verdicts["neither"].outcome) == ("shown", "notes off")


def u5n_sheet(tmp_path, ranked: dict[str, str], groups: dict[str, str], arm: str = "P"):
    """A filled-in two-arm sheet, its key and its groups sidecar; `ranked` maps a setup to the arm ranked first."""
    key = {setup: {"X": "A", "Y": arm} for setup in ranked}
    sheet = tmp_path / "blind.md"
    sheet.with_suffix(".key.json").write_text(json.dumps(key), encoding="utf-8")
    sheet.write_text(
        "".join(f"## Setup {s}\nRanking: {'X > Y' if first == 'A' else 'Y > X'}\n" for s, first in ranked.items()),
        encoding="utf-8",
    )
    competencies = {a: {s: comps("ab", "a") for s in groups} for a in ("A", arm)}
    sheet.with_suffix(".groups.json").write_text(
        json.dumps({"groups": groups, "competencies": competencies}), encoding="utf-8"
    )
    return sheet


def test_run_ranking_prints_a_verdict_per_group_after_the_overall_count(tmp_path, capsys):  # AC2
    ranked = firsts("jd", 2, 5) | firsts("neither", 1, 2) | firsts("resume", 3, 0)
    sheet = u5n_sheet(tmp_path, ranked, ids("jd", 7) | ids("neither", 3) | ids("resume", 3))

    assert run_ranking(sheet, tracer=Tracer(None)) == 0

    out = capsys.readouterr().out
    assert "arm P ranked first: 7" in out and "arm A ranked first: 6" in out
    assert "jd: shown" in out and "neither: notes stay" in out and "resume: notes off" in out
    assert "jd_resume: no verdict" in out
    assert "arms A and C must both be on the sheet" not in out  # the U5a verdict line is for A/B/C sheets


def test_a_group_verdict_needs_a_two_arm_sheet(tmp_path, capsys):
    key = {f"jd{i}": {"X": "A", "Y": "P", "Z": "F"} for i in range(6)}
    sheet = tmp_path / "blind.md"
    sheet.with_suffix(".key.json").write_text(json.dumps(key), encoding="utf-8")
    sheet.write_text("".join(f"## Setup jd{i}\nRanking: X > Y > Z\n" for i in range(6)), encoding="utf-8")
    sheet.with_suffix(".groups.json").write_text(
        json.dumps({"groups": ids("jd", 6), "competencies": {}}), encoding="utf-8"
    )

    assert run_ranking(sheet, tracer=Tracer(None)) == 0

    assert "A and one other arm" in capsys.readouterr().out

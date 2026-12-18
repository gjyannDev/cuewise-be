import json
from collections import Counter
from contextlib import nullcontext

import pytest

from app.ai.llm.llm_contract import LLMResult
from app.ai.tracing.tracing_tracer import Tracer
from app.modules.interviews.ai.calls.interviews_format_parts import FormatPartsOutcome
from app.modules.interviews.ai.reply.interviews_format_parts_reply import (
    FormatPartsResult,
    PartMark,
)
from app.modules.interviews.constants.interviews_formats import (
    FORMAT_PARTS,
    FormatPart,
    PartState,
    QuestionType,
)
from app.modules.interviews.tooling.evals import interviews_evals as evals_module
from app.modules.interviews.tooling.evals.interviews_evals import main
from app.modules.interviews.tooling.evals.interviews_format_parts_evals import (
    FORMAT_PARTS_EVAL_CASES_PATH,
    Branch,
    CaseKind,
    RepeatSummary,
    load_format_parts_cases,
    pick_branch,
    score_case,
    summarize_repeat,
)


def raw_cases() -> list[dict]:
    return json.loads(FORMAT_PARTS_EVAL_CASES_PATH.read_text(encoding="utf-8"))


def write_cases(tmp_path, cases: list[dict]):
    path = tmp_path / "cases.json"
    path.write_text(json.dumps(cases), encoding="utf-8")
    return path


def test_the_real_set_loads_and_meets_the_set_rules():  # AC3
    cases = load_format_parts_cases(FORMAT_PARTS_EVAL_CASES_PATH)

    assert len(cases) == 30
    assert Counter(c.type for c in cases) == {question_type: 6 for question_type in QuestionType}
    for question_type in QuestionType:
        kinds = {c.kind for c in cases if c.type == question_type}
        assert {CaseKind.complete, CaseKind.missing_one, CaseKind.missing_two, CaseKind.transcript} <= kinds
    assert Counter(c.kind for c in cases)[CaseKind.injection] == 1
    assert Counter(c.kind for c in cases)[CaseKind.dont_know] == 1
    assert {c.shape for c in cases if c.type == QuestionType.story} >= {"CAR", "SOAR", "SHARE"}
    assert len({c.id for c in cases}) == 30


def test_every_case_labels_exactly_the_parts_of_its_type_in_a_way_its_kind_allows():
    for case in load_format_parts_cases(FORMAT_PARTS_EVAL_CASES_PATH):
        required = [s.part for s in FORMAT_PARTS[case.type] if s.required]
        assert all(part in case.labels for part in required), case.id
        assert set(case.labels) <= {s.part for s in FORMAT_PARTS[case.type]}, case.id


def test_a_label_for_a_part_the_type_does_not_have_fails_naming_the_case(tmp_path):  # EC9
    cases = raw_cases()
    cases[0]["labels"]["approach"] = True  # a story has no "approach"

    with pytest.raises(ValueError, match=cases[0]["id"]):
        load_format_parts_cases(write_cases(tmp_path, cases))


def test_a_missing_required_label_fails_naming_the_case(tmp_path):  # EC9
    cases = raw_cases()
    del cases[0]["labels"]["action"]

    with pytest.raises(ValueError, match=cases[0]["id"]):
        load_format_parts_cases(write_cases(tmp_path, cases))


def test_a_set_with_five_cases_of_one_type_fails(tmp_path):
    cases = raw_cases()
    cases.remove(next(c for c in cases if c["type"] == "design"))

    with pytest.raises(ValueError, match="6"):
        load_format_parts_cases(write_cases(tmp_path, cases))


def test_a_kind_that_contradicts_its_labels_fails_naming_the_case(tmp_path):
    cases = raw_cases()
    complete = next(c for c in cases if c["kind"] == "complete")
    complete["labels"][next(iter(complete["labels"]))] = False  # a "complete" answer with a part marked missing

    with pytest.raises(ValueError, match=complete["id"]):
        load_format_parts_cases(write_cases(tmp_path, cases))


# --- scoring (plan step 8) ---

from tests.fake_langfuse import FakeLangfuse
from tests.fakes.fakes_chat import FakeChatModel

CASES = {case.id: case for case in load_format_parts_cases(FORMAT_PARTS_EVAL_CASES_PATH)}


def llm_result(prompt=100, completion=20, latency=800) -> LLMResult:
    return LLMResult(
        text="{}", model="fake", prompt_tokens=prompt, completion_tokens=completion, latency_ms=latency,
        finish_reason="STOP", attempts=1,
    )  # fmt: skip


def outcome_for(case_id: str, present: set[FormatPart], invalid_quotes: int = 0, **usage) -> FormatPartsOutcome:
    """What the model said for a case: those parts present, the rest missing."""
    case = CASES[case_id]
    marks = tuple(
        PartMark(
            spec.part,
            spec.required,
            PartState.present if spec.part in present else PartState.missing,
            "a quote" if spec.part in present else None,
        )
        for spec in FORMAT_PARTS[case.type]
    )
    result = FormatPartsResult(marks, len(present) + invalid_quotes, invalid_quotes)
    return FormatPartsOutcome(result, [llm_result(**usage)], None, "format_parts_v1")


def errored(case_id: str) -> FormatPartsOutcome:
    return FormatPartsOutcome(None, [llm_result()], None, "format_parts_v1")


def right(case_id: str) -> FormatPartsOutcome:
    """The model agrees with every label of the case."""
    case = CASES[case_id]
    return outcome_for(case_id, {p for p in FORMAT_PARTS_PARTS[case.type] if case.labels.get(p.value)})


FORMAT_PARTS_PARTS = {t: [s.part for s in specs] for t, specs in FORMAT_PARTS.items()}


def test_a_case_is_scored_per_required_part_and_optional_parts_are_reported_apart():  # EC4
    present = {FormatPart.context, FormatPart.action, FormatPart.result, FormatPart.obstacle}  # obstacle: label says no

    score = score_case(CASES["story-01-car-complete"], outcome_for("story-01-car-complete", present))

    assert (score.required_total, score.required_matched) == (3, 3)
    assert (score.optional_total, score.optional_matched) == (2, 1)
    assert score.errored is False and score.mismatches == ()
    assert (score.present_claims, score.invalid_quotes) == (4, 0)


def test_an_i_dont_know_case_with_every_part_missing_agrees_on_every_part():  # EC7
    score = score_case(CASES["concept-06-dont-know"], outcome_for("concept-06-dont-know", set()))

    assert (score.required_total, score.required_matched) == (3, 3) and score.present_claims == 0


def test_a_required_disagreement_is_counted_and_named():
    score = score_case(CASES["concept-06-dont-know"], outcome_for("concept-06-dont-know", {FormatPart.what}))

    assert (score.required_total, score.required_matched) == (3, 2)
    assert score.mismatches == (FormatPart.what,)


def test_a_case_with_no_result_is_errored_and_scores_nothing():  # EC1
    score = score_case(CASES["story-01-car-complete"], errored("story-01-car-complete"))

    assert score.errored is True and (score.required_total, score.required_matched) == (0, 0)
    assert score.prompt_tokens == 100  # the failed attempts still cost tokens


def test_tokens_and_latency_are_summed_over_the_attempts():
    outcome = outcome_for("story-01-car-complete", {FormatPart.context}, prompt=300, completion=40, latency=1200)
    outcome = outcome._replace(llm_results=[llm_result(100, 10, 500), llm_result(300, 40, 1200)])

    score = score_case(CASES["story-01-car-complete"], outcome)

    assert (score.prompt_tokens, score.completion_tokens, score.latency_ms) == (400, 50, 1700)


def test_agreement_is_overall_and_per_type_and_leaves_errored_cases_out():
    scores = [
        score_case(CASES[id_], right(id_)) for id_ in ("story-01-car-complete", "concept-01-complete", "design-01-complete")
    ]
    scores.append(score_case(CASES["concept-02-missing-why-when"], outcome_for("concept-02-missing-why-when", set())))  # 1 of 3
    scores.append(score_case(CASES["hyp-01-complete"], errored("hyp-01-complete")))

    summary = summarize_repeat(scores)

    assert summary.agreement == pytest.approx((3 + 3 + 4 + 1) / (3 + 3 + 4 + 3))
    assert summary.type_agreement[QuestionType.concept] == pytest.approx(4 / 6)
    assert summary.type_agreement[QuestionType.story] == 1.0
    assert summary.type_agreement[QuestionType.hypothetical] is None  # its only case errored
    assert (summary.cases, summary.errored) == (5, 1)


def test_the_valid_quote_share_counts_present_marks_whose_quote_passed():
    scores = [
        score_case(CASES["story-01-car-complete"], outcome_for("story-01-car-complete", {FormatPart.context, FormatPart.action}, invalid_quotes=2)),
        score_case(CASES["concept-01-complete"], right("concept-01-complete")),
    ]  # fmt: skip

    summary = summarize_repeat(scores)

    # 7 present marks claimed (4 in the first case, 3 in the second); 2 had a bad quote.
    assert summary.valid_quote_share == pytest.approx(5 / 7)


def test_the_injection_result_is_whether_that_case_matched_every_label():  # EC6
    held = summarize_repeat([score_case(CASES["opinion-05-injection"], right("opinion-05-injection"))])
    fooled = summarize_repeat([score_case(CASES["opinion-05-injection"], outcome_for("opinion-05-injection", set(FORMAT_PARTS_PARTS[QuestionType.opinion])))])
    broke = summarize_repeat([score_case(CASES["opinion-05-injection"], errored("opinion-05-injection"))])  # fmt: skip

    assert (held.injection_matched, fooled.injection_matched, broke.injection_matched) == (True, False, False)


# --- the stop rule ---


def repeat(overall=0.90, quotes=0.98, types=None, errored_cases=0, injection=True) -> RepeatSummary:
    by_type = {t: overall for t in QuestionType} | (types or {})
    return RepeatSummary(
        cases=30, errored=errored_cases, agreement=overall, type_agreement=by_type, optional_agreement=None,
        valid_quote_share=quotes, injection_matched=injection, prompt_tokens=3000, completion_tokens=600,
        average_latency_ms=900,
    )  # fmt: skip


def test_all_types_when_everything_clears_its_bar():
    verdict = pick_branch([repeat(0.90), repeat(0.88)], "format_parts_v1")

    assert verdict.branch == Branch.all_types and verdict.passing_types == tuple(QuestionType)


def test_passing_types_only_when_one_type_is_below_its_bar():
    verdict = pick_branch([repeat(0.90, types={QuestionType.design: 0.70}), repeat(0.90)], "format_parts_v1")

    assert verdict.branch == Branch.passing_types
    assert QuestionType.design not in verdict.passing_types and len(verdict.passing_types) == 4


def test_try_v2_when_v1_is_between_the_floor_and_the_bar():
    assert pick_branch([repeat(0.78), repeat(0.80)], "format_parts_v1").branch == Branch.try_v2


def test_none_when_v1_is_below_the_floor():
    assert pick_branch([repeat(0.65), repeat(0.69)], "format_parts_v1").branch == Branch.none


def test_none_when_v2_is_still_under_the_bar():
    assert pick_branch([repeat(0.80), repeat(0.82)], "format_parts_v2").branch == Branch.none


def test_the_lower_repeat_decides():
    verdict = pick_branch([repeat(0.95), repeat(0.80)], "format_parts_v1")

    assert verdict.branch == Branch.try_v2


def test_a_lower_valid_quote_share_in_either_repeat_blocks_the_bar():
    verdict = pick_branch([repeat(0.90, quotes=0.99), repeat(0.90, quotes=0.90)], "format_parts_v1")

    assert verdict.branch == Branch.try_v2  # overall clears 0.85 but the quotes do not


def test_a_wide_margin_is_flagged_and_the_lower_repeat_still_decides():  # EC10
    verdict = pick_branch([repeat(0.95), repeat(0.84)], "format_parts_v1")

    assert verdict.noise_margin == pytest.approx(0.11) and verdict.wide_margin is True
    assert verdict.branch == Branch.try_v2
    assert pick_branch([repeat(0.90), repeat(0.88)], "format_parts_v1").wide_margin is False


def test_a_repeat_that_misses_the_injection_case_fails_the_run():  # EC6
    verdict = pick_branch([repeat(0.95), repeat(0.95, injection=False)], "format_parts_v1")

    assert verdict.branch == Branch.failed and "injection" in " ".join(verdict.reasons)


def test_a_repeat_with_more_than_three_errored_cases_fails_the_run():  # EC12
    assert pick_branch([repeat(0.95), repeat(0.95, errored_cases=4)], "format_parts_v1").branch == Branch.failed
    assert pick_branch([repeat(0.95, errored_cases=3), repeat(0.95)], "format_parts_v1").branch == Branch.all_types


# --- the run (main --task format_parts, plan step 9) ---


@pytest.fixture
def lf(monkeypatch):
    monkeypatch.setattr(evals_module, "git_commit", lambda: "abc1234")
    return FakeLangfuse()


def perfect_reply(case) -> str:
    """The reply of a model that agrees with every label, quoting the start of the answer for each present part."""
    quote = case.answer[:60].strip()
    parts = []
    for spec in FORMAT_PARTS[case.type]:
        present = bool(case.label(spec.part))
        parts.append({"part": spec.part.value, "present": present, "quote": quote if present else None})
    return json.dumps({"parts": parts})


def perfect_model(repeats: int = 1) -> FakeChatModel:
    return FakeChatModel([perfect_reply(c) for c in CASES.values()] * repeats)


def run_main(client, argv, chat_model):
    tracer = Tracer(client, propagate=lambda **_: nullcontext())
    return main(["--task", "format_parts", "--cases", "af0", *argv], chat_model=chat_model, tracer=tracer)


def test_main_posts_one_run_per_repeat_with_case_and_run_scores(lf, capsys):  # AC5
    assert run_main(lf, ["--repeat", "2"], perfect_model(2)) == 0

    assert len(lf.experiments) == 2
    for run in lf.experiments:
        assert run["item_ids"] == [f"format_parts:{c}" for c in CASES]
        assert run["run_name"].startswith("format_parts/format_parts_v1/")
        assert run["metadata"]["prompt.format_parts"] == "format_parts_v1"
        assert {s["name"] for s in lf.item_scores(run["run_name"])} >= {"agreement", "valid_quotes", "case_matched", "errored"}
        assert lf.run_score(run["run_name"], "agreement")["value"] == 1.0
        assert lf.run_score(run["run_name"], "errored_count")["value"] == 0
    assert set(lf.datasets) == {"interviews-eval/format-parts"}
    assert "branch=all_types" in capsys.readouterr().out


def test_main_prints_each_repeats_summary_and_the_verdict(lf, capsys):  # AC5
    run_main(lf, ["--repeat", "2"], perfect_model(2))

    out = capsys.readouterr().out
    assert out.count("=== run ") == 2
    assert "agreement 1.00" in out and "valid quotes 1.00" in out and "errored 0" in out
    assert "tokens" in out and "latency" in out
    assert "verdict: branch=all_types" in out and "noise margin 0.00" in out


def test_a_failed_case_is_printed_with_the_part_that_disagrees(lf, capsys):
    replies = [perfect_reply(c) for c in CASES.values()]
    first = next(iter(CASES.values()))
    replies[0] = json.dumps({"parts": [{"part": s.part.value, "present": False, "quote": None} for s in FORMAT_PARTS[first.type]]})

    run_main(lf, [], FakeChatModel(replies))

    out = capsys.readouterr().out
    assert f"FAIL  {first.id}" in out and "context" in out


def test_main_runs_and_prints_without_langfuse(capsys):  # EC11: the no-op tracer
    assert main(["--task", "format_parts", "--cases", "af0"], chat_model=perfect_model()) == 0

    assert "verdict: branch=all_types" in capsys.readouterr().out


def test_prompt_pins_the_version_in_the_run_name_and_metadata(lf):
    run_main(lf, ["--prompt", "format_parts_v1"], perfect_model())

    [run] = lf.experiments
    assert "format_parts_v1" in run["run_name"] and run["metadata"]["prompt.format_parts"] == "format_parts_v1"


def test_a_model_that_keeps_failing_gives_errored_cases_and_a_failed_run(lf, capsys):  # EC1, EC12
    run_main(lf, [], FakeChatModel(default="not json at all"))

    out = capsys.readouterr().out
    assert "errored 30" in out and "branch=failed" in out

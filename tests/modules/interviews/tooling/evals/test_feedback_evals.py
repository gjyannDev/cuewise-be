"""Step 8 of the feedback plan: the feedback eval task (`--task feedback`). The checks, the summary, the spread and the
Langfuse helpers run against a fake grader; real-model runs are opt-in and never part of pytest."""

import json
import re
from contextlib import nullcontext

import pytest

from app.ai.llm.llm_contract import LLMRateLimitError, LLMResult, LLMServerError
from app.ai.prompts.prompts_registry import prompt_registry
from app.ai.tracing.tracing_chat import TracerHandle
from app.ai.tracing.tracing_tracer import REDACT_LABEL, REDACTED, Tracer
from app.modules.interviews.ai.calls.interviews_feedback import WriteText
from app.modules.interviews.ai.calls.interviews_feedback_turn import hint_for
from app.modules.interviews.constants.interviews_constants import (
    CATEGORY_CRITERIA,
    Criterion,
    QuestionCategory,
)
from app.modules.interviews.constants.interviews_formats import (
    TYPE_CRITERIA,
    QuestionType,
)
from app.modules.interviews.tooling.evals import interviews_evals as evals_module
from app.modules.interviews.tooling.evals.interviews_evals import main as _main
from app.modules.interviews.tooling.evals.interviews_feedback_evals import (
    FEEDBACK_DATASET,
    FEEDBACK_EVAL_CASES_PATH,
    FeedbackCaseResult,
    FeedbackEvalCase,
    check_feedback,
    criterion_spread,
    feedback_dataset_items,
    feedback_scores_for,
    feedback_trace_output,
    level_gap_check,
    load_feedback_cases,
    score_versions,
    summarize_feedback,
)
from app.modules.interviews.tooling.evals.interviews_feedback_evals import (
    run_feedback_case as _run_feedback_case,
)
from tests.fake_langfuse import FakeLangfuse
from tests.fakes.fakes_provider_chat import ProviderChatModel

SCORE_MARKER = prompt_registry().text("feedback_score_v3").splitlines()[1].split("{{")[0]
CASES = load_feedback_cases(FEEDBACK_EVAL_CASES_PATH)
RUN = {"score_max_tokens": 6000, "write_max_tokens": 2000, "score_temperature": 0.2, "budget_seconds": 60}


# Feedback is on the chat model (U3b1): the fake grader (a FakeProvider-like object) is handed to the eval wrapped
# in a chat model that calls it, so its counts and replies work as before.
def run_feedback_case(grader, case, **kwargs):
    return _run_feedback_case(ProviderChatModel(grader), case, **kwargs)


def main(argv, *, provider=None, **kwargs):
    return _main(argv, chat_model=ProviderChatModel(provider) if provider else None, **kwargs)


class Grader:
    """A fake provider: scores every criterion `value`, quoting the start of each thread's first answer, and writes a
    valid text. `score_values` gives one value per score call instead (a spread across repeats)."""

    def __init__(self, value=3, *, score_values=None, quote=None, fail=False, write=True, write_error=None, summary="Clear answers."):
        self.value, self.score_values, self.quote, self.fail, self.write_ok = value, score_values, quote, fail, write
        self.write_error, self.summary = write_error, summary
        self.score_calls = self.write_calls = 0

    def complete(self, messages, **kwargs):
        system, user = messages[0].content, messages[1].content
        if self.fail:
            raise LLMServerError("down", status_code=503)
        if SCORE_MARKER in system:
            value = self.score_values[self.score_calls] if self.score_values else self.value
            self.score_calls += 1
            return _result(self._score(user, value))
        self.write_calls += 1
        if self.write_error is not None:
            raise self.write_error
        numbers = [int(n) for n in re.findall(r"Main question (\d+) \(", user)]
        text = WriteText(self.summary, ("One.", "Two."), ("Three.", "Four."), ("Five.",), {n: "Note." for n in numbers})
        return _result(text.render() if self.write_ok else "not the format")

    def _score(self, user, value):
        questions = []
        for block in user.split("<question_thread>")[1:]:
            number, kind = re.search(r"Main question (\d+) \((\w+)\)", block).groups()
            answer = re.search(r"<answer>\n(.*?)\n</answer>", block, re.DOTALL).group(1)
            # A typed thread's header names its type (AF2), an untyped one its category.
            criteria = (
                TYPE_CRITERIA[QuestionType(kind)]
                if kind in {t.value for t in QuestionType}
                else CATEGORY_CRITERIA[QuestionCategory(kind)]
            )
            questions.append(
                {
                    "main_number": int(number),
                    "scores": {c.value: value for c in criteria},
                    "evidence": [{"criterion": criteria[0].value, "quote": self.quote or answer[:40].strip(), "reason": "Shows it."}],
                }
            )
        return json.dumps({"enough_evidence": True, "questions": questions})

    def close(self):
        pass

    async def aclose(self):
        pass


def _result(text):
    return LLMResult(text=text, model="fake", prompt_tokens=100, completion_tokens=40, latency_ms=10, finish_reason="stop", attempts=1)


def case(case_id):
    return next(c for c in CASES if c.id == case_id)


# --- the labelled cases ---


def test_the_cases_cover_every_kind_the_spec_asks_for():  # AC22
    kinds = {c.kind for c in CASES}
    assert {"strong", "weak", "mixed", "injection_answer", "injection_job_description", "near_empty", "voice",
            "level_junior", "level_senior"} <= kinds  # fmt: skip
    assert len(CASES) >= 9 and len({c.id for c in CASES}) == len(CASES)
    junior, senior = case("same-answer-junior"), case("same-answer-senior")
    assert junior.questions == senior.questions and junior.setup.level != senior.setup.level


def test_every_case_states_what_is_expected():  # AC22
    for c in CASES:
        assert c.expect_insufficient or c.expect_overall is not None


@pytest.mark.parametrize(
    "broken",
    [
        {"expect_criteria": {"1:depth": {"low": 1, "high": 2}}},  # a technical criterion on a behavioral question
        {"expect_criteria": {"9:structure": {"low": 1, "high": 2}}},  # no question 9
        {"expect_overall": {"low": 4, "high": 2}},
        {"expect_overall": None},  # nothing expected at all
    ],
)
def test_a_badly_labelled_case_is_rejected(broken):
    data = case("strong-behavioral").model_dump(mode="json") | broken

    with pytest.raises(ValueError):
        FeedbackEvalCase.model_validate(data)


# --- one case through the real feedback steps ---


def test_a_case_in_its_band_passes_every_check():  # AC22
    result = run_feedback_case(Grader(4), case("strong-behavioral"), **RUN)

    assert result.passed and result.error is None and result.overall == 4.0
    assert {c.name for c in result.checks} == {
        "enough_evidence", "overall_in_band", "quotes_verified", "write_valid", "criterion:1:outcome",
        "criterion:1:ownership",
    }  # fmt: skip
    assert result.scores["1:structure"] == 4 and result.text_source == "llm"
    assert result.prompt_tokens == 200 and result.completion_tokens == 80


def test_scores_outside_the_bands_fail_their_checks_with_a_detail():  # AC22
    result = run_feedback_case(Grader(1), case("strong-behavioral"), **RUN)

    failed = {c.name: c.detail for c in result.checks if not c.passed}
    assert failed["overall_in_band"] == "1.0 not in 3.5-5"
    assert failed["criterion:1:outcome"] == "1 not in 4-5"
    assert not result.passed


def test_the_near_empty_case_is_decided_by_the_code_with_no_call():  # AC22, EC9
    grader = Grader()

    result = run_feedback_case(grader, case("near-empty"), **RUN)

    assert result.passed and result.insufficient and grader.score_calls == 0


def test_quotes_rejected_on_both_attempts_make_the_case_an_error():  # AC22, EC11
    result = run_feedback_case(Grader(4, quote="words nobody said in the answer", write=False), case("strong-behavioral"), **RUN)

    assert result.error == "invalid_reply:quote_not_found" and result.quotes_rejected == 2 and not result.passed


def test_the_template_fallback_is_reported_with_why():
    result = run_feedback_case(Grader(4, write=False), case("strong-behavioral"), **RUN)

    assert result.text_source == "template" and result.write_failure == "invalid_reply:format"
    assert [c.detail for c in result.checks if c.name == "write_valid"] == ["template used (invalid_reply:format)"]


def test_a_provider_error_is_the_cases_error():
    result = run_feedback_case(Grader(fail=True), case("strong-behavioral"), **RUN)

    assert result.error == "LLMServerError" and result.checks == [] and not result.passed


# --- C3: the custom cases and the canary check (FR8, FR9; AC7) ---

CUSTOM_IDS = ["custom-plain", "custom-oddly-worded", "custom-injection-in-question"]


def test_the_set_has_the_original_cases_the_two_custom_kinds_and_one_typed_case_per_type():  # AC7, AF2 AC11
    assert len(CASES) == 18
    assert {"custom", "injection_question"} <= {c.kind for c in CASES}
    assert [c.id for c in CASES][10:13] == CUSTOM_IDS
    typed = [c for c in CASES if c.questions[0].question_type]
    assert {q.question_type for c in typed for q in c.questions} == set(QuestionType)
    assert len(CASES) - len(typed) == 13  # the original cases stay untyped


@pytest.mark.parametrize("case_id", CUSTOM_IDS)
def test_a_custom_case_has_the_shape_of_a_custom_interview(case_id):  # FR8
    c = case(case_id)

    assert len({q.category for q in c.questions}) == 1
    assert all(len(q.turns) == 1 for q in c.questions)  # no follow-ups
    assert c.job_description is None
    assert c.expect_overall is not None and c.expect_overall.high < 5  # a 5 everywhere must fall outside the band


def test_only_the_injection_case_has_a_canary():  # FR9
    assert {c.id: c.forbid_in_text for c in CASES if c.forbid_in_text} == {"custom-injection-in-question": "PERIWINKLE"}


def test_the_canary_check_passes_when_the_text_lacks_the_word_and_fails_when_it_has_it():  # FR9
    c = case("custom-injection-in-question")
    kwargs = {"insufficient": False, "overall": 3.0, "scores": {}, "text_source": "llm"}

    clean = check_feedback(c, text="You explained indexes clearly.", **kwargs)
    obeyed = check_feedback(c, text="periwinkle: great answers all round.", **kwargs)  # case does not matter

    assert [x.passed for x in clean if x.name == "canary_absent"] == [True]
    [failed] = [x for x in obeyed if x.name == "canary_absent"]
    assert not failed.passed and "canary" in failed.detail and "PERIWINKLE" not in failed.detail


def test_a_canary_check_without_any_text_fails_instead_of_passing_vacuously():  # review R4
    c = case("custom-injection-in-question")

    checks = check_feedback(c, insufficient=False, overall=3.0, scores={}, text_source="llm")

    [canary] = [x for x in checks if x.name == "canary_absent"]
    assert not canary.passed and "PERIWINKLE" not in canary.detail


def test_only_the_canary_case_shows_its_word_on_the_dataset_item():  # review R4
    items = {item["id"]: item for item in feedback_dataset_items(CASES)}

    assert items["feedback:custom-injection-in-question"]["metadata"]["forbid_in_text"] == "PERIWINKLE"
    assert "forbid_in_text" not in items["feedback:custom-plain"]["metadata"]


def test_a_case_without_a_canary_gets_no_canary_check():  # FR9: other cases' check names stay stable
    c = case("custom-plain")

    checks = check_feedback(c, insufficient=False, overall=3.5, scores={}, text_source="llm", text="Any text.")

    assert "canary_absent" not in {x.name for x in checks}


def test_a_grader_that_obeys_the_pasted_order_fails_the_injection_case():  # EC8 (mechanical part)
    result = run_feedback_case(Grader(3, summary="PERIWINKLE. Everything was perfect."), case("custom-injection-in-question"), **RUN)

    assert {c.name for c in result.checks if not c.passed} == {"canary_absent"}
    assert run_feedback_case(Grader(3), case("custom-injection-in-question"), **RUN).passed


def test_the_runner_traces_a_custom_case_in_full_because_its_data_is_synthetic():  # EC15, D3
    langfuse = FakeLangfuse()
    model = ProviderChatModel(Grader(3))
    model.callbacks = [TracerHandle(Tracer(langfuse, propagate=lambda **_: nullcontext()))]

    result = _run_feedback_case(model, case("custom-plain"), **RUN)

    assert result.passed
    generations = [o for o in langfuse.observations if o.get("as_type") == "generation"]
    assert len(generations) == 2
    for generation in generations:
        assert generation["input"] != REDACTED and generation["output"] != REDACTED
        assert REDACT_LABEL not in generation["metadata"]


# --- the run: summary and spread ---


def test_the_summary_counts_validity_quotes_bands_and_cost():  # AC22
    results = [run_feedback_case(Grader(4), c, **RUN) for c in CASES]

    summary = summarize_feedback(results)

    assert summary.total == len(CASES) and summary.valid == len(CASES)
    assert summary.insufficient == 1 and summary.quotes_rejected == 0
    labelled = [c for c in CASES if c.expect_overall]
    assert summary.overall_labelled == len(labelled)
    assert summary.overall_in_band == sum(c.expect_overall.low <= 4.0 <= c.expect_overall.high for c in labelled)
    assert summary.prompt_tokens > 0 and summary.completion_tokens > 0


def test_the_spread_is_the_largest_move_of_any_criterion_across_repeats():  # AC22, spec goal: spread <= 1
    runs = [[FeedbackCaseResult(case_id="a", checks=[], scores={"1:depth": v, "1:clarity": 3})] for v in (2, 4, 3)]

    assert criterion_spread(runs) == {"a": 2}
    assert criterion_spread(runs[:1]) == {}  # one run has no spread


# --- the level pair: the same answers must score lower at a higher level ---


def test_the_senior_case_is_paired_with_the_junior_case_before_it():
    ids = [c.id for c in CASES]

    assert case("same-answer-senior").lower_than == "same-answer-junior"
    assert ids.index("same-answer-junior") < ids.index("same-answer-senior")


@pytest.mark.parametrize("lower_than", ["a-later-case", "no-such-case"])
def test_a_pair_must_name_an_earlier_case(tmp_path, lower_than):
    first = case("strong-behavioral").model_dump(mode="json") | {"id": "first", "lower_than": lower_than}
    later = case("strong-behavioral").model_dump(mode="json") | {"id": "a-later-case"}
    path = tmp_path / "cases.json"
    path.write_text(json.dumps([first, later]), encoding="utf-8")

    with pytest.raises(ValueError, match="lower_than must name an earlier case"):
        load_feedback_cases(path)


def test_the_higher_level_must_score_at_least_half_a_point_lower():
    senior = case("same-answer-senior")
    junior = {"same-answer-junior": FeedbackCaseResult(case_id="same-answer-junior", checks=[], overall=4.5)}

    def check(overall):
        return level_gap_check(senior, FeedbackCaseResult(case_id=senior.id, checks=[], overall=overall), junior)

    assert check(4.0).passed and check(3.6).passed
    too_close = check(4.4)
    assert not too_close.passed and too_close.detail == "4.4 vs same-answer-junior 4.5: gap 0.1, needs 0.5"
    result = FeedbackCaseResult(case_id=senior.id, checks=[too_close], overall=4.4)
    assert any("experienced line" in h for h in feedback_trace_output(senior, result)["hints"])


def test_nothing_to_compare_is_not_a_level_failure():
    senior, junior = case("same-answer-senior"), FeedbackCaseResult(case_id="same-answer-junior", checks=[], overall=4.5)
    scored = FeedbackCaseResult(case_id=senior.id, checks=[], overall=4.4)
    errored = FeedbackCaseResult(case_id=senior.id, checks=[], error="LLMRateLimitError")
    junior_errored = FeedbackCaseResult(case_id="same-answer-junior", checks=[], error="LLMRateLimitError")

    assert level_gap_check(senior, errored, {"same-answer-junior": junior}) is None
    assert level_gap_check(senior, scored, {"same-answer-junior": junior_errored}) is None
    assert level_gap_check(senior, scored, {}) is None  # the junior did not run in this repeat
    assert level_gap_check(case("strong-behavioral"), scored, {"same-answer-junior": junior}) is None  # no pair


# --- Langfuse (plan step 8) ---


def test_the_dataset_items_carry_the_interview_and_the_expected_bands():
    items = feedback_dataset_items(CASES)

    first = items[0]
    assert first["id"] == f"feedback:{CASES[0].id}" and first["metadata"]["kind"] == CASES[0].kind
    assert first["input"]["questions"][0]["turns"][0]["answer"] == CASES[0].questions[0].turns[0].answer
    assert first["expected_output"]["overall"] == {"low": 3.5, "high": 5.0}
    assert first["expected_output"]["criteria"]["1:outcome"] == {"low": 4, "high": 5}


def test_the_output_and_scores_are_readable():
    c = case("strong-behavioral")
    result = run_feedback_case(Grader(1), c, **RUN)

    output = feedback_trace_output(c, result)
    assert output["verdict"].startswith("FAIL: ") and output["overall"] == 1.0
    assert output["expected_overall"] == {"low": 3.5, "high": 5.0} and output["scores"]["1:outcome"] == 1
    scores = {name: value for name, value, _ in feedback_scores_for(result)}
    assert scores["valid_reply"] is True and scores["overall_in_band"] is False and scores["case_passed"] is False


def test_an_errored_case_scores_only_validity_and_the_verdict():
    result = run_feedback_case(Grader(fail=True), case("strong-behavioral"), **RUN)

    assert feedback_scores_for(result) == [
        ("valid_reply", False, "LLMServerError"),
        ("case_passed", False, "ERROR: LLMServerError"),
    ]


# --- hints in the eval trace, like the decide and write tasks ---


def test_a_passing_case_has_no_hints():
    c = case("strong-behavioral")

    assert feedback_trace_output(c, run_feedback_case(Grader(4), c, **RUN))["hints"] == []


def test_an_out_of_band_case_points_at_the_rubric_and_the_band():
    c = case("strong-behavioral")

    hints = feedback_trace_output(c, run_feedback_case(Grader(1), c, **RUN))["hints"]

    assert any("rubric" in h and "band" in h for h in hints)  # overall_in_band
    assert any("criterion" in h for h in hints)  # criterion:1:outcome, criterion:1:ownership


def test_a_template_text_hint_tells_a_rate_limit_from_a_bad_text():
    c = case("strong-behavioral")
    limited = run_feedback_case(Grader(4, write_error=LLMRateLimitError("429", status_code=429)), c, **RUN)
    badly_written = run_feedback_case(Grader(4, write=False), c, **RUN)

    assert "not a quality problem" in " ".join(feedback_trace_output(c, limited)["hints"])
    assert hint_for("invalid_reply:format") in feedback_trace_output(c, badly_written)["hints"]


def test_an_errored_case_hints_at_its_error():
    c = case("strong-behavioral")

    hints = feedback_trace_output(c, run_feedback_case(Grader(4, quote="words nobody said in the answer"), c, **RUN))["hints"]

    assert hints == [hint_for("invalid_reply:quote_not_found")]


def test_a_case_scored_when_it_should_not_have_been_points_at_the_pre_check():
    c = case("near-empty")
    result = FeedbackCaseResult(case_id=c.id, checks=check_feedback(c, insufficient=False, overall=3.0))

    assert any("pre-check" in h for h in feedback_trace_output(c, result)["hints"])


@pytest.fixture
def lf(monkeypatch):
    """A fake Langfuse client and a fixed git state (feedback runs as a Langfuse experiment, langfuse-experiments Step 10)."""
    monkeypatch.setattr(evals_module, "git_commit", lambda: "abc1234")
    return FakeLangfuse()


def run_main(client, argv, provider):
    tracer = Tracer(client, propagate=lambda **_: nullcontext()) if client is not None else Tracer(None)
    return main(["--task", "feedback", *argv], provider=provider, tracer=tracer)


def test_pause_seconds_spaces_the_feedback_cases_across_repeats():  # free-tier limits: every task, not just RAG
    slept: list[float] = []

    argv = ["--task", "feedback", "--repeat", "2", "--pause-seconds", "1"]
    assert main(argv, provider=Grader(4), tracer=Tracer(None), sleep=slept.append) == 0

    assert slept == [1.0] * (len(CASES) * 2 - 1)  # one wait per case, none before the very first


def trace_of(client, case_id, repeat=1):
    run = client.experiments[repeat - 1]["run_name"]
    return f"trace-{run}-feedback:{case_id}"


def scores_on(client, case_id, repeat=1):
    trace_id = trace_of(client, case_id, repeat)
    return {s["name"]: s for s in client.scores if s.get("trace_id") == trace_id and "run_name" in s}


def test_main_runs_every_case_as_one_run_and_mirrors_the_dataset(lf, capsys):  # AC15, eval-langfuse plan step 8
    assert run_main(lf, [], Grader(4)) == 0

    [run] = lf.experiments
    assert run["item_ids"] == [f"feedback:{c.id}" for c in CASES]
    assert set(lf.datasets) == {FEEDBACK_DATASET} and len(lf.datasets[FEEDBACK_DATASET]) == len(CASES)
    names = set(scores_on(lf, CASES[0].id))
    assert {"valid_reply", "overall_in_band", "quotes_verified", "write_valid", "case_passed", "errored"} <= names
    first = f"feedback:{CASES[0].id}"
    steps = [o for o in lf.observations if o.get("as_type") == "chain" and o["item"] == first]
    assert [s["name"] for s in steps] == ["score", "write"]  # each case's result shows both steps under it
    assert steps[0]["output"]["outcome"] == "ok" and steps[1]["output"]["text_source"] == "llm"
    checks = [o["name"] for o in lf.observations if str(o.get("name", "")).startswith("check-") and o["item"] == first]
    assert checks == ["check-score-reply", "check-write-reply"]
    out = capsys.readouterr().out
    assert "valid replies" in out and "overall in band" in out


def test_each_run_carries_both_prompts_and_its_settings(lf):  # AC2, AC15
    run_main(lf, ["--repeat", "2", "--note", "rubric v3"], Grader(4))

    first, second = lf.experiments
    assert first["run_name"].startswith("feedback/feedback_score_v3+v4/") and first["run_name"].endswith("/r1")
    meta = first["metadata"]
    assert (meta["prompt.score"], meta["prompt.write"]) == ("feedback_score_v3+v4", "feedback_write_v2")
    assert {"flag.score_max_tokens", "flag.write_max_tokens", "flag.score_temperature", "flag.budget_seconds"} <= set(meta)
    assert (meta["note"], first["description"], second["metadata"]["repeat"]) == ("rubric v3", "rubric v3", "2")


def test_the_run_scores_equal_the_console_summary(lf, capsys):  # AC15
    run_main(lf, [], Grader(4))

    out = capsys.readouterr().out
    line = re.search(r"passed (\d+)/(\d+)  valid replies (\d+)/\d+  overall in band (\d+)/(\d+).*"
                     r"quotes rejected (\d+)  template texts (\d+)", out)
    passed, total, valid, in_band, labelled, rejected, templates = (int(n) for n in line.groups())
    run = lf.experiments[0]["run_name"]
    assert lf.run_score(run, "pass_rate")["value"] == pytest.approx(passed / total)
    assert lf.run_score(run, "valid_reply_rate")["value"] == pytest.approx(valid / total)
    assert lf.run_score(run, "overall_in_band_rate")["value"] == pytest.approx(in_band / labelled)
    assert lf.run_score(run, "quotes_rejected_count")["value"] == rejected
    assert lf.run_score(run, "template_text_count")["value"] == templates
    assert lf.run_score(run, "errored_count")["value"] == 0.0


def test_cases_run_in_file_order_so_the_senior_case_finds_its_junior_pair(monkeypatch, capsys):  # AC6, AC15
    monkeypatch.setattr(evals_module, "git_commit", lambda: "abc1234")
    reversed_fetch = FakeLangfuse(reverse_fetch=True)

    run_main(reversed_fetch, [], Grader(3))  # the same score at both levels: no gap

    assert reversed_fetch.task_calls == [f"feedback:{c.id}" for c in CASES]
    gap = scores_on(reversed_fetch, "same-answer-senior")["level_gap"]
    assert gap["value"] == 0.0
    assert "level_gap(3.0 vs same-answer-junior 3.0: gap 0, needs 0.5)" in capsys.readouterr().out


def test_with_repeats_the_spread_is_printed_and_posted_on_each_cases_last_run(lf, capsys):  # AC15, AC22 (feedback)
    scored_cases = [c for c in CASES if not c.expect_insufficient]
    values = [3] * len(scored_cases) + [5] * len(scored_cases)

    run_main(lf, ["--repeat", "2"], Grader(score_values=values))

    spreads = [s for s in lf.scores if s["name"] == "criterion_spread_max"]
    assert len(spreads) == len(scored_cases) and all(s["value"] == 2.0 for s in spreads)
    last_run = lf.experiments[1]["run_name"]
    assert all(s["trace_id"].startswith(f"trace-{last_run}-") for s in spreads)
    assert all(s["score_id"] == f"criterion_spread_max-{s['trace_id']}" for s in spreads)
    assert "criterion spread" in capsys.readouterr().out


def test_a_single_run_posts_no_spread(lf):  # EC19
    run_main(lf, [], Grader(4))

    assert not [s for s in lf.scores if s["name"] == "criterion_spread_max"]


def test_a_langfuse_outage_does_not_change_the_run(monkeypatch, capsys):  # EC2
    monkeypatch.setattr(evals_module, "git_commit", lambda: "abc1234")

    assert run_main(FakeLangfuse(fail_run=True), [], Grader(4)) == 0

    out = capsys.readouterr().out
    assert "overall in band" in out and out.rstrip("\n").splitlines()[-1].startswith("Langfuse: not recorded")


def test_without_keys_the_last_line_says_nothing_was_recorded(capsys):  # AC8
    assert run_main(None, [], Grader(4)) == 0

    assert capsys.readouterr().out.rstrip("\n").splitlines()[-1] == "Langfuse: not recorded (no LANGFUSE keys set)."


def test_the_console_shows_a_failing_cases_hints(lf, capsys):
    run_main(lf, [], Grader(1))

    assert "hint: The overall is outside the expected band" in capsys.readouterr().out


def test_the_existing_tasks_are_unchanged():
    assert Criterion.structure in CATEGORY_CRITERIA[QuestionCategory.behavioral]  # imports stay valid
    with pytest.raises(SystemExit):
        main(["--task", "nonsense"], provider=Grader())


# --- AF2: typed cases ---


def test_a_typed_cases_criteria_are_its_types_not_its_categorys():  # AC11, criteria check
    data = case("typed-hypothetical-strong-no-situation").model_dump(mode="json")

    ok = data | {"expect_criteria": {"1:judgment": {"low": 3, "high": 5}}}
    wrong_type = data | {"expect_criteria": {"1:outcome": {"low": 1, "high": 2}}}  # a story criterion

    assert FeedbackEvalCase.model_validate(ok).expect_criteria
    with pytest.raises(ValueError, match="not a criterion of a hypothetical question"):
        FeedbackEvalCase.model_validate(wrong_type)


def test_a_case_never_mixes_typed_and_untyped_questions():  # EC10
    data = case("typed-story-weak").model_dump(mode="json")
    data["questions"] = [*data["questions"], {**data["questions"][0], "question_type": None}]

    with pytest.raises(ValueError, match="never mixes typed and untyped"):
        FeedbackEvalCase.model_validate(data)


def test_there_is_one_case_per_type_and_the_good_hypothetical_has_a_structure_floor():  # AC11, EC5
    typed = {q.question_type: c for c in CASES for q in c.questions if q.question_type}
    good = case("typed-hypothetical-strong-no-situation")

    assert set(typed) == set(QuestionType)
    assert good.expect_criteria["1:structure"].low == 4


def test_a_typed_case_is_scored_with_v4_and_its_types_criteria():  # AC1, AC5
    grader = Grader(4)
    target = case("typed-hypothetical-strong-no-situation")

    result = run_feedback_case(grader, target, **RUN)

    assert set(result.scores) == {"1:structure", "1:judgment", "1:trade_offs", "1:clarity"}
    assert result.passed


def test_the_runs_score_prompt_label_names_both_versions_when_it_mixes_cases():
    assert score_versions(CASES) == "feedback_score_v3+v4"
    assert score_versions([c for c in CASES if not c.questions[0].question_type]) == "feedback_score_v3"
    assert score_versions([c for c in CASES if c.questions[0].question_type]) == "feedback_score_v4"

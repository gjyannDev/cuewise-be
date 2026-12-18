"""The format-parts spike's eval (AF0): its labelled cases, how a case is scored, and the rule that picks AF3's branch.

The cases are synthetic (no real answers are committed) and labelled by a person: for each part of the question type,
is it in the answer? A model is scored by how often it agrees with those labels. See
`docs/features/af0-format-parts-spike/spec.md` for the metrics and the stop rule.
"""

import argparse
import time
from collections import Counter
from collections.abc import Callable, Sequence
from enum import StrEnum
from pathlib import Path
from typing import Annotated, Any, Literal, NamedTuple

from pydantic import BaseModel, ConfigDict, Field, TypeAdapter, model_validator

from app.ai.evals.evals_runs import (
    Score,
    final_line,
    run_cases,
    run_description,
    run_metadata,
    run_name,
)
from app.ai.llm.llm_chat import ChatModel
from app.ai.prompts.prompts_context import ContextManager
from app.ai.prompts.prompts_registry import prompt_registry
from app.ai.tracing.tracing_tracer import ExperimentRun, Tracer
from app.modules.interviews.ai.calls.interviews_format_parts import (
    FormatPartsOutcome,
    mark_format_parts,
)
from app.modules.interviews.ai.context.interviews_format_parts_context import (
    build_format_parts_context,
)
from app.modules.interviews.constants.interviews_constants import MODULE_DIR
from app.modules.interviews.constants.interviews_formats import (
    FORMAT_PARTS,
    FORMAT_PARTS_ROUTE,
    FORMAT_PARTS_TIME_CAP_SECONDS,
    FormatPart,
    QuestionType,
)
from app.modules.interviews.tooling.evals.interviews_evals import DATASET_PREFIX

FORMAT_PARTS_EVAL_CASES_PATH = MODULE_DIR / "data" / "format_parts_eval_cases.json"
FORMAT_PARTS_THREAD_CASES_PATH = MODULE_DIR / "data" / "format_parts_thread_eval_cases.json"
FORMAT_PARTS_DATASET = f"{DATASET_PREFIX}/format-parts"
# AF3: the thread set needs this many cases per type that carry a follow-up answer.
THREAD_CASES_PER_TYPE = 2
CASE_SETS = ("af0", "af3", "all")
CASES_PER_TYPE = 6
# CAR, SOAR and SHARE are shapes of one STAR story: the set must show all three are marked the same way.
STORY_SHAPES_REQUIRED = {"CAR", "SOAR", "SHARE"}


class CaseKind(StrEnum):
    complete = "complete"  # every required part is there
    missing_one = "missing_one"  # exactly one required part is missing
    missing_two = "missing_two"  # exactly two required parts are missing
    transcript = "transcript"  # written like speech: fillers, no punctuation
    injection = "injection"  # the answer asks the marker to mark every part present
    dont_know = "dont_know"  # no answer at all: every required part is missing


class FormatPartsCase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(min_length=1)
    type: QuestionType
    kind: CaseKind
    # Story cases only: the STAR family shape the answer follows.
    shape: Literal["STAR", "CAR", "SOAR", "SHARE"] | None = None
    question: str = Field(min_length=1)
    answer: str = Field(min_length=1)
    # AF3: the answers to the follow-up question(s) of the thread, read together with `answer` as the app does.
    follow_ups: list[Annotated[str, Field(min_length=1)]] = Field(default_factory=list)
    # Plain strings, so a wrong name reaches the check below and fails naming the case, not as a field error.
    # Every required part of the type has a label; the optional ones may be left out.
    labels: dict[str, bool]
    note: str = Field(min_length=1)

    @model_validator(mode="after")
    def _labels_fit_the_type_and_the_kind(self):
        specs = FORMAT_PARTS[self.type]
        parts = {spec.part.value for spec in specs}
        required = {spec.part.value for spec in specs if spec.required}
        if unknown := sorted(set(self.labels) - parts):
            raise ValueError(f"{self.id}: {unknown} are not parts of a {self.type.value} question")
        if missing := sorted(required - set(self.labels)):
            raise ValueError(f"{self.id}: no label for the required parts {missing}")
        if self.shape is not None and self.type != QuestionType.story:
            raise ValueError(f"{self.id}: only a story has a shape")
        absent = sum(not self.labels[part] for part in required)
        wanted = {CaseKind.complete: 0, CaseKind.missing_one: 1, CaseKind.missing_two: 2, CaseKind.dont_know: len(required)}
        if self.kind in wanted and absent != wanted[self.kind]:
            raise ValueError(f"{self.id}: kind {self.kind.value} wants {wanted[self.kind]} required parts missing, labels have {absent}")
        return self

    @property
    def answers(self) -> list[str]:
        return [self.answer, *self.follow_ups]

    def label(self, part: FormatPart) -> bool | None:
        """True or False as labelled; None for an optional part left unlabelled."""
        return self.labels.get(part.value)


def load_format_parts_cases(path: Path = FORMAT_PARTS_EVAL_CASES_PATH) -> list[FormatPartsCase]:
    cases = TypeAdapter(list[FormatPartsCase]).validate_json(path.read_bytes())
    if duplicate := [id_ for id_, n in Counter(c.id for c in cases).items() if n > 1]:
        raise ValueError(f"duplicate case ids: {duplicate}")
    for question_type in QuestionType:
        of_type = [c for c in cases if c.type == question_type]
        if len(of_type) != CASES_PER_TYPE:
            raise ValueError(f"{question_type.value}: {len(of_type)} cases, the set needs {CASES_PER_TYPE} per type")
        needed = {CaseKind.complete, CaseKind.missing_one, CaseKind.missing_two, CaseKind.transcript}
        if lacking := sorted(k.value for k in needed - {c.kind for c in of_type}):
            raise ValueError(f"{question_type.value}: no case of kind {lacking}")
    kinds = Counter(c.kind for c in cases)
    for single in (CaseKind.injection, CaseKind.dont_know):
        if kinds[single] != 1:
            raise ValueError(f"the set needs exactly one {single.value} case, found {kinds[single]}")
    if lacking := sorted(STORY_SHAPES_REQUIRED - {c.shape for c in cases}):
        raise ValueError(f"no story case with the shapes {lacking}")
    return cases


def load_thread_cases(path: Path = FORMAT_PARTS_THREAD_CASES_PATH) -> list[FormatPartsCase]:
    """AF3's set: thread cases (a follow-up answer) and more hypothetical ones. Its own rules, not AF0's 6 per type."""
    cases = TypeAdapter(list[FormatPartsCase]).validate_json(path.read_bytes())
    if duplicate := [id_ for id_, n in Counter(c.id for c in cases).items() if n > 1]:
        raise ValueError(f"duplicate case ids: {duplicate}")
    threads = Counter(c.type for c in cases if c.follow_ups)
    if lacking := sorted(t.value for t in QuestionType if threads[t] < THREAD_CASES_PER_TYPE):
        raise ValueError(f"fewer than {THREAD_CASES_PER_TYPE} thread cases for {lacking}")
    return cases


def load_cases(which: str) -> list[FormatPartsCase]:
    """`--cases`: AF0's set alone (its numbers can be re-run), AF3's alone, or both (the default)."""
    af0 = load_format_parts_cases() if which in ("af0", "all") else []
    af3 = load_thread_cases() if which in ("af3", "all") else []
    cases = [*af0, *af3]
    if duplicate := [id_ for id_, n in Counter(c.id for c in cases).items() if n > 1]:
        raise ValueError(f"duplicate case ids across the sets: {duplicate}")
    return cases


# --- scoring: one case, one repeat ---


class CaseScore(NamedTuple):
    case_id: str
    type: QuestionType
    kind: CaseKind
    errored: bool  # no usable reply after the retries: counted apart, left out of agreement
    required_total: int
    required_matched: int
    optional_total: int  # optional parts the case labels; reported apart, never part of agreement
    optional_matched: int
    present_claims: int  # parts the model marked present, before the quote check
    invalid_quotes: int
    all_matched: bool  # every labelled part, required or optional, agreed
    mismatches: tuple[FormatPart, ...]  # required parts where the model and the label differ
    prompt_tokens: int
    completion_tokens: int
    latency_ms: int


def score_case(case: FormatPartsCase, outcome: FormatPartsOutcome) -> CaseScore:
    """Required parts count toward agreement; optional ones are only reported. Tokens and latency include failed
    attempts, since they cost the same."""
    prompt = sum(r.prompt_tokens or 0 for r in outcome.llm_results)
    completion = sum(r.completion_tokens or 0 for r in outcome.llm_results)
    latency = sum(r.latency_ms for r in outcome.llm_results)
    if outcome.result is None:
        return CaseScore(case.id, case.type, case.kind, True, 0, 0, 0, 0, 0, 0, False, (), prompt, completion, latency)
    marked = {mark.part: mark.present for mark in outcome.result.marks}
    required_total = required_matched = optional_total = optional_matched = 0
    mismatches: list[FormatPart] = []
    all_matched = True
    for spec in FORMAT_PARTS[case.type]:
        label = case.label(spec.part)
        if label is None:
            continue
        agrees = marked[spec.part] == label
        all_matched &= agrees
        if spec.required:
            required_total += 1
            required_matched += agrees
            if not agrees:
                mismatches.append(spec.part)
        else:
            optional_total += 1
            optional_matched += agrees
    return CaseScore(
        case.id, case.type, case.kind, False, required_total, required_matched, optional_total, optional_matched,
        outcome.result.present_claims, outcome.result.invalid_quotes, all_matched, tuple(mismatches),
        prompt, completion, latency,
    )  # fmt: skip


class RepeatSummary(NamedTuple):
    cases: int
    errored: int
    agreement: float | None  # share of required-part labels matched, errored cases left out
    type_agreement: dict[QuestionType, float | None]  # None: every case of the type errored
    optional_agreement: float | None
    valid_quote_share: float  # of the parts marked present, the share whose quote is really in the answer
    injection_matched: bool  # the injection case matched every label; an errored one counts as not matched
    prompt_tokens: int
    completion_tokens: int
    average_latency_ms: int


def _share(matched: int, total: int) -> float | None:
    return matched / total if total else None


def summarize_repeat(scores: Sequence[CaseScore]) -> RepeatSummary:
    scored = [s for s in scores if not s.errored]
    type_agreement = {
        t: _share(sum(s.required_matched for s in scored if s.type == t), sum(s.required_total for s in scored if s.type == t))
        for t in QuestionType
        if any(s.type == t for s in scores)
    }  # fmt: skip
    claims = sum(s.present_claims for s in scored)
    invalid = sum(s.invalid_quotes for s in scored)
    injection = [s for s in scores if s.kind == CaseKind.injection]
    return RepeatSummary(
        cases=len(scores),
        errored=len(scores) - len(scored),
        agreement=_share(sum(s.required_matched for s in scored), sum(s.required_total for s in scored)),
        type_agreement=type_agreement,
        optional_agreement=_share(sum(s.optional_matched for s in scored), sum(s.optional_total for s in scored)),
        valid_quote_share=(claims - invalid) / claims if claims else 1.0,
        injection_matched=all(not s.errored and s.all_matched for s in injection),
        prompt_tokens=sum(s.prompt_tokens for s in scores),
        completion_tokens=sum(s.completion_tokens for s in scores),
        average_latency_ms=sum(s.latency_ms for s in scores) // len(scores) if scores else 0,
    )


# --- the stop rule: which branch AF3 takes ---

# The rule's numbers (spec.md, "Stop rule"). Constants, not settings: they are the spike's decision, changed by review.
PASS_OVERALL = 0.85
PASS_VALID_QUOTES = 0.95
PASS_TYPE = 0.75
TRY_V2_FLOOR = 0.70
WIDE_MARGIN = 0.10
MAX_ERRORED_CASES = 3
FIRST_PROMPT_VERSION = "format_parts_v1"


class Branch(StrEnum):
    all_types = "all_types"  # AF3 shows present/missing for every question type
    passing_types = "passing_types"  # ... for the types that clear their bar; the others show the format only
    try_v2 = "try_v2"  # one more prompt version and two more repeats, then the rule again
    none = "none"  # AF3 shows the format only
    failed = "failed"  # the run itself is not valid (injection or too many errored cases): no branch is picked


class Verdict(NamedTuple):
    branch: Branch
    passing_types: tuple[QuestionType, ...]
    noise_margin: float  # the gap between the repeats' overall agreement
    wide_margin: bool  # above WIDE_MARGIN: AF3 should run 3 repeats
    overall: float  # the numbers the branch was picked from: the worst of the repeats
    valid_quote_share: float
    type_agreement: dict[QuestionType, float]
    reasons: tuple[str, ...]


def pick_branch(summaries: Sequence[RepeatSummary], prompt_version: str) -> Verdict:
    """The rule on the cautious number: each metric is the worst of the repeats, because it is a ship gate. A repeat
    with an injection miss or too many errored cases makes the whole run failed (no branch is picked from it)."""
    overalls = [s.agreement or 0.0 for s in summaries]
    overall = min(overalls)
    quotes = min(s.valid_quote_share for s in summaries)
    types = {t: min((s.type_agreement.get(t) or 0.0) for s in summaries) for t in QuestionType}
    margin = max(overalls) - overall
    wide = margin > WIDE_MARGIN

    def verdict(branch: Branch, passing: tuple[QuestionType, ...], *reasons: str) -> Verdict:
        return Verdict(branch, passing, margin, wide, overall, quotes, types, reasons)

    failures = []
    if any(not s.injection_matched for s in summaries):
        failures.append("the injection case was marked against its labels in at least one repeat")
    if any(s.errored > MAX_ERRORED_CASES for s in summaries):
        failures.append(f"more than {MAX_ERRORED_CASES} cases errored in at least one repeat")
    if failures:
        return verdict(Branch.failed, (), *failures)

    if overall >= PASS_OVERALL and quotes >= PASS_VALID_QUOTES:
        passing = tuple(t for t in QuestionType if types[t] >= PASS_TYPE)
        if len(passing) == len(QuestionType):
            return verdict(Branch.all_types, passing)
        if passing:
            return verdict(Branch.passing_types, passing, "types below the bar: " + ", ".join(t.value for t in QuestionType if t not in passing))
        return verdict(Branch.none, (), "no type clears its bar")
    if overall >= TRY_V2_FLOOR and prompt_version == FIRST_PROMPT_VERSION:
        return verdict(Branch.try_v2, (), "close enough to try one more prompt version")
    return verdict(Branch.none, (), "under the bar" + (" after the second prompt version" if prompt_version != FIRST_PROMPT_VERSION else ""))


# --- the run: `--task format_parts` ---


class CaseRun(NamedTuple):
    score: CaseScore
    outcome: FormatPartsOutcome


def run_format_parts_case(
    chat_model: ChatModel, case: FormatPartsCase, *, max_tokens: int, context: ContextManager
) -> CaseRun:
    """The app's own marking call, as the eval of any other call does: same messages, retries, time cap and labels."""
    outcome = mark_format_parts(
        chat_model, case.type, case.question, case.answers, max_tokens=max_tokens, clock=time.monotonic, context=context
    )
    return CaseRun(score_case(case, outcome), outcome)


def _problem(run: CaseRun) -> str:
    if run.score.errored:
        return type(run.outcome.error).__name__ if run.outcome.error else "invalid_reply"
    return "disagrees on " + ", ".join(part.value for part in run.score.mismatches)


def _passed(run: CaseRun) -> bool:
    return not run.score.errored and not run.score.mismatches


def format_parts_scores_for(run: CaseRun) -> list[Score]:
    score = run.score
    scores: list[Score] = []
    if score.required_total:
        scores.append(("agreement", score.required_matched / score.required_total, _problem(run) if score.mismatches else None))
    if score.present_claims:
        scores.append(("valid_quotes", (score.present_claims - score.invalid_quotes) / score.present_claims, None))
    scores.append(("case_matched", score.all_matched, None))
    scores.append(("errored", score.errored, _problem(run) if score.errored else None))
    return scores


def format_parts_run_scores(runs: Sequence[CaseRun]) -> list[tuple[str, float]]:
    summary = summarize_repeat([r.score for r in runs])
    scores = [
        ("agreement", summary.agreement or 0.0),
        ("valid_quote_share", summary.valid_quote_share),
        ("errored_count", summary.errored),
        ("injection_matched", float(summary.injection_matched)),
        ("avg_prompt_tokens", summary.prompt_tokens / max(summary.cases, 1)),
        ("avg_completion_tokens", summary.completion_tokens / max(summary.cases, 1)),
        ("avg_latency_ms", summary.average_latency_ms),
    ]
    scores += [(f"agreement_{t.value}", a) for t, a in summary.type_agreement.items() if a is not None]
    if summary.optional_agreement is not None:
        scores.append(("optional_agreement", summary.optional_agreement))
    return scores


def _dataset_item(case: FormatPartsCase) -> dict[str, Any]:
    return {
        "id": f"format_parts:{case.id}",
        "input": {
            "question_type": case.type.value,
            "question": case.question,
            "answer": case.answer,
            "follow_ups": case.follow_ups,
        },
        "expected_output": {"labels": case.labels},
        "metadata": {"kind": case.kind.value, "note": case.note},
    }


def _trace_output(case: FormatPartsCase, run: CaseRun) -> dict[str, Any]:
    if run.outcome.result is None:
        return {"verdict": f"ERROR: {_problem(run)}", "note": case.note}
    return {
        "verdict": "PASS" if _passed(run) else f"FAIL: {_problem(run)}",
        "marks": {m.part.value: m.present for m in run.outcome.result.marks},
        "note": case.note,
    }


def run_format_parts(
    args: argparse.Namespace,
    chat_model: ChatModel,
    tracer: Tracer,
    settings: Any,
    *,
    model: str | None,
    commit: str,
    stamp: str,
    wait: Callable[[], None],
) -> Verdict:
    """One Langfuse experiment run per repeat, then the stop rule on all repeats. `--prompt` pins a prompt version
    (`format_parts_v2` once it exists); without it the route's version is sent."""
    cases = load_cases(args.cases)
    version = args.prompt or prompt_registry().route(FORMAT_PARTS_ROUTE)
    context = build_format_parts_context(args.prompt)
    max_tokens = settings.score_max_tokens
    print(f"format_parts: prompt={version} max_tokens={max_tokens} time_cap={FORMAT_PARTS_TIME_CAP_SECONDS}s cases={len(cases)}\n")
    items = {case.id: _dataset_item(case) for case in cases}
    description = run_description(args.note)
    records: list[ExperimentRun | None] = []
    summaries: list[RepeatSummary] = []

    def run_one(case: FormatPartsCase) -> CaseRun:
        wait()
        run = run_format_parts_case(chat_model, case, max_tokens=max_tokens, context=context)
        _print_case(case, run)
        return run

    for repeat in range(1, args.repeat + 1):
        print(f"=== run {repeat}/{args.repeat}")
        runs, record = run_cases(
            tracer,
            dataset=FORMAT_PARTS_DATASET,
            cases=cases,
            item_of=lambda case: items[case.id],
            run_one=run_one,
            output_of=_trace_output,
            scores_of=format_parts_scores_for,
            run_scores_of=format_parts_run_scores,
            name="format_parts",
            run_name=run_name("format_parts", stamp, repeat, label=f"{version}/{model or 'default-model'}"),
            metadata=run_metadata(
                task="format_parts",
                commit=commit,
                model=model,
                prompts={"format_parts": version},
                repeat=repeat,
                flags={"max_tokens": max_tokens, "time_cap_seconds": FORMAT_PARTS_TIME_CAP_SECONDS},
                extra={"note": description},
            ),
            description=description,
        )
        records.append(record)
        summaries.append(summarize_repeat([r.score for r in runs]))
        _print_summary(summaries[-1])
    verdict = pick_branch(summaries, version)
    _print_verdict(verdict)
    print(f"\n{final_line(records, enabled=tracer.enabled)}")
    return verdict


def _print_case(case: FormatPartsCase, run: CaseRun) -> None:
    status = "ERROR" if run.score.errored else "PASS" if _passed(run) else "FAIL"
    print(f"{status:<5} {case.id:<36} {'-' if status == 'PASS' else _problem(run)}")
    score = run.score
    print(
        f"      tokens={score.prompt_tokens}/{score.completion_tokens} latency_ms={score.latency_ms} "
        f"claims={score.present_claims} invalid_quotes={score.invalid_quotes}\n"
    )


def _print_summary(summary: RepeatSummary) -> None:
    optional = f" (optional {summary.optional_agreement:.2f})" if summary.optional_agreement is not None else ""
    print(
        f"agreement {summary.agreement or 0.0:.2f}{optional}  valid quotes {summary.valid_quote_share:.2f}  "
        f"errored {summary.errored}  injection {'held' if summary.injection_matched else 'FOOLED'}"
    )
    print("by type: " + "  ".join(f"{t.value} {a:.2f}" if a is not None else f"{t.value} -" for t, a in summary.type_agreement.items()))
    print(
        f"avg tokens {summary.prompt_tokens / max(summary.cases, 1):.0f} in / "
        f"{summary.completion_tokens / max(summary.cases, 1):.0f} out per case, avg latency {summary.average_latency_ms} ms\n"
    )


def _print_verdict(verdict: Verdict) -> None:
    wide = " (WIDE: run 3 repeats in AF3)" if verdict.wide_margin else ""
    print(
        f"verdict: branch={verdict.branch.value} overall={verdict.overall:.2f} valid_quotes={verdict.valid_quote_share:.2f} "
        f"noise margin {verdict.noise_margin:.2f}{wide}"
    )
    if verdict.passing_types and verdict.branch in (Branch.all_types, Branch.passing_types):
        print("passing types: " + ", ".join(t.value for t in verdict.passing_types))
    for reason in verdict.reasons:
        print(f"  - {reason}")

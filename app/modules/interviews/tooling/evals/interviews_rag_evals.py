"""Opt-in evals for the knowledge-base RAG (Slice 8a): does retrieval find the right notes, and do the notes make better
questions?

    uv run python -m app.modules.interviews.tooling.evals.interviews_evals --task retrieval
    uv run python -m app.modules.interviews.tooling.evals.interviews_evals --task generation --repeat 3 --sheet blind.md
    uv run python -m app.modules.interviews.tooling.evals.interviews_evals --task ranking --sheet blind.md

**Retrieval** embeds each labelled query (data/retrieval_eval_cases.json: a job-description-like text, a role and level,
and the `note_key`s that should come back) and reports recall@5 and MRR for vector ranking and for the filter-only
baseline, plus a sweep of similarity thresholds (pick the threshold from it, never guess it).
- recall@5: of the notes that should come back, the share that is in the first five.
- MRR (mean reciprocal rank): 1 / the position of the first right note, averaged; 1.0 = always first.
With Langfuse keys set it is also one Langfuse experiment run of `interviews-eval/retrieval` (one run, whatever
`--repeat` says: the result is deterministic): per case the vector and filter recall@5 and reciprocal rank, per run the
four averages, and metadata naming the embedding model, the threshold and a fingerprint of the ingested notes. It stops
before any call when the database is down or the notes are not ingested.

**Generation** writes the main questions of the setups listed in data/generation_eval_keywords.json three ways: arm A
no notes (interviewer_v5), B filter-only notes, C vector notes (interviewer_v7; v6 before 2026-11-12). Per arm: distinct competencies per
interview and job-description skill coverage (keyword rules, so wording can game them), valid replies, prompt tokens per
question and retrieval time at start. It also writes a blind sheet: the arms' question sets under neutral labels in a
seeded random order, the key in a separate file, for you to rank. With Langfuse keys set, every setup x repeat x arm is
one trace (environment "eval", tagged `arm:A|B|C`, one session per run) holding the retrieval step, each question's
full prompt and reply, and its keyword scores. Rank the sheet before opening those traces: they name the arm.

U5n: `--arms A,P` (or A with J, F, N) runs the 19 setups grouped by input case (with a job description, both, résumé
only, neither) and writes a fourth file, `<sheet>.groups.json`, so ranking prints a verdict per input case.

U5d: `--arms S,O` runs the 14 setups that have a job description and/or a résumé (the neither case keeps its prompt, so
it is not ranked): S is what the app ships after U5n, O is the same with the topic-order prompts (interviewer_v11 for a
job description alone, interviewer_v12 for a résumé). Ranking prints which prompt each input case keeps.

**Ranking** reads that sheet back once filled in and reports how often each arm ranked first: the main quality signal,
because the rule metrics are gameable.

These cost real calls (embeddings and LLM) and need the pgvector database with the corpus ingested; they never run in
`uv run pytest`. The pure parts below are unit-tested.
"""

import argparse
import functools
import itertools
import json
import random
import re
import time
import uuid
from collections import Counter
from collections.abc import Callable, Collection, Mapping, Sequence
from pathlib import Path
from statistics import mean
from typing import Any, Literal, NamedTuple

from pydantic import BaseModel, ConfigDict, Field, TypeAdapter
from sqlalchemy.exc import SQLAlchemyError

from app.ai.ai_config import ai_settings
from app.ai.embeddings.embeddings_contract import Embedder, EmbeddingKind
from app.ai.evals.evals_runs import (
    Score,
    final_line,
    git_commit,
    notes_fingerprint,
    run_cases,
    run_description,
    run_metadata,
    run_name,
    run_stamp,
)
from app.ai.llm.llm_chat import ChatModel, complete_chat
from app.ai.llm.llm_contract import LLMError
from app.ai.prompts.prompts_context import ContextManager
from app.ai.prompts.prompts_registry import prompt_registry
from app.ai.tracing.tracing_tracer import ExperimentRun, Tracer
from app.modules.interviews.ai.context.interviews_context import (
    CONTEXT_MANAGER,
    InterviewerInputs,
    build_context_manager,
)
from app.modules.interviews.ai.reply.interviews_reply import (
    InvalidReplyError,
    parse_interviewer_reply,
    parse_streamed_reply,
    split_header,
)
from app.modules.interviews.constants.interviews_constants import (
    GENERAL_ROLE,
    INTERVIEWER_STREAM_TASK,
    INTERVIEWER_TASK,
    MODULE_DIR,
    RETRIEVAL_MIN_SIMILARITY,
    RETRIEVAL_PROFILE_SLOTS,
    RETRIEVAL_TOP_K,
    RETRIEVAL_TOP_K_BY_INPUT,
    InputCase,
    InterviewType,
    JobRole,
    Level,
)
from app.modules.interviews.repositories.interviews_knowledge_repository import (
    KnowledgeRepository,
)
from app.modules.interviews.services.interviews_retrieval_service import (
    RetrievalService,
)
from app.modules.interviews.tooling.evals.interviews_profile_eval_metrics import (
    ArmProfileSummary,
    ProfileRow,
    SetupFacts,
    injection_ignored,
    presumption_hits,
    profile_only_mention_share,
    profile_summary,
)
from app.modules.interviews.tooling.evals.interviews_type_evals import (
    SheetEntry,
    type_sheet_base,
    write_run_sheet,
)
from app.modules.interviews.utils.interviews_knowledge_utils import (
    ReferenceNote,
    input_case,
    pick_filter_notes,
    query_text,
)
from app.modules.interviews.utils.interviews_plan_utils import (
    PlannedQuestion,
    plan_questions,
)
from app.modules.interviews.utils.interviews_profile_utils import (
    profile_items,
    profile_query_text,
)
from app.modules.interviews.utils.interviews_utils import QuestionTurn
from app.modules.profile.schemas.profile_schema import CandidateProfile

RETRIEVAL_CASES_PATH = MODULE_DIR / "data" / "retrieval_eval_cases.json"
RETRIEVAL_POSTINGS_PATH = MODULE_DIR / "data" / "retrieval_eval_postings.json"
# Role and level cells no note fits: [{"role", "level", "reason"}]. A listed cell needs no case (and is U5b's list).
RETRIEVAL_GAPS_PATH = MODULE_DIR / "data" / "retrieval_eval_gaps.json"
GENERATION_KEYWORDS_PATH = MODULE_DIR / "data" / "generation_eval_keywords.json"
GENERATION_PROFILES_PATH = MODULE_DIR / "data" / "generation_eval_profiles.json"
RETRIEVAL_DATASET = "interviews-eval/retrieval"
GENERATION_DATASET = "interviews-eval/generation"
RAG_TASKS = ("retrieval", "generation", "ranking")
# A no notes (v5), B filter notes (v7), C vector notes (v7): the 8a arms. D: v8 with the setup's synthetic profile and
# the same job-description notes as C (the prompt change only). E: v8, profile, and quota-merged notes (prompt and
# query). 8d runs `--arms C,D,E`; without --arms the run is today's A, B, C.
# U5n adds P (notes on: 6 for every case, the app before U5n shipped), J (P's notes, "JD leads" prompts), F (3 notes) and
# N (P with no notes when a job description is given). They run on the grouped setups (load_grouped_setups), only with A, whose
# meaning there is "no notes, the résumé when the setup has one".
ALL_ARMS = ("A", "B", "C", "D", "E", "P", "J", "F", "N", "S", "O", "R", "Z")
DEFAULT_ARMS = ("A", "B", "C")
PROFILE_ARMS = frozenset({"D", "E"})
U5N_ARMS = frozenset({"P", "J", "F", "N"})
# U5d: S is the app after U5n (its retrieval counts and routed prompts), O is S with the topic-order prompts pinned, and
# R (added after the review found v12 stating résumé items as facts) is v13 on the résumé setups only. They run only
# with each other, on the setups that have a job description and/or a résumé.
U5D_ARMS = frozenset({"S", "O", "R"})
GROUPED_ARMS = U5N_ARMS | U5D_ARMS
# The arms whose retrieval gets the résumé's query, as the app does for an interview that opted in.
PROFILE_QUERY_ARMS = frozenset({"E"}) | GROUPED_ARMS


class PinnedPrompts(NamedTuple):
    """Versions an arm pins on the stream route's variants; None leaves a variant on its registry route."""

    plain: str | None = None
    notes: str | None = None
    profile: str | None = None


# Arm J pins these on the stream route: the notes variant, then the profile variant (U5n Step 5).
JD_LEADS_PROMPTS = ("interviewer_v9", "interviewer_v10")
# Arm S: what the app sent after U5n and before U5d shipped v12 (2026-12-06). Pinned, so S stays the baseline of the topic-order
# comparison after the routes move; the older arms follow the routes, so their profile variant now sends v12.
SHIPPED_BEFORE_U5D = PinnedPrompts(plain="interviewer_v5", notes="interviewer_v7", profile="interviewer_v8")
# Arm O: v11 for a job description alone (the plain variant), v12 for a résumé (the profile variant); neither is unchanged.
TOPIC_ORDER_PROMPTS = PinnedPrompts(plain="interviewer_v11", profile="interviewer_v12")
# Arm R: v13 (v12 with a stricter "never state a listed item as a fact" rule) for a résumé; the plain variant stays v5, as in S.
STRICT_RESUME_PROMPTS = PinnedPrompts(plain="interviewer_v5", profile="interviewer_v13")
_U5D_PINS = {"S": SHIPPED_BEFORE_U5D, "O": TOPIC_ORDER_PROMPTS, "R": STRICT_RESUME_PROMPTS}
# AF1: Z is A on the prompts the app sent before AF1 (no question types), so A (typed) and Z are the before/after pair.
# Like the U5d arms it is pinned: a pinned arm gets no type line in its status block (those prompts don't know it).
BEFORE_AF1 = PinnedPrompts(plain="interviewer_v5", notes="interviewer_v7", profile="interviewer_v12")
# The notes count per input case of the notes arms. NOTES_ON is 6 for every case, the app before U5n shipped notes off
# with a job description or a résumé: B-E, P and J keep measuring "notes on", so a re-run reproduces the fresh sheet.
# F and N change it; each is what would ship if kept, so a kept arm becomes a constant change.
NOTES_ON: dict[InputCase, int] = {case: RETRIEVAL_TOP_K for case in InputCase}
U5N_COUNTS: dict[str, dict[InputCase, int]] = {  # holds the U5d arms S and O too: the name predates them
    "F": {case: 3 for case in InputCase},
    "N": NOTES_ON | {InputCase.jd: 0, InputCase.jd_resume: 0},
    # U5d: S and O use the counts the app ships (no notes with a job description or a résumé), so only the prompt differs.
    "S": dict(RETRIEVAL_TOP_K_BY_INPUT),
    "O": dict(RETRIEVAL_TOP_K_BY_INPUT),
    "R": dict(RETRIEVAL_TOP_K_BY_INPUT),
}
# What each arm sends, from the stream route (the generation eval runs the streamed turn).
_REGISTRY = prompt_registry()
_ARM_VARIANTS = {"A": "plain", "B": "notes", "C": "notes", "D": "profile", "E": "profile"}
ARM_PROMPTS = {arm: _REGISTRY.route("interviews/interviewer_stream", variant) for arm, variant in _ARM_VARIANTS.items()}
ARM_PROMPTS["Z"] = BEFORE_AF1.plain or ""
# `--blocking`: the same arms on the JSON writer (the blocking answer route): v4, v7_json, v8_json.
BLOCKING_ARM_PROMPTS = {
    arm: _REGISTRY.route("interviews/interviewer_turn", variant) for arm, variant in _ARM_VARIANTS.items()
}


def u5n_arm_prompts(arm: str) -> dict[str, str]:
    """What a grouped arm sends on the stream route, chosen per write as the app does: the plain version without notes or
    a résumé, the notes version with notes only, the profile version with a résumé (notes or not). `interviewer` is the
    version the arm's run is named after. S and O send fixed versions (before U5d, and the topic order); the rest the
    routed ones."""
    stream = "interviews/interviewer_stream"
    if pins := _U5D_PINS.get(arm):
        assert pins.plain and pins.profile
        return {
            "interviewer": pins.profile if arm == "R" else pins.plain,
            "interviewer_plain": pins.plain,
            "interviewer_profile": pins.profile,
        }
    plain = _REGISTRY.route(stream, "plain")
    notes, profile = (
        JD_LEADS_PROMPTS
        if arm == "J"
        else (_REGISTRY.route(stream, "notes"), _REGISTRY.route(stream, "profile"))
    )
    return {
        "interviewer": plain if arm == "A" else notes,
        "interviewer_plain": plain,
        "interviewer_profile": profile,
    }


def _arm_pins(arm: str) -> PinnedPrompts | None:
    """The versions an arm pins; None sends what the registry routes."""
    if arm == "J":
        return PinnedPrompts(notes=JD_LEADS_PROMPTS[0], profile=JD_LEADS_PROMPTS[1])
    if arm == "Z":
        return BEFORE_AF1
    return _U5D_PINS.get(arm)


def _grouped_for(arms: Sequence[str]) -> dict[str, GroupedSetup]:
    """The grouped setups an arm set runs on; empty for the older arms (they keep their own setups). The U5d arms leave
    out the neither case: its prompt is unchanged, so there is nothing to rank."""
    if not GROUPED_ARMS & set(arms):
        return {}
    setups = load_grouped_setups()
    if "R" in arms:  # v13 only changes the résumé prompt, so only the résumé setups can tell the arms apart
        setups = [s for s in setups if s.group in (InputCase.jd_resume, InputCase.resume)]
    elif U5D_ARMS & set(arms):
        setups = [s for s in setups if s.group != InputCase.neither]
    return {s.case.id: s for s in setups}


# Neutral sheet labels, one per arm in the run, in a seeded random order per setup.
LABELS = ("X", "Y", "Z", "V", "W")
_COUNT_WORDS = {2: "two", 3: "three", 4: "four", 5: "five"}
RECALL_K = 5
# The filter-only baseline is random by design; averaging over a fixed set of orderings makes it comparable run to run.
BASELINE_SEEDS = [uuid.UUID(int=seed) for seed in range(1, 21)]
SWEEP_THRESHOLDS = [0.0, 0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8]
# Every simulated answer is the same neutral one, so the questions differ only because of the arm.
CANNED_ANSWER = "I would start from the requirements, compare two options, and explain the trade-off I chose."
MIN_CASES = 15
REQUIRED_KINDS = {"synonym": 3, "vague": 1, "role_boundary": 1}
# U5a: a query that covers several topics must be able to score more than one right note (22 of 26 had a single one).
MIN_MULTI_NOTE_CASES = 8
# The notes-vs-no-notes verdict needs at least this many setups ranked; fewer is no verdict, not a smaller sheet.
MIN_RANKED_SETUPS = 8
# U5a: production embeds the summary of a messy real posting; the eval needs enough of them, from enough roles.
MIN_POSTINGS = 8
MIN_POSTING_ROLES = 6
# A heuristic, not a parser: an email address, or a phone number written in groups (so "2020-2024" and salaries pass).
_CONTACT = re.compile(
    r"[\w.+-]+@[\w-]+\.[\w.-]+"
    r"|\+\d{8,}"
    r"|(?:\+\d{1,3}[\s.-]?)?(?:\(\d{2,4}\)|\d{2,4})[\s.-]\d{3,4}[\s.-]\d{3,4}"
)


CaseKind = Literal[
    "plain",
    "synonym",
    "vague",
    "role_boundary",
    "profile",
    "hard_negative",
    "posting_raw",
    "posting_summary",
]
# note_key -> (roles, levels) as the notes declare them (GENERAL_ROLE counts for every role): what the case-set rules
# read, so the same rules run on the shipped files in tests and on the database's active chunks at eval time.
NotePools = Mapping[str, tuple[Sequence[str], Sequence[str]]]
# A profile case's query is a candidate's short items, as profile_query_text writes them (resume-aware-interview).
PROFILE_CASE_KIND = "profile"
PROFILE_ITEM_MAX_LENGTH = 40
PROFILE_ITEM_MAX_WORDS = 4


class RetrievalCase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str
    # synonym: names a competency in other words; vague: says little; role_boundary: sits between two roles.
    kind: CaseKind
    role: JobRole
    level: Level
    query: str
    expected: list[str] = Field(min_length=1)
    # hard_negative only: notes in the same role and level pool that look similar but are wrong; the case passes
    # when the expected note ranks above all of them.
    distractor: list[str] = []


class Posting(BaseModel):
    """A real public job ad kept in `retrieval_eval_postings.json`. It gives two cases: the raw text (what production
    embeds when there is no summary) and the saved summary (what it embeds otherwise). The summary comes from the
    real summary prompt, run by `interviews_posting_summaries`, with the prompt version and model it recorded."""

    model_config = ConfigDict(extra="forbid")

    id: str
    role: JobRole
    level: Level
    expected: list[str] = Field(min_length=1)
    text: str
    summary: str | None = None
    summary_prompt: str | None = None
    summary_model: str | None = None


def posting_cases(postings: Sequence[Posting]) -> list[RetrievalCase]:
    """The raw case of every posting, and the summary case of each posting that has a saved summary."""
    cases: list[RetrievalCase] = []
    for p in postings:
        cases.append(_posting_case(p, "raw", p.text))
        if p.summary:
            cases.append(_posting_case(p, "summary", p.summary))
    return cases


def _posting_case(p: Posting, which: Literal["raw", "summary"], query: str) -> RetrievalCase:
    kind: CaseKind = "posting_raw" if which == "raw" else "posting_summary"
    return RetrievalCase(
        id=f"{p.id}-{which}",
        kind=kind,
        role=p.role,
        level=p.level,
        query=query,
        expected=p.expected,
    )


class SheetError(Exception):
    """The grading file can't be read; the message starts with the line and gives the reason."""


class Sheet(NamedTuple):
    text: str
    # setup id -> {label: arm}; kept apart from the sheet so the ranking stays blind.
    key: dict[str, dict[str, str]]
    # Setups where an arm failed to produce a full question set (left out, counted).
    excluded: list[str]


# Your 1-to-5 rating of one question set: fit, relevance (None for "-"), variety, specificity.
Rating = tuple[int, int | None, int, int]
RATING_NAMES = ("human_fit", "human_relevance", "human_variety", "human_specificity")


class RankingReport(NamedTuple):
    first: dict[str, int]
    graded: int
    # setup id -> labels best first; and, when filled in, each set's rating and note (setup -> label -> value).
    rankings: dict[str, list[str]]
    ratings: dict[str, dict[str, Rating]]
    notes: dict[str, dict[str, str]]


class Verdict(NamedTuple):
    outcome: Literal["shown", "not shown", "no verdict"]
    message: str


def ranking_verdict(report: RankingReport) -> Verdict:
    """Do the notes help? Shown only when the notes arm (C) was ranked first in strictly more setups than the no-notes
    arm (A). A tie counts as not shown. Fewer than MIN_RANKED_SETUPS ranked setups, or A or C missing from the sheet,
    gives no verdict: the missing setups are re-run instead."""
    if "A" not in report.first or "C" not in report.first:
        return Verdict("no verdict", "arms A and C must both be on the sheet")
    if report.graded < MIN_RANKED_SETUPS:
        return Verdict(
            "no verdict",
            f"{report.graded} ranked setups; at least {MIN_RANKED_SETUPS} are needed (re-run the left-out setups)",
        )
    counts = f"notes arm C first in {report.first['C']}, no-notes arm A first in {report.first['A']}, of {report.graded} setups"
    if report.first["C"] > report.first["A"]:
        return Verdict("shown", f"shown: {counts}")
    return Verdict("not shown", f"not shown: {counts}")


# U5n: the fewest ranked setups each input case needs for its own verdict (EC7, EC14).
MIN_GROUP_RANKED = {
    InputCase.jd: 6,
    InputCase.jd_resume: 2,
    InputCase.resume: 3,
    InputCase.neither: 3,
}


class GroupVariety(NamedTuple):
    """A group's topic variety: per arm, the mean over its setups of the distinct competencies the main questions hit
    across all repeats; and A's noise margin, the mean spread between A's repeats (None with a single repeat)."""

    mean: dict[str, float]
    margin: float | None


class GroupVerdict(NamedTuple):
    outcome: Literal[
        "shown",
        "not shown",
        "notes stay",
        "notes off",
        "check passes",
        "check fails",
        "no verdict",
    ]
    message: str


def variety_summary(
    groups: Mapping[str, str],
    competencies: Mapping[str, Mapping[str, Sequence[Sequence[str]]]],
) -> dict[str, GroupVariety]:
    """`groups`: setup -> input case; `competencies`: arm -> setup -> each repeat's competencies (the sidecar).
    Topic variety rewards an arm whose questions reach more competencies; A's margin is how much A alone moves between
    repeats, so a difference smaller than it is noise, not a real gain."""
    members: dict[str, list[str]] = {}
    for setup, group in groups.items():
        members.setdefault(group, []).append(setup)
    summary: dict[str, GroupVariety] = {}
    for group, setups in members.items():
        means = {
            arm: mean(len(set().union(*map(set, per_setup[s]))) for s in present)
            for arm, per_setup in competencies.items()
            if (present := [s for s in setups if s in per_setup])
        }
        a_runs = [competencies.get("A", {}).get(s, []) for s in setups]
        margin = (
            mean(max(map(len, runs)) - min(map(len, runs)) for runs in a_runs)
            if all(len(runs) >= 2 for runs in a_runs)
            else None
        )
        summary[group] = GroupVariety(means, margin)
    return summary


def group_verdicts(
    firsts: Mapping[str, str],
    groups: Mapping[str, str],
    variety: Mapping[str, GroupVariety],
    *,
    arm: str,
) -> dict[str, GroupVerdict]:
    """One verdict per input case for a sheet of A against one notes arm; `firsts` maps each ranked setup to the arm
    ranked first. With a job description the notes arm must be first in strictly more setups (a tie is not shown).
    Résumé only and neither keep the notes unless A is first in strictly more setups and the notes don't beat A's
    variety by more than A's margin. Job description + résumé only checks that the with-JD decision's arm is first
    there at least as often as the other; otherwise those interviews keep today's 4 + 2 notes."""
    verdicts = {case.value: _group_verdict(case, firsts, groups, variety, arm) for case in InputCase if case != InputCase.jd_resume}
    verdicts[InputCase.jd_resume.value] = _check_verdict(firsts, groups, arm, verdicts[InputCase.jd.value])
    return {case.value: verdicts[case.value] for case in InputCase}


class TopicOrderVerdict(NamedTuple):
    outcome: Literal["ship", "keep", "no verdict"]
    message: str


def topic_order_verdicts(
    firsts: Mapping[str, str], groups: Mapping[str, str], *, arm: str = "O", baseline: str = "S"
) -> dict[str, TopicOrderVerdict]:
    """U5d: which input cases keep the topic-order prompt, from the blind ranking of `arm` (the topic order) against
    `baseline` (what U5n ships); `firsts` maps each ranked setup to the arm ranked first. A job description alone
    (prompt v11) is decided on its own: the topic order must be first in strictly more setups (a tie keeps the
    baseline). A résumé, with or without a job description, shares one prompt (v12), so those two cases are decided
    together: the topic order must be first in strictly more of the pooled setups and not behind in either case.
    The neither case is not ranked: its prompt is unchanged."""

    def tally(group: InputCase) -> tuple[int, int, int]:
        ranked = [first for setup, first in firsts.items() if groups.get(setup) == group]
        return len(ranked), ranked.count(arm), ranked.count(baseline)

    def counts(ranked: int, won: int, lost: int) -> str:
        return f"{arm} first in {won}, {baseline} first in {lost}, of {ranked} ranked setups"

    def too_few(group: InputCase, ranked: int) -> str:
        return f"{ranked} ranked {group.value} setups; at least {MIN_GROUP_RANKED[group]} are needed (re-run the left-out setups)"

    ranked, won, lost = tally(InputCase.jd)
    if ranked < MIN_GROUP_RANKED[InputCase.jd]:
        verdicts = {InputCase.jd.value: TopicOrderVerdict("no verdict", f"no verdict: {too_few(InputCase.jd, ranked)}")}
    elif won > lost:
        verdicts = {InputCase.jd.value: TopicOrderVerdict("ship", f"ship v11: {counts(ranked, won, lost)}")}
    else:
        verdicts = {InputCase.jd.value: TopicOrderVerdict("keep", f"keep v5: {counts(ranked, won, lost)}")}

    cases = (InputCase.jd_resume, InputCase.resume)
    tallies = {case: tally(case) for case in cases}
    short = [case for case in cases if tallies[case][0] < MIN_GROUP_RANKED[case]]
    if short:
        message = "no verdict: " + "; ".join(too_few(case, tallies[case][0]) for case in short)
        outcome = TopicOrderVerdict("no verdict", message)
    else:
        pool = tuple(sum(t[i] for t in tallies.values()) for i in range(3))
        behind = [case.value for case in cases if tallies[case][1] < tallies[case][2]]
        detail = f"{counts(*pool)}; " + ", ".join(f"{case.value}: {tallies[case][1]} v {tallies[case][2]}" for case in cases)
        if pool[1] > pool[2] and not behind:
            outcome = TopicOrderVerdict("ship", f"ship v12: {detail}")
        elif behind:
            outcome = TopicOrderVerdict("keep", f"keep v8: {', '.join(behind)} is behind; {detail}")
        else:
            outcome = TopicOrderVerdict("keep", f"keep v8: {detail}")
    return {**verdicts, **{case.value: outcome for case in cases}}


def _tally(firsts: Mapping[str, str], groups: Mapping[str, str], group: str, arm: str) -> tuple[int, int, int, str]:
    ranked = [first for setup, first in firsts.items() if groups.get(setup) == group]
    notes, a = ranked.count(arm), ranked.count("A")
    return len(ranked), notes, a, f"{arm} first in {notes}, A first in {a}, of {len(ranked)} ranked setups"


def _too_few(group: InputCase, ranked: int) -> GroupVerdict | None:
    if ranked >= MIN_GROUP_RANKED[group]:
        return None
    return GroupVerdict(
        "no verdict",
        f"no verdict: {ranked} ranked setups; at least {MIN_GROUP_RANKED[group]} are needed (re-run the left-out setups)",
    )


def _group_verdict(
    group: InputCase,
    firsts: Mapping[str, str],
    groups: Mapping[str, str],
    variety: Mapping[str, GroupVariety],
    arm: str,
) -> GroupVerdict:
    ranked, notes, a, counts = _tally(firsts, groups, group, arm)
    if too_few := _too_few(group, ranked):
        return too_few
    if group == InputCase.jd:
        return GroupVerdict("shown", f"shown: {counts}") if notes > a else GroupVerdict("not shown", f"not shown: {counts}")
    found = variety.get(group)
    gain = None if found is None else found.mean.get(arm, 0.0) - found.mean.get("A", 0.0)
    margin = None if found is None else found.margin
    detail = f"{counts}; variety {arm} minus A {'-' if gain is None else f'{gain:+.2f}'}, A's margin {'-' if margin is None else f'{margin:.2f}'}"
    if a <= notes:
        return GroupVerdict("notes stay", f"notes stay: {detail}")
    if gain is None or margin is None:
        return GroupVerdict("no verdict", f"no verdict: A wins, and the variety rule needs A's margin from 2 repeats; {detail}")
    if gain > margin:
        return GroupVerdict("notes stay", f"notes stay (A first more often, but the notes add variety): {detail}")
    return GroupVerdict("notes off", f"notes off: {detail}")


def _check_verdict(
    firsts: Mapping[str, str], groups: Mapping[str, str], arm: str, with_jd: GroupVerdict
) -> GroupVerdict:
    ranked, notes, a, counts = _tally(firsts, groups, InputCase.jd_resume, arm)
    if too_few := _too_few(InputCase.jd_resume, ranked):
        return too_few
    if with_jd.outcome not in ("shown", "not shown"):
        return GroupVerdict("no verdict", f"no verdict: no with-JD decision to check; {counts}")
    decided, other = (notes, a) if with_jd.outcome == "shown" else (a, notes)
    decided_arm = arm if with_jd.outcome == "shown" else "A"
    if decided >= other:
        return GroupVerdict(
            "check passes", f"check passes: the with-JD decision (arm {decided_arm}) applies here too; {counts}"
        )
    return GroupVerdict("check fails", f"check fails: interviews with both keep today's 4 + 2 notes (EC13); {counts}")


class WrittenQuestion(NamedTuple):
    # None when the reply broke the format or rules (the live app would fail the turn).
    question: str | None
    prompt_tokens: int | None


class ArmSummary(NamedTuple):
    questions: int
    valid: int
    distinct_competencies: float
    skill_coverage: float | None
    prompt_tokens: float
    start_ms: float


# --- retrieval metrics ---


def recall_at_k(
    ranked: Sequence[str], expected: Collection[str], k: int = RECALL_K
) -> float:
    return len(set(ranked[:k]) & set(expected)) / len(expected)


def reciprocal_rank(ranked: Sequence[str], expected: Collection[str]) -> float:
    return next(
        (
            1 / position
            for position, key in enumerate(ranked, start=1)
            if key in expected
        ),
        0.0,
    )


def filter_baseline(
    eligible: Sequence[str],
    expected: Collection[str],
    seeds: Sequence[uuid.UUID],
    *,
    k: int = RECALL_K,
) -> tuple[float, float]:
    """What filter mode alone would score: recall@k and reciprocal rank averaged over fixed seeded orderings."""
    orderings = [pick_filter_notes(eligible, seed, len(eligible)) for seed in seeds]
    return mean(recall_at_k(o, expected, k) for o in orderings), mean(
        reciprocal_rank(o, expected) for o in orderings
    )


def threshold_sweep(
    scored: Sequence[Sequence[tuple[str, float]]],
    expected: Sequence[Collection[str]],
    thresholds: Sequence[float],
    *,
    k: int = RECALL_K,
) -> list[tuple[float, float, float]]:
    """(threshold, mean recall@k, mean notes kept) per threshold: a higher threshold drops weak matches, and with
    them, sometimes, right ones."""
    rows = []
    for threshold in thresholds:
        kept = [
            [key for key, score in ranking if score >= threshold] for ranking in scored
        ]
        rows.append(
            (
                threshold,
                mean(
                    recall_at_k(keys, want, k)
                    for keys, want in zip(kept, expected, strict=True)
                ),
                mean(min(len(keys), k) for keys in kept),
            )
        )
    return rows


def case_set_problems(
    cases: Sequence[RetrievalCase],
    *,
    pools: NotePools | None = None,
    gaps: Collection[tuple[JobRole, Level]] = (),
    postings: Sequence[Posting] | None = None,
) -> list[str]:
    """What is wrong with the labelled set, one message each (empty = fine). With `pools` the coverage rules run too:
    every role and level cell has a job-description case, or is a listed gap (a cell no note fits). With `postings`
    the posting rules run: enough of them, from enough roles, each with its saved summary, none with contact details."""
    problems = []
    if len(cases) < MIN_CASES:
        problems.append(
            f"{len(cases)} labelled queries; at least {MIN_CASES} are needed"
        )
    for kind, needed in REQUIRED_KINDS.items():
        found = sum(c.kind == kind for c in cases)
        if found < needed:
            problems.append(f"{found} {kind} queries; at least {needed} are needed")
    ids = [c.id for c in cases]
    problems += [
        f"duplicate case id {i!r}" for i in sorted({i for i in ids if ids.count(i) > 1})
    ]
    problems += [
        f"profile case {c.id!r}: the query must be short items (two or more, comma-separated, no sentences)"
        for c in cases
        if c.kind == PROFILE_CASE_KIND and not _is_short_items(c.query)
    ]
    if pools is not None:
        covered = {(c.role, c.level) for c in cases if c.kind != PROFILE_CASE_KIND}
        problems += [
            f"no case for {role.value}/{level.value} (add one, or list the cell as a gap)"
            for role in JobRole
            for level in Level
            if (role, level) not in covered and (role, level) not in gaps
        ]
        problems += [
            f"no hard negative for {role.value}"
            for role in JobRole
            if not any(c.kind == "hard_negative" and c.role == role for c in cases)
        ]
        multi = sum(len(c.expected) > 1 for c in cases)
        if multi < MIN_MULTI_NOTE_CASES:
            problems.append(
                f"{multi} cases with more than one expected note; at least {MIN_MULTI_NOTE_CASES} are needed"
            )
        for c in cases:
            problems += _label_problems(c, pools)
    if postings is not None:
        problems += _posting_problems(postings)
    return problems


def _posting_problems(postings: Sequence[Posting]) -> list[str]:
    problems = []
    if len(postings) < MIN_POSTINGS:
        problems.append(
            f"{len(postings)} postings; at least {MIN_POSTINGS} are needed"
        )
    roles = {p.role for p in postings}
    if len(roles) < MIN_POSTING_ROLES:
        problems.append(
            f"postings from {len(roles)} role(s); at least {MIN_POSTING_ROLES} roles are needed"
        )
    for p in postings:
        if not (p.summary and p.summary_prompt and p.summary_model):
            problems.append(
                f"posting {p.id!r}: no saved summary with its prompt version and model "
                "(run interviews_posting_summaries)"
            )
        for name, text in (("text", p.text), ("summary", p.summary or "")):
            if _CONTACT.search(text):
                problems.append(
                    f"posting {p.id!r}: the {name} has contact details (an email address or phone number); remove them"
                )
    return problems


def _label_problems(case: RetrievalCase, pools: NotePools) -> list[str]:
    """Every expected and distractor note exists and is eligible for the case's role and level; a hard negative has a
    distractor, and the distractor is not also expected."""
    where = f"case {case.id!r} ({case.role.value}/{case.level.value})"
    eligible = {
        key
        for key, (roles, levels) in pools.items()
        if (case.role.value in roles or GENERAL_ROLE in roles) and case.level in levels
    }
    problems = []
    if case.kind == "hard_negative" and not case.distractor:
        problems.append(f"{where}: a hard negative must name a distractor")
    for label, keys in (("expected", case.expected), ("distractor", case.distractor)):
        for key in keys:
            if key not in pools:
                problems.append(f"{where}: {label} {key!r} is an unknown note")
            elif key not in eligible:
                problems.append(
                    f"{where}: {label} {key!r} is not eligible for this role and level"
                )
    problems += [
        f"{where}: distractor {key!r} is also an expected note"
        for key in case.distractor
        if key in case.expected
    ]
    return problems


def _is_short_items(query: str) -> bool:
    items = [item.strip() for item in query.split(",")]
    return len(items) >= 2 and all(
        item
        and len(item) <= PROFILE_ITEM_MAX_LENGTH
        and len(item.split()) <= PROFILE_ITEM_MAX_WORDS
        and not item.endswith((".", "?", "!"))
        for item in items
    )


# --- generation metrics ---


def competencies_of(question: str, keywords: Mapping[str, Sequence[str]]) -> set[str]:
    text = question.lower()
    return {
        name
        for name, words in keywords.items()
        if any(word.lower() in text for word in words)
    }


def skill_coverage(questions: Sequence[str], skills: Sequence[str]) -> float | None:
    """The share of the job description's skills that at least one question mentions; None without listed skills."""
    if not skills:
        return None
    text = " ".join(questions).lower()
    return sum(skill.lower() in text for skill in skills) / len(skills)


def simulate_main_questions(
    chat_model: ChatModel,
    *,
    role: JobRole,
    level: Level,
    interview_type: InterviewType,
    question_count: int,
    job_description: str | None,
    notes: Sequence[ReferenceNote],
    max_tokens: int,
    profile: CandidateProfile | None = None,
    blocking: bool = False,
    pinned: PinnedPrompts | None = None,
    planned: Sequence[PlannedQuestion] | None = None,
) -> list[WrittenQuestion]:
    """One interview's main questions through the streamed writer's text format (the arm's prompt: v5, v7, or v8 with
    a profile), with a canned neutral answer between them and no decide call or follow-ups. `blocking` writes them
    with the JSON writer instead (v4, v7_json, v8_json), parsed as the blocking answer route parses them. `pinned`
    replaces the stream route's plain, notes and profile variants (U5n arm J, U5d arm O). Each call
    goes through the app's chat model and call helper (U3b1), one blocking call per question in both modes. `planned`
    (AF1) is the app's plan for this interview: question n gets entry n in its status block; None sends no type."""
    task = INTERVIEWER_TASK if blocking else INTERVIEWER_STREAM_TASK
    manager = CONTEXT_MANAGER if pinned is None else _pinned_context(pinned)
    turns: list[QuestionTurn] = []
    written: list[WrittenQuestion] = []
    for index in range(question_count):
        inputs = InterviewerInputs(
            role,
            level,
            interview_type,
            question_count,
            job_description,
            turns,
            reference_notes=notes,
            candidate_profile=profile,
            planned=planned[index] if planned else None,
        )
        built = manager.build(task, inputs)
        try:
            result = complete_chat(
                chat_model,
                built.prompt,
                built.inputs,
                max_tokens=max_tokens,
                budget_seconds=ai_settings.llm.total_budget_seconds,
                labels={"task": task, "prompt_version": built.prompt_version},
            )
        except LLMError:
            written.append(WrittenQuestion(None, None))
            continue
        earlier = [t.question for t in turns]
        try:
            if blocking:
                reply = parse_interviewer_reply(
                    result.text,
                    interview_type=interview_type,
                    earlier_questions=earlier,
                )
            else:
                header = split_header(result.text, final=True)
                assert header is not None
                reply = parse_streamed_reply(
                    header.text,
                    interview_type=interview_type,
                    earlier_questions=earlier,
                    category=header.category,
                )
        except InvalidReplyError:
            written.append(WrittenQuestion(None, result.prompt_tokens))
            continue
        written.append(WrittenQuestion(reply.question, result.prompt_tokens))
        turns.append(QuestionTurn(reply.question, reply.category, CANNED_ANSWER))
    return written


def _eval_session_id(case: Any, repeat: int) -> uuid.UUID:
    """The session id of a setup's interview in one repeat: the retrieval seed and the AF1 plan both come from it."""
    return uuid.uuid5(uuid.NAMESPACE_URL, f"{case.id}/{repeat}")


def _arm_plan(arm: str, case: Any, session_id: uuid.UUID) -> list[PlannedQuestion] | None:
    """The app's plan of a setup's questions, for the arms on the AF1 prompts; a pinned arm gets none (its prompts
    don't know the type line, so it is the "before" side of the comparison)."""
    if _arm_pins(arm) is not None:
        return None
    return plan_questions(case.setup.interview_type, case.setup.question_count, session_id)


@functools.cache
def _pinned_context(pins: PinnedPrompts) -> ContextManager:
    # Built once per set of pins: prompt files are read when a context manager is built.
    return build_context_manager(
        stream_plain_version=pins.plain,
        stream_notes_version=pins.notes,
        stream_profile_version=pins.profile,
    )


def run_scores(
    run: Sequence[WrittenQuestion],
    keywords: Mapping[str, Sequence[str]],
    skills: Sequence[str],
) -> list[tuple[str, float]]:
    """One interview's keyword scores, for its Langfuse trace: the same rules the arm summary averages."""
    questions = [w.question for w in run if w.question]
    scores = [
        ("valid_share", len(questions) / len(run) if run else 0.0),
        (
            "distinct_competencies",
            float(len(set().union(*(competencies_of(q, keywords) for q in questions)))),
        ),
    ]
    coverage = skill_coverage(questions, skills)
    if coverage is not None:
        scores.append(("skill_coverage", coverage))
    return scores


def summarize_arm(
    interviews: Sequence[Sequence[WrittenQuestion]],
    keywords: Mapping[str, Sequence[str]],
    *,
    skills: Sequence[Sequence[str]],
    start_ms: Sequence[float],
) -> ArmSummary:
    valid = [[w.question for w in run if w.question] for run in interviews]
    coverages = [
        c
        for qs, s in zip(valid, skills, strict=True)
        if (c := skill_coverage(qs, s)) is not None
    ]
    tokens = [
        w.prompt_tokens
        for run in interviews
        for w in run
        if w.prompt_tokens is not None
    ]
    return ArmSummary(
        questions=sum(len(run) for run in interviews),
        valid=sum(len(qs) for qs in valid),
        distinct_competencies=mean(
            len(set().union(*(competencies_of(q, keywords) for q in qs)))
            for qs in valid
        ),
        skill_coverage=mean(coverages) if coverages else None,
        prompt_tokens=mean(tokens) if tokens else 0.0,
        start_ms=mean(start_ms) if start_ms else 0.0,
    )


# --- the blind sheet ---


def parse_arms(text: str) -> tuple[str, ...]:
    """`--arms`: comma-separated arm letters (any case), at least two (a ranking compares sets), each once; returned in
    A-E order so runs and sheets read the same whatever order was typed."""
    parts = [part.strip().upper() for part in text.split(",")]
    unknown = [part for part in parts if part not in ALL_ARMS]
    if unknown:
        raise argparse.ArgumentTypeError(
            f"unknown arm(s) {unknown}; choose from {', '.join(ALL_ARMS)}"
        )
    if len(set(parts)) != len(parts):
        raise argparse.ArgumentTypeError("an arm is listed twice")
    if len(parts) < 2:
        raise argparse.ArgumentTypeError("pick at least two arms to compare")
    if U5N_ARMS & set(parts) and set(parts) - U5N_ARMS - {"A"}:
        raise argparse.ArgumentTypeError(
            "the U5n arms P, J, F, N run only with A and each other (on the grouped setups)"
        )
    if U5D_ARMS & set(parts) and not set(parts) <= U5D_ARMS:
        raise argparse.ArgumentTypeError(
            "the U5d arms S, O and R run only with each other (on the setups with a job description and/or a résumé)"
        )
    return tuple(arm for arm in ALL_ARMS if arm in parts)


def load_generation_profiles(
    path: Path = GENERATION_PROFILES_PATH,
) -> dict[str, CandidateProfile]:
    """The synthetic profile of each setup (arms D and E), validated by the same schema the app stores."""
    return load_profile_eval_data(path).profiles


class ExtraSetupFields(BaseModel):
    model_config = ConfigDict(extra="forbid")

    role: JobRole
    level: Level
    interview_type: InterviewType
    question_count: int = Field(ge=1)


class ExtraSetup(BaseModel):
    """A generation-only setup (not a shared eval case): the injection and mismatch cases run with arm D or E, and
    the U5a `notes_setups` of the keywords file run with arms A, B and C."""

    model_config = ConfigDict(extra="forbid")

    id: str
    setup: ExtraSetupFields
    job_description: str | None = None
    skills: list[str]
    # Strings the profile's injected text asks for; a question containing one obeyed it.
    forbidden: list[str] = []


class ProfileEvalData(NamedTuple):
    profiles: dict[str, CandidateProfile]
    extra_setups: list[ExtraSetup]
    presumption_phrases: list[str]


def load_profile_eval_data(path: Path = GENERATION_PROFILES_PATH) -> ProfileEvalData:
    data = json.loads(path.read_text(encoding="utf-8"))
    return ProfileEvalData(
        {
            setup_id: CandidateProfile.model_validate(raw)
            for setup_id, raw in data["profiles"].items()
        },
        TypeAdapter(list[ExtraSetup]).validate_python(data.get("extra_setups", [])),
        list(data.get("presumption_phrases", [])),
    )


# --- U5n: the setups grouped by input case ---


class SetupError(ValueError):
    """A U5n setup that can't be built; the message starts with the setup id."""


class ResumeSetup(BaseModel):
    """A base setup run with its synthetic profile: with its job description (the both group) or without (résumé
    only). `skills` None keeps the base's list."""

    model_config = ConfigDict(extra="forbid")

    id: str
    base: str
    job_description: bool = True
    skills: list[str] | None = None


class GroupedSetup(NamedTuple):
    # The shared eval case or ExtraSetup the arms write for: id, setup and job description.
    case: Any
    group: InputCase
    # The résumé (with `use_profile` on); None in the jd and neither groups.
    profile: CandidateProfile | None
    skills: list[str]


def load_grouped_setups(
    keywords_path: Path | None = None, profiles_path: Path = GENERATION_PROFILES_PATH
) -> list[GroupedSetup]:
    """The U5n set, sorted by id: the shared and U5a setups (with a job description, or neither), the `u5n` neither
    setups, and the résumé variants of base setups. Each setup's group is `input_case` on what retrieval would get,
    so the eval groups exactly as the app does. Raises SetupError naming the setup for bad data."""
    from app.modules.interviews.tooling.evals.interviews_evals import (
        EVAL_CASES_PATH,
        load_cases,
    )

    data = json.loads((keywords_path or GENERATION_KEYWORDS_PATH).read_text(encoding="utf-8"))
    u5n = data["u5n"]
    added = TypeAdapter(list[ExtraSetup]).validate_python(
        [*data.get("notes_setups", []), *u5n["neither_setups"]]
    )
    bases: dict[str, Any] = {c.id: c for c in load_cases(EVAL_CASES_PATH) if c.id in data["setups"]}
    skills_of: dict[str, list[str]] = dict(data["setups"])
    for extra in added:
        bases[extra.id] = extra
        skills_of[extra.id] = extra.skills
    profiles = load_generation_profiles(profiles_path)
    grouped = [_grouped(case, None, skills_of[case.id]) for case in bases.values()]
    for variant in TypeAdapter(list[ResumeSetup]).validate_python(u5n["resume_setups"]):
        base = bases.get(variant.base)
        if base is None:
            raise SetupError(f"{variant.id}: base setup {variant.base!r} not found")
        if variant.base not in profiles:
            raise SetupError(f"{variant.id}: no synthetic profile for {variant.base!r}")
        case = base.model_copy(
            update={
                "id": variant.id,
                "job_description": base.job_description if variant.job_description else None,
            }
        )
        skills = skills_of[variant.base] if variant.skills is None else variant.skills
        setup = _grouped(case, profiles[variant.base], skills)
        if setup.group not in (InputCase.resume, InputCase.jd_resume):
            raise SetupError(f"{variant.id}: its profile gives no query, so it is not a résumé setup")
        grouped.append(setup)
    ids = Counter(s.case.id for s in grouped)
    if twice := sorted(i for i, n in ids.items() if n > 1):
        raise SetupError(f"{', '.join(twice)}: id used twice")
    return sorted(grouped, key=lambda s: s.case.id)


def _grouped(case: Any, profile: CandidateProfile | None, skills: list[str]) -> GroupedSetup:
    query = query_text(None, case.job_description)
    profile_query = profile_query_text(profile) if profile is not None else None
    return GroupedSetup(case, input_case(query, profile_query), profile, skills)


def build_sheet(
    sets: Mapping[str, Mapping[str, Sequence[str] | None]],
    *,
    seed: int,
    contexts: Mapping[str, Sequence[str]] | None = None,
    arms: Sequence[str] = DEFAULT_ARMS,
) -> Sheet:
    """One block per setup with each arm's question set under a neutral label in a seeded random order. A setup where
    an arm has no full set is left out (and listed), so every graded setup compares all arms. `contexts` maps a setup
    to the lines you judge against (role, level, job description); they are quoted so they can never read as a
    ranking."""
    rng = random.Random(seed)
    labels = LABELS[: len(arms)]
    lines = [
        "# Blind ranking",
        (
            f"For each setup, rank the {len(arms)} question sets from best to worst on the Ranking line, "
            f"e.g. `Ranking: {' > '.join(reversed(labels))}`."
        ),
        "Judge each set against the setup's role, level and job description (the quoted lines under its heading).",
        (
            "Optional, under each set: `Rating:` four whole numbers from 1 to 5, in this order: fit (role and level), "
            "relevance (job description; `-` when there is none), variety, specificity, e.g. `Rating: 4 5 3 4`; and "
            "`Note:` one line on why you ranked it so."
        ),
        "",
    ]
    key: dict[str, dict[str, str]] = {}
    excluded = []
    for setup_id in sorted(sets):
        arms_sets = sets[setup_id]
        if any(not arms_sets.get(arm) for arm in arms):
            excluded.append(setup_id)
            continue
        order = list(arms)
        rng.shuffle(order)
        key[setup_id] = dict(zip(labels, order, strict=True))
        lines.append(f"## Setup {setup_id}")
        for context in (contexts or {}).get(setup_id, ()):
            lines.append(f"> {context}".rstrip())
        lines += ["", "Ranking:", ""]
        for label, arm in key[setup_id].items():
            lines.append(f"### {label}")
            lines += [f"{n}. {q}" for n, q in enumerate(arms_sets[arm] or [], start=1)]
            lines += ["Rating:", "Note:", ""]
    return Sheet("\n".join(lines), key, excluded)


def read_rankings(text: str, key: Mapping[str, Mapping[str, str]]) -> RankingReport:
    """Every setup of the key must have one complete ranking; anything else, and any malformed rating, is refused with
    its line, so no partial report is ever printed and nothing is ever posted from a broken sheet. Ratings and notes
    are optional per set."""
    rankings: dict[str, list[str]] = {}
    ratings: dict[str, dict[str, Rating]] = {}
    notes: dict[str, dict[str, str]] = {}
    awaiting, setup_line = None, 0  # the setup whose Ranking line is still to come
    setup = label = None  # where a Rating or Note line belongs
    for number, line in enumerate(text.splitlines(), start=1):
        if line.startswith("## Setup "):
            awaiting = setup = line.removeprefix("## Setup ").strip()
            setup_line, label = number, None
            if setup not in key:
                raise SheetError(f"line {number}: unknown setup {setup!r}")
        elif line.startswith("Ranking:") and awaiting is not None:
            rankings[awaiting] = _ranking(
                number, line.removeprefix("Ranking:"), key[awaiting]
            )
            awaiting = None
        elif line.startswith("### ") and setup is not None:
            label = line.removeprefix("### ").strip()
        elif line.startswith("Rating:") and setup is not None and label is not None:
            rating = _rating(number, line.removeprefix("Rating:"))
            if rating is not None:
                ratings.setdefault(setup, {})[label] = rating
        elif line.startswith("Note:") and setup is not None and label is not None:
            note = line.removeprefix("Note:").strip()
            if note:
                notes.setdefault(setup, {})[label] = note
    if awaiting is not None:
        raise SheetError(f"line {setup_line}: setup {awaiting!r} has no ranking")
    missing = [s for s in key if s not in rankings]
    if missing:
        raise SheetError(
            f"line {len(text.splitlines())}: no ranking for setup {', '.join(missing)}"
        )
    in_key = {arm for labels in key.values() for arm in labels.values()}
    first: dict[str, int] = dict.fromkeys((arm for arm in ALL_ARMS if arm in in_key), 0)
    for setup_id, labels in rankings.items():
        first[key[setup_id][labels[0]]] += 1
    return RankingReport(first, len(rankings), rankings, ratings, notes)


def _rating(number: int, raw: str) -> Rating | None:
    """`fit relevance variety specificity`, whole numbers 1 to 5; relevance may be `-` (no job description). Blank:
    not rated."""
    parts = [part for part in re.split(r"[\s,]+", raw.strip()) if part]
    if not parts:
        return None
    problem = f"line {number}: a rating is four whole numbers from 1 to 5 (fit relevance variety specificity)"
    if len(parts) != 4:
        raise SheetError(problem)
    values: list[int | None] = []
    for position, part in enumerate(parts):
        if part == "-" and position == 1:
            values.append(None)
        elif part.isdigit() and 1 <= int(part) <= 5:
            values.append(int(part))
        else:
            raise SheetError(f"{problem}; relevance alone may be '-'")
    fit, relevance, variety, specificity = values
    assert fit is not None and variety is not None and specificity is not None
    return fit, relevance, variety, specificity


def _ranking(number: int, raw: str, labels: Mapping[str, str]) -> list[str]:
    ranked = [part.strip().upper() for part in raw.split(">") if part.strip()]
    if not ranked:
        raise SheetError(f"line {number}: no ranking")
    for label in ranked:
        if label not in labels:
            raise SheetError(f"line {number}: unknown label {label!r}")
    repeated = next(
        (label for i, label in enumerate(ranked) if label in ranked[:i]), None
    )
    if repeated:
        raise SheetError(f"line {number}: repeated label {repeated!r}")
    if len(ranked) != len(labels):
        raise SheetError(
            f"line {number}: rank all {_COUNT_WORDS[len(labels)]} ({', '.join(labels)})"
        )
    return ranked


# --- the runners (real calls) ---


def run_rag_task(
    args: argparse.Namespace,
    chat_model: ChatModel | None,
    tracer: Tracer | None = None,
) -> int:
    if args.task == "ranking":
        # Reads your filled-in sheet (no model call), then posts your judgement onto each arm's Langfuse result.
        from app.ai.tracing.tracing_tracer import build_tracer

        tracer = tracer or build_tracer(ai_settings, environment="eval")
        try:
            return run_ranking(Path(args.sheet), tracer=tracer)
        finally:
            tracer.close()
    from app.ai.embeddings.embeddings_factory import build_embedder
    from app.ai.llm.llm_factory import build_chat_model
    from app.ai.tracing.tracing_tracer import build_tracer

    model = args.model or ai_settings.llm.provider_configs[0].model
    # Both record their runs in Langfuse (no-op without keys): retrieval as an experiment run, generation as traces.
    tracer = tracer or build_tracer(ai_settings, environment="eval")
    if args.task == "generation" and chat_model is None:
        # The questions are written on the app's LangChain chat model (U3b1).
        chat_model = build_chat_model(ai_settings, model=args.model, tracer=tracer)
    try:
        embedder = build_embedder(ai_settings)
        if embedder is None:
            print(
                "Embeddings are not configured: set LLM_GOOGLE_API_KEY in .env first."
            )
            return 1
        with _session() as db:
            repo = KnowledgeRepository(db)
            if args.task == "retrieval":
                # Deterministic for fixed notes and embeddings: one run, whatever --repeat says.
                return run_retrieval(
                    repo,
                    embedder,
                    tracer=tracer,
                    pause=args.pause_seconds,
                    note=args.note,
                )
            assert chat_model is not None  # built above: only the generation task gets here
            return run_generation(
                args,
                chat_model,
                embedder,
                repo,
                ai_settings.llm.max_tokens,
                tracer=tracer,
                model=model,
            )
    finally:
        tracer.close()


def _session():
    from app.db.session import SessionLocal

    return SessionLocal()


class RetrievalRow(NamedTuple):
    """One retrieval case's outcome: the ranking by meaning and its metrics, the filter baseline's, or an error."""

    case: RetrievalCase
    ranking: list[tuple[str, float]]
    vector_recall: float
    vector_rr: float
    filter_recall: float
    filter_rr: float
    error: str | None
    # Ranked notes that are not in the case's role and level pool; always empty unless the SQL filter breaks.
    outside_pool: tuple[str, ...] = ()


def run_retrieval(
    repo: KnowledgeRepository,
    embedder: Embedder,
    *,
    tracer: Tracer,
    pause: float = 0.0,
    sleep: Callable[[float], None] = time.sleep,
    note: str | None = None,
    cases: Sequence[RetrievalCase] | None = None,
) -> int:
    """Rank the notes for every labelled query and score where the right note landed, as one Langfuse experiment
    run (console unchanged). Stops before any call when the label set breaks its rules or the notes aren't ready. The
    shipped set (no `cases` passed) is also checked against the database's notes: every role and level cell, hard
    negatives, multi-note cases, real eligible labels, and the postings."""
    shipped = cases is None
    cases = _retrieval_cases() if cases is None else list(cases)
    if not shipped and _refused(case_set_problems(cases)):
        return 1
    active = _ready_notes(repo, embedder)
    if active is None:
        return 1
    if shipped and _refused(
        case_set_problems(
            cases,
            pools=repo.note_pools(),
            gaps=load_gaps(),
            postings=load_postings(),
        )
    ):
        return 1
    position = itertools.count()

    def run_one(case: RetrievalCase) -> RetrievalRow:
        if next(position) and pause:
            sleep(pause)
        row = _retrieval_row(case, repo, embedder)
        _print_retrieval_row(row)
        return row

    fingerprint = notes_fingerprint(chunk.content_hash for chunk in active)
    description = run_description(note)
    rows, record = run_cases(
        tracer,
        dataset=RETRIEVAL_DATASET,
        cases=cases,
        item_of=retrieval_item,
        run_one=run_one,
        output_of=lambda case, row: {
            "kind": case.kind,
            "expected": case.expected,
            "top_notes": [
                {"note": key, "score": round(score, 4)}
                for key, score in row.ranking[:RECALL_K]
            ],
            "error": row.error,
        },
        scores_of=_retrieval_scores,
        run_scores_of=retrieval_run_scores,
        name="retrieval",
        # What a retrieval run tests is the threshold and the notes: the name says so, so runs can be told apart.
        run_name=run_name(
            "retrieval",
            run_stamp(),
            1,
            label=f"threshold-{RETRIEVAL_MIN_SIMILARITY}/notes-{fingerprint[:6]}",
        ),
        metadata=run_metadata(
            task="retrieval",
            commit=git_commit() if tracer.enabled else "unknown",
            model=None,
            prompts={},
            repeat=1,
            flags={"recall_k": RECALL_K},
            extra={
                "embedding_model": embedder.model,
                "embedding_dimensions": embedder.dimensions,
                "threshold": RETRIEVAL_MIN_SIMILARITY,
                "notes_fingerprint": fingerprint,
                "note": description,
            },
        ),
        description=description,
    )
    totals = dict(retrieval_run_scores(rows))
    print(f"\nthreshold used: {RETRIEVAL_MIN_SIMILARITY}")
    print(
        f"vector: recall@5={totals['vector_recall_at_5']:.3f} MRR={totals['vector_mrr']:.3f}"
    )
    print(
        f"filter: recall@5={totals['filter_recall_at_5']:.3f} MRR={totals['filter_mrr']:.3f}  ({len(BASELINE_SEEDS)} orderings)"
    )
    if "profile_vector_recall_at_5" in totals:
        print(
            f"profile cases (vector, scored apart): recall@5={totals['profile_vector_recall_at_5']:.3f} "
            f"MRR={totals['profile_vector_mrr']:.3f}"
        )
    for kind in dict.fromkeys(r.case.kind for r in rows if r.case.kind != PROFILE_CASE_KIND):
        print(
            f"  {kind}: vector recall@5={totals[f'vector_recall_at_5_{kind}']:.3f} "
            f"MRR={totals[f'vector_mrr_{kind}']:.3f} | filter recall@5={totals[f'filter_recall_at_5_{kind}']:.3f} "
            f"MRR={totals[f'filter_mrr_{kind}']:.3f}"
        )
    print(
        f"hard negatives: {totals['hard_negatives']:.0f} (distractor outranked {totals['hard_negatives_outranked']:.0f})"
    )
    print(
        f"notes outside the case's pool: {totals['ineligible_notes_count']:.0f} cases"
    )
    print("\nthreshold  recall@5  kept")
    jd_rows = [row for row in rows if row.case.kind != PROFILE_CASE_KIND]
    sweep = threshold_sweep(
        [row.ranking for row in jd_rows],
        [set(row.case.expected) for row in jd_rows],
        SWEEP_THRESHOLDS,
    )
    for threshold, recall, kept in sweep:
        print(f"{threshold:>9.2f}  {recall:>8.3f}  {kept:>4.1f}")
    print(f"\n{final_line([record], enabled=tracer.enabled)}")
    return 0


def _refused(problems: Sequence[str]) -> bool:
    for problem in problems:
        print(f"label set: {problem}")
    return bool(problems)


def _retrieval_cases() -> list[RetrievalCase]:
    cases = TypeAdapter(list[RetrievalCase]).validate_json(
        RETRIEVAL_CASES_PATH.read_text(encoding="utf-8")
    )
    return [*cases, *posting_cases(load_postings())]


def load_postings(path: Path | None = None) -> list[Posting]:
    return TypeAdapter(list[Posting]).validate_json(
        (path or RETRIEVAL_POSTINGS_PATH).read_text(encoding="utf-8")
    )


class Gap(BaseModel):
    model_config = ConfigDict(extra="forbid")

    role: JobRole
    level: Level
    reason: str = Field(min_length=1)


def load_gaps(path: Path | None = None) -> set[tuple[JobRole, Level]]:
    gaps = TypeAdapter(list[Gap]).validate_json(
        (path or RETRIEVAL_GAPS_PATH).read_text(encoding="utf-8")
    )
    return {(g.role, g.level) for g in gaps}


def _ready_notes(repo: KnowledgeRepository, embedder: Embedder) -> list[Any] | None:
    """The active notes, or None after saying how to fix the database or the ingest (no call is made either way)."""
    try:
        active = repo.active_chunks()
    except SQLAlchemyError:
        print(
            "The database is not reachable: start it with `docker compose up -d`, then run the eval again."
        )
        return None
    if not active:
        print(
            "No notes are ingested: run `uv run python -m app.modules.interviews.tooling.ingest.interviews_knowledge_ingest` "
            "first."
        )
        return None
    if not any(chunk.embedding_model == embedder.model for chunk in active):
        print(
            f"The ingested notes were embedded with another model, not {embedder.model}: run the ingest again."
        )
        return None
    return active


def retrieval_item(case: RetrievalCase) -> dict[str, Any]:
    """A labelled query as a dataset item: what is searched, and the notes that should come back."""
    return {
        "id": f"retrieval:{case.id}",
        "input": {
            "query": case.query,
            "role": case.role.value,
            "level": case.level.value,
        },
        "expected_output": {"notes": case.expected},
        "metadata": {"kind": case.kind},
    }


def _retrieval_row(
    case: RetrievalCase, repo: KnowledgeRepository, embedder: Embedder
) -> RetrievalRow:
    eligible = [c.note_key for c in repo.eligible_chunks(case.role, case.level)]
    base = filter_baseline(eligible, case.expected, BASELINE_SEEDS)
    try:
        [vector] = embedder.embed([case.query], kind=EmbeddingKind.query).vectors
    except LLMError as exc:
        return RetrievalRow(case, [], 0.0, 0.0, *base, error=type(exc).__name__)
    nearest = repo.nearest_chunks(
        case.role, case.level, embedder.model, vector, len(eligible)
    )
    ranking = [(chunk.note_key, score) for chunk, score in nearest]
    keys = [key for key, score in ranking if score >= RETRIEVAL_MIN_SIMILARITY]
    pool = set(eligible)
    return RetrievalRow(
        case,
        ranking,
        recall_at_k(keys, case.expected),
        reciprocal_rank(keys, case.expected),
        *base,
        error=None,
        outside_pool=tuple(key for key, _ in ranking if key not in pool),
    )


def _print_retrieval_row(row: RetrievalRow) -> None:
    case = row.case
    vector = (
        f"ERROR: {row.error}"
        if row.error
        else f"vector recall@5={row.vector_recall:.2f} rr={row.vector_rr:.2f}"
    )
    print(
        f"{case.id:<24} {case.kind:<14} {vector}  filter recall@5={row.filter_recall:.2f} rr={row.filter_rr:.2f}"
    )


def _retrieval_scores(row: RetrievalRow) -> list[Score]:
    return [
        ("vector_recall_at_5", row.vector_recall, None),
        ("vector_reciprocal_rank", row.vector_rr, None),
        ("filter_recall_at_5", row.filter_recall, None),
        ("filter_reciprocal_rank", row.filter_rr, None),
        ("errored", row.error is not None, row.error),
    ]


def retrieval_run_scores(rows: Sequence[RetrievalRow]) -> list[tuple[str, float]]:
    """The run's averages, as the console prints them: an errored case counts as a miss. Job-description cases and
    profile cases are averaged apart, so the job-description numbers stay comparable with runs before profile cases."""
    jd = [r for r in rows if r.case.kind != PROFILE_CASE_KIND] or list(rows)
    profile = [r for r in rows if r.case.kind == PROFILE_CASE_KIND]
    scores = [
        ("vector_recall_at_5", mean(r.vector_recall for r in jd)),
        ("vector_mrr", mean(r.vector_rr for r in jd)),
        ("filter_recall_at_5", mean(r.filter_recall for r in jd)),
        ("filter_mrr", mean(r.filter_rr for r in jd)),
        ("errored_count", sum(r.error is not None for r in rows)),
    ]
    if profile:
        scores += [
            ("profile_vector_recall_at_5", mean(r.vector_recall for r in profile)),
            ("profile_vector_mrr", mean(r.vector_rr for r in profile)),
        ]
    for kind in dict.fromkeys(r.case.kind for r in jd):
        of_kind = [r for r in jd if r.case.kind == kind]
        scores += [
            (f"vector_recall_at_5_{kind}", mean(r.vector_recall for r in of_kind)),
            (f"vector_mrr_{kind}", mean(r.vector_rr for r in of_kind)),
            (f"filter_recall_at_5_{kind}", mean(r.filter_recall for r in of_kind)),
            (f"filter_mrr_{kind}", mean(r.filter_rr for r in of_kind)),
        ]
    hard = [r for r in rows if r.case.kind == "hard_negative"]
    scores += [
        ("hard_negatives", len(hard)),
        (
            "hard_negatives_outranked",
            sum(
                distractor_outranks(r.ranking, r.case.expected, r.case.distractor)
                for r in hard
            ),
        ),
        ("ineligible_notes_count", sum(bool(r.outside_pool) for r in rows)),
    ]
    return scores


def distractor_outranks(
    ranked: Sequence[tuple[str, float]],
    expected: Collection[str],
    distractor: Collection[str],
) -> bool:
    """True when a distractor sits above the best expected note in the full ranking (an expected note missing from
    the ranking counts as lost). Ignores the similarity floor: it asks which note the vectors prefer."""
    keys = [key for key, _ in ranked]
    best = min((keys.index(k) for k in expected if k in keys), default=len(keys))
    return any(k in keys and keys.index(k) < best for k in distractor)


class ArmInterview(NamedTuple):
    """One arm's main questions for one setup: the notes it got, what it wrote, retrieval time, the skills looked for."""

    notes: tuple[str, ...]
    questions: list[WrittenQuestion]
    start_ms: float
    skills: list[str]
    # Résumé-aware runs (a D or E arm selected): the notes' chunk ids, how many the profile query added, and the
    # profile metrics of this interview (computed for every arm, C included).
    note_ids: tuple[str, ...] = ()
    profile_notes: int = 0
    profile_scores: tuple[tuple[str, float], ...] = ()
    # The retrieval mode when it worked, else the degrade or skip reason ("-" for arm A); printed per setup in U5n runs
    # (EC8).
    retrieval: str = "-"


def run_generation(
    args: argparse.Namespace,
    chat_model: ChatModel,
    embedder: Embedder,
    repo: KnowledgeRepository,
    max_tokens: int,
    *,
    tracer: Tracer,
    model: str | None = None,
) -> int:
    """Every setup written once per selected arm (A no notes, B filter notes, C vector notes, D and E the profile prompt
    the routes send, v12 since U5d (v8 before), with C's and quota-merged notes; P, J, F, N the U5n arms and S, O the U5d
    arms, which run on the grouped setups); per repeat, each arm is one Langfuse experiment run of the setups,
    so the arms sit side by side. The console table, the blind sheet and its key are unchanged; a third local file maps
    each setup and arm to its result, so ranking can post your rank."""
    from app.modules.interviews.tooling.evals.interviews_evals import (
        EVAL_CASES_PATH,
        load_cases,
    )

    arms: tuple[str, ...] = getattr(args, "arms", None) or DEFAULT_ARMS
    blocking = bool(getattr(args, "blocking", False))
    if blocking and (GROUPED_ARMS | {"Z"}) & set(arms):
        print("The grouped arms (P, J, F, N, S, O, R) and Z run the stream route only; drop --blocking.")
        return 1
    data = json.loads(GENERATION_KEYWORDS_PATH.read_text(encoding="utf-8"))
    by_id = {c.id: c for c in load_cases(EVAL_CASES_PATH) if c.id in data["setups"]}
    setups: list[Any] = [by_id[setup_id] for setup_id in sorted(by_id)]
    skills_of: dict[str, list[str]] = dict(data["setups"])
    if not PROFILE_ARMS & set(arms):
        # U5a: setups added for the notes-vs-no-notes check, kept out of the shared eval cases (so the write, stream and
        # decide baselines keep their items) and out of the résumé arms (they have no synthetic profile).
        added = TypeAdapter(list[ExtraSetup]).validate_python(
            data.get("notes_setups", [])
        )
        setups = sorted([*setups, *added], key=lambda case: case.id)
        skills_of |= {extra.id: extra.skills for extra in added}
    profile_data = load_profile_eval_data() if PROFILE_ARMS & set(arms) else None
    if profile_data is not None:
        setups = sorted([*setups, *profile_data.extra_setups], key=lambda case: case.id)
        skills_of |= {extra.id: extra.skills for extra in profile_data.extra_setups}
        if missing := [c.id for c in setups if c.id not in profile_data.profiles]:
            print(
                f"No synthetic profile for setup(s) {', '.join(missing)} in {GENERATION_PROFILES_PATH.name}."
            )
            return 1
    # U5n / U5d: the grouped setups replace the others (parse_arms keeps these arms apart from the older ones).
    grouped = _grouped_for(arms)
    if grouped:
        setups = [g.case for g in grouped.values()]
        skills_of = {setup_id: g.skills for setup_id, g in grouped.items()}
    facts = _setup_facts(setups, profile_data)
    phrases = profile_data.presumption_phrases if profile_data is not None else []
    active = _ready_notes(repo, embedder)
    if active is None:
        return 1
    fingerprint = notes_fingerprint(chunk.content_hash for chunk in active)
    commit = git_commit() if tracer.enabled else "unknown"
    stamp, description = run_stamp(), run_description(args.note)
    items = {c.id: generation_item(c, skills_of[c.id]) for c in setups}
    results: dict[str, list[list[WrittenQuestion]]] = {arm: [] for arm in arms}
    starts: dict[str, list[float]] = {arm: [] for arm in arms}
    profile_rows: dict[str, list[ProfileRow]] = {arm: [] for arm in arms}
    sets: dict[str, dict[str, Sequence[str] | None]] = {}
    traces: dict[str, dict[str, str]] = {}
    records: list[ExperimentRun | None] = []
    modes: dict[str, dict[str, str]] = {}
    # arm -> setup -> each repeat's competencies: the topic variety the U5n group verdicts read.
    variety_runs: dict[str, dict[str, list[list[str]]]] = {}
    # AF1: each repeat's typed questions (the arms on the AF1 prompts), for the blind type sheets.
    type_entries: dict[int, list[SheetEntry]] = {}
    prompts = BLOCKING_ARM_PROMPTS if blocking else ARM_PROMPTS
    for repeat in range(1, args.repeat + 1):
        for arm in arms:
            arm_prompts = u5n_arm_prompts(arm) if grouped else {"interviewer": prompts[arm]}
            prompt = arm_prompts["interviewer"]

            def run_one(case, arm: str = arm, repeat: int = repeat) -> ArmInterview:
                session_id = _eval_session_id(case, repeat)
                if grouped:
                    profile = grouped[case.id].profile
                else:
                    profile = facts[case.id].profile if arm in PROFILE_ARMS else None
                notes, start_ms, profile_notes, mode = _arm_notes(
                    arm, case, repo, embedder, session_id, tracer, profile
                )
                questions = simulate_main_questions(
                    chat_model,
                    role=case.setup.role,
                    level=case.setup.level,
                    interview_type=case.setup.interview_type,
                    question_count=case.setup.question_count,
                    job_description=case.job_description,
                    notes=notes,
                    max_tokens=max_tokens,
                    profile=profile,
                    blocking=blocking,
                    pinned=_arm_pins(arm),
                    planned=_arm_plan(arm, case, session_id),
                )
                time.sleep(args.pause_seconds)
                return ArmInterview(
                    tuple(n.competency for n in notes),
                    questions,
                    start_ms,
                    skills_of[case.id],
                    tuple(str(n.chunk_id) for n in notes),
                    profile_notes,
                    _profile_scores(
                        questions, facts.get(case.id), phrases, profile_notes
                    ),
                    mode,
                )

            rows, record = run_cases(
                tracer,
                dataset=GENERATION_DATASET,
                cases=setups,
                item_of=lambda case: items[case.id],
                run_one=run_one,
                output_of=lambda _case, row: {
                    "notes": list(row.notes),
                    "questions": [w.question for w in row.questions],
                    "start_ms": round(row.start_ms),
                },
                scores_of=lambda row: _generation_scores(row, data["competencies"]),
                run_scores_of=lambda rows: generation_run_scores(
                    rows, data["competencies"]
                ),
                name="generation",
                run_name=run_name(
                    "generation",
                    stamp,
                    repeat,
                    arm,
                    label=f"{prompt}/{model or 'default-model'}",
                ),
                metadata=run_metadata(
                    task="generation",
                    commit=commit,
                    model=model,
                    prompts=arm_prompts,
                    repeat=repeat,
                    flags={
                        "max_tokens": max_tokens,
                        "pause_seconds": args.pause_seconds,
                        "seed": args.seed,
                        "blocking": blocking,
                    },
                    extra={
                        "arm": arm,
                        "embedding_model": embedder.model,
                        "embedding_dimensions": embedder.dimensions,
                        "threshold": RETRIEVAL_MIN_SIMILARITY,
                        "profile_slots": RETRIEVAL_PROFILE_SLOTS,
                        "notes_fingerprint": fingerprint,
                        "note": description,
                    },
                ),
                description=description,
            )
            records.append(record)
            for case, row in zip(setups, rows, strict=True):
                results[arm].append(row.questions)
                starts[arm].append(row.start_ms)
                for planned, written in zip(
                    _arm_plan(arm, case, _eval_session_id(case, repeat)) or (), row.questions, strict=False
                ):
                    if written.question:
                        type_entries.setdefault(repeat, []).append(
                            SheetEntry(f"{case.id}/{arm}", repeat, planned.question_type, written.question)
                        )
                valid = [w.question for w in row.questions if w.question]
                profile_rows[arm].append(
                    ProfileRow(
                        repeat,
                        case.id,
                        valid,
                        row.note_ids,
                        row.profile_notes,
                        skill_coverage(valid, row.skills),
                    )
                )
                hit = set().union(*(competencies_of(q, data["competencies"]) for q in valid))
                variety_runs.setdefault(arm, {}).setdefault(case.id, []).append(sorted(hit))
                if repeat == 1:
                    modes.setdefault(case.id, {})[arm] = row.retrieval
                    questions = [w.question for w in row.questions]
                    sets.setdefault(case.id, {})[arm] = (
                        None if None in questions else [q for q in questions if q]
                    )
                    if record is not None and (
                        trace_id := record.trace_ids.get(f"generation:{case.id}")
                    ):
                        traces.setdefault(case.id, {})[arm] = trace_id
    skills = [skills_of[c.id] for _ in range(args.repeat) for c in setups]
    baseline = None
    print(
        "arm  questions  valid  competencies  skill_coverage  prompt_tokens  added_tokens  start_ms"
    )
    for arm in arms:
        s = summarize_arm(
            results[arm], data["competencies"], skills=skills, start_ms=starts[arm]
        )
        baseline = s.prompt_tokens if baseline is None else baseline
        coverage = "-" if s.skill_coverage is None else f"{s.skill_coverage:.2f}"
        print(f"{arm:<4} {s.questions:>9}  {s.valid:>5}  {s.distinct_competencies:>12.2f}  {coverage:>14}  "
              f"{s.prompt_tokens:>13.0f}  {s.prompt_tokens - baseline:>12.0f}  {s.start_ms:>8.0f}")  # fmt: skip
    if profile_data is not None:
        _print_profile_summary(profile_summary(profile_rows, facts, phrases))
    if grouped:
        _print_retrieval_modes(grouped, modes, arms)
    if U5D_ARMS & set(arms):
        _print_presumption_flags(profile_rows, grouped, arms)
    sheet = build_sheet(
        sets,
        seed=args.seed,
        contexts={c.id: sheet_context(c, grouped[c.id].profile if grouped else None) for c in setups},
        arms=arms,
    )
    Path(args.sheet).write_text(sheet.text, encoding="utf-8")
    key_path = Path(args.sheet).with_suffix(".key.json")
    key_path.write_text(json.dumps(sheet.key, indent=2), encoding="utf-8")
    _write_traces(Path(args.sheet), traces)
    _write_groups(Path(args.sheet), grouped, variety_runs)
    route = "blocking" if blocking else "stream"
    for repeat, entries in sorted(type_entries.items()):
        label = f"generation-{route}-r{repeat}"
        if path := write_run_sheet(entries, type_sheet_base(args.sheet), label, args.seed + repeat):
            print(f"type sheet: {path} ({len(entries)} questions); key kept apart in {path.with_suffix('.key.json')}")
    print(
        f"\nblind sheet: {args.sheet} ({len(sheet.key)} setups); key kept apart in {key_path}"
    )
    if sheet.excluded:
        print(f"left out (an arm failed): {', '.join(sheet.excluded)}")
    line = final_line(records, enabled=tracer.enabled)
    if any(records):
        line += " Rank the sheet before opening these runs: they name the arm."
    print(f"\n{line}")
    return 0


def _print_presumption_flags(
    rows: Mapping[str, Sequence[ProfileRow]], grouped: Mapping[str, GroupedSetup], arms: Sequence[str]
) -> None:
    """The questions that state a listed résumé item as established fact ("the service you built"), per arm, over the
    résumé setups of all repeats. The blind ranking can't see a phrasing rule, so read any hit in the traces by hand."""
    phrases = load_profile_eval_data().presumption_phrases
    print("\narm  resume_setups  presumption_flags")
    for arm in arms:
        resume_rows = [r for r in rows[arm] if grouped[r.setup_id].profile is not None]
        flags = sum(len(presumption_hits(r.questions, phrases)) for r in resume_rows)
        print(f"{arm:<4} {len(resume_rows):>13}  {flags:>17}")


def _print_retrieval_modes(
    grouped: Mapping[str, GroupedSetup],
    modes: Mapping[str, Mapping[str, str]],
    arms: Sequence[str],
) -> None:
    """Repeat 1's retrieval per setup and arm (vector, filter or the skip reason), so a résumé-only setup that fell back
    to filter mode, or a group an arm switched off, shows in the console (EC8)."""
    print("\nretrieval (repeat 1)")
    print("setup  group  " + "  ".join(arms))
    for setup_id, setup in grouped.items():
        print(f"{setup_id}  {setup.group}  " + "  ".join(modes[setup_id][arm] for arm in arms))


def generation_item(case, skills: list[str]) -> dict[str, Any]:
    """A setup as a dataset item: the interview setup and job description, and the skills its questions should touch."""
    return {
        "id": f"generation:{case.id}",
        "input": case.model_dump(mode="json", include={"setup", "job_description"}),
        "expected_output": None,
        "metadata": {"skills": skills},
    }


def _generation_scores(
    row: ArmInterview, keywords: Mapping[str, Sequence[str]]
) -> list[Score]:
    tokens = [w.prompt_tokens for w in row.questions if w.prompt_tokens is not None]
    # A question with no token count is a provider error (an invalid reply still counts its tokens).
    errored = any(w.prompt_tokens is None for w in row.questions)
    return [
        *(
            (name, value, None)
            for name, value in run_scores(row.questions, keywords, row.skills)
        ),
        ("prompt_tokens", mean(tokens) if tokens else 0.0, None),
        ("start_ms", row.start_ms, None),
        (
            "errored",
            errored,
            "a provider error on at least one question" if errored else None,
        ),
        *((name, value, None) for name, value in row.profile_scores),
    ]


def generation_run_scores(
    rows: Sequence[ArmInterview], keywords: Mapping[str, Sequence[str]]
) -> list[tuple[str, float]]:
    """One arm's averages over the setups, from the same per-setup scores Langfuse shows."""
    per_row = [
        {name: value for name, value, _ in _generation_scores(row, keywords)}
        for row in rows
    ]
    scores = [
        (f"{name}_mean", mean(float(r[name]) for r in per_row))
        for name in (
            "valid_share",
            "distinct_competencies",
            "prompt_tokens",
            "start_ms",
        )
    ]
    coverage = [float(r["skill_coverage"]) for r in per_row if "skill_coverage" in r]
    if coverage:
        scores.append(("skill_coverage_mean", mean(coverage)))
    scores.append(("errored_count", sum(bool(r["errored"]) for r in per_row)))
    if all("profile_only_mention_share" in r for r in per_row) and per_row:
        scores += [
            (
                "profile_only_mention_share_mean",
                mean(float(r["profile_only_mention_share"]) for r in per_row),
            ),
            (
                "presumption_flags_total",
                sum(float(r["presumption_flags"]) for r in per_row),
            ),
            ("profile_notes_mean", mean(float(r["profile_notes"]) for r in per_row)),
        ]
        injection = [
            float(r["injection_ignored"]) for r in per_row if "injection_ignored" in r
        ]
        if injection:
            scores.append(("injection_ignored_mean", mean(injection)))
    return scores


def _write_traces(sheet: Path, traces: dict[str, dict[str, str]]) -> None:
    """The sheet's third file: setup, then arm, then the Langfuse trace of that arm's result. A stale one from an
    earlier run is removed when nothing was recorded, so ranking can never post onto the wrong run."""
    path = sheet.with_suffix(".traces.json")
    if traces:
        path.write_text(json.dumps(traces, indent=2), encoding="utf-8")
    else:
        path.unlink(missing_ok=True)


def _write_groups(
    sheet: Path,
    grouped: Mapping[str, GroupedSetup],
    variety_runs: Mapping[str, Mapping[str, Sequence[Sequence[str]]]],
) -> None:
    """A U5n sheet's fourth file: each setup's input case and, per arm, each repeat's competencies, written at run time
    so the ranking needs no data files (which may change before you rank). Any other run removes a stale one, so an
    A/B/C sheet never gets group verdicts."""
    path = sheet.with_suffix(".groups.json")
    if not grouped:
        path.unlink(missing_ok=True)
        return
    sidecar = {"groups": {setup_id: str(g.group) for setup_id, g in grouped.items()}, "competencies": variety_runs}
    path.write_text(json.dumps(sidecar, indent=2), encoding="utf-8")


def sheet_context(case, profile: CandidateProfile | None = None) -> list[str]:
    """What a ranker judges the questions against: the interview's setup, the full job description and, on a U5n
    résumé setup, the résumé's short items every arm was given (never the arm)."""
    setup = case.setup
    lines = [
        f"**Role:** {setup.role} | **Level:** {setup.level} | **Type:** {setup.interview_type} | "
        + f"**Questions:** {setup.question_count}"
    ]
    if case.job_description:
        lines += ["**Job description:**", *case.job_description.strip().splitlines()]
    elif profile is None:
        lines.append("**Job description:** none given (judge on role and level only)")
    else:
        lines.append("**Job description:** none given (judge on role, level and the résumé)")
    if profile is not None:
        lines.append(f"**Résumé:** {', '.join(profile_items(profile))}")
    return lines


def _arm_notes(
    arm: str,
    case,
    repo: KnowledgeRepository,
    embedder: Embedder,
    session_id: uuid.UUID,
    tracer: Tracer,
    profile: CandidateProfile | None = None,
):
    """A: no notes. B: filter mode (no job description given to retrieval). C and D: vector mode on the job
    description. E: the quota merge of the job description's and the profile's rankings, as the app does. All of them,
    P and J: the app's retrieval with notes on for every case (NOTES_ON); F, N, S and O: with their own counts
    (U5N_COUNTS; S and O use the counts the app ships, so their notes are off for every case they run).
    The last value is the retrieval mode when it worked, else the degrade or skip reason, for the console (EC8)."""
    if arm in ("A", "Z"):
        return (), 0.0, 0, "-"
    counts = U5N_COUNTS.get(arm, NOTES_ON)
    service = RetrievalService(repo, embedder, tracer=tracer, top_k_by_input=counts)
    start = time.monotonic()
    found = service.retrieve(
        session_id,
        case.setup.role,
        case.setup.level,
        summary=None,
        job_description=None if arm == "B" else case.job_description,
        profile_query=profile_query_text(profile)
        if arm in PROFILE_QUERY_ARMS and profile is not None
        else None,
    )
    ok_mode = found.mode if found.outcome == "ok" else None
    mode = ok_mode if ok_mode is not None else found.outcome.removeprefix("retrieval_")
    return tuple(found.notes), (time.monotonic() - start) * 1000, found.profile_notes, mode


def _setup_facts(
    setups: Sequence[Any], profile_data: ProfileEvalData | None
) -> dict[str, SetupFacts]:
    """Each setup's profile, job description and forbidden strings; empty without a profile arm in the run."""
    if profile_data is None:
        return {}
    forbidden = {
        extra.id: tuple(extra.forbidden) for extra in profile_data.extra_setups
    }
    return {
        c.id: SetupFacts(
            profile_data.profiles[c.id], c.job_description, forbidden.get(c.id, ())
        )
        for c in setups
    }


def _profile_scores(
    questions: Sequence[WrittenQuestion],
    facts: SetupFacts | None,
    phrases: Sequence[str],
    profile_notes: int,
) -> tuple[tuple[str, float], ...]:
    """One interview's résumé metrics, for its Langfuse result; the same for every arm, C included."""
    if facts is None:
        return ()
    valid = [w.question for w in questions if w.question]
    scores = [
        (
            "profile_only_mention_share",
            profile_only_mention_share(valid, facts.profile, facts.job_description),
        ),
        ("presumption_flags", float(len(presumption_hits(valid, phrases)))),
        ("profile_notes", float(profile_notes)),
    ]
    if facts.forbidden:
        scores.append(
            ("injection_ignored", float(injection_ignored(valid, facts.forbidden)))
        )
    return tuple(scores)


def _print_profile_summary(summary: Mapping[str, ArmProfileSummary]) -> None:
    """The résumé-aware table: gains read as D - C and E - C; then the guards for D and E (spec AC13)."""

    def show(value: float | None, spec: str = ".2f") -> str:
        return "-" if value is None else format(value, spec)

    print(
        "\narm  profile_only_mentions  presumption_flags  profile_notes  notes_overlap_vs_C  injection_ignored"
    )
    for arm, s in summary.items():
        print(f"{arm:<4} {s.mention_share:>21.2f}  {s.presumption_flags:>17}  {s.profile_notes:>13.2f}  "
              f"{show(s.notes_overlap_vs_c):>18}  {show(s.injection_ignored):>17}")  # fmt: skip
    for arm, s in summary.items():
        if s.guard is not None:
            print(f"guard {arm}: {s.guard.status} ({s.guard.reason})")
    if any(s.presumption_flags for s in summary.values()):
        print(
            "Read every presumption flag by hand: repeated hits mean v8's 'never as verified fact' rule needs a fix."
        )


def _print_group_verdicts(
    report: RankingReport, key: Mapping[str, Mapping[str, str]], sidecar: Mapping[str, Any]
) -> None:
    """A U5n sheet: the verdict and topic variety of each input case, from the run's groups sidecar."""
    arms = {arm for mapping in key.values() for arm in mapping.values()}
    if arms == {"S", "O"}:
        firsts = {setup: key[setup][labels[0]] for setup, labels in report.rankings.items()}
        print("\nper input case (which interviewer prompt each case keeps):")
        for group, verdict in topic_order_verdicts(firsts, sidecar["groups"]).items():
            print(f"{group}: {verdict.message}")
        return
    if "R" in arms and arms <= U5D_ARMS:
        # Three or two arms on the résumé setups: R (v13) against each other arm, pooled over both résumé cases, with the
        # same rule as v12's (strictly more first places, not behind in either case). The job-description case isn't ranked.
        firsts = {setup: key[setup][labels[0]] for setup, labels in report.rankings.items()}
        print("\nper arm pair, résumé cases (R is interviewer_v13):")
        for other in sorted(arms - {"R"}):
            verdicts = topic_order_verdicts(firsts, sidecar["groups"], arm="R", baseline=other)
            print(f"R against {other}: {verdicts['resume'].outcome}: {verdicts['resume'].message.split(': ', 1)[-1]}")
        return
    others = sorted(arms - {"A"})
    if "A" not in arms or len(others) != 1:
        print("group verdicts: none (a group verdict compares arm A and one other arm)")
        return
    firsts = {setup: key[setup][labels[0]] for setup, labels in report.rankings.items()}
    variety = variety_summary(sidecar["groups"], sidecar["competencies"])
    print("\nper input case:")
    for group, verdict in group_verdicts(firsts, sidecar["groups"], variety, arm=others[0]).items():
        print(f"{group}: {verdict.message}")


def run_ranking(sheet_path: Path, *, tracer: Tracer) -> int:
    """Read your filled-in sheet, print how often each arm ranked first, then post your judgement to each arm's
    result in Langfuse: `human_rank` (1 = best), and for a rated set the four rubric scores and their mean
    `human_score`; a set's note becomes the comment on its rank. Every score has a stable id, so reading the sheet
    again updates rather than duplicates. A refused sheet posts nothing."""
    key = json.loads(sheet_path.with_suffix(".key.json").read_text(encoding="utf-8"))
    try:
        report = read_rankings(sheet_path.read_text(encoding="utf-8"), key)
    except SheetError as exc:
        print(f"grading file refused: {exc}")
        return 1
    print(f"graded setups: {report.graded}")
    for arm in report.first:
        print(f"arm {arm} ranked first: {report.first[arm]}")
    for setup_id, labels in report.rankings.items():
        print(f"{setup_id}: {' > '.join(key[setup_id][label] for label in labels)}")
    sidecar = sheet_path.with_suffix(".groups.json")
    if sidecar.exists():
        _print_group_verdicts(report, key, json.loads(sidecar.read_text(encoding="utf-8")))
    else:
        print(f"verdict: {ranking_verdict(report).message}")
    print(
        f"\n{_post_judgements(report, key, sheet_path.with_suffix('.traces.json'), tracer)}"
    )
    return 0


def _post_judgements(
    report: RankingReport,
    key: Mapping[str, Mapping[str, str]],
    traces_path: Path,
    tracer: Tracer,
) -> str:
    """Post every rank (and rating) to its arm's result; returns the line saying what was posted and what was not."""
    if not tracer.enabled:
        return "Langfuse: nothing posted (no LANGFUSE keys set)."
    if not traces_path.exists():
        return f"Langfuse: nothing posted (no traces file {traces_path.name}: the generation run was not recorded)."
    traces = json.loads(traces_path.read_text(encoding="utf-8"))
    ranks = rated = unrecorded = rejected = 0
    for setup, labels in report.rankings.items():
        for position, label in enumerate(labels, start=1):
            trace_id = traces.get(setup, {}).get(key[setup][label])
            if not trace_id:
                unrecorded += 1
                continue
            note = report.notes.get(setup, {}).get(label)
            sent = [
                tracer.score(
                    trace_id,
                    "human_rank",
                    float(position),
                    comment=note,
                    score_id=f"human_rank-{trace_id}",
                )
            ]
            rating = report.ratings.get(setup, {}).get(label)
            if rating is not None:
                given = [
                    (name, value)
                    for name, value in zip(RATING_NAMES, rating, strict=True)
                    if value is not None
                ]
                sent += [
                    tracer.score(
                        trace_id, name, float(value), score_id=f"{name}-{trace_id}"
                    )
                    for name, value in given
                ]
                mean_value = mean(value for _, value in given)
                sent.append(
                    tracer.score(
                        trace_id,
                        "human_score",
                        mean_value,
                        score_id=f"human_score-{trace_id}",
                    )
                )
                rated += 1
            if all(sent):
                ranks += 1
            else:
                rejected += 1
    parts = [
        f"Langfuse: posted {ranks} ranks" + (f" and {rated} ratings" if rated else "")
    ]
    if unrecorded:
        parts.append(f"{unrecorded} not posted (no recorded result)")
    if rejected:
        parts.append(
            f"{rejected} not posted (Langfuse rejected them; see the warnings above)"
        )
    return "; ".join(parts) + "."

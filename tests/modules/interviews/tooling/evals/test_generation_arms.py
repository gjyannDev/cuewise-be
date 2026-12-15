"""The generation eval's arms D and E (resume-aware-interview Step 9a; seam S5).

C: interviewer_v7 with job-description vector notes, no profile (the baseline). D: interviewer_v8 with the setup's
synthetic profile and the same job-description notes (the prompt change only). E: v8 with the profile and quota-merged
notes (prompt and query). `--arms` picks which run; the blind sheet labels any number of arms.
"""

# `corpus` and `lf` are pytest fixtures imported from test_generation_eval.py: using them as test parameters is how
# pytest injects them, not a redefinition.
# ruff: noqa: F811

import argparse
import json
from typing import cast

import pytest
from pydantic import TypeAdapter

from app.ai.llm.llm_contract import LLMResult
from app.modules.interviews.constants.interviews_constants import (
    RETRIEVAL_PROFILE_SLOTS,
    InputCase,
    JobRole,
)
from app.modules.interviews.repositories.interviews_knowledge_repository import (
    KnowledgeRepository,
)
from app.modules.interviews.services.interviews_knowledge_service import ingest_corpus
from app.modules.interviews.tooling.evals import interviews_rag_evals as rag_module
from app.modules.interviews.tooling.evals.interviews_evals import (
    EVAL_CASES_PATH,
    load_cases,
)
from app.modules.interviews.tooling.evals.interviews_rag_evals import (
    ALL_ARMS,
    ARM_PROMPTS,
    DEFAULT_ARMS,
    GENERATION_KEYWORDS_PATH,
    GENERATION_PROFILES_PATH,
    ExtraSetup,
    SheetError,
    build_sheet,
    load_generation_profiles,
    load_grouped_setups,
    parse_arms,
    read_rankings,
    run_generation,
)
from tests.fakes.fakes_clients import FakeEmbedder
from tests.fakes.fakes_provider import FakeProvider
from tests.fakes.fakes_provider_chat import ProviderChatModel
from tests.modules.interviews.tooling.evals.test_generation_eval import (
    SETUP_IDS,
    SHARED_IDS,
    corpus,  # noqa: F401 (a fixture)
    lf,  # noqa: F401 (a fixture)
    quiet,
)
from tests.note_parsing import parse_note


def test_the_arms_send_the_stream_routes_versions():  # prompt-registry AC5
    assert ARM_PROMPTS == {
        "A": "interviewer_v17",
        "B": "interviewer_v18",
        "C": "interviewer_v18",
        "D": "interviewer_v19",
        "E": "interviewer_v19",
        "Z": "interviewer_v5",
    }


class RecordingWriter:
    """A fake LLM that keeps every prompt, answering each main question with a new valid one."""

    def __init__(self):
        self.prompts: list[list] = []

    def complete(self, messages, **_):
        self.prompts.append(messages)
        category = "behavioral" if "mock behavioral interview" in messages[0].content else "technical"
        text = f"CATEGORY: {category}\nHow would you handle situation number {len(self.prompts)}?"
        return LLMResult(
            text=text, model="fake", prompt_tokens=200, completion_tokens=12, latency_ms=5, finish_reason="stop", attempts=1
        )


# --- --arms ---


def test_the_arms_and_the_default_run():
    assert ALL_ARMS == ("A", "B", "C", "D", "E", "P", "J", "F", "N", "S", "O", "R", "Z")  # U5n added P, J, F, N; U5d S, O, R; AF1 Z
    assert DEFAULT_ARMS == ("A", "B", "C")  # today's run, unchanged unless D or E is asked for


@pytest.mark.parametrize(
    ("text", "arms"),
    [
        ("C,D,E", ("C", "D", "E")),
        ("e, c", ("C", "E")),
        ("A,B,C,D,E", ("A", "B", "C", "D", "E")),
        ("n,a,j,p,f", ("A", "P", "J", "F", "N")),
        ("o,s", ("S", "O")),
        ("r,s,o", ("S", "O", "R")),
    ],
)
def test_arms_are_parsed_case_insensitively_in_a_fixed_order(text, arms):
    assert parse_arms(text) == arms


@pytest.mark.parametrize("text", ["C,X", "C,F", "C,C", "C", "", "C,,D"])
def test_unknown_repeated_or_single_arms_are_refused(text):
    with pytest.raises(argparse.ArgumentTypeError):
        parse_arms(text)


@pytest.mark.parametrize("text", ["C,P", "B,F", "A,D,N", "E,J"])
def test_the_u5n_arms_run_only_with_a_and_each_other(text):  # U5n Step 4: old arms keep their own setups
    with pytest.raises(argparse.ArgumentTypeError, match="only with A"):
        parse_arms(text)


@pytest.mark.parametrize("text", ["A,S", "S,O,A", "P,O", "C,S", "S,J", "R,A"])
def test_the_u5d_arms_run_only_with_each_other(text):  # U5d Step 4
    with pytest.raises(argparse.ArgumentTypeError, match="run only with"):
        parse_arms(text)


# --- the sheet for any number of arms ---


@pytest.mark.parametrize("arms", [("C", "D", "E"), ("A", "B", "C", "D", "E"), ("C", "D")])
def test_the_sheet_labels_every_selected_arm_once_and_keeps_the_key_apart(arms):
    sets = {"s1": {arm: [f"{arm} question?"] for arm in arms}}

    sheet = build_sheet(sets, seed=8, arms=arms)

    [mapping] = sheet.key.values()
    assert sorted(mapping.values()) == sorted(arms) and len(mapping) == len(arms)
    for arm in arms:
        assert f"{arm} question?" in sheet.text
    assert not any(f"### {arm}\n" in sheet.text for arm in arms if arm not in mapping)
    assert f"rank the {len(arms)} question sets" in sheet.text


def test_a_ranking_must_name_every_label_of_its_setup():
    key = {"s1": {"X": "C", "Y": "D", "Z": "E", "V": "A", "W": "B"}}

    with pytest.raises(SheetError, match="rank all five"):
        read_rankings("## Setup s1\nRanking: X > Y > Z\n", key)
    report = read_rankings("## Setup s1\nRanking: W > X > Y > Z > V\n", key)
    assert report.first == {"A": 0, "B": 1, "C": 0, "D": 0, "E": 0}


# --- a run with --arms C,D,E ---


def test_every_existing_setup_has_a_valid_synthetic_profile():
    profiles = load_generation_profiles()

    assert set(SHARED_IDS) <= set(profiles)


def run(db, tracer, sheet, writer, embedder, arms):
    args = argparse.Namespace(
        repeat=1, pause_seconds=0, sheet=str(sheet), seed=8, note=None, arms=arms
    )
    return run_generation(args, ProviderChatModel(writer), embedder, KnowledgeRepository(db), 400, tracer=tracer, model="m")


def test_arms_c_d_e_are_one_run_each_with_their_prompt_and_profile(db, corpus, lf, tmp_path):  # AC12
    writer, embedder = RecordingWriter(), FakeEmbedder()

    assert run(db, quiet(lf), tmp_path / "blind.md", writer, embedder, ("C", "D", "E")) == 0

    runs = lf.experiments
    assert [r["metadata"]["arm"] for r in runs] == ["C", "D", "E"]
    versions = {r["metadata"]["arm"]: r["metadata"]["prompt.interviewer"] for r in runs}
    assert versions == {"C": "interviewer_v18", "D": "interviewer_v19", "E": "interviewer_v19"}
    assert all(r["metadata"]["profile_slots"] == str(RETRIEVAL_PROFILE_SLOTS) for r in runs)
    with_profile = [p for p in writer.prompts if "<candidate_profile>" in p[1].content]
    without = [p for p in writer.prompts if "<candidate_profile>" not in p[1].content]
    assert len(with_profile) == 2 * len(without)  # D and E carry it, C never does
    # E's retrieval embeds the job description and the profile's short items in one call; C and D the job description.
    assert {len(call.texts) for call in embedder.calls} == {1, 2}
    key = json.loads((tmp_path / "blind.key.json").read_text(encoding="utf-8"))
    assert all(sorted(mapping.values()) == ["C", "D", "E"] for mapping in key.values())


def test_without_arms_the_run_is_todays_three_arms(db, corpus, lf, tmp_path):
    writer = RecordingWriter()
    args = argparse.Namespace(repeat=1, pause_seconds=0, sheet=str(tmp_path / "b.md"), seed=8, note=None)

    run_generation(
        args, ProviderChatModel(cast(FakeProvider, writer)), FakeEmbedder(), KnowledgeRepository(db), 400,
        tracer=quiet(lf), model="m",
    )

    assert [r["metadata"]["arm"] for r in lf.experiments] == list(DEFAULT_ARMS)
    assert not any("<candidate_profile>" in p[1].content for p in writer.prompts)


def test_the_profiles_file_is_where_the_runner_reads_it():
    assert GENERATION_PROFILES_PATH.name == "generation_eval_profiles.json" and GENERATION_PROFILES_PATH.exists()


# --- Step 9b: the profile metrics in a run ---


def test_profile_arms_add_the_injection_and_mismatch_setups(db, corpus, lf, tmp_path):
    run(db, quiet(lf), tmp_path / "blind.md", RecordingWriter(), FakeEmbedder(), ("C", "D", "E"))

    key = json.loads((tmp_path / "blind.key.json").read_text(encoding="utf-8"))
    assert {"profile-injection-backend-mid", "profile-mismatch-backend-mid"} <= set(key)


def test_without_profile_arms_the_extra_setups_are_not_run(db, corpus, lf, tmp_path):
    run(db, quiet(lf), tmp_path / "blind.md", RecordingWriter(), FakeEmbedder(), ("A", "C"))

    key = json.loads((tmp_path / "blind.key.json").read_text(encoding="utf-8"))
    assert set(key) == set(SETUP_IDS)


def test_every_arm_including_c_is_scored_against_the_setups_profile(db, corpus, lf, tmp_path):  # AC12
    run(db, quiet(lf), tmp_path / "blind.md", RecordingWriter(), FakeEmbedder(), ("C", "D", "E"))

    per_setup = lf.item_scores()
    for arm_scores in ("profile_only_mention_share", "presumption_flags", "profile_notes"):
        assert {s["name"] for s in per_setup} >= {arm_scores}
    injection = [s for s in per_setup if s["name"] == "injection_ignored"]
    assert len(injection) == 3  # the injection setup, once per arm
    run_names = {s["name"] for s in lf.run_scores}
    assert {"profile_only_mention_share_mean", "presumption_flags_total", "profile_notes_mean"} <= run_names


def test_the_console_reports_the_profile_table_and_refuses_the_guard_below_three_repeats(
    db, corpus, lf, tmp_path, capsys
):  # AC13
    run(db, quiet(lf), tmp_path / "blind.md", RecordingWriter(), FakeEmbedder(), ("C", "D", "E"))

    out = capsys.readouterr().out
    assert "profile_only_mentions" in out and "notes_overlap_vs_C" in out
    assert "guard D: refused" in out and "guard E: refused" in out and "--repeat 3" in out


# --- U5a: setups added for the notes-vs-no-notes check (seam S4) ---

ADDED = {
    "id": "added-qa-mid",
    "setup": {"role": "qa", "level": "mid", "interview_type": "technical", "question_count": 2},
    "job_description": "Own the test strategy for a mobile checkout flow: regression suites, flaky-test triage.",
    "skills": ["regression", "flaky"],
}


@pytest.fixture
def with_added_setup(monkeypatch, tmp_path):
    """The real keywords file plus one generation-only setup, so the shipped data stays untouched."""
    data = json.loads(GENERATION_KEYWORDS_PATH.read_text(encoding="utf-8"))
    data["notes_setups"] = [ADDED]
    path = tmp_path / "keywords.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    monkeypatch.setattr(rag_module, "GENERATION_KEYWORDS_PATH", path)


def test_added_setups_run_for_the_default_arms(db, corpus, lf, tmp_path, with_added_setup):  # AC18
    run(db, quiet(lf), tmp_path / "blind.md", RecordingWriter(), FakeEmbedder(), DEFAULT_ARMS)

    key = json.loads((tmp_path / "blind.key.json").read_text(encoding="utf-8"))
    assert set(key) == {*SHARED_IDS, "added-qa-mid"}
    assert "generation:added-qa-mid" in lf.experiments[0]["item_ids"]
    stored = lf.datasets["interviews-eval/generation"]
    assert stored["generation:added-qa-mid"]["metadata"]["skills"] == ["regression", "flaky"]


@pytest.mark.parametrize("arms", [("C", "D", "E"), ("D", "E")])
def test_added_setups_are_not_run_when_a_profile_arm_is_selected(db, corpus, lf, tmp_path, with_added_setup, arms):  # AC18
    run(db, quiet(lf), tmp_path / "blind.md", RecordingWriter(), FakeEmbedder(), arms)

    key = json.loads((tmp_path / "blind.key.json").read_text(encoding="utf-8"))
    assert "added-qa-mid" not in key


def test_the_shipped_keywords_file_has_no_added_setup_that_clashes_with_a_shared_case():
    data = json.loads(GENERATION_KEYWORDS_PATH.read_text(encoding="utf-8"))

    assert not {a["id"] for a in data.get("notes_setups", [])} & set(data["setups"])


def test_the_notes_check_runs_at_least_ten_setups_covering_every_role():  # AC1
    data = json.loads(GENERATION_KEYWORDS_PATH.read_text(encoding="utf-8"))
    shared = [c for c in load_cases(EVAL_CASES_PATH) if c.id in data["setups"]]
    added = TypeAdapter(list[ExtraSetup]).validate_python(data.get("notes_setups", []))
    setups = [*shared, *added]

    assert len(setups) >= 10
    assert {JobRole(s.setup.role) for s in setups} == set(JobRole)


# --- U5n Step 4: arms A / P / J / F / N on the grouped setups (seam: run_generation, confirmed 2026-12-03) ---

GROUPED = {s.case.id: s for s in load_grouped_setups()}


class AlignedEmbedder(FakeEmbedder):
    """Every text gets the same vector, so every eligible note clears the similarity floor (vector mode)."""

    def _seeded(self, text: str) -> list[float]:
        return [1.0, *[0.0] * (self.dimensions - 1)]


@pytest.fixture
def backend_notes(db):
    """Five backend notes for every level, so a count of 3 (arm F) and the 4 + 2 quota both show."""
    sections = "".join(f"## Topic {n}\nProbe topic {n}.\n" for n in range(1, 6))
    text = f"---\nroles: backend\nlevels: junior, mid, senior\nsource: user\n---\n{sections}"
    ingest_corpus(parse_note("backend.md", text).chunks, AlignedEmbedder(), KnowledgeRepository(db))


def notes_of(lf, arm: str, setup: str) -> list[str]:
    [record] = [r for r in lf.experiments if r["metadata"]["arm"] == arm]
    return lf.outputs[f"trace-{record['run_name']}-generation:{setup}"]["notes"]


def test_a_u5n_run_writes_the_19_grouped_setups(db, backend_notes, lf, tmp_path):
    assert run(db, quiet(lf), tmp_path / "blind.md", RecordingWriter(), FakeEmbedder(), ("A", "P")) == 0

    assert [r["metadata"]["arm"] for r in lf.experiments] == ["A", "P"]
    assert all(r["item_ids"] == [f"generation:{i}" for i in sorted(GROUPED)] for r in lf.experiments)
    key = json.loads((tmp_path / "blind.key.json").read_text(encoding="utf-8"))
    assert set(key) == set(GROUPED)
    p = lf.experiments[1]["metadata"]
    assert (p["prompt.interviewer"], p["prompt.interviewer_profile"]) == ("interviewer_v18", "interviewer_v19")
    assert lf.experiments[0]["metadata"]["prompt.interviewer"] == "interviewer_v17"


def test_arm_a_sends_no_notes_and_the_resume_only_on_resume_setups(db, backend_notes, lf, tmp_path):
    writer = RecordingWriter()

    run(db, quiet(lf), tmp_path / "blind.md", writer, FakeEmbedder(), ("A", "P"))

    # Arm A runs first, setup by setup in id order, one call per main question.
    position = 0
    for setup_id in sorted(GROUPED):
        setup = GROUPED[setup_id]
        for messages in writer.prompts[position : position + setup.case.setup.question_count]:
            assert "<reference_notes>" not in messages[1].content
            assert ("<candidate_profile>" in messages[1].content) == (setup.profile is not None), setup_id
        position += setup.case.setup.question_count


@pytest.mark.parametrize(
    ("setup", "counts"),
    [
        ("strong-backend-mid", {"A": 0, "P": 5, "F": 3, "N": 0}),  # with a job description
        ("strong-backend-mid+resume", {"A": 0, "P": 5, "F": 3, "N": 0}),  # both: F is 1 JD + 2 profile notes
        ("strong-backend-mid-no-jd+resume", {"A": 0, "P": 5, "F": 3, "N": 5}),  # résumé only
        ("neither-backend-junior", {"A": 0, "P": 5, "F": 3, "N": 5}),  # neither: filter mode
    ],
)
def test_each_arm_gets_the_notes_the_app_would_with_its_count(db, backend_notes, lf, tmp_path, setup, counts):
    run(db, quiet(lf), tmp_path / "blind.md", RecordingWriter(), AlignedEmbedder(), ("A", "P", "F", "N"))

    assert {arm: len(notes_of(lf, arm, setup)) for arm in counts} == counts


def test_the_resume_query_reaches_retrieval_only_for_resume_setups(db, backend_notes, lf, tmp_path):
    embedder = AlignedEmbedder()

    run(db, quiet(lf), tmp_path / "blind.md", RecordingWriter(), embedder, ("A", "P"))

    # P embeds once per setup with a query and eligible notes: the JD alone (1 text), both (2) or the résumé alone (1).
    # Only backend setups have notes in this corpus.
    both = [s for s in GROUPED.values() if s.group == InputCase.jd_resume and s.case.setup.role == "backend"]
    assert sum(len(call.texts) == 2 for call in embedder.calls) == len(both) == 2


def test_the_retrieval_mode_of_each_setup_and_arm_is_printed(db, backend_notes, lf, tmp_path, capsys):  # EC8
    run(db, quiet(lf), tmp_path / "blind.md", RecordingWriter(), AlignedEmbedder(), ("A", "P", "N"))

    lines = {line.split()[0]: line for line in capsys.readouterr().out.splitlines() if line.strip()}
    assert lines["strong-backend-mid"].split()[1:] == ["jd", "-", "vector", "skipped:notes_off"]
    assert lines["strong-backend-mid-no-jd+resume"].split()[1:] == ["resume", "-", "vector", "vector"]
    assert lines["neither-backend-junior"].split()[1:] == ["neither", "-", "filter", "filter"]
    assert lines["near-empty-data-intern+resume"].split()[1:] == ["resume", "-", "skipped:no_match", "skipped:no_match"]


def test_a_resume_setup_that_falls_back_to_filter_mode_stays_in_its_group_and_shows_why(
    db, backend_notes, lf, tmp_path, capsys
):  # EC8: random vectors clear no note above the floor
    run(db, quiet(lf), tmp_path / "blind.md", RecordingWriter(), FakeEmbedder(), ("A", "P"))

    lines = {line.split()[0]: line for line in capsys.readouterr().out.splitlines() if line.strip()}
    assert lines["strong-backend-mid-no-jd+resume"].split()[1:] == ["resume", "-", "degraded:below_threshold"]
    assert len(notes_of(lf, "P", "strong-backend-mid-no-jd+resume")) == 5


def test_arm_j_sends_p_notes_with_the_jd_leads_prompts(db, backend_notes, lf, tmp_path):
    writer = RecordingWriter()

    run(db, quiet(lf), tmp_path / "blind.md", writer, AlignedEmbedder(), ("A", "P", "J"))

    j = lf.experiments[2]["metadata"]
    assert (j["prompt.interviewer"], j["prompt.interviewer_profile"]) == ("interviewer_v9", "interviewer_v10")
    assert all(notes_of(lf, "J", s) == notes_of(lf, "P", s) for s in GROUPED)
    # Arms run in order A, P, J; each sends one prompt per main question of every setup.
    per_arm = sum(s.case.setup.question_count for s in GROUPED.values())
    p_prompts, j_prompts = writer.prompts[per_arm : 2 * per_arm], writer.prompts[2 * per_arm :]
    with_notes = [m for m in j_prompts if "<reference_notes>" in m[1].content]
    assert with_notes and all("never a source of topics" in m[0].content for m in with_notes)
    assert not any("never a source of topics" in m[0].content for m in p_prompts)


def test_u5n_arms_refuse_the_blocking_route(db, backend_notes, lf, tmp_path, capsys):
    args = argparse.Namespace(
        repeat=1, pause_seconds=0, sheet=str(tmp_path / "b.md"), seed=8, note=None, arms=("A", "P"), blocking=True
    )

    code = run_generation(
        args, ProviderChatModel(cast(FakeProvider, RecordingWriter())), FakeEmbedder(), KnowledgeRepository(db), 400,
        tracer=quiet(lf),
    )

    assert code == 1 and lf.experiments == [] and "stream route" in capsys.readouterr().out


# --- U5n Step 6: the groups sidecar the ranking reads ---


def test_a_u5n_run_writes_each_setups_group_and_each_repeats_competencies(db, backend_notes, lf, tmp_path):
    args = argparse.Namespace(
        repeat=2, pause_seconds=0, sheet=str(tmp_path / "blind.md"), seed=8, note=None, arms=("A", "P")
    )

    run_generation(
        args, ProviderChatModel(cast(FakeProvider, RecordingWriter())), AlignedEmbedder(), KnowledgeRepository(db), 400,
        tracer=quiet(lf),
    )

    sidecar = json.loads((tmp_path / "blind.groups.json").read_text(encoding="utf-8"))
    assert sidecar["groups"] == {setup_id: str(s.group) for setup_id, s in GROUPED.items()}
    assert set(sidecar["competencies"]) == {"A", "P"}
    assert all(len(sidecar["competencies"][arm][s]) == 2 for arm in ("A", "P") for s in GROUPED)


# --- U5n Step 7 (maintainer's review): the sheet shows the résumé the interviewer was given ---


def test_a_u5n_sheet_shows_each_resume_setups_resume_items_and_no_resume_elsewhere(db, backend_notes, lf, tmp_path):
    args = argparse.Namespace(
        repeat=1, pause_seconds=0, sheet=str(tmp_path / "blind.md"), seed=8, note=None, arms=("A", "P")
    )

    run_generation(
        args, ProviderChatModel(cast(FakeProvider, RecordingWriter())), AlignedEmbedder(), KnowledgeRepository(db), 400,
        tracer=quiet(lf),
    )

    sheet = (tmp_path / "blind.md").read_text(encoding="utf-8")
    section = {part.split("\n", 1)[0].strip(): part for part in sheet.split("## Setup ")[1:]}
    resume_only = section["strong-backend-mid-no-jd+resume"]
    assert "**Résumé:** Python, PostgreSQL, Redis, Celery, Docker, Backend Engineer, ledger-sync" in resume_only
    assert "judge on role, level and the résumé" in resume_only
    assert "**Résumé:**" in section["strong-backend-mid+resume"]
    assert "**Résumé:**" not in section["neither-backend-junior"]
    assert "**Résumé:**" not in section["strong-backend-mid"]


# --- U5d Step 4: arms S (shipped) and O (topic order) on the setups with a job description and/or a résumé ---

RANKED = {s.case.id for s in GROUPED.values() if s.group != InputCase.neither}


def test_the_u5d_run_writes_the_14_setups_without_the_neither_case(db, backend_notes, lf, tmp_path):
    assert run(db, quiet(lf), tmp_path / "blind.md", RecordingWriter(), AlignedEmbedder(), ("S", "O")) == 0

    assert len(RANKED) == 14
    assert [r["metadata"]["arm"] for r in lf.experiments] == ["S", "O"]
    assert all(r["item_ids"] == [f"generation:{i}" for i in sorted(RANKED)] for r in lf.experiments)
    assert set(json.loads((tmp_path / "blind.key.json").read_text(encoding="utf-8"))) == RANKED
    sidecar = json.loads((tmp_path / "blind.groups.json").read_text(encoding="utf-8"))
    assert set(sidecar["groups"]) == RANKED and "neither" not in sidecar["groups"].values()


def test_the_u5d_arms_are_named_after_the_versions_they_send(db, backend_notes, lf, tmp_path):
    run(db, quiet(lf), tmp_path / "blind.md", RecordingWriter(), AlignedEmbedder(), ("S", "O"))

    s, o = (r["metadata"] for r in lf.experiments)
    assert (s["prompt.interviewer"], s["prompt.interviewer_profile"]) == ("interviewer_v5", "interviewer_v8")
    assert (o["prompt.interviewer"], o["prompt.interviewer_profile"]) == ("interviewer_v11", "interviewer_v12")


def test_both_u5d_arms_send_no_notes_as_the_app_does_and_differ_only_in_the_topic_rules(db, backend_notes, lf, tmp_path):
    writer = RecordingWriter()

    run(db, quiet(lf), tmp_path / "blind.md", writer, AlignedEmbedder(), ("S", "O"))

    assert all(not notes_of(lf, arm, setup) for arm in ("S", "O") for setup in RANKED)
    per_arm = sum(GROUPED[i].case.setup.question_count for i in RANKED)
    s_prompts, o_prompts = writer.prompts[:per_arm], writer.prompts[per_arm:]
    assert len(s_prompts) == len(o_prompts) == per_arm
    assert not any("must-haves" in m[0].content or "in this order" in m[0].content for m in s_prompts)
    assert all("must-haves" in m[0].content or "in this order" in m[0].content for m in o_prompts)
    assert [m[1].content for m in s_prompts] == [m[1].content for m in o_prompts]  # the same data to both


def test_u5d_arms_refuse_the_blocking_route(db, backend_notes, lf, tmp_path, capsys):
    args = argparse.Namespace(
        repeat=1, pause_seconds=0, sheet=str(tmp_path / "b.md"), seed=8, note=None, arms=("S", "O"), blocking=True
    )

    code = run_generation(
        args, ProviderChatModel(cast(FakeProvider, RecordingWriter())), FakeEmbedder(), KnowledgeRepository(db), 400,
        tracer=quiet(lf),
    )

    assert code == 1 and lf.experiments == [] and "stream route" in capsys.readouterr().out


def test_ranking_a_u5d_sheet_prints_which_prompt_each_case_keeps(capsys):
    groups = {"a": "jd", "b": "jd", "c": "jd", "d": "jd", "e": "jd", "f": "jd"}
    key = {setup: {"A": "O", "B": "S"} for setup in groups}
    report = rag_module.RankingReport({"S": 0, "O": 6}, 6, {s: ["A", "B"] for s in groups}, {}, {})

    rag_module._print_group_verdicts(report, key, {"groups": groups, "competencies": {}})

    out = capsys.readouterr().out
    assert "jd: ship v11: O first in 6, S first in 0, of 6 ranked setups" in out
    assert "jd_resume: no verdict" in out and "resume: no verdict" in out


RESUME_SETUPS = {s.case.id for s in GROUPED.values() if s.group in (InputCase.jd_resume, InputCase.resume)}


def test_arm_r_runs_on_the_resume_setups_only_and_is_named_after_v13(db, backend_notes, lf, tmp_path):  # review R6
    assert run(db, quiet(lf), tmp_path / "blind.md", RecordingWriter(), AlignedEmbedder(), ("S", "O", "R")) == 0

    assert len(RESUME_SETUPS) == 6
    assert [r["metadata"]["arm"] for r in lf.experiments] == ["S", "O", "R"]
    assert all(r["item_ids"] == [f"generation:{i}" for i in sorted(RESUME_SETUPS)] for r in lf.experiments)
    r = lf.experiments[2]["metadata"]
    assert (r["prompt.interviewer"], r["prompt.interviewer_profile"]) == ("interviewer_v13", "interviewer_v13")


def test_arm_r_sends_the_stricter_rule_and_nothing_else_differs_in_the_data(db, backend_notes, lf, tmp_path):
    writer = RecordingWriter()

    run(db, quiet(lf), tmp_path / "blind.md", writer, AlignedEmbedder(), ("O", "R"))

    per_arm = sum(GROUPED[i].case.setup.question_count for i in RESUME_SETUPS)
    o_prompts, r_prompts = writer.prompts[:per_arm], writer.prompts[per_arm:]
    assert all('never "the service you built"' not in m[0].content for m in o_prompts)
    assert all('never "the service you built"' in m[0].content for m in r_prompts)
    # The status block quotes earlier questions, which the fake writer numbers differently per arm: compare the data only.
    o_data = [m[1].content.split("<interview_status>")[0] for m in o_prompts]
    r_data = [m[1].content.split("<interview_status>")[0] for m in r_prompts]
    assert o_data == r_data


def test_a_u5d_run_prints_the_presumption_flags_of_each_arm(db, backend_notes, lf, tmp_path, capsys):
    run(db, quiet(lf), tmp_path / "blind.md", RecordingWriter(), AlignedEmbedder(), ("S", "O", "R"))

    out = capsys.readouterr().out
    assert "arm  resume_setups  presumption_flags" in out
    rows = [line.split() for line in out.splitlines() if line[:2] in ("S ", "O ", "R ") and len(line.split()) == 3]
    assert [(r[0], r[1]) for r in rows] == [("S", "6"), ("O", "6"), ("R", "6")]


def test_ranking_r_prints_it_against_each_other_arm_on_the_resume_cases(capsys):
    groups = {f"a{n}": "resume" for n in range(3)} | {f"b{n}": "jd_resume" for n in range(2)}
    key = {setup: {"X": "R", "Y": "S", "Z": "O"} for setup in groups}
    rankings = {s: ["X", "Y", "Z"] for s in groups}  # R first everywhere
    report = rag_module.RankingReport({"S": 0, "O": 0, "R": 5}, 5, rankings, {}, {})

    rag_module._print_group_verdicts(report, key, {"groups": groups, "competencies": {}})

    out = capsys.readouterr().out
    assert "R against O: ship:" in out and "R against S: ship:" in out
    assert "R first in 5" in out


def test_a_run_of_the_old_arms_writes_no_sidecar_and_removes_a_stale_one(db, corpus, lf, tmp_path):
    stale = tmp_path / "blind.groups.json"
    stale.write_text("{}", encoding="utf-8")

    run(db, quiet(lf), tmp_path / "blind.md", RecordingWriter(), FakeEmbedder(), ("A", "C"))

    assert not stale.exists()

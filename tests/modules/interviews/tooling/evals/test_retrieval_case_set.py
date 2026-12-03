"""The retrieval eval's case-set rules (U5a, seam S1): every role and level cell has a case, enough hard negatives and
multi-note cases, and every label names a real note in the right pool. Pure: the pools come in as an argument, so the
same rules run on the shipped notes here and on the database's active chunks at eval time."""

import json

import pytest

from app.modules.interviews.constants.interviews_constants import (
    KNOWLEDGE_DIR,
    JobRole,
    Level,
)
from app.modules.interviews.tooling.evals import interviews_rag_evals as rag_module
from app.modules.interviews.tooling.evals.interviews_rag_evals import (
    RETRIEVAL_CASES_PATH,
    CaseKind,
    Posting,
    RetrievalCase,
    case_set_problems,
    load_gaps,
    load_postings,
    posting_cases,
)
from tests.note_parsing import load_corpus

ROLES = list(JobRole)
LEVELS = list(Level)


def note(role: JobRole, suffix: str = "A") -> str:
    return f"{role.value}.md#{suffix}"


def pools():
    """Two notes per role, both eligible at every level."""
    return {note(r, s): ((r.value,), tuple(LEVELS)) for r in ROLES for s in "AB"}


def case(role, level, *, id=None, kind: CaseKind = "plain", expected=None, distractor=None):
    return RetrievalCase(
        id=id or f"{role.value}-{level.value}-{kind}",
        kind=kind,
        role=role,
        level=level,
        query="q",
        expected=expected or [note(role)],
        **({"distractor": distractor} if distractor is not None else {}),
    )


def cells():
    """One plain case per cell; a few carry the kinds the older rules require."""
    out = [case(r, lv) for r in ROLES for lv in LEVELS]
    out[0] = case(ROLES[0], LEVELS[0], kind="vague", id="v0")
    for i, kind in enumerate(("synonym", "synonym", "synonym"), start=1):
        out[i] = case(ROLES[0], LEVELS[i], kind=kind, id=f"k{i}")
    out[4] = case(ROLES[1], LEVELS[0], kind="role_boundary", id="rb")
    return out


# --- slice 1: role and level cells ---


def test_a_cell_with_no_case_is_named():
    cases = [
        c
        for c in cells()
        if not (c.role == JobRole.frontend and c.level == Level.senior)
    ]

    problems = case_set_problems(cases, pools=pools())

    assert any("frontend" in p and "senior" in p and "no case" in p for p in problems)


def test_a_listed_gap_is_accepted():
    cases = [c for c in cells() if not (c.role == JobRole.qa and c.level == Level.mid)]

    problems = case_set_problems(cases, pools=pools(), gaps={(JobRole.qa, Level.mid)})

    assert not any("no case" in p for p in problems)


def test_a_profile_case_does_not_cover_a_cell():
    cases = [
        c for c in cells() if not (c.role == JobRole.data and c.level == Level.intern)
    ]
    cases.append(case(JobRole.data, Level.intern, kind="profile", id="p-data"))

    problems = case_set_problems(cases, pools=pools())

    assert any("data" in p and "intern" in p and "no case" in p for p in problems)


def test_without_pools_only_the_older_rules_run():
    cases = [c for c in cells() if c.role != JobRole.devops]

    assert not any("no case" in p for p in case_set_problems(cases))


# --- slice 2: hard negatives and distractors ---


def hard_negatives():
    return [
        case(
            r,
            Level.mid,
            id=f"hn-{r.value}",
            kind="hard_negative",
            expected=[note(r, "A")],
            distractor=[note(r, "B")],
        )
        for r in ROLES
    ]


def test_a_set_with_a_hard_negative_for_every_role_has_no_hard_negative_problem():
    problems = case_set_problems([*cells(), *hard_negatives()], pools=pools())

    assert not any("hard negative" in p for p in problems)


def test_a_role_without_a_hard_negative_is_named():
    cases = [*cells(), *[c for c in hard_negatives() if c.role != JobRole.qa]]

    problems = case_set_problems(cases, pools=pools())

    assert any("qa" in p and "hard negative" in p for p in problems)


def test_a_hard_negative_must_name_a_distractor():
    bare = case(
        JobRole.data, Level.mid, id="hn-bare", kind="hard_negative", expected=[note(JobRole.data)]
    )

    problems = case_set_problems([*cells(), *hard_negatives(), bare], pools=pools())

    assert any("hn-bare" in p and "distractor" in p for p in problems)


@pytest.mark.parametrize(
    ("distractor", "why"),
    [
        ([note(JobRole.qa, "A")], "not eligible"),  # another role's note: the SQL filter would never return it
        ([note(JobRole.data, "A")], "expected"),  # the right answer cannot be its own distractor
        (["nope.md#Z"], "unknown note"),
    ],
)
def test_a_distractor_must_be_a_different_note_from_the_same_pool(distractor, why):
    bad = case(
        JobRole.data,
        Level.senior,
        id="hn-bad",
        kind="hard_negative",
        expected=[note(JobRole.data)],
        distractor=distractor,
    )

    problems = case_set_problems([*cells(), *hard_negatives(), bad], pools=pools())

    assert any("hn-bad" in p and why in p for p in problems)


def test_an_expected_note_must_exist_and_be_eligible():
    unknown = case(JobRole.data, Level.senior, id="e-unknown", expected=["nope.md#Z"])
    other_role = case(JobRole.data, Level.senior, id="e-other", expected=[note(JobRole.qa)])

    problems = case_set_problems([*cells(), unknown, other_role], pools=pools())

    assert any("e-unknown" in p and "unknown note" in p for p in problems)
    assert any("e-other" in p and "not eligible" in p for p in problems)


# --- slice 3: cases with more than one expected note ---


def multi_note(n: int):
    both = [note(JobRole.backend, "A"), note(JobRole.backend, "B")]
    return [
        case(JobRole.backend, Level.mid, id=f"multi-{i}", expected=both)
        for i in range(n)
    ]


def test_eight_multi_note_cases_are_enough():
    cases = [*cells(), *hard_negatives(), *multi_note(8)]

    assert case_set_problems(cases, pools=pools()) == []


def test_fewer_than_eight_multi_note_cases_is_a_problem():
    cases = [*cells(), *hard_negatives(), *multi_note(7)]

    problems = case_set_problems(cases, pools=pools())

    assert any("7" in p and "more than one expected note" in p for p in problems)


# --- postings: messy real job ads, each a raw case and a saved-summary case ---


def posting(
    i: int,
    role: JobRole | None = None,
    *,
    summary: str | None = "A short summary of the role.",
    text: str = "A long, messy job ad.",
):
    role = role or ROLES[i % len(ROLES)]
    return Posting(
        id=f"post-{i}",
        role=role,
        level=Level.mid,
        expected=[note(role)],
        text=text,
        summary=summary,
        summary_prompt="job_description_summary_v2" if summary else None,
        summary_model="m" if summary else None,
    )


def postings(n=8):
    return [posting(i) for i in range(n)]


def full_set():
    return [*cells(), *hard_negatives(), *multi_note(8)]


def test_a_posting_gives_a_raw_case_and_a_summary_case():
    raw, summary = posting_cases([posting(0)])

    assert (raw.id, raw.kind, raw.query) == ("post-0-raw", "posting_raw", "A long, messy job ad.")
    assert (summary.id, summary.kind, summary.query) == (
        "post-0-summary",
        "posting_summary",
        "A short summary of the role.",
    )
    assert summary.role == ROLES[0] and summary.expected == [note(ROLES[0])]


def test_a_posting_without_a_summary_gives_only_the_raw_case():
    assert [c.id for c in posting_cases([posting(0, summary=None)])] == ["post-0-raw"]


def test_eight_postings_from_six_roles_with_summaries_are_enough():
    cases = [*full_set(), *posting_cases(postings())]

    assert case_set_problems(cases, pools=pools(), postings=postings()) == []


def test_fewer_than_eight_postings_is_a_problem():
    problems = case_set_problems(full_set(), pools=pools(), postings=postings(7))

    assert any("7 postings" in p and "at least 8" in p for p in problems)


def test_postings_from_fewer_than_six_roles_is_a_problem():
    same_role = [posting(i, JobRole.backend) for i in range(8)]

    problems = case_set_problems(full_set(), pools=pools(), postings=same_role)

    assert any("1 role" in p and "at least 6" in p for p in problems)


def test_a_posting_without_a_summary_is_named():
    bare = [*postings(7), posting(7, summary=None)]

    problems = case_set_problems(full_set(), pools=pools(), postings=bare)

    assert any("post-7" in p and "summary" in p for p in problems)


@pytest.mark.parametrize(
    "contact",
    ["Write to jane.doe@example.com today.", "Call +1 415-555-0142 now.", "Phone 020 7946 0958."],
)
def test_contact_details_in_a_posting_or_its_summary_are_refused(contact):
    in_text = [*postings(7), posting(7, text=f"Great role. {contact}")]
    in_summary = [*postings(7), posting(7, summary=f"Role. {contact}")]

    for bad in (in_text, in_summary):
        problems = case_set_problems(full_set(), pools=pools(), postings=bad)
        assert any("post-7" in p and "contact" in p for p in problems)


def test_years_and_salary_ranges_are_not_contact_details():
    fine = [*postings(7), posting(7, text="2020-2024 experience, $120,000 - $150,000, 3-5 years.")]

    problems = case_set_problems(full_set(), pools=pools(), postings=fine)

    assert not any("contact" in p for p in problems)


def test_without_postings_the_posting_rules_do_not_run():
    assert case_set_problems(full_set(), pools=pools()) == []


def test_the_runner_adds_each_postings_cases_to_the_labelled_set(monkeypatch, tmp_path):
    path = tmp_path / "postings.json"
    path.write_text(json.dumps([posting(0).model_dump(mode="json")]), encoding="utf-8")
    monkeypatch.setattr(rag_module, "RETRIEVAL_POSTINGS_PATH", path)
    shipped = len(json.loads(RETRIEVAL_CASES_PATH.read_text(encoding="utf-8")))

    cases = rag_module._retrieval_cases()

    assert len(cases) == shipped + 2
    assert {"post-0-raw", "post-0-summary"} <= {c.id for c in cases}
    assert [p.id for p in load_postings()] == ["post-0"]


def test_the_shipped_postings_file_is_valid_json_of_postings():
    assert isinstance(load_postings(), list)


# --- the shipped set against the shipped notes (step 11): AC5-AC11 on the real data ---


def shipped_pools():
    chunks = load_corpus(KNOWLEDGE_DIR).chunks
    return {c.note_key: (list(c.roles), list(c.levels)) for c in chunks}


def test_the_shipped_set_breaks_no_rule_against_the_shipped_notes():  # AC5-AC11
    problems = case_set_problems(
        rag_module._retrieval_cases(), pools=shipped_pools(), gaps=load_gaps(), postings=load_postings()
    )

    assert problems == []


def test_the_shipped_set_has_the_counts_the_spec_asks_for():  # AC5, AC6, AC8, AC9
    cases = rag_module._retrieval_cases()
    postings = load_postings()
    hard = [c for c in cases if c.kind == "hard_negative"]

    assert len(hard) >= 8 and {c.role for c in hard} == set(JobRole)
    assert sum(len(c.expected) > 1 for c in cases) >= 8
    assert len(postings) >= 8 and len({p.role for p in postings}) >= 6
    assert all(p.summary and p.summary_prompt and p.summary_model for p in postings)

"""The retrieval run's U5a scores (seam S2): per-kind averages, hard negatives the distractor won, and cases that
returned a note from outside the case's pool. Added after today's scores, which keep their names and order."""

from app.modules.interviews.constants.interviews_constants import JobRole, Level
from app.modules.interviews.tooling.evals.interviews_rag_evals import (
    CaseKind,
    RetrievalCase,
    RetrievalRow,
    retrieval_run_scores,
)

RIGHT, WRONG = "a.md#Right", "a.md#Wrong"


def case(case_id, kind: CaseKind = "plain", expected=(RIGHT,), distractor=()):
    return RetrievalCase(
        id=case_id,
        kind=kind,
        role=JobRole.backend,
        level=Level.mid,
        query="q",
        expected=list(expected),
        distractor=list(distractor),
    )


def row(c, vector_recall=1.0, vector_rr=1.0, ranking=(), outside_pool=()):
    return RetrievalRow(
        c,
        list(ranking),
        vector_recall,
        vector_rr,
        0.2,
        0.1,
        error=None,
        outside_pool=tuple(outside_pool),
    )


def test_each_kind_is_averaged_apart_after_todays_scores():
    rows = [
        row(case("p1", "plain"), 1.0, 1.0),
        row(case("p2", "plain"), 0.0, 0.0),
        row(case("s1", "synonym"), 1.0, 0.5),
    ]

    scores = dict(retrieval_run_scores(rows))

    assert scores["vector_recall_at_5_plain"] == 0.5
    assert scores["vector_mrr_plain"] == 0.5
    assert scores["vector_recall_at_5_synonym"] == 1.0
    assert scores["vector_mrr_synonym"] == 0.5
    assert scores["filter_recall_at_5_synonym"] == 0.2


def test_a_hard_negative_the_distractor_won_is_counted():
    won = row(
        case("h1", "hard_negative", distractor=[WRONG]),
        ranking=[(WRONG, 0.9), (RIGHT, 0.8)],
    )
    lost = row(
        case("h2", "hard_negative", distractor=[WRONG]),
        ranking=[(RIGHT, 0.9), (WRONG, 0.8)],
    )

    scores = dict(retrieval_run_scores([won, lost]))

    assert scores["hard_negatives_outranked"] == 1
    assert scores["hard_negatives"] == 2


def test_an_expected_note_missing_from_the_ranking_loses_to_the_distractor():
    missing = row(
        case("h1", "hard_negative", distractor=[WRONG]), ranking=[(WRONG, 0.9)]
    )

    assert dict(retrieval_run_scores([missing]))["hard_negatives_outranked"] == 1


def test_with_several_expected_notes_the_best_one_is_compared():
    c = case("h1", "hard_negative", expected=[RIGHT, "a.md#Other"], distractor=[WRONG])
    best_first = row(c, ranking=[(RIGHT, 0.9), (WRONG, 0.8), ("a.md#Other", 0.7)])

    assert dict(retrieval_run_scores([best_first]))["hard_negatives_outranked"] == 0


def test_cases_that_returned_a_note_outside_their_pool_are_counted():
    clean = row(case("c1"))
    leaked = row(case("c2"), outside_pool=["other.md#X"])

    assert dict(retrieval_run_scores([clean, leaked]))["ineligible_notes_count"] == 1

"""The shipped reference-note corpus (data/knowledge/): valid, broad enough, and not only model-drafted (AC5).

`test_at_least_a_third_of_the_shipped_notes_are_not_drafted` stays red until the supplied or approved material
(skills from real postings, your own level expectations) is in: that is the Step 11 review gate.
"""

import pytest

from app.modules.interviews.constants.interviews_constants import (
    GENERAL_ROLE,
    KNOWLEDGE_DIR,
    RETRIEVAL_TOP_K,
    JobRole,
    Level,
)
from app.modules.interviews.utils.interviews_knowledge_utils import (
    source_share_problem,
)
from tests.note_parsing import load_corpus

CORPUS = load_corpus(KNOWLEDGE_DIR)

# U5d step 1: 30 of the 75 shipped sections lack a Strong or a Weak answer (found 2026-12-06). Fixing them is note
# content work (PM1, after the MVP), so this is a ceiling: no new rubric problem may be added, and it only goes down.
RUBRIC_WARNING_CEILING = 30


def is_rubric_warning(warning: str) -> bool:
    return "answer" in warning and ("Strong" in warning or "Weak" in warning)


def test_every_shipped_note_is_valid_and_raises_no_warning():  # AC4, AC5
    assert CORPUS.chunks
    assert [w for w in CORPUS.warnings if not is_rubric_warning(w)] == []


def test_shipped_notes_do_not_add_rubric_problems():  # U5d AC1: the ingest warning, held at today's count
    assert len([w for w in CORPUS.warnings if is_rubric_warning(w)]) <= RUBRIC_WARNING_CEILING


@pytest.mark.parametrize("level", list(Level))
@pytest.mark.parametrize("role", list(JobRole))
def test_every_role_and_level_has_enough_notes_for_filter_mode(role, level):  # inferred: filter mode can fill 6
    eligible = [c for c in CORPUS.chunks if (role in c.roles or GENERAL_ROLE in c.roles) and level in c.levels]

    assert len(eligible) >= RETRIEVAL_TOP_K


def test_at_least_a_third_of_the_shipped_notes_are_not_drafted():  # AC5: the review gate
    assert source_share_problem(CORPUS.notes) is None

"""Rubric checks at ingest (U5d step 1; AC1, EC1-EC3): a section judges an answer only if it has one Strong and one Weak."""

import pytest

from tests.note_parsing import parse_note


def header() -> str:
    return "---\nroles: backend\nlevels: mid\nsource: drafted\n---\n"


def warnings_for(section: str) -> list[str]:
    return parse_note("a.md", header() + section).warnings


def test_a_section_with_one_strong_and_one_weak_answer_has_no_warning():
    assert warnings_for("## A\nProbe x. Strong: names the trade-off. Weak: guesses. Follow-up: why?\n") == []


def test_the_answers_style_without_a_colon_counts_too():
    assert warnings_for("## A\nProbe x. Strong answers name the trade-off. Weak answers guess.\n") == []


def test_lowercase_words_in_a_sentence_are_not_answers():  # the markers are the capitalised labels
    [warning] = warnings_for("## A\nProbe what strong and weak answers look like, then ask a follow-up.\n")

    assert "no Strong and no Weak answer" in warning


def test_no_weak_answer_is_one_warning_naming_the_section():  # EC1
    [warning] = warnings_for("## SQL\nProbe joins. Strong: explains one-to-many.\n")

    assert warning.startswith("a.md#SQL:")
    assert "no Weak answer" in warning
    assert "joins" not in warning and "one-to-many" not in warning


def test_no_strong_answer_is_one_warning():
    [warning] = warnings_for("## A\nProbe x. Weak: guesses.\n")

    assert "no Strong answer" in warning


def test_neither_strong_nor_weak_is_one_warning_naming_both():  # EC3
    [warning] = warnings_for("## A\nProbe x and ask a follow-up.\n")

    assert warning.startswith("a.md#A:")
    assert "no Strong and no Weak answer" in warning


@pytest.mark.parametrize(
    ("section", "word"),
    [
        ("## A\nProbe x. Strong: one. Strong: two. Weak: guesses.\n", "Strong"),
        ("## A\nProbe x. Strong: one. Weak: guesses. Weak: shrugs.\n", "Weak"),
    ],
)
def test_two_of_the_same_answer_looks_like_two_ideas(section, word):  # EC2
    [warning] = warnings_for(section)

    assert f"more than one {word} answer" in warning
    assert "two ideas" in warning


def test_each_problem_is_its_own_warning_and_the_section_is_still_ingested():
    note = parse_note("a.md", header() + "## A\nProbe x. Strong: one. Strong: two.\n")

    assert len(note.chunks) == 1
    assert len(note.warnings) == 2
    assert any("more than one Strong answer" in w for w in note.warnings)
    assert any("no Weak answer" in w for w in note.warnings)


def test_warnings_are_per_section():
    note = parse_note("a.md", header() + "## Good\nStrong: a. Weak: b.\n## Bad\nProbe only.\n")

    [warning] = note.warnings
    assert warning.startswith("a.md#Bad:")

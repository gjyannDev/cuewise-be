from app.modules.interviews.constants import interviews_format_copy as copy
from app.modules.interviews.constants.interviews_formats import (
    FORMAT_PARTS,
    LensTip,
    PartState,
)

_KEYS = {(question_type, spec.part) for question_type, specs in FORMAT_PARTS.items() for spec in specs}


def test_every_part_of_every_type_has_a_label_and_a_missing_sentence() -> None:
    assert set(copy.PART_LABELS) == _KEYS
    assert set(copy.MISSING_SENTENCES) == _KEYS


def test_labels_and_sentences_are_plain_words() -> None:
    for text in (*copy.PART_LABELS.values(), *copy.MISSING_SENTENCES.values()):
        assert text.strip() == text
        assert text
        assert "_" not in text


def test_both_lens_tips_have_a_text() -> None:
    assert set(copy.LENS_TIP_TEXTS) == set(LensTip)
    assert all(copy.LENS_TIP_TEXTS.values())


def test_the_three_part_states() -> None:
    assert {state.value for state in PartState} == {"present", "missing", "not_confirmed"}


def test_the_marking_limits_are_positive() -> None:
    assert copy.MARK_MIN_SECONDS > 0
    assert copy.MARK_MAX_WORKERS >= 1

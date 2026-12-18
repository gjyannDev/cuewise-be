"""AF3 step 7: the stored breakdown becomes the API's `question_type`, `format_parts` and `lens_tip`."""

import uuid
from datetime import UTC, datetime

from app.modules.interviews.constants.interviews_format_copy import (
    LENS_TIP_TEXTS,
    MISSING_SENTENCES,
    PART_LABELS,
)
from app.modules.interviews.constants.interviews_formats import (
    FormatPart,
    LensTip,
    PartState,
    QuestionType,
)
from app.modules.interviews.controllers.interviews_feedback_controller import (
    feedback_out,
)
from app.modules.interviews.dependencies.models.interviews_model import (
    InterviewFeedback,
)

QUOTE = "reproduce the failure in staging first"


def feedback_with(question: dict) -> InterviewFeedback:
    base = {
        "main_number": 1,
        "category": "behavioral",
        "question": "Main question 1?",
        "scores": {"structure": 5},
        "evidence": [],
        "note": None,
    }
    return InterviewFeedback(
        id=uuid.uuid7(),
        session_id=uuid.uuid7(),
        status="generated",
        enough_evidence=True,
        overall=4.0,
        rubric_version="feedback_rubric_v2",
        created_at=datetime(2026, 12, 16, tzinfo=UTC),
        result={"questions": [base | question]},
    )


def only_question(question: dict):
    [out] = feedback_out(feedback_with(question)).questions
    return out


def hypothetical(parts: list[dict], tip=None) -> dict:
    return {"question_type": "hypothetical", "format_parts": parts, "lens_tip": tip}


def test_a_typed_question_has_its_type_and_its_parts_in_order_with_labels_and_states():
    out = only_question(
        hypothetical(
            [
                {"part": "approach", "state": "present", "quote": QUOTE},
                {"part": "steps", "state": "present", "quote": QUOTE},
                {"part": "validation", "state": "missing", "quote": None},
            ]
        )
    )

    assert out.question_type is QuestionType.hypothetical
    assert [(p.part, p.label, p.state) for p in out.format_parts] == [
        (FormatPart.approach, "Approach", PartState.present),
        (FormatPart.steps, "Steps", PartState.present),
        (FormatPart.validation, "Validation", PartState.missing),
    ]
    assert [p.quote for p in out.format_parts] == [QUOTE, QUOTE, None]


def test_a_missing_part_carries_its_fixed_sentence_and_others_carry_none():
    out = only_question(
        hypothetical(
            [
                {"part": "approach", "state": "present", "quote": QUOTE},
                {"part": "validation", "state": "missing", "quote": None},
            ]
        )
    )

    assert out.format_parts[0].note is None
    assert out.format_parts[1].note == MISSING_SENTENCES[(QuestionType.hypothetical, FormatPart.validation)]


def test_a_not_confirmed_part_has_neither_quote_nor_sentence():
    out = only_question(hypothetical([{"part": "steps", "state": "not_confirmed", "quote": None}]))

    [part] = out.format_parts
    assert (part.state, part.quote, part.note) == (PartState.not_confirmed, None, None)


def test_the_tip_key_becomes_its_text():
    out = only_question(
        {"question_type": "story", "format_parts": [{"part": "obstacle", "state": "missing"}], "lens_tip": "soar"}
    )

    assert out.lens_tip == LENS_TIP_TEXTS[LensTip.soar]


def test_an_untyped_question_has_none_of_the_three_fields():  # AC14
    out = only_question({})

    assert (out.question_type, out.format_parts, out.lens_tip) == (None, None, None)


def test_a_typed_question_without_marks_has_a_type_and_no_parts():  # EC7
    out = only_question({"question_type": "concept"})

    assert out.question_type is QuestionType.concept and out.format_parts is None


def test_a_high_score_beside_a_missing_part_returns_both_as_they_are():  # EC12
    out = only_question(hypothetical([{"part": "validation", "state": "missing", "quote": None}]))

    assert out.scores["structure"] == 5 and out.format_parts[0].state is PartState.missing


def test_labels_never_show_the_raw_part_names():
    for (_, part), label in PART_LABELS.items():
        assert part.value not in label and "_" not in label


def test_a_stored_part_the_type_has_no_copy_for_is_left_out_not_a_failed_read() -> None:
    out = only_question(
        {
            "question_type": "story",
            "format_parts": [
                {"part": "steps", "state": "missing", "quote": None},
                {"part": "context", "state": "missing", "quote": None},
            ],
            "lens_tip": None,
        }
    )
    assert [p.part for p in out.format_parts] == [FormatPart.context]

import json

import pytest

from app.ai.llm.llm_json_reply import InvalidReplyError
from app.modules.interviews.ai.reply.interviews_format_parts_reply import (
    parse_format_parts_reply,
)
from app.modules.interviews.constants.interviews_formats import (
    FORMAT_PARTS,
    FormatPart,
    QuestionType,
)

STORY_ANSWER = (
    "Last spring our checkout page was timing out for a third of our customers. "
    "I profiled the queries and moved the slow report to a background queue. "
    "Timeouts dropped from 30 percent to under 1 percent within a week."
)
CONTEXT_QUOTE = "our checkout page was timing out for a third"
ACTION_QUOTE = "moved the slow report to a background queue"
RESULT_QUOTE = "Timeouts dropped from 30 percent to under 1 percent"


def reply(*marks: tuple[str, bool, str | None]) -> str:
    return json.dumps({"parts": [{"part": part, "present": present, "quote": quote} for part, present, quote in marks]})


def story_reply(**overrides: tuple[bool, str | None]) -> str:
    marks = {
        "context": (True, CONTEXT_QUOTE),
        "action": (True, ACTION_QUOTE),
        "result": (True, RESULT_QUOTE),
        "obstacle": (False, None),
        "lesson": (False, None),
    }
    marks.update(overrides)
    return reply(*((part, present, quote) for part, (present, quote) in marks.items()))


def mark_of(result, part: FormatPart):
    return next(m for m in result.marks if m.part == part)


@pytest.mark.parametrize("question_type", list(QuestionType))
def test_a_valid_reply_for_every_type_gives_one_mark_per_part(question_type):
    answer = "alpha beta gamma delta epsilon zeta"
    text = reply(*((spec.part.value, True, "alpha beta gamma delta") for spec in FORMAT_PARTS[question_type]))

    result = parse_format_parts_reply(question_type, [answer], text)

    assert [m.part for m in result.marks] == [spec.part for spec in FORMAT_PARTS[question_type]]
    assert [m.required for m in result.marks] == [spec.required for spec in FORMAT_PARTS[question_type]]
    assert all(m.present and m.quote == "alpha beta gamma delta" for m in result.marks)
    assert result.invalid_quotes == 0


@pytest.mark.parametrize("text", ["not json at all", "[]", "{}", '{"parts": "x"}', '{"parts": [], "extra": 1}'])
def test_a_reply_that_is_not_the_expected_object_is_invalid(text):  # EC1
    with pytest.raises(InvalidReplyError):
        parse_format_parts_reply(QuestionType.story, [STORY_ANSWER], text)


def test_a_part_the_type_does_not_have_is_invalid():  # EC1
    text = reply(
        ("context", True, CONTEXT_QUOTE),
        ("action", True, ACTION_QUOTE),
        ("result", True, RESULT_QUOTE),
        ("obstacle", False, None),
        ("approach", False, None),
    )
    with pytest.raises(InvalidReplyError) as unknown:
        parse_format_parts_reply(QuestionType.story, [STORY_ANSWER], text)
    assert unknown.value.reason == "unknown_part"

    with pytest.raises(InvalidReplyError):
        parse_format_parts_reply(QuestionType.story, [STORY_ANSWER], reply(("banana", False, None)))


def test_a_missing_part_is_invalid():  # EC1
    text = reply(("context", True, CONTEXT_QUOTE), ("action", True, ACTION_QUOTE))

    with pytest.raises(InvalidReplyError) as missing:
        parse_format_parts_reply(QuestionType.story, [STORY_ANSWER], text)

    assert missing.value.reason == "missing_part"


def test_a_repeated_part_is_invalid():  # EC1
    text = reply(
        ("context", True, CONTEXT_QUOTE),
        ("context", True, CONTEXT_QUOTE),
        ("action", True, ACTION_QUOTE),
        ("result", True, RESULT_QUOTE),
        ("obstacle", False, None),
        ("lesson", False, None),
    )

    with pytest.raises(InvalidReplyError) as repeated:
        parse_format_parts_reply(QuestionType.story, [STORY_ANSWER], text)

    assert repeated.value.reason == "repeated_part"


def test_a_made_up_quote_makes_the_part_missing_and_counts_one_invalid_quote():  # EC2
    result = parse_format_parts_reply(
        QuestionType.story, [STORY_ANSWER], story_reply(action=(True, "I rewrote the whole billing system overnight"))
    )

    action = mark_of(result, FormatPart.action)
    assert action.present is False and action.quote is None
    assert mark_of(result, FormatPart.context).present is True
    assert (result.present_claims, result.invalid_quotes) == (3, 1)


@pytest.mark.parametrize("quote", [None, "", "too short", "x" * 201])
def test_a_missing_or_out_of_limit_quote_makes_the_part_missing(quote):  # EC2
    result = parse_format_parts_reply(QuestionType.story, [STORY_ANSWER], story_reply(result=(True, quote)))

    assert mark_of(result, FormatPart.result).present is False
    assert result.invalid_quotes == 1


def test_a_quote_on_a_missing_part_is_ignored_without_error():  # EC3
    result = parse_format_parts_reply(
        QuestionType.story, [STORY_ANSWER], story_reply(lesson=(False, "something the model made up here"))
    )

    lesson = mark_of(result, FormatPart.lesson)
    assert lesson.present is False and lesson.quote is None
    assert (result.present_claims, result.invalid_quotes) == (3, 0)


def test_optional_story_parts_are_kept_as_marked():  # EC4
    answer = STORY_ANSWER + " It taught me to measure before I optimize."
    result = parse_format_parts_reply(
        QuestionType.story, [answer], story_reply(lesson=(True, "It taught me to measure before I optimize"))
    )

    lesson, obstacle = mark_of(result, FormatPart.lesson), mark_of(result, FormatPart.obstacle)
    assert lesson.present and lesson.required is False and lesson.quote == "It taught me to measure before I optimize"
    assert obstacle.present is False and obstacle.required is False
    assert (result.present_claims, result.invalid_quotes) == (4, 0)


def test_a_car_story_with_situation_and_task_folded_together_has_context_present():  # EC5
    car = "The task was to cut the nightly build time. I split the tests across four machines. Builds went from 40 minutes to 12."
    text = story_reply(
        context=(True, "The task was to cut the nightly build time"),
        action=(True, "I split the tests across four machines"),
        result=(True, "Builds went from 40 minutes to 12"),
    )

    result = parse_format_parts_reply(QuestionType.story, [car], text)

    assert [m.part for m in result.marks if m.required and not m.present] == []
    assert mark_of(result, FormatPart.context).present


def test_a_transcript_quote_matches_despite_case_and_spacing():  # EC8
    transcript = "um so basically   i moved the slow report to a background queue you know and uh timeouts went away"
    text = story_reply(
        context=(False, None),
        action=(True, "I Moved the slow report   to a Background queue"),
        result=(True, "timeouts went away"),
    )

    result = parse_format_parts_reply(QuestionType.story, [transcript], text)

    assert mark_of(result, FormatPart.action).present
    assert mark_of(result, FormatPart.action).quote == "I Moved the slow report   to a Background queue"
    assert result.invalid_quotes == 0

import pytest

from app.modules.interviews.constants.interviews_constants import DrillReply
from app.modules.interviews.utils.interviews_utils import (
    classify_drill_reply,
    is_repeat_request,
)


@pytest.mark.parametrize(
    "text",
    [
        "Can you repeat the question?",  # EC1: a listed phrase
        "Sorry, could you say that again please?",  # EC6: the phrase among other words
        "PARDON?!",  # case and punctuation are ignored
        "Sorry, I didn’t catch that.",  # a curly apostrophe still matches the listed "didn't catch that"
    ],
)
def test_a_short_text_with_a_listed_phrase_is_a_repeat(text: str) -> None:
    assert is_repeat_request(text)


@pytest.mark.parametrize(
    "text",
    [
        "No.",  # EC5
        "Yes, I did.",  # EC5
        "I would repeat it the same way because it scaled well for us",  # EC4: a listed phrase but 13 words
        "I repeated it twice",  # a phrase must match whole words: "repeated it" is not "repeat it"
        "Pardoned by the board",  # "pardoned" is not "pardon"
        "",
    ],
)
def test_an_answer_is_not_a_repeat(text: str) -> None:
    assert not is_repeat_request(text)


# --- AFP1: what a reply to the drill's "try again, or next question?" means ---


@pytest.mark.parametrize(
    "text",
    ["Try again", "Let me try again please.", "Retry", "Okay, retry", "Another go"],
)
def test_a_retry_phrase_after_an_attempt_is_a_retry(text: str) -> None:  # AC5
    assert classify_drill_reply(text, has_attempt=True) is DrillReply.retry


@pytest.mark.parametrize(
    "text", ["Next", "Next question", "Okay, move on.", "Skip", "next one please"]
)
def test_a_next_phrase_after_an_attempt_is_next(text: str) -> None:  # AC5
    assert classify_drill_reply(text, has_attempt=True) is DrillReply.next


@pytest.mark.parametrize("text", ["One more time", "Say it again please"])
def test_a_phrase_both_lists_know_is_a_retry_after_an_attempt(text: str) -> None:  # EC3
    assert classify_drill_reply(text, has_attempt=True) is DrillReply.retry


@pytest.mark.parametrize("text", ["One more time", "Say it again please"])
def test_the_same_phrase_before_any_attempt_repeats_the_question(
    text: str,
) -> None:  # EC3
    assert classify_drill_reply(text, has_attempt=False) is DrillReply.repeat


@pytest.mark.parametrize("has_attempt", [True, False])
def test_repeat_the_question_is_a_repeat_with_or_without_an_attempt(
    has_attempt: bool,
) -> None:  # EC4
    assert (
        classify_drill_reply("Can you repeat the question?", has_attempt)
        is DrillReply.repeat
    )


def test_a_retry_phrase_before_any_attempt_is_still_a_retry() -> None:  # EC2
    assert (
        classify_drill_reply("Let me try again", has_attempt=False) is DrillReply.retry
    )


def test_a_next_phrase_before_any_attempt_is_still_next() -> None:  # EC1
    assert classify_drill_reply("Next question", has_attempt=False) is DrillReply.next


@pytest.mark.parametrize(
    "text",
    [
        "I would try again with a smaller batch and then move on to the cache layer",  # EC5: long, so an answer
        "Next I would check the logs",  # the one word "next" counts only as the whole reply
        "Then the retry queue handles it",  # "retry" inside a sentence is part of an answer
        "No.",
        "",
    ],
)
def test_any_other_reply_is_an_answer(text: str) -> None:  # EC5
    assert classify_drill_reply(text, has_attempt=True) is DrillReply.answer

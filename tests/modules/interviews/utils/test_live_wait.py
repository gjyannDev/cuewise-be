"""`split_wait_phrase`: a transcript that ends with a wait phrase ("let me think") asks the live agent to keep listening
(U8c1 Step 2). Seam: the public helper only."""

import pytest

from app.modules.interviews.utils.interviews_utils import (
    is_repeat_request,
    split_wait_phrase,
)


@pytest.mark.parametrize(
    ("text", "kept"),
    [
        ("I would check the logs, let me think", "I would check the logs"),
        ("I would check the logs. Hold on", "I would check the logs."),
        ("First I would profile it, give me a moment...", "First I would profile it"),
        ("My approach is to cache it - let me think about that", "My approach is to cache it"),
    ],
)
def test_a_phrase_at_the_end_is_removed_and_the_words_before_it_are_kept(text: str, kept: str) -> None:  # FR2, AC3
    assert split_wait_phrase(text) == (kept, True)


@pytest.mark.parametrize(
    "text",
    [
        "let me think, I'd use Redis",
        "I said hold on to the connection and reuse it",
        "give me a moment of silence to count the retries",
    ],
)
def test_a_phrase_in_the_middle_is_part_of_the_answer(text: str) -> None:  # EC5
    assert split_wait_phrase(text) == (text, False)


@pytest.mark.parametrize("text", ["Let me THINK...", "  LET ME think!  ", "hold on?!"])
def test_case_and_punctuation_are_ignored(text: str) -> None:  # FR2
    assert split_wait_phrase(text) == ("", True)


@pytest.mark.parametrize(
    "text",
    ["I would add a weight to each edge", "then it goes to the waiting room", "that gives me a momentum", "hold one"],
)
def test_only_whole_words_match(text: str) -> None:  # EC6
    assert split_wait_phrase(text) == (text, False)


def test_wait_alone_matches_but_wait_at_the_end_of_an_answer_does_not() -> None:  # FR2
    assert split_wait_phrase("Wait.") == ("", True)
    assert split_wait_phrase("then I would wait") == ("then I would wait", False)
    assert split_wait_phrase("I would retry and wait.") == ("I would retry and wait.", False)


@pytest.mark.parametrize(
    "text",
    ["Hmm, give me a second", "Okay. Let me think.", "Um, so, hold on", "Oh wait", "Um, wait.", "Wait, wait!"],
)
def test_filler_or_the_phrase_again_before_it_leaves_nothing_to_gather(text: str) -> None:  # EC3, review R4, R6
    assert split_wait_phrase(text) == ("", True)


def test_a_real_word_before_a_one_word_phrase_keeps_it_an_answer() -> None:  # FR2
    assert split_wait_phrase("Um, then I would wait") == ("Um, then I would wait", False)
    assert split_wait_phrase("So I would wait") == ("So I would wait", False)


def test_the_phrase_alone_leaves_nothing_before_it() -> None:  # EC3
    assert split_wait_phrase("Let me think about that.") == ("", True)


def test_a_repeat_request_before_the_phrase_is_kept_for_the_voice_turn() -> None:  # EC14
    kept, matched = split_wait_phrase("Can you repeat that... let me think")

    assert matched
    assert is_repeat_request(kept)


def test_text_without_a_phrase_is_returned_as_it_came() -> None:
    assert split_wait_phrase("I led the migration.") == ("I led the migration.", False)
    assert split_wait_phrase("") == ("", False)
    assert split_wait_phrase("...") == ("...", False)

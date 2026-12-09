import pytest

from app.modules.interviews.utils.interviews_utils import is_repeat_request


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

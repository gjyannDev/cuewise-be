from app.modules.interviews.utils.interviews_utils import quote_problem

ANSWER = "I rebuilt the   deploy pipeline.\nBuild time dropped from 40 minutes to 12."


def test_a_quote_from_the_answer_passes_whatever_its_case_and_spacing():
    assert quote_problem("BUILD time dropped from 40 minutes", [ANSWER]) is None
    assert quote_problem("rebuilt the deploy   pipeline", [ANSWER]) is None


def test_a_quote_may_come_from_any_of_the_answers():
    assert quote_problem("dropped from 40 minutes to 12", ["other text entirely", ANSWER]) is None


def test_a_quote_outside_the_length_limits_fails_with_quote_length():
    assert quote_problem("too short", [ANSWER]) == "quote_length"
    assert quote_problem("x" * 201, [ANSWER]) == "quote_length"


def test_a_quote_not_in_the_answer_fails_with_quote_not_found():
    assert quote_problem("build time dropped from 40 minutes to 2", [ANSWER]) == "quote_not_found"
    assert quote_problem("anything long enough here", []) == "quote_not_found"


def test_the_quote_is_stripped_before_its_length_is_checked():
    assert quote_problem("   short   ", [ANSWER]) == "quote_length"

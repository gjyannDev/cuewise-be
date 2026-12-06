"""U5d: which input cases keep the topic-order prompt, from the blind ranking of arm S (shipped) against arm O (topic order).

v11 (job description only) is decided on its own. v12 serves both résumé cases, so they are decided together: O must be
first in strictly more of the pooled setups and not behind in either case (spec EC4, EC5)."""

import pytest

from app.modules.interviews.tooling.evals.interviews_rag_evals import (
    MIN_GROUP_RANKED,
    topic_order_verdicts,
)


def ranked(**per_group: tuple[int, int]) -> tuple[dict[str, str], dict[str, str]]:
    """group -> (setups O is first in, setups S is first in); returns (firsts, groups)."""
    firsts: dict[str, str] = {}
    groups: dict[str, str] = {}
    for group, (o, s) in per_group.items():
        for n, arm in enumerate(["O"] * o + ["S"] * s):
            firsts[f"{group}-{n}"] = arm
            groups[f"{group}-{n}"] = group
    return firsts, groups


def test_the_job_description_case_keeps_the_order_only_when_o_is_first_in_strictly_more_setups():
    firsts, groups = ranked(jd=(5, 3))

    assert topic_order_verdicts(firsts, groups)["jd"].outcome == "ship"


@pytest.mark.parametrize("counts", [(4, 4), (3, 5)])  # a tie keeps the baseline (EC5)
def test_a_tie_or_a_loss_keeps_the_shipped_prompt(counts):
    firsts, groups = ranked(jd=counts)

    assert topic_order_verdicts(firsts, groups)["jd"].outcome == "keep"


def test_too_few_ranked_setups_gives_no_verdict():
    firsts, groups = ranked(jd=(MIN_GROUP_RANKED_JD - 2, 1))

    assert topic_order_verdicts(firsts, groups)["jd"].outcome == "no verdict"


MIN_GROUP_RANKED_JD = MIN_GROUP_RANKED["jd"]


def test_the_two_resume_cases_ship_together_when_the_pool_is_won_and_neither_is_behind():
    firsts, groups = ranked(jd_resume=(2, 1), resume=(3, 2))

    verdicts = topic_order_verdicts(firsts, groups)

    assert verdicts["jd_resume"].outcome == verdicts["resume"].outcome == "ship"


def test_a_resume_case_that_is_behind_blocks_the_shared_prompt_even_if_the_pool_is_won():
    firsts, groups = ranked(jd_resume=(1, 2), resume=(5, 0))  # pool 6 v 2, but jd_resume is behind

    verdicts = topic_order_verdicts(firsts, groups)

    assert verdicts["jd_resume"].outcome == verdicts["resume"].outcome == "keep"
    assert "behind" in verdicts["jd_resume"].message


def test_a_tied_pool_keeps_both_resume_cases_on_the_shipped_prompt():
    firsts, groups = ranked(jd_resume=(2, 2), resume=(2, 2))

    verdicts = topic_order_verdicts(firsts, groups)

    assert verdicts["jd_resume"].outcome == verdicts["resume"].outcome == "keep"


def test_the_resume_pool_needs_each_cases_minimum_of_ranked_setups():
    firsts, groups = ranked(jd_resume=(1, 0), resume=(3, 0))  # jd_resume has fewer than its minimum

    verdicts = topic_order_verdicts(firsts, groups)

    assert verdicts["jd_resume"].outcome == verdicts["resume"].outcome == "no verdict"


def test_the_job_description_verdict_does_not_depend_on_the_resume_cases():
    firsts, groups = ranked(jd=(6, 2), jd_resume=(0, 3), resume=(0, 3))

    verdicts = topic_order_verdicts(firsts, groups)

    assert verdicts["jd"].outcome == "ship"
    assert verdicts["resume"].outcome == "keep"


def test_the_neither_case_is_never_ranked():
    firsts, groups = ranked(jd=(5, 3))

    assert "neither" not in topic_order_verdicts(firsts, groups)


def test_messages_name_the_counts_not_the_arm_contents():
    firsts, groups = ranked(jd=(5, 3))

    message = topic_order_verdicts(firsts, groups)["jd"].message

    assert "O first in 5" in message and "S first in 3" in message

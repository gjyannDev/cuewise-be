"""AF2 step 10: the eval cases and tooling for typed decide, follow-up write and feedback cases.

Seam: the eval's case-scoring and case-routing functions with a fake provider (no real model).
"""

import json
from types import SimpleNamespace

import pytest

from app.modules.interviews.constants.interviews_constants import (
    FollowUpAction,
    FollowUpGap,
)
from app.modules.interviews.constants.interviews_formats import (
    UNTYPED_GAPS,
    QuestionType,
)
from app.modules.interviews.tooling.evals.interviews_evals import (
    EVAL_CASES_PATH,
    EvalCase,
    cases_for_task,
    check_decision,
    check_reply,
    decide_versions,
    joined_versions,
    load_cases,
)
from app.modules.interviews.tooling.evals.interviews_evals import run_case as _run_case
from app.modules.interviews.tooling.evals.interviews_evals import (
    run_decide_case as _run_decide_case,
)
from app.modules.interviews.utils.interviews_type_rules_utils import allowed_gaps
from tests.fakes.fakes_chat import FakeChatModel
from tests.fakes.fakes_provider import FakeProvider
from tests.modules.interviews.conftest import _RoutedChatModel

NEW_GAPS = {
    FollowUpGap.no_approach,
    FollowUpGap.no_validation,
    FollowUpGap.no_reason,
    FollowUpGap.missing_context,
    FollowUpGap.no_why,
    FollowUpGap.no_obstacle,
}
CASES = load_cases(EVAL_CASES_PATH)


def as_chat(provider):
    model = _RoutedChatModel(provider)
    model._handle = SimpleNamespace(summary=FakeChatModel())
    return model


def decision(action="follow_up", gap=None) -> str:
    return json.dumps({"action": action, "gap": gap, "note": "Covered the first step."})


def follow_up_cases():
    return [c for c in CASES if c.follow_up_write]


# --- the shipped cases ---


def test_every_new_gap_has_a_labelled_case_that_the_write_eval_also_runs():  # AC11
    assert {c.expect.gap for c in follow_up_cases()} == NEW_GAPS
    assert all(c.expect.action == FollowUpAction.follow_up for c in follow_up_cases())


def test_every_labelled_gap_is_one_the_cases_type_may_name():
    for case in follow_up_cases():
        assert case.expect.gap in allowed_gaps(case.setup.planned_type, case.setup.variant), case.id


def test_a_hypothetical_and_an_opinion_case_expect_to_move_on_not_to_ask_for_a_situation():  # AC11
    decide_only = [c for c in CASES if c.decide_only]

    assert {c.setup.planned_type for c in decide_only} == {QuestionType.hypothetical, QuestionType.opinion}
    assert all(c.expect.action == FollowUpAction.next_question for c in decide_only)


def test_the_original_cases_keep_their_ids_and_stay_untyped():  # AC3
    untyped = [c for c in CASES if not c.setup.planned_type]

    assert len(untyped) == 19 and not any(c.decide_only or c.follow_up_write for c in untyped)


# --- which cases a task runs ---


def ids(cases):
    return {c.id for c in cases}


def test_decide_runs_every_labelled_case_write_skips_the_decide_only_ones_and_stream_the_follow_ups_too():
    decide = cases_for_task(CASES, "decide")
    write = cases_for_task(CASES, "write")
    stream = cases_for_task(CASES, "stream")

    assert ids(decide) == ids(c for c in CASES if c.expect)
    assert not any(c.decide_only for c in write) and ids(follow_up_cases()) <= ids(write)
    assert not any(c.decide_only or c.follow_up_write for c in stream)
    # The original write cases are unchanged: every one of them is still written (AC11, the AF1 write baseline).
    assert {c.id for c in CASES if not c.setup.planned_type or not c.expect} - ids(write) == set()


def test_a_run_over_typed_and_untyped_decide_cases_is_named_with_both_versions():
    assert decide_versions(cases_for_task(CASES, "decide")) == "follow_up_decision_v1+v2"
    assert decide_versions([c for c in CASES if c.expect and not c.setup.planned_type]) == "follow_up_decision_v1"
    assert decide_versions(follow_up_cases()) == "follow_up_decision_v2"


def test_joined_versions_shortens_the_later_names():
    assert joined_versions(["feedback_score_v3", "feedback_score_v4"]) == "feedback_score_v3+v4"
    assert joined_versions(["feedback_score_v3"]) == "feedback_score_v3"


# --- the decide check uses the case's type ---


def case(case_id) -> EvalCase:
    return next(c for c in CASES if c.id == case_id)


def test_a_new_gap_on_a_typed_case_is_a_valid_decision():  # AC8
    checks = check_decision(case("af2-no-validation-hypothetical"), decision(gap="no_validation"))

    assert all(c.passed for c in checks)


def test_a_gap_the_type_may_not_name_is_an_invalid_reply():  # EC6
    checks = check_decision(case("af2-no-validation-hypothetical"), decision(gap="missing_result"))

    assert next((c.name, c.passed, c.detail) for c in checks) == ("valid_reply", False, "gap_not_allowed")


def test_a_new_gap_on_an_untyped_case_is_an_invalid_reply():  # EC8
    untyped = next(c for c in CASES if c.expect and not c.setup.planned_type)

    assert not check_decision(untyped, decision(gap="no_approach"))[0].passed
    assert UNTYPED_GAPS  # the seven old gaps stay valid there


def test_the_decide_call_of_a_typed_case_sends_v2_and_the_threads_type():  # AC7
    provider = FakeProvider(default=decision("next_question", None))

    result = _run_decide_case(as_chat(provider), case("af2-no-reason-opinion"), max_tokens=200)

    assert not result.error
    system, status = provider.calls[0][0].content, provider.calls[0][-1].content
    assert "gaps listed for the thread's type" in system or "hypothetical (what the candidate would do)" in system
    assert "This question's type: opinion." in status


# --- the follow-up write case ---


def test_a_follow_up_write_case_asks_for_the_follow_up_for_its_gap():  # AC9
    provider = FakeProvider(default=json.dumps({"question": "What would you do first, and why?", "note": "No approach."}))
    target = case("af2-no-approach-hypothetical")

    result = _run_case(as_chat(provider), target, max_tokens=300)

    status = provider.calls[0][-1].content
    assert "Write follow-up 1 of at most" in status
    assert "no_approach (the answer gives no overall approach" in status
    assert "You are about to ask" not in status
    assert result.error is None and result.passed


def test_a_follow_up_reply_is_checked_as_a_follow_up_of_its_main_questions_category():
    target = case("af2-no-why-concept")

    checks = check_reply(target, json.dumps({"question": "When would you add an index, and when not?"}))

    assert {c.name: c.passed for c in checks}["valid_reply"]


# --- the labels ---


@pytest.mark.parametrize(
    "broken",
    [
        {"expect": None, "follow_up_write": True},
        {"decide_only": True, "follow_up_write": True},
        {"expect": {"action": "follow_up"}, "follow_up_write": True},  # no gap
    ],
)
def test_a_badly_flagged_case_is_rejected(broken):
    data = case("af2-no-reason-opinion").model_dump(mode="json") | broken

    with pytest.raises(ValueError):
        EvalCase.model_validate(data)

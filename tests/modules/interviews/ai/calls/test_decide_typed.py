"""AF2: the decide call applies the thread's type: a gap the type may not name is retried, then falls back."""

import json
import uuid

from app.modules.interviews.ai.calls.interviews_decide import decide
from app.modules.interviews.ai.context.interviews_context import (
    CONTEXT_MANAGER,
    InterviewerInputs,
)
from app.modules.interviews.ai.turn.interviews_turn_limits import Deadline
from app.modules.interviews.constants.interviews_constants import (
    FollowUpGap,
    InterviewType,
    JobRole,
    Level,
)
from app.modules.interviews.constants.interviews_formats import (
    QuestionType,
    VariantHint,
)
from app.modules.interviews.utils.interviews_plan_utils import PlannedQuestion
from app.modules.interviews.utils.interviews_utils import QuestionTurn
from tests.ai.resilience.test_retry import Clock
from tests.fakes.fakes_chat import FakeChatModel


def reply(action="follow_up", gap=None) -> str:
    return json.dumps({"action": action, "gap": gap, "note": "Named a first step."})


def inputs(planned: PlannedQuestion | None) -> InterviewerInputs:
    return InterviewerInputs(
        role=JobRole.backend,
        level=Level.mid,
        interview_type=InterviewType.behavioral,
        question_count=5,
        job_description=None,
        turns=[QuestionTurn("What would you do?", "behavioral", "I would look at the logs.", None)],
        thread_planned=planned,
    )


def run(model, planned):
    clock = Clock()
    return decide(
        model,
        CONTEXT_MANAGER,
        uuid.uuid7(),
        inputs(planned),
        Deadline(clock, 30),
        max_tokens=200,
        clock=clock,
        sleep=clock.sleep,
    )


HYPOTHETICAL = PlannedQuestion(QuestionType.hypothetical)


def test_a_gap_the_type_may_not_name_is_retried_and_the_next_valid_one_is_used():  # EC6
    model = FakeChatModel([reply(gap="missing_situation"), reply(gap="no_validation")])

    found, results, _ = run(model, HYPOTHETICAL)

    assert found is not None and found.gap == FollowUpGap.no_validation and len(results) == 2


def test_two_wrong_gaps_in_a_row_fall_back_to_no_decision():  # EC6
    model = FakeChatModel([reply(gap="missing_situation"), reply(gap="missing_result")])

    found, results, _ = run(model, HYPOTHETICAL)

    assert found is None and len(results) == 2


def test_no_obstacle_is_valid_only_for_a_story_that_invited_soar():  # EC7
    story_soar = PlannedQuestion(QuestionType.story, VariantHint.challenge)
    assert run(FakeChatModel([reply(gap="no_obstacle")]), story_soar)[0] is not None

    plain_story = PlannedQuestion(QuestionType.story)
    assert run(FakeChatModel([reply(gap="no_obstacle"), reply(gap="no_obstacle")]), plain_story)[0] is None


def test_an_untyped_thread_cannot_get_a_new_gap():  # EC8
    model = FakeChatModel([reply(gap="no_approach"), reply(gap="no_approach")])

    assert run(model, None)[0] is None


def test_an_untyped_thread_keeps_the_old_gaps():
    found, _, _ = run(FakeChatModel([reply(gap="no_tradeoff")]), None)

    assert found is not None and found.gap == FollowUpGap.no_tradeoff

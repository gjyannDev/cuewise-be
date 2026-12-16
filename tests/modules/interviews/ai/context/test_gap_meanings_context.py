"""AF2 step 8: the follow-up write call learns what each new gap means from the code-built status block."""

import pytest

from app.modules.interviews.ai.context.interviews_context import (
    CONTEXT_MANAGER,
    InterviewerInputs,
)
from app.modules.interviews.constants.interviews_constants import (
    INTERVIEWER_TASK,
    FollowUpAction,
    FollowUpGap,
    InterviewType,
    JobRole,
    Level,
)
from app.modules.interviews.constants.interviews_formats import (
    GAP_MEANINGS,
    UNTYPED_GAPS,
)
from app.modules.interviews.utils.interviews_utils import QuestionTurn


def status_for(gap: FollowUpGap) -> str:
    inputs = InterviewerInputs(
        role=JobRole.backend,
        level=Level.mid,
        interview_type=InterviewType.behavioral,
        question_count=5,
        job_description=None,
        turns=[QuestionTurn("What would you do?", "behavioral", "I would roll back.", None)],
        mode=FollowUpAction.follow_up,
        gap=gap,
    )
    return CONTEXT_MANAGER.build(INTERVIEWER_TASK, inputs).messages[-1].content


@pytest.mark.parametrize("gap", sorted(GAP_MEANINGS, key=lambda g: g.value))
def test_a_new_gap_comes_with_its_meaning(gap):  # AC9
    assert f"The gap in the latest answer: {gap.value} ({GAP_MEANINGS[gap]})." in status_for(gap)


@pytest.mark.parametrize("gap", sorted(UNTYPED_GAPS, key=lambda g: g.value))
def test_an_old_gap_keeps_exactly_its_old_line(gap):  # AC3, AC9
    status = status_for(gap)

    assert f"The gap in the latest answer: {gap.value}.\n" in status or status.endswith(f"{gap.value}.")
    assert f"{gap.value} (" not in status

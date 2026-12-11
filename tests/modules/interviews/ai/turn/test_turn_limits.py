from app.modules.interviews.ai.reply.interviews_reply import Decision
from app.modules.interviews.ai.turn.interviews_turn_limits import apply_limits
from app.modules.interviews.ai.turn.interviews_turn_types import TurnAction
from app.modules.interviews.constants.interviews_constants import (
    MAX_FOLLOW_UPS,
    FollowUpAction,
)

ALWAYS_FOLLOW_UP = Decision(FollowUpAction.follow_up)


def test_a_thread_already_over_the_cap_moves_on():  # EC14
    # A thread started under the old cap of 2 can hold more follow-ups than MAX_FOLLOW_UPS allows: "left" is negative.
    over_by_one = MAX_FOLLOW_UPS - (MAX_FOLLOW_UPS + 1)

    action, override = apply_limits(ALWAYS_FOLLOW_UP, over_by_one, 30.0, last_main=False)

    assert (action, override) == (TurnAction.next_question, "cap_reached")


def test_a_thread_over_the_cap_on_the_last_main_question_completes():  # EC14
    action, override = apply_limits(ALWAYS_FOLLOW_UP, -1, 30.0, last_main=True)

    assert (action, override) == (TurnAction.complete, "cap_reached")

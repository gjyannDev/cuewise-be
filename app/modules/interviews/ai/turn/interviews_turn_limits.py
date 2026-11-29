"""The code's say over an answer turn: the shared deadline, the follow-up cap and time checks, and the outcome.

The model suggests and the code enforces, so no reply (or injected answer) can change these rules.
"""

import uuid
from collections.abc import Callable
from typing import NoReturn

from app.ai.llm.llm_contract import LLMResult
from app.modules.interviews.ai.context.interviews_context import InterviewerInputs
from app.modules.interviews.ai.reply.interviews_reply import Decision
from app.modules.interviews.ai.turn.interviews_turn_log import log_turn_summary
from app.modules.interviews.ai.turn.interviews_turn_types import (
    InterviewerFailedError,
    TurnAction,
    TurnOutcome,
    WritePlan,
    Written,
)
from app.modules.interviews.constants.interviews_constants import (
    MAX_FOLLOW_UPS,
    MIN_SECONDS_FOR_WRITE,
    FollowUpAction,
    QuestionCategory,
)
from app.modules.interviews.utils.interviews_utils import thread_start


class Deadline:
    """The turn's LLM time budget, set once and asked by every call (an injectable clock, so tests control time)."""

    def __init__(self, clock: Callable[[], float], seconds: float):
        self.clock = clock
        self.end = clock() + seconds

    def remaining(self) -> float:
        return self.end - self.clock()


def apply_limits(
    decision: Decision | None,
    follow_ups_left: int,
    seconds_left: float,
    *,
    last_main: bool,
) -> tuple[TurnAction, str | None]:
    """The code's say over the model's: returns the action and why it overrode the decision (None if it didn't)."""
    wanted, override = (
        (decision.action if decision else FollowUpAction.next_question),
        None,
    )
    if wanted == FollowUpAction.follow_up and follow_ups_left <= 0:
        wanted, override = FollowUpAction.next_question, "cap_reached"
    elif wanted == FollowUpAction.follow_up and seconds_left < MIN_SECONDS_FOR_WRITE:
        wanted, override = FollowUpAction.next_question, "no_time"
    if wanted == FollowUpAction.next_question and last_main:
        return TurnAction.complete, override
    return TurnAction(wanted), override


def plan_write(
    decision: Decision | None, inputs: InterviewerInputs, deadline: Deadline, *, last_main: bool
) -> WritePlan:
    """After the decision: the code's limits pick the action, and whether a write call runs, with which inputs."""
    start = thread_start(inputs.turns)
    follow_ups_left = MAX_FOLLOW_UPS - (len(inputs.turns) - 1 - start)
    action, override = apply_limits(
        decision, follow_ups_left, deadline.remaining(), last_main=last_main
    )
    if action == TurnAction.complete:
        return WritePlan(action, override, None, None, None)
    if deadline.remaining() < MIN_SECONDS_FOR_WRITE:
        return WritePlan(action, override, "no_time", None, None)
    following_up = action == TurnAction.follow_up
    write_inputs = inputs._replace(
        mode=FollowUpAction(action),
        gap=decision.gap if following_up and decision else None,
    )
    category = QuestionCategory(inputs.turns[start].category) if following_up else None
    return WritePlan(action, override, None, write_inputs, category)


def settle(
    session_id: uuid.UUID,
    plan: WritePlan,
    decision: Decision | None,
    decide_results: list[LLMResult],
    decision_version: str | None,
    written: Written | None,
    deadline: Deadline,
    *,
    budget_seconds: float,
) -> TurnOutcome:
    """The write's result decides the outcome, and the turn's summary line is logged. A write that failed (or had no
    time to start) ends the turn: the question is the one thing the candidate needs, and nothing replaces it, so
    this raises `InterviewerFailedError` and the service saves nothing. `budget_seconds` is the turn's whole budget,
    so the summary can say how much of it the LLM calls used."""
    action, failure = plan.action, plan.fallback
    if written is not None and written.reply is None:
        failure = "write_failed"

    results = decide_results + (written.results if written else [])
    log_turn_summary(
        decision="none" if decision is None else _decision_label(decision),
        action=action,
        override=plan.override,
        source="-" if action == TurnAction.complete or failure else "llm",
        fallback=failure,
        llm_ms=round((budget_seconds - deadline.remaining()) * 1000),
    )
    if failure:
        raise InterviewerFailedError(failure)
    note = decision.note if decision else None
    if note is None and written and written.reply:
        note = (
            written.reply.note
        )  # older prompts (v3 ablations) still write the note themselves
    return TurnOutcome(
        action,
        written,
        note,
        results,
        decision_version,
    )


def fail_undecided(deadline: Deadline, *, budget_seconds: float) -> NoReturn:
    """The decide call gave no usable decision: the turn ends here, before a write call spends more of the budget."""
    log_turn_summary(
        decision="none",
        action=TurnAction.next_question,
        source="-",
        fallback="decide_failed",
        llm_ms=round((budget_seconds - deadline.remaining()) * 1000),
    )
    raise InterviewerFailedError("decide_failed")


def _decision_label(decision: Decision) -> str:
    return f"{decision.action}:{decision.gap}" if decision.gap else str(decision.action)

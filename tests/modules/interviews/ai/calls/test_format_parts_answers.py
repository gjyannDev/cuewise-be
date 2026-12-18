"""AF3 step 2: the marking call reads every answer of a thread and obeys a time bound."""

import json

from app.modules.interviews.ai.calls.interviews_format_parts import mark_format_parts
from app.modules.interviews.constants.interviews_formats import (
    PartState,
    QuestionType,
)
from tests.ai.resilience.test_retry import Clock
from tests.fakes.fakes_chat import FakeChatModel

QUESTION = "How would you handle a failing deploy?"
MAIN = "I would first look at the error rate. Then I would roll back."
FOLLOW_UP = "To check it worked I would watch the error dashboard for a day."


def reply() -> str:
    marks = {
        "approach": (True, "look at the error rate"),
        "steps": (True, "Then I would roll back"),
        "validation": (True, "watch the error dashboard for a day"),
    }
    return json.dumps(
        {"parts": [{"part": p, "present": present, "quote": q} for p, (present, q) in marks.items()]}
    )


def run(model, answers, **kwargs):
    clock = Clock()
    return mark_format_parts(
        model, QuestionType.hypothetical, QUESTION, answers, max_tokens=300, clock=clock, sleep=clock.sleep, **kwargs
    )


def test_every_answer_of_the_thread_is_inside_the_answer_block_of_the_prompt():  # AC4
    model = FakeChatModel([reply()])

    outcome = run(model, [MAIN, FOLLOW_UP])

    user = model.calls[0][0][-1].content
    block = user.split("<answer>")[1].split("</answer>")[0]
    assert MAIN in block and FOLLOW_UP in block
    assert outcome.result is not None
    assert {m.state for m in outcome.result.marks} == {PartState.present}


def test_the_budget_bounds_the_call_below_the_default_cap():
    model = FakeChatModel([reply()])

    outcome = run(model, [MAIN], budget_seconds=2.0)

    assert outcome.result is not None
    assert model.calls[0][1]["timeout"] <= 2.0

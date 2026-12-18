"""The format-parts call (AF0 step 6): one question, its type and the answer in; the marked parts out, or none.

Fake chat model and a fake clock: no network, no real waits. Same loop shape as the decide call.
"""

import json

from google.api_core import exceptions as gx

from app.ai.ai_config import ai_settings
from app.modules.interviews.ai.calls.interviews_format_parts import mark_format_parts
from app.modules.interviews.constants.interviews_formats import (
    FORMAT_PARTS_TASK,
    FormatPart,
    QuestionType,
)
from tests.ai.resilience.test_retry import Clock
from tests.fakes.fakes_chat import FakeChatModel, fake_reply

QUESTION = "Tell me about a time you fixed a slow page."
ANSWER = "Our checkout page timed out for a third of customers. I moved the slow report to a background queue."
CONTEXT_QUOTE = "checkout page timed out for a third of customers"
ACTION_QUOTE = "moved the slow report to a background queue"


def story_reply(**overrides) -> str:
    marks = {
        "context": (True, CONTEXT_QUOTE),
        "action": (True, ACTION_QUOTE),
        "result": (False, None),
        "obstacle": (False, None),
        "lesson": (False, None),
    }
    marks.update(overrides)
    return json.dumps(
        {"parts": [{"part": part, "present": present, "quote": quote} for part, (present, quote) in marks.items()]}
    )


def run(model, answer=ANSWER):
    clock = Clock()
    return mark_format_parts(
        model, QuestionType.story, QUESTION, [answer], max_tokens=300, clock=clock, sleep=clock.sleep
    )


def outcomes(app_logs):
    lines = [r.getMessage() for r in app_logs.records if r.name == "app.llm" and r.getMessage().startswith("llm_call")]
    return [line.split("outcome=")[1].split()[0] for line in lines]


def test_a_valid_reply_gives_the_marked_parts_and_its_usage():
    model = FakeChatModel([fake_reply(story_reply(), input_tokens=400, output_tokens=60)])

    outcome = run(model)

    assert outcome.error is None and outcome.result is not None
    present = [m.part for m in outcome.result.marks if m.present]
    assert present == [FormatPart.context, FormatPart.action]
    [llm_result] = outcome.llm_results
    assert (llm_result.prompt_tokens, llm_result.completion_tokens) == (400, 60)
    assert outcome.prompt_version == "format_parts_v1"


def test_an_invalid_first_reply_is_retried_once_and_the_second_is_used(app_logs):  # EC1
    wrong_type = json.dumps({"parts": [{"part": "approach", "present": False, "quote": None}]})
    model = FakeChatModel([wrong_type, story_reply()])

    outcome = run(model)

    assert outcome.result is not None and outcome.error is None
    assert len(outcome.llm_results) == 2 and len(model.calls) == 2
    assert outcomes(app_logs) == ["invalid_reply:unknown_part", "ok"]


def test_two_invalid_replies_give_no_result_and_keep_both_results(app_logs):  # EC1
    broken = json.dumps({"parts": [{"part": "context", "present": True, "quote": CONTEXT_QUOTE}]})
    model = FakeChatModel([broken, broken, story_reply()])

    outcome = run(model)

    assert outcome.result is None and outcome.error is None
    assert len(outcome.llm_results) == 2 and len(model.calls) == 2
    assert outcomes(app_logs) == ["invalid_reply:missing_part", "invalid_reply:missing_part"]


def test_a_transport_error_gives_no_result_and_returns_the_error():
    model = FakeChatModel([gx.ServiceUnavailable("down")] * (1 + ai_settings.llm.max_retries) + [story_reply()])

    outcome = run(model)

    assert outcome.result is None and outcome.llm_results == []
    assert outcome.error is not None and type(outcome.error).__name__ == "LLMServerError"


def test_no_answer_or_quote_text_reaches_the_logs(app_logs):
    secret = "Zebra-Quartz-9931 is my private project name"
    answer = f"{secret}. I moved the slow report to a background queue."
    model = FakeChatModel([story_reply(context=(True, secret), action=(True, ACTION_QUOTE))])

    outcome = run(model, answer)

    assert outcome.result is not None
    logged = " ".join(r.getMessage() for r in app_logs.records)
    assert "Zebra-Quartz" not in logged and "background queue" not in logged
    assert FORMAT_PARTS_TASK in logged

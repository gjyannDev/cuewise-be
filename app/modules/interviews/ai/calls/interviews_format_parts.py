"""The format-parts call (AF0): marks which parts of the question type's format an answer has.

Same shape as the decide call: the model gets `ModelFormatParts` as a JSON schema through `complete_structured`, and
`parse_format_parts_reply` still checks the reply text, so the part and quote rules keep one home. At most two
attempts within the time cap; any failure gives no result and never raises. Usage is logged, never the text.
"""

import logging
import time
from collections.abc import Callable, Sequence
from typing import NamedTuple

from app.ai.llm.llm_chat import ChatModel, complete_structured
from app.ai.llm.llm_contract import LLMError, LLMResult
from app.ai.llm.llm_json_reply import InvalidReplyError
from app.ai.prompts.prompts_context import ContextManager
from app.modules.interviews.ai.context.interviews_format_parts_context import (
    FORMAT_PARTS_CONTEXT,
    FormatPartsInputs,
)
from app.modules.interviews.ai.reply.interviews_format_parts_reply import (
    FormatPartsResult,
    parse_format_parts_reply,
)
from app.modules.interviews.ai.reply.interviews_model_schemas import ModelFormatParts
from app.modules.interviews.ai.turn.interviews_reply_attempts import ReplyAttempts
from app.modules.interviews.ai.turn.interviews_turn_log import log_llm_error, log_result
from app.modules.interviews.constants.interviews_formats import (
    FORMAT_PARTS_TASK,
    FORMAT_PARTS_TIME_CAP_SECONDS,
    QuestionType,
)


class FormatPartsOutcome(NamedTuple):
    """What one marking call gave: the checked result (None when no attempt gave a usable reply), every model reply
    with its usage (for tokens and latency), the transport failure (None when the model answered) and the prompt
    version that was sent."""

    result: FormatPartsResult | None
    llm_results: list[LLMResult]
    error: LLMError | None
    prompt_version: str


def mark_format_parts(
    model: ChatModel,
    question_type: QuestionType,
    question: str,
    answers: Sequence[str],
    *,
    max_tokens: int,
    budget_seconds: float | None = None,
    clock: Callable[[], float],
    sleep: Callable[[float], None] = time.sleep,
    context: ContextManager = FORMAT_PARTS_CONTEXT,
) -> FormatPartsOutcome:
    """Transport errors are retried by the call helper (on `clock`, waiting with `sleep`), never by this loop; an
    empty reply is the helper's `LLMBadResponseError` and is not retried either."""
    # The model reads the thread's answers together; each quote is still checked against the separate answers.
    built = context.build(
        FORMAT_PARTS_TASK,
        FormatPartsInputs(question_type, question, "\n\n".join(answers)),
    )
    version = built.prompt_version
    cap = FORMAT_PARTS_TIME_CAP_SECONDS if budget_seconds is None else min(FORMAT_PARTS_TIME_CAP_SECONDS, budget_seconds)
    end = clock() + cap
    results: list[LLMResult] = []
    for _, left in ReplyAttempts(lambda: end - clock()):
        try:
            outcome = complete_structured(
                model,
                built.prompt,
                built.inputs,
                ModelFormatParts,
                max_tokens=max_tokens,
                budget_seconds=left,
                labels={
                    "task": FORMAT_PARTS_TASK,
                    "prompt_version": version,
                    "prompt_source": built.source,
                },
                prompt_link=built.link,
                clock=clock,
                sleep=sleep,
            )
        except LLMError as exc:
            log_llm_error(exc, FORMAT_PARTS_TASK, version, round(left * 1000))
            return FormatPartsOutcome(None, results, exc, version)
        reply = outcome.result
        results.append(reply)
        try:
            # The parser first, for its precise reason codes; then the schema, which an accepted reply must still fit.
            parsed = parse_format_parts_reply(question_type, answers, reply.text)
            if outcome.value is None:
                raise InvalidReplyError("schema")
        except InvalidReplyError as exc:
            log_result(
                logging.WARNING,
                f"invalid_reply:{exc.reason}",
                reply,
                FORMAT_PARTS_TASK,
                version,
            )
            continue
        log_result(logging.INFO, "ok", reply, FORMAT_PARTS_TASK, version)
        return FormatPartsOutcome(parsed, results, None, version)
    return FormatPartsOutcome(None, results, None, version)

"""Saves the summary of each messy posting in `retrieval_eval_postings.json` (U5a), made by the app's own summary call.

    uv run python -m app.modules.interviews.tooling.evals.interviews_posting_summaries

Production embeds the LLM summary of a long job ad, so the retrieval eval needs those summaries: the real prompt, run
once per posting, with the prompt version and model written next to the text. Nothing is written by hand: a summary
the app would reject (or a failed call) leaves the posting without one, the command says so, and running it again
tries only the postings that still have none. It makes real model calls, so you run it; it is not part of `pytest`.
"""

import argparse
import json
from collections.abc import Sequence
from pathlib import Path

from app.ai.llm.llm_chat import ChatModel
from app.modules.interviews.ai.calls.interviews_summary import (
    summarize_job_description,
)
from app.modules.interviews.ai.context.interviews_context import (
    CONTEXT_MANAGER,
    SummaryInputs,
)
from app.modules.interviews.constants.interviews_constants import SUMMARY_TASK
from app.modules.interviews.tooling.evals.interviews_rag_evals import (
    RETRIEVAL_POSTINGS_PATH,
    Posting,
    load_postings,
)


def fill_summaries(
    postings: Sequence[Posting], chat_model: ChatModel, *, max_tokens: int
) -> tuple[list[Posting], list[str]]:
    """The postings with a summary added where there was none, and one message per posting that still has none."""
    filled: list[Posting] = []
    failed: list[str] = []
    for posting in postings:
        if posting.summary:
            filled.append(posting)
            continue
        outcome = summarize_job_description(
            chat_model, posting.text, max_tokens=max_tokens
        )
        if outcome.summary is None or outcome.result is None:
            reason = type(outcome.error).__name__ if outcome.error else "rejected_reply"
            failed.append(f"{posting.id}: {reason}")
            filled.append(posting)
            continue
        built = CONTEXT_MANAGER.build(SUMMARY_TASK, SummaryInputs(posting.text))
        filled.append(
            posting.model_copy(
                update={
                    "summary": outcome.summary,
                    "summary_prompt": built.prompt_version,
                    "summary_model": outcome.result.model,
                }
            )
        )
    return filled, failed


def save_postings(postings: Sequence[Posting], path: Path) -> None:
    data = [p.model_dump(mode="json") for p in postings]
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def main(
    argv: Sequence[str] | None = None,
    *,
    chat_model: ChatModel | None = None,
    path: Path = RETRIEVAL_POSTINGS_PATH,
) -> int:
    parser = argparse.ArgumentParser(
        description="Save the summary of each retrieval-eval posting, made by the app's own summary call."
    )
    parser.add_argument("--model", default=None, help="the chat model; default: the first configured provider's")
    args = parser.parse_args(argv)
    from app.ai.ai_config import ai_settings

    if chat_model is None:
        from app.ai.llm.llm_factory import build_chat_model
        from app.ai.tracing.tracing_tracer import build_tracer

        tracer = build_tracer(ai_settings, environment="eval")
        chat_model = build_chat_model(ai_settings, model=args.model, tracer=tracer)
    postings = load_postings(path)
    todo = sum(1 for p in postings if not p.summary)
    filled, failed = fill_summaries(
        postings, chat_model, max_tokens=ai_settings.llm.max_tokens
    )
    save_postings(filled, path)
    print(
        f"{len(postings)} postings, {todo} without a summary, {todo - len(failed)} summarised, {len(failed)} failed"
    )
    for message in failed:
        print(f"no summary: {message} (run the command again to retry)")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

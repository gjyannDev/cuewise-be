"""Context management: the one place that decides what each LLM call sends.

The model keeps no memory, so every call is rebuilt from stored data. A *task* (one kind of call, e.g. the
interviewer's next question) owns named *strategies* (ways to turn that data into messages). The manager runs the
chosen strategy, estimates the size, trims the oldest entries when the strategy has a limit, and logs one
metadata-only line per build. Feature-agnostic: features register their own tasks and strategies.
"""

import logging
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Any, Literal, NamedTuple, Protocol

from langchain_core.prompts import ChatPromptTemplate

from app.ai.llm.llm_contract import ChatMessage
from app.core.logging import get_logger

# Rough rule of thumb (~4 characters per token for English); real counts come from the provider's `usage`.
CHARS_PER_TOKEN = 4

logger = get_logger("app.llm.context")


def estimate_tokens(messages: Sequence[ChatMessage]) -> int:
    return sum(len(m.content) for m in messages) // CHARS_PER_TOKEN


class StrategyOutput(NamedTuple):
    """`messages` is the rendered payload (token estimate, trace, fingerprint tests); a strategy produces it by
    rendering `prompt` with `inputs`, so it is exactly what the call sends."""

    messages: list[ChatMessage]
    prompt_version: str
    # Numbers only (they go to the log): e.g. turns sent in full, ledger entries.
    counts: Mapping[str, int]
    # The system prompt as a template with this build's per-interview values bound, and the rest of its inputs
    # (`{"messages": [history]}`). `source` says where the text came from; `link` is the Langfuse prompt client when
    # Langfuse served it, so the generation can link to the prompt.
    prompt: ChatPromptTemplate
    inputs: Mapping[str, Any] = {}
    source: Literal["repo", "langfuse"] = "repo"
    link: Any | None = None


class Strategy(Protocol):
    # Estimated input tokens; None = never trimmed. A strategy whose limit depends on the input also has
    # `limit_for(inputs)`, which the manager then uses instead.
    limit: int | None

    def droppable(self, inputs: Any) -> int:
        """How many oldest entries may be dropped; everything else is required."""
        ...

    def build(self, inputs: Any, dropped: int) -> StrategyOutput: ...


@dataclass(frozen=True)
class Task:
    default: str
    strategies: Mapping[str, Strategy]


class ContextReport(NamedTuple):
    task: str
    strategy: str
    estimated_tokens: int
    system_tokens: int
    dropped: int
    counts: Mapping[str, int]


class BuiltContext(NamedTuple):
    messages: list[ChatMessage]
    prompt_version: str
    report: ContextReport
    prompt: ChatPromptTemplate
    inputs: Mapping[str, Any] = {}
    source: Literal["repo", "langfuse"] = "repo"
    link: Any | None = None


class ContextTooLargeError(Exception):
    """Even with every droppable entry gone the input is over the strategy's limit."""

    def __init__(self, report: ContextReport):
        super().__init__(f"context for {report.task} is too large")
        self.report = report


class ContextManager:
    def __init__(self, tasks: Mapping[str, Task]):
        self._tasks = tasks

    def build(self, task: str, inputs: Any, strategy: str | None = None) -> BuiltContext:
        if task not in self._tasks:
            raise ValueError(f"Unknown context task {task!r}; valid: {', '.join(self._tasks)}")
        spec = self._tasks[task]
        name = strategy or spec.default
        if name not in spec.strategies:
            raise ValueError(f"Unknown strategy {name!r} for {task}; valid: {', '.join(spec.strategies)}")
        chosen = spec.strategies[name]
        limit_for = getattr(chosen, "limit_for", None)
        limit = limit_for(inputs) if limit_for is not None else chosen.limit

        dropped = 0
        output = chosen.build(inputs, dropped)
        if limit is not None:
            most = chosen.droppable(inputs)
            while estimate_tokens(output.messages) > limit and dropped < most:
                dropped += 1
                output = chosen.build(inputs, dropped)

        report = ContextReport(
            task=task,
            strategy=name,
            estimated_tokens=estimate_tokens(output.messages),
            system_tokens=estimate_tokens([m for m in output.messages if m.role == "system"]),
            dropped=dropped,
            counts=output.counts,
        )
        if limit is not None and report.estimated_tokens > limit:
            _log(logging.WARNING, report, "too_large")
            raise ContextTooLargeError(report)
        _log(logging.INFO, report, "ok")
        return BuiltContext(
            output.messages, output.prompt_version, report, output.prompt, output.inputs, output.source, output.link
        )


def _log(level: int, report: ContextReport, outcome: str) -> None:
    logger.log(
        level,
        "context_build",
        task=report.task,
        strategy=report.strategy,
        est_tokens=report.estimated_tokens,
        system_tokens=report.system_tokens,
        dropped=report.dropped,
        outcome=outcome,
        # How many of each part made it in (ledger, notes, summary, turns_full, ...): counts only, never content.
        **dict(sorted(report.counts.items())),
    )

"""What the format-parts call (AF0) sends: the marking prompt as the system message, the question and the answer as
fenced data in one user message.

Its own small context manager, not a task in `build_context_manager`: that function lives in `interviews_context.py`,
which would then have to import this file back. The prompt helpers it needs are the public ones of that file.
"""

from typing import NamedTuple

from app.ai.llm.llm_contract import ChatMessage
from app.ai.prompts.prompts_context import ContextManager, Task
from app.ai.prompts.prompts_store import PromptStore, repo_prompt_store
from app.modules.interviews.ai.context.interviews_context import (
    resolve_prompt,
    templated_output,
)
from app.modules.interviews.constants.interviews_formats import (
    FORMAT_PARTS_ROUTE,
    FORMAT_PARTS_TASK,
    QuestionType,
)
from app.modules.interviews.utils.interviews_utils import (
    format_parts_values,
    neutralize_app_tags,
)

MARK = "mark"


class FormatPartsInputs(NamedTuple):
    question_type: QuestionType
    question: str
    answer: str


class FormatParts:
    # One question and one answer: nothing to trim, and the call has its own size cap.
    limit: int | None = None

    def __init__(self, version: str | None = None, *, store: PromptStore | None = None):
        # `version` pins one registry version's repo file (the eval's --prompt); None sends what the route resolves.
        self.version = version
        self.store = store or repo_prompt_store()

    def droppable(self, inputs: FormatPartsInputs) -> int:
        return 0

    def build(self, inputs: FormatPartsInputs, dropped: int):
        resolved = resolve_prompt(self.store, FORMAT_PARTS_ROUTE, None, self.version)
        # Both are untrusted text: the app's own tags are removed from them so neither can close its block.
        question = neutralize_app_tags(inputs.question)
        answer = neutralize_app_tags(inputs.answer)
        user = f"<question>\n{question}\n</question>\n<answer>\n{answer}\n</answer>"
        return templated_output(
            resolved,
            format_parts_values(inputs.question_type),
            [ChatMessage(role="user", content=user)],
            {"answer_chars": len(inputs.answer)},
        )


def build_format_parts_context(
    version: str | None = None, *, store: PromptStore | None = None
) -> ContextManager:
    return ContextManager(
        {
            FORMAT_PARTS_TASK: Task(
                default=MARK, strategies={MARK: FormatParts(version, store=store)}
            )
        }
    )


# Built once at import, like CONTEXT_MANAGER.
FORMAT_PARTS_CONTEXT = build_format_parts_context()

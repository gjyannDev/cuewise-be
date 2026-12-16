"""The startup prompt check: the registry is consistent, and every routed version's declared variables are exactly the
values its call supplies.

`registry.validate()` covers files, hashes, declared vs placeholder variables and routes. This adds the other half of
the contract: for each route, the names the call code fills (`*_values`, plus the history through `messages`) must equal
the version's declared `variables`, so a prompt that needs a value the code lacks (or ignores one it passes) is caught
before the first request instead of failing mid-interview. `app/main.py` runs it before anything else.
"""

from collections.abc import Callable, Mapping

from app.ai.prompts.prompts_registry import PromptRegistry, prompt_registry

from ..constants.interviews_constants import InterviewType, JobRole, Level
from ..constants.interviews_formats import QuestionType
from .interviews_utils import (
    decision_values,
    feedback_score_values,
    feedback_write_values,
    format_parts_values,
    interviewer_v2_values,
    interviewer_values,
    summary_values,
    typed_feedback_score_values,
)

_SETUP = {"role": JobRole.backend, "level": Level.senior, "interview_type": InterviewType.mixed}

# The values each route's call fills (sample inputs: only the names matter). The history is always `messages`.
_SUPPLIED: dict[str, Callable[[], Mapping[str, object]]] = {
    "interviews/interviewer_turn": lambda: interviewer_v2_values(**_SETUP, question_count=5),
    "interviews/interviewer_stream": lambda: interviewer_v2_values(**_SETUP, question_count=5),
    "interviews/full_history": lambda: interviewer_values(**_SETUP, question_number=1, question_count=5),
    "interviews/follow_up_decision": lambda: decision_values(**_SETUP),
    "interviews/format_parts": lambda: format_parts_values(QuestionType.story),
    "interviews/job_description_summary": summary_values,
    "interviews/feedback_score/untyped": lambda: feedback_score_values(**_SETUP),
    "interviews/feedback_score/typed": lambda: typed_feedback_score_values(**_SETUP),
    "interviews/feedback_write": lambda: feedback_write_values(**_SETUP),
    # The résumé prompt takes no values: the résumé itself is the user message.
    "profile/profile_extract": dict,
}


class PromptCheckError(Exception):
    """One or more prompts cannot be sent; the message lists each one."""


def check_prompts(registry: PromptRegistry | None = None) -> None:
    """Raises PromptCheckError naming every file, hash, variable or route problem in the registry."""
    registry = registry or prompt_registry()
    problems = registry.validate()
    for path, variant in registry.routes():
        name = registry.langfuse_name(path, variant)
        if (supplier := _SUPPLIED.get(name) or _SUPPLIED.get(path)) is None:
            problems.append(f"{name}: the startup check knows no values for this route")
            continue
        version = registry.route(path, variant)
        entry = registry.versions.get(version)
        if entry is None:
            continue  # validate() already named it
        supplied = set(supplier())
        declared = set(entry.variables)
        problems += [
            f"{name}: {version} declares {{{{{v}}}}} but the call supplies no value for it" for v in sorted(declared - supplied)
        ]
        problems += [
            f"{name}: the call supplies {{{{{v}}}}} but {version} does not declare it" for v in sorted(supplied - declared)
        ]
    if problems:
        raise PromptCheckError("Prompt check failed:\n" + "\n".join(dict.fromkeys(problems)))

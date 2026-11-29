"""Test helper: the system text a prompt template sends for given values (what the old string renderers returned)."""

from collections.abc import Mapping

from app.ai.prompts.prompts_registry import prompt_registry
from app.ai.prompts.prompts_template import prompt_template, render_messages


def system_text(text: str, values: Mapping[str, object]) -> str:
    """The system message of `prompt_template(text)` with `values` bound and no history."""
    return render_messages(prompt_template(text).partial(**values), {"messages": []})[0].content


def version_text(version: str, values: Mapping[str, object]) -> str:
    """`system_text` for a registry version's repo file."""
    return system_text(prompt_registry().text(version), values)

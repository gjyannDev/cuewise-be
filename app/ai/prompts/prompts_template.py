"""The conversion of a prompt's text (`prompts_registry.py` reads the files) into a LangChain template, and of messages
between our shape and LangChain's."""

import re
from functools import cache
from typing import Any

from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, SystemMessage
from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder,
    SystemMessagePromptTemplate,
)

from app.ai.llm.llm_contract import ChatMessage
from app.ai.tracing.tracing_chat import chat_messages

MESSAGES = "messages"
_MESSAGE_TYPES: dict[str, type[BaseMessage]] = {"system": SystemMessage, "user": HumanMessage, "assistant": AIMessage}
# Every brace is escaped first, so the prompt's literal JSON braces survive; then the escaped `{{name}}` placeholders
# (now four braces each side) become f-string fields. Exact and deterministic: no guessing which brace is JSON.
_ESCAPED_PLACEHOLDER = re.compile(r"\{\{\{\{(\w+)\}\}\}\}")


def langchain_message(message: ChatMessage) -> BaseMessage:
    """Our message as a LangChain message object (never a `("role", "text")` tuple: that is parsed as a template)."""
    return _MESSAGE_TYPES[message.role](content=message.content)


def render_messages(template: ChatPromptTemplate, values: dict[str, Any]) -> list[ChatMessage]:
    """What the template sends for `values`, in our message shape: the system text, then the history in order."""
    return chat_messages(template.invoke(values).to_messages())


@cache
def prompt_template(text: str) -> ChatPromptTemplate:
    """The system message from a prompt's `{{name}}` text, then the history through a `messages` placeholder.

    f-string format, not mustache: mustache HTML-escapes values (`&` -> `&amp;`), which would change what the model
    receives. A value is inserted as typed and never read again, so a `{{x}}` inside an answer stays text. A variable
    left unfilled raises KeyError when the template is invoked, before any model call.
    """
    escaped = text.replace("{", "{{").replace("}", "}}")
    fields = _ESCAPED_PLACEHOLDER.sub(r"{\1}", escaped)
    return ChatPromptTemplate.from_messages(
        [SystemMessagePromptTemplate.from_template(fields, template_format="f-string"), MessagesPlaceholder(MESSAGES)]
    )

"""The shared prompt loader (prompt-registry AC9, EC13) and the text -> LangChain template conversion (U4 Step 2)."""

import re

import pytest
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

from app.ai.prompts.prompts_registry import load_registry
from app.ai.prompts.prompts_template import prompt_template


def _system(template, **values) -> str:
    messages = template.invoke({"messages": [], **values}).to_messages()
    assert [type(m) for m in messages] == [SystemMessage]
    return messages[0].content


def test_the_template_declares_the_placeholders_plus_messages():  # AC3
    template = prompt_template("Hi {{role}} at {{level}}. {{role}} again.")

    assert sorted(template.input_variables) == ["level", "messages", "role"]


def test_partial_variables_leave_only_the_rest_as_inputs():  # AC3
    template = prompt_template("Hi {{role}} at {{level}}.").partial(role="Backend", level="Junior")

    assert template.input_variables == ["messages"]
    assert _system(template) == "Hi Backend at Junior."


def test_literal_json_braces_are_kept():
    template = prompt_template('Reply {"a": {"b": [1]}} for {{role}}.')

    assert _system(template, role="X") == 'Reply {"a": {"b": [1]}} for X.'


@pytest.mark.parametrize("value", ["{{role}}", "{x}", "a & b <c> 'd' \"e\"", "{}", "}{", "{0}", "%s"])
def test_values_are_inserted_literally_never_rendered_or_escaped(value):  # EC8, AC9
    template = prompt_template("Role: {{role}}. Level: {{level}}.")

    assert _system(template, role=value, level="L") == f"Role: {value}. Level: L."


def test_a_missing_variable_fails_before_any_model_call_naming_it():  # EC5
    template = prompt_template("Hi {{role}} at {{level}}.")

    with pytest.raises(KeyError) as error:
        template.invoke({"messages": [], "role": "x"})

    assert "level" in str(error.value)


def test_history_goes_in_through_the_messages_placeholder_in_order():
    template = prompt_template("Sys {{role}}.")
    history = [HumanMessage(content="q"), AIMessage(content="a")]

    out = template.invoke({"messages": history, "role": "R"}).to_messages()

    assert [(type(m), m.content) for m in out] == [(SystemMessage, "Sys R."), (HumanMessage, "q"), (AIMessage, "a")]


def test_an_empty_history_adds_no_messages():  # EC14
    assert len(prompt_template("Sys.").invoke({"messages": []}).to_messages()) == 1


def test_every_registry_file_renders_exactly_like_the_old_renderer():  # AC6
    registry = load_registry()
    old = re.compile(r"\{\{(\w+)\}\}")
    for entry in registry.versions.values():
        text = registry.text(entry.name)
        values = {name: f"<{name} & {{{{x}}}} {{y}}>" for name in entry.variables}
        expected = old.sub(lambda m, values=values: values[m.group(1)], text)

        template = prompt_template(text)

        assert sorted(template.input_variables) == sorted([*entry.variables, "messages"]), entry.name
        assert _system(template, **values) == expected, entry.name

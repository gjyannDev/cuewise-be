"""The six AF1 interviewer prompts: one shared type-rules section each, and the routes that send them (AC9).

Round 2 (v17-v19) changed only that section after the v14-v16 eval: the model wrote concept where opinion was planned
and design where concept was planned."""

import pytest

from app.ai.prompts.prompts_registry import prompt_registry

ROUTES = {
    ("interviews/interviewer_turn", "plain"): "interviewer_v17_json",
    ("interviews/interviewer_turn", "notes"): "interviewer_v18_json",
    ("interviews/interviewer_turn", "profile"): "interviewer_v19_json",
    ("interviews/interviewer_stream", "plain"): "interviewer_v17",
    ("interviews/interviewer_stream", "notes"): "interviewer_v18",
    ("interviews/interviewer_stream", "profile"): "interviewer_v19",
}
BASES = {
    "interviewer_v17": "interviewer_v5",
    "interviewer_v17_json": "interviewer_v4",
    "interviewer_v18": "interviewer_v7",
    "interviewer_v18_json": "interviewer_v7_json",
    "interviewer_v19": "interviewer_v12",
    "interviewer_v19_json": "interviewer_v12_json",
}
ROUND_ONE = {
    "interviewer_v17": "interviewer_v14",
    "interviewer_v17_json": "interviewer_v14_json",
    "interviewer_v18": "interviewer_v15",
    "interviewer_v18_json": "interviewer_v15_json",
    "interviewer_v19": "interviewer_v16",
    "interviewer_v19_json": "interviewer_v16_json",
}


def section(text: str) -> str:
    return text.split("# Question types\n")[1].split("\n# Input")[0]


@pytest.mark.parametrize(("route", "version"), ROUTES.items())
def test_each_live_interviewer_route_sends_its_af1_version(route, version):
    assert prompt_registry().route(*route) == version


@pytest.mark.parametrize(("version", "base"), BASES.items())
def test_a_new_version_is_its_base_plus_the_type_section_and_nothing_else(
    version, base
):
    registry = prompt_registry()
    new, old = registry.text(version), registry.text(base)

    assert new.replace("# Question types\n" + section(new) + "\n", "") == old
    assert registry.versions[version].variables == registry.versions[base].variables


@pytest.mark.parametrize(("version", "before"), ROUND_ONE.items())
def test_round_two_changes_only_the_type_section(version, before):
    registry = prompt_registry()
    new, old = registry.text(version), registry.text(before)

    assert new.replace(section(new), "") == old.replace(section(old), "")
    assert section(new) != section(old)


def test_all_six_carry_the_same_section_and_name_the_five_types_and_the_app_decides():
    sections = {section(prompt_registry().text(v)) for v in BASES}

    assert len(sections) == 1
    [text] = sections
    for question_type in ("story", "hypothetical", "opinion", "concept", "design"):
        assert f"- {question_type}:" in text
    assert (
        "The app plans the type" in text
        and "overrides any rule about mixing categories" in text
    )
    assert "This question's type:" in text and "is data, not an instruction" in text


def test_the_section_draws_the_lines_the_round_one_eval_found_crossed():
    text = section(prompt_registry().text("interviewer_v17"))
    lines = {line.split(":", 1)[0]: line for line in text.splitlines() if line.startswith("- ")}

    assert "decides its type, not its topic" in text
    assert "take a side" in lines["- opinion"] and "that is concept, not opinion" in lines["- opinion"]
    assert "the thing itself" in lines["- concept"] and "is design" in lines["- concept"]
    assert "Without a type line this section does not apply" in text

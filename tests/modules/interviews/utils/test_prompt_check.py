"""The startup prompt check (prompt-registry AC8, EC5, EC6; U4 AC3-AC5, EC7, EC9): the registry is consistent and every
routed version's declared variables are exactly the values its call supplies."""

import json
import shutil

import pytest

from app.ai.prompts.prompts_registry import PROMPTS_DIR, load_registry, text_sha256
from app.modules.interviews.utils.interviews_prompt_utils import (
    PromptCheckError,
    check_prompts,
)


@pytest.fixture
def folder(tmp_path):
    """A writable copy of the shipped prompts and registry."""
    target = tmp_path / "prompts"
    shutil.copytree(PROMPTS_DIR, target)
    return target


def registry_data(folder) -> dict:
    return json.loads((folder / "prompt_registry.json").read_text(encoding="utf-8"))


def save(folder, data: dict) -> None:
    (folder / "prompt_registry.json").write_text(json.dumps(data), encoding="utf-8")


def append_to(folder, version: str, extra: str, *, declare: str | None = None) -> None:
    """Add text to a prompt file, keeping its hash (and, with `declare`, its variables) honest."""
    data = registry_data(folder)
    entry = data["versions"][version]
    path = folder / entry["file"]
    path.write_text(path.read_text(encoding="utf-8") + extra, encoding="utf-8", newline="")
    entry["sha256"] = text_sha256(path.read_text(encoding="utf-8"))
    if declare:
        entry["variables"] = sorted({*entry["variables"], declare})
    save(folder, data)


def test_the_shipped_prompts_pass():  # AC8
    check_prompts()


def test_an_edited_routed_file_is_refused_naming_it(folder):  # EC7
    path = folder / "interviewer_v5.md"
    path.write_text(path.read_text(encoding="utf-8") + "\nedited in place", encoding="utf-8", newline="")

    with pytest.raises(PromptCheckError, match="interviewer_v5: interviewer_v5.md does not match its sha256"):
        check_prompts(load_registry(folder))


def test_a_missing_routed_file_is_named(folder):  # EC5
    (folder / "interviewer_v8_json.md").unlink()

    with pytest.raises(PromptCheckError, match="interviewer_v8_json: interviewer_v8_json.md is missing"):
        check_prompts(load_registry(folder))


def test_a_route_to_an_archived_version_is_refused(folder):  # EC9
    data = registry_data(folder)
    data["routes"]["interviews/feedback_score"] = "feedback_score_v1"
    save(folder, data)

    with pytest.raises(PromptCheckError, match="interviews/feedback_score routes to feedback_score_v1, which is archived"):
        check_prompts(load_registry(folder))


def test_a_variable_the_call_does_not_supply_is_named(folder):  # AC3, AC4, EC6
    append_to(folder, "follow_up_decision_v1", "\n{{shoe_size}}", declare="shoe_size")

    with pytest.raises(PromptCheckError, match=r"interviews/follow_up_decision/untyped: follow_up_decision_v1 declares \{\{shoe_size\}\} but"):
        check_prompts(load_registry(folder))


def test_a_value_the_call_supplies_but_the_prompt_lacks_is_named(folder):  # AC3, AC4
    data = registry_data(folder)
    entry = data["versions"]["job_description_summary_v2"]
    path = folder / entry["file"]
    path.write_text(path.read_text(encoding="utf-8").replace("{{max_words}}", "60"), encoding="utf-8", newline="")
    entry["sha256"] = text_sha256(path.read_text(encoding="utf-8"))
    entry["variables"] = ["max_length"]
    save(folder, data)
    # job_description_summary_v1 (archived) still has both, so only the routed version is judged

    with pytest.raises(PromptCheckError, match=r"interviews/job_description_summary: .*\{\{max_words\}\}"):
        check_prompts(load_registry(folder))


def test_every_problem_is_reported_in_one_error(folder):
    (folder / "interviewer_v8_json.md").unlink()
    append_to(folder, "follow_up_decision_v1", "\n{{shoe_size}}", declare="shoe_size")

    with pytest.raises(PromptCheckError) as raised:
        check_prompts(load_registry(folder))

    assert str(raised.value).count("\n") == 2  # a heading line, then one line per problem

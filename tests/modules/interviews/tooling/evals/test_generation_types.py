"""AF1 in the generation eval: arm Z (the prompts before AF1, no type line) beside the arms that follow the app now
(a type line from the plan), and the blind type sheet each repeat leaves for the maintainer to label."""

# `corpus` and `lf` are pytest fixtures imported from test_generation_eval.py: using them as test parameters is how
# pytest injects them, not a redefinition.
# ruff: noqa: F811

import argparse
import json
from typing import cast

import pytest

from app.ai.llm.llm_contract import LLMResult
from app.modules.interviews.constants.interviews_formats import QuestionType
from app.modules.interviews.repositories.interviews_knowledge_repository import (
    KnowledgeRepository,
)
from app.modules.interviews.tooling.evals.interviews_rag_evals import (
    BEFORE_AF1,
    parse_arms,
    run_generation,
)
from tests.fakes.fakes_clients import FakeEmbedder
from tests.fakes.fakes_provider import FakeProvider
from tests.fakes.fakes_provider_chat import ProviderChatModel
from tests.modules.interviews.tooling.evals.test_generation_arms import (
    RecordingWriter,
    run,
)
from tests.modules.interviews.tooling.evals.test_generation_eval import (
    corpus,  # noqa: F401 (a fixture)
    lf,  # noqa: F401 (a fixture)
    quiet,
)

TYPE_LINE = "This question's type: "


def test_the_before_arm_pins_the_prompts_the_app_sent_before_af1():
    assert (BEFORE_AF1.plain, BEFORE_AF1.notes, BEFORE_AF1.profile) == (
        "interviewer_v5",
        "interviewer_v7",
        "interviewer_v12",
    )


def test_arm_z_runs_with_the_old_arms_and_is_refused_beside_the_grouped_ones():
    assert parse_arms("z,a") == ("A", "Z")
    for text in ("P,Z", "S,Z", "J,Z"):
        with pytest.raises(argparse.ArgumentTypeError):
            parse_arms(text)


def test_an_af1_arm_gets_the_plan_in_its_status_block_and_arm_z_does_not(
    db, corpus, lf, tmp_path
):  # AC9, AC10
    writer = RecordingWriter()

    assert (
        run(db, quiet(lf), tmp_path / "blind.md", writer, FakeEmbedder(), ("A", "Z"))
        == 0
    )

    half = len(writer.prompts) // 2
    typed, before = writer.prompts[:half], writer.prompts[half:]
    assert len(typed) == len(before) > 0
    assert all(TYPE_LINE in m[-1].content for m in typed)
    assert all("# Question types" in m[0].content for m in typed)
    assert not any(TYPE_LINE in m[-1].content for m in before)
    assert not any("# Question types" in m[0].content for m in before)
    versions = {
        r["metadata"]["arm"]: r["metadata"]["prompt.interviewer"] for r in lf.experiments
    }
    assert versions == {"A": "interviewer_v17", "Z": "interviewer_v5"}


def test_each_repeat_writes_a_blind_type_sheet_of_the_typed_arms_only(
    db, corpus, lf, tmp_path
):  # AC10
    writer = RecordingWriter()
    run(db, quiet(lf), tmp_path / "blind.md", writer, FakeEmbedder(), ("A", "Z"))

    sheet = tmp_path / "blind.generation-stream-r1.md"
    key = json.loads(sheet.with_suffix(".key.json").read_text(encoding="utf-8"))
    text = sheet.read_text(encoding="utf-8")
    assert text.count("\nType:\n") == len(key) == len(writer.prompts) // 2
    assert {info["case"].rsplit("/", 1)[1] for info in key.values()} == {"A"}
    assert {info["type"] for info in key.values()} <= {t.value for t in QuestionType}
    assert not any(info["case"] in text for info in key.values())
    assert "situation number" in text


def test_a_run_without_a_typed_arm_writes_no_type_sheet(db, corpus, lf, tmp_path):
    args = argparse.Namespace(
        repeat=1,
        pause_seconds=0,
        sheet=str(tmp_path / "b.md"),
        seed=8,
        note=None,
        arms=("Z",),
    )

    run_generation(
        args,
        ProviderChatModel(cast(FakeProvider, RecordingWriter())),
        FakeEmbedder(),
        KnowledgeRepository(db),
        400,
        tracer=quiet(lf),
        model="m",
    )

    assert not list(tmp_path.glob("b.generation-*"))


class JsonWriter(RecordingWriter):
    """The blocking route's writer replies in JSON."""

    def complete(self, messages, **kwargs):
        reply = super().complete(messages, **kwargs)
        question = reply.text.split("\n", 1)[1]
        return LLMResult(
            text=json.dumps({"question": question, "category": "technical"}),
            model="fake",
            prompt_tokens=200,
            completion_tokens=12,
            latency_ms=5,
            finish_reason="stop",
            attempts=1,
        )


def test_the_stream_and_blocking_runs_keep_their_own_type_sheets(db, corpus, lf, tmp_path):
    def blocking_run():
        args = argparse.Namespace(
            repeat=1,
            pause_seconds=0,
            sheet=str(tmp_path / "blind.md"),
            seed=8,
            note=None,
            arms=("A",),
            blocking=True,
        )
        return run_generation(
            args, ProviderChatModel(JsonWriter()), FakeEmbedder(), KnowledgeRepository(db), 400, tracer=quiet(lf), model="m"
        )

    run(db, quiet(lf), tmp_path / "blind.md", RecordingWriter(), FakeEmbedder(), ("A",))
    stream_text = (tmp_path / "blind.generation-stream-r1.md").read_text(encoding="utf-8")

    assert blocking_run() == 0

    assert (tmp_path / "blind.generation-stream-r1.md").read_text(encoding="utf-8") == stream_text
    assert (tmp_path / "blind.generation-blocking-r1.md").is_file()
    assert (tmp_path / "blind.generation-blocking-r1.key.json").is_file()
    assert not (tmp_path / "blind.generation-r1.md").exists()


def test_arm_z_refuses_the_blocking_route(db, corpus, lf, tmp_path, capsys):
    args = argparse.Namespace(
        repeat=1,
        pause_seconds=0,
        sheet=str(tmp_path / "b.md"),
        seed=8,
        note=None,
        arms=("A", "Z"),
        blocking=True,
    )

    code = run_generation(
        args,
        ProviderChatModel(cast(FakeProvider, RecordingWriter())),
        FakeEmbedder(),
        KnowledgeRepository(db),
        400,
        tracer=quiet(lf),
    )

    assert code == 1 and lf.experiments == []
    assert "stream route" in capsys.readouterr().out

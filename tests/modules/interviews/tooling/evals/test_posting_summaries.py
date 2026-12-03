"""The posting-summaries command (U5a): the app's own summary call, once per posting without a summary, with the prompt
version and model recorded; a failed or rejected summary leaves the posting empty. The fake chat model answers, so no
network."""

import json

from google.api_core import exceptions as gx

from app.modules.interviews.tooling.evals.interviews_posting_summaries import (
    fill_summaries,
    main,
)
from app.modules.interviews.tooling.evals.interviews_rag_evals import (
    JobRole,
    Level,
    Posting,
    load_postings,
)
from tests.fakes.fakes_chat import FakeChatModel

LONG_AD = "We are a fast-growing company with great benefits and snacks. Join us. " * 20 + "Backend role on Python."
SHORT = "Backend engineer for Python services on PostgreSQL."


def posting(i, summary=None):
    return Posting(
        id=f"p{i}",
        role=JobRole.backend,
        level=Level.mid,
        expected=["backend.md#A"],
        text=LONG_AD,
        summary=summary,
        summary_prompt="job_description_summary_v2" if summary else None,
        summary_model="old-model" if summary else None,
    )


def test_a_summary_is_saved_with_the_prompt_version_and_the_model():
    [filled], failed = fill_summaries([posting(0)], FakeChatModel([SHORT]), max_tokens=500)

    assert failed == []
    assert filled.summary == SHORT
    assert filled.summary_prompt == "job_description_summary_v2"
    assert filled.summary_model  # the model the reply came from, as the call recorded it


def test_a_posting_that_already_has_a_summary_is_left_alone_and_not_called():
    model = FakeChatModel([])  # any call would fail the test

    [kept], failed = fill_summaries([posting(0, summary="Kept summary.")], model, max_tokens=500)

    assert failed == [] and kept.summary == "Kept summary." and kept.summary_model == "old-model"


def test_a_failed_call_leaves_the_posting_without_a_summary_and_is_reported():  # EC6
    [filled], failed = fill_summaries(
        [posting(0)], FakeChatModel([gx.InvalidArgument("rejected")]), max_tokens=500
    )

    assert filled.summary is None and filled.summary_model is None
    assert len(failed) == 1 and failed[0].startswith("p0:")


def test_a_reply_the_app_would_reject_is_not_saved():  # a "summary" longer than the ad
    [filled], failed = fill_summaries([posting(0)], FakeChatModel([LONG_AD * 2]), max_tokens=500)

    assert filled.summary is None
    assert failed == ["p0: rejected_reply"]


def test_main_writes_the_file_and_a_second_run_only_retries_what_failed(tmp_path, capsys):
    path = tmp_path / "postings.json"
    two = [posting(0), posting(1)]
    path.write_text(json.dumps([p.model_dump(mode="json") for p in two]), encoding="utf-8")

    first = main([], chat_model=FakeChatModel([SHORT, gx.InvalidArgument("rejected")]), path=path)

    assert first == 1
    saved = load_postings(path)
    assert [p.summary for p in saved] == [SHORT, None]
    assert "p1" in capsys.readouterr().out

    second = main([], chat_model=FakeChatModel(["Second summary."]), path=path)

    assert second == 0
    assert [p.summary for p in load_postings(path)] == [SHORT, "Second summary."]

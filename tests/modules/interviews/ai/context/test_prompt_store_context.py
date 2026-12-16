"""The interviewer strategies send what the prompt store resolves (U4 Step 7): Langfuse's text with its link when the
store has it, a pinned version's repo file when one is pinned, and the notes / profile variant of the route."""

import json
import uuid
from types import SimpleNamespace

from app.ai.prompts.prompts_registry import prompt_registry
from app.ai.prompts.prompts_store import PromptStore, ResolvedPrompt, repo_prompt_store
from app.ai.tracing.tracing_chat import TracerHandle
from app.ai.tracing.tracing_tracer import Tracer
from app.modules.interviews.ai.calls.interviews_write import write
from app.modules.interviews.ai.context.interviews_context import (
    FeedbackScoreInputs,
    FeedbackWriteInputs,
    InterviewerInputs,
    SummaryInputs,
    build_context_manager,
    write_trace_labels,
)
from app.modules.interviews.ai.turn.interviews_turn_limits import Deadline
from app.modules.interviews.constants.interviews_constants import (
    DECISION_TASK,
    FEEDBACK_SCORE_TASK,
    FEEDBACK_WRITE_TASK,
    FULL_HISTORY,
    INTERVIEWER_STREAM_TASK,
    INTERVIEWER_TASK,
    SUMMARY_MAX_LENGTH,
    SUMMARY_MAX_WORDS,
    SUMMARY_TASK,
    FollowUpAction,
    FollowUpGap,
    InterviewType,
    JobRole,
    Level,
)
from app.modules.interviews.utils.interviews_knowledge_utils import ReferenceNote
from app.modules.interviews.utils.interviews_utils import (
    QuestionTurn,
    interviewer_v2_values,
)
from tests.ai.tracing.test_tracing import FakeClient
from tests.fakes.fakes_chat import FakeChatModel, fake_reply
from tests.prompt_render import version_text

REGISTRY = prompt_registry()
LINK = object()
NOTES = (ReferenceNote(uuid.uuid7(), "API design", "Probe versioning.", 1, 0.9),)


class FakeStore(PromptStore):
    """A PromptStore that records what was asked and answers with a Langfuse-served text."""

    def __init__(self, text: str = "Langfuse text for {{role}} at {{level}}, {{question_count}} questions."):
        super().__init__(REGISTRY, Tracer(None), source="repo", ttl_seconds=60, timeout_seconds=2)
        self.asked: list[tuple[str, str | None]] = []
        self.text = text

    def resolve(self, path: str, variant: str | None = None) -> ResolvedPrompt:
        self.asked.append((path, variant))
        return ResolvedPrompt(REGISTRY.route(path, variant), self.text, "langfuse", LINK)

    def pinned(self, version: str) -> ResolvedPrompt:
        return repo_prompt_store().pinned(version)


def inputs(**overrides) -> InterviewerInputs:
    values = {
        "role": JobRole.backend,
        "level": Level.mid,
        "interview_type": InterviewType.technical,
        "question_count": 5,
        "job_description": "Payments APIs in Python.",
        "turns": [QuestionTurn("Question 1 about queues?", "technical", "Answer 1 text.")],
    }
    return InterviewerInputs(**(values | overrides))


def test_a_store_served_text_is_what_the_system_message_says_and_carries_its_link():  # AC8
    built = build_context_manager(store=FakeStore()).build(INTERVIEWER_TASK, inputs())

    assert built.messages[0].content == "Langfuse text for backend at mid, 5 questions."
    assert (built.source, built.link, built.prompt_version) == (
        "langfuse",
        LINK,
        "interviewer_v17_json",
    )
    assert built.prompt is not None and built.inputs["messages"]


def old_system(version: str) -> str:
    """What the old string renderer made of this version's file for `inputs()`."""
    return version_text(
        version,
        interviewer_v2_values(
            role=JobRole.backend, level=Level.mid, interview_type=InterviewType.technical, question_count=5
        ),
    )


def test_the_default_store_sends_the_repo_file_with_no_link():  # EC10, AC6
    built = build_context_manager().build(INTERVIEWER_TASK, inputs())

    assert built.messages[0].content == old_system("interviewer_v17_json")
    assert (built.source, built.link, built.prompt_version) == (
        "repo",
        None,
        "interviewer_v17_json",
    )


def test_a_pinned_version_sends_its_repo_file_and_never_asks_the_store():  # EC13
    store = FakeStore()

    built = build_context_manager({"window_ledger": "interviewer_v3"}, store=store).build(INTERVIEWER_TASK, inputs())

    assert built.prompt_version == "interviewer_v3" and built.source == "repo" and built.link is None
    assert store.asked == []
    assert built.messages[0].content == old_system("interviewer_v3")


def test_full_history_can_be_pinned_and_resolves_its_own_route():
    store = FakeStore()

    pinned = build_context_manager({FULL_HISTORY: "interviewer_v1"}, store=store).build(
        INTERVIEWER_TASK, inputs(), strategy=FULL_HISTORY
    )
    unpinned = build_context_manager(store=store).build(INTERVIEWER_TASK, inputs(), strategy=FULL_HISTORY)

    assert pinned.prompt_version == "interviewer_v1" and pinned.source == "repo"
    assert store.asked == [("interviews/full_history", None)] and unpinned.source == "langfuse"


def test_each_task_and_data_variant_asks_for_its_own_route():
    store = FakeStore()
    manager = build_context_manager(store=store)
    plain = inputs()
    notes = inputs(reference_notes=NOTES)
    follow_up = inputs(reference_notes=NOTES, mode=FollowUpAction.follow_up, gap=FollowUpGap.no_how)

    manager.build(INTERVIEWER_TASK, plain)
    manager.build(INTERVIEWER_TASK, notes)
    manager.build(INTERVIEWER_TASK, follow_up)
    manager.build(INTERVIEWER_STREAM_TASK, plain)
    manager.build(INTERVIEWER_STREAM_TASK, notes)

    assert store.asked == [
        ("interviews/interviewer_turn", "plain"),
        ("interviews/interviewer_turn", "notes"),
        ("interviews/interviewer_turn", "plain"),  # a follow-up never carries the notes
        ("interviews/interviewer_stream", "plain"),
        ("interviews/interviewer_stream", "notes"),
    ]


def test_decide_summary_and_feedback_each_ask_for_their_own_route_and_carry_the_link():  # AC8
    store = FakeStore("Langfuse {{max_words}} words in {{max_length}} characters.")
    manager = build_context_manager(store=store)

    summary = manager.build(SUMMARY_TASK, SummaryInputs("A long job description."))

    assert store.asked == [("interviews/job_description_summary", None)]
    assert summary.messages[0].content == f"Langfuse {SUMMARY_MAX_WORDS} words in {SUMMARY_MAX_LENGTH} characters."
    assert (summary.link, summary.source) == (LINK, "langfuse")
    assert summary.messages[1].content.startswith("<job_description>")

    store = FakeStore("Decide {{role}} {{max_follow_ups}} {{level_guidance}}")
    decision = build_context_manager(store=store).build(DECISION_TASK, inputs())
    assert store.asked == [("interviews/follow_up_decision", "untyped")]
    assert decision.messages[0].content.startswith("Decide backend ") and decision.link is LINK

    store = FakeStore("Score {{role}} {{score_min}}-{{score_max}}")
    score_inputs = FeedbackScoreInputs(JobRole.backend, Level.mid, InterviewType.technical, None, [], False, False)
    score = build_context_manager(store=store).build(FEEDBACK_SCORE_TASK, score_inputs)
    assert store.asked == [("interviews/feedback_score", "untyped")]
    assert score.messages[0].content == "Score backend 1-5" and score.link is LINK

    store = FakeStore("Write {{role}} {{tone}}")
    write_inputs = FeedbackWriteInputs(
        JobRole.backend, Level.mid, InterviewType.technical, 3.5, SimpleNamespace(questions=[]), False  # type: ignore[arg-type]
    )
    written = build_context_manager(store=store).build(FEEDBACK_WRITE_TASK, write_inputs)
    assert store.asked == [("interviews/feedback_write", None)]
    assert written.messages[0].content.startswith("Write backend ") and written.link is LINK


def test_the_trace_labels_name_where_the_text_came_from():
    langfuse = build_context_manager(store=FakeStore()).build(INTERVIEWER_TASK, inputs())
    repo = build_context_manager().build(INTERVIEWER_TASK, inputs())

    assert write_trace_labels(INTERVIEWER_TASK, langfuse, 1000)["prompt_source"] == "langfuse"
    assert write_trace_labels(INTERVIEWER_TASK, repo, 1000)["prompt_source"] == "repo"


def test_a_write_links_its_generation_to_the_langfuse_prompt_it_sent():  # AC8
    client = FakeClient()
    model = FakeChatModel([fake_reply(json.dumps({"question": "How do you retry safely?", "category": "technical"}))])
    model.callbacks = [TracerHandle(Tracer(client))]
    context = build_context_manager(store=FakeStore())

    written = write(
        model, context, uuid.uuid7(), inputs(), Deadline(lambda: 0.0, 30), follow_up_category=None, max_tokens=200
    )

    assert written.reply is not None
    [generation] = client.generations
    assert generation.kwargs["prompt"] is LINK
    assert generation.kwargs["metadata"]["prompt_source"] == "langfuse"
    sent_system = model.calls[0][0][0].content
    assert sent_system == "Langfuse text for backend at mid, 5 questions."


def test_a_repo_served_write_has_no_prompt_link():  # EC10
    client = FakeClient()
    model = FakeChatModel([fake_reply(json.dumps({"question": "How do you retry safely?", "category": "technical"}))])
    model.callbacks = [TracerHandle(Tracer(client))]

    write(
        model,
        build_context_manager(),
        uuid.uuid7(),
        inputs(),
        Deadline(lambda: 0.0, 30),
        follow_up_category=None,
        max_tokens=200,
    )

    [generation] = client.generations
    assert "prompt" not in generation.kwargs and generation.kwargs["metadata"]["prompt_source"] == "repo"


def test_user_text_in_an_answer_is_never_read_as_a_template():  # EC8, AC9
    tricky = QuestionTurn("Q1?", "technical", "I used {{role}} and {level} and <b>&amp;</b>")

    built = build_context_manager().build(INTERVIEWER_TASK, inputs(turns=[tricky]))

    assert "I used {{role}} and {level} and <b>&amp;</b>" in built.messages[-1].content

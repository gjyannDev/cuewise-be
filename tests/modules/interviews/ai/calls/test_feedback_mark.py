"""AF3 step 5: `FeedbackGenerator.mark` marks each typed thread that has an answer, in parallel, never raising."""

import json
import threading
import uuid

from google.api_core import exceptions as gx

from app.ai.tracing.tracing_tracer import Tracer
from app.modules.interviews.ai.calls.interviews_feedback import (
    FeedbackThread,
    ThreadTurn,
)
from app.modules.interviews.ai.calls.interviews_feedback_turn import FeedbackGenerator
from app.modules.interviews.ai.context.interviews_context import CONTEXT_MANAGER
from app.modules.interviews.constants import interviews_format_copy as format_copy
from app.modules.interviews.constants.interviews_constants import (
    FEEDBACK_MARK_STEP,
    QuestionCategory,
    QuestionKind,
)
from app.modules.interviews.constants.interviews_formats import (
    FormatPart,
    PartState,
    QuestionType,
)
from tests.ai.tracing.test_tracing import FakeClient
from tests.fakes.fakes_chat import FakeChatModel

B = QuestionCategory.behavioral
H = QuestionType.hypothetical
APPROACH_A = "I would first look at the error rate"
STEPS_A = "roll the change out to a small share of users"
MAIN_A = f"{APPROACH_A}. Then I would {STEPS_A}."
FOLLOW_A = "To check it worked I would watch the error dashboard for a day and keep a rollback ready."
VALIDATION_A = "watch the error dashboard for a day and keep a rollback ready"
MAIN_B = "I would start by asking the team what changed. Then I would write a plan with three steps."


def reply(approach=True, steps=True, validation=False, *, quotes=None) -> str:
    quotes = quotes or {}
    marks = {
        "approach": (approach, quotes.get("approach", APPROACH_A)),
        "steps": (steps, quotes.get("steps", STEPS_A)),
        "validation": (validation, quotes.get("validation", VALIDATION_A)),
    }
    return json.dumps(
        {"parts": [{"part": p, "present": ok, "quote": q if ok else None} for p, (ok, q) in marks.items()]}
    )


def thread(n: int, answers: tuple[str, ...], question_type=H, *, question=None) -> FeedbackThread:
    question = question or f"Main question {n}?"
    turns = tuple(
        ThreadTurn(question if i == 0 else f"Follow-up {n}?", a, QuestionKind.main if i == 0 else QuestionKind.follow_up)
        for i, a in enumerate(answers)
    )
    return FeedbackThread(n, B, question, turns, question_type)


class Clock:
    now = 0.0

    def __call__(self) -> float:
        return self.now


def generator(model, clock=None, tracer=None) -> FeedbackGenerator:
    return FeedbackGenerator(
        model,
        CONTEXT_MANAGER,
        score_max_tokens=4000,
        write_max_tokens=1500,
        score_temperature=0.2,
        clock=clock or Clock(),
        tracer=tracer,
    )


def mark(model, threads, *, seconds=60.0, clock=None, tracer=None):
    gen = generator(model, clock, tracer)
    return gen.mark(uuid.uuid7(), threads, gen.deadline(seconds))


def states(marked) -> dict[FormatPart, PartState]:
    return {m.part: m.state for m in marked.result.marks}


def test_one_typed_thread_is_one_call_and_its_marks():  # AC1
    model = FakeChatModel([reply()])

    [marked] = mark(model, [thread(1, (MAIN_A,))])

    assert len(model.calls) == 1 and marked.main_number == 1 and marked.skipped is False
    assert states(marked) == {
        FormatPart.approach: PartState.present,
        FormatPart.steps: PartState.present,
        FormatPart.validation: PartState.missing,
    }


def test_a_follow_up_answer_carries_a_part():  # EC8
    model = FakeChatModel([reply(validation=True)])

    [marked] = mark(model, [thread(1, (MAIN_A, FOLLOW_A))])

    assert states(marked)[FormatPart.validation] is PartState.present
    assert FOLLOW_A in model.calls[0][0][-1].content


def test_a_blank_thread_makes_no_call():  # AC7, EC7
    model = FakeChatModel([reply()])

    assert mark(model, [thread(1, ("",)), thread(2, ("  ", ""))]) == []
    assert model.calls == []


def test_an_untyped_thread_makes_no_call():  # AC8
    model = FakeChatModel([reply()])

    assert mark(model, [thread(1, (MAIN_A,), question_type=None)]) == []
    assert model.calls == []


def test_no_trace_step_when_no_thread_is_eligible():
    client = FakeClient()
    mark(FakeChatModel(), [thread(1, ("",), question_type=None)], tracer=Tracer(client))

    assert [t for t in client.traces if t.kwargs.get("name") == FEEDBACK_MARK_STEP] == []


def test_one_failing_thread_keeps_the_other_marks():  # AC5, EC14
    model = FakeChatModel([gx.InvalidArgument("bad"), reply()])

    first, second = mark(model, [thread(1, (MAIN_A,)), thread(2, (MAIN_A,))])

    assert first.result is None and first.skipped is False
    assert second.result is not None


def test_a_provider_error_and_an_invalid_reply_twice_give_no_marks_and_no_raise():  # EC5
    broken = '{"parts": []}'
    [provider_error] = mark(FakeChatModel([gx.InvalidArgument("bad")]), [thread(1, (MAIN_A,))])
    [invalid] = mark(FakeChatModel([broken, broken]), [thread(1, (MAIN_A,))])

    assert provider_error.result is None and invalid.result is None
    assert len(invalid.results) == 2


def test_not_enough_budget_makes_no_call_and_leaves_the_deadline_alone():  # AC6, EC6
    model = FakeChatModel([reply()])
    gen = generator(model)
    deadline = gen.deadline(6.0)  # 6 s left, minus the write reserve, is under the marking minimum

    [marked] = gen.mark(uuid.uuid7(), [thread(1, (MAIN_A,))], deadline)

    assert marked.skipped is True and marked.result is None and model.calls == []
    assert deadline.remaining() == 6.0


def test_the_call_budget_keeps_the_write_reserve():
    model = FakeChatModel([reply()])

    mark(model, [thread(1, (MAIN_A,))], seconds=12.0)

    assert model.calls[0][1]["timeout"] <= 12.0 - 5.0


class _ByQuestion(FakeChatModel):
    """Replies by the question in the prompt, and records the thread each call ran on."""

    def __init__(self, replies: dict[str, str], **kwargs):
        super().__init__(**kwargs)
        self._by_question = replies
        self._idents: set[int] = set()
        self._barrier = threading.Barrier(2, timeout=5)

    def _next(self, messages, kwargs):
        self._idents.add(threading.get_ident())
        self._barrier.wait()  # both calls must be inside at the same time: they only pass if two workers run
        user = messages[-1].content
        for question, text in self._by_question.items():
            if question in user:
                return text
        raise AssertionError("no scripted reply for this question")


def test_several_threads_run_on_several_workers_and_each_gets_its_own_marks(monkeypatch):
    monkeypatch.setattr(format_copy, "MARK_MAX_WORKERS", 2)
    model = _ByQuestion({"Question one?": reply(validation=False), "Question two?": reply(steps=False, validation=True)})
    threads = [
        thread(1, (MAIN_A,), question="Question one?"),
        thread(2, (MAIN_A, FOLLOW_A), question="Question two?"),
    ]

    first, second = mark(model, threads)

    assert len(model._idents) == 2
    assert states(first)[FormatPart.steps] is PartState.present
    assert states(second)[FormatPart.steps] is PartState.missing
    assert states(second)[FormatPart.validation] is PartState.present


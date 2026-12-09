"""The pure parts of the LiveKit adapter and the worker entry point (U8b2a Step 7).

The wiring that needs LiveKit's runtime (a real room, the audio stopping, `close_on_disconnect`, the shutdown callback
waiting for a turn) is checked in the maintainer's live run (Step 9).
"""

import asyncio
import uuid
from types import SimpleNamespace
from typing import Any

import pytest
from livekit import rtc
from livekit.agents import StopResponse

from app.modules.interviews.agent.interviews_agent_livekit import (
    InterviewerAgent,
    attach_events,
    other_interviewer_present,
    room_options_for,
    turn_handling_for,
    wait_for_owner,
    wait_until_no_other_interviewer,
    warm_up_resamplers,
)
from app.modules.interviews.agent.interviews_agent_main import missing_settings
from app.modules.interviews.constants.interviews_config import LiveAgentSettings

pytestmark = pytest.mark.anyio

AGENT, STANDARD = (
    rtc.ParticipantKind.PARTICIPANT_KIND_AGENT,
    rtc.ParticipantKind.PARTICIPANT_KIND_STANDARD,
)


def participant(kind):
    return SimpleNamespace(kind=kind)


def duck(fake: object) -> Any:
    """A test double standing in for a LiveKit or call object: the type checker is told to accept it."""
    return fake


def test_room_audio_is_linked_to_the_owner_only_and_chat_input_is_off():  # AC3, EC4
    owner = uuid.uuid4()

    options = room_options_for(owner)

    assert options.participant_identity == str(owner)
    assert options.close_on_disconnect is True
    assert options.text_input is False


def test_another_agent_in_the_room_is_detected_and_candidates_are_not():  # AC10, EC6
    assert (
        other_interviewer_present([participant(STANDARD), participant(AGENT)]) is True
    )
    assert other_interviewer_present([participant(STANDARD)]) is False
    assert other_interviewer_present([]) is False


async def test_a_newcomer_waits_for_the_previous_agent_to_finish_leaving_and_gives_up_if_it_never_does():  # EC6, EC7
    room = [participant(STANDARD), participant(AGENT)]

    async def previous_agent_leaves() -> None:
        await asyncio.sleep(0.05)
        room.pop()

    leaving = asyncio.create_task(previous_agent_leaves())
    assert (
        await wait_until_no_other_interviewer(lambda: room, 1.0, poll_seconds=0.01)
        is True
    )
    await leaving
    room.append(participant(AGENT))
    assert (
        await wait_until_no_other_interviewer(lambda: room, 0.05, poll_seconds=0.01)
        is False
    )
    assert (
        await wait_until_no_other_interviewer(lambda: [participant(STANDARD)], 0.05)
        is True
    )


async def test_an_owner_who_joins_in_time_is_waited_for_and_one_who_does_not_is_not():  # AC10, EC5
    owner = uuid.uuid4()
    asked = []

    async def joins(**kwargs):
        asked.append(kwargs)

    async def never(**kwargs):
        await asyncio.sleep(10)

    assert await wait_for_owner(joins, owner, 1.0) is True
    assert asked == [{"identity": str(owner)}]
    assert await wait_for_owner(never, owner, 0.05) is False


async def test_a_finished_user_turn_goes_to_the_call_and_never_asks_livekit_for_a_reply():
    texts = []
    agent = InterviewerAgent(
        duck(
            SimpleNamespace(
                on_user_text=lambda text, ended_at: texts.append((text, ended_at))
            )
        )
    )

    with pytest.raises(StopResponse):
        await agent.on_user_turn_completed(
            duck(None),
            duck(
                SimpleNamespace(
                    text_content="My answer.", metrics={"stopped_speaking_at": 100.0}
                )
            ),
        )
    with pytest.raises(StopResponse):
        await agent.on_user_turn_completed(
            duck(None), duck(SimpleNamespace(text_content=None, metrics={}))
        )

    assert texts == [
        ("My answer.", 100.0),
        ("", None),
    ]  # LiveKit's speech end goes along; None when it gave none


class _Session:
    def __init__(self):
        self.handlers = {}

    def on(self, name, handler):
        self.handlers[name] = handler


class _Call:
    def __init__(self):
        self.events = []

    def on_user_speaking(self, speaking):
        self.events.append(("speaking", speaking))

    async def on_speech_error(self):
        self.events.append(("speech_error",))

    async def on_disconnect(self):
        self.events.append(("disconnect",))


OWNER = uuid.uuid7()


async def test_session_events_reach_the_call_and_recoverable_errors_do_not():  # EC8
    session, call = _Session(), _Call()
    attach_events(duck(session), duck(_Session()), OWNER, duck(call))

    session.handlers["user_state_changed"](SimpleNamespace(new_state="speaking"))
    session.handlers["user_state_changed"](SimpleNamespace(new_state="listening"))
    session.handlers["error"](SimpleNamespace(error=SimpleNamespace(recoverable=True)))
    session.handlers["error"](SimpleNamespace(error=SimpleNamespace(recoverable=False)))
    session.handlers["close"](SimpleNamespace(reason="participant_disconnected"))
    session.handlers["close"](SimpleNamespace(reason="error"))
    await asyncio.sleep(0.01)

    assert call.events == [
        ("speaking", True),
        ("speaking", False),
        ("speech_error",),
        ("disconnect",),
        ("speech_error",),
    ]


async def test_the_owner_leaving_the_room_reaches_the_call_at_once_and_anyone_else_leaving_does_not():  # EC13
    # LiveKit closes the session about 2 s after the candidate leaves; an answer gathered meanwhile must not be submitted.
    room, call = _Session(), _Call()
    attach_events(duck(_Session()), duck(room), OWNER, duck(call))

    room.handlers["participant_disconnected"](SimpleNamespace(identity="someone-else"))
    room.handlers["participant_disconnected"](SimpleNamespace(identity=str(OWNER)))
    await asyncio.sleep(0.01)

    assert call.events == [("disconnect",)]


def _ai(**values) -> Any:
    names = ("url", "api_key", "api_secret")
    realtime = SimpleNamespace(**{n: values.get(n) for n in names})
    return SimpleNamespace(
        realtime=realtime, speech=SimpleNamespace(api_key=values.get("deepgram"))
    )


def test_missing_settings_are_named_and_a_complete_set_is_not_reported():  # worker start
    assert missing_settings(_ai()) == [
        "LIVEKIT_URL",
        "LIVEKIT_API_KEY",
        "LIVEKIT_API_SECRET",
        "DEEPGRAM_API_KEY",
    ]
    assert (
        missing_settings(_ai(url="wss://x", api_key="k", api_secret="s", deepgram="d"))
        == []
    )
    assert missing_settings(_ai(url="wss://x", api_key="k", api_secret="s")) == [
        "DEEPGRAM_API_KEY"
    ]


def test_noise_cannot_interrupt_the_interviewer_because_speech_needs_words_first():  # live run 2026-12-09
    handling = turn_handling_for(LiveAgentSettings(interruption_min_words=2))

    assert handling.get("interruption", {}).get("min_words") == 2
    # We never ask LiveKit for a reply, so a speculative one stays off.
    assert handling.get("preemptive_generation") == {"enabled": False}


def test_resampler_warm_up_runs_the_native_conversions_and_never_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    warm_up_resamplers()  # the real library: a broken warm-up would stop every worker start

    def broken(*args: Any, **kwargs: Any) -> None:
        raise RuntimeError("native library missing")

    monkeypatch.setattr(rtc, "AudioResampler", broken)
    warm_up_resamplers()  # an unavailable library is logged, not raised

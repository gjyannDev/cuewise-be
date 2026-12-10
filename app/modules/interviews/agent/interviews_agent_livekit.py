"""The LiveKit side of the live interviewer agent (U8b2a): a thin adapter between a LiveKit `AgentSession` and
`InterviewCall`, which holds every rule. This file only translates events and plays lines.

LiveKit generates no reply of its own: `on_user_turn_completed` hands the finished transcript to the call and raises
`StopResponse`, and every line is spoken with `session.say`, so the acknowledgement and the question can have different
interruption settings and a turn we own outlives an interruption or a disconnect.
"""

import asyncio
import logging
import threading
import uuid
from collections.abc import Awaitable, Callable, Coroutine, Iterable
from typing import Any

from livekit import rtc
from livekit.agents import (
    Agent,
    AgentSession,
    CloseEvent,
    ErrorEvent,
    JobContext,
    StopResponse,
    TurnHandlingOptions,
    UserStateChangedEvent,
    llm,
    room_io,
)
from livekit.agents.metrics import STTModelUsage, TTSModelUsage
from livekit.agents.metrics.usage import AgentSessionUsage

from app.core.logging import get_logger

from ..constants.interviews_config import LiveAgentSettings
from .interviews_agent_call import InterviewCall, Played

logger = get_logger("app.live_agent")


def turn_handling_for(agent_settings: LiveAgentSettings) -> TurnHandlingOptions:
    """How the session handles turns. LiveKit's end-of-turn model decides when an answer ends: it waits the longest
    delay when the sentence sounds unfinished and the shortest when it sounds finished (fixed mode, so a test and a
    live run measure the same waits). Interruption needs `interruption_min_words` words from STT, so noise and echo
    can't pause the interviewer. A speculative reply stays off: it would run a turn from an unfinished transcript, and
    we never ask LiveKit for a reply anyway."""
    return {
        "preemptive_generation": {"enabled": False},
        "interruption": {"min_words": agent_settings.interruption_min_words},
        "endpointing": {
            "mode": "fixed",
            "min_delay": agent_settings.end_of_turn_min_delay_seconds,
            "max_delay": agent_settings.end_of_turn_max_delay_seconds,
        },
    }


def warm_up_resamplers() -> None:
    """Run each sample-rate conversion a call uses once, before any call starts. On Windows the first call after a worker
    start crashed inside the native library (`fft4g_cache.h: LSX_FFT_BR == NULL`, 2026-12-09): the call's audio paths
    create their resamplers at the same moment and the library sets up its shared filter cache twice. Doing it here, one
    at a time, makes the cache ready first. Unverified fix: it is a guess from the assertion text, so Step 11 checks that
    the first join after a restart no longer crashes. Never stops the worker."""
    try:
        for rate_in, rate_out in ((48000, 16000), (16000, 48000), (24000, 48000), (48000, 24000)):
            resampler = rtc.AudioResampler(rate_in, rate_out)
            resampler.push(rtc.AudioFrame.create(rate_in, 1, rate_in // 10))
            resampler.flush()
    except Exception:
        logger.warning("live_resampler_warm_up_failed", exc_info=True)


def room_options_for(owner_id: uuid.UUID) -> room_io.RoomOptions:
    """Audio is linked to the interview's owner only: another participant's microphone is never subscribed, so it is
    never transcribed (EC4). Typed chat input is off: the agent only listens. The session closes if the owner leaves."""
    return room_io.RoomOptions(participant_identity=str(owner_id), close_on_disconnect=True, text_input=False)


def other_interviewer_present(participants: Iterable[Any]) -> bool:
    """Another agent already in the room: the newcomer leaves without speaking (EC6). `participants` are the remote
    participants (the agent itself is the local one, so it is never in the list)."""
    return any(p.kind == rtc.ParticipantKind.PARTICIPANT_KIND_AGENT for p in participants)


async def wait_until_no_other_interviewer(
    participants: Callable[[], Iterable[Any]], timeout_seconds: float, poll_seconds: float = 0.5
) -> bool:
    """True once no other interviewer is in the room, False if one is still there after the wait. A candidate who
    leaves and rejoins within seconds meets the previous agent still shutting down (its session close and report upload
    take a few seconds): the newcomer waits for it instead of leaving, or nobody would answer (EC6, EC7)."""

    async def until_alone() -> None:
        while other_interviewer_present(participants()):
            await asyncio.sleep(poll_seconds)

    try:
        await asyncio.wait_for(until_alone(), timeout_seconds)
    except TimeoutError:
        return False
    return True


async def wait_for_owner(
    wait_for_participant: Callable[..., Awaitable[Any]], owner_id: uuid.UUID, timeout_seconds: float
) -> bool:
    """True when the owner joined within the wait (EC5); False when it ran out."""
    try:
        await asyncio.wait_for(wait_for_participant(identity=str(owner_id)), timeout_seconds)
    except TimeoutError:
        return False
    return True


class _UnusedLLM(llm.LLM):
    """The session wants an LLM object; `InterviewerAgent.on_user_turn_completed` stops every reply before it is used."""

    def chat(self, **_: object) -> llm.LLMStream:
        raise NotImplementedError("the interviewer agent never asks LiveKit for a reply")


def unused_llm() -> llm.LLM:
    return _UnusedLLM()


class InterviewerAgent(Agent):
    def __init__(self, call: InterviewCall) -> None:
        super().__init__(instructions="")
        self._call = call

    async def on_user_turn_completed(self, turn_ctx: llm.ChatContext, new_message: llm.ChatMessage) -> None:
        self._call.on_user_text(new_message.text_content or "", new_message.metrics.get("stopped_speaking_at"))
        raise StopResponse()


class SessionSpeaker:
    """`Speaker` over a running `AgentSession`: done when the line was played or interrupted."""

    def __init__(self, session: AgentSession) -> None:
        self._session = session

    async def say(self, text: str, *, interruptible: bool) -> Played:
        handle = await self._session.say(text, allow_interruptions=interruptible)
        # LiveKit stamps the line's assistant message when it plays; an interrupted line may lack the fields.
        message = next((item for item in reversed(handle.chat_items) if isinstance(item, llm.ChatMessage)), None)
        metrics = message.metrics if message else {}
        return Played(metrics.get("started_speaking_at"), metrics.get("tts_node_ttfb"), handle.interrupted)

    async def stop(self) -> bool:
        """Interrupt what is playing now and anything queued behind it (LiveKit's `interrupt`, awaited until the chat
        context is updated). False when nothing plays, or the line allows no interruption (`RuntimeError`)."""
        speech = self._session.current_speech
        if speech is None or speech.done():
            return False
        try:
            await self._session.interrupt()
        except RuntimeError:
            return False
        return True


class TurnDetectorFailures(logging.Handler):
    """Counts LiveKit's end-of-turn model failures for one call. LiveKit exposes them only as warnings on its
    `livekit.agents` logger, so this handler counts those records, apart: a prediction that timed out (the turn
    commits without one) and the cloud detector failing (logged once per stream, falling back to a local model or
    turning detection off). A first timeout logs both, so one count would show it twice. The logger is shared by every
    call in the worker process and jobs run as threads, so only records from the thread that made the handler count.
    It reads the fixed message text, never the arguments, and keeps the counts alone."""

    _TIMEOUT = "eot prediction timed out"
    _FALLBACK = "cloud turn detector failed"

    def __init__(self) -> None:
        super().__init__(level=logging.WARNING)
        self._thread = threading.get_ident()
        self.timeouts = 0
        self.fallbacks = 0

    def emit(self, record: logging.LogRecord) -> None:
        if record.thread != self._thread or not isinstance(record.msg, str):
            return
        if record.msg.startswith(self._TIMEOUT):
            self.timeouts += 1
        elif record.msg.startswith(self._FALLBACK):
            self.fallbacks += 1

    def detach(self) -> None:
        logging.getLogger("livekit.agents").removeHandler(self)


def count_turn_detector_failures() -> TurnDetectorFailures:
    """Start counting for one call, from the call's own thread; call `detach()` on the result when the call ends."""
    counter = TurnDetectorFailures()
    logging.getLogger("livekit.agents").addHandler(counter)
    return counter


def call_usage_fields(usage: AgentSessionUsage, call_seconds: float) -> dict[str, Any]:
    """What the call used, for the cost per minute: counts and vendor/model names, no text. Read after the session
    closed, so every line is counted."""
    stt = [u for u in usage.model_usage if isinstance(u, STTModelUsage)]
    tts = [u for u in usage.model_usage if isinstance(u, TTSModelUsage)]
    return {
        "call_seconds": round(call_seconds, 1),
        "stt_audio_seconds": round(sum(u.audio_duration for u in stt), 1),
        "stt_models": sorted({f"{u.provider}/{u.model}" for u in stt}),
        "tts_characters": sum(u.characters_count for u in tts),
        "tts_audio_seconds": round(sum(u.audio_duration for u in tts), 1),
        "tts_models": sorted({f"{u.provider}/{u.model}" for u in tts}),
    }


class JobRoom:
    """`Room` over the job: leaving ends the job, which closes the session and runs the shutdown callbacks."""

    def __init__(self, ctx: JobContext) -> None:
        self._ctx = ctx

    async def leave(self) -> None:
        self._ctx.shutdown("interview call ended")


def attach_events(
    session: AgentSession, room: rtc.Room, owner_id: uuid.UUID, call: InterviewCall
) -> set[asyncio.Task[None]]:
    """Session and room events to the call. Handlers are sync, so each async reaction runs as a task kept in the
    returned set (a task nobody holds can be collected before it finishes)."""
    tasks: set[asyncio.Task[None]] = set()

    def spawn(coro: Coroutine[Any, Any, None]) -> None:
        task = asyncio.create_task(coro)
        tasks.add(task)
        task.add_done_callback(tasks.discard)

    def on_user_state(ev: UserStateChangedEvent) -> None:
        # Only the start and end of speech: "away" (LiveKit's `user_away_timeout`, 15 s of silence on both sides) and
        # its return to "listening" are not speech ending, and would restart a running hold.
        if "speaking" in (ev.old_state, ev.new_state):
            call.on_user_speaking(ev.new_state == "speaking")

    def on_error(ev: ErrorEvent) -> None:
        # LiveKit retries a failing STT or TTS itself and reports those as recoverable: only the final failure counts.
        if not getattr(ev.error, "recoverable", False):
            spawn(call.on_speech_error())

    def on_close(ev: CloseEvent) -> None:
        spawn(call.on_speech_error() if ev.reason == "error" else call.on_disconnect())

    def on_participant_left(participant: rtc.RemoteParticipant) -> None:
        # The session's close comes about 2 s later: an answer gathered meanwhile would be submitted after the candidate
        # left. Leaving twice is harmless; the call leaves the room once.
        if participant.identity == str(owner_id):
            spawn(call.on_disconnect())

    session.on("user_state_changed", on_user_state)
    session.on("error", on_error)
    session.on("close", on_close)
    room.on("participant_disconnected", on_participant_left)
    return tasks

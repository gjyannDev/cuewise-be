"""Test doubles for the live agent's ports (U8b2a): a speaker, a room, a scripted turn source, and a sleep the test
advances by hand. No audio, no LiveKit, no model."""

import asyncio
from collections.abc import AsyncGenerator

from app.modules.interviews.agent.interviews_agent_call import Played
from app.modules.interviews.services.interviews_live_turn_service import (
    CallOpened,
    RepeatRequested,
    VoiceEvent,
)


class FakeSpeaker:
    """Records every line as (text, interruptible). A line whose text is in `hold` stays "playing" until `release()`.
    `fail` makes every line raise; `fail_on` only the lines with that text. What a line reports back (`Played`) comes
    from `started_at` (wall clock), `tts_ttfb` and `interrupted`, by text. `stop()` ends the line playing now (a held
    one): it reports `interrupted`, the hold is armed again for the next line with that text, `stops` counts the calls,
    and `max_playing` is the most lines ever playing at once (a real session would queue the second behind the first)."""

    def __init__(self) -> None:
        self.lines: list[tuple[str, bool]] = []
        self.fail = False
        self.fail_on: set[str] = set()
        self.started_at: dict[str, float] = {}
        self.tts_ttfb: dict[str, float] = {}
        self.interrupted: set[str] = set()
        self.stops = 0
        self.max_playing = 0
        self._holds: dict[str, asyncio.Event] = {}
        self._playing: list[tuple[str, asyncio.Event]] = []
        self._stopped: list[asyncio.Event] = []

    def hold(self, text: str) -> None:
        self._holds[text] = asyncio.Event()

    def release(self, text: str) -> None:
        self._holds[text].set()

    async def say(self, text: str, *, interruptible: bool) -> Played:
        self.lines.append((text, interruptible))
        if self.fail or text in self.fail_on:
            raise RuntimeError("speech failed")
        stopped = False
        if text in self._holds:
            event = self._holds[text]
            self._playing.append((text, event))
            self.max_playing = max(self.max_playing, len(self._playing))
            try:
                await event.wait()
            finally:
                self._playing.remove((text, event))
            stopped = event in self._stopped
        return Played(self.started_at.get(text), self.tts_ttfb.get(text), text in self.interrupted or stopped)

    async def stop(self) -> bool:
        self.stops += 1
        if not self._playing:
            return False
        text, event = self._playing[0]
        self._stopped.append(event)
        self._holds[text] = asyncio.Event()
        event.set()
        await settle()
        return True

    def texts(self) -> list[str]:
        return [text for text, _ in self.lines]


class FakeRoom:
    def __init__(self) -> None:
        self.left = 0

    async def leave(self) -> None:
        self.left += 1


class FakeTurns:
    """`voice_turn` replays `events` (the acknowledgement first, as the real one does) and records each submit as
    (question id, answer text). `gate`, when set, keeps the turn "running" until the test sets it. A scripted
    `RepeatRequested` carries the call's question, as the real voice turn's does."""

    def __init__(self, *events: VoiceEvent, gate: asyncio.Event | None = None) -> None:
        self.events: list[VoiceEvent] = list(events)
        self.gate = gate
        self.submitted: list[tuple[object, str]] = []
        self.finished = 0

    async def voice_turn(self, call: CallOpened, answer_text: str) -> AsyncGenerator[VoiceEvent]:
        self.submitted.append((call.question_id, answer_text))
        for index, event in enumerate(self.events):
            if index == 1 and self.gate is not None:
                await self.gate.wait()
            yield RepeatRequested(call.question_text) if isinstance(event, RepeatRequested) else event
        self.finished += 1


class FakeSleep:
    """A `sleep` that only returns when the test advances time past its deadline."""

    def __init__(self) -> None:
        self.now = 0.0
        self.calls: list[float] = []  # every duration slept, so a test can see that none was asked for
        self._waiting: list[tuple[float, asyncio.Future[None]]] = []

    async def __call__(self, seconds: float) -> None:
        self.calls.append(seconds)
        future: asyncio.Future[None] = asyncio.get_running_loop().create_future()
        self._waiting.append((self.now + seconds, future))
        await future

    async def advance(self, seconds: float) -> None:
        self.now += seconds
        for deadline, future in list(self._waiting):
            if deadline <= self.now and not future.done():
                future.set_result(None)
        await settle()


async def settle() -> None:
    """Let every ready task run (a few loop turns), so a test sees the effect of the last event."""
    for _ in range(20):
        await asyncio.sleep(0)

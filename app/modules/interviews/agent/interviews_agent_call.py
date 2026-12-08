"""The live interviewer's rules, with no LiveKit in them (U8b2a): what to say on joining, how speech becomes one answer,
what happens while a turn runs, on an outage and on leaving. The LiveKit adapter feeds it text and speaking events and
plays its lines; the voice turn itself is `LiveTurnService`.

Each submitted turn runs in a task this class owns, so a candidate who speaks over the question, or leaves, cannot cancel
a save. Logs hold counts and codes only, never what was said.
"""

import asyncio
import dataclasses
import time
from collections.abc import AsyncGenerator, Awaitable, Callable
from contextlib import aclosing
from enum import StrEnum, auto
from typing import Protocol

from app.core.logging import get_logger

from ..constants.interviews_constants import LIVE_OPENING_LINE, LIVE_OUTAGE_LINE
from ..services.interviews_live_turn_service import (
    Acknowledge,
    CallOpened,
    Outage,
    QuestionMoved,
    SpeakAfterSave,
    VoiceEvent,
)

logger = get_logger("app.live_agent")


class Speaker(Protocol):
    async def say(self, text: str, *, interruptible: bool) -> None:
        """Done when the line has been played or interrupted. Raises when speech is not working."""
        ...


class Room(Protocol):
    async def leave(self) -> None: ...


class TurnSource(Protocol):
    def voice_turn(self, call: CallOpened, answer_text: str) -> AsyncGenerator[VoiceEvent]: ...


Sleep = Callable[[float], Awaitable[None]]
Clock = Callable[[], float]


class _State(StrEnum):
    opening = auto()  # the fixed opening line is playing: speech now is a greeting, not an answer
    listening = auto()  # the question is playing or the candidate is answering: speech is gathered
    turn_running = auto()  # an answer was submitted: speech is discarded until the turn ends
    completed = auto()  # the interview is complete: speech is ignored
    closed = auto()  # the candidate left or the call failed


class InterviewCall:
    def __init__(
        self,
        *,
        turns: TurnSource,
        speaker: Speaker,
        room: Room,
        answer_silence_seconds: float,
        turn_drain_seconds: float,
        early_speech_seconds: float,
        sleep: Sleep = asyncio.sleep,
        clock: Clock = time.monotonic,
    ) -> None:
        self._turns = turns
        self._speaker = speaker
        self._room = room
        self._silence = answer_silence_seconds
        self._drain = turn_drain_seconds
        self._early = early_speech_seconds
        self._sleep = sleep
        self._clock = clock
        self._state = _State.opening
        self._call: CallOpened | None = None
        self._buffer: list[str] = []
        self._timer: asyncio.Task[None] | None = None
        self._turn: asyncio.Task[None] | None = None
        self._discarded = 0
        self._failed = False
        self._left = False
        # Counts the question lines started. Speech remembers the count it began in: a transcript from an earlier one
        # (a "hello?" before the candidate heard anything) is not an answer to the question now playing.
        self._question_epoch = 0
        self._utterance_epoch: int | None = None
        # When the last question line started, and when the current speech began. Speech that began within
        # `early_speech_seconds` of the line starting is not an answer: the candidate has not heard the question yet
        # (what they say is a reaction to the opening line, and the audio reaches them a moment after we finish
        # playing it). With no sign of when speech began, the time its text arrived stands in.
        self._question_started_at = float("-inf")
        self._utterance_at: float | None = None

    async def start(self, call: CallOpened) -> None:
        """The opening line, then the question as saved. Both can be spoken over; only speech over the question counts."""
        self._call = call
        await self._speak(LIVE_OPENING_LINE, interruptible=True)
        if self._state == _State.opening:
            self._state = _State.listening
        self._question_started()
        await self._speak(call.question_text, interruptible=True)

    def on_user_text(self, text: str) -> None:
        """A final transcript of the candidate's speech. Speech that began before the current question started playing
        is not an answer to it, so it is dropped like speech over the opening line."""
        began, self._utterance_epoch = self._utterance_epoch, None
        began_at, self._utterance_at = self._utterance_at, None
        if began_at is None:  # no speaking event came first (the voice detector missed it)
            began_at = self._clock()
        too_early = (began is not None and began < self._question_epoch) or (
            began_at - self._question_started_at < self._early
        )
        if self._state != _State.listening or too_early:
            self._discarded += 1
            return
        text = text.strip()
        if text:
            self._buffer.append(text)
            self._restart_timer()

    def on_user_speaking(self, speaking: bool) -> None:
        """While the candidate is speaking the silence timer waits, so a long answer is never cut mid-sentence."""
        if speaking:
            self._utterance_epoch = self._question_epoch
            self._utterance_at = self._clock()
        if self._state != _State.listening:
            return
        if speaking:
            self._cancel_timer()
        elif self._buffer:
            self._restart_timer()

    async def on_disconnect(self) -> None:
        """The candidate left: gathered speech is dropped; a turn already submitted is given `turn_drain_seconds`."""
        self._state = _State.closed
        self._buffer.clear()
        self._cancel_timer()
        turn = self._turn
        if turn is not None and not turn.done():
            waiter = asyncio.create_task(self._sleep(self._drain))
            await asyncio.wait({turn, waiter}, return_when=asyncio.FIRST_COMPLETED)
            waiter.cancel()
            if not turn.done():
                logger.warning("live_turn_abandoned", drain_seconds=self._drain)
        await self._leave()

    async def on_speech_error(self) -> None:
        """Speech (STT or TTS) stopped working."""
        logger.error("live_speech_error")
        await self._outage()

    def _question_started(self) -> None:
        self._question_epoch += 1
        self._question_started_at = self._clock()

    def _restart_timer(self) -> None:
        self._cancel_timer()
        self._timer = asyncio.create_task(self._after_silence())

    def _cancel_timer(self) -> None:
        if self._timer is not None and self._timer is not asyncio.current_task():
            self._timer.cancel()
        self._timer = None

    async def _after_silence(self) -> None:
        await self._sleep(self._silence)
        self._timer = None
        if self._state != _State.listening or not self._buffer:
            return
        text, self._buffer = " ".join(self._buffer), []
        self._state = _State.turn_running
        logger.info("live_turn_submitted", chars=len(text))
        assert self._call is not None
        self._turn = asyncio.create_task(self._run_turn(self._call, text))

    async def _run_turn(self, call: CallOpened, text: str) -> None:
        acknowledgement: asyncio.Task[bool] | None = None
        closing: VoiceEvent | None = None
        try:
            async with aclosing(self._turns.voice_turn(call, text)) as events:
                async for event in events:
                    if isinstance(event, Acknowledge):
                        acknowledgement = asyncio.create_task(self._speak(event.text, interruptible=False))
                    else:
                        closing = event
            if acknowledgement is not None:
                await acknowledgement
            await self._after_turn(call, closing)
        except Exception:
            logger.exception("live_turn_crashed")
            await self._outage()
        finally:
            logger.info("live_turn_done", outcome=type(closing).__name__, discarded=self._discarded)
            self._discarded = 0

    async def _after_turn(self, call: CallOpened, closing: VoiceEvent | None) -> None:
        if self._state == _State.closed:
            return
        match closing:
            case SpeakAfterSave(text=text, completed=completed, question_id=question_id) | QuestionMoved(
                text=text, completed=completed, question_id=question_id
            ):
                if question_id is not None:
                    self._call = dataclasses.replace(call, question_id=question_id, question_text=text)
                # Set before speaking: speech over the question is the start of the next answer.
                self._state = _State.completed if completed else _State.listening
                self._question_started()
                if text:
                    await self._speak(text, interruptible=True)
            case Outage(code=code):
                logger.error("live_turn_outage", code=code)
                await self._outage()
            case _:
                await self._outage()

    async def _speak(self, text: str, *, interruptible: bool) -> bool:
        if self._state == _State.closed:
            return False
        try:
            await self._speaker.say(text, interruptible=interruptible)
        except Exception:
            logger.exception("live_speech_failed")
            await self._outage()
            return False
        return True

    async def _outage(self) -> None:
        """Say the fixed line if speech still works, then leave. Once only; the interview stays on its question."""
        if self._failed:
            return
        self._failed = True
        gone = self._state == _State.closed
        self._state = _State.closed
        self._buffer.clear()
        self._cancel_timer()
        if not gone:
            try:
                await self._speaker.say(LIVE_OUTAGE_LINE, interruptible=False)
            except Exception:  # noqa: BLE001 best effort: the call is ending anyway
                logger.warning("live_outage_line_not_spoken")
        await self._leave()

    async def _leave(self) -> None:
        """End the job, once. An agent left in the room after its session closed would look like "another interviewer"
        to the next join and make it leave in silence (EC6, EC7)."""
        if self._left:
            return
        self._left = True
        await self._room.leave()

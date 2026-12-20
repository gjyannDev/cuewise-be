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
from typing import NamedTuple, Protocol

from app.core.logging import get_logger

from ..constants.interviews_constants import (
    LIVE_OPENING_LINE,
    LIVE_OUTAGE_LINE,
    LIVE_REPEAT_LEAD_IN,
)
from ..services.interviews_live_turn_service import (
    Acknowledge,
    CallOpened,
    Outage,
    QuestionMoved,
    RepeatRequested,
    SpeakAfterSave,
    TurnStages,
    VoiceEvent,
)
from ..utils.interviews_utils import split_wait_phrase

logger = get_logger("app.live_agent")


class Played(NamedTuple):
    """How a spoken line went, as far as LiveKit reported it: when its first audio played (wall clock, seconds), how long
    the voice took to produce that audio (seconds), and whether the candidate cut it short. Numbers only."""

    started_at: float | None = None
    tts_ttfb: float | None = None
    interrupted: bool = False


class Speaker(Protocol):
    async def say(self, text: str, *, interruptible: bool) -> Played:
        """Done when the line has been played or interrupted. Raises when speech is not working."""
        ...

    async def stop(self) -> bool:
        """Stop the line playing now and any queued behind it. True when a line was stopped, False when nothing was
        playing or the line cannot be interrupted."""
        ...


class Room(Protocol):
    async def leave(self) -> None: ...


class TurnSource(Protocol):
    def voice_turn(
        self, call: CallOpened, answer_text: str
    ) -> AsyncGenerator[VoiceEvent]: ...


Sleep = Callable[[float], Awaitable[None]]
Clock = Callable[[], float]


@dataclasses.dataclass(frozen=True)
class _Timing:
    """Wall-clock stamps of one submitted answer, from the candidate's side, for the timing record."""

    speech_ended_at: (
        float | None
    )  # the candidate stopped speaking (LiveKit's stamp; None when it gave none)
    transcript_at: float | None  # its transcript reached the call
    submitted_at: float  # the gathering silence ended and the turn started


def _ms(start: float | None, end: float | None) -> int | None:
    """Milliseconds from `start` to `end` (seconds); None when either is unknown."""
    return None if start is None or end is None else round((end - start) * 1000)


class _State(StrEnum):
    opening = (
        auto()
    )  # the fixed opening line is playing: speech now is a greeting, not an answer
    listening = (
        auto()
    )  # the question is playing or the candidate is answering: speech is gathered
    turn_running = (
        auto()
    )  # an answer was submitted: speech is discarded until the turn ends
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
        wait_hold_seconds: float,
        longest_wait_seconds: float,
        sleep: Sleep = asyncio.sleep,
        clock: Clock = time.monotonic,
        wall: Clock = time.time,
    ) -> None:
        self._turns = turns
        self._speaker = speaker
        self._room = room
        self._silence = answer_silence_seconds
        self._drain = turn_drain_seconds
        self._early = early_speech_seconds
        # After a wait phrase ("let me think") the answer is submitted after this much silence, not `_silence`.
        self._hold = wait_hold_seconds
        # Safety net, only with `answer_silence_seconds` above 0 (at 0 gathered text is submitted as it arrives, so
        # this never applies): speech that stopped with text gathered and no hold running waits LiveKit's longest
        # end-of-turn wait instead of the silence, so a continuation whose transcript LiveKit has not delivered yet is
        # not cut off. The cost: a cough with no transcript also waits that long.
        self._longest_wait = longest_wait_seconds
        self._holding = False
        # The current question line (the question, a repeat's lead-in) was cut short: a repeat request said over it
        # restarts it even when LiveKit's barge-in, not `stop()`, ended it.
        self._line_cut_short = False
        self._sleep = sleep
        self._clock = clock
        # Wall clock, for the timing record only: LiveKit stamps its speech times with `time.time`, so the record can't
        # mix them with the monotonic `clock` the early-speech rule uses.
        self._wall = wall
        self._state = _State.opening
        self._call: CallOpened | None = None
        self._buffer: list[str] = []
        self._timer: asyncio.Task[None] | None = None
        self._turn: asyncio.Task[None] | None = None
        self._leaving: asyncio.Task[None] | None = None
        self._discarded = 0
        # Over the whole call, for the usage line: counts only.
        self._discarded_total = 0
        self._wait_phrases = 0
        self._repeat_restarts = 0
        self._questions_spoken = 0
        self._questions_interrupted = 0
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
        # The last gathered piece: when the candidate stopped speaking (LiveKit's stamp, if any) and when its transcript
        # reached the call. Both are wall clock and only feed the timing record.
        self._speech_ended_at: float | None = None
        self._transcript_at: float | None = None

    async def start(self, call: CallOpened) -> None:
        """The opening line, then the question as saved. Both can be spoken over; only speech over the question counts."""
        self._call = call
        await self._speak(LIVE_OPENING_LINE, interruptible=True)
        if self._state == _State.opening:
            self._state = _State.listening
        self._question_started()
        await self._speak(call.question_text, interruptible=True, question=True)

    def on_user_text(self, text: str, speech_ended_at: float | None = None) -> None:
        """A final transcript of the candidate's speech (`speech_ended_at`: when it ended, wall clock, when LiveKit says).
        Speech that began before the current question started playing is not an answer to it, so it is dropped like
        speech over the opening line."""
        began, self._utterance_epoch = self._utterance_epoch, None
        began_at, self._utterance_at = self._utterance_at, None
        if (
            began_at is None
        ):  # no speaking event came first (the voice detector missed it)
            began_at = self._clock()
        too_early = (began is not None and began < self._question_epoch) or (
            began_at - self._question_started_at < self._early
        )
        if self._state != _State.listening or too_early:
            self._discarded += 1
            self._discarded_total += 1
            return
        text = text.strip()
        if not text:
            return
        kept, waits = split_wait_phrase(text)
        kept = kept.strip()
        if waits:
            self._wait_phrases += 1
        if kept:
            self._buffer.append(kept)
            self._speech_ended_at, self._transcript_at = speech_ended_at, self._wall()
        if not waits:
            self._holding = False
            self._restart_timer(self._silence)
        elif self._buffer:
            self._holding = True
            self._restart_timer(self._hold)
        # A phrase with nothing gathered (said first, or over the question) submits nothing and holds nothing.

    def on_user_speaking(self, speaking: bool) -> None:
        """While the candidate is speaking the timer waits, so a long answer is never cut mid-sentence. When speech stops
        with text gathered, the hold starts again, or without a hold the longest end-of-turn wait applies: its
        transcript may still be on its way."""
        if speaking:
            self._utterance_epoch = self._question_epoch
            self._utterance_at = self._clock()
        if self._state != _State.listening:
            return
        if speaking:
            self._cancel_timer()
        elif self._buffer:
            self._restart_timer(self._hold if self._holding else self._longest_wait)

    def counts(self) -> dict[str, int]:
        """Numbers for the call's usage line, never what was said: wait phrases heard, question lines a repeat request
        restarted (stopped by it, or cut short by the request itself), and speech discarded (over the question's first
        moments, or while a turn ran), question lines spoken, and the ones the candidate cut short (a line a repeat
        restarted is in both this and `repeat_restarts`)."""
        return {
            "wait_phrases": self._wait_phrases,
            "repeat_restarts": self._repeat_restarts,
            "discarded_speech": self._discarded_total,
            "questions_spoken": self._questions_spoken,
            "questions_interrupted": self._questions_interrupted,
        }

    async def on_disconnect(self) -> None:
        """The candidate left: gathered speech is dropped; a turn already submitted is given `turn_drain_seconds`."""
        self._state = _State.closed
        self._buffer.clear()
        self._cancel_timer()
        await self._wait_for_turn()
        await self._leave()

    async def _wait_for_turn(self) -> None:
        """A turn already submitted is given `turn_drain_seconds` to finish saving before the agent leaves."""
        turn = self._turn
        if turn is None or turn.done():
            return
        waiter = asyncio.ensure_future(self._sleep(self._drain))
        await asyncio.wait({turn, waiter}, return_when=asyncio.FIRST_COMPLETED)
        waiter.cancel()
        if not turn.done():
            logger.warning("live_turn_abandoned", drain_seconds=self._drain)

    async def on_speech_error(self) -> None:
        """Speech (STT or TTS) stopped working."""
        logger.error("live_speech_error")
        await self._outage()

    def _question_started(self) -> None:
        self._question_epoch += 1
        self._question_started_at = self._clock()
        self._line_cut_short = False

    def _restart_timer(self, seconds: float) -> None:
        self._cancel_timer()
        self._timer = asyncio.create_task(self._submit_after(seconds))

    def _cancel_timer(self) -> None:
        if self._timer is not None and self._timer is not asyncio.current_task():
            self._timer.cancel()
        self._timer = None

    async def _submit_after(self, seconds: float) -> None:
        if seconds > 0:
            await self._sleep(seconds)
        self._timer = None
        if self._state != _State.listening or not self._buffer:
            return
        self._holding = False
        text, self._buffer = " ".join(self._buffer), []
        self._state = _State.turn_running
        logger.info("live_turn_submitted", chars=len(text))
        assert self._call is not None
        timing = _Timing(self._speech_ended_at, self._transcript_at, self._wall())
        self._speech_ended_at = self._transcript_at = None
        self._turn = asyncio.create_task(self._run_turn(self._call, text, timing))

    async def _run_turn(self, call: CallOpened, text: str, timing: _Timing) -> None:
        acknowledgement: asyncio.Task[Played | None] | None = None
        closing: VoiceEvent | None = None
        acknowledged: Played | None = None
        question: Played | None = None
        try:
            async with aclosing(self._turns.voice_turn(call, text)) as events:
                async for event in events:
                    if isinstance(event, Acknowledge):
                        acknowledgement = asyncio.create_task(
                            self._speak(event.text, interruptible=False)
                        )
                    else:
                        closing = event
            if acknowledgement is not None:
                acknowledged = await acknowledgement
            question = await self._after_turn(call, closing)
        except Exception:
            logger.exception("live_turn_crashed")
            await self._outage()
        finally:
            logger.info(
                "live_turn_done",
                outcome=type(closing).__name__,
                discarded=self._discarded,
            )
            self._log_timing(
                timing,
                closing,
                acknowledged,
                question,
                asked=acknowledgement is not None,
            )
            self._discarded = 0

    def _log_timing(
        self,
        t: _Timing,
        closing: VoiceEvent | None,
        acknowledged: Played | None,
        question: Played | None,
        *,
        asked: bool,
    ) -> None:
        """One line per submitted turn: numbers (ms), flags and codes, never what was said. `question` is the first line
        spoken after the turn (the lead-in for a repeat; the tip for a drill answer); `acknowledged` the acknowledgement;
        `asked` whether the turn asked for one (a drill reply that only asks to retry or move on does not)."""
        repeat = isinstance(closing, RepeatRequested)
        drill_choice = (
            not repeat
            and not asked
            and isinstance(closing, SpeakAfterSave | QuestionMoved)
        )
        stages = getattr(closing, "stages", None) or TurnStages()
        ack_at = acknowledged.started_at if acknowledged else None
        question_at = question.started_at if question else None
        logger.info(
            "live_turn_timing",
            kind="repeat" if repeat else "drill_choice" if drill_choice else "answer",
            outcome=type(closing).__name__,
            interrupted=self._discarded > 0 or bool(question and question.interrupted),
            completed=bool(getattr(closing, "completed", False)),
            outage=isinstance(closing, Outage) or self._failed,
            ack_missing=not repeat and not drill_choice and ack_at is None,
            speech_end_to_stt_ms=_ms(t.speech_ended_at, t.transcript_at),
            stt_to_submit_ms=_ms(t.transcript_at, t.submitted_at),
            submit_to_ack_audio_ms=_ms(t.submitted_at, ack_at),
            submit_to_question_audio_ms=_ms(t.submitted_at, question_at),
            speech_end_to_ack_audio_ms=_ms(t.speech_ended_at, ack_at),
            speech_end_to_question_audio_ms=_ms(t.speech_ended_at, question_at),
            prepare_ms=stages.prepare_ms,
            decide_ms=stages.decide_ms,
            write_ms=stages.write_ms,
            save_ms=stages.save_ms,
            mark_ms=stages.mark_ms,
            next_ms=stages.next_ms,
            ack_tts_ttfb_ms=_ms(0, acknowledged.tts_ttfb if acknowledged else None),
            question_tts_ttfb_ms=_ms(0, question.tts_ttfb if question else None),
        )

    async def _after_turn(
        self, call: CallOpened, closing: VoiceEvent | None
    ) -> Played | None:
        """Speak what the turn ended with. Returns how its first line went (the question; for a repeat, the lead-in)."""
        if self._state == _State.closed:
            return None
        played: Played | None = None
        match closing:
            case (
                SpeakAfterSave(
                    text=text,
                    completed=completed,
                    question_id=question_id,
                    question_text=question_text,
                )
                | QuestionMoved(
                    text=text,
                    completed=completed,
                    question_id=question_id,
                    question_text=question_text,
                )
            ):
                if question_id is not None:
                    # The question alone (what a repeat speaks), not the reaction `text` may start with.
                    self._call = dataclasses.replace(
                        call,
                        question_id=question_id,
                        question_text=question_text or text,
                    )
                # Set before speaking: speech over the question is the start of the next answer.
                self._state = _State.completed if completed else _State.listening
                self._question_started()
                if text:
                    played = await self._speak(
                        text, interruptible=True, question=not completed
                    )
                if completed:
                    # Played to the end, or cut short by the candidate: the interview is over either way. The client
                    # sees the agent leave and opens the feedback page.
                    await self._leave()
            case RepeatRequested(question_text=question_text):
                # A new question line for the rules: the early-speech window and answer gathering start again from it.
                # The line this repeat replaces counts as restarted when it is stopped here or was already cut short
                # (the request itself barges in, so LiveKit has usually stopped it before this runs).
                cut_short = self._line_cut_short
                self._state = _State.listening
                self._question_started()
                line = self._question_epoch
                # A repeat never queues behind a copy of the question that is still playing: stop it, then speak once.
                if await self._stop_line() or cut_short:
                    self._repeat_restarts += 1
                played = await self._speak(LIVE_REPEAT_LEAD_IN, interruptible=True)
                # A newer question line (a second repeat said over "Sure.") speaks the question itself; this one must
                # not add a second copy. A lead-in the candidate cut short still gets its question.
                if played is not None and line == self._question_epoch:
                    await self._speak(question_text, interruptible=True, question=True)
            case Outage(code=code):
                logger.error("live_turn_outage", code=code)
                await self._outage()
            case _:
                await self._outage()
        return played

    async def _speak(
        self, text: str, *, interruptible: bool, question: bool = False
    ) -> Played | None:
        """None when the call is over or the line could not be spoken (that is the outage path). A `question` line is
        counted once, after it returns: as interrupted when the candidate cut it short, unless the call ended (LiveKit
        also interrupts the speech it is closing, and that is a leave, not a barge-in)."""
        if self._state == _State.closed:
            return None
        line = self._question_epoch
        try:
            played = await self._speaker.say(text, interruptible=interruptible)
        except Exception:
            logger.exception("live_speech_failed")
            await self._outage()
            return None
        if question:
            self._questions_spoken += 1
            self._questions_interrupted += (
                played.interrupted and self._state != _State.closed
            )
        if played.interrupted and line == self._question_epoch:
            self._line_cut_short = True
        return played

    async def _stop_line(self) -> bool:
        """Best effort: a line that can't be stopped is not a reason to end the call; the repeat is spoken anyway."""
        try:
            return await self._speaker.stop()
        except Exception:
            logger.warning("live_stop_failed", exc_info=True)
            return False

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
        turn = self._turn
        if turn is None or turn.done() or turn is asyncio.current_task():
            await self._leave()  # nothing is saving, or this is the turn's own outage: the turn is what is ending
        else:
            # A turn is still saving (its acknowledgement failed, or speech stopped meanwhile). Leaving now would lose
            # the save. This may run inside a task the turn waits on, so wait in a task of its own.
            self._leaving = asyncio.create_task(self._leave_after_turn())

    async def _leave_after_turn(self) -> None:
        await self._wait_for_turn()
        await self._leave()

    async def _leave(self) -> None:
        """End the job, once. An agent left in the room after its session closed would look like "another interviewer"
        to the next join and make it leave in silence (EC6, EC7)."""
        if self._left:
            return
        self._left = True
        await self._room.leave()

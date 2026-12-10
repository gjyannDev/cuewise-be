"""Opt-in dev tool (not a test): a scripted candidate for the U8c1 Step 7 live run, parts (a) and (c).

It logs in, starts an interview through the real API, asks for the real live token (which dispatches the agent), joins
the room and plays pre-made speech into it as the microphone. It listens to the agent's audio to see when the agent
speaks. It prints only counts and seconds, never what was said. Part (b) plays 10 finished sentences and reports the
p50/p90 of the delay. Clean synthetic speech has no hesitation and no room noise, so (b) is a best case.

Needs the API and the worker running, DEEPGRAM_API_KEY in .env, and a test user. Run it as a module from the repo root
(a plain `python tests/live/live_caller.py` can't find the `app` package). In PowerShell:

    $env:CALLER_EMAIL = "..."; $env:CALLER_PASSWORD = "..."
    uv run python -m tests.live.live_caller a
    uv run python -m tests.live.live_caller b
    uv run python -m tests.live.live_caller c

`a` plays 10 answers (5 mid-sentence pauses, 5 wait phrases) and the two single observations EC1 and EC2.
`b` plays 10 finished sentences, one answer per turn, `--call-size` answers per interview.
`c` idles 30 s, asks for a repeat, then asks twice in quick succession. The cause of a slow first repeat is in the
worker console: the script prints the wall-clock time to look at. Each run costs real Deepgram minutes and LLM calls.

The measured times are good to about +-0.3 s (a 200 ms audio queue plus the network).

Known limit (2026-12-09): part `a` reported 9 of 10 answers cut early while the same test by hand with a real voice
held. The agent ends a turn about 0.4 s after speech stops when the transcript looks finished; the synthetic clips seem
to look finished (a full stop after a half sentence, and the 0.3 s gap between clips equals the minimum delay). Do not
use part `a`'s pass/fail as evidence. Part `c` (repeat timing and the double repeat) gave sensible numbers.
"""

import argparse
import asyncio
import math
import os
import struct
import sys
import time
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from typing import Self

import httpx
from livekit import rtc

from app.ai.ai_config import ai_settings
from app.ai.speech.tts.tts_deepgram import DeepgramSynthesizer

API_PREFIX = "/api/v1"
FRAME_MS = 10
QUEUE_MS = 200  # audio queued ahead: the lag between "sent" and "heard" is at most this
LOUD = 400  # int16 peak that counts as the agent speaking (silence frames are 0)
SPEECH_GAP = 0.6  # a quiet this long ends one stretch of agent speech
BETWEEN_CLIPS = 0.3  # seconds of silence between two clips of one answer
RESPONSE_TIMEOUT = 30.0  # how long to wait for the agent to answer after the last words
OPENING_TIMEOUT = 60.0
REPEAT_REQUEST = "Can you repeat that?"
IDLE_SECONDS = 30.0
SECOND_REPEAT_AFTER = 3.0  # seconds after the agent starts replying to the first repeat
SETTLE_SECONDS = 6.0  # agent quiet this long = its reply (reaction and next question) is over
CALL_SIZE = 6  # answers per interview in part (a)

Item = str | float  # text to say, or seconds of silence


@dataclass(frozen=True)
class Scenario:
    name: str
    items: tuple[Item, ...]
    keep_listening: bool  # True: the agent must stay silent until the items are done (a "must not be early" case)


def _pause(name: str, first: str, seconds: float, rest: str) -> Scenario:
    return Scenario(f"pause {seconds:g} s: {name}", (first, seconds, rest), True)


def _phrase(name: str, sentence: str, phrase: str, seconds: float, rest: str | None) -> Scenario:
    items: tuple[Item, ...] = (sentence, phrase, seconds, *([rest] if rest else []))
    return Scenario(f"wait phrase, {seconds:g} s, {'adds more' if rest else 'stops'}: {name}", items, True)


SCENARIOS_A: tuple[Scenario, ...] = (
    _pause("logs", "I would start by looking at the error logs and", 3.0, "then check the most recent deployment."),
    _pause("cache", "The main trade-off is speed because", 3.5, "caching adds complexity but cuts latency."),
    _pause("teammate", "When a teammate disagreed with me I first tried to understand", 4.0, "their reasoning before replying."),
    _pause("queue", "To scale this service I would add a queue so that", 4.5, "spikes in traffic do not overload the database."),
    _pause("baseline", "I would measure the baseline first and then", 5.0, "change one thing at a time."),
    _phrase("index", "I would add an index on the lookup column.", "Let me think.", 3.0, "I would also check the query plan afterwards."),
    _phrase("timeout", "The failure came from a missing timeout on the client.", "Hold on.", 4.0, "We fixed it by adding a retry with backoff."),
    _phrase("split", "I would split the monolith into two services.", "Give me a moment.", 5.0, "The first would own billing."),
    _phrase("test", "I would write a failing test before touching the code.", "Let me think.", 3.5, None),
    _phrase("queue2", "We chose a queue to decouple the two steps.", "Give me a second.", 4.5, None),
    # Single observations: the answer is expected to end (accepted limitation EC1, the 6 s wait EC2).
    Scenario("EC1 3 s pause after a finished sentence", ("The cache keeps the hot rows in memory.", 3.0), False),
    Scenario("EC2 9 s pause mid-sentence", ("I would handle that with a retry and", 9.0, "a circuit breaker."), False),
)


SCENARIOS_B: tuple[Scenario, ...] = tuple(
    Scenario(f"answer {i}", (sentence,), False)
    for i, sentence in enumerate(
        (
            "I would start by reproducing the problem locally so that I can see exactly where the request fails.",
            "In my last job I moved a slow report query to a background worker, and the page load time dropped by half.",
            "When two teammates disagreed about the design, I wrote down both options and we picked the one that was easier to test.",
            "I usually add structured logging first, because without it every later investigation turns into guessing.",
            "The biggest risk was the migration, so we ran it on a copy of production data before the real release.",
            "I would use a queue between the two services, which lets each one fail and recover without losing messages.",
            "I review code by reading the tests first, since they tell me what the author thought the change should do.",
            "To keep the API stable I version it in the path and I only add fields, never rename or remove them.",
            "We cut the build time by caching the dependencies and by running the slowest test files in parallel.",
            "If a deadline is at risk, I tell the team early, agree on what can be dropped, and keep the core feature safe.",
        )
    )
)


def nearest_rank(values: list[float], percent: int) -> float:
    ordered = sorted(values)
    return ordered[max(math.ceil(percent / 100 * len(ordered)) - 1, 0)]


@dataclass(frozen=True)
class Clip:
    rate: int
    pcm: bytes  # 16-bit mono


def read_wav(data: bytes) -> Clip:
    """The PCM of an Aura `linear16` WAV. Parsed by hand: a streamed WAV may carry a wrong data length, which the
    stdlib `wave` module would trust."""
    if data[:4] != b"RIFF" or data[8:12] != b"WAVE":
        raise ValueError("The speech response is not a WAV file")
    channels, rate = struct.unpack_from("<HI", data, 22)
    (bits,) = struct.unpack_from("<H", data, 34)
    if channels != 1 or bits != 16:
        raise ValueError(f"Expected 16-bit mono speech, got {channels} channel(s) at {bits} bits")
    start = data.find(b"data")
    if start < 0:
        raise ValueError("The speech WAV has no data chunk")
    pcm = data[start + 8 :]
    return Clip(rate, pcm[: len(pcm) // 2 * 2])


class AgentAudio:
    """What the agent's audio track did: when it was loud and for how long. Pure, so it is tested without a room."""

    def __init__(self, clock: Callable[[], float] = time.monotonic) -> None:
        self._clock = clock
        self._loud: list[tuple[float, float]] = []  # (arrival time, seconds of audio) of each loud frame

    def hear(self, peak: int, seconds: float) -> None:
        if peak >= LOUD:
            self._loud.append((self._clock(), seconds))

    def first_loud_after(self, moment: float) -> float | None:
        return next((at for at, _ in self._loud if at > moment), None)

    def quiet_for(self) -> float:
        return math.inf if not self._loud else self._clock() - self._loud[-1][0]

    def spoken_since(self, moment: float) -> float:
        return sum(seconds for at, seconds in self._loud if at >= moment)

    def has_spoken(self) -> bool:
        return bool(self._loud)


class Mic:
    """A microphone that never goes silent on the wire: waiting is done by feeding silence, like a real mic."""

    def __init__(self, rate: int) -> None:
        self._rate = rate
        self._samples = rate * FRAME_MS // 1000
        self._silent = bytes(self._samples * 2)
        self.source = rtc.AudioSource(rate, 1, queue_size_ms=QUEUE_MS)

    async def _push(self, pcm: bytes) -> None:
        size = len(self._silent)
        for i in range(0, len(pcm), size):
            chunk = pcm[i : i + size].ljust(size, b"\0")
            await self.source.capture_frame(rtc.AudioFrame(chunk, self._rate, 1, self._samples))

    async def say(self, clip: Clip) -> None:
        await self._push(clip.pcm)
        await self.source.wait_for_playout()

    async def wait_until(self, done: Callable[[], bool], timeout: float) -> bool:
        """Feed silence until `done()` or `timeout` seconds; True when `done()` came first."""
        end = time.monotonic() + timeout
        while not done():
            if time.monotonic() >= end:
                return False
            await self._push(self._silent)
        return True


@dataclass(frozen=True)
class Result:
    scenario: Scenario
    early: bool
    delay: float | None  # seconds from the last words to the agent's first sound; None = it never answered

    def line(self) -> str:
        if self.delay is None:
            answer = f"no answer within {RESPONSE_TIMEOUT:g} s"
        else:
            answer = f"agent spoke {self.delay:.1f} s after your last words"
        if not self.scenario.keep_listening:
            verdict = "observed"
        else:
            verdict = "FAIL, cut early" if self.early else "ok"
        return f"  [{verdict}] {self.scenario.name}: {answer}"


async def run_scenario(mic: Mic, agent: AgentAudio, clips: dict[str, Clip], scenario: Scenario, settle: float) -> Result:
    await mic.wait_until(lambda: agent.quiet_for() >= settle, OPENING_TIMEOUT)
    start = time.monotonic()
    last_words = start
    clips_played = 0
    for item in scenario.items:
        if agent.first_loud_after(start) is not None:
            break
        if isinstance(item, str):
            if clips_played:
                await mic.wait_until(lambda: False, BETWEEN_CLIPS)
            await mic.say(clips[item])
            last_words = time.monotonic()
            clips_played += 1
        else:
            await mic.wait_until(lambda: agent.first_loud_after(start) is not None, item)
    finished = time.monotonic()
    await mic.wait_until(lambda: agent.first_loud_after(start) is not None, RESPONSE_TIMEOUT)
    heard = agent.first_loud_after(start)
    return Result(scenario, heard is not None and heard <= finished, None if heard is None else heard - last_words)


def texts_of(scenarios: tuple[Scenario, ...]) -> set[str]:
    return {item for s in scenarios for item in s.items if isinstance(item, str)}


async def build_clips(texts: set[str]) -> dict[str, Clip]:
    speech = ai_settings.speech
    if speech.api_key is None:
        raise SystemExit("DEEPGRAM_API_KEY is empty: the clips can't be made")
    synthesizer = DeepgramSynthesizer(
        api_key=speech.api_key.get_secret_value(),
        model=speech.tts.model,
        encoding="linear16",
        base_url=speech.base_url,
        timeout_seconds=speech.tts.timeout_seconds,
        max_retries=speech.tts.max_retries,
        total_budget_seconds=speech.tts.total_budget_seconds,
    )
    try:
        clips = {text: read_wav((await synthesizer.synthesize(text)).audio) for text in sorted(texts)}
    finally:
        await synthesizer.aclose()
    if len({clip.rate for clip in clips.values()}) != 1:
        raise SystemExit("The clips came back at different sample rates")
    return clips


async def listen(track: rtc.Track, agent: AgentAudio) -> None:
    async for event in rtc.AudioStream.from_track(track=track, sample_rate=16000):
        frame = event.frame
        agent.hear(max(map(abs, frame.data), default=0), frame.duration)


class Call:
    """One interview: started through the API, joined as its owner, with a microphone and an ear on the agent."""

    def __init__(self, clips: dict[str, Clip], question_count: int) -> None:
        self.clips = clips
        self.question_count = question_count
        self.agent = AgentAudio()
        self._room = rtc.Room()
        self._tasks: set[asyncio.Task[None]] = set()
        self._heard_tracks: set[str] = set()
        self.mic: Mic

    def _hear(self, track: rtc.Track, participant: rtc.RemoteParticipant) -> None:
        if participant.kind != rtc.ParticipantKind.PARTICIPANT_KIND_AGENT or track.sid in self._heard_tracks:
            return
        self._heard_tracks.add(track.sid)
        task = asyncio.create_task(listen(track, self.agent))
        self._tasks.add(task)
        task.add_done_callback(self._tasks.discard)

    async def __aenter__(self) -> Self:
        email, password = os.getenv("CALLER_EMAIL"), os.getenv("CALLER_PASSWORD")
        if not email or not password:
            raise SystemExit("Set CALLER_EMAIL and CALLER_PASSWORD (a test user)")
        base = os.getenv("CALLER_API_URL", "http://127.0.0.1:8000") + API_PREFIX
        self.mic = Mic(next(iter(self.clips.values())).rate)
        async with httpx.AsyncClient(base_url=base, timeout=60) as http:
            login = await http.post("/auth/login", json={"email": email, "password": password})
            login.raise_for_status()
            http.headers["Authorization"] = f"Bearer {login.json()['access_token']}"
            body = {"role": "backend", "level": "mid", "interview_type": "technical", "question_count": self.question_count}
            started = await http.post("/interviews", json=body)
            started.raise_for_status()
            session_id = started.json()["session"]["id"]
            token = await http.post(f"/interviews/{session_id}/live-token")
            token.raise_for_status()
            access = token.json()
        self._room.on("track_subscribed", lambda track, _publication, participant: self._hear(track, participant))
        await self._room.connect(access["url"], access["token"])
        for participant in self._room.remote_participants.values():
            for publication in participant.track_publications.values():
                if publication.track is not None:
                    self._hear(publication.track, participant)
        track = rtc.LocalAudioTrack.create_audio_track("mic", self.mic.source)
        await self._room.local_participant.publish_track(
            track, rtc.TrackPublishOptions(source=rtc.TrackSource.SOURCE_MICROPHONE)
        )
        return self

    async def __aexit__(self, *_exc: object) -> None:
        await self._room.disconnect()
        for task in list(self._tasks):
            task.cancel()

    async def wait_for_opening(self, settle: float) -> None:
        if not await self.mic.wait_until(self.agent.has_spoken, OPENING_TIMEOUT):
            raise SystemExit("The agent never spoke: is the worker running and registered under the same agent name?")
        await self.mic.wait_until(lambda: self.agent.quiet_for() >= settle, OPENING_TIMEOUT)


def clock() -> str:
    return datetime.now().strftime("%H:%M:%S.%f")[:-3]


async def part_a(settle: float, call_size: int) -> int:
    clips = await build_clips(texts_of(SCENARIOS_A))
    results: list[Result] = []
    for i in range(0, len(SCENARIOS_A), call_size):
        chunk = SCENARIOS_A[i : i + call_size]
        async with Call(clips, len(chunk)) as call:
            await call.wait_for_opening(settle)
            for scenario in chunk:
                print(f"{clock()} {scenario.name}", flush=True)
                results.append(await run_scenario(call.mic, call.agent, clips, scenario, settle))
                print(results[-1].line(), flush=True)
    held = [r for r in results if r.scenario.keep_listening]
    early = sum(r.early for r in held)
    print(f"\nPart (a): {early} of {len(held)} answers were cut early (pass = 0). EC1 and EC2 above are observations.")
    return int(early > 0)


async def part_b(settle: float, call_size: int) -> int:
    clips = await build_clips(texts_of(SCENARIOS_B))
    delays: list[float] = []
    for i in range(0, len(SCENARIOS_B), call_size):
        chunk = SCENARIOS_B[i : i + call_size]
        async with Call(clips, len(chunk)) as call:
            await call.wait_for_opening(settle)
            for scenario in chunk:
                print(f"{clock()} {scenario.name}", flush=True)
                result = await run_scenario(call.mic, call.agent, clips, scenario, settle)
                print(result.line(), flush=True)
                if result.delay is not None:
                    delays.append(result.delay)
    if not delays:
        print("\nPart (b): the agent never answered.")
        return 1
    print(
        f"\nPart (b): {len(delays)} answers, last words to the agent's first sound: "
        f"p50 {nearest_rank(delays, 50):.1f} s, p90 {nearest_rank(delays, 90):.1f} s (U8b2b p50 2.7 s, target 1.5 s)."
    )
    print("Synthetic speech is clean, so this is a best case. Read the exact numbers with the summary command.")
    return 0


async def part_c(settle: float, idle: float, second_after: float) -> int:
    clips = await build_clips({REPEAT_REQUEST})
    ask = clips[REPEAT_REQUEST]
    async with Call(clips, 3) as call:
        mic, agent = call.mic, call.agent
        await call.wait_for_opening(settle)
        print(f"{clock()} idle {idle:g} s after the question", flush=True)
        await mic.wait_until(lambda: False, idle)
        asked = time.monotonic()
        print(f"{clock()} asking for a repeat (look in the worker console from here)", flush=True)
        await mic.say(ask)
        asked_end = time.monotonic()
        await mic.wait_until(lambda: agent.first_loud_after(asked) is not None, RESPONSE_TIMEOUT)
        heard = agent.first_loud_after(asked)
        if heard is None:
            print("  no reply to the first repeat")
            return 1
        print(f"  first repeat: the agent spoke {heard - asked_end:.1f} s after the request (U8b2b saw about 11 s)")
        await mic.wait_until(lambda: agent.quiet_for() >= settle, OPENING_TIMEOUT)
        single = agent.spoken_since(asked_end)

        first = time.monotonic()
        print(f"{clock()} asking twice in quick succession", flush=True)
        await mic.say(ask)
        await mic.wait_until(lambda: agent.first_loud_after(first) is not None, RESPONSE_TIMEOUT)
        await mic.wait_until(lambda: False, second_after)
        second = time.monotonic()
        overlapped = (agent.first_loud_after(second - 0.5) or math.inf) <= second
        await mic.say(ask)
        second_end = time.monotonic()
        await mic.wait_until(lambda: agent.first_loud_after(second_end) is not None, RESPONSE_TIMEOUT)
        await mic.wait_until(lambda: agent.quiet_for() >= settle, OPENING_TIMEOUT)
        double = agent.spoken_since(second_end)
        if not overlapped:
            print("  note: the first reply had already ended when the second request began; use a smaller --second-after")
        one_restart = double <= single * 1.3 + 1.0
        print(f"  agent speech after the last request: {double:.1f} s; after a single repeat: {single:.1f} s")
        print(f"  [{'ok' if one_restart else 'FAIL'}] {'one restart, no second copy' if one_restart else 'more speech than one restart'}")
        return int(not one_restart)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("part", choices=("a", "b", "c"))
    parser.add_argument("--settle", type=float, default=SETTLE_SECONDS, help="seconds of agent silence before the next answer")
    parser.add_argument("--call-size", type=int, default=CALL_SIZE, help="answers per interview in part a")
    parser.add_argument("--idle", type=float, default=IDLE_SECONDS, help="idle seconds before the first repeat in part c")
    parser.add_argument("--second-after", type=float, default=SECOND_REPEAT_AFTER, help="seconds into the reply before the second repeat")
    args = parser.parse_args()
    if args.part == "a":
        return asyncio.run(part_a(args.settle, args.call_size))
    if args.part == "b":
        return asyncio.run(part_b(args.settle, args.call_size))
    return asyncio.run(part_c(args.settle, args.idle, args.second_after))


if __name__ == "__main__":
    sys.exit(main())

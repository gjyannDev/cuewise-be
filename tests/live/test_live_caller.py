"""The parts of the scripted caller (live_caller.py) that need no room: the WAV reader, the agent-audio tracker, the
scenario list and the early-submit verdict. The room, the API and Deepgram are only run by hand."""

import struct

import pytest

from app.modules.interviews.utils.interviews_utils import (
    is_repeat_request,
    split_wait_phrase,
)
from tests.live import live_caller as caller
from tests.live.live_caller import (
    SCENARIOS_A,
    SCENARIOS_B,
    AgentAudio,
    Clip,
    Result,
    Scenario,
    nearest_rank,
    read_wav,
    run_scenario,
)

pytestmark = pytest.mark.anyio


@pytest.fixture
def anyio_backend():
    return "asyncio"


def wav(pcm: bytes, *, channels: int = 1, bits: int = 16, rate: int = 24000, declared: int = 0xFFFFFFFF) -> bytes:
    """A WAV header the way a streamed response writes it (an unknown data length) plus `pcm`."""
    header = b"RIFF" + struct.pack("<I", declared) + b"WAVEfmt " + struct.pack("<IHHIIHH", 16, 1, channels, rate, rate * 2, 2, bits)
    return header + b"data" + struct.pack("<I", declared) + pcm


def test_part_b_is_ten_single_sentence_answers_with_no_wait_phrase_or_repeat_request():
    texts = [item for s in SCENARIOS_B for item in s.items]

    assert len(SCENARIOS_B) == 10
    assert all(isinstance(t, str) and len(t.split()) >= 12 for t in texts)
    assert not any(split_wait_phrase(t)[1] or is_repeat_request(t) for t in texts)


def test_nearest_rank_percentiles_of_ten_values():
    values = [float(v) for v in range(10, 0, -1)]

    assert nearest_rank(values, 50) == 5.0
    assert nearest_rank(values, 90) == 9.0


def test_read_wav_takes_the_audio_even_when_the_declared_length_is_wrong():
    clip = read_wav(wav(b"\x01\x00\x02\x00\x03"))

    assert clip == Clip(24000, b"\x01\x00\x02\x00")


@pytest.mark.parametrize("data", [b"ID3 not a wav", wav(b"\0\0", channels=2), wav(b"\0\0", bits=8)])
def test_read_wav_refuses_what_it_cannot_play(data):
    with pytest.raises(ValueError):
        read_wav(data)


def test_agent_audio_counts_only_loud_frames():
    now = [10.0]
    agent = AgentAudio(clock=lambda: now[0])
    assert agent.quiet_for() == float("inf") and not agent.has_spoken()

    agent.hear(0, 0.01)
    assert not agent.has_spoken()

    agent.hear(5000, 0.01)
    now[0] = 10.5
    agent.hear(5000, 0.01)
    now[0] = 12.0

    assert agent.has_spoken()
    assert agent.first_loud_after(9.0) == 10.0
    assert agent.first_loud_after(10.0) == 10.5
    assert agent.first_loud_after(10.5) is None
    assert agent.quiet_for() == pytest.approx(1.5)
    assert agent.spoken_since(10.2) == pytest.approx(0.01)
    assert agent.spoken_since(0) == pytest.approx(0.02)


def test_the_ten_answers_and_two_observations():
    held = [s for s in SCENARIOS_A if s.keep_listening]
    observed = [s for s in SCENARIOS_A if not s.keep_listening]

    assert len(held) == 10 and [s.name[:3] for s in observed] == ["EC1", "EC2"]
    assert sum(s.name.startswith("pause") for s in held) == 5
    assert sum(s.name.startswith("wait phrase") for s in held) == 5


def test_every_pause_is_in_range_and_a_pause_answer_has_no_wait_phrase():
    for scenario in SCENARIOS_A:
        silences = [i for i in scenario.items if not isinstance(i, str)]
        if scenario.keep_listening:
            assert all(3.0 <= s <= 5.0 for s in silences), scenario.name
        if scenario.name.startswith("pause"):
            first = scenario.items[0]
            assert isinstance(first, str) and not split_wait_phrase(first)[1], scenario.name


def test_the_wait_phrases_the_caller_says_are_ones_the_agent_knows():
    phrased = [s for s in SCENARIOS_A if s.name.startswith("wait phrase")]

    for scenario in phrased:
        sentence, phrase = scenario.items[0], scenario.items[1]
        assert split_wait_phrase(f"{sentence} {phrase}")[1], scenario.name


def test_the_repeat_request_is_one_the_agent_knows():
    assert is_repeat_request(caller.REPEAT_REQUEST)


class _Mic:
    """Stands in for the microphone: nothing is played or waited for, only counted."""

    def __init__(self) -> None:
        self.said = 0

    async def say(self, clip: Clip) -> None:
        self.said += 1

    async def wait_until(self, done, timeout: float) -> bool:
        return bool(done())


class _Agent:
    """Speaks (is loud) once the mic has said `after` clips."""

    def __init__(self, mic: _Mic, after: int | None) -> None:
        self.mic, self.after = mic, after
        self.spoke_at: float | None = None

    def first_loud_after(self, moment: float) -> float | None:
        if self.spoke_at is None and self.after is not None and self.mic.said >= self.after:
            self.spoke_at = caller.time.monotonic()
        return self.spoke_at

    def quiet_for(self) -> float:
        return float("inf")


@pytest.fixture
def ticking_clock(monkeypatch):
    """Every reading is later than the one before, so "before" and "after" never tie."""
    ticks = iter(range(1, 10_000))
    monkeypatch.setattr(caller.time, "monotonic", lambda: float(next(ticks)))


SCENARIO = Scenario("s", ("first half", 3.0, "second half"), keep_listening=True)
CLIPS = {"first half": Clip(24000, b""), "second half": Clip(24000, b"")}


async def test_an_agent_that_speaks_during_the_pause_is_early(ticking_clock):
    mic = _Mic()

    result = await run_scenario(mic, _Agent(mic, after=1), CLIPS, SCENARIO, settle=0)

    assert result.early and mic.said == 1  # the rest was not said over the agent


async def test_an_agent_that_waits_for_the_last_words_is_not_early(ticking_clock):
    mic = _Mic()

    result = await run_scenario(mic, _Agent(mic, after=2), CLIPS, SCENARIO, settle=0)

    assert not result.early and mic.said == 2 and result.delay is not None


async def test_an_agent_that_never_answers_has_no_delay(ticking_clock):
    mic = _Mic()

    result = await run_scenario(mic, _Agent(mic, after=None), CLIPS, SCENARIO, settle=0)

    assert not result.early and result.delay is None


def test_the_result_line_says_pass_fail_or_observed_without_any_speech_text():
    assert "[ok]" in Result(SCENARIO, early=False, delay=2.04).line()
    assert "[FAIL, cut early]" in Result(SCENARIO, early=True, delay=1.0).line()
    assert "[observed]" in Result(Scenario("EC1", ("x", 3.0), False), early=True, delay=1.0).line()
    assert "no answer" in Result(SCENARIO, early=False, delay=None).line()

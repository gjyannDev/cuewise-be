"""`InterviewCall`: the live agent's rules, with fake ports and a hand-advanced clock (U8b2a Step 5).

Seam: the controller's public methods (`start`, `on_user_text`, `on_user_speaking`, `on_disconnect`,
`on_speech_error`). LiveKit's own behaviour (the audio stopping, endpointing) is confirmed in the live run (Step 9).
"""

import asyncio
import uuid

import pytest

from app.modules.interviews.agent.interviews_agent_call import InterviewCall
from app.modules.interviews.constants.interviews_constants import (
    DRILL_CLOSING_LINE,
    DRILL_GO_AHEAD_LINE,
    LIVE_OPENING_LINE,
    LIVE_OUTAGE_LINE,
    LIVE_REPEAT_LEAD_IN,
)
from app.modules.interviews.services.interviews_live_turn_service import (
    Acknowledge,
    CallOpened,
    Outage,
    QuestionMoved,
    RepeatRequested,
    SpeakAfterSave,
    TurnStages,
)
from tests.fakes.fakes_live import FakeRoom, FakeSleep, FakeSpeaker, FakeTurns, settle

pytestmark = pytest.mark.anyio

SILENCE, DRAIN, EARLY = 2.0, 5.0, 2.0
HOLD, LONGEST = 15.0, 6.0
Q1, Q2, Q3 = uuid.uuid4(), uuid.uuid4(), uuid.uuid4()
CALL = CallOpened(uuid.uuid4(), uuid.uuid4(), Q1, "Tell me about a project you led?")
ACK = Acknowledge("Got it.")
NEXT = "Thanks. What is your biggest strength?"
SAVED = SpeakAfterSave(NEXT, completed=False, question_id=Q2)
CLOSING = "That wraps up the interview. Thank you for your time."
REPEAT = RepeatRequested(
    ""
)  # the fake turn source fills in the call's question, as the real voice turn does


class Rig:
    def __init__(
        self, *events, gate=None, ack=True, answer_silence=SILENCE, longest_wait=SILENCE
    ) -> None:
        self.speaker, self.room, self.sleep = FakeSpeaker(), FakeRoom(), FakeSleep()
        self.now = (
            0.0  # the call's clock, apart from the sleeps, so moving it fires no timer
        )
        self.wall_now = 0.0  # the wall clock the timing record reads, set by the test
        self.turns = FakeTurns(*([ACK] if ack else []), *events, gate=gate)
        self.call = InterviewCall(
            turns=self.turns,
            speaker=self.speaker,
            room=self.room,
            answer_silence_seconds=answer_silence,
            turn_drain_seconds=DRAIN,
            early_speech_seconds=EARLY,
            wait_hold_seconds=HOLD,
            longest_wait_seconds=longest_wait,  # the safety net; SILENCE keeps the older tests' timing
            sleep=self.sleep,
            clock=lambda: self.now,
            wall=lambda: self.wall_now,
        )

    async def joined(self) -> Rig:
        await self.call.start(CALL)
        return self

    async def say(
        self, text: str, after: float = EARLY, speech_ended_at: float | None = None
    ) -> None:
        """The candidate's text reaches the call `after` seconds after the last question line started."""
        self.now += after
        self.call.on_user_text(text, speech_ended_at)
        await settle()

    async def silence(self, seconds: float = SILENCE) -> None:
        await self.sleep.advance(seconds)


async def test_a_repeat_request_speaks_the_lead_in_then_the_question_and_goes_on_listening():  # AC6, EC1
    rig = await Rig(REPEAT, ack=False).joined()

    await rig.say("Can you repeat the question?")
    await rig.silence()

    assert rig.speaker.lines[2:] == [
        (LIVE_REPEAT_LEAD_IN, True),
        (CALL.question_text, True),
    ]
    assert ACK.text not in rig.speaker.texts()
    assert rig.room.left == 0
    rig.turns.events = [ACK, SAVED]
    await rig.say("My answer.")
    await rig.silence()
    assert rig.turns.submitted == [
        (Q1, "Can you repeat the question?"),
        (Q1, "My answer."),
    ]
    assert NEXT in rig.speaker.texts()


async def test_a_repeat_after_a_saved_turn_speaks_the_question_alone_not_the_reaction():  # AC7, EC2, EC3
    follow_up = SpeakAfterSave(
        "I see. Why that?", completed=False, question_id=Q2, question_text="Why that?"
    )
    rig = await Rig(follow_up).joined()
    await rig.say("My answer.")
    await rig.silence()
    assert rig.speaker.texts()[-1] == "I see. Why that?"
    rig.turns.events = [REPEAT]

    await rig.say("Sorry, say that again?")
    await rig.silence()

    assert rig.speaker.lines[-2:] == [(LIVE_REPEAT_LEAD_IN, True), ("Why that?", True)]
    assert rig.turns.submitted[1][0] == Q2


async def test_a_repeat_after_a_lost_race_speaks_the_moved_question():  # EC3
    moved = QuestionMoved(
        "What did you learn?",
        completed=False,
        question_id=Q2,
        question_text="What did you learn?",
    )
    rig = await Rig(moved).joined()
    await rig.say("My answer.")
    await rig.silence()
    rig.turns.events = [REPEAT]

    await rig.say("Repeat that please.")
    await rig.silence()

    assert rig.speaker.lines[-2:] == [
        (LIVE_REPEAT_LEAD_IN, True),
        ("What did you learn?", True),
    ]


async def test_a_repeat_over_a_playing_question_stops_it_then_speaks_the_lead_in_and_the_question_once():  # AC5
    rig = Rig(REPEAT, ack=False)
    rig.speaker.hold(CALL.question_text)
    starting = asyncio.create_task(rig.call.start(CALL))
    await settle()

    await rig.say("Repeat that please")
    await rig.silence()
    await starting  # the first copy of the question ended when it was stopped
    await settle()

    assert rig.speaker.stops == 1
    assert rig.speaker.texts() == [
        LIVE_OPENING_LINE,
        CALL.question_text,
        LIVE_REPEAT_LEAD_IN,
        CALL.question_text,
    ]
    rig.speaker.release(CALL.question_text)


async def test_two_quick_repeats_never_leave_two_question_lines_playing_or_queued():  # AC5, EC9
    rig = Rig(REPEAT, ack=False)
    rig.speaker.hold(CALL.question_text)
    starting = asyncio.create_task(rig.call.start(CALL))
    await settle()

    await rig.say("Repeat that?")
    await rig.silence()
    await rig.say("Repeat that?")  # over the repeated question, still playing
    await rig.silence()
    rig.speaker.release(CALL.question_text)
    await starting
    await settle()

    question = CALL.question_text
    assert rig.speaker.texts() == [
        LIVE_OPENING_LINE,
        question,
        LIVE_REPEAT_LEAD_IN,
        question,
    ] + [
        LIVE_REPEAT_LEAD_IN,
        question,
    ]
    assert rig.speaker.stops == 2
    assert rig.speaker.max_playing == 1


async def test_a_second_repeat_over_the_lead_in_does_not_leave_the_first_ones_question_to_follow():  # AC5, EC9
    rig = await Rig(REPEAT, ack=False).joined()
    rig.speaker.hold(LIVE_REPEAT_LEAD_IN)

    await rig.say("Repeat that?")
    await rig.silence()
    await rig.say("Repeat that?")  # over "Sure.", before the question started
    await rig.silence()
    rig.speaker.release(LIVE_REPEAT_LEAD_IN)
    await settle()

    assert rig.speaker.texts()[2:] == [
        LIVE_REPEAT_LEAD_IN,
        LIVE_REPEAT_LEAD_IN,
        CALL.question_text,
    ]
    assert rig.speaker.max_playing == 1


async def test_the_question_is_still_spoken_when_the_candidate_cut_the_lead_in_short():  # AC6, EC12
    rig = Rig(REPEAT, ack=False)
    rig.speaker.interrupted = {LIVE_REPEAT_LEAD_IN}
    await rig.call.start(CALL)

    await rig.say("Repeat that?")
    await rig.silence()

    assert rig.speaker.texts()[2:] == [LIVE_REPEAT_LEAD_IN, CALL.question_text]


async def test_a_repeat_request_while_an_answer_turn_runs_is_discarded_and_stops_nothing():  # EC11
    gate = asyncio.Event()
    rig = await Rig(SAVED, gate=gate).joined()
    await rig.say("My answer.")
    await rig.silence()

    await rig.say("Repeat that?")
    await rig.silence(SILENCE * 2)
    gate.set()
    await settle()

    assert len(rig.turns.submitted) == 1
    assert rig.speaker.stops == 0


async def test_the_call_counts_wait_phrases_repeat_restarts_and_discarded_speech_as_numbers():  # AC10
    rig = Rig(REPEAT, ack=False, answer_silence=0)
    rig.speaker.hold(CALL.question_text)
    starting = asyncio.create_task(rig.call.start(CALL))
    await settle()
    assert rig.call.counts() == {
        "wait_phrases": 0,
        "repeat_restarts": 0,
        "discarded_speech": 0,
        "questions_spoken": 0,
        "questions_interrupted": 0,
    }

    await rig.say(
        "Repeat that?"
    )  # over the playing question: it is stopped, one restart
    await rig.say("Yeah.", after=0.3)  # a reaction to "Sure.": discarded
    await rig.say("Let me think.")  # a wait phrase

    assert (
        rig.call.counts()
        == {
            "wait_phrases": 1,
            "repeat_restarts": 1,
            "discarded_speech": 1,
            "questions_spoken": 1,  # the question the repeat stopped; the repeated one is still playing
            "questions_interrupted": 1,
        }
    )
    rig.speaker.release(CALL.question_text)
    await starting


async def test_a_repeat_over_a_question_barge_in_already_stopped_counts_as_a_restart():  # AC10, review R5
    rig = Rig(REPEAT, ack=False, answer_silence=0)
    rig.speaker.interrupted = {
        CALL.question_text
    }  # LiveKit's barge-in ended it: nothing is left to stop
    await rig.call.start(CALL)

    await rig.say("Repeat that?")

    assert rig.speaker.stops == 1
    assert rig.call.counts()["repeat_restarts"] == 1
    assert rig.speaker.texts()[1:] == [
        CALL.question_text,
        LIVE_REPEAT_LEAD_IN,
        CALL.question_text,
    ]


async def test_a_repeat_after_the_question_played_to_the_end_is_not_a_restart():  # AC10, review R5
    rig = await Rig(REPEAT, ack=False, answer_silence=0).joined()

    await rig.say("Repeat that?")

    assert rig.call.counts()["repeat_restarts"] == 0


async def test_a_line_that_cannot_be_stopped_still_gets_the_repeat_spoken():  # review R7
    rig = await Rig(REPEAT, ack=False, answer_silence=0).joined()

    async def broken_stop() -> bool:
        raise ValueError("audio output is closing")

    rig.speaker.stop = broken_stop

    await rig.say("Repeat that?")

    assert rig.speaker.texts()[-2:] == [LIVE_REPEAT_LEAD_IN, CALL.question_text]
    assert rig.room.left == 0
    assert rig.call.counts()["repeat_restarts"] == 0


async def test_a_question_played_to_the_end_is_spoken_and_not_interrupted():  # U8c2 AC1
    rig = await Rig(REPEAT, ack=False, answer_silence=0).joined()

    counts = rig.call.counts()

    assert (counts["questions_spoken"], counts["questions_interrupted"]) == (1, 0)
    assert all(type(value) is int for value in counts.values())  # AC4: numbers only


async def test_a_question_the_candidate_cut_short_is_one_interrupted_question_and_speech_is_still_discarded():  # AC1, EC1, EC2
    rig = Rig(REPEAT, ack=False)
    rig.speaker.interrupted = {CALL.question_text}  # LiveKit's barge-in
    rig.speaker.hold(CALL.question_text)
    starting = asyncio.create_task(rig.call.start(CALL))
    await settle()

    await rig.say(
        "Hi", after=0.3
    )  # over the question's first moments: discarded as before
    rig.speaker.release(CALL.question_text)
    await starting

    counts = rig.call.counts()
    assert (
        counts["questions_spoken"],
        counts["questions_interrupted"],
        counts["discarded_speech"],
    ) == (1, 1, 1)


async def test_a_repeat_over_a_playing_question_counts_that_line_interrupted_once_and_the_repeat_adds_a_spoken_one():  # AC2, EC3
    rig = Rig(REPEAT, ack=False, answer_silence=0)
    rig.speaker.hold(CALL.question_text)
    starting = asyncio.create_task(rig.call.start(CALL))
    await settle()

    await rig.say("Repeat that please")  # the agent stops the line
    rig.speaker.release(CALL.question_text)  # the repeated question plays to the end
    await starting
    await settle()

    counts = rig.call.counts()
    assert (
        counts["questions_spoken"],
        counts["questions_interrupted"],
        counts["repeat_restarts"],
    ) == (2, 1, 1)


async def test_a_repeat_over_a_question_livekit_already_stopped_counts_that_line_once():  # AC2, EC3
    rig = Rig(REPEAT, ack=False, answer_silence=0)
    rig.speaker.interrupted = {CALL.question_text}
    await rig.call.start(CALL)
    rig.speaker.interrupted.clear()  # the fake keys it by text, and the repeat speaks the same text

    await rig.say("Repeat that?")

    counts = rig.call.counts()
    assert (
        counts["questions_spoken"],
        counts["questions_interrupted"],
        counts["repeat_restarts"],
    ) == (2, 1, 1)


async def test_a_second_repeat_over_the_lead_in_counts_the_lead_in_nowhere_and_the_newer_question_once():  # AC2, EC4
    rig = await Rig(REPEAT, ack=False).joined()
    rig.speaker.hold(LIVE_REPEAT_LEAD_IN)

    await rig.say("Repeat that?")
    await rig.silence()
    await rig.say("Repeat that?")  # over "Sure.", which is stopped
    await rig.silence()
    rig.speaker.release(LIVE_REPEAT_LEAD_IN)
    await settle()

    counts = rig.call.counts()
    assert (counts["questions_spoken"], counts["questions_interrupted"]) == (
        2,
        0,
    )  # the first question, the newer one


async def test_a_reaction_and_question_line_cut_short_is_one_interrupted_question():  # EC5
    rig = Rig(SAVED)
    rig.speaker.interrupted = {NEXT}
    await rig.call.start(CALL)

    await rig.say("My answer.")
    await rig.silence()

    counts = rig.call.counts()
    assert (counts["questions_spoken"], counts["questions_interrupted"]) == (2, 1)


async def test_the_opening_acknowledgement_and_closing_lines_are_never_questions_even_when_cut_short():  # AC3, EC8
    rig = Rig(SpeakAfterSave(CLOSING, completed=True))
    rig.speaker.interrupted = {LIVE_OPENING_LINE, ACK.text, CLOSING}
    await rig.call.start(CALL)

    await rig.say("My answer.")
    await rig.silence()

    counts = rig.call.counts()
    assert (counts["questions_spoken"], counts["questions_interrupted"]) == (
        1,
        0,
    )  # only the first question
    assert rig.room.left == 1


async def test_a_repeats_lead_in_cut_short_is_not_a_question():  # AC3
    rig = Rig(REPEAT, ack=False)
    rig.speaker.interrupted = {LIVE_REPEAT_LEAD_IN}
    await rig.call.start(CALL)

    await rig.say("Repeat that?")
    await rig.silence()

    counts = rig.call.counts()
    assert (counts["questions_spoken"], counts["questions_interrupted"]) == (2, 0)


async def test_a_question_that_ends_because_the_candidate_left_is_spoken_not_interrupted():  # AC3, EC6 (ordered case)
    rig = Rig(REPEAT, ack=False)
    rig.speaker.hold(CALL.question_text)
    rig.speaker.interrupted = {
        CALL.question_text
    }  # the session closing interrupts the playing line
    starting = asyncio.create_task(rig.call.start(CALL))
    await settle()

    await rig.call.on_disconnect()
    rig.speaker.release(CALL.question_text)
    await starting

    counts = rig.call.counts()
    assert (counts["questions_spoken"], counts["questions_interrupted"]) == (1, 0)


async def test_a_question_that_cannot_be_spoken_counts_nothing_and_the_outage_runs():  # AC3, EC7
    rig = Rig(REPEAT, ack=False)
    rig.speaker.fail_on = {CALL.question_text}

    await rig.call.start(CALL)

    counts = rig.call.counts()
    assert (counts["questions_spoken"], counts["questions_interrupted"]) == (0, 0)
    assert rig.speaker.texts()[-1] == LIVE_OUTAGE_LINE
    assert rig.room.left == 1


async def test_every_repeat_in_a_row_is_spoken_and_none_is_acknowledged():  # EC7
    rig = await Rig(REPEAT, ack=False).joined()

    for _ in range(3):
        await rig.say("One more time?")
        await rig.silence()

    assert rig.speaker.texts()[2:] == [LIVE_REPEAT_LEAD_IN, CALL.question_text] * 3
    assert len(rig.turns.submitted) == 3


async def test_speech_right_after_the_repeated_question_starts_is_dropped_and_later_speech_is_the_answer():  # AC9, EC8, EC9
    rig = await Rig(REPEAT, ack=False).joined()
    await rig.say("Repeat that?")
    await rig.silence()
    rig.turns.events = [ACK, SAVED]

    await rig.say("Okay", after=0.3)  # a reaction to "Sure.", not an answer
    await rig.silence(SILENCE * 2)
    assert len(rig.turns.submitted) == 1
    await rig.say("My real answer.")
    await rig.silence()

    assert rig.turns.submitted[1:] == [(Q1, "My real answer.")]


async def test_a_repeat_that_starts_over_the_early_window_of_a_question_is_dropped_not_repeated():  # EC8
    rig = await Rig(REPEAT, ack=False).joined()

    await rig.say("Repeat that?", after=0.3)
    await rig.silence(SILENCE * 2)

    assert rig.turns.submitted == []
    assert LIVE_REPEAT_LEAD_IN not in rig.speaker.texts()


async def test_a_repeat_whose_lead_in_cannot_be_spoken_is_the_outage_and_skips_the_question():  # inferred: speech failure
    rig = Rig(REPEAT, ack=False)
    rig.speaker.fail_on = {LIVE_REPEAT_LEAD_IN}
    await rig.call.start(CALL)
    await rig.say("Repeat that?")
    await rig.silence()

    assert rig.speaker.texts()[2:] == [LIVE_REPEAT_LEAD_IN, LIVE_OUTAGE_LINE]
    assert rig.room.left == 1


async def test_the_agent_speaks_the_opening_line_then_the_current_question_as_saved():  # AC11
    rig = Rig(SAVED)

    await rig.call.start(CALL)

    assert rig.speaker.lines == [(LIVE_OPENING_LINE, True), (CALL.question_text, True)]


async def test_two_texts_within_the_silence_are_submitted_as_one_answer_in_order():  # EC1, AC4
    rig = await Rig(SAVED).joined()

    await rig.say("I led the migration")
    await rig.silence(SILENCE - 0.5)
    await rig.say("and we finished early.")
    await rig.silence(SILENCE - 0.5)
    assert rig.turns.submitted == []
    await rig.silence(1.0)

    assert rig.turns.submitted == [(Q1, "I led the migration and we finished early.")]


async def test_a_blank_answer_submits_nothing_and_the_agent_keeps_listening():  # EC10, AC4
    rig = await Rig(SAVED).joined()

    await rig.say("   ")
    await rig.silence(SILENCE * 3)
    assert rig.turns.submitted == []
    await rig.say("A real answer.")
    await rig.silence()

    assert rig.turns.submitted == [(Q1, "A real answer.")]


async def test_speech_during_the_question_is_the_start_of_the_answer_and_submits_nothing_early():  # EC2, AC5
    rig = Rig(SAVED)
    rig.speaker.hold(CALL.question_text)
    starting = asyncio.create_task(rig.call.start(CALL))
    await settle()

    await rig.say("I think the key was")
    await rig.silence(SILENCE - 0.5)
    assert rig.turns.submitted == []
    rig.speaker.release(CALL.question_text)
    await starting
    await rig.say("stakeholder alignment.")
    await rig.silence()

    assert rig.turns.submitted == [(Q1, "I think the key was stakeholder alignment.")]


async def test_speech_during_the_opening_line_is_discarded_not_an_answer():  # EC2
    rig = Rig(SAVED)
    rig.speaker.hold(LIVE_OPENING_LINE)
    starting = asyncio.create_task(rig.call.start(CALL))
    await settle()

    await rig.say("Hi there")
    rig.speaker.release(LIVE_OPENING_LINE)
    await starting
    await rig.silence(SILENCE * 2)

    assert rig.turns.submitted == []


async def test_speech_while_the_turn_runs_is_discarded_and_the_turn_is_saved_once():  # EC3, AC6
    gate = asyncio.Event()
    rig = await Rig(SAVED, gate=gate).joined()
    await rig.say("My answer.")
    await rig.silence()

    await rig.say("Oh and one more thing")
    await rig.silence(SILENCE * 2)
    gate.set()
    await settle()
    await rig.silence(SILENCE * 2)

    assert rig.turns.submitted == [(Q1, "My answer.")]
    await rig.say("A fresh answer.")
    await rig.silence()
    assert rig.turns.submitted[1] == (Q2, "A fresh answer.")
    assert NEXT in rig.speaker.texts()


async def test_the_acknowledgement_is_not_interruptible_and_the_question_is():  # AC7
    rig = await Rig(SAVED).joined()
    await rig.say("My answer.")
    await rig.silence()

    assert rig.speaker.lines[2:] == [(ACK.text, False), (NEXT, True)]


async def test_the_saved_reaction_and_question_wait_for_the_acknowledgement_to_finish():  # AC7
    rig = Rig(SAVED)
    rig.speaker.hold(ACK.text)
    await rig.call.start(CALL)
    await rig.say("My answer.")
    await rig.silence()

    assert rig.speaker.texts()[-1] == ACK.text
    rig.speaker.release(ACK.text)
    await settle()

    assert rig.speaker.texts()[-2:] == [ACK.text, NEXT]


async def test_the_next_answer_is_submitted_against_the_new_question():  # AC7
    rig = await Rig(SAVED).joined()
    await rig.say("First answer.")
    await rig.silence()
    rig.turns.events = [
        ACK,
        SpeakAfterSave("Next one?", completed=False, question_id=Q3),
    ]

    await rig.say("Second answer.")
    await rig.silence()

    assert [q for q, _ in rig.turns.submitted] == [Q1, Q2]


async def test_a_lost_race_speaks_the_current_question_and_goes_on_from_it():  # EC9, AC9
    rig = await Rig(
        QuestionMoved("What did you learn?", completed=False, question_id=Q2)
    ).joined()
    await rig.say("My answer.")
    await rig.silence()

    assert rig.speaker.texts()[-1] == "What did you learn?"
    assert rig.room.left == 0


async def test_an_outage_speaks_the_fixed_line_then_leaves():  # EC8, AC8
    rig = await Rig(Outage("INTERVIEWER_UNAVAILABLE")).joined()
    await rig.say("My answer.")
    await rig.silence()

    assert rig.speaker.texts()[-1] == LIVE_OUTAGE_LINE
    assert rig.room.left == 1
    await rig.say("Hello?")
    await rig.silence(SILENCE * 2)
    assert len(rig.turns.submitted) == 1


async def test_an_outage_while_a_turn_is_saving_speaks_the_line_and_leaves_only_after_the_save():  # AC2, EC14
    gate = asyncio.Event()
    rig = Rig(SAVED, gate=gate)
    rig.speaker.fail_on = {
        ACK.text
    }  # the acknowledgement fails to play while the turn is still being saved
    await rig.call.start(CALL)
    await rig.say("My answer.")
    await rig.silence()

    assert rig.speaker.texts()[-1] == LIVE_OUTAGE_LINE
    assert rig.room.left == 0  # the save is not finished
    gate.set()
    await settle()

    assert rig.turns.finished == 1
    assert rig.room.left == 1
    assert NEXT not in rig.speaker.texts()


async def test_an_outage_while_a_turn_never_finishes_leaves_after_the_drain_time():  # AC2, EC14
    rig = Rig(SAVED, gate=asyncio.Event())
    rig.speaker.fail_on = {ACK.text}
    await rig.call.start(CALL)
    await rig.say("My answer.")
    await rig.silence()
    assert rig.room.left == 0

    await rig.sleep.advance(DRAIN - 0.5)
    assert rig.room.left == 0
    await rig.sleep.advance(0.5)

    assert rig.room.left == 1


async def test_a_speech_error_while_a_turn_is_saving_also_waits_for_the_save():  # AC2, EC14
    gate = asyncio.Event()
    rig = await Rig(SAVED, gate=gate).joined()
    await rig.say("My answer.")
    await rig.silence()

    await rig.call.on_speech_error()
    assert rig.room.left == 0
    gate.set()
    await settle()

    assert rig.room.left == 1


async def test_a_speech_error_is_the_outage_path_even_when_the_line_cannot_be_spoken():  # EC8, AC8
    rig = await Rig(SAVED).joined()
    rig.speaker.fail = True

    await rig.call.on_speech_error()

    assert rig.room.left == 1
    assert rig.turns.submitted == []


async def test_leaving_drops_gathered_speech_and_nothing_is_submitted():  # EC13
    rig = await Rig(SAVED).joined()
    await rig.say("Half an answer")

    await rig.call.on_disconnect()
    await rig.silence(SILENCE * 3)

    assert rig.turns.submitted == []


async def test_leaving_after_submitting_lets_the_turn_finish_and_says_nothing_after():  # EC14
    gate = asyncio.Event()
    rig = await Rig(SAVED, gate=gate).joined()
    await rig.say("My answer.")
    await rig.silence()

    leaving = asyncio.create_task(rig.call.on_disconnect())
    await settle()
    assert not leaving.done()
    gate.set()
    await leaving

    assert rig.turns.finished == 1
    assert NEXT not in rig.speaker.texts()


async def test_a_turn_that_never_finishes_is_given_up_on_after_the_drain_time():  # EC14
    rig = await Rig(SAVED, gate=asyncio.Event()).joined()
    await rig.say("My answer.")
    await rig.silence()

    leaving = asyncio.create_task(rig.call.on_disconnect())
    await settle()
    await rig.sleep.advance(DRAIN)
    await leaving

    assert leaving.done()
    assert rig.room.left == 1


async def test_leaving_ends_the_job_so_a_rejoin_does_not_find_a_silent_interviewer_in_the_room():  # EC6, EC7
    rig = await Rig(SAVED).joined()

    await rig.call.on_disconnect()

    assert rig.room.left == 1


async def test_the_room_and_the_session_both_reporting_the_leave_end_the_job_once():  # EC7
    rig = await Rig(SAVED).joined()

    await asyncio.gather(rig.call.on_disconnect(), rig.call.on_disconnect())

    assert rig.room.left == 1


async def test_the_job_ends_only_after_a_submitted_turn_is_saved():  # EC14, EC7
    gate = asyncio.Event()
    rig = await Rig(SAVED, gate=gate).joined()
    await rig.say("My answer.")
    await rig.silence()

    leaving = asyncio.create_task(rig.call.on_disconnect())
    await settle()
    assert rig.room.left == 0
    gate.set()
    await leaving

    assert rig.turns.finished == 1
    assert rig.room.left == 1


async def test_the_job_is_ended_once_however_many_times_the_call_is_told_the_candidate_left():  # EC7
    rig = await Rig(SAVED).joined()

    await rig.call.on_disconnect()
    await rig.call.on_disconnect()  # the job's shutdown callback runs it again
    await rig.call.on_speech_error()

    assert rig.room.left == 1


async def test_after_the_interview_completes_later_speech_is_ignored():  # EC16
    rig = await Rig(SpeakAfterSave(CLOSING, completed=True)).joined()
    await rig.say("My last answer.")
    await rig.silence()
    assert rig.speaker.texts()[-1] == CLOSING

    await rig.say("Anything else?")
    await rig.silence(SILENCE * 3)

    assert len(rig.turns.submitted) == 1
    assert rig.room.left == 1


@pytest.mark.parametrize(
    "completing",
    [SpeakAfterSave(CLOSING, completed=True), QuestionMoved(CLOSING, completed=True)],
    ids=["saved", "moved"],
)
async def test_the_agent_leaves_once_after_the_closing_has_finished_playing(
    completing,
):  # AC1, EC10
    rig = Rig(completing)
    rig.speaker.hold(CLOSING)
    await rig.call.start(CALL)
    await rig.say("My last answer.")
    await rig.silence()

    assert rig.speaker.texts()[-1] == CLOSING
    assert rig.room.left == 0  # the closing is still playing
    rig.speaker.release(
        CLOSING
    )  # played to the end, or cut short by the candidate speaking (EC11)
    await settle()

    assert rig.room.left == 1


async def test_a_closing_that_cannot_be_spoken_still_ends_the_call_once():  # AC1, EC11
    rig = Rig(SpeakAfterSave(CLOSING, completed=True))
    rig.speaker.fail_on = {CLOSING}
    await rig.call.start(CALL)
    await rig.say("My last answer.")
    await rig.silence()

    assert rig.room.left == 1


async def test_a_completing_turn_with_no_closing_text_still_leaves():  # AC1
    rig = await Rig(SpeakAfterSave("", completed=True)).joined()
    await rig.say("My last answer.")
    await rig.silence()

    assert rig.room.left == 1


async def test_a_long_answer_is_not_cut_while_the_candidate_is_still_speaking():
    rig = await Rig(SAVED).joined()
    await rig.say("The first part of a long answer")

    rig.call.on_user_speaking(True)
    await rig.silence(SILENCE * 3)
    assert rig.turns.submitted == []
    rig.call.on_user_speaking(False)
    await settle()
    await rig.silence()

    assert rig.turns.submitted == [(Q1, "The first part of a long answer")]


async def test_a_finished_transcript_is_submitted_at_once_when_the_extra_silence_is_zero():  # AC2
    rig = await Rig(SAVED, answer_silence=0).joined()

    await rig.say("I led the migration.")

    assert rig.turns.submitted == [(Q1, "I led the migration.")]
    assert rig.sleep.calls == []


async def test_a_phrase_at_the_end_drops_the_phrase_keeps_the_rest_and_submits_after_the_hold():  # AC3, EC4
    rig = await Rig(SAVED, answer_silence=0).joined()

    await rig.say("I would check the logs, let me think")
    assert rig.turns.submitted == []
    await rig.silence(HOLD - 1)
    assert rig.turns.submitted == []
    await rig.silence(1)

    assert rig.turns.submitted == [(Q1, "I would check the logs")]


async def test_a_phrase_in_the_middle_is_part_of_the_answer_and_starts_no_hold():  # EC5
    rig = await Rig(SAVED, answer_silence=0).joined()

    await rig.say("let me think, I'd use Redis")

    assert rig.turns.submitted == [(Q1, "let me think, I'd use Redis")]


async def test_speech_during_the_hold_joins_the_same_answer_and_ends_it_as_usual():  # AC3
    rig = await Rig(SAVED, answer_silence=0).joined()
    await rig.say("First I would profile it, let me think")

    rig.call.on_user_speaking(True)
    await rig.silence(HOLD * 2)  # speaking: the hold waits
    assert rig.turns.submitted == []
    await rig.say("then add an index.")

    assert rig.turns.submitted == [(Q1, "First I would profile it then add an index.")]


async def test_the_hold_starts_again_when_speech_stops_without_adding_text():  # AC3
    rig = await Rig(SAVED, answer_silence=0).joined()
    await rig.say("First I would profile it, let me think")
    await rig.silence(HOLD - 5)

    rig.call.on_user_speaking(True)
    await rig.silence(HOLD)
    rig.call.on_user_speaking(False)
    await settle()
    await rig.silence(HOLD - 1)
    assert rig.turns.submitted == []
    await rig.silence(1)

    assert rig.turns.submitted == [(Q1, "First I would profile it")]


async def test_a_phrase_with_nothing_gathered_submits_nothing_and_keeps_listening():  # AC4, EC3
    rig = await Rig(SAVED, answer_silence=0).joined()

    await rig.say("Let me think.")
    await rig.silence(HOLD * 3)
    assert rig.turns.submitted == []
    await rig.say("A real answer.")

    assert rig.turns.submitted == [(Q1, "A real answer.")]


async def test_a_phrase_said_over_the_question_is_dropped_like_one_said_after_it():  # AC4, EC7
    rig = Rig(SAVED, answer_silence=0)
    rig.speaker.hold(CALL.question_text)
    starting = asyncio.create_task(rig.call.start(CALL))
    await settle()

    await rig.say("Hold on")
    rig.speaker.release(CALL.question_text)
    await starting
    await rig.silence(HOLD * 3)
    assert rig.turns.submitted == []
    await rig.say("My answer.")

    assert rig.turns.submitted == [(Q1, "My answer.")]


async def test_leaving_during_the_hold_submits_nothing():  # EC8
    rig = await Rig(SAVED, answer_silence=0).joined()
    await rig.say("Half an answer, let me think")

    await rig.call.on_disconnect()
    await rig.silence(HOLD * 2)

    assert rig.turns.submitted == []


async def test_a_repeat_request_before_a_phrase_reaches_the_voice_turn_after_the_hold():  # EC14
    rig = await Rig(REPEAT, ack=False, answer_silence=0).joined()

    await rig.say("Can you repeat that... let me think")
    assert rig.turns.submitted == []
    await rig.silence(HOLD)

    assert [
        text.startswith("Can you repeat that") for _, text in rig.turns.submitted
    ] == [True]
    assert rig.speaker.texts()[2:] == [LIVE_REPEAT_LEAD_IN, CALL.question_text]


async def test_speech_that_resumes_before_its_text_arrives_is_not_submitted_early():  # plan-derived safety net
    rig = await Rig(SAVED, longest_wait=LONGEST).joined()
    await rig.say("I led the")

    rig.call.on_user_speaking(True)
    rig.call.on_user_speaking(False)
    await settle()
    await rig.silence(
        SILENCE
    )  # the extra silence alone would have submitted "I led the"
    assert rig.turns.submitted == []
    await rig.say("migration.")
    await rig.silence()

    assert rig.turns.submitted == [(Q1, "I led the migration.")]


async def test_speech_that_stops_and_yields_no_text_cannot_strand_what_was_gathered():  # plan-derived safety net
    rig = await Rig(SAVED, longest_wait=LONGEST).joined()
    await rig.say("I led the migration")

    rig.call.on_user_speaking(True)
    rig.call.on_user_speaking(False)
    await settle()
    await rig.silence(LONGEST - 1)
    assert rig.turns.submitted == []
    await rig.silence(1)

    assert rig.turns.submitted == [(Q1, "I led the migration")]


async def test_the_logs_of_a_turn_hold_counts_and_codes_never_the_text(
    app_logs,
):  # AC14
    rig = await Rig(Outage("INTERVIEWER_UNAVAILABLE")).joined()
    await rig.say("My secret answer about the payments outage.")
    await rig.silence()
    await rig.say("A stray word")

    assert app_logs.records
    for record in app_logs.records:
        shown = record.getMessage() + str(getattr(record, "line", ""))
        assert "secret answer" not in shown and "stray word" not in shown
        assert CALL.question_text not in shown


async def test_speech_that_began_before_the_question_is_not_an_answer_even_when_its_text_arrives_later():  # EC2
    rig = Rig(SAVED)
    rig.speaker.hold(LIVE_OPENING_LINE)
    starting = asyncio.create_task(rig.call.start(CALL))
    await settle()
    rig.call.on_user_speaking(True)  # a "Yeah." that begins over the opening line
    rig.call.on_user_speaking(False)
    rig.speaker.release(
        LIVE_OPENING_LINE
    )  # the opening line ends and the question starts
    await starting

    await rig.say("Yeah.")  # its transcript arrives once the question is playing
    await rig.silence(SILENCE * 2)
    assert rig.turns.submitted == []

    rig.call.on_user_speaking(True)  # the real answer begins over the question
    await rig.say("My real answer.")
    rig.call.on_user_speaking(False)
    await settle()
    await rig.silence()
    assert rig.turns.submitted == [(Q1, "My real answer.")]


async def test_speech_over_the_acknowledgement_is_not_an_answer_to_the_next_question():  # EC2, EC3
    gate = asyncio.Event()
    rig = await Rig(SAVED, gate=gate).joined()
    await rig.say("My answer.")
    await rig.silence()

    rig.call.on_user_speaking(True)  # the candidate talks over "Got it."
    rig.call.on_user_speaking(False)
    gate.set()
    await settle()
    assert NEXT in rig.speaker.texts()
    await rig.say("late words")
    await rig.silence(SILENCE * 2)
    assert rig.turns.submitted == [(Q1, "My answer.")]

    rig.call.on_user_speaking(True)
    await rig.say("Second answer.")
    rig.call.on_user_speaking(False)
    await settle()
    await rig.silence()
    assert rig.turns.submitted == [(Q1, "My answer."), (Q2, "Second answer.")]


async def test_speech_that_began_over_the_question_is_still_the_start_of_the_answer():  # EC2, AC5
    rig = await Rig(SAVED).joined()

    rig.now += EARLY  # the candidate has heard the start of the question and cuts in
    rig.call.on_user_speaking(True)
    await rig.say("An early answer", after=0.3)
    rig.call.on_user_speaking(False)
    await settle()
    await rig.silence()

    assert rig.turns.submitted == [(Q1, "An early answer")]


async def test_speech_that_begins_right_as_the_question_starts_is_a_reaction_to_the_opening_line_not_an_answer():  # EC2
    rig = (
        await Rig(SAVED).joined()
    )  # the candidate heard "Hello, let's begin." a moment late and says "Speak up."

    rig.now += 0.2
    rig.call.on_user_speaking(True)
    await rig.say("Speak up.", after=0.3)
    rig.call.on_user_speaking(False)
    await settle()
    await rig.silence(SILENCE * 2)
    assert rig.turns.submitted == []

    rig.now += EARLY
    rig.call.on_user_speaking(True)
    await rig.say("My real answer.")
    rig.call.on_user_speaking(False)
    await settle()
    await rig.silence()
    assert rig.turns.submitted == [(Q1, "My real answer.")]


async def test_text_with_no_sign_of_when_it_began_that_arrives_right_after_the_question_starts_is_not_an_answer():  # EC2
    rig = await Rig(SAVED).joined()

    await rig.say(
        "Yeah.", after=0.3
    )  # the voice detector missed its start: only the arrival time is known
    await rig.silence(SILENCE * 2)
    assert rig.turns.submitted == []

    await rig.say("My real answer.")
    await rig.silence()
    assert rig.turns.submitted == [(Q1, "My real answer.")]


async def test_the_same_holds_for_the_question_that_follows_a_saved_turn():  # EC2
    rig = await Rig(SAVED).joined()
    await rig.say("My answer.")
    await rig.silence()
    assert NEXT in rig.speaker.texts()

    await rig.say("a stray word", after=0.3)
    await rig.silence(SILENCE * 2)
    assert rig.turns.submitted == [(Q1, "My answer.")]

    await rig.say("Second answer.")
    await rig.silence()
    assert rig.turns.submitted == [(Q1, "My answer."), (Q2, "Second answer.")]


# --- the timing record: one `live_turn_timing` line per submitted turn, numbers and flags only (U8b2b R8) ---

TIMING_KEYS = {
    "kind", "outcome", "interrupted", "completed", "outage", "ack_missing",
    "speech_end_to_stt_ms", "stt_to_submit_ms",
    "submit_to_ack_audio_ms", "submit_to_question_audio_ms",
    "speech_end_to_ack_audio_ms", "speech_end_to_question_audio_ms",
    "prepare_ms", "decide_ms", "write_ms", "save_ms", "mark_ms", "next_ms",
    "ack_tts_ttfb_ms", "question_tts_ttfb_ms",
}  # fmt: skip


def timing_records(app_logs) -> list[dict]:
    return [r.fields for r in app_logs.records if r.line["event"] == "live_turn_timing"]


async def test_a_turn_writes_one_timing_record_with_every_stage_and_no_text(
    app_logs,
):  # AC12, R8
    stages = TurnStages(prepare_ms=10, decide_ms=20, write_ms=30, save_ms=40)
    rig = await Rig(
        SpeakAfterSave(NEXT, completed=False, question_id=Q2, stages=stages)
    ).joined()
    rig.speaker.started_at = {ACK.text: 102.9, NEXT: 103.6}
    rig.speaker.tts_ttfb = {ACK.text: 0.08, NEXT: 0.12}
    rig.wall_now = (
        100.5  # the transcript arrives 0.5 s after the candidate stopped speaking
    )
    await rig.say("My secret answer about payments.", speech_ended_at=100.0)
    rig.wall_now = (
        102.5  # the gathering silence ends 2 s later: the answer is submitted
    )
    await rig.silence()

    [record] = timing_records(app_logs)
    assert set(record) == TIMING_KEYS
    assert record == {
        "kind": "answer", "outcome": "SpeakAfterSave",
        "interrupted": False, "completed": False, "outage": False, "ack_missing": False,
        "speech_end_to_stt_ms": 500, "stt_to_submit_ms": 2000,
        "submit_to_ack_audio_ms": 400, "submit_to_question_audio_ms": 1100,
        "speech_end_to_ack_audio_ms": 2900, "speech_end_to_question_audio_ms": 3600,
        "prepare_ms": 10, "decide_ms": 20, "write_ms": 30, "save_ms": 40, "mark_ms": None, "next_ms": None,
        "ack_tts_ttfb_ms": 80, "question_tts_ttfb_ms": 120,
    }  # fmt: skip
    assert (
        "secret answer" not in app_logs.text
        and NEXT not in app_logs.text
        and ACK.text not in app_logs.text
    )


async def test_without_a_speech_end_from_livekit_the_speech_end_stages_are_none(
    app_logs,
):  # R8
    rig = await Rig(SAVED).joined()
    rig.speaker.started_at = {ACK.text: 102.9, NEXT: 103.6}
    rig.wall_now = 100.5
    await rig.say("My answer.")
    rig.wall_now = 102.5
    await rig.silence()

    [record] = timing_records(app_logs)
    assert record["speech_end_to_stt_ms"] is None
    assert (
        record["speech_end_to_ack_audio_ms"] is None
        and record["speech_end_to_question_audio_ms"] is None
    )
    assert (
        record["stt_to_submit_ms"] == 2000 and record["submit_to_ack_audio_ms"] == 400
    )


async def test_a_repeat_writes_a_record_of_kind_repeat_timed_to_its_lead_in(
    app_logs,
):  # AC6, AC12
    rig = await Rig(REPEAT, ack=False).joined()
    rig.speaker.started_at = {LIVE_REPEAT_LEAD_IN: 102.7}
    rig.wall_now = 100.5
    await rig.say("Can you repeat that?", speech_ended_at=100.0)
    rig.wall_now = 102.5
    await rig.silence()

    [record] = timing_records(app_logs)
    assert record["kind"] == "repeat" and record["outcome"] == "RepeatRequested"
    assert record["ack_missing"] is False and record["submit_to_ack_audio_ms"] is None
    assert record["submit_to_question_audio_ms"] == 200
    assert record["prepare_ms"] is None  # nothing was prepared or saved
    assert "repeat that" not in app_logs.text


async def test_a_turn_whose_acknowledgement_failed_is_marked_ack_missing_and_outage(
    app_logs,
):  # AC12, EC21
    rig = Rig(SAVED)
    rig.speaker.fail_on = {ACK.text}
    await rig.call.start(CALL)
    await rig.say("My answer.")
    await rig.silence()

    [record] = timing_records(app_logs)
    assert record["ack_missing"] is True and record["outage"] is True
    assert record["submit_to_ack_audio_ms"] is None


async def test_the_record_flags_a_cut_short_question_and_a_completed_interview(
    app_logs,
):  # AC12, EC21
    rig = Rig(SpeakAfterSave(CLOSING, completed=True))
    rig.speaker.interrupted = {CLOSING}
    await rig.call.start(CALL)
    await rig.say("My last answer.")
    await rig.silence()

    [record] = timing_records(app_logs)
    assert (
        record["interrupted"] is True
        and record["completed"] is True
        and record["outage"] is False
    )


async def test_a_turn_that_ends_in_an_outage_event_writes_its_record_with_the_stages_reached(
    app_logs,
):  # AC12
    stages = TurnStages(prepare_ms=5, decide_ms=7)
    rig = await Rig(Outage("INTERVIEWER_UNAVAILABLE", stages=stages)).joined()
    await rig.say("My answer.")
    await rig.silence()

    [record] = timing_records(app_logs)
    assert record["outage"] is True and record["outcome"] == "Outage"
    assert (record["prepare_ms"], record["decide_ms"], record["write_ms"]) == (
        5,
        7,
        None,
    )


# --- AFP1: a drill's turns ---


async def test_a_drill_answer_turn_logs_the_marking_stage_and_the_time_to_the_tip_audio_and_no_text(
    app_logs,
):  # AC12
    stages = TurnStages(mark_ms=1200)
    tip_line = SpeakAfterSave(
        "Try showing how you would check it. Try again, or next question?",
        False,
        Q1,
        stages=stages,
    )
    rig = await Rig(tip_line).joined()
    rig.speaker.started_at = {ACK.text: 102.9, tip_line.text: 104.2}
    rig.wall_now = 100.5
    await rig.say("My secret answer about payments.", speech_ended_at=100.0)
    rig.wall_now = 102.5
    await rig.silence()

    [record] = timing_records(app_logs)
    assert record["kind"] == "answer" and record["ack_missing"] is False
    assert (record["mark_ms"], record["next_ms"], record["decide_ms"]) == (
        1200,
        None,
        None,
    )
    assert (
        record["speech_end_to_question_audio_ms"] == 4200
    )  # the tip is the first line spoken after the turn
    assert "secret answer" not in app_logs.text and "Try showing" not in app_logs.text


async def test_a_retry_or_next_reply_has_no_acknowledgement_and_is_logged_as_a_drill_choice(
    app_logs,
):  # AC12
    go_ahead = SpeakAfterSave(DRILL_GO_AHEAD_LINE, completed=False, question_id=Q1)
    rig = await Rig(go_ahead, ack=False).joined()
    await rig.say("Let me try again")
    await rig.silence()

    [record] = timing_records(app_logs)
    assert record["kind"] == "drill_choice" and record["ack_missing"] is False
    assert DRILL_GO_AHEAD_LINE in rig.speaker.texts() and rig.room.left == 0


async def test_speech_over_the_tip_is_the_next_reply_and_is_submitted_against_the_same_question():  # AFP1 EC14
    tip_line = SpeakAfterSave(
        "Try showing how you would check it. Try again, or next question?",
        completed=False,
        question_id=Q1,
    )
    rig = Rig(tip_line)
    rig.speaker.interrupted = {tip_line.text}  # LiveKit's barge-in stops the line
    rig.speaker.hold(tip_line.text)
    await rig.call.start(CALL)
    await rig.say("My first attempt at the answer.")
    await rig.silence()

    await rig.say("Try again")  # said over the tip, after the early window
    rig.speaker.release(tip_line.text)
    rig.turns.events = [
        SpeakAfterSave(DRILL_GO_AHEAD_LINE, completed=False, question_id=Q1)
    ]
    await rig.silence()

    assert rig.turns.submitted == [
        (Q1, "My first attempt at the answer."),
        (Q1, "Try again"),
    ]


async def test_the_closing_line_of_a_completed_drill_is_spoken_and_the_agent_leaves():  # AC9
    rig = await Rig(
        SpeakAfterSave(DRILL_CLOSING_LINE, completed=True), ack=False
    ).joined()

    await rig.say("next")
    await rig.silence()

    assert DRILL_CLOSING_LINE in rig.speaker.texts() and rig.room.left == 1

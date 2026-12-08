"""`InterviewCall`: the live agent's rules, with fake ports and a hand-advanced clock (U8b2a Step 5).

Seam: the controller's public methods (`start`, `on_user_text`, `on_user_speaking`, `on_disconnect`,
`on_speech_error`). LiveKit's own behaviour (the audio stopping, endpointing) is confirmed in the live run (Step 9).
"""

import asyncio
import uuid

import pytest

from app.modules.interviews.agent.interviews_agent_call import InterviewCall
from app.modules.interviews.constants.interviews_constants import (
    LIVE_OPENING_LINE,
    LIVE_OUTAGE_LINE,
)
from app.modules.interviews.services.interviews_live_turn_service import (
    Acknowledge,
    CallOpened,
    Outage,
    QuestionMoved,
    SpeakAfterSave,
)
from tests.fakes.fakes_live import FakeRoom, FakeSleep, FakeSpeaker, FakeTurns, settle

pytestmark = pytest.mark.anyio

SILENCE, DRAIN, EARLY = 2.0, 5.0, 2.0
Q1, Q2, Q3 = uuid.uuid4(), uuid.uuid4(), uuid.uuid4()
CALL = CallOpened(uuid.uuid4(), uuid.uuid4(), Q1, "Tell me about a project you led?")
ACK = Acknowledge("Got it.")
NEXT = "Thanks. What is your biggest strength?"
SAVED = SpeakAfterSave(NEXT, completed=False, question_id=Q2)
CLOSING = "That wraps up the interview. Thank you for your time."


class Rig:
    def __init__(self, *events, gate=None) -> None:
        self.speaker, self.room, self.sleep = FakeSpeaker(), FakeRoom(), FakeSleep()
        self.now = 0.0  # the call's clock, apart from the sleeps, so moving it fires no timer
        self.turns = FakeTurns(ACK, *events, gate=gate)
        self.call = InterviewCall(
            turns=self.turns,
            speaker=self.speaker,
            room=self.room,
            answer_silence_seconds=SILENCE,
            turn_drain_seconds=DRAIN,
            early_speech_seconds=EARLY,
            sleep=self.sleep,
            clock=lambda: self.now,
        )

    async def joined(self) -> Rig:
        await self.call.start(CALL)
        return self

    async def say(self, text: str, after: float = EARLY) -> None:
        """The candidate's text reaches the call `after` seconds after the last question line started."""
        self.now += after
        self.call.on_user_text(text)
        await settle()

    async def silence(self, seconds: float = SILENCE) -> None:
        await self.sleep.advance(seconds)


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
    rig.turns.events = [ACK, SpeakAfterSave("Next one?", completed=False, question_id=Q3)]

    await rig.say("Second answer.")
    await rig.silence()

    assert [q for q, _ in rig.turns.submitted] == [Q1, Q2]


async def test_a_lost_race_speaks_the_current_question_and_goes_on_from_it():  # EC9, AC9
    rig = await Rig(QuestionMoved("What did you learn?", completed=False, question_id=Q2)).joined()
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
    assert rig.room.left == 0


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


async def test_the_logs_of_a_turn_hold_counts_and_codes_never_the_text(app_logs):  # AC14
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
    rig.speaker.release(LIVE_OPENING_LINE)  # the opening line ends and the question starts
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
    rig = await Rig(SAVED).joined()  # the candidate heard "Hello, let's begin." a moment late and says "Speak up."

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

    await rig.say("Yeah.", after=0.3)  # the voice detector missed its start: only the arrival time is known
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

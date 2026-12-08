# Learn: the interviewer agent that runs a saved interview (U8b2a)

Status: built, unit-tested and run live by the maintainer (Step 9, 2026-12-07 and 2026-12-08). Check A (a whole
interview) passed. Check B (leave and rejoin) found five bugs over four rounds; all are fixed, and the last fix is covered
by unit tests only. Section 9 lists what is still open.

## 1. Why it exists
After U8f a candidate could open the call screen and talk to the throwaway U8a spike agent. That agent was not tied to
their interview: it took the test user's newest interview, treated every pause as a finished answer (so a thinking
pause or an interruption skipped to the next question), and a candidate who left and rejoined within minutes got no
agent at all, because a token's own dispatch only runs when the room is *created*. This slice replaces it with the real
interviewer: one that joins on every join, speaks the interview's current question, gathers an answer across pauses, and
saves each turn through the same service the typed interview uses, so a spoken interview is saved like a typed one.

## 2. What it is
Three parts, each testable alone:
- **Dispatch (API side).** Every successful `POST .../live-token` now also asks LiveKit to send the agent into that
  interview's room (`LiveKitAgentDispatcher.dispatch`, `realtime_livekit.py:73`). The token no longer carries a
  room-configuration dispatch, so there is one dispatch path.
- **The voice turn (`LiveTurnService`).** One spoken answer in, what to say out, built on `AnswerService.stream_answer`.
  It opens a call (`open_call`, `interviews_live_turn_service.py:109`) and runs one turn (`voice_turn`, `:130`).
- **The agent (`app/modules/interviews/agent/`).** `InterviewCall` holds every rule and knows nothing about LiveKit; a
  thin adapter (`interviews_agent_livekit.py`) feeds it text and speaking events and plays its lines; the worker
  (`interviews_agent_main.py`) wires one job per room.

## 3. When to use it
- The candidate clicks "Join live" for an interview in progress. A rejoin (leave, then join again) brings a new agent that
  speaks the *current* question.
- Not for a completed or abandoned interview: the agent says one fixed line to the owner and leaves, saving nothing.

### Start the worker
From the repo root, next to the API:

    uv run python -m app.modules.interviews.agent.interviews_agent_main dev

LiveKit prints that `dev` is deprecated in favour of `lk agent dev`; it still works in 1.9.1. The worker registers under
`LIVEKIT_AGENT_NAME` from `.env`, the same setting the API dispatches with, so they match as long as both read the same
`.env`. (The default is `cuewise-interviewer`; a `.env` left from U8f may still say `u8a-spike`: that works, it only has
to be the one name.) A missing LiveKit or Deepgram variable stops the start and names the variable, never its value.

## 4. How it works
**One live-token request, walked.** `LiveService.issue_token` (`interviews_live_service.py:37`) checks the owner and that
the interview is in progress, releases the DB read, then dispatches (`:51`) and only then signs. A failed dispatch is the
same generic 503 `LIVE_VOICE_UNAVAILABLE` as a failed token and returns no token, so nobody joins a room that has no agent.

**One join, walked** (`run_call`, `interviews_agent_main.py:68`):
1. Connect. If another interviewer agent is already in the room, leave without speaking (`other_interviewer_present`).
2. `open_call(room)` in a worker thread: the room name must be a UUID and the interview must exist and be in progress.
   Otherwise the agent leaves (a missing interview) or, when the interview exists but is not open, waits for its owner
   and says the fixed "no interview" line.
3. Wait for the owner (`wait_for_owner`, `LIVE_AGENT_OWNER_WAIT_SECONDS`, 60 s), then start the session with audio linked
   to the owner only (`room_options_for`): another participant's microphone is never transcribed.
4. `InterviewCall.start`: the opening line, then the question exactly as saved.

**One answer, walked** (`interviews_agent_call.py`):
- LiveKit hands each finished user turn to `InterviewerAgent.on_user_turn_completed`, which passes the text to the call
  and always raises `StopResponse`, so LiveKit never writes a reply (`interviews_agent_livekit.py:73`). We never use
  LiveKit's own LLM path. Every spoken line goes through `session.say`.
- `on_user_text` collects text and restarts our own silence timer (`LIVE_AGENT_ANSWER_SILENCE_SECONDS`, 2.0 s). While the
  candidate is still speaking the timer waits (`on_user_speaking`), so a long answer is not cut. When the silence
  passes, the gathered text is joined and submitted (`_after_silence`, `:136`).
- The turn runs in a task the call owns (`_run_turn`, `:147`): the acknowledgement ("Got it.") is spoken at once and
  cannot be interrupted; nothing the model wrote is spoken before `TurnSaved`; then the saved reaction and the next
  question are spoken, and *they* can be interrupted. Speech while the turn runs is discarded and only counted.

**Why a task we own.** In U8a an interrupted turn was cut off with the speech that carried it. Here a candidate who
talks over the question, or leaves, cannot cancel a save: the turn finishes or fails on its own, and on a leave the call
waits up to `LIVE_AGENT_TURN_DRAIN_SECONDS` (45 s) for it (`on_disconnect`, `:108`).

**Why our own silence timer, not LiveKit's endpointing.** The silence rule is then plain Python we can unit test (a test
moves a fake clock), it does not depend on LiveKit's turn-detection mode, and the later tuning slice (U8c) changes one
setting. LiveKit's endpointing stays at its defaults and only produces short turns; the call joins them.

**Why `on_user_turn_completed` + `say` and not the roadmap's `llm_node`.** The acknowledgement must be uninterruptible
and the question interruptible, and a turn must outlive an interruption. One streamed `llm_node` reply cannot do either.
The roadmap's intent (the agent only calls the voice turn) holds. This is a deliberate deviation in wording, recorded in
`plan.md`.

**The layer rule for `agent/`** (`tests/test_layers.py`, `CLAUDE.md`): an `agent/` file may import services,
`dependencies/` builders, schemas, constants, utils, `app/core`, `app/ai` and `livekit.agents` / `livekit.rtc`. It may
not import a repository, `livekit.plugins` (the Deepgram plugins come from `app/ai/speech/speech_live.py`), LangChain or
another vendor SDK.

## 5. What can go wrong
- **A thinking pause is not a finished answer**: two texts inside the silence become one submit
  (`test_two_texts_within_the_silence_are_submitted_as_one_answer_in_order`); a blank answer submits nothing
  (`test_a_blank_answer_submits_nothing_and_the_agent_keeps_listening`).
- **Speech over the question** is the start of the answer and submits nothing early
  (`test_speech_during_the_question_is_the_start_of_the_answer_and_submits_nothing_early`); speech over the *opening
  line* is discarded, so a stray "hi" is not saved as the first answer
  (`test_speech_during_the_opening_line_is_discarded_not_an_answer`).
- **Speech while a turn runs** is discarded and does not leak into the next answer
  (`test_speech_while_the_turn_runs_is_discarded_and_the_turn_is_saved_once`).
- **A draft the write step takes back is never heard**: `test_nothing_the_model_wrote_is_spoken_before_the_save_even_after_a_reset`.
- **Same acknowledgement twice**: `test_two_turns_in_a_row_never_use_the_same_acknowledgement`.
- **The question was answered in another tab** (`QUESTION_NOT_CURRENT`): the agent speaks the interview's current
  question, or its closing if it is now done, and saves nothing itself
  (`test_a_lost_race_speaks_the_current_question_and_saves_nothing_itself`).
- **The model or speech fails**: the fixed outage line, then the agent leaves; nothing partial is saved and the interview
  stays on its question, so a rejoin continues (`test_a_failing_model_is_the_outage_and_saves_nothing`,
  `test_an_outage_speaks_the_fixed_line_then_leaves`, `test_a_speech_error_is_the_outage_path_even_when_the_line_cannot_be_spoken`).
- **The candidate leaves**: gathered speech is dropped; a submitted turn is saved
  (`test_leaving_drops_gathered_speech_and_nothing_is_submitted`,
  `test_leaving_after_submitting_lets_the_turn_finish_and_says_nothing_after`,
  `test_a_turn_that_never_finishes_is_given_up_on_after_the_drain_time`).
- **A very long answer** is cut at a word boundary within 2000 characters and saved, not refused
  (`test_an_over_long_answer_is_cut_at_a_word_boundary_and_saved`).
- **An instruction hidden in speech** is answer text like a typed one: it reaches the turn unchanged
  (`test_the_answer_text_reaches_the_turn_unchanged_and_never_the_logs`).
- **Text in logs**: counts and codes only (`test_the_logs_of_a_turn_hold_counts_and_codes_never_the_text`).
- **A dispatch that fails or is slow**: 503, no token, no vendor text
  (`test_a_dispatch_failure_is_a_generic_503_without_a_token`,
  `test_a_client_error_is_the_dispatch_error_without_the_library_text`,
  `test_a_slow_client_times_out_as_the_dispatch_error`).
- **A second interviewer, a missing owner, a non-owner in the room**: `test_another_agent_in_the_room_is_detected_and_candidates_are_not`,
  `test_an_owner_who_joins_in_time_is_waited_for_and_one_who_does_not_is_not`, `test_room_audio_is_linked_to_the_owner_only_and_chat_input_is_off`.
- **A repository, plugin or LangChain import in `agent/`**: reported by the layer test
  (`test_an_agent_file_importing_a_repository_is_reported`, `test_an_agent_file_importing_a_plugin_langchain_or_another_vendor_sdk_is_reported`).
- **The candidate leaves and rejoins at once**: the old agent must be gone, or the new one takes it for "another
  interviewer" and leaves in silence. Leaving ends the job, once, after a submitted turn is saved
  (`test_leaving_ends_the_job_so_a_rejoin_does_not_find_a_silent_interviewer_in_the_room`,
  `test_the_job_ends_only_after_a_submitted_turn_is_saved`,
  `test_the_job_is_ended_once_however_many_times_the_call_is_told_the_candidate_left`).
- **A "hello?" before the question is heard** is not an answer, even when its transcript arrives after the question
  started (`test_speech_that_began_before_the_question_is_not_an_answer_even_when_its_text_arrives_later`,
  `test_speech_over_the_acknowledgement_is_not_an_answer_to_the_next_question`); speech that begins over the question still
  is one (`test_speech_that_began_over_the_question_is_still_the_start_of_the_answer`).

## 6. Try it yourself
1. Start the API and the worker. Start an interview, press "Join live". **Predict**: the worker logs a job starting within a
   few seconds, and you hear "Hello, let's begin." then your first question word for word.
2. Answer, stopping for about a second mid-sentence, then finish. **Predict**: one answer, not two (the silence is 2 s).
3. Talk over the question. **Predict**: it stops, nothing is submitted, and your words become the start of your answer.
4. Press Leave mid-interview and join again within a minute. **Predict**: a new agent speaks the *current* question.
5. Stop the worker mid-call. **Predict**: the call goes quiet, and nothing is saved for the turn in flight.

## 7. What surprised me
- **The plan was missing one fact:** after a saved turn the agent needs the next question's id to submit the next answer.
  `SpeakAfterSave` and `QuestionMoved` now carry it (without it the second answer would be rejected as
  `QUESTION_NOT_CURRENT`).
- **LiveKit's own gate matches our design:** while an uninterruptible line plays, LiveKit skips the user's turn before it
  calls `on_user_turn_completed` (`agent_activity.py`, source of 1.9.1); the speech is dropped there, and ours counts what
  reaches the call.
- **A test passed for the wrong reason.** My first mutation check (switching off the discard rule) did not fail the
  "speech while the turn runs" test, because the stray text was never submitted either way. The test now submits a fresh
  answer afterwards and checks it does not contain the stray text; the mutation then fails it.
- **The spike deletion had a data question.** `spikes/u8a/runs/` held 5 numeric timing files that git ignored. At the
  maintainer's choice they moved to `docs/features/u8a-livekit-spike/runs/`; the spike's `.env` was deleted after its
  keys were confirmed equal to the app's.
- **Measurements** (2026-12-07, `uv run pytest`): 2961 passed, 10 skipped before this slice; **3028 passed, 10 skipped**
  after (+67 tests). `uv run --with ruff ruff check app tests` clean. One unrelated flaky test
  (`test_a_valid_docx_gives_its_paragraphs_then_its_table`) failed once in a full run and passed on two reruns.
- **Worker start** (manual, once): the worker registered with LiveKit Cloud under the agent name from `.env` and was
  stopped after 25 s; no job ran.
- **The live run found two bugs the unit tests could not** (2026-12-07, worker log of the maintainer's run):
  1. *A silent agent blocked the rejoin.* `close_on_disconnect` closes the session but not the job, so the agent stayed in
     the room for 20 to 60 seconds. The next join's agent saw it, took it for "another interviewer" (the EC6 rule) and
     left without a word, and the call screen counted the leftover agent as the interviewer: "joined, but nobody is
     listening". Two rules that were each right (one agent per room; rejoin brings an agent) clashed through a state no
     test had: a closed session whose job was still alive. A fake room that only counts `leave()` calls could not show it.
  2. *"Yeah." and "Hello?" were saved as answers.* Said before the candidate had heard the question, they were submitted
     after the 2-second silence and the interview moved on. The fix is a timing rule, not a guess about meaning: each
     question line bumps a counter, speech remembers the counter when it began, and text from an older one is dropped. A
     minimum-length rule would have broken "No.", a real answer.
- **The retest (19:34 to 19:36) found two more things:**
  1. *The rejoin still failed, one step later.* Ending the job on leave worked (log: "interview call ended"), but ending
     takes 2 to 5 s (session close, report upload). A rejoin 15 to 20 s after the leave still met the old agent in the
     room, so the new agent left in silence (`live_agent_left other_interviewer`, 19:35:30 and 19:36:10). Fix: a new
     agent waits up to `LIVE_AGENT_PREDECESSOR_WAIT_SECONDS` (20 s) for the other agent to go
     (`wait_until_no_other_interviewer`), then leaves only if it is still there. EC6 (never two interviewers) holds.
  2. *"Yeah." was still saved as an answer at 19:35:15.* The voice detector sent no "speaking" event for it, so the epoch
     rule had nothing to compare. Fix: with no sign of when speech began, a transcript that arrives within
     `LIVE_AGENT_EARLY_SPEECH_SECONDS` (2 s) of a question starting is dropped. The same log shows the first fix working:
     "Hello?" at 19:34:43 was dropped, because its speech began before the question.
- **Retest 2 (20:01 to 20:03, five joins in one room):**
  - *The rejoin works.* Every rejoin got a new job that spoke "Hello, let's begin." and the current question, with no
    `live_agent_left`. The old agent's job ended 2 to 9 s after the candidate left, and a turn still running when the
    candidate left was saved first (`live_turn_done` came after the disconnect, then the job exited). A rejoin faster than
    5 s was not tried, so the new wait for the previous agent never ran.
  - *Two transcripts the candidate never said were saved as answers* ("Speak up." at 20:01:14 and "Speak" at 20:03:19,
    the second one ending the interview). The maintainer said nothing. Most likely it was echo: the microphone picked up
    "Hello, let's begin." from the speakers and speech-to-text heard "Speak". The same word arrived at the same moment in
    three joins. The voice detector put its start 0.1 to 0.2 s after the question line began, so the counter rule saw
    "began over the question" and kept it. Fix: speech that began within `LIVE_AGENT_EARLY_SPEECH_SECONDS` (2 s) of the
    question line starting is dropped, with or without a speaking event (one rule, `on_user_text`). This hides echo of
    the opening line only; echo of a later line could still be saved. The real fix is echo cancellation (client, U8c).
  - *A "Hello?" said at the end of the question was saved too (20:02:56).* By the rules it is an answer: it came after the
    question was heard. No rule can tell it from a short real answer; the user's wording decides, not the timing.
  - *Echo.* In the 20:02:37 join the voice detector reported 12.5 s of continuous speech while only the agent was talking,
    and LiveKit paused the opening line for a "false interruption". The candidate's microphone hears the speakers. Use
    headphones for live checks; echo handling is U8c (barge-in tuning).
  - *Slow model, twice:* the first decide call of two jobs took 7.8 s and 8.6 s (others 0.5 to 0.9 s). Latency is U8b2b.
- **Retest 3 (2026-12-08, 14:48 to 14:52, headphones, three joins in one room):**
  - *No junk answers.* Every saved answer was something the maintainer said. With headphones there was no echo.
  - *Leaving while the agent speaks works on our side.* In two joins the candidate left mid-question: the session closed,
    the report uploaded and the job exited 3.5 s later, with nothing saved. Each rejoin spoke the same current question.
  - *The client showed `DataStreamError: Room disconnected in the middle of receiving data`.* The agent streams the text
    of each line to the client while it speaks; leaving cuts that stream, and the client's reader throws. Next.js shows it
    in its dev overlay. The fix is in the client: catch that error in the transcription reader when the room disconnects.
  - *Speaking over the agent does not stop it.* LiveKit's adaptive interruption detector decides whether speech over the
    agent is a real interruption. At 14:48:46 it paused the question, got no words within 2 s, called it a false
    interruption and resumed. A "Hello?" over a later question (14:50:09) never triggered it. The speech was still kept
    and saved as the answer, as the spec asks. Making the agent stop for the candidate is barge-in tuning, U8c.
  - *Not exercised:* a rejoin faster than 5 s (rejoins were 12 s and 35 s after leaving), and leaving during "Got it.".
  - *Slow model again:* decide calls of 8.4 s and 5.6 s, a 7.9 s write. Latency is U8b2b.
- **Retest 4 (2026-12-08, 15:01 to 15:02, one room, four jobs):**
  - *Leaving during the turn works.* The candidate left at 15:01:23.5, right after "Thank you." The turn kept running,
    was saved at 15:01:31.7, and only then did the job leave the room (15:01:33.4).
  - *A rejoin 1.5 s after leaving works.* The new job (dispatched 15:01:25.0) waited for the old one to leave, about 8 s
    (`wait_until_no_other_interviewer`), then spoke the opening line and the next question, as saved by the drained turn.
  - *A second token request for the same join* (15:01:33.7, likely the call screen asking twice) got its own job. It
    waited the full 20 s, found the first agent still there, and left in silence (`live_agent_left other_interviewer`). EC6
    held: the candidate never heard two interviewers.
  - *Bug: an answer was submitted after the candidate left.* "Next question." arrived at 15:01:52.7 and the candidate left
    at 15:01:53.4. LiveKit only closes the session about 2 s after a participant leaves (15:01:55.5), so the call still
    thought the candidate was there. The 2 s silence ended at 15:01:54.7 and the answer was submitted. The acknowledgement
    then failed ("AgentSession is closing, cannot use say()"), so the call took the outage path. That path left the room
    straight away, while the turn was still saving until 15:02:06. A rejoin at 15:01:59.7 therefore found the room empty
    and read the interview before that save finished. Fix: the room's `participant_disconnected` event for the owner now
    reaches `on_disconnect` at once (`attach_events`), so gathered speech is dropped as the spec says (EC13).
  - *Echo cut a question short.* In the last join, "Speaker." (speech began 0.2 s after the opening line) was dropped by the
    early-speech rule, as designed. But LiveKit had already cut the question after "Can", because the transcript ended a
    user turn while the question played. The question was never repeated and the call waited in silence. Recorded for
    U8c (echo and barge-in), along with its root cause, echo.
- **Check A's numbers** (one whole interview, 3 questions, 7 messages saved, status `completed`): the acknowledgement
  played about 0.8 to 0.9 s after the answer was submitted; the model took 1.6 to 1.8 s to decide and write; a 293-character
  answer arrived as three LiveKit turns (one a late transcript LiveKit warned about) and was saved as one answer.
- No eval comparison: no prompt, model, retrieval or text-turn change.

### Eval log
None. This slice changes no prompt, model, retrieval or text-turn code (roadmap, U8b2 "Baseline").

## 8. Check your understanding
1. Why does the token request dispatch the agent *before* signing the token?
2. Why is a turn run in a task the call owns instead of inside LiveKit's reply generation?
3. A candidate says "hi" while the opening line plays. Why is it discarded, while the same word over the question is kept?
4. Why must `SpeakAfterSave` carry the next question's id?

<details><summary>Answers</summary>

1. A failed dispatch then gives a 503 and no token, so a candidate never joins a room that has no agent.
2. LiveKit cancels a reply when the user speaks or leaves. Our task finishes or fails on its own, so a save is never
   cut off, and the acknowledgement and the question can have different interruption settings.
3. Over the opening line, speech is a greeting, not an answer; the spec says only speech over the question starts the
   answer. Without the discard rule "hi" would be submitted as the first answer.
4. The next answer is submitted against the interview's current question; with the old id it would be rejected as
   `QUESTION_NOT_CURRENT`.

</details>

## 9. Go deeper / Still open
**Out of scope, decided by the maintainer (2026-12-07): the call screen never reaches feedback.** After a finished live
interview the screen shows "preparing feedback" for good. The interview is `completed` and every turn is saved, but no
feedback is ever requested: the typed flow learns the end from the stream's last event, and the live call screen is never
told. Landing on feedback is U8b2b (spec line 246). Whether opening the finished interview's feedback page directly works
was not tried in this run.

**Also open, for the worker's owner:**
- LiveKit's own DEBUG logs (`livekit.agents`, in `dev` mode) print what the candidate said and what the agent said
  (`lk.pii.*`). Our logs hold counts and codes only. Anywhere real people talk, run the worker at INFO.
- Every app log line inside the worker is followed by a harmless `opentelemetry.attributes` warning (LiveKit's tracing
  reads our structlog record). Cosmetic.
- One join (17:46:31) never played the opening line: LiveKit's voice detector reported the candidate speaking for 24
  seconds while the transcript held only "Hello?". Most likely echo (see section 7); not seen again with headphones.
- **Echo (U8c).** Without headphones the microphone hears the agent, and the transcript is saved as the candidate's
  speech ("Speak", "Speaker."). The 2 s early-speech rule hides echo of the opening line only. Echo can also end a user
  turn while the question plays, and LiveKit then cuts the question short ("Can") and it is never repeated.
- **Speaking over the agent does not stop it (U8c).** LiveKit's adaptive interruption detector often calls it a false
  interruption. The speech is still saved as the answer.
- **The outage path leaves the room before a running turn is saved.** A rejoin in that window reads the interview before
  the save lands. The owner-left fix removes the case seen live; the rarer TTS failure during a turn remains.
- **Client (`cuewise-fe`):** leaving while the agent speaks shows `DataStreamError: Room disconnected in the middle of
  receiving data` in the Next.js dev overlay. Catch it in the transcription reader. A second token request for one join
  (seen at 15:01:33) dispatches a spare agent that waits 20 s and leaves.

**Live run results (Step 9, `task.md` T26):**
- **AC1**: passed in part: a whole interview, start to finish, ended `completed` with all turns saved. Its feedback and
  report are the out-of-scope gap above.
- **AC13 / EC7**: passed (retests 2 to 4): a rejoin, even 1.5 s after leaving, gets a new agent that speaks the current
  question.
- The acknowledgement holds, and a turn submitted before the candidate leaves is saved before the job ends (retest 4).
  The thread executor waited for the drain (8 s), so `shutdown_process_timeout` (`turn_drain_seconds + 5`) was not
  reached.
- Speaking over the question does not stop the audio (see above, U8c). Our turn task is never cancelled by it.
- Not seen live: a Deepgram error (the outage path is unit-tested only).
- Per-turn latency, cost per minute and the free-tier limits are U8b2b, measured against U8a Run B (p50 3410 ms /
  p90 5301 ms). Decide calls of 5 to 9 s were seen several times. The silence (2.0 s) and barge-in tuning are U8c.
- The agent speaks the closing text and stays until the candidate leaves; leaving on its own and landing on feedback is
  U8b2b. Hosting the worker is out of scope (it runs locally).

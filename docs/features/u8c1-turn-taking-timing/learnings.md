# Learn: Turn-taking and timing in a live voice interview (U8c1)

**Concepts:** end-of-turn detection (endpointing), a wait phrase and a hold, a safety-net timer, restarting a spoken line instead of queueing it, counting events by listening to a library's log. **Status:** built and unit-tested on 2026-12-09 (full suite 3146 passed, 10 skipped); live run done 2026-12-09 except AC8 with a real voice over 10 turns (scripted best case: p50 692 ms).

## 1. Why it exists
Before this slice one setting, `LIVE_AGENT_ANSWER_SILENCE_SECONDS` (2.0 s), did two jobs badly:
- A candidate who paused 3 to 5 s mid-sentence had the first half submitted and the rest discarded.
- Every answer, finished or not, waited that 2.0 s on top of LiveKit's own end-of-turn wait. U8b2b measured speech end to acknowledgement audio at p50 2727 ms over 2 turns; 2018 ms of it was the silence (`docs/features/u8b2b-repeat-finish-measure/learnings.md`, section 7).
- A second "can you repeat that?" said while the first repeat played queued a second lead-in and question behind the first (review finding R3 in U8b2b).

## 2. What it is
The words decide when an answer ends. LiveKit's end-of-turn model reads the transcript so far: a sentence that sounds finished ends the turn after the shortest wait (0.3 s), one that sounds unfinished waits up to the longest (6.0 s). The agent's own silence stays as a knob but defaults to 0. A transcript that ends with a wait phrase ("let me think", "hold on") drops the phrase and holds up to 15 s. A repeat request stops the line that is playing and speaks the question once.

```
"I would check the logs, um..."  -> unfinished  -> LiveKit waits up to 6.0 s  -> answer continues
"I'd check the logs. Thanks."    -> finished    -> LiveKit waits 0.3 s        -> submitted at once
"I'd check the logs, let me think" -> phrase dropped, buffer kept -> hold up to 15 s
```

## 3. When to use it
| Do this | When | Why / limit |
|---|---|---|
| Let the end-of-turn model decide | Voice answers of unknown length | A fixed silence is wrong in both directions; the model costs nothing extra and falls back to the shortest wait on a timeout |
| Match wait phrases by text | A pause for thought the candidate announces | No LLM call; a false hold costs up to 15 s, never words |
| Restart a line by stopping it | A repeat request over a playing question | A queue gives two copies back to back |

**I'd revisit this when** the live run shows the end-of-turn model timing out often, or a finished sentence followed by a silent pause (EC1) is common enough to need a classifier.

## 4. How it works
| Option | Chosen? | Why |
|---|---|---|
| LiveKit `endpointing` fixed 0.3 / 6.0 s, our silence 0 | Yes | Fast after a finished sentence; a 5 s mid-sentence pause survives |
| Our own fixed silence near 5.5 s | No | Every acknowledgement about 6 s late |
| LiveKit `dynamic` endpointing | No | Learns per candidate; a hands-on test would measure its learning |
| Count timeouts from LiveKit's log warnings | Yes | The SDK (1.9.1) exposes no event for it |

One answer through the code:
1. LiveKit hands the finished transcript to `InterviewCall.on_user_text` (`app/modules/interviews/agent/interviews_agent_call.py:163`).
2. `split_wait_phrase` (`app/modules/interviews/utils/interviews_utils.py:429`) removes a trailing phrase; a one-word phrase ("wait") only counts as the whole transcript.
3. With no phrase, `_restart_timer(self._silence)` runs; `_submit_after` (`interviews_agent_call.py:256`) skips the sleep when the seconds are 0, so the answer is submitted at once.
4. With a phrase and text gathered, the hold (`wait_hold_seconds`) is the timer instead.
5. `on_user_speaking` (`interviews_agent_call.py:196`) pauses the timer while the candidate speaks. When speech stops with text gathered and no hold, the timer is the longest end-of-turn wait: the safety net for a continuation LiveKit has not delivered yet.
6. A repeat request reaches `_after_turn`: it starts a new question line, calls `Speaker.stop()` (`interviews_agent_call.py:352`), speaks the lead-in, and speaks the question only if no newer question line started meanwhile (`interviews_agent_call.py:357`).
7. `SessionSpeaker.stop` (`app/modules/interviews/agent/interviews_agent_livekit.py:146`) calls LiveKit's `AgentSession.interrupt()`, which also stops any line queued behind the current one.
8. `turn_handling_for` (`interviews_agent_livekit.py:39`) passes the two waits to LiveKit. `TurnDetectorFailures` (`interviews_agent_livekit.py:160`) counts the end-of-turn warnings of its own call thread, timeouts and fallbacks apart; `run_call` writes the counts into `live_call_usage` and `interviews_live_summary` prints them (`TurnTakingCounts`, `app/modules/interviews/tooling/reports/interviews_live_summary.py:50`).

## 5. What can go wrong
| Failure | What the user sees | What the code does | Proof (test name) |
|---|---|---|---|
| A finished sentence, then a silent thinking pause (EC1) | The answer ends; later words are discarded | Accepted limitation; counted as discarded speech | none: observed live |
| A phrase in the middle of an answer | Nothing changes | No hold | `test_a_phrase_in_the_middle_is_part_of_the_answer_and_starts_no_hold` |
| "weight", "waiting room", "then I would wait" | Nothing changes | Whole words only; one-word phrase only alone | `test_only_whole_words_match`, `test_wait_alone_matches_but_wait_at_the_end_of_an_answer_does_not` |
| A phrase with nothing gathered | The agent keeps listening | Nothing submitted, no hold | `test_a_phrase_with_nothing_gathered_submits_nothing_and_keeps_listening` |
| Candidate leaves during the hold | Nothing | Buffer dropped | `test_leaving_during_the_hold_submits_nothing` |
| Speech resumes before its text arrives | The answer is not cut early | The longest wait applies, not the silence | `test_speech_that_resumes_before_its_text_arrives_is_not_submitted_early`, `test_speech_that_stops_and_yields_no_text_cannot_strand_what_was_gathered` |
| A second repeat over the lead-in | One clean restart | The first repeat's question is skipped | `test_a_second_repeat_over_the_lead_in_does_not_leave_the_first_ones_question_to_follow` |
| A line that cannot be interrupted | Nothing | `stop` returns False | `test_stopping_a_line_that_cannot_be_interrupted_is_reported_not_raised` |
| LiveKit's end-of-turn model times out | LiveKit commits on the shortest wait | Counted, text never read | `test_the_timeout_counter_counts_both_end_of_turn_failures_and_ignores_other_warnings`, `test_the_timeout_counter_keeps_the_count_and_nothing_else` |

## 6. Try it yourself
1. Prediction: with `LIVE_AGENT_ANSWER_SILENCE_SECONDS=0` and a finished sentence, how long until "Okay, thanks." plays? Write a number, then run the worker at INFO and read `speech_end_to_ack_audio_ms` in `live_turn_timing`.
2. Say a 4 s pause mid-sentence. Prediction: not submitted early. Check `live_turn_submitted` fires once.
3. Say a full sentence then "let me think", stay silent 20 s. Prediction: submitted after about 15 s.
4. Ask for a repeat, then ask again while the question plays. Prediction: the question restarts once.

## 7. What surprised me
- Live run, 2026-12-09 (maintainer, real voice): **AC7: 0 of 10 answers cut early** (5 mid-sentence pauses, 5 wait phrases). EC1 and EC2 behaved as expected (a 3 s pause after a finished sentence ends the answer; a pause beyond 6 s mid-sentence ends it at the wait).
- **AC8, scripted best case** (`tests/live/live_caller.py b`, 2026-12-09, 10 synthetic finished sentences in 2 calls, summary command `--since 2026-12-09T12:45`): 10 turns logged, **9 measured**, 1 left out (outage; no acknowledgement audio; cause not looked into). Speech end to acknowledgement audio **p50 692 ms / p90 797 ms**, against U8b2b's p50 of 2727 ms and the 1.5 s target: met, and the 2 s silence wait is gone. Submitted to acknowledgement audio 268 / 283 ms (U8b2b 193 ms live). Speech end to STT final 424 / 520 ms. Speech end to question audio 2528 / 5306 ms; that tail is the LLM (decide p90 3369 ms, write p50 987 ms), not U8c1. Wait phrases 0, repeat restarts 0, end-of-turn model timeouts 0. The script's own timer read p50 1.1 s / p90 1.2 s (it adds a 200 ms audio queue and the network, about ±0.3 s); the log numbers are the record.
- **AC8, real voice: not measured as the planned 10 turns.** Only three short answers by voice ("Next question.", "I don't know.", "Next question."), speech end to acknowledgement audio **6207, 1140 and 2888 ms**. This is not a valid sample (3 turns, all short and vague), and the p50 (2888 ms) would not beat U8b2b. Causes seen in the worker log: the first turn scored 0.267 on the end-of-turn model (threshold 0.357), so it waited the full 6.0 s maximum (`endpointing_delay 6.0`; the turn committed exactly 6.0 s after the last speech); the third turn waited only 0.3 s, but Deepgram's final transcript came 2.7 s after the speech (`transcript_delay 2.70`; the same phrase took 2.74 s the first time, a one-line answer "I don't know." took 0.96 s; cause unknown). Submit to acknowledgement was 180 to 197 ms on all three. The clean synthetic voice can't show either effect, so 692 ms is a best case and not the number a person will see.
- Reading AC8: the 1.5 s target holds from the moment the agent decides the answer has ended (about 0.2 to 0.3 s) and in the best case (0.7 s). A real voice can still be slow in two ways: a short or vague answer can hold to the 6.0 s maximum, and Deepgram's final transcript can be late. p90 over 10 turns is coarse. **Open:** 10 normal full-sentence answers by voice.
- AC9, the R3 cause: **no cause is named, because the slow case did not reproduce, and that is the reason no fix for the delay is needed.** In a scripted run (`tests/live/live_caller.py c`, synthetic "can you repeat that?" after 30 s idle) the first repeat's reply began 1.1 s after the request, against U8b2b's 11 s. The other half of R3 (a second request queued its own lead-in and question) is fixed by the restart rule: the double repeat gave one restart by audio (agent speech after it 8.1 s, after a single repeat 7.8 s).
- Why `repeat_restarts` read 0 while three `live_repeat` events were logged (explained in `/review-feature`, R5): the repeat request is itself speech over the question, so LiveKit's barge-in (`interruption.min_words` 1) stops the line first, and by the time the repeat turn calls `stop()` nothing is playing. The count now also counts a line already cut short (`InterviewCall._line_cut_short`, set in `_speak`); `test_a_repeat_over_a_question_barge_in_already_stopped_counts_as_a_restart` covers it. Lesson: when a library already reacts to the same event, a counter placed after it sees nothing.
- The review found three more LiveKit facts worth knowing (all fixed, with tests): LiveKit sets the user "away" after 15 s of silence on both sides (`user_away_timeout`), which our code took for speech ending and so restarted the 15 s hold (R3); one cloud end-of-turn timeout logs two warnings, a timeout and then the fallback to the local model, so they are now counted apart (`turn_detector_timeouts`, `turn_detector_fallbacks`; R2); and the worker runs calls as threads, so a handler on the shared `livekit.agents` logger counts only its own thread (R1). Filler before a wait phrase ("Hmm, give me a second", "Oh wait") now gathers nothing (R4, R6, `LIVE_FILLER_WORDS`).
- The scripted caller was wrong about part (a): it reported 9 of 10 answers cut early, where the same test by voice held. The log showed each turn submitted about 0.4 s after speech ended. Synthetic half-sentence clips look finished to the end-of-turn logic (a full stop is added; the 0.3 s gap between clips equals the 0.3 s minimum delay), so the tool can't test holds. Clean synthetic speech is not a stand-in for a person for turn-taking.
- A mutation check during the build: removing the "a newer question line speaks it" guard in `_after_turn` made `test_a_second_repeat_over_the_lead_in_does_not_leave_the_first_ones_question_to_follow` fail, so that test does cover the guard.
- A test that waits on a held fake line never returns when the code under test lacks `stop()`: the first red run of Step 4 hung instead of failing.
- Known edge: the safety net (6.0 s) and LiveKit's own longest wait (6.0 s) are equal, so a continuation delivered right at LiveKit's full wait can lose that race and be discarded. It only applies with `LIVE_AGENT_ANSWER_SILENCE_SECONDS` above 0; at the default 0 the safety net is never reached.

## 8. Check your understanding
1. Why does the silence default to 0 instead of being deleted?
2. When does a one-word phrase like "wait" count, and why only then?
3. How do you count a LiveKit timeout without reading what was said?
4. What happens to a second repeat request that arrives while "Sure." is still playing?

<details>
<summary>Reference answers (write yours first)</summary>

1. It stays as a knob: if the end-of-turn model cuts answers short in the live run, a small extra silence can be set without a code change, and the existing call tests keep working.
2. Only as the whole transcript. "then I would wait" is an answer; a false hold costs time, never words.
3. A logging handler on `livekit.agents` matches the fixed message text (`record.msg`) and keeps one integer. It never reads the arguments.
4. It starts a new question line, stops "Sure." (and anything queued), speaks its own lead-in and question once; the first repeat sees a newer question line and skips its question.

</details>

## 9. Go deeper / Still open
- Spec: `docs/features/u8c1-turn-taking-timing/spec.md`; plan: `docs/features/u8c1-turn-taking-timing/plan.md`; task: `docs/features/u8c1-turn-taking-timing/task.md`.
- Next: U8c2 (barge-in counting, headphones line and check), U8c3 (fallback to the old voice flow).
- Not done yet: AC8 with a real voice, 10 full-sentence answers (section 7). Worth a look: why a short first answer scores low on the end-of-turn model and holds for 6 s, why Deepgram's final transcript for a short phrase took 2.7 s, and the one outage turn in the scripted run.
- The live run needs `LIVE_AGENT_ANSWER_SILENCE_SECONDS=0` in `.env` (it said 2.0 before the run and would override the new default).

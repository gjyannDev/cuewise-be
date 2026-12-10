# Feature: U8c1 — Turn-taking and timing

## Problem
The live interviewer (U8b2a, U8b2b) decides an answer has ended with a fixed silence, and that one setting hurts in two
directions at once:
- **Thinking pauses are cut off.** A candidate who pauses for 3 to 5 s mid-answer ("I would start by... um... checking
  the logs") has the first half submitted once 2.0 s of silence pass (`LIVE_AGENT_ANSWER_SILENCE_SECONDS`). The rest of
  the answer is discarded while the turn runs, so half an answer is judged.
- **Every acknowledgement is slow.** The same 2.0 s runs after every answer, finished or not, on top of LiveKit's own
  end-of-turn wait. U8b2b measured speech end to the acknowledgement's audio at p50 2727 ms against the 1.5 s target;
  2018 ms of it is that silence (U8b2b learnings, section 7). After the silence, the acknowledgement plays in 193 ms.
- **The repeat path overlaps (U8b2b review finding R3).** A second "can you repeat that?" said while the first repeat
  was playing queued its own lead-in and question behind the first (submit to audio 9686 ms), and the first repeat's
  lead-in played about 11 s after submit, right after a new Deepgram TTS WebSocket opened. Not diagnosed.
- **LiveKit's cloud end-of-turn model timed out once** (`eot prediction timed out`, fallback to the local model), and
  nothing counts how often.

## Goal
In a live interview, a thinking pause mid-sentence, or after the candidate says "let me think", does not end the answer.
A finished answer is acknowledged without the extra 2.0 s. A repeat request never queues a second copy of the question.
Checked by a 10-answer hands-on test (none submitted early), 10 measured turns after the change, and unit tests for
every rule.

## Project Conventions
- Rules consulted: `CLAUDE.md` (repo), `docs/ai-engineering-upgrade-path.md` (U8c, "Decided for U8c", U8c1, "Decided
  for U8b2", "Decided for U8b2b"), `docs/features/u8b2b-repeat-finish-measure/learnings.md` (sections 7 and 9),
  `docs/features/u8b2a-agent-saved-interview/` (answer gathering, the early-speech rule).
- Constraints they impose:
  - **Layers**: the call's rules stay in `InterviewCall` (`agent/interviews_agent_call.py`, no LiveKit in it); the
    LiveKit adapter (`interviews_agent_livekit.py`) only translates events and settings. The repeat check stays in the
    voice turn (`LiveTurnService`). `tests/test_layers.py` keeps `agent/` free of repositories, Deepgram plugins and
    LangChain.
  - **Settings live with their owner**: the new waits are fields of `LiveAgentSettings`
    (`constants/interviews_config.py`, prefix `LIVE_AGENT_`), with `.env.example` kept in step (a test compares them).
    The app's startup stops on an unknown key in `.env`, so a removed setting must also leave the maintainer's `.env`.
  - **Phrases are data**: the wait phrases live in `app/modules/interviews/constants/`, English only, next to the
    repeat phrases. No LLM call decides a wait or a repeat.
  - **Privacy**: logs, timing records and the live summary hold numbers, counts and codes only, never what was said.
    Measurement runs keep the worker at INFO (LiveKit's DEBUG prints transcripts).
  - **LiveKit facts come from the installed SDK** (1.9.1, `livekit/agents/voice/turn.py`), not memory; `lk docs` is
    blocked in the shell.
  - **No eval run**: no prompt, model, retrieval or text-turn change. The comparison is the live timing numbers.
  - **Tests**: speech, room and clock are faked (`tests/fakes/fakes_live.py`); the hands-on test and the 10 turns are the
    maintainer's live run. Claude does not launch real-model runs.
  - **Dependencies**: none new.
  - **Commits**: none; the maintainer commits.

### What the code already shows (graphify, reads, SDK source)
- LiveKit decides when the candidate's turn ends (`on_user_turn_completed` hands the finished transcript to
  `InterviewCall.on_user_text`), and then the call's own timer adds `answer_silence_seconds` (2.0) before submitting.
  Two waits in a row.
- `AgentSession` is built with `turn_handling` = preemptive generation off and `interruption.min_words` only: no
  `turn_detection` and no `endpointing`, so LiveKit's defaults apply. SDK 1.9.1: `EndpointingOptions` has `mode`
  (`fixed` or `dynamic`), `min_delay` (default 0.5 s) and `max_delay` (default 3.0 s; 0.3 / 2.5 with a streaming
  detector). The cloud turn detector seen in the logs falls back to a local model on a timeout.
- Speech while a turn runs (`_State.turn_running`) is discarded and counted (`_discarded`); a continuation after an
  early submit is lost the same way.
- The repeat path: `_after_turn` sets `listening`, speaks `LIVE_REPEAT_LEAD_IN` ("Sure."), and if the lead-in was not
  `None`, speaks the question. Speech over that question is gathered as the next answer, so a second repeat request is
  submitted, runs as a repeat, and its `session.say` calls queue behind the line still playing.
- `is_repeat_request` (`utils/interviews_utils.py`): lowercase, strip punctuation, at most `LIVE_REPEAT_MAX_WORDS` (8)
  words, phrase match on word boundaries.
- `live_turn_timing` already records `speech_end_to_stt_ms`, `stt_to_submit_ms`, `submit_to_ack_audio_ms` and
  `speech_end_to_ack_audio_ms`; `interviews_live_summary` turns them into p50 / p90.

## User Flow
1. The candidate is in a live call and the question has played.
2. They start answering, pause mid-sentence for a few seconds to think, and carry on. The agent keeps listening.
3. Or they finish a sentence and say "let me think". The agent keeps listening, up to 15 s of silence.
4. They finish the answer. The agent says its acknowledgement soon after ("Okay, thanks."), then the next question.
5. They say "can you repeat that?" over a question. The question stops and is spoken again from the start, once. Asking
   again while it plays restarts it again; two copies never play one after the other.

## Requirements

### Functional
- **FR1 — The words decide when an answer ends.** LiveKit's end-of-turn model judges whether the candidate's speech
  sounds finished: it waits longer when the sentence sounds unfinished and ends quickly after a finished one. The agent's
  own fixed silence (2.0 s) no longer runs on top of a finished answer. The waits (the shortest and the longest) are
  settings in `LiveAgentSettings`; the longest covers a 5 s pause mid-sentence.
- **FR2 — Wait phrases.** A transcript that **ends** with a wait phrase ("let me think", "wait", "give me a moment", and
  similar, kept as data) has the phrase removed; the words before it are kept as part of the answer. The agent then holds
  for up to `LIVE_AGENT_WAIT_HOLD_SECONDS` (default 15) of silence before submitting what was gathered. New speech during
  the hold is part of the same answer, and that answer then ends as in FR1. Matching ignores case and punctuation and
  works on whole words.
- **FR3 — A repeat never queues.** A repeat request said while a question line is playing (including a question being
  repeated) stops that line, and the question is spoken from the start, once. At most one question line is ever queued
  or playing. The repeated question is still the saved question, word for word (U8b2b rule).
- **FR4 — The lead-in cut short.** If the candidate speaks over the repeat lead-in, the question is still spoken
  (today's behaviour, now a tested rule).
- **FR5 — R3 diagnosed.** The cause of the 11 s first-repeat delay (a TTS reconnect after an idle socket, queued `say`
  calls, or something else) is found from a live run and written down, with the fix or the reason none is needed.
- **FR6 — Counted, never transcribed.** Per call, the worker logs how many wait phrases were heard, how many repeat
  restarts happened, and how many times LiveKit's end-of-turn model timed out. The live summary prints them next to the
  existing counts.
- **FR7 — Measured.** After the change, at least 10 measured turns (reduced from 20 on 2026-12-09 at the maintainer's request; p90 over 10 turns is a coarse number) in the U8b2b setup (same LLM model, a
  job-description-only interview, headphones) give p50 and p90 of submit to acknowledgement audio and of speech end to
  acknowledgement audio, written next to U8b2b's numbers. If the maintainer runs U8b2b's 20-turn session (R1) first,
  that is the baseline instead.

### Non-Functional
- **Latency**: the target is speech end to acknowledgement audio p50 ≤ 1.5 s, recorded with its cause if missed; it does
  not block the slice. Not cutting off a thinking pause wins when the two clash (decided 2026-12-09). Submit to
  acknowledgement audio stays at or below U8b2b's (193 ms p50), give or take noise.
- **Privacy**: no transcript text in any log line, timing record or summary; the wait phrases are matched in memory and
  only counted.
- **Reliability**: an end-of-turn model timeout never stops the call; LiveKit's fallback carries on and it is counted.

## UX Requirements
- No screen change: U8f's status line and captions already show listening, thinking and speaking.
- A repeated question sounds like one clean restart, never two overlapping or back-to-back copies.

## Constraints
- LiveKit Agents 1.9.1 as installed; the end-of-turn model and its options are whatever that version provides (verify
  in the SDK during planning, not from memory).
- Headphones are required for the app (decided 2026-12-09), so the hands-on test runs with a headset; no echo handling.
- English only, like every spoken line.
- `LIVE_AGENT_ANSWER_SILENCE_SECONDS` stays as an optional extra wait with default 0 (decided in `/create-plan`,
  2026-12-09); the maintainer's `.env` sets it to 2.0 today and must change it to 0, or the old wait stays.

## Blockers
- None. Which end-of-turn model the session uses today, and how a model timeout reaches our code so it can be counted,
  are planning questions answered from the SDK source.

## Edge Cases
- **EC1:** a finished sentence, then a silent 3 s thinking pause with no wait phrase -> the answer ends (accepted
  limitation, decided 2026-12-09); speech after the submit is discarded and counted, as today.
- **EC2:** a pause mid-sentence longer than the longest wait -> the answer ends at the longest wait.
- **EC3:** a wait phrase alone, with nothing gathered yet -> nothing is submitted; the agent keeps listening with no
  hold limit, as it does before any answer.
- **EC4:** a wait phrase, then 15 s of silence -> what was gathered before the phrase is submitted as the answer.
- **EC5:** a wait phrase in the middle of a transcript ("let me think, I'd use Redis") -> it is part of the answer; no
  hold.
- **EC6:** a word that only contains a phrase ("weight", "waiting room") -> no match.
- **EC7:** a wait phrase said over the question -> the question stops (barge-in, as today), the phrase is dropped, and
  with nothing gathered the agent keeps listening (EC3).
- **EC8:** the candidate leaves during the 15 s hold -> the gathered speech is dropped, as on any leave.
- **EC9:** two repeat requests in quick succession over the question -> the question restarts each time; at no moment
  are two question lines queued or playing.
- **EC10:** a repeat request said within the early-speech window of a question line -> dropped, as today (U8b2a rule
  wins).
- **EC11:** a repeat request while an answer turn runs (acknowledgement playing, decide or write running) -> discarded
  and counted, as today.
- **EC12:** the candidate speaks over the lead-in "Sure." -> the question is still spoken (FR4).
- **EC13:** LiveKit's cloud end-of-turn model times out -> the turn carries on with LiveKit's fallback, and the call's
  timeout count goes up (assumption — verify the fallback and how the timeout surfaces, in the SDK).
- **EC14:** a transcript that is a repeat request and ends with a wait phrase ("repeat that... let me think") -> the
  wait phrase is dropped, the hold applies, and the rest is then checked as a repeat request as usual.
- **EC15:** speech after the closing line of a completed interview -> ignored, as today.

## Acceptance Criteria
- [ ] **AC1:** a test shows the session's turn handling turns on LiveKit's end-of-turn waits from `LiveAgentSettings`
  (shortest and longest), with preemptive generation still off and `interruption.min_words` unchanged.
- [ ] **AC2:** a test shows a finished transcript is submitted without the old 2.0 s silence on top (fake clock).
- [ ] **AC3:** tests show a transcript ending with a wait phrase keeps the words before it, drops the phrase, holds up
  to the configured 15 s, and submits after it (EC4); speech during the hold joins the same answer; a phrase in the middle
  is part of the answer (EC5); a word containing a phrase does not match (EC6).
- [ ] **AC4:** a test shows a wait phrase with nothing gathered submits nothing and keeps listening (EC3, EC7).
- [ ] **AC5:** tests with a fake speaker show a repeat request over a playing question stops it and speaks the question
  once from the start, and two quick requests never leave two question lines queued (EC9).
- [ ] **AC6:** a test shows the question is still spoken after a lead-in that was cut short (EC12).
- [ ] **AC7:** the hands-on test, with headphones: 5 answers with a 3 to 5 s pause mid-sentence and 5 that say a wait
  phrase after a full sentence and then pause 3 to 5 s. None is submitted early; the count is written in the learnings.
- [ ] **AC8:** at least 10 measured turns after the change: p50 and p90 of submit to acknowledgement audio and speech end
  to acknowledgement audio, written in the learnings next to U8b2b's numbers (or R1's, if run first), against the 1.5 s
  target.
- [ ] **AC9:** the learnings name the R3 cause, with the fix or the reason none is needed.
- [ ] **AC10:** a test shows the live summary prints the wait-phrase, repeat-restart and end-of-turn-timeout counts per
  call; tests show none of the new log lines carry transcript text.
- [ ] **AC11:** `.env.example` matches the settings (the existing test passes); `uv run pytest`, ruff and
  `tests/test_layers.py` pass.

## Out of Scope
- Clarification requests ("what do you mean by...?"): after the MVP; they need an LLM to tell them from an answer.
- An LLM classifier for wait or repeat phrasings: missed phrasings are added to the lists from real calls.
- Merging speech that arrives after an early submit into the running turn (EC1): it would change the turn while it is
  being judged.
- Barge-in counting, the headphones line and the headphones check (U8c2); the fallback to the old voice flow (U8c3).
- Echo handling or speaker support: headphones are required.
- A 20-turn "before" run on today's settings (decided 2026-12-09: after only).
- U8b2b's R1 run and the Windows resampler crash: they stay with U8b2b.

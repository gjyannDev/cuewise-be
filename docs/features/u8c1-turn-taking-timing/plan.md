# Implementation Plan: U8c1 — Turn-taking and timing

## Overview
Let LiveKit's end-of-turn model decide when an answer ends (longer wait when the sentence sounds unfinished, no 2.0 s on
top), hold up to 15 s after a wait phrase, make a repeat request restart the question instead of queueing a copy, count
wait phrases, repeat restarts and end-of-turn model timeouts per call, then measure it live.

## Architecture & Design
Three places change, each in its existing layer. `turn_handling_for` (LiveKit adapter) passes new endpointing settings to
the `AgentSession`. `InterviewCall` (pure rules, no LiveKit) gets the wait-phrase hold, the zero default silence, the
repeat restart through a new `Speaker.stop()`, and per-call counts. The worker (`interviews_agent_main.run_call`)
attaches a small logging handler that counts LiveKit's end-of-turn timeout warnings and writes every count into the
existing `live_call_usage` line, which `interviews_live_summary` already reads. The wait phrases are data next to the
repeat phrases, matched by a pure helper next to `is_repeat_request`.

## Approaches Considered
Spec.md settled the core approach (FR1: the words decide; FR3: restart once). The planning round settled the rest.

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. LiveKit end-of-turn decides (`endpointing` 0.3 / 6.0 s, fixed); our silence kept as a setting with default 0 | Fast after a finished sentence; a 5 s mid-sentence pause survives; one knob left if the model misbehaves; existing call tests keep working | **Yes** — spec FR1, maintainer's grilling answers (2026-12-09) |
| B. Our own fixed silence raised to about 5.5 s | Simple, testable, but every acknowledgement about 6 s late | No — rejected in `/feature` |
| C. LiveKit `dynamic` endpointing | Learns per candidate; hard to test and the hands-on test would measure LiveKit's learning | No — grilling answer |
| Timeouts counted by a handler on LiveKit's `livekit.agents` logger | LiveKit exposes the timeout only as a log warning (`audio_recognition.py` "eot prediction timed out, committing without a prediction"; `inference/eot/base.py` "cloud turn detector failed ... falling back to local mini model"); no event to subscribe to | **Yes** — the only hook in SDK 1.9.1; grilling answer |
| Repeat while a line plays: stop the line, then lead-in + question | Matches FR3; needs `Speaker.stop()` (LiveKit `AgentSession.interrupt()`) | **Yes** — spec FR3; "ignore" was rejected in `/feature` |

## Spec Requirements -> Implementation
- FR1 (the words decide) -> Steps 1, 3
- FR2 (wait phrases, 15 s hold) -> Steps 2, 3
- FR3 (a repeat never queues) -> Step 4
- FR4 (lead-in cut short, question still spoken) -> Step 4
- FR5 (R3 diagnosed) -> Step 7
- FR6 (counted, never transcribed) -> Steps 5, 6
- FR7 (measured, 10 turns) -> Step 7
- Non-functional (latency target, privacy, reliability) -> Steps 5, 7

## Implementation Steps
Checkpoint interval: none (medium plan; Step 7 is the maintainer's live run and pauses by nature)

1. **Settings and end-of-turn waits.** In `LiveAgentSettings`: `answer_silence_seconds` default 0 and allowed ≥ 0 (now an
   optional extra wait after LiveKit's end of turn; the comment says so); new `end_of_turn_min_delay_seconds` (0.3) and
   `end_of_turn_max_delay_seconds` (6.0), each > 0, with a model validator refusing min > max; new `wait_hold_seconds`
   (15, > 0). `turn_handling_for` adds `endpointing` = fixed mode with those two delays; preemptive generation stays
   off and `interruption.min_words` unchanged. `.env.example`: the silence line becomes 0 with the new meaning, the
   three new keys added with one-line comments, in the live agent group. Update the env contract and config tests for
   the new keys and defaults.
   Files: `app/modules/interviews/constants/interviews_config.py`, `app/modules/interviews/agent/interviews_agent_livekit.py`,
   `.env.example`, `tests/modules/interviews/constants/test_interviews_config.py`, `tests/test_env_contract.py`,
   `tests/modules/interviews/agent/test_agent_livekit.py`.
   Seam (user-confirmed): `turn_handling_for(settings)`; `LiveAgentSettings` defaults and validation.
   Slices: (a) the endpointing dict carries the two delays in fixed mode (AC1); (b) preemptive off and min_words unchanged
   (AC1); (c) defaults 0 / 0.3 / 6.0 / 15 and min > max refused; (d) `.env.example` names match (AC11).
   Verify: `uv run pytest tests/modules/interviews/constants tests/test_env_contract.py tests/modules/interviews/agent/test_agent_livekit.py` + gate commands — Test: first

2. **Wait phrases as data and a matcher.** `LIVE_WAIT_PHRASES` in `interviews_constants.py` next to the repeat phrases
   (English, with a comment on the cost of a false hold: up to 15 s of waiting, never lost words). Multi-word phrases
   ("let me think", "let me think about that", "give me a moment", "give me a second", "one moment", "hold on", "hang
   on", "just a moment", "just a second") match at the **end** of a transcript; one-word phrases ("wait") only when the
   whole transcript is that word, so "then I would wait" stays an answer. Public helper `split_wait_phrase(text)` in
   `interviews_utils.py` returns the text before the phrase (original wording, trailing punctuation trimmed) and whether
   a phrase matched; it reuses `_plain_words` for case, punctuation and whole-word matching.
   Files: `app/modules/interviews/constants/interviews_constants.py`, `app/modules/interviews/utils/interviews_utils.py`,
   `tests/modules/interviews/utils/test_live_wait.py` (new).
   Seam (user-confirmed): `split_wait_phrase(text)`.
   Slices: (a) a phrase at the end is removed and the rest kept (FR2); (b) a phrase in the middle is no match (EC5);
   (c) case and punctuation ignored ("Let me THINK..."); (d) whole words only, "weight" and "waiting room" no match
   (EC6); (e) "wait" alone matches, "then I would wait" does not; (f) the phrase alone gives empty kept text (EC3).
   Verify: `uv run pytest tests/modules/interviews/utils` + gate commands — Test: first

3. **Answer gathering with the hold.** In `InterviewCall`: a transcript is passed through `split_wait_phrase`; kept text
   joins the buffer; a matched phrase is counted and, if the buffer is not empty, starts the hold (`wait_hold_seconds`,
   new constructor argument). A transcript without a phrase ends the hold, and the answer is submitted after
   `answer_silence_seconds` (0 means at once, without a sleep). While holding, speech pauses the timer and its stop
   restarts the hold. Outside the hold, speech that stops with a buffer restarts the timer with the longest end-of-turn
   wait as a safety net (new constructor argument), so a continuation that LiveKit has not delivered yet is never
   submitted early and speech that yields no text can't strand the buffer; the text that follows restarts the normal
   wait. A phrase with an empty buffer submits nothing and holds nothing (EC3, EC7). Leaving drops the buffer and the
   hold (EC8). The repeat check stays in `LiveTurnService`, so "repeat that... let me think" holds, then goes to the
   voice turn as "repeat that" (EC14). `run_call` passes the new settings.
   Files: `app/modules/interviews/agent/interviews_agent_call.py`, `app/modules/interviews/agent/interviews_agent_main.py`,
   `tests/modules/interviews/agent/test_agent_call.py` (Rig gains the hold and the safety-net wait).
   Seam (user-confirmed): `InterviewCall` public methods (`start`, `on_user_text`, `on_user_speaking`, `on_disconnect`)
   with `tests/fakes/fakes_live.py`.
   Slices: (a) silence 0 submits a finished transcript with no wait (AC2); (b) a phrase at the end drops the phrase,
   keeps the rest and submits only after 15 s (AC3, EC4); (c) speech during the hold joins the same answer (AC3);
   (d) a phrase with nothing gathered submits nothing and keeps listening (AC4, EC3); (e) a phrase over the question
   behaves like (d) (EC7); (f) leaving during the hold submits nothing (EC8); (g) "repeat that... let me think" reaches
   the voice turn as "repeat that" after the hold (EC14); (h) speech that resumes before its text arrives is not
   submitted early (plan-derived); (i) existing gathering, early-speech and discard tests still pass (EC10, EC11, EC15).
   Verify: `uv run pytest tests/modules/interviews/agent/test_agent_call.py` + gate commands — Test: first

4. **A repeat restarts the question, never queues.** `Speaker` gains `async stop() -> bool` (True when a line was
   playing and was stopped). On `RepeatRequested`, `_after_turn` calls `stop()` first; a True result counts one repeat
   restart. Then the lead-in, then the question, which is still spoken when the lead-in was cut short (FR4, a named
   test now). `SessionSpeaker.stop` interrupts LiveKit's current speech (`AgentSession.current_speech`,
   `AgentSession.interrupt()`, awaited) when there is one that allows interruptions; a `RuntimeError` (a line that
   can't be interrupted) is caught and reported as False. `FakeSpeaker` gains `stop()`: it releases a held line, marks it
   interrupted, and records the stop.
   Files: `app/modules/interviews/agent/interviews_agent_call.py`, `app/modules/interviews/agent/interviews_agent_livekit.py`,
   `tests/fakes/fakes_live.py`, `tests/modules/interviews/agent/test_agent_call.py`,
   `tests/modules/interviews/agent/test_agent_livekit.py`.
   Seam (user-confirmed): `InterviewCall` with `FakeSpeaker`; `SessionSpeaker` over a minimal fake session (as the
   existing adapter tests do).
   Slices: (a) a repeat over a playing question stops it, then lead-in + question once (AC5); (b) two quick repeats:
   at no point two question lines waiting, the question spoken from the start each time (AC5, EC9); (c) the lead-in cut
   short, the question still spoken (AC6, EC12); (d) a repeat inside the early-speech window or during a running turn is
   still dropped (EC10, EC11); (e) `SessionSpeaker.stop` with nothing playing returns False and with a non-interruptible
   line returns False without raising.
   Verify: `uv run pytest tests/modules/interviews/agent` + gate commands — Test: first

5. **Per-call counts and the timeout counter.** `InterviewCall.counts()` returns numbers only: wait phrases heard,
   repeat restarts, speech discarded over the whole call. A `TurnDetectorTimeouts` logging handler in
   `interviews_agent_livekit.py` counts records on the `livekit.agents` logger whose message starts with "eot prediction
   timed out" or "cloud turn detector failed"; it stores only the count, never the message or its arguments.
   `run_call` attaches it for the call and removes it in the shutdown callback; `log_usage` adds the call's counts and
   the timeout count to the `live_call_usage` line.
   Files: `app/modules/interviews/agent/interviews_agent_call.py`, `app/modules/interviews/agent/interviews_agent_livekit.py`,
   `app/modules/interviews/agent/interviews_agent_main.py`, `tests/modules/interviews/agent/test_agent_call.py`,
   `tests/modules/interviews/agent/test_agent_livekit.py`.
   Seam (user-confirmed): `InterviewCall.counts()`; `TurnDetectorTimeouts.count`.
   Slices: (a) counts after a call with one phrase, one restart and one discard (AC10); (b) the handler counts both
   warning texts and ignores others (EC13); (c) the handler keeps no text (AC10); (d) attached and removed (no count
   after removal).
   Verify: `uv run pytest tests/modules/interviews/agent` + gate commands — Test: first

6. **Live summary prints the counts.** `summarize_live` sums `wait_phrases`, `repeat_restarts` and
   `turn_detector_timeouts` over the calls in range (absent fields count as 0, so older log lines still parse); `render`
   prints them in the usage block. The module docstring names the new fields.
   Files: `app/modules/interviews/tooling/reports/interviews_live_summary.py`,
   `tests/modules/interviews/tooling/reports/test_live_summary.py`.
   Seam (user-confirmed): `summarize_live`, `render`.
   Slices: (a) sums over two calls (AC10); (b) a U8b2b-era line without the fields gives 0; (c) the rendered text
   carries the three counts and no transcript.
   Verify: `uv run pytest tests/modules/interviews/tooling/reports/test_live_summary.py` + gate commands — Test: first

7. **Live run and learnings (the maintainer's run).** Before it: the maintainer sets `LIVE_AGENT_ANSWER_SILENCE_SECONDS=0`
   in `.env` (it says 2.0 today and would override the new default). Run the worker at INFO
   (`uv run python -m app.modules.interviews.agent.interviews_agent_main dev`) with headphones, the U8b2b setup (same
   LLM model, a job-description-only interview). (a) Hands-on test: 5 answers with a 3 to 5 s pause mid-sentence, 5
   saying a wait phrase after a full sentence then pausing 3 to 5 s; count the early submits (AC7); also note one
   silent pause after a finished sentence (EC1) and one mid-sentence pause over 6 s (EC2). (b) 10 measured turns; the
   summary (`uv run python -m app.modules.interviews.tooling.reports.interviews_live_summary logs/app.log --since <UTC ISO>`)
   gives p50 / p90 of submit to acknowledgement audio and of speech end to acknowledgement audio, written next to
   U8b2b's numbers (or R1's), against 1.5 s (AC8). (c) R3: let the call sit idle about 30 s, ask for a repeat, and read
   the console around it for a new TTS connection; then two quick repeats (AC9, FR5, EC9 live). Paste log lines without
   transcript text. Claude writes `learnings.md` (counts, numbers, the R3 cause and the fix or why none is needed),
   ticks `task.md`, and runs `graphify update .`.
   Files: `docs/features/u8c1-turn-taking-timing/learnings.md` (new), `docs/features/u8c1-turn-taking-timing/task.md`,
   `docs/ai-engineering-upgrade-path.md` (U8c1 Progress line).
   Verify: the summary output pasted by the maintainer; gate commands still pass — Test: after (depends on LiveKit's
   model and Deepgram in a real call)

## Affected Files & Patterns
- `app/modules/interviews/constants/interviews_config.py` — four fields (one default changed, three new) and a validator.
- `app/modules/interviews/agent/interviews_agent_livekit.py` — `turn_handling_for` endpointing; `SessionSpeaker.stop`;
  `TurnDetectorTimeouts` handler.
- `app/modules/interviews/agent/interviews_agent_call.py` — the hold, the zero silence, the safety-net wait, `Speaker.stop`
  in the repeat path, `counts()`.
- `app/modules/interviews/agent/interviews_agent_main.py` — passes the new settings, attaches the handler, extends
  `live_call_usage`.
- `app/modules/interviews/constants/interviews_constants.py`, `app/modules/interviews/utils/interviews_utils.py` —
  `LIVE_WAIT_PHRASES`, `split_wait_phrase`.
- `app/modules/interviews/tooling/reports/interviews_live_summary.py` — three summed counts.
- `.env.example`, `tests/test_env_contract.py`, `tests/fakes/fakes_live.py`, and the tests named per step.
- Patterns to follow: `is_repeat_request` + `_plain_words` (phrase matching), `FakeSpeaker.hold/release` and
  `FakeSleep.advance` (timer tests), `call_usage_fields` (numbers-only per-call fields), `LiveAgentSettings` field
  comments (why each value).
- Risks: the handler is attached to a process-wide logger; LiveKit runs each job in its own process by default, so the
  count is per call; with a thread executor two concurrent calls would share counts (dev runs one call). The `.env`
  silence line must change to 0, or the 2.0 s stays.

## Testing Strategy
- Framework & command: pytest via `uv run pytest <path>`; async tests use `pytest.mark.anyio` and the fakes in
  `tests/fakes/fakes_live.py`.
- Gate commands: `uv run pytest` (one known flaky docx test can fail; it passes alone), `uv run --with ruff ruff check app tests`,
  `uv run pytest tests/test_layers.py` (part of the full run; keeps `agent/` free of repositories, Deepgram plugins and
  LangChain).
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 1 | first | `turn_handling_for` |
| AC2 | 3 | first | silence 0, no sleep |
| AC3 | 2, 3 | first | matcher + hold |
| AC4 | 3 | first | |
| AC5 | 4 | first | `Speaker.stop` |
| AC6 | 4 | first | |
| AC7 | 7 | after | hands-on, maintainer |
| AC8 | 7 | after | 10 turns, maintainer |
| AC9 | 7 | after | R3 diagnosis |
| AC10 | 5, 6 | first | counts, handler, summary; no text |
| AC11 | 1 + every step | first | env contract; gate commands |
| EC1 | 7 | after | accepted limitation, observed live |
| EC2 | 7 | after | LiveKit's `max_delay`, observed live |
| EC3 | 2, 3 | first | |
| EC4 | 3 | first | |
| EC5 | 2 | first | |
| EC6 | 2 | first | |
| EC7 | 3 | first | |
| EC8 | 3 | first | |
| EC9 | 4, 7 | first, after | unit + live |
| EC10 | 3, 4 | first | existing rule kept |
| EC11 | 3, 4 | first | existing rule kept |
| EC12 | 4 | first | |
| EC13 | 5 | first | handler; LiveKit's fallback itself observed live |
| EC14 | 3 | first | |
| EC15 | 3 | first | existing test kept |

- Must verify, not assume: that `max_delay` really holds a mid-sentence pause in a real call (AC7); LiveKit commits on
  `min_delay` after a prediction timeout (read in `audio_recognition.py`, seen live only if a timeout happens); the R3
  cause (TTS reconnect vs queued lines).
- Open questions: none (every EC has an outcome).
- Known baseline failures: one flaky docx test in the full run (passes alone).

## Blockers & Resolutions
- Which end-of-turn model runs -> SDK 1.9.1 default: `inference.TurnDetector()` with `inference.VAD(model="silero")`,
  streaming endpointing defaults 0.3 / 2.5 s; an "unlikely end" prediction waits `max_delay`, otherwise `min_delay`.
- How a timeout reaches our code -> only as `livekit.agents` log warnings; counted by a handler (Step 5).
- The maintainer's `.env` sets the silence to 2.0 -> Step 7 asks to set it to 0 before the run.
- A continuation that LiveKit has not delivered when speech stops -> the safety-net wait (Step 3).

## Trade-offs & Rationale
- Silence kept as a setting at 0 instead of removed -> fewer test changes and a knob if the model misbehaves (grilling).
- One-word wait phrases only as the whole transcript -> "then I would wait" stays an answer; a false hold costs time,
  never words.
- Counts in the existing `live_call_usage` line instead of a new line -> the summary already reads it per call.
- Restart by stopping the line, not by ignoring the request -> speaking over the question already stops it, so ignoring
  would leave half a question (`/feature` decision).

## Project Rules Applied
- `CLAUDE.md` layers: rules in `InterviewCall` (no LiveKit), LiveKit only in the adapter and `agent/`; no repository, Deepgram
  plugin or LangChain import in `agent/` (`tests/test_layers.py`).
- `CLAUDE.md` settings: feature settings in `constants/interviews_config.py`, `.env.example` in step (env contract test).
- `CLAUDE.md` prompts as data and privacy: phrases in `constants/`; logs and summary carry counts only.
- `CLAUDE.md` AI changes: no prompt, model or retrieval change, so no eval run; the live numbers are the comparison.
- `CLAUDE.md` tests: fakes in `tests/fakes/`; the live run is the maintainer's.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx | affected files, the call's state machine, fakes, summary signatures, `.env` key names only |
| graphify | live agent, voice turn and old voice flow locations (spec phase) |
| reading-livekit-docs (fallback: installed SDK source, `lk` is blocked) | `voice/turn.py` (endpointing, interruption), `agent_session.py` (default TurnDetector and Silero VAD, `say`, `interrupt`, `current_speech`), `audio_recognition.py` (max_delay on unlikely end, min_delay on timeout), `inference/eot/base.py` (fallback warning) |
| grilling | silence setting kept at 0, 0.3 / 6.0 s fixed, timeout counting by log handler, five seams confirmed |
| ponytail | counts into the existing usage line; no new event channel or metrics system |

## Ready to Implement
- All spec requirements mapped to steps
- Every step has a Test tag; every AC/EC mapped (no uncovered IDs)
- Gate commands listed
- Every step names exact files and a verification command
- Approaches Considered filled; checkpoint interval set (none)
- Blockers resolved, edge cases handled, trade-offs documented
- Deviation from spec: none. Plan-derived addition: the safety-net wait (Step 3, slice h), needed so the zero silence
  can't submit a continuation early.

## Plan Review
Reviewed: 2026-12-09 | Level: low | Plan hash: 27475780 | HEAD: 927a4f2
Verdict: ready
Checked against code: 30 claims (0 graphify, 7 ctx_shell/ctx_search, 2 ctx_read): 29 ok, 0 failed, 1 unverified
Coverage: AC1-AC11 and EC1-EC15 all mapped with a step and a test mode; every step traces to an FR. Project rules
(layers, settings with their owner, phrases as data, counts-only logs): pass.
Findings:
- [nit] Step 4: "as the existing adapter tests do" — `tests/modules/interviews/agent/test_agent_livekit.py` has no
  `SessionSpeaker` test; its `_Session` (line 133) only records event handlers, so Step 4 adds a small fake with
  `current_speech` and `interrupt`.
- [nit] Step 5 (unverified): that the project's logging setup (`app/core/logging.py`) leaves `livekit.agents` WARNING
  records reaching an added handler; both warnings do use that logger (`inference/eot/base.py:21`,
  `voice/audio_recognition.py:30`). Step 5's attach test with the real logger settles it.
Fixed: none (nits only) | Left open: the two nits, handled during `/implement`

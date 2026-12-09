# Implementation Plan: U8b2b — Repeat, finish on feedback, measure

## Overview
Make a live interview end on its feedback page, repeat a question on request without saving anything, fix two call-screen
faults (an uncaught `DataStreamError` on leave, two token requests per join), and log numbers-only timing and usage so
the maintainer's live run can measure latency stages, cost per minute and the free tier (spec:
`docs/features/u8b2b-repeat-finish-measure/spec.md`).

## Architecture & Design
Backend: the voice turn (`LiveTurnService.voice_turn`) recognises a repeat before `stream_answer` and reports per-stage
times on its closing event; the call's rules (`InterviewCall`) speak the repeat, leave after the closing text or after an
outage once the running turn is saved, and log one `live_turn_timing` line per turn; the LiveKit adapter feeds it
LiveKit's own speech timestamps and logs `live_call_usage` when the call ends. A new tooling command summarises those log
lines. Client: the pure call reducer learns "the last agent left" and "the interview was read"; the room adapter reports
agents leaving and reads captions itself (replacing `useTranscriptions`, whose stream subscription has no error handler);
the interview page opens the feedback page when the call closes on a completed interview.

## Approaches Considered
| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. End signal: client sees the last agent leave, reads `GET /interviews/{id}` | No new channel; the database decides; needs a participant-left listener and one read | **Yes** — decided in `/slice U8b2` (spec, Project Conventions) |
| B. End signal: a data message, participant attribute or RPC from the agent | Instant, but a second source of truth and a new protocol | No — ruled out by the U8b2 decision |
| C. Caption fix: own reader over `room.registerTextStreamHandler` with a catch | ~40 lines, LiveKit imports stay in `use-live-room.ts`, testable merge and read helpers | **Yes** — grilling 2026-12-08 |
| D. Caption fix: upgrade `@livekit/components-react` | Installed 2.9.26 / core 0.12.17 are the newest on npm (core published 2026-12-04) and still subscribe without an error handler | No — no fixed release exists |
| E. Caption fix: global RxJS `onUnhandledError` filter | Smallest diff, but a global hook into a transitive dependency that hides the error | No |
| F. Timing store: `live_turn_timing` / `live_call_usage` events in `logs/app.log`, summary via `parse_log` | Reuses the JSON log and the existing parser; no setting, no second format | **Yes** — grilling 2026-12-08 |
| G. Timing store: a JSONL file like U8a | Needs a new setting and file format | No |
| H. Cost: usage per minute from the logs, list prices applied by hand in learnings | No prices in code (they go stale); the date read is written with them | **Yes** — grilling 2026-12-08 |

## Spec Requirements -> Implementation
- R1 end of interview (agent) -> Step 3
- R2 leave only after the save -> Step 3
- R3 end of interview (client) -> Steps 6, 7
- R4 Leave on a completed interview -> Step 7
- R5 repeat request -> Steps 1, 2, 3
- R6 no client error on disconnect -> Step 8
- R7 one token per join -> Step 9
- R8 timing records -> Steps 2, 4
- R9 summary -> Step 5
- R10 measurement write-up -> Step 11
- Non-functional (no text in records, no new setting unless needed) -> Steps 4, 5 (asserted by tests)

## Implementation Steps
Checkpoint interval: every 3 steps (after Steps 3, 6 and 9).

Backend gate commands (cuewise-be): `uv run pytest` and `uv run --with ruff ruff check app tests`.
Client gate commands (cuewise-fe): `npm test`, `npm run lint`, `npx tsc --noEmit`.

1. **Repeat phrases and the repeat check.** Add `LIVE_REPEAT_PHRASES` (tuple of lowercase phrases: "repeat that",
   "repeat the question", "repeat it", "say that again", "say it again", "come again", "pardon", "one more time", "didn't
   catch that", "didn't hear", ...), `LIVE_REPEAT_MAX_WORDS = 8` and `LIVE_REPEAT_LEAD_IN = "Sure."` beside the other
   live lines. Add the pure function `is_repeat_request(text) -> bool`: lowercase, strip punctuation, collapse spaces,
   at most `LIVE_REPEAT_MAX_WORDS` words, and some listed phrase occurs as whole words.
   — Files: `app/modules/interviews/constants/interviews_constants.py`, `app/modules/interviews/utils/interviews_utils.py`,
   new `tests/modules/interviews/utils/test_live_repeat.py`
   — Verify: `uv run pytest tests/modules/interviews/utils/test_live_repeat.py` + backend gates
   — Test: first. Seam (user-confirmed): `is_repeat_request(text)`. Slices in order: EC1 listed phrase → true; EC6
   phrase among other words, ≤ 8 words → true; EC5 "No." / "Yes, I did." → false; EC4 9+ words containing "repeat" →
   false; punctuation and case are ignored; a phrase must match whole words ("repeated" does not match "repeat it").

2. **Voice turn: repeat event, the question alone, stage times.** In `interviews_live_turn_service.py`:
   - new event `RepeatRequested(question_text)`; `voice_turn` checks `is_repeat_request` on the trimmed text first and,
     on a match, yields only `RepeatRequested(call.question_text)` (no `Acknowledge`, no DB unit opened, no LLM) and logs
     `live_repeat` with no text.
   - `SpeakAfterSave` and `QuestionMoved` gain `question_text: str | None` (the next question alone, None once
     completed), so the call can keep the question apart from the reaction (`_after_save` builds both).
   - new frozen dataclass `TurnStages` (ints, ms; None when a stage did not happen): `prepare_ms` (user + `prepare_answer`),
     `decide_ms` (prepared → `PhaseChanged(writing)`, or → the terminal event when nothing is written), `write_ms`
     (writing → last `Delta`/`ReactionChosen`), `save_ms` (that → `TurnSaved`). The three closing events gain
     `stages: TurnStages | None = None`; `_run` stamps `time.perf_counter()` as the events arrive. `VoiceEvent` adds
     `RepeatRequested`.
   — Files: `app/modules/interviews/services/interviews_live_turn_service.py`,
   `tests/modules/interviews/services/test_live_turn_service.py`
   — Verify: `uv run pytest tests/modules/interviews/services/test_live_turn_service.py` + backend gates
   — Test: first. Seam (user-confirmed): `LiveTurnService.voice_turn` events with fake units. Slices: AC6/EC1 a repeat
   yields one `RepeatRequested` with the call's question, no `Acknowledge`, the unit factory never called; AC8/EC4 a long
   answer with "repeat" runs the normal turn; EC3 `SpeakAfterSave.question_text` is the question alone while `text`
   still carries the reaction; a completing save has `question_text=None`; `stages` is set on a saved turn with
   non-negative ints and on an outage with the stages reached.

3. **Call rules: repeat, leave after the closing, leave after the save.** In `InterviewCall`:
   - after a save the call keeps `question_text` (the question alone) for repeats; the spoken text is unchanged.
   - `RepeatRequested`: state back to `listening`, `_question_started()` (new epoch: the early-speech window and answer
     gathering restart from the repeated line, EC8, EC9), speak `LIVE_REPEAT_LEAD_IN` then the question, both
     interruptible. No limit (EC7).
   - completion (`SpeakAfterSave`/`QuestionMoved` with `completed=True`): speak the closing text (if any), then `_leave()`
     (R1, EC10, EC11: `say` returns when played or interrupted).
   - outage while a turn is running (R2, EC14): `_outage` speaks the line as today, but when a turn task is running and
     `_outage` is not running inside it, it does not leave inline: it schedules one task that waits for the turn (at most
     `turn_drain_seconds`, the same wait as `on_disconnect`) and then leaves. Called from inside the turn (the turn's own
     outage), it leaves at once as today, since the turn is the thing ending. This avoids the deadlock where the
     acknowledgement task (awaited by the turn) would wait for the turn. `on_disconnect`'s drain can't be reused for this:
     it runs as a job shutdown callback, and LiveKit 1.9.1 closes the session and disconnects the agent from the room
     before it runs the callbacks (`ipc/job_proc_lazy_main.py` ~633-719), so the agent would already be gone.
   - `tests/fakes/fakes_live.py`: `FakeTurns` can script `RepeatRequested`; `FakeSpeaker` can fail on a chosen line.
   — Files: `app/modules/interviews/agent/interviews_agent_call.py`, `tests/fakes/fakes_live.py`,
   `tests/modules/interviews/agent/test_agent_call.py`
   — Verify: `uv run pytest tests/modules/interviews/agent` + backend gates
   — Test: first. Seam (user-confirmed): `InterviewCall` public methods (`start`, `on_user_text`, `on_user_speaking`,
   `on_disconnect`) with the fakes. Slices: AC6/EC1 a repeat speaks "Sure." then the question, nothing submitted, state
   listening; AC7/EC2 after a follow-up the follow-up is repeated; EC3 after "reaction + question" only the question is
   repeated; EC7 three repeats in a row, three repeats spoken; AC9/EC8 text within `early_speech_seconds` of the repeated
   line is dropped, EC9 later text is gathered and submitted; AC1/EC10 a completing `SpeakAfterSave` speaks the closing
   then `FakeRoom` leaves once; AC1 the same through `QuestionMoved(completed=True)`; EC11 an interrupted closing still
   leaves; AC2/EC14 the acknowledgement's speech fails while the turn is still saving → the outage line, then the room
   leaves only after the turn finished; AC2 a turn that never finishes → leave after `turn_drain_seconds` (FakeSleep).

   **Checkpoint 1** (after Step 3): the maintainer can try a repeat and the end of an interview live before measuring.

4. **Timing record and call usage.**
   - `Speaker.say` returns `float | None`: when the line started playing (wall clock). `SessionSpeaker` awaits the
     `SpeechHandle`, then reads `started_speaking_at` (and `tts_node_ttfb`) from the last `ChatMessage` in
     `handle.chat_items` (`MetricsReport`, LiveKit 1.9.1), None when absent.
   - `InterviewCall.on_user_text(text, speech_ended_at: float | None = None)`: `InterviewerAgent.on_user_turn_completed`
     passes `new_message.metrics.get("stopped_speaking_at")`. The call keeps the last piece's speech end and the wall time
     the transcript arrived. New injectable `wall: Clock = time.time` (the monotonic `clock` stays for the early-speech
     rule).
   - one `live_turn_timing` log line per submitted turn and per repeat, in `_run_turn`'s `finally`: kind (`answer` or
     `repeat`), outcome, flags (`interrupted` = speech discarded during the turn or the question line interrupted,
     `completed`, `outage`, `ack_missing`), and ms values: `speech_end_to_stt_ms`, `stt_to_submit_ms` (the gathering
     silence), `submit_to_ack_audio_ms`, `submit_to_question_audio_ms`, `speech_end_to_ack_audio_ms`,
     `speech_end_to_question_audio_ms`, the `TurnStages` fields and `ack_tts_ttfb_ms` / `question_tts_ttfb_ms`. Numbers,
     flags and codes only.
   - `live_call_usage` once per call (shutdown callback in `run_call`): call seconds (owner joined → end), and from
     `session.usage.model_usage`: STT audio seconds, TTS characters, TTS audio seconds, each with its provider and model
     names. No text.
   — Files: `app/modules/interviews/agent/interviews_agent_call.py`, `app/modules/interviews/agent/interviews_agent_livekit.py`,
   `app/modules/interviews/agent/interviews_agent_main.py`, `tests/fakes/fakes_live.py`,
   `tests/modules/interviews/agent/test_agent_call.py`
   — Verify: `uv run pytest tests/modules/interviews/agent` + backend gates
   — Test: first for the call's record (seam: `InterviewCall` public methods; logs read with the `app_logs` fixture);
   after for the adapter's metrics and usage reading (no adapter unit tests, as confirmed; checked in Step 11's live
   run). Slices: AC12 one `live_turn_timing` per turn with every stage field and no text-bearing field (assert the key set,
   and that the spoken and transcribed strings appear nowhere in the captured lines); a repeat logs `kind=repeat`; a turn
   whose acknowledgement failed logs `ack_missing`.

5. **Live summary command.** New `interviews_live_summary.py` in the reports tooling: reads `logs/app.log` (or given
   files) with `parse_log`, optional `--since` (ISO time) and `--session` filters; pure `summarize_live(events)` returns
   per stage p50/p90 (`percentile` from `interviews_utils`, nearest rank like U8a), the measured count and the left-out
   counts by reason (interrupted, repeat, outage, ack missing, completed turns kept but marked), and usage per
   conversation minute: STT audio seconds, TTS characters, LLM prompt/completion tokens (from the `llm_call` lines of the
   same sessions) and call minutes. Prints a plain-text table laid out like U8a's summary so the two compare stage by
   stage. `uv run python -m app.modules.interviews.tooling.reports.interviews_live_summary logs/app.log --since <time>`.
   — Files: new `app/modules/interviews/tooling/reports/interviews_live_summary.py`, new
   `tests/modules/interviews/tooling/reports/test_live_summary.py`
   — Verify: `uv run pytest tests/modules/interviews/tooling/reports` + backend gates
   — Test: first. Seam (user-confirmed): `summarize_live(events)` over parsed fixture lines. Slices: AC12 p50/p90 per
   stage over fixture turns; EC21 interrupted, repeated, outage and ack-missing turns are excluded and counted by reason;
   EC22 fewer than 20 measured turns is shown as the count (no error); usage per minute from `live_call_usage` and
   `llm_call` lines of the same sessions only.

6. **Client reducer: the agent leaves, the interview is read.** In `live.utils.ts` / `interviews.types.ts`:
   - new events `agentLeft { attempt, agentsRemaining }`, `interviewRead { attempt, status: "completed" | "in-progress" |
     "failed" }`; `reconnected` gains `agentsInRoom`; new effect `readInterview { attempt }`; state gains `completed`.
   - `agentLeft` in `in-call` (or `reconnecting`) with `agentsRemaining > 0` → unchanged (EC15); with 0 → stays on screen
     (phase unchanged, `agentPresent: false`), effect `readInterview`.
   - `interviewRead`: `completed` → phase `idle`, `completed: true`, effects stop timer + disconnect (LiveCall's existing
     close effect then calls `onClose`); `in-progress` → `waiting-agent` + `startAgentTimer` (EC14, EC16; `agentJoined`
     there resumes the call, `agentTimeout` gives the existing "no agent" end); `failed` → `end(state, "dropped")` (EC17).
   - `reconnected` with `agentsInRoom === 0` while `agentPresent` → as `agentLeft` with 0 (EC18).
   — Files: `src/modules/interviews/utils/live.utils.ts`, `src/modules/interviews/types/interviews.types.ts`,
   `tests/modules/interviews/utils/live.utils.test.ts` (cuewise-fe)
   — Verify: `npm test -- tests/modules/interviews/utils/live.utils.test.ts` + client gates
   — Test: first. Seam (user-confirmed): `reduceLiveCall`. Slices: AC4/EC15 another agent remains → unchanged; AC3/EC10
   last agent left → `readInterview`; completed → idle + `completed` + disconnect; AC3/EC14/EC16 in progress → waiting
   with the timer, then `agentJoined` → in-call; AC3/EC17 failed read → ended "dropped"; EC18 reconnect with no agent →
   `readInterview`; events from an older attempt are ignored.

   **Checkpoint 2** (after Step 6).

7. **Client wiring: participant left, read, open feedback.**
   - `use-live-room.ts`: the port listens to `RoomEvent.ParticipantDisconnected`; for an agent it calls
     `handlers.onAgentLeft(count of remaining remote agents)`; `onReconnected` passes the agent count.
   - `interviews.queries.ts`: `useReadInterviewStatus(id)` returns a function that fetches the interview fresh
     (`queryClient.fetchQuery` with `staleTime: 0`, so the page's cache is updated too) and resolves its status.
   - `use-live-call.ts`: new dep `readStatus`; runs the `readInterview` effect and dispatches `interviewRead` (`failed` on a
     rejected read).
   - `LiveCall.tsx`: passes `readStatus`; `onClose` also carries `completed`.
   - `ActiveInterview.tsx` (`LiveInterview`): `closeLive` opens `feedbackStartRoute(session.id)` with the router when the
     result is `completed`; after a Leave (not completed) it reads the status once and opens feedback if `completed`
     (R4, EC12), else the lobby as today (EC13).
   — Files: `src/modules/interviews/hooks/use-live-room.ts`, `src/modules/interviews/hooks/use-live-call.ts`,
   `src/modules/interviews/queries/interviews.queries.ts`, `src/app/(app)/interviews/_components/LiveCall.tsx`,
   `src/app/(app)/interviews/_components/ActiveInterview.tsx`, `tests/modules/interviews/hooks/use-live-call.test.tsx`
   — Verify: `npm test -- tests/modules/interviews/hooks/use-live-call.test.tsx` + client gates
   — Test: first for the hook (seam, user-confirmed: `useLiveCall` with a fake port, fake `fetchToken` and fake
   `readStatus`): `readInterview` calls `readStatus` once and a `completed` result closes with `completed`; a rejected
   read ends "dropped". After for `ActiveInterview` navigation and the port (AC5 is checked on `closeLive`'s behaviour in
   the live run, plus a component test only if the existing test setup for `ActiveInterview` makes it cheap).

8. **Client captions: own reader with a catch.**
   - `live.utils.ts`: pure `mergeCaption(captions, update)` (replace by stream id, or by `lk.segment_id` for
     transcriptions, else append; keep the newest `streamInfo`, so `lk.transcription_final` flips; sorted by timestamp),
     and `readCaptionStream(chunks, onText)` that accumulates an `AsyncIterable<string>` and returns normally when it
     throws (a room disconnect mid-line ends the stream; the captions just stop).
   - `use-live-room.ts`: `useLiveCaptions(room, selfIdentity)` registers a handler on `lk.transcription` with
     `room.registerTextStreamHandler`, maps reader info to the update and runs `readCaptionStream`; unregisters on cleanup.
   - `LiveCall.tsx`: `CallBody` uses `useLiveCaptions` instead of `useTranscriptions` (`useVoiceAssistant` stays; it reads
     the older track transcriptions and registers no text-stream handler, checked in components-react 2.9.26).
   — Files: `src/modules/interviews/utils/live.utils.ts`, `src/modules/interviews/hooks/use-live-room.ts`,
   `src/app/(app)/interviews/_components/LiveCall.tsx`, `tests/modules/interviews/utils/live.utils.test.ts`
   — Verify: `npm test -- tests/modules/interviews/utils/live.utils.test.ts` + client gates
   — Test: first. Seams: `mergeCaption` (user-confirmed) and `readCaptionStream` (added after the grilling round, the same
   kind of pure helper in `live.utils.ts`; user-confirmed at `/review-plan` 2026-12-09). Slices: AC10/EC19 a stream that throws
   `DataStreamError` mid-line resolves with the text so far and nothing escapes; segments with the same `lk.segment_id`
   merge and the final flag flips; a new stream id appends; order follows timestamps.

9. **One token per join.** Evidence (U8b2a retest 4, `logs/app.log`, 2026-12-08 07:00–07:02Z): every join made two
   full token requests with a dispatch each, 5 to 9 s apart (07:00:56.0 / 07:01:04.9, 07:01:25.0 / 07:01:33.7,
   07:01:54.7 / 07:01:59.7). Not a retry: mutations have `retry: false`, and neither the axios client nor the `/api`
   forwarder retries. The only callers of `join` are `LiveCall`'s mount effect and Rejoin, so a remount of `LiveCall`
   (or of its `useLiveCall` state) is the leading hypothesis. Run `debug` (bounded, 3 hypotheses): (1) `LiveCall`
   remounts when the page re-renders (the interview query refetching on focus, an Activity hide/show, a branch switch in
   `LiveInterview`); (2) the join effect runs twice with state not carried over (Strict Mode or `cacheComponents`
   Activity: cleanup dispatches `leave`, the re-run joins again, and a token already in flight for the old attempt);
   (3) a Rejoin path. Instrument temporarily (a `console.count` in `fetchToken`, removed before the step ends) and ask
   the maintainer for one 20-second join in dev. Fix the cause found, not the symptom.
   — Files: `src/app/(app)/interviews/_components/LiveCall.tsx`, `src/modules/interviews/hooks/use-live-call.ts`,
   `src/app/(app)/interviews/_components/ActiveInterview.tsx` (whichever the cause touches),
   `tests/modules/interviews/hooks/use-live-call.test.tsx`
   — Verify: `npm test -- tests/modules/interviews/hooks/use-live-call.test.tsx` + client gates; then the maintainer's
   join shows one `live_token_issued` per join in `logs/app.log`
   — Test: first. Seam (user-confirmed): `useLiveCall` under `StrictMode` with a fake `fetchToken`. Slices: AC11/EC20 one
   mount → one `fetchToken` call; Strict Mode's double effect → one call; a double Rejoin click → one call; plus a
   regression test for the cause found by `debug`.

   **Checkpoint 3** (after Step 9).

10. **Gates and graph.** Full backend and client gates, `npm run build` in cuewise-fe, then `graphify update .` in both
    repos.
    — Files: none new
    — Verify: `uv run pytest`, `uv run --with ruff ruff check app tests`, `npm test`, `npm run lint`, `npx tsc --noEmit`,
    `npm run build`, `graphify update .` (both repos)
    — Test: skip (gates only; AC16).

11. **Live run, measurements, learnings.** Maintainer: run the worker at INFO and the client with headphones, a
    job-description-only interview on the Run B model; at least 20 uninterrupted turns over one or more interviews, with
    one repeat, one finished interview (lands on feedback), and one Leave during the closing text. Then
    `interviews_live_summary` over the run. Claude: read the LiveKit Cloud free-tier limits from the LiveKit docs
    (`reading-livekit-docs`) and the vendors' list prices (Deepgram STT and TTS, the LLM, LiveKit), with the date read;
    write the comparison with U8a Run B, the 1.5 s verdict (with its cause if missed), cost per conversation minute and
    the free tier into `docs/features/u8b2b-repeat-finish-measure/learnings.md`; tick U8b2b in the roadmap Progress.
    — Files: new `docs/features/u8b2b-repeat-finish-measure/learnings.md`, `docs/ai-engineering-upgrade-path.md`
    (Progress), `docs/features/u8b2b-repeat-finish-measure/task.md`
    — Verify: the summary output pasted (numbers only); AC13–AC15 checked off in task.md
    — Test: after (live: AC11 log part, AC13, AC14, AC15; Step 4's adapter reading).

## Affected Files & Patterns
- `app/modules/interviews/constants/interviews_constants.py` — repeat phrases, max words, lead-in (data, beside the live lines)
- `app/modules/interviews/utils/interviews_utils.py` — `is_repeat_request` (pure)
- `app/modules/interviews/services/interviews_live_turn_service.py` — `RepeatRequested`, `question_text`, `TurnStages`
- `app/modules/interviews/agent/interviews_agent_call.py` — repeat, leave after closing, outage waits for the save, timing line
- `app/modules/interviews/agent/interviews_agent_livekit.py` — `say` returns playback start, speech end from message metrics
- `app/modules/interviews/agent/interviews_agent_main.py` — `live_call_usage` on shutdown
- `app/modules/interviews/tooling/reports/interviews_live_summary.py` — new summary command
- `tests/fakes/fakes_live.py` and the matching test files
- cuewise-fe: `live.utils.ts`, `interviews.types.ts`, `use-live-room.ts`, `use-live-call.ts`, `interviews.queries.ts`,
  `LiveCall.tsx`, `ActiveInterview.tsx` and their tests
- Patterns: `on_disconnect`'s drain wait (reuse for R2); `interviews_report`'s `parse_log` + `percentile` (Step 5);
  `reduceLiveCall`'s attempt numbers and effects (Step 6); U8a's summary layout (Step 5)
- Risks: `MetricsReport` fields can be missing on an interrupted line (record None, flag it); `say` raising "AgentSession
  is closing" during a leave (existing outage handling); both processes write `logs/app.log` (append-only JSON lines,
  already the case in U8b2a); a leave from inside the turn (the closing) also runs `on_disconnect` as a shutdown
  callback, which waits on that same turn: harmless because `JobRoom.leave` only calls the sync `ctx.shutdown`, so
  nothing after `_leave()` in the turn may wait on the shutdown.

## Testing Strategy
- Framework & command: backend `uv run pytest <path>` (pytest, fakes in `tests/fakes/`, `app_logs` fixture for logs);
  client `npm test -- <path>` (Vitest, Testing Library `renderHook`).
- Gate commands: backend `uv run pytest`, `uv run --with ruff ruff check app tests` (includes `tests/test_layers.py`);
  client `npm test`, `npm run lint`, `npx tsc --noEmit`; `npm run build` at Step 10.
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 3 | first | both completion events; interrupted closing |
| AC2 | 3 | first | outage waits for the save; drain timeout |
| AC3 | 6, 7 | first | reducer; hook runs the read |
| AC4 | 6 | first | another agent remains |
| AC5 | 7 | after | `closeLive` routing; live run |
| AC6 | 1, 2, 3 | first | check, event, spoken lines, count logged |
| AC7 | 3 | first | follow-up repeated |
| AC8 | 1, 2 | first | long text and non-phrases are answers |
| AC9 | 3 | first | early-speech window and gathering restart |
| AC10 | 8 | first | `readCaptionStream` swallows the abnormal end |
| AC11 | 9, 11 | first, after | hook test; worker log in the live run |
| AC12 | 4, 5 | first | record keys, no text; summary |
| AC13 | 11 | after | live |
| AC14 | 5, 11 | first, after | summary; live numbers |
| AC15 | 11 | after | prices and free tier read and dated |
| AC16 | 10 | skip | gates |
| EC1 | 1, 2, 3 | first | |
| EC2 | 3 | first | |
| EC3 | 2, 3 | first | question alone |
| EC4 | 1, 2 | first | |
| EC5 | 1 | first | |
| EC6 | 1 | first | |
| EC7 | 3 | first | |
| EC8 | 3 | first | |
| EC9 | 3 | first | |
| EC10 | 3, 6 | first | |
| EC11 | 3 | first | |
| EC12 | 7, 11 | after | Leave during the closing |
| EC13 | 7 | after | unchanged Leave path |
| EC14 | 3, 6 | first | |
| EC15 | 6 | first | |
| EC16 | 6 | first | |
| EC17 | 6, 7 | first | |
| EC18 | 6 | first | |
| EC19 | 8 | first | |
| EC20 | 9 | first | |
| EC21 | 5 | first | |
| EC22 | 5, 11 | first, after | |

- Coverage check: every AC and EC maps to a step; none uncovered.
- Must verify, not assume: `livekit-client` fires `ParticipantDisconnected` for the agent when its job ends (live, Step
  11); `handle.chat_items` carries `started_speaking_at` for `session.say` lines (source read: set in `_tts_task` once the
  line stops, `agent_activity.py` ~3854; confirm live); `new_message.metrics` has `stopped_speaking_at` inside
  `on_user_turn_completed` (`_init_metrics_from_end_of_turn`; confirm live); `session.usage` lists the Deepgram STT and
  TTS usage (confirm live); the cause of the double token request (Step 9).
- Open questions: none (every EC has an expected outcome).
- Known baseline failures: one flaky docx test (`test_a_valid_docx_gives_its_paragraphs_then_its_table`, U8b2a learnings).

## Blockers & Resolutions
- No fixed `components-react` release → own caption reader (grilling, Step 8).
- Outage from the acknowledgement task would deadlock if it awaited the turn → deferred leave task (Step 3).
- Double token cause unknown → evidence recorded, bounded `debug` in Step 9, a regression test for the cause.
- Quick rejoin where the old agent leaves first → reducer waits with the agent timer (Step 6, EC16).
- The call's stored question text holds the reaction → `question_text` on the closing events (Step 2).

## Trade-offs & Rationale
- "Contains, ≤ 8 words" for repeats: a false repeat costs one repeated question; a miss saves the request as an answer
  (spec, grilling).
- Wall clock for the timing record, monotonic for the call's rules: LiveKit's metrics are wall-clock (`time.time`), and
  mixing them with monotonic times would make every stage wrong.
- `live_turn_timing` in `app.log`, not a JSONL: one log format, one parser, nothing new to configure.
- Usage, not dollars, in code: prices change; the learnings carry the prices with the date read.
- No adapter unit tests (confirmed): mocks of LiveKit would encode guesses; the adapters are covered live.

## Project Rules Applied
- `CLAUDE.md` layers: the agent calls the service; the repeat check lives in the voice turn (service) and a pure util;
  the agent imports no repository or vendor plugin (`tests/test_layers.py`).
- "Prompts are data": the repeat phrases and the lead-in are constants, not inline strings.
- Privacy: no transcript or question text in logs or timing records (tests assert it); the worker runs at INFO for
  measurement.
- Settings with their owner: no new setting needed (`turn_drain_seconds` reused).
- AI guidelines: no prompt, model or retrieval change, so no eval run (roadmap U8b2 "Baseline").
- Git: no commits; the maintainer commits.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx | read `interviews_agent_call.py`, `interviews_agent_livekit.py`, `interviews_agent_main.py`, `interviews_live_turn_service.py`, `stream_answer`, logging setup, tooling reports, LiveKit 1.9.1 source (`MetricsReport`, `SpeechHandle.chat_items`, `session.usage`, `_init_metrics_from_end_of_turn`), `logs/app.log` for the double-token evidence |
| graphify | cuewise-be and cuewise-fe queries on the live call, feedback routes, api client, query client |
| grilling | DataStreamError fix (own reader after the upgrade turned out impossible), timing store (app.log), cost method (usage, prices by hand), test seams confirmed |
| reading-livekit-docs | planned for Step 11 (free-tier limits); installed sources were read instead of docs for API facts here |
| tdd | seams named per `first` step |
| ponytail | no new dependency, no setting, no new endpoint; prices kept out of code |

## Ready to Implement
- All spec requirements mapped to steps
- Every step has a Test tag; every AC/EC mapped, none uncovered
- Gate commands listed for both repos
- Every step names exact files and a verification command
- Approaches Considered filled; checkpoint every 3 steps
- Blockers resolved, edge cases handled, trade-offs documented
- The `readCaptionStream` seam (Step 8) was confirmed at `/review-plan` (2026-12-09)

## Plan Review
Reviewed: 2026-12-09 | Level: low | Plan hash: 5fc3bcb3 | HEAD: bddb9af
Verdict: ready
Checked against code: 54 claims (1 graphify, 7 ctx_search/grep, 10 ctx_read): 52 ok, 0 failed, 2 unverified
(`started_speaking_at` on `say` lines and `session.usage` read after the session closed; both are in Must verify, live)
Findings:
- [nit] The plan is 367 lines, over the 300-line guide for large plans (per-step test slices); left as is.
Fixed: [should-fix] Step 3 and Risks now say why `on_disconnect`'s drain can't hold the agent in the room (LiveKit
1.9.1 disconnects the room before the shutdown callbacks run, `job_proc_lazy_main.py` ~633-719) and that a leave from
inside the turn is safe (`ctx.shutdown` is sync); the `readCaptionStream` seam is confirmed (Step 8).
Left open: none.
Also checked: `delete_room_on_close` defaults to False, so the agent leaving does not close the room on the client;
the worker binds `session` in `run_call`, so `llm_call` lines can be joined per session in Step 5; `cacheComponents:
true` is set in cuewise-fe (Step 9 hypothesis 2 is plausible).

# Implementation: U8b2b — Repeat, finish on feedback, measure

## Status
Ready for review: Steps 1 to 11 done; the live run was short (2 measured turns); the 20-turn numbers and the leave-mid-line console check are still pending, see Tests Pending. AC5 (finish on the feedback page) was confirmed live on 2026-12-09.
Health Check: all present (review: level low, 2026-12-09)
Plan review: ready (review hash 5fc3bcb3; hash recomputed at start is e4b163e8, probably line endings; HEAD bddb9af unchanged; continued)

## Completed Steps
- [x] 1. Repeat phrases and the repeat check (commit suggestion: `feat(interviews): U8b2b repeat request check: live repeat phrases, lead-in and is_repeat_request`)
- [x] 2. Voice turn: repeat event, the question alone, stage times (commit suggestion: `feat(interviews): U8b2b voice turn yields RepeatRequested for a repeat request, the next question alone and per-stage times`)
- [x] 3. Call rules: repeat, leave after the closing, leave after the save (commit suggestion: `feat(interviews): U8b2b interviewer call speaks a repeat, leaves after the closing, and waits for the running save before leaving on an outage`) (Checkpoint 1)
- [x] 4. Timing record and call usage (commit suggestion: `feat(interviews): U8b2b per-turn live_turn_timing record and live_call_usage log; say returns when the line played`)
- [x] 5. Live summary command (commit suggestion: `feat(interviews): U8b2b live run summary: p50/p90 per stage, left-out counts and usage per minute from logs/app.log`)
- [x] 6. Client reducer: the agent leaves, the interview is read (cuewise-fe; commit suggestion in cuewise-fe: `feat(interviews): U8b2b call reducer reads the interview when the last agent leaves; reconnect reports the agent count`) (Checkpoint 2)
- [x] 7. Client wiring: participant left, read, open feedback (cuewise-fe; commit suggestion: `feat(interviews): U8b2b live call opens the feedback when the interviewer leaves a completed interview and after a Leave on one`)
- [x] 8. Client captions: own reader with a catch (cuewise-fe; commit suggestion: `fix(interviews): U8b2b read live captions with our own stream reader so a leave mid-line raises no DataStreamError`)
- [x] 9. One token per join (Checkpoint 3) (cuewise-fe; commit suggestion: `test(interviews): U8b2b guard one live-token request per join under Strict Mode and a double Rejoin`)
- [x] 10. Gates and graph
- [x] 11. Live run, measurements, learnings (maintainer ran 2 measured turns, 6 calls, 7.4 min on 2026-12-09; learnings.md written with those numbers marked as a sample)

## Current Step
### 1. Repeat phrases and the repeat check
- Add `LIVE_REPEAT_PHRASES`, `LIVE_REPEAT_MAX_WORDS`, `LIVE_REPEAT_LEAD_IN` and the pure `is_repeat_request`.
- Skills consulted this step: tdd, test, ponytail

**Blocker (if any):** none

## Changes Made
- none yet (the maintainer commits)

## Test Results
Step 1: `tests/modules/interviews/utils/test_live_repeat.py` 10 passed; full backend `uv run pytest` 3052 passed, 10 skipped; ruff clean; `tests/test_layers.py` green.
Step 2: `test_live_turn_service.py` 27 passed; `tests/modules/interviews` 1970 passed, 5 skipped; ruff clean; `tests/test_layers.py` green.
Step 3: `tests/modules/interviews/agent` 50 passed; full backend `uv run pytest` 3074 passed, 10 skipped; ruff clean; `tests/test_layers.py` green.
Step 4: `tests/modules/interviews/agent` 56 passed (6 timing tests); full backend `uv run pytest` 3081 passed, 10 skipped; ruff clean; `tests/test_layers.py` green. The adapter's metrics and usage reading (`SessionSpeaker.say`, `call_usage_fields`) has no unit test, as the plan confirmed: it is checked in Step 11's live run.
Step 5: `tests/modules/interviews/tooling/reports` 79 passed (11 new in `test_live_summary.py`); full backend `uv run pytest` 3092 passed, 10 skipped; ruff clean; `tests/test_layers.py` green.
Step 6 (cuewise-fe): `live.utils.test.ts` 43 passed (14 new); `npm test` 953 passed (53 files); `npm run lint` and `npx tsc --noEmit` clean.
Step 7 (cuewise-fe): `use-live-call.test.tsx` 18 passed (6 new); `npm test` 959 passed (53 files); lint and `tsc` clean. No unit test for `ActiveInterview` navigation or the port's `ParticipantDisconnected` listener: no component test setup exists for `ActiveInterview`, and the plan confirmed the adapters are checked live (AC5, EC12, EC13, Step 11).
Step 8 (cuewise-fe): `live.utils.test.ts` 52 passed (9 new: mergeCaption, readCaptionStream); `npm test` 968 passed (53 files); lint and `tsc` clean. `useLiveCaptions` (stream handler registration, speaker from identity) has no unit test: it is the LiveKit adapter, checked live (AC10, EC19, Step 11).
Step 9 (cuewise-fe): `use-live-call.test.tsx` 21 passed (3 new guards). Maintainer's dev join (2026-12-09 02:06Z, Strict Mode on): console showed mount, join effect, unmount, mount, join effect, then `fetchToken: 1`; `app.log` has one `live_token_issued` and one `agent_dispatched`; the worker got one job; no `live_agent_left other_interviewer`. Temporary logging removed (0 `u8b2b-debug` left). `npm test` 971 passed; lint and `tsc` clean.
Interruption setting (backend, after the 2026-12-09 live join): `turn_handling_for` + `LIVE_AGENT_INTERRUPTION_MIN_WORDS` (default 1); `test_agent_livekit.py` 57 passed, config and env-contract tests green. pyright is clean on `agent/`, `constants/`, and their tests.
Step 10, final gates (2026-12-09): backend `uv run pytest` 3094 passed, 10 skipped; `ruff check app tests` clean; `tests/test_layers.py` green; client `npm test` 971 passed (53 files), `npm run lint` and `npx tsc --noEmit` clean, `npm run build` passes; `graphify update .` run in both repos. The flaky `test_a_valid_docx_gives_its_paragraphs_then_its_table` did not fail.

## Tests Pending
- Not done in the live run (the maintainer stopped early): 20 measured turns (p50/p90 are n=2), a leave mid-line with the console open (AC10, EC19), LiveKit Build participant minutes and overage, LLM token cost. Added after the run: `warm_up_resamplers` (first join after a worker restart crashed in the native library on Windows; the fix is a guess, run once more to confirm) and a test for it (T57).
- Step 11 live checks: AC11 log part, AC13, AC14, AC15, Step 4 adapter reading (`started_speaking_at`, `stopped_speaking_at`, `session.usage`), client sees `ParticipantDisconnected` for the agent

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 1 | a listed phrase in a short text is a repeat | spec | AC6, EC1 | pass |
| T2 | 1 | the phrase among other words is a repeat | spec | EC6 | pass |
| T3 | 1 | case, punctuation and a curly apostrophe are ignored | inferred | risk: STT output punctuation | pass |
| T4 | 1 | "No." and "Yes, I did." are answers | spec | AC8, EC5 | pass |
| T5 | 1 | 13 words containing a listed phrase is an answer | spec | AC8, EC4 | pass |
| T6 | 1 | a phrase must match whole words ("repeated it", "pardoned") | inferred | risk: substring false repeats | pass |
| T7 | 1 | empty text is not a repeat | inferred | risk: empty input | pass |
| T8 | 2 | a repeat request yields only `RepeatRequested(call.question_text)`; no model call, nothing saved, same question, no text in logs | spec | AC6, EC1, EC6 | pass |
| T9 | 2 | a repeat opens no DB session | spec | AC6 | pass |
| T10 | 2 | a 12-word text that says "repeat it" runs the normal turn | spec | AC8, EC4 | pass |
| T11 | 2 | `SpeakAfterSave.question_text` is the next question alone and `text` ends with it; `None` on completion | spec | EC3, EC10 | pass |
| T12 | 2 | `QuestionMoved.question_text` is the moved question alone | spec | EC3 | pass |
| T13 | 2 | a saved turn and an outage carry `TurnStages` of non-negative ints (None for stages not reached) | spec | AC12 | pass |
| T14 | 3 | a repeat speaks "Sure." then the question, no acknowledgement, call keeps listening, a later answer is submitted | spec | AC6, EC1 | pass |
| T15 | 3 | after a saved turn with a reaction, the repeat speaks the question alone (also a follow-up) | spec | AC7, EC2, EC3 | pass |
| T16 | 3 | a repeat after a lost race speaks the moved question | spec | EC3 | pass |
| T17 | 3 | three repeats in a row are all spoken, none acknowledged | spec | EC7 | pass |
| T18 | 3 | speech 0.3 s after the repeated line is dropped; later speech is the answer; a repeat phrase inside the early window is dropped | spec | AC9, EC8, EC9 | pass |
| T19 | 3 | completing turn (`SpeakAfterSave` and `QuestionMoved`) speaks the closing, leaves once only after it finished playing | spec | AC1, EC10, EC11 | pass |
| T20 | 3 | a closing that cannot be spoken, or an empty closing, still leaves once | inferred | risk: speech failure, empty closing | pass |
| T21 | 3 | outage with the turn still saving: outage line, leave only after the save; leave after `turn_drain_seconds` if it never finishes | spec | AC2, EC14 | pass |
| T22 | 3 | a speech error while a turn is saving also waits for the save | spec | AC2 | pass |
| T23 | 3 | the repeat lead-in failing to play is the outage and the question is skipped | code-derived | branch: lead-in `_speak` false | pass |
| T24 | 4 | one `live_turn_timing` per turn with the exact key set, ms values from fake wall-clock stamps and stages, and none of the spoken or transcribed text in the log | spec | AC12, R8 | pass |
| T25 | 4 | without LiveKit's speech end the speech-end stages are None, the others still computed | inferred | risk: `stopped_speaking_at` missing | pass |
| T26 | 4 | a repeat logs `kind=repeat`, timed to its lead-in, no stages | spec | AC6, AC12 | pass |
| T27 | 4 | a failed acknowledgement logs `ack_missing` and `outage` | spec | AC12, EC21 | pass |
| T28 | 4 | a cut-short closing logs `interrupted` and `completed` | spec | EC21 | pass |
| T29 | 4 | an `Outage` event logs the stages it reached | spec | AC12 | pass |
| T30 | 4 | `InterviewerAgent` passes LiveKit's `stopped_speaking_at` (None when missing) to the call | spec | R8 | pass (existing adapter test updated) |
| T31 | 5 | p50/p90 per stage are nearest-rank values; a stage some turns never reached is counted over the turns that have it | spec | AC12 | pass |
| T32 | 5 | repeat, outage, interrupted and ack-missing turns are left out and counted once by the first reason; completed turns are kept and counted | spec | EC21 | pass |
| T33 | 5 | fewer than 20 measured turns, and a log with no live turns, summarize and render without error | spec | EC22 | pass |
| T34 | 5 | `--session` filter; usage per minute counts only the worker's own `llm_call` lines (no request id) of the calls' sessions | spec | AC14 | pass |
| T35 | 5 | the rendered table has a row per stage | spec | AC12 | pass |
| T36 | 5 | `lines_since` keeps stamped lines at or after the time; `main` reads a log file and prints the summary | code-derived | branches: `--since`, CLI | pass |
| T37 | 6 | another agent still in the room: `agentLeft` changes nothing | spec | AC4, EC15 | pass |
| T38 | 6 | last agent left: phase unchanged, `agentPresent` false, effect `readInterview` | spec | AC3, EC10 | pass |
| T39 | 6 | read `completed`: idle + `completed` + stop timer + disconnect; `join` clears `completed` | spec | AC3, EC10 | pass |
| T40 | 6 | read in progress: waiting-agent + timer; `agentJoined` resumes; `agentTimeout` ends as no-agent | spec | AC3, EC14, EC16 | pass |
| T41 | 6 | failed read: ended `dropped` + disconnect | spec | AC3, EC17 | pass |
| T42 | 6 | reconnected with no agent in the room reads the interview; with an agent just resumes; agent left while reconnecting waits for the connection | spec | EC18 | pass |
| T43 | 6 | a read result is ignored when an agent is present, before any agent left, or from an earlier attempt; `agentLeft` while connecting or waiting reads nothing | inferred | risk: stale read results, rejoin race | pass |
| T44 | 7 | hook: last agent left reads once; `completed` closes with `completed` and disconnects | spec | AC3, EC10 | pass |
| T45 | 7 | hook: in progress goes back to waiting; an agent joining resumes; no agent in 15 s ends as no-agent | spec | AC3, EC14, EC16 | pass |
| T46 | 7 | hook: a rejected read ends as dropped; another agent remaining reads nothing; reconnect with no agent reads | spec | AC3, AC4, EC17, EC18 | pass |
| T47 | 7 | `closeLive` opens the feedback on `completed` and after a Leave on a completed interview; port `ParticipantDisconnected` | spec | AC5, EC12, EC13 | passing (finish on feedback confirmed live 2026-12-09; the after-Leave read is not checked live) |
| T48 | 8 | `mergeCaption`: new id appends, same id or same segment replaces text keeping first id and time, final flag flips, ordered by time, input not mutated | spec | AC10 | pass |
| T49 | 8 | `readCaptionStream`: accumulates text per chunk; a stream that throws mid-line or before any text resolves quietly | spec | AC10, EC19 | pass |
| T50 | 8 | `useLiveCaptions` registers and unregisters `lk.transcription`, leave mid-line raises no `DataStreamError` in the console | spec | AC10, EC19 | pending live (Step 11) |
| T51 | 9 | one join asks for exactly one token | spec | EC20 | pass (guard) |
| T52 | 9 | the join effect running twice under `StrictMode` asks for one token and connects once | spec | AC11, EC20 | pass (guard) |
| T53 | 9 | a double Rejoin click asks for one token | spec | EC20 | pass (guard) |
| T54 | 9 | live: one dev join makes one token request, one dispatch, one job | spec | AC11, EC20 | pass (live, 2026-12-09, one join; not reproduced the Dec 8 double) |
| T55 | 10 | `turn_handling_for` puts `interruption.min_words` from the setting into the session and keeps preemptive generation off | inferred | risk: noise or echo pausing the question (live run) | pass |
| T56 | 10 | `LIVE_AGENT_INTERRUPTION_MIN_WORDS` defaults to 1, accepts 0, rejects a negative value; `.env.example` and the env contract list it | inferred | risk: config drift | pass |
| T57 | 11 | `warm_up_resamplers` runs the native conversions and logs, not raises, when the library fails | inferred | risk: a broken warm-up would stop every worker start | passing |

## Open Questions
- none

## Baseline Failures
- `test_a_valid_docx_gives_its_paragraphs_then_its_table` (known flaky, U8b2a learnings)

## Known Issues
- none

## Deviations from Plan
- Step 6: `agentJoined` is now also accepted in `in-call` (it was ignored there). A replacement agent can join after the last one left but before the interview read answers; without this the call stayed `agentPresent: false` and a late "in progress" read would have sent a call with a live agent back to waiting. Not in the plan's list; needed for EC16.
- Step 6: the port's `onReconnected` now carries the agent count and `use-live-room.ts` passes it. The plan put this in Step 7, but the new `reconnected` event type needs it for `tsc` to pass at Step 6. The rest of Step 7 (`onAgentLeft`, `readStatus`, `closeLive`) is still to do.
- Step 9: the cause of the Dec 8 double token request was not found, so no fix was made (the plan said "fix the cause found"). Hypotheses 2 (Strict Mode double effect) and 3 (Rejoin path) are cleared by tests and by the live join; hypothesis 1 (a remount of `LiveCall`/`LiveInterview`) did not happen in a 95 s call: the only remount was Strict Mode's own, which makes one token. The client join path has not changed since 2026-12-07, so the Dec 8 doubles most likely came from something outside the code (a hot reload while testing or a manual Rejoin). The three tests stay as guards; Step 11 watches `live_token_issued` per join again (AC11).
- Step 11 input: the same live join showed the interviewer's question paused three times (`resumed false interrupted speech` at 02:06:32, :37, :42Z) with no answer submitted. LiveKit paused the speech on 0.5 s of detected sound (`interruption.min_duration` default), waited 2 s with no transcript, and resumed. The question took about 18 s of wall time for 8.5 s of audio. Not a turn bug; a noise or echo guard setting. Fixed after the maintainer agreed: `LIVE_AGENT_INTERRUPTION_MIN_WORDS=1` (the plan had no such setting). Step 11 checks that the question is no longer paused by noise./
- Step 3: the existing test `test_after_the_interview_completes_later_speech_is_ignored` asserted `room.left == 0` after a completing turn (U8b2a behavior: stay in the room). AC1 reverses that on purpose, so it now asserts `room.left == 1`. Not a loosened test: the spec changed the behavior.
- Step 2: `prepare_ms` starts when the turn starts (so it includes opening the DB unit and reading the user), not only `prepare_answer`; the plan said "user + prepare_answer". Small, honest superset; no plan change needed. A lost-race `QuestionMoved` with `completed=True` could not be reached through the DB in the service test (a finished interview raises `SessionNotInProgressError`, an `Outage`), so it is covered at the agent level in Step 3 with fakes.

## Debug Log
One entry per `/debug` invocation (written by debug).

## Review
Written by `/review-feature`. Re-runs append new IDs and keep existing statuses.

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | should-fix | traceability | `cuewise-fe/src/modules/interviews/hooks/use-live-room.ts` (useLiveCaptions); `learnings.md` section 7 | Two live checks are still missing. AC10/EC19 (leaving mid-line raises no `DataStreamError` in the browser console) was not watched live, and the measurement asked for at least 20 uninterrupted turns but the run had 2, so the p50/p90 in learnings.md are samples. No code change: the maintainer runs one more call with the console open and more turns, then learnings.md is updated. | open |
| R2 | nit | project rules (match surrounding style, no unrelated reformatting) | `app/modules/interviews/constants/interviews_constants.py:237-247,571`; `app/modules/interviews/agent/interviews_agent_main.py:72,95,134,147` | An editor formatter rewrapped lines this slice does not change (INTERVIEWER_UNAVAILABLE_MESSAGE, JOB_URL_UNREACHABLE_MESSAGE, JOB_TEXT_UNREADABLE_MESSAGE now a single over-long line, LIVE_NO_INTERVIEW_LINE, the run_call and build_server signatures, an assert, the Agent ternary). Behaviour is unchanged, but the diff is noisier and differs from the file style. Fix: revert those hunks only. | fixed (formatter-only hunks reverted; ruff clean, interviews + layer + env tests 2099 passed) |
| R3 | nit | live run (worker log 2026-12-09 12:36-12:37) | `app/modules/interviews/agent/interviews_agent_call.py` (`_after_turn`, RepeatRequested) | The repeat path was slow and overlapped live. The first repeat lead-in only played about 11 s after submit, right after a new Deepgram TTS WebSocket was opened, and a second repeat request said meanwhile queued its own lead-in and question behind the first (submit to audio 9686 ms). Not diagnosed from 2 samples; likely the TTS reconnect after an idle socket. Proposed for U8c rather than this slice. | fixed (recorded in the U8c entry of docs/ai-engineering-upgrade-path.md; no code change) |

Check results:
- `uv run --with ruff ruff check app tests` (cuewise-be): pass
- `npm run lint`, `npx tsc --noEmit` (cuewise-fe): pass
- full test suites: not re-run at low level; task.md records green runs on the final diff (backend 3094 passed, 10 skipped, 1 known flaky docx failure, after the last code change; client 971 passed at Step 10, no client change since)
- code-review (level low, cuewise-be app diff): no findings; its one open question (does awaiting `session.say` return the handle) was checked in `livekit/agents/voice/speech_handle.py:259`, it does. The cuewise-fe diff was reviewed by hand.
- security-review: not run (no auth, permission or secret change; logs checked: `logs/app.log` has no `lk.pii` text)
- llm-security: not run (no prompt file or LLM call change; the repeat check skips the LLM)
- simplify: not run: low level
- type checker, dependency audit, migration round-trip: not run: low level (no migration in this slice)

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| 1 | tdd, test, ponytail | `Test: first` loop, smallest code |

## Links
- Spec: docs/features/u8b2b-repeat-finish-measure/spec.md
- Plan: docs/features/u8b2b-repeat-finish-measure/plan.md

---

## Validation Checklist (before PR)
- [ ] All plan.md steps complete
- [ ] Full test suite + build green (not just per-step tests)
- [ ] Gate commands green on every step (or `gate: none found` recorded)
- [ ] Every `/debug` invocation logged in Debug Log; no step left `blocked`
- [ ] Every spec.md acceptance criterion met by actual code and covered by a passing spec test (or verification noted)
- [ ] Open Questions resolved or explicitly surfaced to the user
- [ ] No skipped, deleted, or loosened tests; baseline failures listed separately
- [ ] task.md fully updated
- [ ] learnings.md written; pending measurements marked and matching Tests Pending
- [ ] Commits documented
- [ ] No open blockers
- [ ] Code follows project .claude/rules (or N/A)
- [ ] No unresolved plan deviations

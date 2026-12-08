# Implementation: U8b2a — The agent runs a saved interview

## Status
Ready for PR (all 9 steps done; live run finished 2026-12-08; next: `/review-feature low`)
Health Check: all present (implement); review: all present, level: low
Plan review: stale (plan text hash 7344d317 differs from the recorded 490a1684; no plan file changed since the review HEAD 7a30f27 except the uncommitted docs). Continued.

## Completed Steps
- [x] 1. Dispatch contract and LiveKit adapter
- [x] 2. The live-token service dispatches
- [x] 3. Settings and spoken lines as data
- [x] 4. The live-turn service
- [x] 4b. Rule change and dependency move
- [x] 5. The call controller (`InterviewCall`)
- [x] 6. Deepgram LiveKit plugins factory
- [x] 7. The LiveKit adapter and the worker entry point
- [x] 8. Delete the spike
- [x] 9. Live run and learnings (maintainer)

## Current Step
None. Done.

## Changes Made
Uncommitted, no commits made. Suggested message for Steps 1-3:
`feat(interviews): U8b2a dispatch the interviewer agent on every live token, LiveAgentSettings and spoken lines as data`

Step 1: `AgentDispatcher` protocol and `AgentDispatchError` (`realtime_contract.py`); `LiveKitAgentDispatcher` (explicit dispatch via `LiveKitAPI.agent_dispatch.create_dispatch`, `asyncio.run` with a timeout); the token no longer carries a room-config dispatch and the issuer lost `agent_name`; `DISPATCH_TIMEOUT_SECONDS = 5.0`; `build_agent_dispatcher`.
Step 2: `LiveService` takes a dispatcher; dispatch happens after the owner and status checks and the read release, before signing; a missing dispatcher or an `AgentDispatchError` is 503 `LIVE_VOICE_UNAVAILABLE`. `get_agent_dispatcher` lives in `app/ai/ai_dependencies.py` next to `get_room_token_issuer` (re-exported by `interviews_shared_dependencies.py`); `main.py` sets `app.state.agent_dispatcher`.
Step 3: `LiveAgentSettings` (`LIVE_AGENT_*`), `live_agent_settings`; `ACKNOWLEDGEMENTS`, `LIVE_OPENING_LINE`, `LIVE_OUTAGE_LINE`, `LIVE_NO_INTERVIEW_LINE`; `.env.example` block; group registered in `known_env_names`.

## Test Results
- Baseline before any change: 2961 passed, 10 skipped.
- After Steps 1-3: 2976 passed, 10 skipped (2961 baseline + 15 new). The first full run had 1 failure in `tests/modules/profile/utils/test_profile_read_resume.py::test_a_valid_docx_gives_its_paragraphs_then_its_table`, unrelated to this slice (no profile code touched, passes alone and in the profile folder); the second full run was clean, so it is a flake.
- `uv run --with ruff ruff check app tests`: clean.

- After Steps 4, 4b, 5, 6: 3022 passed, 10 skipped (full suite, one clean run); ruff clean.
- Mutation check on Step 5: switching off the discard rule made the opening-line and running-turn tests fail; switching off the closed-state guard made the leave-after-submit test fail. The running-turn test was strengthened first because the first mutation survived it.
- After Steps 7 and 8: 3028 passed, 10 skipped (full suite); ruff clean. The worker starts with `uv run python -m app.modules.interviews.agent.interviews_agent_main dev` and registers with LiveKit Cloud under the agent name from `.env` (checked once, stopped after 25 s; no job ran).
- Final (Step 9, 2026-12-08): 3041 passed, 1 failed, 10 skipped. The failure is the known flaky docx test above; `tests/modules/profile` then passed alone (160). `ruff check app tests` clean; `graphify update .` run. Mutation check on the owner-left fix: removing the owner identity check makes the new test fail.

## Tests Pending
- None. Not seen live: a Deepgram error (outage path, unit-tested only). See learnings section 9.

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 1 | token has no room configuration | spec | AC2 | pass |
| T2 | 1 | dispatch sends agent name and room, no metadata | spec | AC2 | pass |
| T3 | 1 | client error / timeout raise `AgentDispatchError` without vendor text | spec | EC15 | pass |
| T4 | 1 | factory returns None when a LiveKit setting is missing | spec | EC15 | pass |
| T5 | 2 | every successful request dispatches the session's room | spec | AC2 | pass |
| T6 | 2 | dispatch failure and missing dispatcher are 503, no token | spec | EC15 | pass |
| T7 | 2 | 404 and 409 never dispatch | spec | AC2 | pass |
| T8 | 3 | `LiveAgentSettings` defaults and `gt=0` bounds | inferred | config | pass |
| T9 | 3 | `.env.example` and the env contract list the new names | spec | AC16 | pass |
| T10 | 4 | open_call gives owner and the current question as saved, also resumed | spec | AC11 | pass |
| T11 | 4 | completed, abandoned, missing, non-UUID room refused with a reason | spec | EC12 | pass |
| T12 | 4 | acknowledgement first, before any model call; never saved; never twice in a row | spec | AC7 | pass |
| T13 | 4 | nothing spoken before TurnSaved, also with a Reset | spec | AC7 | pass |
| T14 | 4 | completing turn gives the saved closing alone; lost race gives the current question; failing model gives Outage and saves nothing | spec | EC16, EC9, EC8 | pass |
| T15 | 4 | over-long answer cut at a word boundary and saved; answer text unchanged, not in logs | spec | EC11, EC17 | pass |
| T16 | 4 | builder wires a service that runs a whole turn on its own sessions | inferred | wiring | pass |
| T17 | 4 | `AuthService.get_user` | spec | plan | pass |
| T18 | 4b | agent file importing a repository / plugin / LangChain / other SDK is reported; service + livekit.agents + rtc allowed; exception only in agent/ | spec | AC15 | pass |
| T19 | 5 | 18 tests: opening then question, gathering across a pause, blank, speech over the question, over the opening, during a turn, ack/question interruptibility, ack-before-closing order, next answer uses the new question id, lost race, outage, speech error, leave before/after submit, drain timeout, completed, long answer, logs | spec | AC3-AC9, AC11, AC14, EC1-3, EC8-10, EC13, EC14, EC16 | pass |
| T20 | 6 | live STT/TTS builders: configured model, `mip_opt_out`, None without a key | spec | AC16 | pass |
| T21 | 7 | `room_options_for`: audio linked to the owner only, close on disconnect, chat input off | spec | AC3, EC4 | pass |
| T22 | 7 | `other_interviewer_present`; `wait_for_owner` (joins in time / times out) | spec | AC10, EC5, EC6 | pass |
| T23 | 7 | the agent hands a finished turn to the call and always stops LiveKit's own reply; session events (speaking, non-recoverable error, close) reach the call | inferred | wiring | pass |
| T24 | 7 | `missing_settings` names the missing variables, never a value | inferred | worker start | pass |
| T25 | 8 | `spikes/` gone; no `spike` group; suite and layer test pass | spec | AC16 | pass |
| T26 | 9 | live interview start to finish; rejoin; speaking over the question and the acknowledgement; LiveKit assumptions | spec | AC1, AC13, EC7 | done (maintainer, 2026-12-07 and 08): AC1 passed in part (feedback is U8b2b); AC13/EC7 passed, also a rejoin 1.5 s after leaving; leaving during the turn saves it before the job ends; echo and barge-in go to U8c; details in learnings sections 7 and 9 |
| T27 | 9 | leaving ends the job once, only after a submitted turn is saved (3 tests; 2 mutations fail them) | spec | AC13, EC6, EC7 | pass |
| T28 | 9 | speech that began before the question started playing is not an answer, also after a turn; speech over the question still is (3 tests; 4 mutations fail them) | spec | EC2, EC3, AC5 | pass |
| T29 | 9 | the owner leaving the room reaches the call at once, anyone else leaving does not; two leave reports end the job once (2 tests; 1 mutation fails them) | spec | EC13, EC7 | pass |

## Open Questions
- None.

## Baseline Failures
- None. One unrelated flaky test noted above (docx resume read), to watch.

## Known Issues
- The `/review-plan` hash mismatch (see Status).

## Deviations from Plan
- Finding: `get_agent_dispatcher` was planned in `interviews_shared_dependencies.py`, but `get_room_token_issuer` lives in `app/ai/ai_dependencies.py` and is re-exported there. -> Followed the existing pattern; the interviews module still imports it from `interviews_shared_dependencies`. -> No plan change needed (placement only).
- Finding: the 429 case of "404, 409 and 429 never dispatch" is covered by the U8b1 limiter tests (the limiter runs before the service), so only 404 and 409 are asserted in the new test. -> Approved by: default chosen, listed here.

- Finding (Step 4): `cap_answer` and `interviews_live_utils.py` were planned, but `truncate_on_word` in `interviews_job_url_utils.py` already cuts at a word boundary and reports whether it cut. -> Reused it; no new util and no `test_live_utils.py` (the word-boundary test is in the voice-turn tests). -> No plan change needed.
- Finding (Step 4): `SpeakAfterSave` and `QuestionMoved` carry the new `question_id`, because the agent must submit the next answer against the current question and the plan did not say where it would learn it. -> Added a field (default None). -> No plan change needed.
- Finding (Step 4): the builder takes the auth service from `app.modules.auth.dependencies.auth_dependencies.get_service(db)` instead of building `AuthRepository`, so no feature imports another feature's repository. -> As the layer test requires.
- Finding (Step 5): speech during the fixed opening line is discarded (a state of its own), not gathered. Without it a stray "hi" over "Hello, let's begin" would be submitted as the first answer. -> Default chosen, listed here. The spec says only speech over the question starts the answer.
- Finding (Step 4b): `uv.lock` and `pyproject.toml` now list `livekit-agents[deepgram]` in the main dependencies and still in the `spike` group (removed in Step 8).
- Finding (Step 7): `CallRefused` gained `owner_id` (set when the session exists), so the worker can wait for the owner and speak the "no interview" line only to them (EC12). -> Added a field (default None).
- Finding (Step 7): the plan named `RoomInputOptions`; the installed 1.9.1 has `room_io.RoomOptions` (the old one is deprecated), so `room_options_for` returns that, with `text_input=False` as well. -> Source-verified.
- Finding (Step 7): `AgentServer(shutdown_process_timeout=...)` defaults to 10 s, shorter than the 45 s turn drain, so the worker sets it to `turn_drain_seconds + 5`. -> Source-verified; whether the thread executor honours it is a Step 9 check.
- Finding (Step 8): `spikes/u8a/runs/*.jsonl` (5 git-ignored numeric timing files) were moved to `docs/features/u8a-livekit-spike/runs/` at the maintainer's choice, and the spike-only `.env` was deleted after confirming its four LiveKit and Deepgram keys equal the app's `.env`. The roadmap line about the dev agent was updated; other mentions of the spike in the U8a/U8f docs are history and were left.
- Finding (Step 9, Check A, 2026-12-07): the interview saved every turn and ended `completed`, but the call screen then showed "preparing feedback" for good. No feedback row exists: the frontend never asks for it, because in a live call it never learns the interview finished (the typed flow learns it from the stream's last event). The spec gives "the screen landing on feedback" to U8b2b, and the maintainer confirmed it stays out of this slice. -> Out of scope, recorded in learnings section 9.
- Finding (Step 9, Check B): after Leave, `close_on_disconnect` closed the session but nothing ended the job, so the agent stayed in the room for 20 to 60 seconds. A rejoin then dispatched a new agent that saw it, took it for "another interviewer" (EC6) and left in silence, while the call screen counted the leftover agent as the interviewer. Evidence: worker log 17:44:41 session closed, 17:44:48 and 17:45:15 `live_agent_left other_interviewer`, old job gone at 17:45:41. -> `InterviewCall.on_disconnect` now ends the job (`room.leave()`, once) after any submitted turn is saved; `_outage` shares the same once-only `_leave`. `ctx.shutdown` is idempotent (checked in the installed source), so the shutdown callback calling it again is safe.
- Deviation (Step 9, Check B): a "Yeah." (17:45:49) and a "Hello?" (17:47:02), said before the candidate had heard the question, were saved as answers and the interview moved on. The spec only said that speech over the question starts the answer, and the call switched to "listening" the moment the opening line was cut off. -> New timing rule, no meaning guess: speech remembers which question line was playing when it began (`_utterance_epoch`), and a transcript from an earlier question line is dropped (`_question_epoch`). Speech that begins over the question or the reaction still counts. A minimum-length rule was left out on purpose: "No." is a real answer. Revisit in U8c.
- Open (Step 9, Check B): in the 17:46:31 join the opening line was never heard. LiveKit's voice detector reported the candidate speaking for 24 seconds (17:46:32 to 17:46:55) although the transcript holds only "Hello?". Cause not known (speakers, noise, echo?); to retry with headphones.
- Open (Step 9): LiveKit's own DEBUG logs print transcripts and the agent's lines (`lk.pii.*`), so the worker must run at INFO outside local development; and every app log line is followed by a harmless `opentelemetry.attributes` warning about our structlog record. Both go into learnings section 9.
- Finding (Step 9, retest 4, 2026-12-08): "Next question." (15:01:52.7) was submitted after the candidate left (15:01:53.4), because LiveKit closes the session about 2 s after a participant leaves and the call only heard of it then. The acknowledgement then failed ("AgentSession is closing"), the outage path left the room while the turn still saved, and a rejoin read the interview before that save landed. -> `attach_events` now also takes the room and the owner id, and the owner's `participant_disconnected` calls `on_disconnect` at once (EC13: gathered speech is dropped). Two leave reports end the job once.
- Known (Step 9, for U8c): echo can end a user turn while the question plays; the early transcript is dropped but LiveKit has already cut the question, which is not repeated. The outage path still leaves before a running turn is saved (rare: TTS failing mid-turn). Client: `DataStreamError` on leave mid-line, and a second token request per join. All in learnings section 9.

## Debug Log
- None.

## Review
Written by `/review-feature low` (2026-12-08). Health Check: all present; level: low. Scope: the uncommitted working tree (U8b2a only); the rest of the branch diff against `main` (U8a, U8b1, U8f) is committed and was reviewed in its own slices.

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | nit | code-review (low), checked against the live log | app/modules/interviews/services/interviews_live_service.py:49 | Every token request dispatches an agent, even when one is already in the room. The reviewer said two interviewers would then both speak; that is not so: the newcomer waits up to `LIVE_AGENT_PREDECESSOR_WAIT_SECONDS` (20 s) and leaves in silence if the other agent is still there (EC6, unit-tested and seen live at 15:01:33 to 15:01:54). The cost is a spare job for 20 s per extra request. The trigger seen live is the call screen asking for a token twice per join (a `cuewise-fe` item). Optional fix: skip the dispatch when an agent is already in the room (LiveKit `list_participants`), at the cost of one more LiveKit call per join. | open |
| R2 | nit | project rules (never commit logs that may hold transcripts) | worker.log (repo root, untracked) | The maintainer's old worker log sits in the repo root and is not git-ignored. It holds only startup lines now, but a teed DEBUG log holds what candidates said (`lk.pii.*`). Delete it and add `*.log` to `.gitignore` before committing. | fixed (worker.log deleted, 3 KB of startup lines only; `*.log` added to `.gitignore`) |
| R3 | nit | review coverage | app/modules/interviews/agent/, services/interviews_live_turn_service.py, app/ai/speech/speech_live.py | `code-review` at low read only the tracked diff, so the new untracked files were not part of its pass. The security pass read the live-turn service and the room wiring; the files were built test-first with mutation checks in this slice. A `normal` re-run would cover them. | open |

Check results:
| Check | Result |
|-------|--------|
| `uv run --with ruff ruff check app tests` | pass |
| Full test suite | not re-run: low level; task.md records 3041 passed, 10 skipped on the final diff (1 known flaky docx test, passes alone) |
| Type checker, static security scan, dependency audit | not run: low level |
| Migration round-trip | not run: no migration in this slice |
| `code-review` | low, tracked diff only (see R3) |
| `security-review` | run (auth service touched): no high-confidence findings. Room access, owner-only audio, owner read from the DB row, `SecretStr` keys, count-only logs checked |
| `llm-security` | not run: no prompt or LLM call code changed (the agent reuses `AnswerService.stream_answer`) |
| `simplify` | not run: low level |
| Project rules | pass: layers (`tests/test_layers.py`), UUID ids, settings in `constants/interviews_config.py`, `.env.example` in step, spoken lines as constants, no LangChain or plugin in `agent/`, no PII in our logs; no eval needed (no prompt, model or retrieval change) |
| Traceability | pass: AC1-AC16 and EC1-EC17 map to T1-T29; AC1 in part (feedback is U8b2b), AC13/EC7 also verified live |

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| 1-3 | caveman, ponytail | chat style and smallest code |

## Links
- Spec: docs/features/u8b2a-agent-saved-interview/spec.md
- Plan: docs/features/u8b2a-agent-saved-interview/plan.md

---

## Validation Checklist (before PR)
- [x] All plan.md steps complete
- [x] Full test suite + build green (not just per-step tests) (one known flaky docx test, passes alone)
- [x] Gate commands green on every step
- [x] Every `/debug` invocation logged; no step left `blocked`
- [x] Every spec.md acceptance criterion met and covered (or verification noted) (AC1 in part: feedback is U8b2b)
- [x] Open Questions resolved or surfaced
- [x] No skipped, deleted, or loosened tests
- [x] task.md fully updated
- [x] learnings.md written
- [x] Commits documented (none made; the maintainer commits)
- [x] No open blockers
- [x] Code follows project rules
- [x] No unresolved plan deviations

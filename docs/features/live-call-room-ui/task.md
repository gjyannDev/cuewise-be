# Implementation: Live call in the interview room's UI

## Status
Ready for PR (all steps done; maintainer's hands-on run reported "everything works as expected", 2026-12-14). Next: `/review-feature`.
Health Check: all present (review level: normal, 2026-12-14)
Plan review: ready (plan hash differs: recorded 17d64e00, now 50c2cae4 = plan edited after review; no plan-named file changed, both repo HEADs unchanged)
Code lives in `C:\Users\My PC\Cuewise\cuewise-fe` (lean-ctx can't reach it from this session: native Read/Edit/Write + Bash).

## Completed Steps
- [x] 1. Extract `RoomFrame` from `InterviewRoom`
- [x] 2. Extract `RoomControlBar` from `RoomControls`
- [x] 3. Reducer: mute state, the progress reread, the camera stays
- [x] 4. Port and hook: microphone mute
- [x] 5. `LiveCallScreen` on the shared room
- [x] 6. Hands-on run and wrap-up (maintainer)

## Current Step
- none (all steps complete)

## Changes Made
- (user commits manually)

## Test Results
Baseline before Step 1 (cuewise-fe `npm test`): 66 files, 1085 tests passing.
- Step 1 gates (`npx tsc --noEmit`, `npm run lint`, `npm test`): green, 67 files, 1090 tests.
- Step 2 gates: green, 68 files, 1094 tests. `RoomControls.test.tsx`, `InterviewRoom.test.tsx`, `ActiveInterview.test.tsx` unchanged and passing (AC2).
- Step 3 gates: green, 68 files, 1113 tests (red first: 5 new reducer tests and the helper tests failed for the right reason, then green).
- Step 4 gates: green, 68 files, 1121 tests (hook tests red on missing API, then green).
- Step 5 gates: `npx tsc --noEmit`, `npm run lint`, `npm test` green: 68 files, 1133 tests. `npm run build`: green with `NODE_ENV=production` (this shell sets `NODE_ENV=development`, which makes `/_global-error` prerender fail; not from this feature).
- `graphify update .` run in cuewise-fe after Step 5 (no code changed after it).
- Finalize (2026-12-14, cuewise-fe): `npx tsc --noEmit` clean, `npm run lint` clean, `npm test` 68 files / 1133 tests passing, `NODE_ENV=production npm run build` passes (the first attempt prints the Next.js security notice and exits 1, the retry compiles; same as after Step 5).
- Step 6 hands-on (AC14 and the live-only checks): maintainer reported everything works as expected. No per-check detail was given, so none is recorded.

## Tests Pending
- none. `LiveCall.tsx` has no unit test (plan): its wiring (volume, agent-stopped effect, clock, transcript state) is covered only by the maintainer's hands-on run.

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 1 | RoomFrame: one status region, stage, label, tile, progressbar | spec | AC1, EC16 | pass |
| T2 | 1 | RoomFrame: `closing` replaces avatar, captions, label, tiles | spec | EC10 | pass |
| T3 | 1 | RoomFrame: `avatarExtra` and speaking ring only while speaking | spec | AC3 | pass |
| T4 | 1 | RoomFrame: no tile without `camera`; panel only while open | spec | AC1, AC9 | pass |
| T5 | 2 | RoomControlBar: `confirm` off calls `onEnd` at once, no dialog | spec | AC8 | pass |
| T6 | 2 | RoomControlBar: `confirm` on, only the confirmation calls `onEnd` | spec | AC2 | pass |
| T7 | 2 | RoomControlBar: `main` and `buttons` positions, label, tooltip, pressed | spec | AC5 | pass |
| T8 | 2 | RoomControlBar: shortcuts popover only when on | spec | AC5 | pass |
| T9 | 3 | toggleMic flips and emits setMic; ignored outside in-call and for an old attempt | spec | AC6, EC5 | pass |
| T10 | 3 | join after a mute starts unmuted; toggleSpeaker flips with no effect | spec | AC6, D10, EC4 | pass |
| T11 | 3 | agentStoppedSpeaking in a call emits refetchInterview only | spec | AC10 | pass |
| T12 | 3 | tokenFetched emits no camera release | spec | AC4, FR4 | pass |
| T13 | 3 | liveClockRunning per phase; latestInterviewerCaption | spec | AC12, D7 | pass |

## Open Questions
- AC4 wording ("the fake port sees only the microphone published") is slightly off after the plan split; maintainer may tidy via `/feature`. Not blocking.

## Baseline Failures
- none

## Known Issues
- none

## Deviations from Plan
- Step 4 test edit done in Step 3 (see below).
- Step 5: `LIVE_CAPTION_LINES` removed (the panel lists all captions, FR8), and `LiveCall` now takes `session`, `mainNumber`, `camera` instead of `sessionId` (needed for the title bar). No scope change.
- Step 3 gate vs Step 4 test edit: removing the `releaseCamera` effect (Step 3) broke one `use-live-call.test.tsx` case that asserted the camera call order, so `npm test` could not pass at Step 3. Moved that one assertion's change (title and expected order, no "camera") from Step 4 to Step 3. The rest of the test cleanup (the `releaseCamera` collaborator, lines 48/58/69/352) stays in Step 4. No behavior or scope change. Approved by: maintainer ("continue" after checkpoint 1).
- Small shape choices inside Step 1-2 (no scope change): `RoomFrame`'s `stage.status` is a `ReactNode` (so the live call can put its spinner there in Step 5; its `<p>` is now `flex items-center gap-2`); `RoomControlBar` takes `children` rendered above the bar (Join now's review card and microphone message) and mounts `EndInterviewDialog` only when `end.confirm` is true.

## Debug Log
- none

## Review
Written by `/review-feature` (level: normal, 2026-12-14). Scope: the uncommitted working tree of `cuewise-fe` (13 modified files, 4 new files under `src/` and `tests/`; `graphify-out/` ignored). The branch `feat/enhance-ui-interview-workflow` is also 7 commits ahead of `main` with earlier work (C-series); those commits are not part of this feature and were not reviewed. Result: 0 blockers, 1 should-fix (pre-existing, outside the diff), 7 nits.

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | should-fix | npm audit | `cuewise-fe/package.json` (next 16.4.3) | `npm audit --omit=dev` reports 8 vulnerabilities (7 moderate, 1 critical). The critical one is `cross-spawn` 7.0.0 to 7.1.0 (command injection on Windows), a transitive dependency. The moderate ones include `next` 16.0.0 to 16.4.4 (cache and information-disclosure advisories), `hono`, `@hono/node-server` and `minimatch`. This is not caused by the diff: `package.json` and the lockfile are unchanged. The build prints the same Next.js notice. Needs its own task (`npm audit fix`, and `next upgrade` for Next, outside the dependency range). | open |
| R2 | nit | code-review | `src/app/(app)/interviews/_components/LiveCall.tsx:94` | The interviewer mute sets `RoomAudioRenderer volume`, which sets the audio element's `volume`. iOS Safari ignores writes to `volume`, so on an iPhone or iPad the toggle may show pressed while the interviewer stays audible. The reviewer rated it important; I rate it a nit because the spec's Out of Scope says a live call on phone browsers is not verified or claimed (U8f scope), and the hands-on run covered desktop. Worth a real-device check before anyone claims phone support. | open |
| R3 | nit | code-review | `src/modules/interviews/utils/live.utils.ts:273` | `toggleMic` works only in `in-call` and the button is disabled otherwise (EC5, as specified). `micMuted` is kept through `reconnecting` and through a return to `waiting-agent`, so a muted candidate cannot unmute until the call is back in `in-call`. The button still shows as pressed, so the state is visible, and EC5 asks for exactly this. Only an issue if the maintainer wants unmute allowed in those phases. | open |
| R4 | nit | code-review | `src/modules/interviews/hooks/use-live-call.ts:93` | Each mic toggle flips `micMuted` at once and fires `setMicEnabled` without waiting for the previous call. A fast double click can leave two calls in flight, and one rejection ends the call as "microphone stopped" (by design, per the plan, with a test). Serialising the calls or reverting the flag on failure would avoid a drop from a transient rejection. Fixed: the hook now chains the `setMicEnabled` calls on one promise (`use-live-call.ts`, `micQueueRef`), with the test "two quick toggles reach the port one after the other, in order". A failure still ends the call as "microphone stopped", as planned. | fixed |
| R5 | nit | code-review | `src/app/(app)/interviews/_components/ActiveInterview.tsx:98` | `RoomCamera` carries no `camera.error`, so a denied or missing camera shows no message in the call. I checked Join now's room: it doesn't show `cameraError` either (only the lobby does, `InterviewLobby.tsx`), so the live call matches it and this is not a regression. The camera staying on for the whole call is FR4, intended. | won't fix |
| R6 | nit | code-review, project rules | `src/modules/interviews/components/live/LiveCallScreen.tsx:175` | `CaptionList` hardcodes `aria-label="Transcript"`, and the project rule keeps copy in `constants.ts` (`CONTROL_LABELS.transcript` already exists). The same literal, plus "Stage" and "You", already sat in `InterviewRoom` before this change and moved into `RoomFrame` unchanged, so only this new use adds to it. Fixed: `CaptionList` now uses `CONTROL_LABELS.transcript`. | fixed |
| R7 | nit | code-review | `tests/modules/interviews/components/live/LiveCallScreen.test.tsx:218` | The no-agent ordering test used to assert the exact list `["Retry", fallback, "Leave"]` and now asserts `arrayContaining` plus relative order, so an extra or duplicated button on the ended screen would no longer fail it. The title bar adds buttons to the page, which is why the exact list was dropped. Scoping the query to the `alert` region would restore the exact assertion. Fixed: the test reads the buttons inside the `alert` and asserts `["Retry", fallback, "Leave"]` exactly. | fixed |
| R8 | nit | traceability | `spec.md` (AC4, AC14) | AC14 asks for screenshots of Join now and Join live side by side; the hands-on result is the maintainer's report that everything works as expected, with no screenshots or per-check notes. The spec's AC checkboxes are still unticked, and AC4's wording ("the fake port sees only the microphone published") still needs the touch-up noted under Open Questions. | open |

### Check results
| Check | Result |
|-------|--------|
| `npx tsc --noEmit` | pass |
| `npm run lint` (includes the LiveKit import rule, AC13) | pass |
| `npm test` | pass: 68 files, 1133 tests (1134 after the fixes below) |
| `npm run build` | pass with `NODE_ENV=production` (before and after the fixes) |
| After fixes R4, R6, R7 | `npx tsc --noEmit` pass, `npm run lint` pass, `npm test` 68 files / 1134 tests pass, `NODE_ENV=production npm run build` pass; `graphify update .` run in cuewise-fe |
| `npm audit --omit=dev` | 8 vulnerabilities, none from this diff (R1) |
| `code-review` | run (its own default level): findings merged above; it did not run tests or read the two new test files |
| `security-review` | not run: the diff adds no auth, storage or new input path. Captions already arrived through the same channel and render as React text (escaped); the LiveKit token handling is unchanged |
| `llm-security` | not run: no prompt or LLM call code changed |
| `simplify` | report-only, done by reading the diff: no cut found that keeps the plan's shared pieces; no change applied |
| Static security scan, migration round-trip | not run: no scanner is in the plan's gate commands; no migrations in this change |
| Project rules | one new deviation (R6); layers, LiveKit confinement, components-are-presentational and tests-mirror-src all hold |
| Traceability | AC1 to AC13 and AC15 have a passing test or a recorded check; AC7 and AC12's wiring in `LiveCall.tsx` rest on the hands-on run; AC14 per R8 |

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| all | ponytail | smallest code per step |

## Links
- Spec: docs/features/live-call-room-ui/spec.md
- Plan: docs/features/live-call-room-ui/plan.md

---

## Validation Checklist (before PR)
- [x] All plan.md steps complete
- [x] Full test suite + build green (not just per-step tests)
- [x] Gate commands green on every step (or `gate: none found` recorded)
- [x] Every `/debug` invocation logged in Debug Log; no step left `blocked` (none invoked)
- [x] Every spec.md acceptance criterion met by actual code and covered by a passing spec test (or verification noted) (`LiveCall.tsx` wiring verified by the hands-on run)
- [x] Open Questions resolved or explicitly surfaced to the user (AC4 wording surfaced; maintainer's call)
- [x] No skipped, deleted, or loosened tests; baseline failures listed separately
- [x] task.md fully updated
- [x] learnings.md written; pending measurements marked and matching Tests Pending (none pending)
- [ ] Commits documented (user commits manually; nothing committed)
- [x] No open blockers
- [x] Code follows project rules
- [x] No unresolved plan deviations

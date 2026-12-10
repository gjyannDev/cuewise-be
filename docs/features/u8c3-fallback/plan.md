# Implementation Plan: U8c3 — Fallback to the old voice flow

## Overview
When a live call ends as `no-agent` (the agent never came, or it left on an outage and none came back), the ended screen
offers "Continue with voice answers". It refreshes the interview and its messages, then opens the old record-and-send room
on the open question. All code is in `cuewise-fe`; no backend change.

## Architecture & Design
`LiveCallScreen` gets an optional `onFallback` and a `fallbackBusy` flag, and draws the button only for `no-agent`.
`LiveCall` passes them through. `ActiveInterview` owns the fallback through a new hook, `useVoiceFallback`: it calls a
new query helper `useRefreshInterview` (refetches the interview and, under the same key, its messages, and returns the
status), then either sends a completed interview to feedback, opens the old room, or returns to the lobby with a
message. The join runs in an effect after the render that carries the refreshed messages, because `turn.join` reads the
open question from the render it was created in. The reducer `reduceLiveCall` doesn't change; its existing paths are
pinned by tests.

## Approaches Considered

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. Fallback handled in `ActiveInterview` through a small hook (`useVoiceFallback`), the call screen only draws the button | The call's reducer stays about the call; the hook is testable with `renderHook` and fakes; `ActiveInterview` only wires (it already owns `turn.join`, the router and the lobby message) | **Yes**: separation of concerns, the decision lives next to the old room it opens; seams user-confirmed |
| B. A new `fallback` event and effect in `reduceLiveCall` / `use-live-call` | Keeps everything in the call's reducer, but the reducer would then know about the old room, the router and the messages query, which it never touches today | No: widens the call's pure reducer beyond the call |
| C. Close the call and leave the candidate in the lobby with a message pointing to Join now (as the 503 path) | Smallest diff, no new hook | No: the spec wants one click and fresh messages (FR2, FR3); Join now would still open on stale turns |

## Spec Requirements -> Implementation
- FR1 (button for `no-agent` only) -> Step 1
- FR2 (close, refresh, open the old room without the lobby) -> Steps 3, 4, 5
- FR3 (join only after the refresh, on the refreshed open question) -> Steps 3, 4, 5
- FR4 (completed at refresh -> feedback) -> Steps 3, 4, 5
- FR5 (refresh fails -> lobby with a message, nothing joins) -> Steps 4, 5
- FR6 (503 unchanged, pinned) -> Step 2
- FR7 (no offer on Leave, completed, other refusals) -> Steps 1, 2
- Non-functional (no new route, nothing logged) -> Step 3 (reuses the existing GETs)
- UX (secondary outline button between Retry and Leave, busy and disabled while refreshing, copy in constants,
  `role="alert"` kept) -> Steps 1, 4

## Implementation Steps
Checkpoint interval: none

All paths are in `C:\Users\My PC\Cuewise\cuewise-fe`; run commands from there.

1. **The offer on the ended screen.**
   - `constants.ts`: `LIVE_FALLBACK_LABEL` ("Continue with voice answers") and `LIVE_FALLBACK_FAILED_MESSAGE` ("We couldn't
     load your interview. Try again."), next to `LIVE_ENDED_COPY`.
   - `LiveCallScreen`: optional `onFallback` and `fallbackBusy` props. When `phase === "ended"`, `reason === "no-agent"`
     and `onFallback` is given, an outline button between the action (Retry) and Leave, same size as Leave. While
     `fallbackBusy` it is disabled, shows the spinner and sets `aria-busy`. The other reasons render as today.
   - Files: `src/modules/interviews/constants.ts`, `src/modules/interviews/components/live/LiveCallScreen.tsx`,
     `tests/modules/interviews/components/live/LiveCallScreen.test.tsx`.
   - Verify: `npx vitest run tests/modules/interviews/components/live` + gate commands.
   - Test: first. Seam (user-confirmed 2026-12-11): `LiveCallScreen` props -> rendered buttons (compare by text and
     attributes, no jest-dom).
   - Slices: 1a AC1/EC1: `no-agent` with `onFallback` shows Retry, the fallback and Leave in that order; pressing it calls
     `onFallback` once. 1b AC1/EC5: `dropped`, `mic-lost`, `other-tab` show no fallback. 1c EC11: `fallbackBusy` ->
     the button is disabled and `aria-busy="true"`. 1d: no `onFallback` -> no button.

2. **Pin the triggers in the reducer.** No reducer code change; tests only, added where the existing ones don't already
   cover the sequence.
   - Files: `tests/modules/interviews/utils/live.utils.test.ts`.
   - Verify: `npx vitest run tests/modules/interviews/utils/live.utils.test.ts` + gate commands.
   - Test: first (characterization: green on the first run is expected; a red means the spec's reading of the code is
     wrong and the step stops).
   - Seam (user-confirmed 2026-12-11): `reduceLiveCall(state, event)` -> state and effects.
   - Slices: 2a AC2/EC1: `connected` -> `agentTimeout` ends `no-agent`. 2b AC2/EC2: in call, `agentLeft` (0 remaining) ->
     `interviewRead` in progress -> `waiting-agent` with a timer -> `agentTimeout` ends `no-agent`. 2c AC2/EC3: the same,
     but `agentJoined` before the timeout -> `in-call`, no end. 2d AC2/EC6: `leave` -> idle with no reason; an
     `interviewRead` completed -> idle, `completed` true, no reason. 2e AC3/EC4: `tokenRefused` with `unavailable` -> idle,
     no reason, refusal kept (the lobby shows `LIVE_TOKEN_MESSAGES.unavailable`, already tested in `InterviewLobby`).

3. **Refresh the interview and its messages.**
   - `interviews.queries.ts`: `useRefreshInterview(id)` returns a stable async function. It invalidates
     `interviewKeys.detail(id)` with `throwOnError: true` (this refetches the active interview and messages queries, both
     under that key), then reads the interview from the cache and returns `"completed"` or `"in-progress"` like
     `useReadInterviewStatus`. A failed refetch rejects.
   - Files: `src/modules/interviews/queries/interviews.queries.ts`,
     `tests/modules/interviews/queries/interviews.queries.test.tsx` (new; a real `QueryClient` with retries off and a
     mocked `interviewsService`).
   - Verify: `npx vitest run tests/modules/interviews/queries` + gate commands.
   - Test: first. Seam (user-confirmed 2026-12-11): `useRefreshInterview(id)` via `renderHook` with a real `QueryClient`.
   - Slices: 3a AC4/EC7: with an observed interview query and messages query, calling it refetches both and resolves
     after the new messages are in the cache. 3b AC5/EC9: a completed interview -> `"completed"`. 3c AC5/EC10: the GET
     fails -> rejects.

4. **The fallback sequence.**
   - New `src/modules/interviews/hooks/use-voice-fallback.ts`: `useVoiceFallback({ refresh, join, onCompleted, onFailed })`
     returns `{ start, busy }`. `start` does nothing while busy (one refresh, one join); it awaits `refresh`. Completed ->
     `onCompleted`. In progress -> sets a pending flag; an effect after that render calls the latest `join` and clears
     it (so the join sees the refreshed messages). Rejected -> `onFailed`. `busy` is true from `start` until one of the
     three runs.
   - Files: `src/modules/interviews/hooks/use-voice-fallback.ts`,
     `tests/modules/interviews/hooks/use-voice-fallback.test.tsx`.
   - Verify: `npx vitest run tests/modules/interviews/hooks/use-voice-fallback.test.tsx` + gate commands.
   - Test: first. Seam (user-confirmed 2026-12-11): `useVoiceFallback(...)` via `renderHook`, with fake `refresh`, `join`,
     `onCompleted`, `onFailed`.
   - Slices: 4a AC4: in progress -> `join` runs once, after `refresh` resolved, and it is the `join` of the render after
     the refresh (rerender with a new `join` before resolving and assert the new one ran). 4b AC5/EC9: completed ->
     `onCompleted`, no `join`. 4c AC5/EC10: rejected -> `onFailed`, no `join`, `busy` false again. 4d AC5/EC11: `start`
     twice while busy -> one `refresh`, one `join`; `busy` true until done.

5. **Wire it into the page.**
   - `LiveCall.tsx`: optional `onFallback` and `fallbackBusy` props passed to `CallBody` -> `LiveCallScreen`.
   - `ActiveInterview.tsx` (`LiveInterview`): `useRefreshInterview(session.id)` and `useVoiceFallback` with `join` =
     stop the mic test, close the call (`setLiveOpen(false)`) and `turn.join()`; `onCompleted` = push the feedback route;
     `onFailed` = close the call and set a fallback message for the lobby. The lobby's live message shows the fallback
     message first, then the refusal message as today; Join live and Join now clear it. The call stays on screen (busy
     button) until the hook decides, so the lobby never flashes on the success path. Unmounting `LiveCall` already
     dispatches `leave` (call state reset, nothing reconnects).
   - Files: `src/app/(app)/interviews/_components/LiveCall.tsx`,
     `src/app/(app)/interviews/_components/ActiveInterview.tsx`.
   - Verify: gate commands (no unit test: wiring only, decided with the seams on 2026-12-11).
   - Test: skip (wiring; covered by Steps 1-4 and the hand check in Step 6).

6. **Hand check and docs.**
   - The maintainer runs AC6: start an interview live, answer one question, stop the worker (or start with it not
     running), wait for "The interviewer didn't join.", press "Continue with voice answers": the old room speaks the
     question the live call had open; finish the interview; the feedback opens. The worker log shows no turn from a late
     agent (EC12). Results go in `learnings.md`.
   - Files: `docs/features/u8c3-fallback/task.md`, `docs/features/u8c3-fallback/learnings.md`, the roadmap's Progress
     line for U8c3 (in `cuewise-be`).
   - Verify: the hand check's outcome written down; gate commands.
   - Test: after (real LiveKit and worker behaviour).

## Affected Files & Patterns
- `constants.ts` — two copy constants (follows `LIVE_ENDED_COPY`, `LIVE_TOKEN_MESSAGES`).
- `LiveCallScreen.tsx` — the third button; presentational, plain props (U8f rule).
- `interviews.queries.ts` — `useRefreshInterview`, beside `useRefetchInterview` and `useReadInterviewStatus` (stable
  identity per interview, like the latter).
- `use-voice-fallback.ts` — new hook; follows `use-live-call`'s "latest deps in a ref/effect" pattern for the fresh `join`.
- `LiveCall.tsx`, `ActiveInterview.tsx` — wiring only.
- Risks: the camera was released when the live call connected; the old room opens with the camera off, as after Leave
  and Join now today (the candidate can toggle it). Query retries may slow a failing refresh; the button stays busy
  meanwhile.

## Testing Strategy
- Framework & command: Vitest + Testing Library, `npx vitest run <path>`; full suite `npm test`.
- Gate commands (in `cuewise-fe`): `npm test`, `npm run lint`, `npx tsc --noEmit`. The backend has no code change; its
  suite is not rerun per step (AC7: run once at the end, `uv run pytest -q` in `cuewise-be`).
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 1 | first | |
| AC2 | 2 | first | characterization |
| AC3 | 2 | first | lobby message already tested in `InterviewLobby.test.tsx` |
| AC4 | 3, 4 | first | |
| AC5 | 3, 4 | first | |
| AC6 | 6 | after | the maintainer's hand check |
| AC7 | all | gate | |
| EC1 | 1, 2 | first | |
| EC2 | 1, 2 | first | |
| EC3 | 2 | first | |
| EC4 | 2 | first | |
| EC5 | 1 | first | |
| EC6 | 2 | first | |
| EC7 | 3, 4 | first | |
| EC8 | 6 | after | the open question repeats; nothing to build |
| EC9 | 3, 4 | first | |
| EC10 | 3, 4 | first | the lobby message itself: Step 5 wiring, seen in the hand check |
| EC11 | 1, 4 | first | |
| EC12 | 6 | after | worker log |
| EC13 | — | — | unchanged Retry path, covered by the existing `join` tests in `live.utils.test.ts` |

- Must verify, not assume: TanStack Query 5's `invalidateQueries(filters, { throwOnError: true })` rejects when a
  refetch fails (Step 3a/3c prove it); a late agent leaves after `owner_wait_seconds` with no turn (EC12, hand check).
- Open questions: none.
- Known baseline failures: none (U8c2 gates: FE 973 tests, lint and `tsc` clean).

## Blockers & Resolutions
- Stale open question after a live call -> Step 3 refreshes under `detail(id)`; Step 4 joins in the render after it.
- Double press -> Step 4's busy guard plus the disabled button (Step 1).
- Lobby flash on success -> the call stays mounted (busy) until the hook joins (Step 5).

## Trade-offs & Rationale
- The fallback lives in the page, not the call reducer -> the reducer stays about the call (Approach A).
- Reuse `invalidateQueries` on `detail(id)` instead of two explicit fetches -> one call refreshes both active queries,
  and the messages key already sits under it.
- No container test for `ActiveInterview` -> confirmed with the seams; it needs devices, router and query fakes for
  three lines of wiring, and the hand check covers it.

## Project Rules Applied
- `cuewise-be/CLAUDE.md` -> docs here, code in `cuewise-fe`; no backend change, no eval (not an AI change); never
  commit.
- U8f rules -> LiveKit stays in `LiveCall.tsx`; presentational screen with plain props; copy in `constants.ts`.
- FE conventions (handoff) -> no jest-dom, compare attributes; TDD red -> green; ponytail.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx / graphify | EC8 outage path, `wait_for_owner`, the reducer, query keys (messages under `detail(id)`) |
| ponytail | no reducer change, reuse `invalidateQueries`, no container test |
| grilling | the four test seams (confirmed 2026-12-11) |

## Ready to Implement
- All FRs mapped; every AC/EC mapped (EC13 to existing tests).
- Every step has a Test tag, files and a verify command; gate commands listed.
- Approaches filled; checkpoint interval none.
- No deviations from spec.

## Plan Review
Reviewed: 2026-12-11 | Level: low | Plan hash: 89991b15 | HEAD: a9f7386 (cuewise-fe: b00fa80)
Verdict: ready
Checked against code: 16 claims (0 graphify, 16 shell reads in `cuewise-fe`, outside lean-ctx's root): 16 ok, 0 failed, 0 unverified
Findings:
- [nit] Step 3: no test in `cuewise-fe` builds a real `QueryClient` yet; the new test makes its own (retries off) and mounts `useInterviewQuery` and `useInterviewMessagesQuery` as the observed queries, mocking `interviewsService` (`queries/interviews.queries.ts:66,98`).
- [nit] Step 3: `throwOnError` is in the installed TanStack Query (`ResultOptions`, inherited by `InvalidateOptions`); invalidating `detail(id)` matches the existing `useRefetchInterview` (`interviews.queries.ts:74`).
Fixed: none | Left open: none

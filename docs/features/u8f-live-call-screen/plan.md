# Implementation Plan: U8f — Live call screen

## Overview
A "Join live" path from the interview lobby in `cuewise-fe`: microphone first, a fresh U8b1 token, a LiveKit call with
the interviewer's state, a visualizer and captions, clear recovery for every failure, and "Leave" back to the lobby.
The same build is then used for the hands-on LiveKit checks U8b1 left open and the headphones check.

## Architecture & Design
The call's rules live in a pure reducer, `reduceLiveCall(state, event) -> { state, effects }`, like the room's
`reduceRoomTurn`. A thin hook, `useLiveCall`, runs its effects against injected collaborators: a `LivePort` (connect,
disconnect, events), the lobby's microphone check and the token mutation. The `LivePort` is implemented by one adapter
hook, the only file that imports `livekit-client`. Rendering parts that need the live room (agent state, captions,
`BarVisualizer`, `RoomAudioRenderer`) come from `@livekit/components-react` inside one call container, loaded with
`next/dynamic` only when "Join live" is used. The BFF forwarder passes `Retry-After` and `Cache-Control` through.

## Approaches Considered

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. Own reducer + `LivePort` adapter; components-react only for rendering | Every rule is a pure, unit-tested function with a fake port; matches the "multi-step flows are a reducer with effects" rule; two files import LiveKit | **Yes** — maintainer's choice (2026-12-07); `cuewise-fe/CLAUDE.md` layer rules |
| B. `<LiveKitRoom>` drives connect/reconnect; screen reads hooks | Least code, but the 15 s timer, duplicate identity and new-token-per-retry rules end up as effects in components, testable only by render tests | No |
| C. `livekit-client` only, hand-written visualizer and captions | Smallest bundle, most code; contradicts the slice's settled library choice | No |

## Spec Requirements -> Implementation
- Forwarder passes `Retry-After` / `Cache-Control` (AC16) -> Step 1
- Token call, zod schema, mutation, error mapping (AC3, AC11 service side; EC3–EC7) -> Step 2
- Call rules: mic first, token, connect, waiting 15 s, duplicate identity, reconnecting, dropped, leave, mic lost (AC2,
  AC3, AC6–AC9, AC11; EC1–EC11, EC14–EC16) -> Step 3
- Running the rules: LiveKit adapter, timers, page-hide reset, no storage (AC4, AC6, AC7, AC10, AC11) -> Step 4
- Lobby button, call screen, captions, visualizer, copy (AC1, AC5) -> Step 5
- Live run, LiveKit checks, headphones check, learnings, gates (AC12–AC15; EC9, EC12, EC13 on LiveKit's side) -> Step 6

## Implementation Steps
Checkpoint interval: every 3 steps (large plan)

All paths are in `C:\Users\My PC\Cuewise\cuewise-fe` unless they start with `cuewise-be/`.

1. **Forwarder header passthrough.** In the JSON/text branch of the forwarder, copy the upstream `Retry-After` and
   `Cache-Control` headers onto the response (the binary branch already copies `Cache-Control`). No other header.
   — Files: `src/app/api/[...path]/route.ts`, `tests/app/api/[...path]/route.test.ts`
   — Verify: `npm test -- tests/app/api/[...path]/route.test.ts` + gate commands
   — Test: first. **Seam (user-confirmed 2026-12-07): the forwarder's exported handlers** (`POST`), as the existing
   route tests do. Slices: a JSON 429 keeps `Retry-After` -> a JSON 200 keeps `Cache-Control: private, no-store` -> an
   upstream without them adds none.

2. **Token service, schema, mutation and error mapping.** Add `npm install livekit-client @livekit/components-react`
   (exact versions pinned by the lockfile; record the install size and the `next build` First Load JS for the
   interviews route before and after in learnings). Add `liveTokenResponseSchema` (`url`, `token`, `room`,
   `expires_at` as an ISO datetime) and its inferred type; a `LiveService.token(id)` that posts to
   `/interviews/{id}/live-token` through `apiClient` and parses it; `useLiveTokenMutation(id)` with no cache writes
   (409 invalidates the interview detail, like the transcribe mutation); `getLiveTokenErrorResult(error)` mapping
   404 -> not found (with a back link), 409 -> no longer in progress (resync), 429 -> wait N s from `Retry-After`
   (default 60 if missing), 503 / network / timeout -> unavailable (Join now still works); 401 is left to the existing
   session-expired redirect. Copy goes in `constants.ts`.
   — Files: `package.json`, `package-lock.json`, `src/modules/interviews/schemas/interviews.schema.ts`,
   `src/modules/interviews/types/interviews.types.ts`, `src/modules/interviews/services/live.services.ts`,
   `src/modules/interviews/queries/live.queries.ts`, `src/modules/interviews/queries/interviews.keys.ts`,
   `src/modules/interviews/utils/live.utils.ts`, `src/modules/interviews/constants.ts`;
   tests `tests/modules/interviews/services/live.services.test.ts`, `tests/modules/interviews/utils/live.utils.test.ts`
   — Verify: `npm test -- tests/modules/interviews/services/live.services.test.ts tests/modules/interviews/utils/live.utils.test.ts` + gate commands
   — Test: first. **Seams (user-confirmed 2026-12-07): `liveService.token(id)` and `getLiveTokenErrorResult(error)`.**
   Slices: the service posts to the right path and parses the four fields -> a body missing `token` is rejected ->
   404 -> 409 (resync) -> 429 with `Retry-After: 12` -> 429 without it -> 503 -> no response.

3. **The call reducer.** `reduceLiveCall` and `initialLiveCallState` in `live.utils.ts`. Phases: idle (lobby), checking
   mic, fetching token, connecting, waiting for agent, in call (agent state from events), reconnecting, ended with a
   reason (left, no agent, other tab, dropped, mic lost, token refused). Effects are plain data: check mic, fetch token,
   connect `{url, token}`, disconnect, start/stop the 15 s agent timer, release camera, refetch interview. Rules: mic
   not ready -> no token effect; every join, rejoin, retry and "use this tab" emits a fresh fetch-token effect (never
   reuses a token); Leave in any phase emits disconnect and returns to idle; a stale event from an earlier attempt is
   ignored (attempt counter, like the room's generation); 429 sets a "join live disabled until" time.
   — Files: `src/modules/interviews/utils/live.utils.ts`, `src/modules/interviews/types/interviews.types.ts`;
   test `tests/modules/interviews/utils/live.utils.test.ts`
   — Verify: `npm test -- tests/modules/interviews/utils/live.utils.test.ts` + gate commands
   — Test: first. **Seam (user-confirmed 2026-12-07): `reduceLiveCall(state, event)`.** Slices, one behaviour each:
   join with mic ready -> fetch token (AC2) -> mic check false -> back to idle, no fetch; the lobby's existing `mic`
   message shows the reason (EC1, EC2) ->
   token ok -> connect with exactly that url and token, release camera (AC4) -> each token refusal -> its result and
   no connect (AC3, EC3–EC6) -> 409 -> refetch effect (EC4) -> 429 -> join disabled until time (EC5) -> connected ->
   waiting + start timer -> agent joined -> in call, stop timer -> timer fired -> no agent (EC8, AC7) -> retry -> new
   fetch (AC11) -> duplicate identity -> other tab (EC9, AC8) -> use this tab -> new fetch -> reconnecting -> resumed
   (EC10, AC9) -> disconnected for good -> dropped (EC11) -> mic lost (EC16) -> leave while connecting -> disconnect,
   idle (EC15, AC6) -> leave in call -> disconnect, idle -> stale event from an old attempt -> ignored.

4. **The LiveKit adapter and the call hook.** `use-live-room.ts` implements `LivePort` over a `livekit-client`
   `Room`: connect with the url and token, publish the microphone with echo cancellation (and nothing else),
   disconnect, and map Room events to the reducer's events (connected, agent participant joined, reconnecting,
   reconnected, disconnected with reason, duplicate identity, local mic track ended). It exposes the `Room` for the
   rendering container. `use-live-call.ts` holds the reducer state, runs effects against the injected port, microphone
   check, token mutation and camera release, owns the 15 s timer, and disconnects and resets in a layout-effect cleanup
   (page hidden under `cacheComponents`, EC14). The token lives only in the effect payload passed to `connect`. Add an
   ESLint `no-restricted-imports` rule: `livekit-client` only in `use-live-room.ts`, `@livekit/components-react` only in
   the call container (Step 5). Flat config replaces a rule's options when two blocks match one file, so the LiveKit
   block `ignores` the media kit's files and the media block (`eslint.config.mjs:11`) gets the two LiveKit paths added
   to its own options. `checkMic` is the recorder's existing `check()` (`Promise<boolean>`, `use-audio-recorder.ts:238`);
   the denied/missing reason stays in the lobby's `mic` prop. Look up exact event and reason names with the
   `reading-livekit-docs` skill before writing the adapter (`DisconnectReason.DUPLICATE_IDENTITY`, `RoomEvent.*`).
   — Files: `src/modules/interviews/hooks/use-live-room.ts`, `src/modules/interviews/hooks/use-live-call.ts`,
   `src/modules/interviews/types/interviews.types.ts`, `eslint.config.mjs`;
   test `tests/modules/interviews/hooks/use-live-call.test.tsx`
   — Verify: `npm test -- tests/modules/interviews/hooks/use-live-call.test.tsx` + gate commands
   — Test: first for `use-live-call`. **Seam (user-confirmed 2026-12-07): `useLiveCall({ port, checkMic, fetchToken,
   releaseCamera, refetch })` with a fake `LivePort`.** Slices: join runs mic -> token -> connect in order (AC2, AC4)
   -> no agent after 15 s with fake timers (AC7) -> retry calls the token fetch again (AC11) -> hide/unmount
   disconnects (EC14, AC6) -> during a whole join, `localStorage`, `sessionStorage`, `indexedDB.open` and
   `document.cookie` setters are never called with the token, and `location` never holds it (AC10).
   `use-live-room.ts` is Test: after (depends on LiveKit's real events): covered by the hands-on run in Step 6.

5. **The lobby button and the call screen.** Lobby: a "Join live" button next to "Join now" (disabled with a countdown
   label while a 429 wait runs; its refusal message under the buttons). Presentational components in
   `components/live/`: `LiveCallScreen` (status line from the phase, the visualizer slot, captions, Leave; the ended
   states with their message and actions), `LiveCaptions` (labelled lines of both speakers, last few, interim marked,
   `aria-live="polite"`). The container `LiveCall.tsx` in `src/app/(app)/interviews/_components/` wraps the room in
   components-react's room context, reads the agent state, the transcriptions and the agent's audio track, renders
   `BarVisualizer` and `RoomAudioRenderer`, and passes plain props down. `ActiveInterview`'s `LiveInterview` loads it
   with `next/dynamic` (`ssr: false`) and switches between the lobby, the normal room and the live call. Copy and the
   15 s constant in `constants.ts`. Add any missing shadcn primitive with the CLI.
   — Files: `src/modules/interviews/components/room/InterviewLobby.tsx`,
   `src/modules/interviews/components/live/LiveCallScreen.tsx`, `src/modules/interviews/components/live/LiveCaptions.tsx`,
   `src/app/(app)/interviews/_components/LiveCall.tsx`, `src/app/(app)/interviews/_components/ActiveInterview.tsx`,
   `src/modules/interviews/constants.ts`; tests `tests/modules/interviews/components/room/InterviewLobby.test.tsx`
   (extend or create), `tests/modules/interviews/components/live/LiveCallScreen.test.tsx`
   — Verify: `npm test -- tests/modules/interviews/components` + gate commands
   — Test: after (UI). Cases: the lobby shows "Join live" only for an in-progress interview, the read-only room has
   neither (AC1) -> each phase renders its status and actions, captions label both speakers and mark interim text
   (AC5) -> the 429 countdown disables the button (EC5).

6. **Hands-on live run, learnings, gates and graph.** With the U8a spike agent in Run A
   (`uv run --group spike python -m spikes.u8a.u8a_agent dev --mode a --run u8f-1`) and `LIVEKIT_AGENT_NAME=u8a-spike`
   in `cuewise-be/.env`: join from the lobby, 3+ turns, Leave (AC12); a second tab (EC9); a held-back token older than
   10 minutes (EC12); a token used for another room name (EC13 a); a call kept past 10 minutes (EC13 b); leave and
   rejoin while the room is open, does the agent come back (EC13 c); 10 turns with headphones and 10 on speakers,
   interrupted share from the run files with `spikes.u8a.u8a_summary` (AC14). Write
   `cuewise-be/docs/features/u8f-live-call-screen/learnings.md` (pass/fail per check, numbers, bundle size, what U8b2
   must change if EC13 c fails). Run the gates in `cuewise-fe`, then `graphify update .` in `cuewise-fe` and in
   `cuewise-be` (docs).
   — Files: `cuewise-be/docs/features/u8f-live-call-screen/learnings.md`, `cuewise-be/docs/features/u8f-live-call-screen/task.md`
   — Verify: gate commands + the hands-on checklist above, each result written down
   — Test: skip (manual live run; AC15 is the gate run itself). The maintainer runs the live checks (real keys, a
   real microphone); `/implement` stops at this gate with the checklist and marks the results **pending** until then.

## Affected Files & Patterns
- `src/app/api/[...path]/route.ts` — header passthrough (two headers, JSON branch).
- `src/modules/interviews/{services,queries,schemas,types,utils,hooks,components/live}` — the new live call; follows
  `voice.services.ts` / `voice.queries.ts` / `voice.utils.ts` (`getTranscribeErrorResult`) and `room.utils.ts`
  (`reduceRoomTurn`, effects as data, a generation counter for stale events).
- `src/app/(app)/interviews/_components/ActiveInterview.tsx` — the container that already wires devices; it gains the
  live switch and owns the dynamic import. `InterviewLobby.tsx` — one more button and a message line.
- `eslint.config.mjs` — import restriction for the two LiveKit packages.
- Patterns: `useEndedSession` / room reset in a layout-effect cleanup for `cacheComponents`; `useMutationCallbacks` for
  toasts; `apiClient` only in services.
- Risks: `livekit-client` is large (17 MB unpacked; the shipped bundle is far smaller but not measured): dynamic import
  keeps it off the normal room; the number goes in learnings. components-react 2.9.26 peers `livekit-client ^2.20.1`
  and `react >=18` (React 19.3 is in range; not yet built here, checked by Step 2's build). The hook names for agent
  state and transcriptions changed across components-react versions: confirm them with `reading-livekit-docs`.

## Testing Strategy
- Framework & command: Vitest + Testing Library (`npm test -- <path>`), happy-dom; fakes in `tests/helpers/`.
- Gate commands (in `cuewise-fe`): `npm test`, `npm run lint`, `npm run build`.
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 5 | after | lobby component test |
| AC2 | 3, 4 | first | reducer + hook order |
| AC3 | 2, 3 | first | mapping + reducer |
| AC4 | 3, 4 | first | connect args, mic options, camera release |
| AC5 | 5, 6 | after | component test on props; live run |
| AC6 | 3, 4 | first | leave / hide / leave while connecting |
| AC7 | 3, 4 | first | fake timers |
| AC8 | 3 | first | duplicate identity event |
| AC9 | 3 | first | reconnecting / dropped events |
| AC10 | 4 | first | storage spies |
| AC11 | 3, 4 | first | fetch count |
| AC12 | 6 | skip | hands-on |
| AC13 | 6 | skip | hands-on, LiveKit behaviour |
| AC14 | 6 | skip | hands-on, numbers |
| AC15 | 6 | skip | gate run |
| AC16 | 1 | first | forwarder test |
| EC1, EC2 | 3 | first | |
| EC3–EC6 | 2, 3 | first | |
| EC7 | — | existing | `redirectIfSessionEnded` / interceptor, already tested |
| EC8 | 3, 4 | first | |
| EC9 | 3, 6 | first, skip | our side in the reducer; LiveKit's disconnect verified live |
| EC10, EC11 | 3, 6 | first, skip | our side; real reconnect behaviour live |
| EC12 | 6 | skip | LiveKit refusing an expired token |
| EC13 | 6 | skip | three live checks; c is `expected: unknown` |
| EC14, EC15 | 3, 4 | first | |
| EC16 | 3, 6 | first, skip | our side; how the SDK reports it, live |

- Must verify, not assume: the duplicate-identity disconnect reason; reconnect events; how a lost mic track is
  reported; an expired token refused; room scoping; a connected call past 10 minutes; agent re-dispatch on rejoin.
- Open questions: EC13 c (`expected: unknown`, settled by the live run).
- Known baseline failures: none seen; `/implement` records the suite's state before Step 1.

## Blockers & Resolutions
- Two LiveKit files instead of "one container" (the slice text) -> the adapter hook (client) and the rendering
  container (components) are both needed by Approach A; an ESLint rule keeps every other file LiveKit-free. Deviation
  from the slice wording, same intent.
- The microphone check -> reuse the lobby's existing `recorder.check()` (`MicCheck` states and messages), injected into
  `useLiveCall`; no second permission prompt.
- `Retry-After` never reaching the browser -> Step 1.
- Live checks need real keys and a microphone -> Step 6 is the maintainer's run; results pending until then.

## Trade-offs & Rationale
- Reducer + port over `<LiveKitRoom>` -> every rule is unit-tested without a browser or LiveKit; matches the room.
- Fresh token for every attempt -> no expiry handling on the client; the 10-per-minute limit is far above normal use.
- Dynamic import of the call container -> the normal room's bundle is unchanged.
- Audio only, camera released on "Join live" -> nothing to publish but the microphone, matching the token's grant.

## Project Rules Applied
- `cuewise-fe/CLAUDE.md` layers (service -> query -> component), `apiClient` only in services, dumb components with one
  container, reducer with effects and injected collaborators, `cacheComponents` reset in a layout-effect cleanup,
  shadcn via CLI, copy in `constants.ts`.
- `cuewise-be/CLAUDE.md`: no commits; docs in `docs/features/`; graphify update after code changes.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx / graphify | lobby, `ActiveInterview`, voice service/queries/utils, room reducer, forwarder and its tests |
| grilling (AskUserQuestion) | approach A and the four test seams confirmed |
| ponytail | no own retry loop (SDK reconnects), reuse the lobby's mic check, no token cache |
| reading-livekit-docs | to be used in Step 4 for event and reason names |

## Ready to Implement
- All spec requirements mapped to steps; every AC and EC mapped (EC7 by existing code; EC12, EC13 live)
- Gate commands listed; every step names files and a verification command
- Approaches Considered filled; checkpoint every 3 steps
- One noted deviation from the slice wording (two LiveKit files, not one), same intent

## Plan Review
Reviewed: 2026-12-07 | Level: low | Plan hash: f2d33719 | HEAD: be 2bd3088, fe 072b989
Verdict: ready
Checked against code: 42 claims (0 graphify, 40 ctx_shell grep/ls, 2 ctx_read): 40 ok, 0 failed, 2 unverified
(LiveKit event/reason names and the components-react hook names: Step 4 checks them with `reading-livekit-docs`)
Findings:
- [nit] spec.md lists AC16 before AC15 (spec issue, `/feature` if it matters)
Fixed: Step 4 ESLint rule merged with the media kit's (flat config would replace its options); Steps 3/4 `checkMic`
is the recorder's boolean `check()`, mic refusal returns to idle and the lobby's `mic` message shows the reason
Left open: none

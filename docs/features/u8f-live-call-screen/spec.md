# Feature: U8f — Live call screen

## Problem
A signed-in candidate with an interview in progress cannot take it as a live voice call. The lobby only offers the
record → upload → wait flow, so the LiveKit token route (U8b1) has no caller, and U8b2's agent has no screen to run
through. Several facts about LiveKit itself (duplicate identity, expired tokens, room scoping, agent re-dispatch) are
also still unverified, because only a real client in a real room can check them.

## Goal
From the lobby, a second button, "Join live", puts the candidate in a LiveKit call for that interview with their
microphone. They see the interviewer's state and live captions, and "Leave" brings them back to the interview page.
Every failure (microphone, refused token, dropped room, another tab, no agent) gives a clear message and a way out. The
token never touches browser storage. The live run settles U8b1's open LiveKit checks and U8a's headphones question.

## Project Conventions
- Rules consulted: `cuewise-fe/CLAUDE.md` (+ `AGENTS.md`), `cuewise-be/CLAUDE.md`, `docs/ai-engineering-upgrade-path.md`
  (U8f section and "Decided for U8f", 2026-12-07).
- Constraints:
  - **Code lives in `cuewise-fe`** (`src/modules/interviews/`, the lobby container in `src/app/(app)/interviews/_components/`);
    these docs stay in `cuewise-be/docs/features/u8f-live-call-screen/`. No backend code changes.
  - **Layers**: service → query → component. The token call is a service function through `apiClient`, parsed with
    zod, wrapped in a mutation (never cached). Components stay presentational; no service or `apiClient` import in a
    component.
  - **Next.js 16**: `cacheComponents` hides a left page instead of unmounting it, so the call must disconnect and reset
    when the page is hidden (as the interview room does).
  - **Multi-step flows are a reducer with effects** and injected collaborators (`reduceRoomTurn` pattern): the call's
    rules are pure and unit-tested with a fake LiveKit port.
  - **Dependencies** (settled in `/slice U8f`): `livekit-client` and `@livekit/components-react`, imported in one
    container only. The spec states the weight and React 19.3 / Next 16.4 support before they are added (checked in
    `/create-plan`).
  - **Auth**: the browser never sees the Bearer token: the BFF forwarder (`src/app/api/[...path]/route.ts`) turns the
    httpOnly cookie into it. The LiveKit token is held only in memory for the join.
  - **Privacy**: captions are shown, never saved by the client and never logged; the saved turns still come from the
    backend (U8b2).
  - **shadcn/ui**: missing primitives come from the CLI, never hand-written.
- Backend contract (U8b1, `docs/features/u8b1-live-token-route/spec.md`): `POST /api/v1/interviews/{id}/live-token` →
  `200 {url, token, room, expires_at}` with `Cache-Control: private, no-store`; errors `404 NOT_FOUND`,
  `409 SESSION_NOT_IN_PROGRESS`, `429 RATE_LIMITED` (with `Retry-After`), `503 LIVE_VOICE_UNAVAILABLE`, `401`/`403`.
  10 requests per user per minute. The token is valid for joining for 10 minutes.

## User Flow
1. The candidate opens an interview in progress; the lobby shows "Join now" and a new "Join live".
2. They press "Join live". The microphone is requested first; if it is denied or missing, the lobby shows the existing
   microphone message and nothing else happens.
3. A token is fetched through the forwarder. A refusal shows its message in the lobby; "Join now" stays usable.
4. The screen connects to `room` at `url`, publishes the microphone (echo cancellation on) and releases the lobby's
   camera preview. It shows "Waiting for the interviewer…".
5. The agent joins. The screen shows its state (listening, thinking, speaking), an audio visualizer and the last few
   caption lines of both speakers.
6. The candidate presses "Leave": the call disconnects and they are back on the interview page (the lobby), with the
   interview still in progress.

## Requirements

### Functional
- A "Join live" button in the lobby next to "Join now", on an interview in progress.
- The microphone is requested before the token is fetched.
- A new token for every join, rejoin and retry; never reused, cached or persisted.
- One live call screen: agent state (connecting, waiting for the interviewer, listening, thinking, speaking), an audio
  visualizer of the interviewer's voice, live captions of both speakers (labelled, last few lines, interim text marked
  until final), and "Leave".
- Audio only: the camera preview is released on "Join live"; nothing is published but the microphone.
- "Leave" disconnects and returns to the lobby of the same interview.
- Leaving the page (navigation or hide) disconnects the call and resets the screen.
- Error states, each with its own message and action (see Edge Cases).
- The BFF forwarder passes `Retry-After` and `Cache-Control` through on JSON responses. Today it rebuilds them with
  `Content-Type` only (`src/app/api/[...path]/route.ts`), so the browser sees neither the 429's wait nor the token's
  `private, no-store`.

### Non-Functional
- **Security**: the LiveKit token is held in memory only: never in `localStorage`, `sessionStorage`, IndexedDB,
  cookies, the URL or logs.
- **Performance**: the call screen is loaded only when "Join live" is used (the LiveKit libraries don't weigh on the
  normal room).
- **Reliability**: transient drops are handled by the SDK's own reconnect; the screen adds no retry loop of its own.

## UX Requirements
- Each state and error is announced to screen readers (a live region for state changes; captions in a polite region).
- Every button is keyboard-reachable with a visible focus ring, as in the existing room.
- Works on desktop Chrome, Edge, Firefox and Safari (current versions); mobile is out of scope.
- Copy lives in `src/modules/interviews/constants.ts`, like the room's.

## Constraints
- LiveKit Cloud free tier (the U8a project); the U8a spike agent (`--mode a`, agent name `u8a-spike`) stands in for
  U8b2's agent. Run A answers with a plain LLM call and does not save turns, so the interview does not advance.
- Development needs the spike agent running and `LIVEKIT_AGENT_NAME=u8a-spike` in the app's `.env`.
- The token only governs joining; a connected call is assumed to continue past 10 minutes (assumption — verify, EC13 list).

## Blockers
- None blocking the build. LiveKit-side behaviour (EC9, EC10, EC11, EC12, EC13) is verified in this slice's live run.
- The dependency weight and React 19.3 / Next 16.4 support of the two LiveKit packages are confirmed in `/create-plan`.

## Edge Cases
- **EC1:** microphone permission denied -> the lobby shows the existing denied message; no token is fetched; "Join now"
  still works.
- **EC2:** no microphone, or the browser can't record -> the existing missing/unsupported message; no token is fetched.
- **EC3:** token refused `404` -> "We couldn't find this interview." with a way back to interviews; no connection.
- **EC4:** token refused `409 SESSION_NOT_IN_PROGRESS` -> "This interview is no longer in progress."; the interview is
  refetched so the page shows its real state.
- **EC5:** token refused `429` -> "Too many attempts. Try again in N s." with N from `Retry-After`; "Join live" stays
  disabled until then.
- **EC6:** token refused `503 LIVE_VOICE_UNAVAILABLE` or the request fails / times out -> "Live voice isn't available
  right now. You can still join with Join now."; "Join live" can be tried again.
- **EC7:** session expired (`401`) -> the existing session-expired redirect to sign in.
- **EC8:** connected, but no agent joins within 15 s -> "The interviewer didn't join." with Retry (disconnect, new
  token, join) and Leave.
- **EC9:** the same user joins from a second tab -> the older tab is disconnected by LiveKit (duplicate identity;
  assumption — verify) and shows "You joined this interview from another tab." with "Use this tab" (new token, rejoin)
  and "Back to interview".
- **EC10:** a short network drop -> "Reconnecting…" while the SDK retries; the call resumes without user action.
- **EC11:** the SDK gives up reconnecting, or the room closes -> "The call dropped." with Rejoin (new token) and Leave.
- **EC12:** a token older than 10 minutes is used to join -> LiveKit refuses the join (assumption — verify by joining
  with a held-back token in the hands-on run; the screen never reuses tokens, so users never hit this).
- **EC13:** live-run checks owed by U8b1 (verified by hand, results written to learnings):
  - a token cannot join a room other than its own (assumption — verify);
  - a call that is connected keeps going past the token's 10 minutes (assumption — verify);
  - a rejoin while the room is still open brings the agent back -> expected: unknown (U8b1 EC13). If it doesn't,
    EC8's message appears, and U8b2 needs another way to dispatch the agent.
- **EC14:** the candidate navigates away or the page is hidden mid-call -> the call disconnects; coming back shows the
  lobby, not a stale call.
- **EC15:** "Leave" is pressed while still connecting -> the connection is abandoned and the lobby returns; no call is
  left running.
- **EC16:** the microphone is unplugged mid-call -> "Your microphone stopped." with Rejoin and Leave (assumption —
  verify how the SDK reports it).

## Acceptance Criteria
- [ ] **AC1:** the lobby of an interview in progress shows "Join live" next to "Join now"; a finished interview shows
  neither (the read-only room is unchanged).
- [ ] **AC2:** pressing "Join live" requests the microphone before any token request; when it is denied or missing,
  no token request is made (EC1, EC2) (unit test with a fake mic and service).
- [ ] **AC3:** each token refusal shows its own message and action (EC3–EC7); the 409 case refetches the interview;
  the 429 case keeps "Join live" disabled for `Retry-After` seconds (unit tests on the error mapping and reducer).
- [ ] **AC4:** a successful token leads to a connect with exactly that `url` and `token`, the microphone published
  with echo cancellation, and the camera released (unit test with a fake LiveKit port).
- [ ] **AC5:** the call screen shows the agent state (connecting, waiting, listening, thinking, speaking), the
  visualizer, and labelled captions of both speakers with interim text marked (component tests on props; hands-on run).
- [ ] **AC6:** "Leave", leaving the page and "Leave" while connecting each disconnect and return to the lobby with no
  call left running (EC14, EC15) (reducer and hook tests).
- [ ] **AC7:** no agent within 15 s shows EC8's message; Retry fetches a new token and rejoins (fake timers).
- [ ] **AC8:** a duplicate-identity disconnect shows EC9's message; "Use this tab" fetches a new token and rejoins.
- [ ] **AC9:** reconnecting shows "Reconnecting…"; a final disconnect shows EC11's message with Rejoin (fake port events).
- [ ] **AC10:** the token is never written to `localStorage`, `sessionStorage`, IndexedDB or `document.cookie`, and is
  not in the URL (test spying on the storage APIs during a join).
- [ ] **AC11:** every join, rejoin and retry makes a new token request; none is reused (test counting service calls).
- [ ] **AC12:** a hands-on live run with the U8a spike agent: join from the lobby, talk for at least 3 turns, leave, and
  land on the lobby with the interview still in progress; written to learnings.
- [ ] **AC13:** the learnings record what LiveKit did for each of EC9, EC12 and the EC13 checks (pass/fail with the
  observed behaviour); the rejoin result says whether U8b2 needs another agent dispatch.
- [ ] **AC14:** headphones check: 10 turns with headphones and 10 on speakers with the spike recorder; the share of
  turns flagged interrupted for each, next to U8a's 60–67%, in learnings.
- [ ] **AC16:** a forwarded JSON response keeps the upstream `Retry-After` and `Cache-Control` headers (forwarder test).
- [ ] **AC15:** `npm test`, `npm run lint` and `npm run build` pass in `cuewise-fe`.

## Out of Scope
- The agent, the voice turn, saving turns, answer gathering, landing on feedback after a call (U8b2): the spike agent
  doesn't complete interviews.
- Barge-in UI, turn-taking tuning and the old voice flow as a fallback inside the call (U8c).
- Saving or exporting captions, any client-side transcript.
- Video, screen share, mobile layouts, a second speech vendor, noise filters (Krisp).
- Backend changes: U8b1's route is used as is.

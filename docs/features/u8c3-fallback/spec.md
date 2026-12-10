# Feature: U8c3 — Fallback to the old voice flow

## Problem
When a live call can't start or ends on an outage, the candidate is stuck with a live-only choice. If the interviewer
never joins, or leaves on an outage (EC8: it says `LIVE_OUTAGE_LINE` and leaves), the call screen ends as `no-agent`
("The interviewer didn't join.") and offers only Retry and Leave. Retry asks for the same live call that just failed. The
old record-and-send voice flow still works, but the candidate has to know to Leave and press Join now in the lobby. Even
then the old room starts from the messages cached before the live call, so it can open on a question the live call
already moved past.

## Goal
- When the live call ends as `no-agent` (the agent never arrived, or it left on an outage and nobody came back), the
  ended screen offers "Continue with voice answers". One click opens the old voice room on the same interview, on its
  open question.
- The 503 path keeps U8f's lobby message ("You can still join with Join now"); a normal Leave, a completed interview and
  the other ended reasons don't offer the fallback.

## Project Conventions
- Rules consulted: `cuewise-be/CLAUDE.md` (layers, tests, no PII in logs), `docs/ai-engineering-upgrade-path.md` (U8c
  rules, the U8c3 section hardened 2026-12-11 by `/slice U8c3`), the U8f and U8b2b decisions on the call screen, and the
  maintainer's memory notes (defaults over confirmation questions, the maintainer runs live calls).
- Constraints they put on this feature:
  - The code is in `cuewise-fe` (Next.js, `src/modules/interviews/`); its docs live here, like U8f and U8c2.
  - The call's rules stay in the pure reducer `reduceLiveCall` (`utils/live.utils.ts`), tested with plain events; the
    LiveKit imports stay in `LiveCall.tsx`, which hands plain props to `LiveCallScreen`.
  - Copy lives in `src/modules/interviews/constants.ts`. Client tests compare attribute ids, no jest-dom.
  - No backend change, no new route, no new dependency. Not an AI change, so no eval run or baseline row.
  - The existing record-and-send voice flow stays untouched; the fallback only opens it.

### What the code already shows (graphify, reads)
- The token route's 503, no response and a timeout map to `kind: "unavailable"` (`getLiveTokenErrorResult`). The call
  closes to the lobby with `LIVE_TOKEN_MESSAGES.unavailable` ("Live voice isn't available right now. You can still join
  with Join now."). Join now there opens the old room.
- `agentTimeout` while `waiting-agent` ends the call with reason `no-agent` (15 s timer, U8f).
- EC8 (backend): `InterviewCall._outage` speaks `LIVE_OUTAGE_LINE`, then leaves; nothing is saved for the running turn.
  On the client: `agentLeft` (no agent left) → `readInterview` → still in progress → `waiting-agent` with the 15 s timer
  → `no-agent`. The same happens after `reconnected` when the agent is gone. So EC8 and "the agent didn't arrive" both
  end as `no-agent`; the client can't and doesn't tell them apart.
- `LIVE_ENDED_COPY["no-agent"]` = "The interviewer didn't join." with Retry; `LiveCallScreen` draws the action and Leave.
- `ActiveInterview` closes the call with `onClose({ refusal, joinDisabledUntil, completed })` and shows the lobby; the
  lobby's Join calls `recorder.stopListening()` then `turn.join()`. `turn.join` speaks the open question, which
  `useInterviewTurn` reads from the `transcript` prop (the messages query).
- After a live call only the interview detail is re-read (`useReadInterviewStatus`: `fetchQuery` on the detail key). The
  messages query (`interviewKeys.messages(id)`, under `detail(id)`) is not, so the old room would open on stale turns.
  `useRefetchInterview` invalidates `detail(id)`, which also refetches the messages.
- A late agent finds no candidate: it waits for the owner (`wait_for_owner`, `owner_wait_seconds`) and leaves without a
  turn; the room uses `close_on_disconnect=True`.

## User Flow
1. The candidate presses Join live. The interviewer doesn't arrive within 15 s, or it says the outage line and leaves and
   no interviewer comes back within 15 s.
2. The ended screen says "The interviewer didn't join." with three choices: Retry (live again), "Continue with voice
   answers" and Leave.
3. They choose "Continue with voice answers". The call is already disconnected; the page refreshes the interview and its
   messages, then opens the old voice room, which speaks the open question.
4. They answer with record-and-send as usual. When the interview completes, its feedback works as for any interview.

## Requirements

### Functional
- **FR1: The offer.** The ended screen for reason `no-agent` shows a "Continue with voice answers" button next to Retry
  and Leave. No other ended reason (`dropped`, `mic-lost`, `other-tab`) shows it.
- **FR2: What it does.** Choosing it closes the live call (as Leave does: the call state resets, nothing reconnects),
  refreshes the interview and its messages, then opens the old room directly (the same thing the lobby's Join does),
  without stopping in the lobby.
- **FR3: Fresh turns.** The old room starts only after the refresh finished, so it opens on the interview's open question
  as saved by the live call.
- **FR4: Already over.** If the refreshed interview is completed, the candidate goes to its feedback (the rule a Leave
  already follows) instead of the old room.
- **FR5: Refresh fails.** If the refresh fails, the candidate is back in the lobby with a short message saying the
  interview couldn't be loaded; nothing joins. Join now and Join live there work as usual.
- **FR6: 503 unchanged.** A refused token (`unavailable`: 503, no response, timeout) keeps returning to the lobby with
  U8f's message pointing to Join now. A test pins it as the 503 trigger.
- **FR7: No offer otherwise.** A normal Leave, a completed interview (agent left after the closing) and a token refusal
  other than `unavailable` never show the fallback button.

### Non-Functional
- No new network route: the refresh reuses the interview and messages GETs.
- Privacy: nothing new is logged or stored; no transcript text leaves the existing queries.

## UX Requirements
- The fallback button sits between Retry and Leave on the ended screen, same size; outline style like Leave, so Retry
  stays the primary action (default D2).
- While the refresh runs, the button shows it is busy and can't be pressed twice (no double join).
- Copy (default D1): button "Continue with voice answers"; refresh failure "We couldn't load your interview. Try again."
  Both in `constants.ts`.
- The ended screen keeps `role="alert"`, so screen readers announce it; the new button is a plain `<button>`.

## Constraints
- LiveKit's own behaviour is unchanged; the 15 s agent timer stays (U8f).
- The fallback can only appear about 15 s after the outage line, because the client waits for a replacement agent
  first (no signal from the agent, decided in `/slice U8c3`).

## Blockers
- None. Defaults chosen without asking (the maintainer's rule for `/feature`), open to change at review:
  - D1: the copy in UX Requirements.
  - D2: Retry stays the primary button; the fallback is secondary.
  - D3: only `no-agent` offers the fallback (`dropped`, `mic-lost`, `other-tab` don't), from `/slice U8c3`.
  - D4: a completed interview at refresh goes to feedback (FR4); a failed refresh goes to the lobby with a message (FR5).
  - D5: the outage line stays "Please rejoin in a moment and we'll pick up from this question"; Retry still covers it.

## Edge Cases
- **EC1:** the agent never arrives within 15 s -> ended screen `no-agent` with Retry, "Continue with voice answers" and
  Leave.
- **EC2:** the agent says the outage line and leaves; the interview is still in progress; no agent comes back within
  15 s -> the same screen as EC1.
- **EC3:** an agent comes back within the 15 s after an outage -> the call goes on, no fallback offered (as today).
- **EC4:** token refused with 503, no response or a timeout -> the lobby with U8f's message; no ended screen, no
  fallback button (Join now is the fallback).
- **EC5:** the call ends as `dropped`, `mic-lost` or `other-tab` -> no fallback button; the screens stay as today.
- **EC6:** the candidate presses Leave during the call, or the agent leaves after completing the interview -> no
  fallback; Leave returns to the lobby (or feedback when completed), completion goes to feedback (as today).
- **EC7:** the candidate presses the fallback; the live call had saved a new question before the outage -> the old room
  speaks that question (the refreshed open question), not the one cached before the call.
- **EC8:** the outage hit mid-turn (the candidate's last answer was not saved) -> the old room asks the same open question
  again; the unsaved answer is lost, as EC8 already decided.
- **EC9:** the refreshed interview is completed -> the feedback page, not the old room.
- **EC10:** the refresh fails (network) -> the lobby with "We couldn't load your interview. Try again."; nothing joins.
- **EC11:** the candidate double-clicks the fallback -> one refresh, one join.
- **EC12:** a late agent is dispatched into the room after the candidate fell back -> it waits for the owner, times out
  and leaves with no turn saved; the old room is unaffected. (Assumption from the code — verify in the hand check's
  worker log.)
- **EC13:** the candidate presses Retry instead -> a new live join with a new token, as today; the fallback is offered
  again if it ends `no-agent` again.

## Acceptance Criteria
- [ ] **AC1:** `LiveCallScreen` test: for reason `no-agent` the ended screen shows Retry, "Continue with voice answers"
  and Leave, and pressing the fallback calls its handler (EC1, EC2). For `dropped`, `mic-lost` and `other-tab` the
  fallback is absent (EC5).
- [ ] **AC2:** reducer tests (`live.utils`): the agent not arriving, and an agent that leaves with the interview still in
  progress followed by the 15 s timeout, both end as `no-agent` (EC1, EC2); an agent that returns within the timer keeps
  the call (EC3). A normal Leave and a completed read end without an ended screen (EC6).
- [ ] **AC3:** test: a 503 token refusal returns to the lobby with `LIVE_TOKEN_MESSAGES.unavailable` and no fallback
  button (FR6, EC4).
- [ ] **AC4:** test: choosing the fallback closes the call, refreshes the interview and its messages, and opens the old
  room only after the refresh finished, on the refreshed open question (FR2, FR3, EC7).
- [ ] **AC5:** tests: a completed interview at refresh leads to its feedback (EC9); a failed refresh leaves the lobby
  with the failure message and nothing joined (EC10); a double press refreshes and joins once (EC11).
- [ ] **AC6:** checked by hand (the maintainer): an interview started live, with the worker stopped mid-call or not
  running, continues in the old voice flow on the same question; finishing it opens its feedback. The worker log shows
  no turn saved by a late agent (EC12).
- [ ] **AC7:** `cuewise-fe` tests, lint and type check pass; the backend suite is unchanged (no backend code).

## Out of Scope
- **A signal from the agent that skips the 15 s wait after an outage**: needs a new event channel; the database decides
  (U8b2b).
- **A health-check route** for the fallback (decided for U8c, 2026-12-09).
- **Offering the fallback on `dropped`, `mic-lost` or `other-tab`** (D3).
- **Switching back from the old room to a live call in the same visit**, and a text-only fallback.
- **Changing the outage line** or any backend change (D5).
- **Switching automatically** without the candidate choosing it.
- **Saving the answer lost to the outage**: EC8's "nothing saved" rule stands.

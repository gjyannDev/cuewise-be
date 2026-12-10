# Learn: the fallback to the old voice flow (U8c3)

Code is in `cuewise-fe`; paths below are relative to it.

## 1. Why it exists
The live call needs LiveKit, a worker and three vendors. Any of them can be down. Before U8c3 a candidate whose live call
failed saw "The interviewer didn't join." with Retry, which asks for the same failing call. The old record-and-send voice
flow still worked, but nothing pointed to it from the failed call, and opening it later started from turns cached
*before* the live call.

## 2. What it is
A third button, "Continue with voice answers", on the ended screen of a call that ended as `no-agent`. It refreshes the
interview and its messages, then opens the old room on the question that is open now.
- Offered only for `no-agent`. The agent never arriving and the EC8 outage both end that way: after the outage line the
  agent leaves, the client reads the interview (still in progress), waits 15 s for an agent, then ends `no-agent`
  (`src/modules/interviews/utils/live.utils.ts`, `agentLeft` / `interviewRead` / `agentTimeout`).
- A 503 on the token route never reaches that screen; it returns to the lobby with the existing message pointing to Join now.

## 3. When to use it
When a live call can't give the candidate an interviewer. Not for `dropped`, `mic-lost` or `other-tab`: those have
their own recovery (Rejoin, Use this tab), and the old flow needs the microphone too.

## 4. How it works
1. `LiveCallScreen.tsx:50` draws the button when `reason === "no-agent"` and `onFallback` is given; `fallbackBusy`
   disables it and sets `aria-busy`.
2. `ActiveInterview.tsx` (`useVoiceFallback({...})`, ~line 195) wires `start` to the button through `LiveCall.tsx`.
3. `useVoiceFallback` (`src/modules/interviews/hooks/use-voice-fallback.ts`) calls `useRefreshInterview`
   (`interviews.queries.ts:102`): `invalidateQueries` on `detail(id)` with `throwOnError: true`. The messages query sits
   under that key, so one call refetches both, and a failed refetch rejects.
4. Result: completed -> feedback route; failed -> the lobby with `LIVE_FALLBACK_FAILED_MESSAGE`; in progress -> status
   `joining`, and an effect calls `join` (stop the mic test, close the call, `turn.join()`). The join runs from an effect
   so it is the `join` of the render that already holds the refreshed messages: `turn.join` reads the open question from
   the render it was created in.
5. The call screen stays on (button busy) until the hook decides, so the lobby never flashes on the success path.

## 5. What can go wrong
- A double press runs the refresh twice: `running` ref in the hook (test "a second start while busy does nothing").
- The old room opens on a stale question: the refresh waits for the refetch, and the join is the render's own (test
  "with the real refresh, the join runs on the render that already holds the refreshed messages").
- The refresh fails: the lobby shows the message and nothing joins (test "a failed refresh reports the failure").
- `throwOnError` forgotten: a failed refetch would be swallowed. Checked by removing it: the "rejects when a refetch
  fails" test went red.

## 6. Try it yourself
Hand check (AC6, the maintainer; **pending**): start an interview live, answer one question, stop the worker (or start
without it), wait for "The interviewer didn't join.", press the new button. Predict: the old room speaks the question the
live call had open, the interview finishes, the feedback opens, and the worker log shows no turn saved by a late agent
(EC12).

## 7. What surprised me
- I first thought `refresh()` resolving was too early: a test that read `hook.result.current` right after it still showed
  the old messages. That was only "no render has happened yet": `useQuery` reads the cache at render time, so any render
  after the refetch sees fresh data. A one-tick wait I tried added nothing, and a test with that wait removed still passed,
  so the wait was dropped.
- Reducer paths for the triggers were already tested in `tests/modules/interviews/utils/live.utils.test.ts` (:245, :502,
  :332, :488, :177), so plan step 2 added no tests.
- `@testing-library`'s async `act` drains timers, so it can hide ordering bugs. Here it doesn't matter: the guard test
  asserts what `join` saw (`seenAtJoin`), not when it ran.

## 8. Check your understanding
1. Why does the 503 path not need the new button?
2. Why is the join in an effect and not in the promise callback?
3. Why does only `no-agent` offer the fallback?

<details><summary>Answers</summary>

1. The token fetch fails before any call exists, so the candidate is already in the lobby, where Join now is next to Join live.
2. `turn.join` reads the open question from the render it belongs to. An effect after the refresh state change uses the latest render's `join`.
3. The outage and "never arrived" both end that way. The other endings have their own recovery or need a microphone the old flow needs too.
</details>

## 9. Go deeper / Still open
- The fallback appears about 15 s after an outage, because the client waits for a replacement agent. A signal from the
  agent would shorten it (out of scope; needs an event channel).
- AC6 hand check **pending** (Tests Pending in `task.md`).
- The old room opens with the camera off, as after Leave and Join now today.

# Learn: the live call screen (U8f)

**Concepts:** a call as a pure reducer plus a port, tokens that are never reused, LiveKit behind two files, lazy loading a heavy SDK. **Status:** built and tested in `cuewise-fe`; the hands-on LiveKit checks (Step 6) ran on 2026-12-07 through the browser; only the spoken and hardware ones (AC12 turns, EC16, AC14) are **pending** the maintainer.

## 1. Why it exists
U8b1 can hand out a LiveKit token, but nothing in the browser used it, and several LiveKit facts (a second tab, an expired token, rejoining) could only be checked by a real client in a real room. This slice is that client: a "Join live" path from the lobby, and the place to settle those facts before the agent (U8b2) is built on them.

## 2. What it is
```
lobby "Join live" -> LiveCall (loaded on demand)
   useLiveCall  --effects-->  checkMic -> fetchToken -> LivePort.connect
        ^                                         |
   reduceLiveCall(state, event) <---- LiveKit events (use-live-room)
```
`reduceLiveCall` is a pure function: given what happened, it returns the next state and the effects to run. `useLiveCall` runs those effects. `use-live-room` is the only file that talks to `livekit-client`; `LiveCall.tsx` is the only file that uses `@livekit/components-react` (visualizer, captions, audio). Everything the screen shows arrives as plain props.

## 3. When to use it
| Do this | When | Why / limit |
|---|---|---|
| Join live | An interview in progress, microphone usable | Audio only; the camera preview is released on join |
| Join now | Always | The old record, upload, wait flow stays as it was |

**I'd revisit this when** a second client (mobile) needs the same call rules: the reducer already has no React or LiveKit in it.

## 4. How it works
| Option | Verdict |
|---|---|
| Own reducer + port, components-react only for rendering | Chosen: every rule is a unit test with no browser |
| `<LiveKitRoom>` drives connect and reconnect | Timer, duplicate-tab and fresh-token rules would live in components |
| `livekit-client` only | More code, against the settled library choice |

One join, walked: the lobby sets `liveOpen` (`ActiveInterview.tsx:185` swaps the lobby for the lazily loaded `LiveCall`, declared at `:45`). On mount the container calls `join()` -> `reduceLiveCall` (`live.utils.ts:83`) goes to `checking-mic` and asks for the effect `checkMic`. A usable mic -> `fetchToken` (a new token every time) -> `releaseCamera` + `connect` (`use-live-call.ts`). `connected` -> `waiting-agent` and the 15 s timer (`use-live-call.ts:92`); the agent joining stops it. Leave, hiding the page or unmounting dispatches `leave`, which disconnects. Every event carries its attempt number, so a late event from an earlier join is ignored.

Design points:
- A refused token goes back to `idle` with the refusal, and the lobby shows it (so "Join now" stays usable). `getLiveTokenErrorResult` (`live.utils.ts:36`) maps 404, 409, 429 (with `Retry-After`), 503 and no response.
- The forwarder now keeps `Retry-After` and `Cache-Control` on JSON (`route.ts:139`), or the browser would never see a 429's wait.
- An ESLint rule keeps LiveKit imports to those two files (`eslint.config.mjs`). Flat config replaces a rule's options when two blocks match a file, so each file gets exactly one block.
- The agent state comes from components-react's `useVoiceAssistant`, not from the reducer.

## 5. What can go wrong
| Failure | What the user sees | What the code does | Proof |
|---|---|---|---|
| Mic denied or missing | The lobby's mic message | Back to idle, no token request | `use-live-call`: "a failed mic check never asks for a token" |
| 429 | "Join live (N s)" disabled | Wait from `Retry-After`, default 60 s | `getLiveTokenErrorResult`: 429 cases; `InterviewLobby`: countdown |
| 409 / 404 / 503 | Their own message in the lobby | 409 refetches the interview | `reduceLiveCall` refusal cases; hook test "a 409 refusal refetches" |
| No agent in 15 s | "The interviewer didn't join." Retry / Leave | Disconnect, Retry fetches a new token | "no agent within 15 s", "retry asks for a new token" |
| Second tab | "You joined this interview from another tab." | Duplicate-identity disconnect -> Use this tab (new token) | "duplicate-identity disconnect" |
| Network drop | "Reconnecting…", then "The call dropped." | SDK reconnects; no retry loop of our own | reducer reconnect cases |
| Page hidden mid-call | Lobby on return | Layout-effect cleanup disconnects | "unmounting ... disconnects" |
| Token in storage or URL | Never | Token only in the `connect` effect | "the token never reaches storage, cookies or the URL" |

## 6. Try it yourself
Prediction first: with the U8a spike agent running (`uv run --group spike python -m spikes.u8a.u8a_agent dev --mode a --run u8f-1`) and `LIVEKIT_AGENT_NAME=u8a-spike` in `cuewise-be/.env`, how long until "Waiting for the interviewer…" turns into the interviewer's state? Then join from the lobby and time it. Open a second tab on the same interview: which tab gets disconnected?

## 7. What surprised me
- Bundle (`next build`, `.next/static` total): 2159 KB before the install and before the call code, 2779 KB after. The difference is one lazy chunk holding LiveKit: 661 KB raw, 175 KB gzip, listed in the interviews page's `react-loadable-manifest.json` (loaded on demand) and not in the normal room's chunks. Measured 2026-12-07.
- `next build` stops its first run with a "known security vulnerability" notice for the installed Next.js and passes on the second. Upgrading is the maintainer's call.
- components-react 2.9.26 ships no CSS in this app: the visualizer's bars are styled with Tailwind selectors on the `lk-audio-bar` classes.
- LiveKit's own event and reason names were read from the installed 2.26.2 type definitions (no docs server or `lk` available here): `RoomEvent.Reconnecting`, `Reconnected`, `Disconnected(reason)`, `DisconnectReason.DUPLICATE_IDENTITY`, `ParticipantConnected` with `isAgent`, `TrackEvent.Ended`.

Hands-on checks (Step 6), run by Claude through the browser extension on 2026-12-07 (real LiveKit Cloud, spike agent Run A). A browser can't speak, so the spoken parts stay with the maintainer:
| Check | Result |
|---|---|
| AC12: join from the lobby, agent joins, status "The interviewer is listening" | **pass** (token 200, LiveKit connected in about 2.1 s, region Japan, mic track published) |
| AC12: 3+ spoken turns, captions and bars while talking | **pass** (maintainer, one call of 5-8 minutes: status line changes, bars move, captions of both speakers accurate, the "…" marker on text still being spoken works). The agent's log `spikes/u8a/runs/u8f-2.jsonl` holds 12 turns from it |
| AC12: Leave lands on the lobby, interview still in progress | **pass** |
| AC11: every join and retry fetched a new token | **pass** (3 token requests for 3 joins/retries, all 200) |
| AC10: no JWT-shaped value in `localStorage`, JS-visible cookies, IndexedDB or the URL | **pass**; `sessionStorage` could not be read by the tool, so **unverified** |
| EC9: a second tab disconnects the first (duplicate identity) | **pass**: tab 1 showed "You joined this interview from another tab." with Use this tab / Back to interview; tab 2 got its own agent |
| EC13 c: leave and rejoin brings the agent back | **only in a new room**. Rejoining within minutes (new token each time, twice, plus Retry) ended in "The interviewer didn't join." after 15 s: the room still existed, so the token's agent dispatch was not applied again. After the room had closed (about 10 minutes empty) a fresh join got the agent ("The interviewer is listening"). Controls: the same failure happened once with the agent process stopped (that run proves nothing), then again with it running and the room still open |
| EC12: a token older than 10 minutes is refused | **pass**: LiveKit's `/rtc/validate` answered 401 for a 16-minute-old token and 200 for a fresh one (credentials never printed) |
| EC13 a: a token cannot join another room (decode `video.room` of a token locally) | **pass**: the claims hold `video.room` = the interview id, `roomJoin`, `canPublishSources: [microphone]`, no `canPublishData`, `ttl` 600 s, no name or metadata, `Cache-Control: private, no-store` |
| EC13 b: a call stays up past 10 minutes | **pass**: one call ran 36 minutes (joined about 10:46, checked 11:22) with no reconnect or drop message; the token is checked only at join |
| EC16: unplug the mic mid-call | **not verified**. The maintainer's mic can't be unplugged; taking it away at the system level left the call running with no message, although it could no longer hear them. So a mic that is cut off without its track ending (disabled, muted or removed in the OS) is not noticed by the screen. A real unplug (the track ends, `TrackEvent.Ended` -> "mic-lost") has no live proof, only the unit test |
| AC14: 10 turns on headphones and 10 on speakers, interrupted share vs U8a's 60-67% | **inconclusive**, no clean comparison: the maintainer's headphones have no noise cancellation and the room is noisy, so both setups behaved the same. One mixed run (`u8f-2`, `u8a_summary`): 12 records, 7 measured, 5 interrupted (42%), end-to-end p50 2666 ms, under the 20-turn minimum. The noise, not the audio device, drives the interruptions here. U8c should measure turn-taking in a quiet room with a headset that has a noise-cancelling mic |

A bug the live run found: the first "Join live" click after a page load was silently ignored. In dev, React StrictMode runs the call's join effect twice; the second microphone check was refused as "busy" by `useAudioRecorder.check` (`src/hooks/media/use-audio-recorder.ts`) while the first was still waiting for the microphone, so the reducer saw "mic unusable", went back to idle and closed the call with no message. The same could happen in production if Join live is pressed while the lobby's own check is still running. Fix: a check made while another is in flight now shares its answer (test: "a second check while one is still waiting for the microphone shares it" in `tests/hooks/media/use-audio-recorder.test.tsx`). The unit tests missed it because the hook tests inject a fake `checkMic`; only the real recorder has this guard.

## 8. Check your understanding
1. Why does every join fetch a new token instead of keeping the last one?
2. When would you put a rule in the reducer and when in a component?
3. How does the code keep a late LiveKit event from an old call from changing the new one?
4. What if the rejoin check (EC13 c) fails: what changes in U8b2?

<details>
<summary>Reference answers (write yours first)</summary>

1. Tokens expire (10 minutes to join) and cost nothing to mint; reusing one adds expiry handling and a way to leak it. A fresh one needs no client-side expiry logic.
2. Anything that decides what happens next (phases, timers, refusals) goes in the reducer, where it is a plain test. Components only draw what they are given.
3. Each event carries its attempt number; `reduceLiveCall` ignores an event whose attempt is not the current one, and Leave bumps the attempt.
4. Measured (EC13 c): the agent does come back, but only when the room was created fresh. A quick rejoin into the still-open room gets no agent, so U8b2 must dispatch it explicitly (an `AgentDispatch` API call at join, or when the interview's room already exists) instead of relying on the token's room configuration alone.
</details>

## 9. Go deeper / Still open
- Spec and plan: `docs/features/u8f-live-call-screen/` (spec.md, plan.md, task.md). Backend contract: `docs/features/u8b1-live-token-route/`.
- Open: AC10 `sessionStorage` (optional, the tool could not read it); EC16 with a real unplug and what to do when the mic goes silent without the track ending (a "we can't hear you" hint would need an input-level check: not built, decide in U8c); AC14 in a quiet room; the Next.js security upgrade; warming the LiveKit chunk or connection before the click (left out on purpose).
- Next: U8b2 (the agent), then U8c (turn-taking and barge-in).

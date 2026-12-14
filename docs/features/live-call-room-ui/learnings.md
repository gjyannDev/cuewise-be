# Learn: one room UI for Join now and Join live

**Concepts:** sharing a UI through slots and grouped props, a reducer that owns mute rules, headless engine vs. our own look (LiveKit), reacting to an external event from an effect. **Status:** built and gated (tsc, lint, 1133 tests, production build); the maintainer ran the hands-on checks with the real agent (AC14) and reported that everything works as expected. Written 2026-12-13, hands-on result recorded 2026-12-14.

## 1. Why it exists
"Join now" opened the full interview room (title bar with progress, dark stage, camera tile, round control bar, transcript). "Join live" opened a bare column at the top of the page: one status line, a small visualizer, a caption list and a "Leave" button. Same interview, two products that looked unrelated. U8f only asked for "state, visualizer, captions and Leave", and the live screen was rendered on its own instead of inside the room.

## 2. What it is
The room's look now lives in two shared presentational pieces: `RoomFrame` (title bar, stage, status region, camera tile, transcript panel or phone drawer) and `RoomControlBar` (the floating round bar). Each room has an adapter that maps its own state onto them: `InterviewRoom` / `RoomControls` for Join now (saved turns and a turn reducer), `LiveCallScreen` for Join live (call state and captions). Only the parts that really differ are slots or data: the visualizer under the avatar, the microphone toggle, the captions as the transcript.

```
Join now:  InterviewRoom ─┐                     ┌─ RoomFrame      (stage, title bar, transcript)
                          ├─ plain props/slots ─┤
Join live: LiveCallScreen ┘                     └─ RoomControlBar (clock, camera, speaker, end, transcript)
```

## 3. When to use it
| Do this | When | Why / limit |
|---|---|---|
| Extract a shared frame with slots, keep an adapter per entry | Two entries must look the same but get their data from different sources | Join now's props and tests stay untouched (AC2); LiveKit stays out of the shared files (AC13) |
| Describe a room's own round buttons as data (`buttons`) | A bar differs by a button or two | No `LiveControls` file; the bar owns its classes and tooltip helper |
| Put mute flags in the call's reducer | A rule like "unmute on every join" or "ignore while connecting" | It is a pure function, tested without a DOM or a LiveKit room |
| Use `RoomAudioRenderer`'s `volume`, not `muted` | Silencing the interviewer in this tab | `muted` makes the server stop sending, which would freeze the visualizer |

**I'd revisit this when** a third entry joins the room, or the two reducers (`reduceLiveCall`, `reduceRoomTurn`) need to share rules; today they model different flows.

## 4. How it works
Options considered (details in the plan): (A) shared frame plus adapters, chosen; (B) generalize `InterviewRoom`'s props, rejected because it breaks Join now's tests; (C) fake a `RoomPhase` for the live call, rejected as a hack that misreports state; (D) LiveKit's ready-made control bar, rejected: it changes the room behind our reducer's back, publishes video, needs a new styles dependency and cannot render in Join now.

One interviewer turn in a live call, through the real code:
1. The interviewer starts speaking: `useVoiceAssistant()` reports `speaking` in `CallBody`; `LiveCallScreen` gets `call.speaking` and `RoomFrame` draws the ring (`RoomFrame.tsx`, the `stage.speaking` block).
2. It stops: the effect in `LiveCall.tsx:151-155` sees `speaking → something else` and calls `agentStoppedSpeaking` (an external event, so an effect and a ref, not derived state).
3. The hook sends `{ type: "agentStoppedSpeaking", attempt }` with the current attempt (`use-live-call.ts`); the reducer emits `refetchInterview` only in `in-call` (`live.utils.ts:282`).
4. The effect runs `refetch()`; the saved turns move; `ActiveInterview` passes `turn.view.mainNumber` down and the title bar's progress follows (at most one turn behind).

The microphone mute: toggle → `toggleMic` (only `in-call`, `live.utils.ts:273`) → effect `setMic` → `port.setMicEnabled` (`use-live-call.ts:93`, `use-live-room.ts:62`) → LiveKit mutes the already published track. A failure ends the call as "microphone stopped".

The camera is built once as `RoomCamera` (`ActiveInterview.tsx:99`) and handed down whole; the call no longer releases it, so Leave returns to a lobby with the preview still on.

## 5. What can go wrong
| Failure | What the user sees | What the code does | Proof (test name) |
|---|---|---|---|
| Mute pressed while connecting or reconnecting | Nothing; the toggle is disabled | The reducer ignores `toggleMic` outside `in-call` | `live.utils.test`: "toggleMic while %s does nothing (EC5)"; `LiveCallScreen.test`: "the microphone toggle is disabled while %s (EC5)" |
| Rejoin after a mute | New call starts unmuted | `join` resets both flags | "a new join after a mute starts unmuted (D10, EC4)"; hook test "a rejoin connects unmuted…" |
| The port can't mute | "Your microphone stopped." | `setMic` rejection becomes `micLost` | hook test "a mute that fails ends the call as mic-lost" |
| The progress reread fails | The bar keeps its last value, no message | `refetch` errors are swallowed; the call is unaffected | hook test "a refetch that rejects leaves the call as it was (EC7)" |
| A late toggle from an earlier join | Nothing | Events carry the attempt number | "a toggleMic from an earlier join is ignored" |
| The call ends on its own | The reason and its actions in the stage; no control bar | `closing` slot, no footer | `LiveCallScreen.test`: "%s shows its message in the stage… (EC8, EC10)" |
| Join now regresses after the extraction | (would look different) | Join now's props are unchanged | `RoomControls.test`, `InterviewRoom.test`, `ActiveInterview.test` pass with unchanged assertions |

## 6. Try it yourself
Prediction first, then run the app (API, agent, `npm run dev`):
1. Open one interview, press Join now, then (another interview or after leaving) Join live. **Predict:** the two rooms look the same except for the control set. Compare screenshots.
2. In the live call mute your microphone and speak. **Predict:** the agent hears nothing and does not answer; your caption stops.
3. Mute the interviewer. **Predict:** silence, but the caption and the visualizer keep moving.
4. Answer two questions. **Predict:** the progress bar moves after each question, maybe one turn late. This is the open risk below.
5. Press Leave. **Predict:** the lobby returns with your camera preview still on.

## 7. What surprised me
- Removing the `releaseCamera` effect broke a test I had planned to touch one step later, so the "camera" entry in the hook's recorded call order moved earlier (task.md, Deviations). Order of steps matters when a gate runs `npm test` after each one.
- `npm run build` fails in this shell because `NODE_ENV=development` is set (`/_global-error` prerender, "useContext of null"). `NODE_ENV=production npm run build` passes (2026-12-13, Next 16.4.3). Not caused by this feature.
- **Hands-on run (AC14), 2026-12-14:** the maintainer ran the live call against the real agent and reported "everything is working as expected". That covers the checks listed in section 6 and the ones the unit tests can't reach (`LiveCall.tsx` wiring): progress after each question, `volume` 0 with a moving visualizer, a muted microphone across a reconnect, the published tracks, the 360 px layout. No per-check numbers or screenshots were recorded, so none are claimed here. If the progress ever lags a turn, the fallback in section 8 (answer 4) is the fix.

## 8. Check your understanding
1. Why does the live call put the mute flags in the reducer instead of using LiveKit's track-toggle hook?
2. When would `RoomAudioRenderer`'s `muted` be the wrong choice, and why is `volume` right?
3. How does the code make sure a toggle from an earlier join cannot affect the new call?
4. What would you change if the progress bar lags one turn behind?

<details>
<summary>Reference answers (write yours first)</summary>

1. The mute state would then live inside LiveKit, outside `reduceLiveCall`, so "ignored while connecting" and "every join starts unmuted" could not be tested without a room.
2. `muted` makes the server stop sending the audio, so the visualizer (which reads that audio) would freeze; `volume` 0 only silences playback in this tab.
3. Every event carries the attempt number and the reducer ignores one that doesn't match the state's; the hook reads the current attempt when the toggle is called.
4. Also reread when the candidate's caption goes final (one more GET per turn), as the plan's risk note says.

</details>

## 9. Go deeper / Still open
- Spec: `docs/features/live-call-room-ui/spec.md`; plan: `docs/features/live-call-room-ui/plan.md`; earlier slices: `docs/features/u8f-live-call-screen/`, `docs/features/interview-room/`.
- Still open: the spec's AC4 wording touch-up (maintainer's call); the Next.js security notice printed by the build (this version, 16.4.3, is flagged as affected; a separate task, not run). Nothing else pending.

# Implementation Plan: Live call in the interview room's UI

## Overview
Pull the room's frame (title bar, dark stage, status region, camera tile, transcript panel or drawer) and its round
control bar out of Join now's components into two shared presentational pieces, then render the live call on them, so
"Join live" and "Join now" share one room UI (spec: `docs/features/live-call-room-ui/spec.md`).

All code is in `cuewise-fe`; every path below is relative to it. These docs stay in `cuewise-be/docs/features/`.

## Architecture & Design
- **`RoomFrame`** (new, `components/room/`): the viewport-high room with the title bar, the stage section (dark
  surface, avatar with the speaking ring, a slot under the avatar, captions, the one status region, the "Interviewer"
  label, the candidate's tile, an overlay slot and a closing slot), the footer under the stage, and the transcript
  beside it (desktop) or in a bottom drawer (phone). Only plain props and slots.
- **`RoomControlBar`** (new, `components/room/`): the floating round bar: the clock on the left, then the camera, the
  interviewer mute, the red phone button (with or without the End dialog), the transcript toggle and the optional
  shortcuts popover. The controls only one room has come in as a `main` node (Join now's Answer pill) and a list of
  round `buttons` described as data (Cancel and Replay for Join now, the microphone toggle for live).
- **Join now** keeps its public components: `InterviewRoom` maps its phase and transcript onto `RoomFrame`, and
  `RoomControls` builds its bar from `RoomControlBar`. Their props don't change, so their tests are the refactor's
  safety net (AC2).
- **Join live**: `reduceLiveCall` gains the microphone mute, the interviewer mute, and "the interviewer finished
  speaking → reread the interview". It also stops releasing the camera. `LivePort` gains `setMicEnabled`.
  `LiveCallScreen` renders `RoomFrame` + `RoomControlBar`. `LiveCall.tsx`, still the only components-react importer,
  feeds it: the agent state, the visualizer, the `RoomAudioRenderer` volume, the clock and the transcript toggle.
  `ActiveInterview` passes the session, the progress number, the camera and the initials down.
- **Prop groups** (added 2026-12-13 at the maintainer's request): the new components take props grouped by concern
  instead of long flat lists, so a concern travels down the tree as one value.
  - Three shared types in `interviews.types.ts`, added in Step 1:
    - `RoomCameraTile` `{ stream, initials }`, what the stage shows;
    - `RoomCameraControl` `{ on, starting, onToggle }`, what the bar needs;
    - `RoomCamera`, both together.
  - `ActiveInterview` builds `RoomCamera` once, and the live path hands it on untouched.
  - The other groups (`stage`, `transcript`, `speaker`, `end`, `buttons`, `room`, `call`, `mute`, `actions`) are local
    prop types of the component that takes them.
  - `InterviewRoom`'s and `RoomControls`' own props stay flat and unchanged (AC2). They build the groups when they
    call the shared pieces.

## Approaches Considered

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. Extract a shared `RoomFrame` + `RoomControlBar`; `InterviewRoom`/`RoomControls` and `LiveCallScreen` adapt onto them | Two new files and a refactor of two working components, but each room keeps its own adapter, Join now's props and tests stay as they are, and LiveKit stays out of the shared pieces | **Yes**: meets AC2 and AC13 directly; both new files are reused by two files, so they pass the FE "earn its file" rule 1 (and `RoomFrame` holds the phone drawer logic, so it isn't a layout-only wrapper) |
| B. Generalize `InterviewRoom` / `RoomControls` props so both rooms call them directly | No new files, but `InterviewRoom`'s props move from "phase + transcript" to "status, speaking, captions, overlay…", so Join now's container must compute stage pieces and every Join now test changes | No: breaks AC2 and moves stage logic into the container |
| C. Render the live call inside `InterviewRoom` by passing a synthetic `RoomPhase` and the live pieces through `closing`/`footer` | No refactor at all, but the stage would read captions and status from Join now's transcript and phase, which a live call doesn't have | No: a hack that misreports state |
| D. LiveKit's ready-made UI for the live room (`ControlBar` / `VoiceAssistantControlBar`, `TrackToggle`, `DisconnectButton`, `VideoConference`; checked in components-react 2.9.26's types, 2026-12-13) | Less code in the live screen only, but every piece needs a LiveKit room, so Join now can't render it and there is no shared UI, which is the feature's goal. The prefabs are styled by `@livekit/components-styles` (not installed: a new dependency, and `lk-` classes outside the shadcn theme). The camera `TrackToggle` publishes video, against "never publish video" (FR4), and opens a second camera stream next to `useCamera`. `DisconnectButton` and `TrackToggle` change the room directly, bypassing `reduceLiveCall`: the reducer would read a Leave as "the call dropped" and couldn't enforce EC5 or D10. The control bars save device choices to `localStorage` by default. `VideoConference` is a multi-party video grid; the interviewer has no video | No: defeats FR1 and FR2, adds a dependency, breaks FR4 and the reducer's rules. LiveKit stays the engine (`Room`, `RoomAudioRenderer`, `BarVisualizer`, `useVoiceAssistant`), not the room's look |

## Spec Requirements -> Implementation
- FR1 same room -> Steps 1, 2, 5
- FR2 Join now unchanged -> Steps 1, 2 (existing tests as gate)
- FR3 stage state -> Step 5 (status, ring, visualizer slot, agent state from components-react)
- FR4 camera -> Step 3 (no `releaseCamera` effect), Step 4 (the dep and its callers go), Step 5 (stream and toggle
  passed down)
- FR5 live control bar -> Steps 2, 5
- FR6 microphone mute -> Steps 3, 4, 5
- FR7 interviewer mute -> Steps 3, 5 (`RoomAudioRenderer` `volume`)
- FR8 transcript panel -> Step 5
- FR9 progress -> Steps 3, 5
- FR10 ended screens -> Step 5
- FR11 everything earlier still holds -> Steps 3, 4 (existing reducer and hook tests stay green), Step 6

## Implementation Steps
Checkpoint interval: every 3 steps.

Gate commands (run in `cuewise-fe` after every step): `npx tsc --noEmit`, `npm run lint`, `npm test`.

1. **Extract `RoomFrame` from `InterviewRoom`.**
   - Move the room's markup into `RoomFrame`: the viewport sizing and fade-in, the title bar, the grid, the stage
     surface, the avatar and its rings, the captions paragraph, the status region, the "Interviewer" label, the camera
     tile, the side panel and the phone drawer.
   - Its props, grouped by concern (see "Prop groups" below):
     - `session`, `mainNumber`;
     - `stage`: `{ speaking, status, statusExtra?, captions?, avatarExtra?, overlay? }`;
     - `camera` (`RoomCameraTile`, optional);
     - `transcript`: `{ panel, open, onOpenChange }`;
     - `footer`, `closing`.
   - `InterviewRoom` keeps its props. It computes the status (`roomStatusLabel`), the captions
     (`latestInterviewerText`), the recording chip and the closed-room transcript toggle (as `overlay`), the hints
     (as `statusExtra`) and the `TranscriptPanel`, then renders `RoomFrame`.
   - Files: `src/modules/interviews/components/room/RoomFrame.tsx` (new),
     `src/modules/interviews/components/room/InterviewRoom.tsx`,
     `src/modules/interviews/types/interviews.types.ts` (the three `RoomCamera*` types),
     `tests/modules/interviews/components/room/RoomFrame.test.tsx` (new).
   - `RoomFrame` tests cover:
     - one status region;
     - the `closing` slot replacing the avatar, captions and tiles;
     - the `avatarExtra` slot;
     - no camera tile without `camera`;
     - the transcript region only while open.
   - Verify: `npm test -- tests/modules/interviews/components/room` + gate commands. `InterviewRoom.test.tsx` and
     `ActiveInterview.test.tsx` pass with unchanged assertions.
   - Test: after (a UI refactor; the existing tests are the guard).

2. **Extract `RoomControlBar` from `RoomControls`.**
   - Move into `RoomControlBar` the bar's frame and every round control: the clock, the round group, the camera
     toggle, the interviewer mute toggle, the red phone button, the transcript toggle and the shortcuts popover. The
     round and quiet class sets and the tooltip helper move with them and stay private to the file, so it exports
     only the component.
   - Its props, grouped:
     - `clock`;
     - `camera` (`RoomCameraControl`);
     - `speaker`: `{ muted, onToggle }` (the interviewer mute);
     - `transcript`: `{ open, onToggle }`;
     - `end`: `{ label, disabled, confirm, onEnd }`, where `confirm` opens `EndInterviewDialog` and its tooltip
       handling, as today;
     - `main` (node, optional): the one big control before the round ones (Join now's Answer/Stop/Transcribing pill,
       which keeps its pill class and `Kbd` in `RoomControls`);
     - `buttons` (optional): a list of round buttons as data, `{ label, icon, onClick, pressed?, disabled?,
       offWhenPressed?, position: "start" | "beforeEnd", shortcut? }`, which the bar renders with its own tooltip and
       classes;
     - `shortcuts` (boolean): show the shortcuts popover (`ROOM_SHORTCUTS`).
   - `RoomControls` keeps its props and renders the review card, the microphone message and `RoomControlBar`: the
     Answer pill as `main`, Cancel (`start`) and Replay (`beforeEnd`) as `buttons`, and `shortcuts` on.
   - Files: `src/modules/interviews/components/room/RoomControlBar.tsx` (new),
     `src/modules/interviews/components/room/RoomControls.tsx`,
     `tests/modules/interviews/components/room/RoomControlBar.test.tsx` (new).
   - `RoomControlBar` tests cover:
     - `confirm: true` opens the dialog and only its confirmation calls `onEnd`;
     - `confirm: false` calls `onEnd` on the click;
     - `main` and `buttons` render in their positions, with labels, tooltips and pressed states;
     - the shortcuts popover only when `shortcuts` is on.
   - Verify: `npm test -- tests/modules/interviews/components/room` + gate commands. `RoomControls.test.tsx` passes
     unchanged.
   - Test: after.

3. **Reducer: mute state, the progress reread, the camera stays.**
   - In `LiveCallState`, add `micMuted` and `speakerMuted`; both start false in `initialLiveCallState`, so every
     join, rejoin and retry starts unmuted (D10).
   - New events:
     - `toggleMic` (with its attempt): only in `in-call`. It flips `micMuted` and emits a new effect,
       `setMic { enabled }`. In every other phase it does nothing (EC5).
     - `toggleSpeaker`: flips `speakerMuted` in any phase except `idle`, with no effect.
     - `agentStoppedSpeaking` (with its attempt): in `in-call` it emits the existing `refetchInterview` effect.
       Elsewhere it does nothing.
   - `tokenFetched` no longer emits `releaseCamera`, and that effect type is removed (FR4). So that the type check
     still passes in this step, `use-live-call.ts` loses its `releaseCamera` case and stops reading `releaseCamera`
     from its deps; the dep itself goes in Step 4.
   - New pure helpers in `live.utils.ts`:
     - `liveClockRunning(phase)`: true in `waiting-agent`, `in-call` and `reconnecting`. The clock starts at the
       connect and doesn't reset on a reconnect.
     - `latestInterviewerCaption(captions)`: the text of the last interviewer line, or `undefined`. It becomes the
       stage caption (D7).
   - Files: `src/modules/interviews/types/interviews.types.ts`, `src/modules/interviews/utils/live.utils.ts`,
     `src/modules/interviews/hooks/use-live-call.ts` (the removed case only),
     `tests/modules/interviews/utils/live.utils.test.ts`.
   - Seam: `reduceLiveCall(state, event) → { state, effects }`, plus the two exported helpers. These are the public
     seams U8f's tests already use. Default, not asked (the maintainer's rule: defaults over confirmation); overrule
     at review.
   - Slices, one behaviour each, red then green:
     1. `toggleMic` in `in-call` flips and emits `setMic`.
     2. `toggleMic` while connecting, waiting or reconnecting does nothing.
     3. `join` after a mute starts unmuted.
     4. `toggleSpeaker` flips with no effect.
     5. `agentStoppedSpeaking` in `in-call` emits `refetchInterview`, and does nothing elsewhere.
     6. `tokenFetched` emits only `connect`.
     7. `liveClockRunning` for each phase.
     8. `latestInterviewerCaption` for empty, interviewer-last and you-last lists.
   - Verify: `npm test -- tests/modules/interviews/utils/live.utils.test.ts` + gate commands.
   - Test: first.

4. **Port and hook: microphone mute.**
   - Add `setMicEnabled(enabled)` to `LivePort` (`interviews.types.ts`). `use-live-room.ts` implements it with the
     local participant's `setMicrophoneEnabled`, which mutes a published track rather than unpublishing it (spec
     Blockers, resolved).
   - `use-live-call.ts`:
     - runs `setMic` through the port, and sends a failure to the existing `micLost` path;
     - drops the `releaseCamera` dependency;
     - returns `toggleMic`, `toggleSpeaker` and `agentStoppedSpeaking` next to `state`, `join` and `leave`.
       `toggleMic` and `agentStoppedSpeaking` carry the current attempt, so a late call from an earlier join is
       ignored.
   - Callers, in this step so the type check passes: `LiveCall.tsx` stops passing `releaseCamera` to `useLiveCall`
     and drops the prop; `ActiveInterview.tsx` stops passing `releaseCamera={camera.release}`.
   - The hook test: the fake port gains `setMicEnabled`, and the `releaseCamera` collaborator and the "camera"
     entries in the recorded call order go (`use-live-call.test.tsx` lines 48, 58, 69 and 352). This is the
     deliberate FR4 change of 2026-12-13.
   - Files: `src/modules/interviews/types/interviews.types.ts`, `src/modules/interviews/hooks/use-live-room.ts`,
     `src/modules/interviews/hooks/use-live-call.ts`, `src/app/(app)/interviews/_components/LiveCall.tsx`,
     `src/app/(app)/interviews/_components/ActiveInterview.tsx`,
     `tests/modules/interviews/hooks/use-live-call.test.tsx`.
   - Seam: `useLiveCall(deps)`'s return value, with the injected fake `LivePort` (the U8f seam). Default; overrule at
     review.
   - Slices:
     1. Toggling in a call calls `setMicEnabled(false)`, then `true`.
     2. A rejoin connects unmuted, and `setMicEnabled` isn't called before the connect.
     3. `agentStoppedSpeaking` calls the injected `refetch`.
     4. Through a whole call (join, toggles, Leave) the port is only asked for `connect`, `setMicEnabled` and
        `disconnect`, and the hook has no camera collaborator (AC4's unit part). That the room really publishes only
        the microphone happens inside `use-live-room.ts`, which has no unit tests, so Step 6 checks it by hand.
   - Verify: `npm test -- tests/modules/interviews/hooks/use-live-call.test.tsx` + gate commands.
   - Test: first.

5. **`LiveCallScreen` on the shared room.**
   - Its props become eight groups instead of about 20 flat props:
     - `room`: `{ session, mainNumber, clock }`;
     - `call`: `{ phase, reason, agentLabel, speaking }`;
     - `camera` (`RoomCamera`: the tile and the control in one, built once by `ActiveInterview`);
     - `mute`: `{ mic, speaker, onToggleMic, onToggleSpeaker }`;
     - `transcript`: `{ open, onOpenChange }`;
     - `actions`: `{ onLeave, onRejoin, onFallback?, fallbackBusy }`;
     - `visualizer` (node) and `captions` (list), kept as they are today.
   - It renders `RoomFrame`:
     - status: the existing live labels, with the spinner outside `in-call`;
     - `speaking` from the agent label's source state, passed in as a prop;
     - the visualizer as `avatarExtra`;
     - the stage caption from `latestInterviewerCaption`.
   - The ended states keep their markup and actions, now in the `closing` slot, with no footer while one shows (D9).
   - In every other phase the footer is `RoomControlBar`:
     - `buttons` holds the microphone toggle (`position: "start"`), disabled outside `in-call`, pressed when muted,
       with Join now's "off" styling;
     - `end` is `{ label: Leave, confirm: false }`;
     - no `main`, no Replay, and `shortcuts` off.
   - The transcript slot is the caption list. It reuses AI Elements' `Conversation` so it stays pinned to the
     bottom, under a region named "Transcript". It holds both speakers, labelled, with interim text marked, and is a
     polite log only while open. With no captions yet it shows the empty line (EC9).
   - New copy in `constants.ts`: the microphone toggle's label and the empty-captions line.
   - The callers change in this step too, so the type check passes once it's done (merged from the old Step 6 by
     `/review-plan`, 2026-12-13):
     - `LiveCall.tsx`:
       - keeps the transcript-open state, which starts closed on every mount;
       - runs `useRoomClock(liveClockRunning(phase))`;
       - passes `volume` 0 or 1 to `RoomAudioRenderer` from `speakerMuted`, never the alpha `muted` (FR7: the
         visualizer must keep moving);
       - passes `camera` through untouched and builds the `call`, `mute`, `transcript` and `actions` groups from
         `useLiveCall` and its own state.
     - `CallBody` calls `agentStoppedSpeaking` when the agent state from `useVoiceAssistant` moves from `speaking` to
       anything else. It keeps the previous state in a ref inside an effect, because this is an external event and
       not derived state.
     - `ActiveInterview.tsx` builds one `RoomCamera` object from `useCamera` and the initials, and passes `LiveCall`
       that object, the session and `turn.view.mainNumber` (rebuilt from the refetched transcript).
   - Files: `src/modules/interviews/components/live/LiveCallScreen.tsx`, `src/modules/interviews/constants.ts`,
     `src/app/(app)/interviews/_components/LiveCall.tsx`,
     `src/app/(app)/interviews/_components/ActiveInterview.tsx`,
     `tests/modules/interviews/components/live/LiveCallScreen.test.tsx`. `ActiveInterview.test.tsx` doesn't mention
     `releaseCamera` or `LiveCall` (checked 2026-12-13), so it should pass unchanged.
   - The test is rewritten on the new props. It keeps every U8f/U8c3 ended-state and fallback case, and adds:
     - the AC1 roles shared with `InterviewRoom`: the progressbar, the "Stage" region, one status, the "You" tile;
     - the AC5 control set;
     - the microphone toggle's pressed and disabled states;
     - the transcript panel's contents and empty line;
     - the control bar hidden on ended screens.
   - Verify: `npm test -- tests/modules/interviews/components/live` + gate commands + `npm run build` (the dynamic
     import of `LiveCall` and the ESLint LiveKit rule must still hold).
   - Test: after (UI). `LiveCall.tsx` has no unit test today; its wiring is checked in the hands-on run.

6. **Hands-on run and wrap-up.**
   - The maintainer runs the API, the agent (`uv run python -m app.modules.interviews.agent.interviews_agent_main dev`
     in `cuewise-be`) and `npm run dev`, then works through AC14:
     - Join now and Join live side by side on desktop, with screenshots;
     - microphone mute (the agent hears nothing) and interviewer mute (silent, captions and visualizer moving);
     - camera off and on, and only the microphone published in the room (AC4's live part: LiveKit Cloud's room
       view lists one audio track and no video for the candidate);
     - the transcript panel;
     - the progress moving after each question;
     - Leave back to the lobby with the preview on;
     - a 360 px window.
   - Results go to `docs/features/live-call-room-ui/learnings.md`. Then run `graphify update .` in `cuewise-fe`.
   - Files: `docs/features/live-call-room-ui/learnings.md` (in `cuewise-be`).
   - Verify: gate commands + `npm run build`.
   - Test: skip (manual check; the gates still run).

## Affected Files & Patterns
- `src/modules/interviews/components/room/RoomFrame.tsx`: new, the shared frame (Step 1).
- `src/modules/interviews/components/room/InterviewRoom.tsx`: becomes Join now's adapter onto `RoomFrame`.
- `src/modules/interviews/components/room/RoomControlBar.tsx`: new, the shared bar (Step 2).
- `src/modules/interviews/components/room/RoomControls.tsx`: Join now's bar, built on `RoomControlBar`.
- `src/modules/interviews/components/live/LiveCallScreen.tsx`: the live adapter onto both (Step 5).
- `src/modules/interviews/utils/live.utils.ts`, `types/interviews.types.ts`: the reducer's new events, effect and
  state, the two helpers, and `LivePort.setMicEnabled`.
- `src/modules/interviews/hooks/use-live-call.ts`, `use-live-room.ts`: run `setMic`, drop `releaseCamera`.
- `src/app/(app)/interviews/_components/LiveCall.tsx`, `ActiveInterview.tsx`: the wiring.
- `src/modules/interviews/constants.ts`: the microphone label and the empty-captions line.
- Patterns to follow:
  - the reducer with effects and injected collaborators (`reduceLiveCall`, `reduceRoomTurn`);
  - the fake `LivePort` in `use-live-call.test.tsx`;
  - `useRoomClock` for the clock;
  - `Conversation` from AI Elements for a pinned scroll list (as `TranscriptPanel` does);
  - a tooltip plus `aria-label` on every icon-only control (the `withTooltip` helper, now private to `RoomControlBar`);
  - `cn()` and theme tokens only.
- Risks:
  - **When the turn is saved:** the reread right after the interviewer stops speaking may run before the agent has
    saved that turn, which would leave the bar one question behind until the next turn. Checked in Step 6. If it
    lags, also reread when the candidate's caption goes final (one more GET per turn).
  - **The lobby during refetches:** while the call runs, `useInterviewTurn` receives the refetched transcript in its
    `lobby` phase. Step 5 confirms it doesn't react (the lobby shows nothing from the transcript).
  - **Moved markup:** Steps 1 and 2 move markup that `InterviewRoom.test.tsx` checks through class names (`.dark`,
    `.ring-4`, `line-clamp-3`), so those classes must move as they are.

## Testing Strategy
- Framework and command: Vitest (`npm test`, `npm test -- <path>`); component and hook tests use happy-dom and
  Testing Library. Device fakes come from `tests/helpers/media.ts`, interview builders from
  `tests/helpers/interviews.ts`.
- Gate commands: `npx tsc --noEmit`, `npm run lint` (includes the LiveKit `no-restricted-imports` rule), `npm test`.
  `npm run build` also runs at Steps 5 and 6.
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 1, 5 | after | the same roles in `RoomFrame.test` and `LiveCallScreen.test` |
| AC2 | 1, 2 | after | Join now's existing tests unchanged |
| AC3 | 5 | after | status per phase, ring, visualizer slot |
| AC4 | 3, 4, 5, 6 | first / after | no `releaseCamera` effect; the port only gets connect, setMicEnabled and disconnect; stream passed through; "only the mic is published" checked by hand in Step 6 (publishing is inside `use-live-room.ts`, no unit tests) |
| AC5 | 2, 5 | after | the live control set |
| AC6 | 3, 4 | first | reducer and hook with the fake port |
| AC7 | 3, 5, 6 | first / after | reducer flag; `volume` wiring checked by hand |
| AC8 | 5, 4 | after | Leave with no dialog; U8f's Leave tests still pass |
| AC9 | 5 | after | panel contents, starts closed, empty line |
| AC10 | 3, 4, 6 | first | reread effect and hook; the real lag checked by hand |
| AC11 | 5 | after | ended states in `closing`, no footer, fallback busy |
| AC12 | 3 | first | `liveClockRunning`; counting is covered by `use-room-clock.test` |
| AC13 | 1, 2, 5 | after | `npm run lint` |
| AC14 | 6 | skip (manual) | learnings |
| AC15 | all | — | gate commands |
| EC1 | 5, 6 | after | initials tile with `stream: null` |
| EC2 | 5 | after | same |
| EC3 | 3, 6 | first / after | the agent's own silence handling, by hand |
| EC4 | 3, 4 | first | join resets mute |
| EC5 | 3, 5 | first / after | reducer ignores; toggle disabled |
| EC6 | 5, 6 | after | `volume` 0 keeps captions and the visualizer |
| EC7 | 4 | first | `refetch` errors are swallowed (`invalidateQueries` keeps cached data) |
| EC8 | 5 | after | `mainNumber` from `buildTranscriptView` (rule already tested) |
| EC9 | 5 | after | empty line |
| EC10 | 5 | after | closing slot, no footer |
| EC11 | 3, 4 | first | Leave while connecting (U8f tests), no camera release |
| EC12 | 4, 6 | first / after | U8b2 completion tests unchanged |
| EC13 | 4 | first | hide cleanup (U8f tests); `useCamera`'s own cleanup |
| EC14 | 6 | skip (manual) | 360 px check |
| EC15 | 5 | after | fallback busy (U8c3 cases kept) |
| EC16 | 1, 2 | after | Join now unchanged |

- Must verify, not assume (Step 6):
  - whether the agent has saved the turn by the time it stops speaking (progress lag);
  - that `volume` 0 silences the interviewer without stopping the visualizer;
  - that a muted microphone survives a reconnect;
  - that the room publishes only the candidate's microphone (AC4's live part).
- Open questions: none (every EC has an outcome).
- Known baseline failures: none seen. Run `npm test` before Step 1 to record the baseline.

## Blockers & Resolutions
- Interviewer mute API → `RoomAudioRenderer` `volume` 0 (2.9.26 types). The alpha `muted` stops the server sending, which
  would freeze the visualizer.
- Microphone mute keeps the track published → `setMicrophoneEnabled(false)` mutes an already published track
  (livekit-client 2.26.2 doc comment).
- Spec FR4 contradicted the camera's lifecycle (releasing on Leave would blank the lobby preview, and the fallback would
  open Join now without a camera) → spec changed 2026-12-13: no release in the call; `useCamera`'s unmount and hide
  cleanup covers the rest.
- FE rule "never a layout-only wrapper" → `RoomFrame` is reused by two files (rule 1) and holds the phone drawer logic.

## Trade-offs & Rationale
- **Two adapters over one generalized component**: Join now's tests stay untouched (AC2), and each room keeps its own
  source of truth for the stage (saved turns vs captions).
- **Mute flags in the reducer**: D10 (a join resets them) becomes one line in `initialLiveCallState`, and EC5 is a
  reducer rule, tested without the DOM.
- **Reread on "stopped speaking"**: one GET per interviewer turn, built from existing pieces (`refetchInterview`, the
  `detail(id)` key covering the messages). This beats polling or a new backend event.
- **The caption list in the panel instead of `TranscriptPanel`**: `TranscriptPanel` renders saved, numbered turns with
  replay; captions are unsaved speech segments. Forcing one into the other would invent fake turn data.
- **Both new files export one component each.** `RoomControlBar` keeps its class sets and tooltip helper private and
  renders the room-specific round buttons from data, so neither room needs them. Only Join now's Answer pill stays a
  node (`main`), because it carries its own pill size, ring and `Kbd`.
- **Grouped props on the new components only**: about 20 props become eight on `LiveCallScreen`. `RoomCamera` is built
  once and passed on unchanged. Join now's flat props stay, so AC2 holds; they can be grouped later in a separate
  change if wanted.
- **LiveKit as the engine, not the look**: `useTrackToggle` (the headless hook under `TrackToggle`) could drive our
  own mic button with our styling. But the mute state would then live in LiveKit, outside the reducer, so EC5 and D10
  couldn't be tested without a room. The port's `setMicEnabled` is a few lines and keeps the rule pure.

## Project Rules Applied
- `cuewise-fe/CLAUDE.md`:
  - components stay presentational, one exported component per file, and a new file must earn it (rule 1, reused);
  - reducer with effects and injected collaborators;
  - only `ActiveInterview` imports `@/hooks/media`; the camera tile only receives the stream;
  - copy lives in `constants.ts`;
  - tests mirror `src/` and use happy-dom per file;
  - Tailwind with theme tokens only.
- `eslint.config.mjs`: `livekit-client` only in `use-live-room.ts`, components-react only in `LiveCall.tsx` (AC13).
- `cuewise-be/CLAUDE.md`:
  - no commits;
  - `graphify update .` after code changes;
  - no AI eval needed: no prompt, model or `app/ai/` change.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx | out of root for `cuewise-fe`, so I read the files directly: `InterviewRoom`, `RoomControls`, `InterviewTitleBar`, `LiveCallScreen`, `LiveCall`, `ActiveInterview`, `use-live-call`, `use-live-room`, `live.utils`, the live types, `useCamera`, `useRoomClock`, `TranscriptPanel`, the tests and the ESLint config |
| graphify | `cuewise-fe` graph query on the room and live call: no other callers of `InterviewRoom`, `RoomControls` or `LiveCallScreen` than those read |
| grilling | skipped by the maintainer's rule (defaults over confirmation); seams chosen as the existing U8f seams and marked as defaults |
| ponytail | dropped a separate `LiveControls` file, a new transcript component and any camera-release logic; reused `Conversation`, `useRoomClock`, `refetchInterview` and `useCamera`'s cleanup |
| ui-ux-pro-max | not invoked: the UI already exists in Join now; this plan reuses it as is |
| security-review | not needed: no new data, auth or network surface. The token handling is unchanged, and the camera is never published |

## Ready to Implement
- All spec requirements map to steps; every AC and EC is in the coverage map with a test mode.
- Gate commands are listed; every step names its files and its verification.
- Approaches compared; checkpoint every 3 steps.
- Blockers resolved (two LiveKit APIs checked in `node_modules`, the camera spec fix written back to spec.md).
- One deviation from the first spec draft (FR4, AC4, EC11–EC13, camera), written into spec.md with a "Changed" note.

## Plan Review
Reviewed: 2026-12-13 | Level: low | Plan hash: 17d64e00 | HEAD: cuewise-be 5ecd2a6, cuewise-fe 5628ea3
Verdict: ready
Checked against code: 31 claims (0 graphify, 1 ctx_glob, 30 native Read/ls: cuewise-fe is outside lean-ctx's root): 28 ok, 1 failed, 2 unverified
Findings: none open.
Fixed:
- [blocker] Steps 3-5 changed a contract before its callers, so `npx tsc --noEmit` failed between steps (`use-live-call.ts:71`, `LiveCall.tsx:60-67` and `:132`): each step now edits its own callers, and the old Step 6 wiring is merged into Step 5 (6 steps now).
- [should-fix] AC4 "only the mic published" was not observable through the fake port (publishing is inside `use-live-room.ts`, no unit tests): the hook test checks the port calls, and Step 6 checks publishing by hand.
- [nit] The `releaseCamera` test changes were listed in Step 3, but they are in `use-live-call.test.tsx` (lines 48, 58, 69, 352): moved to Step 4 (the failed claim).
- [nit] `RoomControlBar.tsx` exported helpers next to the component: room-specific round buttons are now data, and the helpers stay private.
Left open: the 2 unverified claims are already listed as risks for the hands-on run (when the agent saves its turn; `useInterviewTurn` in the lobby with a refetched transcript). The spec's AC4 wording ("the fake port sees only the microphone published") is a `/feature` touch-up; the maintainer decides.

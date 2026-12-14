# Feature: Live call in the interview room's UI

## Problem
A candidate who presses "Join now" gets the full interview room: a title bar with the interview's progress, a dark call
stage with the interviewer's avatar and their own camera tile, a round control bar, and a transcript beside the stage.
A candidate who presses "Join live" gets a bare column at the top of the page: one status line, a small visualizer, a
caption list and an outline "Leave" button. No progress, no camera, no controls, no transcript. The two entries to the
same interview look like two different products, and the live call (the newer, richer flow) looks unfinished.

This is a scope gap, not a bug: U8f (`docs/features/u8f-live-call-screen/spec.md`) asked only for "state, visualizer,
captions and Leave", and the live screen (`LiveCallScreen`) is rendered on its own instead of inside the room's
layout (`ActiveInterview.tsx:235`).

## Goal
"Join live" opens the same room as "Join now": the same layout, title bar, stage, camera tile, control bar style and
transcript panel. Only the parts that work differently in a live call change (the controls a live call has, the
captions as its transcript, the visualizer at the avatar). Join now's room is unchanged. The room's look is written
once and both entries render it, so a later change to the room shows up in both.

## Project Conventions
- Rules consulted: `cuewise-fe/CLAUDE.md` (+ `AGENTS.md`), `cuewise-be/CLAUDE.md`, `docs/ai-engineering-upgrade-path.md`
  ("Decided for U8f"), `docs/features/u8f-live-call-screen/spec.md`, `docs/features/interview-room/spec.md`.
- Constraints:
  - **Code lives in `cuewise-fe`** (`src/modules/interviews/`, the container in `src/app/(app)/interviews/_components/`);
    these docs stay in `cuewise-be/docs/features/live-call-room-ui/`. No backend changes.
  - **LiveKit stays confined** (U8f): `livekit-client` only in `use-live-room.ts`, `@livekit/components-react` only in
    `LiveCall.tsx`. Whatever both rooms share takes plain props and imports neither.
  - **Components are presentational**, one exported component per file, and a new file must "earn" it (reused by two
    or more files, a real boundary, or big with its own state). The FE rules also forbid a "layout-only wrapper"; a
    shared room layout is reused by two entries and holds the phone drawer, so `/create-plan` must say which rule it
    passes.
  - **Multi-step flows are a reducer with effects** (`reduceLiveCall`, `reduceRoomTurn`) with injected collaborators.
    New live behaviour (microphone mute) goes through the call's reducer and the `LivePort`, unit-tested with the fake
    port.
  - **Devices**: only `ActiveInterview` may import `@/hooks/media`; the camera tile only receives the stream.
  - **`cacheComponents`**: hiding the page disconnects the call and resets it (unchanged, U8f EC14).
  - **Copy** lives in `src/modules/interviews/constants.ts`.
  - **Privacy**: captions are shown, never saved by the client and never logged (unchanged).
  - **Tests** mirror `src/` under `tests/`; component tests opt into happy-dom; device fakes from `tests/helpers/media.ts`.
- Found in the code (2026-12-12):
  - The interviewer's saved turns and the interview sit under the same query key (`interviewKeys.detail(id)`), and
    `useRefreshInterview` / `useRefetchInterview` already refetch both. The progress bar's question number comes from
    the saved turns.
  - `use-live-call.ts:71` releases the camera when the call connects (the U8f "audio only" rule).
  - The room collapses the app sidebar from the lobby onward (`useRoomSidebar`), so the live call already has the full
    width.

## Defaults chosen (review these)
Picked as the recommended option instead of being asked; overrule any at review.
- **D1 Camera:** the camera preview stays on in the live call as a local tile (as in Join now). It is never published
  to the room, so "audio only" still holds for what is sent.
- **D2 Microphone mute:** the live control bar gets a microphone toggle that stops sending your voice to the call.
- **D3 Interviewer mute:** the live control bar also keeps Join now's speaker toggle (silence the interviewer's voice;
  captions keep coming), so the bar reads the same in both rooms.
- **D4 Leave:** the red phone button is "Leave" in the live call: it leaves at once, with no confirmation dialog,
  because the interview stays in progress and can be rejoined (unchanged U8f meaning).
- **D5 Transcript panel:** during the call it shows the live captions of both speakers (labelled, interim text
  marked). The saved transcript is what the room shows after the call, as today.
- **D6 Progress:** the title bar's progress follows the saved turns: the interview is reread each time the interviewer
  finishes speaking, so the bar is at most one turn behind.
- **D7 Stage captions:** the stage shows the interviewer's latest line, as in Join now; the candidate's own captions are
  in the transcript panel.
- **D8 Clock:** the control bar's clock counts from when the call connects.
- **D9 Ended screens:** "The interviewer didn't join", "The call dropped", "You joined from another tab" and "Your
  microphone stopped" show in the middle of the stage, in place of the avatar, like Join now's closing card, with the
  same copy and actions as today. The control bar is hidden while one shows.
- **D10 Mute state on rejoin:** every join, rejoin and retry starts with the microphone and the interviewer unmuted.

## User Flow
1. The candidate opens an interview in progress; the lobby is unchanged ("Join now", "Join live", the headphones line).
2. They press "Join live". The room opens exactly as for Join now: the title bar, the dark stage with the interviewer's
   avatar and their own camera tile, the control bar under the stage. The status reads "Connecting…", then "Waiting
   for the interviewer…".
3. The interviewer joins. The stage shows its state ("listening", "thinking", "speaking") in the status region; the
   avatar's ring pulses while it speaks, and the visualizer moves with its voice. Its latest line is the stage caption.
4. The candidate talks. They can mute their microphone, mute the interviewer, turn the camera off and on, and open the
   transcript to read both sides' captions. After each question the progress bar moves on.
5. They press the red Leave button: the call disconnects and the lobby returns, the interview still in progress. Or the
   interviewer finishes the interview and the feedback opens (unchanged).
6. If the call ends on its own (no interviewer, dropped, another tab, microphone lost), the stage's middle shows what
   happened with the same actions as today (Retry / Rejoin / Use this tab / Continue with voice answers / Leave).

## Requirements

### Functional
- **FR1 Same room:** the live call renders inside the same room layout as Join now: the viewport-high room, the title
  bar (title, details menu, badges, progress), the dark stage, the "Interviewer" label, the candidate's camera tile, the
  one status region, the control bar under the stage, and the transcript beside the stage (desktop) or in a bottom
  drawer (phone). The room's look is defined once and used by both entries.
- **FR2 Join now unchanged:** Join now's room, controls, closing card and read-only finished room look and behave as
  today.
- **FR3 Stage state:** the status region shows the call's state (connecting, waiting, reconnecting, listening,
  thinking, speaking) with the existing copy; the avatar's speaking ring shows while the interviewer speaks; the
  visualizer of the interviewer's voice sits with the avatar.
- **FR4 Camera (D1):** the lobby's camera keeps running into the call and shows in the candidate's tile; the camera
  toggle works as in Join now. Leaving the call returns to the lobby with the preview still on (the lobby's own
  preview), and the voice fallback keeps it for Join now's room. The camera is let go when the page is hidden or the
  interview screen goes away (completion opens the feedback), as `useCamera` already does. Only the microphone is ever
  published. (Changed 2026-12-13 in `/create-plan`: the first draft released the camera on Leave, which would turn the
  lobby's preview off and cut the camera from Join now's room after the voice fallback.)
- **FR5 Live control bar (D2, D3, D4, D8):** the same round controls and styles as Join now: the clock, camera,
  microphone mute, interviewer mute, the red Leave button, and the transcript toggle. No Answer, Stop, Cancel, Replay,
  review card or shortcuts help (a live call has no recorded turns).
- **FR6 Microphone mute (D2, D10):** muting stops the published microphone track from sending; unmuting resumes it. The
  toggle is disabled until the call is connected. Each new join starts unmuted.
- **FR7 Interviewer mute (D3, D10):** muting silences the interviewer's audio in this tab only; captions, the
  visualizer and the agent are unaffected.
- **FR8 Transcript panel (D5):** the panel lists the call's captions of both speakers, labelled, interim text marked
  until final, newest at the bottom. It starts closed when the call opens, as the room does.
- **FR9 Progress (D6):** each time the interviewer finishes speaking, the interview is reread; the title bar's progress
  shows the saved turns' main question number (follow-ups keep their main question's number, as today).
- **FR10 Ended screens (D9):** the four ended states and their actions, including "Continue with voice answers" with
  its busy state, show in the stage's middle; the copy and actions are unchanged.
- **FR11 Everything U8f, U8b2, U8c2 and U8c3 defined still holds:** token handling, the 15 s agent wait, duplicate
  identity, reconnect, Leave while connecting, the hidden-page disconnect, completion opening the feedback, the
  fallback.

### Non-Functional
- **Bundle:** the LiveKit libraries still load only when "Join live" is used.
- **Security & privacy:** the LiveKit token stays in memory only; no caption is saved, sent or logged by the client;
  the camera is never published.
- **Network:** at most one interview reread per interviewer turn for the progress (FR9).

## UX Requirements
- One live region per room (the stage's status), as in Join now; state changes are announced once.
- Every control has an `aria-label` and a tooltip on hover and keyboard focus, is keyboard-reachable, shows a visible
  focus ring, and is at least 44 px on a phone, as in Join now.
- The microphone and interviewer toggles expose their pressed state (`aria-pressed`) and use the same "off" styling as
  Join now's camera and mute toggles.
- The caption list in the transcript panel is a polite live region only while it is open.
- Reduced motion: the speaking ring is static, as in Join now.
- Responsive like the room: a single-row control bar at 360 px, the transcript as a bottom drawer on a phone.
- The stage is the dark call surface in both themes, as in Join now.

## Constraints
- Desktop Chrome, Edge, Firefox and Safari (current). The phone layout comes from the shared room, but a live call on
  a phone browser is still not verified (U8f's "mobile out of scope" for the call itself).
- LiveKit Cloud free tier and the real interview agent (`interviews_agent_main dev`) for the hands-on run.

## Blockers
- None blocking the build.
- **Resolved in `/create-plan` (2026-12-13):** `RoomAudioRenderer` (components-react 2.9.26) takes `volume` (0 to 1) and
  an alpha `muted`; `muted` makes the server stop sending the audio, which would also stop the visualizer, so FR7 uses
  `volume` 0.
- **Resolved in `/create-plan` (2026-12-13):** `livekit-client` 2.26.2 `setMicrophoneEnabled(false)` mutes an already
  published track instead of unpublishing it (its doc comment says so), so unmuting needs no renegotiation.

## Edge Cases
- **EC1:** the camera was denied, missing or off in the lobby -> the live call's tile shows the candidate's initials;
  the camera toggle behaves as in Join now (asks again when pressed).
- **EC2:** the camera is turned off during the call -> the tile shows the initials; nothing changes in the room.
- **EC3:** the microphone is muted while the interviewer is listening -> the agent hears nothing; the toggle shows
  "off"; the agent's own silence handling (U8b2) applies unchanged.
- **EC4:** the call drops or is rejoined while muted -> the new join starts unmuted (D10).
- **EC5:** the microphone toggle is pressed while connecting, waiting or reconnecting -> it is disabled; nothing
  happens.
- **EC6:** the interviewer is muted mid-sentence -> its audio stops at once; the caption keeps updating; unmuting
  resumes from the live audio (nothing is replayed).
- **EC7:** the progress reread fails -> the bar keeps its last value, no message is shown, and the next interviewer
  turn tries again.
- **EC8:** the interviewer asks a follow-up -> the progress keeps the main question's number (unchanged rule).
- **EC9:** no captions yet when the transcript opens -> the panel shows a short empty line ("Captions appear here once
  the interviewer starts.") instead of a blank panel.
- **EC10:** an ended screen shows (no agent, dropped, another tab, microphone lost) -> it fills the stage's middle with
  today's copy and actions; the title bar stays; the control bar is hidden.
- **EC11:** "Leave" during connecting or waiting -> the connection is abandoned and the lobby returns with no call
  running (unchanged U8f EC15); the lobby's camera preview is still on.
- **EC12:** the interviewer completes the interview -> the feedback opens (unchanged U8b2) and the camera is let go.
- **EC13:** the page is hidden mid-call -> the call disconnects, the camera is let go, and coming back shows the lobby
  (unchanged U8f EC14).
- **EC14:** a 360 px wide window -> the control bar stays one row; the transcript opens as a bottom drawer.
- **EC15:** "Continue with voice answers" is pressed on "The interviewer didn't join" -> the button is busy and
  disabled until the fallback finishes, then Join now's room opens on the open question (unchanged U8c3).
- **EC16:** Join now's room after this change -> identical to before (same controls, captions, recording chip,
  closing card, read-only finished room).

## Acceptance Criteria
- [ ] **AC1:** the live call renders the title bar (title, details, badges, progress), the dark stage with the avatar,
  the "Interviewer" label and the candidate's tile, the status region, the control bar and the transcript
  panel/drawer, the same elements and roles Join now's room renders (component test on both).
- [ ] **AC2:** Join now's existing room, controls and container tests pass with their assertions unchanged (EC16).
- [ ] **AC3:** each call phase shows its existing status copy in the one status region; the speaking ring shows only
  while the interviewer speaks; the visualizer sits with the avatar (component tests on props).
- [ ] **AC4:** joining live keeps the camera stream in the candidate's tile; no step of the call releases the camera
  (Leave returns to the lobby with the preview on); hiding the page lets it go; the fake port sees only the microphone
  published (EC1, EC2, EC11, EC13).
- [ ] **AC5:** the live control bar has exactly: clock, camera, microphone, interviewer mute, Leave and transcript, with
  labels, tooltips and pressed states; no Answer, Replay or shortcuts (component test).
- [ ] **AC6:** the microphone toggle mutes and unmutes through the port, is disabled until connected, and every new
  join starts unmuted (reducer and hook tests with the fake port; EC3, EC4, EC5).
- [ ] **AC7:** the interviewer toggle silences the interviewer's audio and leaves captions running (component test on
  props; hands-on check of EC6).
- [ ] **AC8:** Leave disconnects at once with no dialog and returns to the lobby with the interview in progress
  (unchanged U8f AC6 still passes).
- [ ] **AC9:** the transcript toggle opens a panel of both speakers' captions, labelled, interim marked; it starts
  closed; an empty call shows EC9's line (component test).
- [ ] **AC10:** the interview is reread when the interviewer finishes speaking, and the progress shows the saved main
  question number; a failed reread keeps the last value with no message (hook test; EC7, EC8).
- [ ] **AC11:** each ended state shows in the stage's middle with today's copy and actions, the control bar hidden, the
  fallback's busy state unchanged (component tests; EC10, EC15).
- [ ] **AC12:** the clock starts at the connect and counts up (fake timers).
- [ ] **AC13:** the shared room pieces import neither LiveKit package (the existing ESLint rule passes).
- [ ] **AC14:** hands-on run with the real agent, written to learnings: Join now and Join live side by side on desktop
  look the same (screenshots), mute both ways, camera off/on, transcript open, progress moves after each question,
  Leave; plus the 360 px layout check.
- [ ] **AC15:** `npm test`, `npm run lint`, `npx tsc --noEmit` and `npm run build` pass in `cuewise-fe`.

## Out of Scope
- Publishing video or screen share: the interviewer doesn't use video (U8f).
- Answer, Stop, Replay, the review card and keyboard shortcuts in the live call: a live call has no recorded turns.
- Saving captions or a client-side transcript after the call: privacy rule; the saved turns come from the backend.
- Merging the live call's reducer with the room's turn reducer: they model different flows; only the UI is shared.
- Verifying a live call on phone browsers: unchanged U8f scope; the phone layout comes for free but isn't a support
  claim.
- Backend changes, the lobby, the headphones line.

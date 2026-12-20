# Feature: Drill page (AF4b)

Roadmap: `docs/interview-answer-formats-roadmap.md`, section `### AF4b` (hardened 2026-12-20). Code lives in
`cuewise-fe`; this spec, the plan, the task list and the learnings live here. Backend: AF4a
(`docs/features/af4a-drill-backend/`), no backend change in this slice.

## Problem

A candidate who wants to practise one answer format (for example the steps of a hypothetical answer) has no way to do
it in the app. AF4a built the drill in the API (3 questions of one type, each answer marked at once, up to 3 attempts
per question, a summary), but nothing in the client can start one, and today's history and dashboard links would send
a drill to the realistic room or the feedback page, which the API refuses with `409 DRILL_SESSION`.

## Goal

A candidate can start a drill of one question type from the setup page, answer in the Join now room with the format
card beside the question, see which parts their answer had and one tip right after each answer, retry the same
question up to 3 times with a before/after view of the parts, and read a summary at the end. No link anywhere sends a
drill to a page that refuses it.

## Project Conventions

- Rule files consulted: `cuewise-fe/CLAUDE.md` (and `AGENTS.md`, Next.js 16), `cuewise-be/CLAUDE.md`, the roadmap's
  "The rules for this path".
- Constraints they put on this feature:
  - Client layers: service → query (hook) → component. Only services talk HTTP, through `apiClient`, and parse
    responses with zod. Components never import services or build query keys.
  - Multi-step room flows are a pure reducer that returns effects (`room.utils.ts` pattern), run by a thin hook with
    injected collaborators; only the voice adapter and `ActiveInterview` touch `@/hooks/media`.
  - Server data lives in the Query cache; zustand only for client-only UI state. Browser storage holds no token, no
    PII and no answer text (the remembered toggle is a boolean).
  - A component has to earn its file (reused, a real boundary, or big with its own state). Reuse AF3a's
    `FormatHintCard` and `FORMAT_HINTS`, and AF3's breakdown view where it fits, before adding new UI.
  - Copy lives in `src/modules/interviews/constants.ts`. AI-derived text (the tip, notes, quotes) is shown as plain
    text, never as HTML.
  - Errors: normalized with `src/lib/config/api.helper.ts`; never raw error text to the user.
  - Tests in `cuewise-fe/tests/` mirroring `src/`; hook and component tests use happy-dom and the media fakes.
  - No new dependency. Gates: `npm test`, `npm run lint`, `npx tsc --noEmit`, `npm run build`.
  - Never commit, stage or push.
- Facts found in the code (2026-12-20):
  - API: `POST /interviews/drills` (`DrillCreateIn`: role, level, drill_type, `extra="forbid"`) returns `InterviewOut`;
    `POST /interviews/{id}/drill/attempts` (`DrillAttemptIn`: question_id, answer; 6 a minute per user) returns
    `DrillAttemptOut` (attempt_number, attempts_left, marked, parts, tip, previous_parts); `POST /{id}/drill/next`;
    `GET /{id}/drill` returns `DrillOut` (session, current_question, questions with attempts, best_attempt,
    attempts_left). No endpoint returns answer text.
  - Error codes: `DRILL_SESSION`, `NOT_A_DRILL`, `DRILL_ATTEMPTS_USED`, `DRILL_ANSWER_NEEDED`,
    `QUESTION_NOT_CURRENT`, `SESSION_NOT_IN_PROGRESS` (all 409), 429 from the drill limiter.
  - History items (`InterviewListItemOut`) carry `practice_style` and `drill_type`; a drill's `answered_count` counts
    questions with an attempt. `SessionOut` carries both too, so `GET /interviews/{id}` tells a drill from an interview.
  - Client today: the room is `/interviews?session=<id>`; the lobby offers Join now and the live call; history rows,
    the dashboard's continue card and recent list link to `?session=` or `feedbackRoute(id)`; the dashboard's feedback
    card fetches the feedback of the newest completed row. The client has no browser-storage use yet.

## User Flow

1. On the setup page the candidate chooses "Practice a format" instead of a full interview, picks role, level and one
   of five types (story, hypothetical, opinion, concept, design); each type shows the format it uses.
2. They start. The drill opens in the room's lobby with Join now only (no live call).
3. Question 1 of 3 shows with the format card beside it (on by default; a toggle hides it and the choice is
   remembered for this user in this browser).
4. They record an answer and send it, the same way as in Join now. While it is checked, a pending state shows.
5. The result shows each part of the format (present with the candidate's quote, missing with a note, or not
   confirmed) and the tip, with "Try again" and "Next question".
6. "Try again": they answer the same question again. The new result shows each part's change from the previous
   attempt (Result ❌ → ✅); the previous answer's text can be opened, collapsed by default.
7. After 3 attempts "Try again" is disabled; "Next question" stays.
8. "Next question" on question 3 ends the drill and shows the summary: each question with its best attempt's parts.
9. Later, in history or on the dashboard, the drill shows as a drill of its type; an unfinished one resumes the drill,
   a finished one opens its summary.

## Requirements

### Functional

- **Setup:** a choice between a full interview and a drill. The drill form asks for role, level and type only (no
  count, duration, job description, résumé or format-hint switch: the API refuses them). Each type option names its
  format, from AF3a's copy.
- **Start:** creates the drill through the drill endpoint and opens it. Starting while another session is in progress
  behaves as starting an interview does today (the API abandons the old one).
- **Lobby:** for a drill, only Join now is offered.
- **Format card:** AF3a's card, for the drill's type, beside the current question; shown by default; a toggle hides or
  shows it; the choice is stored in browser storage per signed-in user and read back on the next drill.
- **Answer:** the Join now record-and-send flow, sent to the drill attempt endpoint for the current question.
- **Result per attempt:** each part in format order with its state (present + quote, missing + note, not confirmed),
  and the tip when the API sends one, as sent. Attempts left shown.
- **Unmarked attempt** (`marked: false`): a message that this answer couldn't be checked and to try again; it still
  counts toward the 3.
- **Before/after:** on an attempt with `previous_parts`, each part shows its previous and new state. With no
  `previous_parts` (first attempt, or the previous one unmarked) no comparison is shown.
- **Previous answer text:** the text of the candidate's previous attempt at the current question is kept in page
  memory only and shown collapsed beside the before/after view. It is never stored in browser storage, never sent
  again, and is gone after a reload or on the next question.
- **Retry limit:** "Try again" is disabled when `attempts_left` is 0. "Next question" is disabled until the current
  question has at least one attempt.
- **Next:** moves to the next question; on the last question it ends the drill and shows the summary.
- **Summary:** from `GET /{id}/drill` once completed: each question in order with its best attempt's parts and tip,
  and "no checked attempt" for a question whose attempts were all unmarked.
- **Resume:** opening an in-progress drill loads `GET /{id}/drill` and continues at the current question, with its
  attempts so far and the latest attempt's result shown.
- **History and dashboard:** drill rows are labelled as a drill of their type; an in-progress drill links to the drill
  page, a completed one to its summary; never to `?session=` of the realistic room or to `feedbackRoute`. The
  dashboard's feedback card never fetches feedback for a drill.
- **Guards on the realistic pages:** the realistic room and the feedback page, opened with a drill's id, send the
  candidate to the drill page or summary instead of calling endpoints that answer `409 DRILL_SESSION`.

### Non-Functional

- No answer text in browser storage, logs or analytics; the stored value is the toggle's boolean only.
- No extra model calls: one attempt request per answer; the page never retries an attempt on its own (each attempt is
  paid and counted).
- Marking latency is not yet known (AF4a's AC14 is pending): the pending state must hold for as long as the request
  takes, without a page-level timer.

## UX Requirements

- The parts list, before/after and buttons are keyboard usable, with the part state readable without colour (icon
  plus text, e.g. "Result: missing").
- The pending state is announced to screen readers (`aria-live`).
- Works at the same widths the Join now room supports today.
- Every error shows a message from `constants.ts` and a way forward (retry, refresh, back to setup); never a blank page
  or raw error text.

## Constraints

- Client only; the API is AF4a's as built. Answer text is never returned by the API, which is why the previous
  answer lives only in page memory.
- Join now only; the live call refuses drills (AFP1 is later).
- Format copy is AF3a's `FORMAT_HINTS`; the tip text is the API's.

## Blockers

- None for building. The hand runs need AF4a's migration `d6a2f8b31e75` on the database the client talks to
  (the maintainer reports it is run on Neon; not verified here).

## Edge Cases

- **EC1:** a 4th attempt is somehow sent (two tabs) and the API answers `409 DRILL_ATTEMPTS_USED` -> a message that the
  attempts for this question are used, the drill is reloaded, "Try again" disabled, "Next question" available.
- **EC2:** the drill moved on in another tab and the API answers `409 QUESTION_NOT_CURRENT` -> a message that the drill
  moved on, the drill is reloaded and shows the current question.
- **EC3:** the drill was abandoned (another session started) and the API answers `409 SESSION_NOT_IN_PROGRESS` -> a
  message that this drill is no longer active, with a link back to setup.
- **EC4:** the drill limiter answers 429 -> a message to wait a moment and try again; the recorded answer is kept so the
  candidate can resend it without recording again.
- **EC5:** an attempt comes back `marked: false` -> the "couldn't check this answer" message, attempts left reduced,
  no parts, no comparison on the next attempt.
- **EC6:** the attempt request gets no response (network or timeout) -> a message that we couldn't tell whether it was
  saved; the drill is reloaded and shows the true attempts; the page does not resend on its own.
- **EC7:** `POST /next` answers `409 DRILL_ANSWER_NEEDED` (no attempt yet; the button should prevent this) -> a message
  to answer first; nothing else changes.
- **EC8:** browser storage is unavailable or throws (private mode, blocked) -> the card shows by default and the toggle
  works for this page; nothing is remembered and no error is shown.
- **EC9:** a stored toggle value that is not a boolean -> treated as not set (card shown).
- **EC10:** a different user signs in on the same browser -> their own remembered value (or the default) applies, not
  the previous user's.
- **EC11:** the room route (`/interviews?session=`) opened with a drill's id -> the drill page for that drill, with no
  call to the realistic answer, stream or live endpoints. (Changed by `/create-plan` 2026-12-20: the drill page is a
  branch of the room route on `practice_style`, not a separate route.)
- **EC12:** the feedback page opened with a drill's id -> the drill summary (completed) or the drill page (in progress),
  with no feedback request.
- **EC13:** a drill call answers `409 NOT_A_DRILL` (the cached session is stale) -> the interview is refetched and the
  realistic room shows for it.
- **EC14:** another user's drill id or an unknown id (404) -> the existing "not found" card.
- **EC15:** the page reloads after attempt 2 -> the drill resumes at the same question with 1 attempt left and the latest
  result; the previous answer's text is gone and the comparison shown is the one from the stored parts only.
- **EC16:** a question in the summary has only unmarked attempts (`best_attempt` null) -> "no checked attempt" for it.
- **EC17:** a part comes back "not confirmed" (the quote failed the check) -> shown as not confirmed, distinct from
  present and missing, in the result, the before/after and the summary.
- **EC18:** the newest completed session on the dashboard is a drill -> the feedback card does not request feedback for
  it; it shows the drill with a link to its summary.

## Acceptance Criteria

- [ ] **AC1:** the setup page offers a drill; picking a type and starting sends role, level and `drill_type` only, and
  opens the new drill.
- [ ] **AC2:** each type option names its format, from AF3a's copy.
- [ ] **AC3:** a drill's lobby offers Join now and no live call.
- [ ] **AC4:** the format card for the drill's type shows by default beside the current question; the toggle hides and
  shows it.
- [ ] **AC5:** the toggle's state is remembered per signed-in user in browser storage and applied on the next drill.
- [ ] **AC6:** an answer is sent to the drill attempt endpoint with the current question's id; a pending state shows
  until the reply.
- [ ] **AC7:** a marked result shows every part in format order with its state, quote or note, the tip when sent, and
  the attempts left.
- [ ] **AC8:** an unmarked result shows the "couldn't check" message and counts as an attempt (EC5).
- [ ] **AC9:** on a retry, each part shows its previous and new state when `previous_parts` is present, and no
  comparison when it is null.
- [ ] **AC10:** on a retry, the previous answer's text can be opened (collapsed by default) and is not written to
  browser storage.
- [ ] **AC11:** "Try again" is disabled when no attempts are left; "Next question" is disabled before the first
  attempt.
- [ ] **AC12:** "Next question" moves on; on the last question it ends the drill and shows the summary with each
  question's best attempt (EC16 included).
- [ ] **AC13:** opening an in-progress drill resumes it at the current question with its attempts and latest result
  (EC15).
- [ ] **AC14:** history rows and the dashboard's continue card and recent list label drills by type and link an
  in-progress drill to the drill page and a completed one to its summary; no drill link goes to `feedbackRoute`, and
  `?session=<drill id>` always opens the drill page or summary, never the realistic room (EC18 included).
- [ ] **AC15:** the room route and the feedback page, given a drill's id, show the drill page or summary without
  calling realistic or feedback endpoints (EC11, EC12); a `409 NOT_A_DRILL` from a drill call shows the realistic room
  for that interview (EC13).
- [ ] **AC16:** each error in EC1–EC4, EC6, EC7 and EC14 shows its message from `constants.ts` and the stated way
  forward; browser storage failures are silent (EC8–EC10).
- [ ] **AC17:** client tests cover AC1–AC16 and EC1–EC18; `npm test`, `npm run lint`, `npx tsc --noEmit` and
  `npm run build` pass.
- [ ] **AC18:** a drill of two types (story and hypothetical) is run by hand in Join now, with the steps written to
  `docs/features/af4b-drill-page/learnings.md`; the learnings say why there is no eval (client only, no prompt,
  rubric, model call or `ai/` change). The same runs may give AF4a's pending marking latency (its AC14), which the
  maintainer reads from Langfuse.

## Out of Scope

- Drill in the live call (AFP1): the API refuses it and spoken feedback is its own slice.
- Progress charts per format (AFP2) and sharing a drill.
- Storing or returning answer text for retries: no backend change in this slice; page memory is enough for the
  retry it serves.
- A score per attempt (AF4a decided: no score in a drill).
- Choosing the drill length or more than one type per drill (AF4a fixed 3 questions of one type).
- A server-side toggle preference; the realistic interview's per-interview hint switch (AF3a) is unchanged.
- Backend changes, including AF4a's open review items R1, R3 and R5 (they stay on AF4a's task.md).
- Excluding drills from the dashboard's totals and completion rate: they count as sessions, as the API returns them.

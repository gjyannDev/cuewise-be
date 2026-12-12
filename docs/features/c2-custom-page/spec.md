# Feature: C2 — Custom Interviewer page

## Problem
A candidate often has the real list of questions they will be asked: from a job posting, a recruiter or a friend. C1
let the API start an interview from pasted questions, but the app has no screen for it. The candidate can't paste their
list, and the screens that exist (the closing card, History, the dashboard, the feedback page) all lead to feedback,
which a custom interview refuses with a 409 until C3.

## Goal
- A "Custom Interviewer" item in the sidebar opens a page where the candidate pastes their questions (one per line),
  picks role, level and behavioral or technical, sees the count, and starts the interview.
- A successful start opens the same lobby as a generated interview, so both rooms (Join now and Join live) run it.
- Custom interviews are marked "Custom" in History, the dashboard and the room's title bar.
- Nothing in the client offers or requests feedback for a custom interview. The candidate is offered the transcript.
- Generated interviews look and behave as before.

## Project Conventions
- Rules consulted: `cuewise-fe/CLAUDE.md` (service → query → component, dumb components, "a component has to earn its
  file", react-hook-form + zod, shared field components, tests in `tests/` mirroring `src/` with no jest-dom, copy in
  `constants.ts`), `cuewise-be/CLAUDE.md` and `docs/interview-modes-roadmap.md` (the path's rules and the C2 section,
  hardened 2026-12-11 by `/slice C2`), the C1 spec and learnings (the API contract), and the maintainer's memory notes
  (defaults over confirmation questions, the maintainer runs live checks).
- Constraints they put on this feature:
  - The code is in `cuewise-fe` (`src/modules/interviews/` and the `(app)` route group); its docs live here, like U8f
    and T1.
  - Pasted questions are untrusted user content: shown only as text, never logged, never put in a URL or a toast.
  - Limits mirror the backend's (1 to 10 questions, each up to 500 characters, no NUL) as constants with a "keep in
    step" comment; the backend is still the authority.
  - The form uses react-hook-form with a zod schema in `schemas/interviews.schema.ts`, the shared fields, and a mutation
    through `queries/` and `services/` (`apiClient`). Components never call services.
  - No backend change, no new dependency, no new endpoint. A gap found in the backend is a plan deviation to raise.
  - No eval: C2 touches no prompt, model call or `ai/` file.

### What the code already shows (reads, 2026-12-11)
- **The create call.** `POST /api/v1/interviews/custom` takes `role`, `level`, `interview_type` (behavioral or
  technical) and `questions`, refuses other fields, and returns the same `InterviewOut` as the generated create
  (`CustomInterviewCreateIn`, `interviews_schema.py:129`). Each item is trimmed and limited to 500 characters (a 422 names
  `questions.N`, never the text); blank items are dropped, then 1 to 10 must remain. A start can't return 409 or 503.
- **The forwarder.** `src/app/api/[...path]/route.ts` forwards any path; `interviews/custom` falls under the default
  15 s timeout, which fits a call with no model. Only `^interviews$` has the 60 s start budget.
- **The generated setup form** (`InterviewConfigForm.tsx`) is built for a job description and a résumé, a duration field
  (T1) and a three-way style. `SectionCard` is a private helper inside it. The container (`InterviewsContainer`) starts
  the interview with `useStartInterviewMutation` and then does `router.push("/interviews?session=<id>")`; a 422 or 409
  becomes field errors through `getStartErrorResult`, which keeps only the generated form's field names.
- **Every place that leads to feedback today** (all assume feedback exists):
  - `InterviewClosingCard` shows "Get feedback" when given `feedbackHref`; `ActiveInterview` passes it in both
    `LiveInterview` (phase closed) and `FinishedInterview`.
  - Three paths in `ActiveInterview` push `feedbackStartRoute(id)` after a live call: `closeLive` when `completed`,
    `closeLive`'s status read after a Leave, and `voiceFallback.onCompleted`.
  - History's row action for `completed` links to `feedbackRoute(id)`; the dashboard's recent list does the same.
  - `DashboardContainer` reads the newest completed interview's feedback (`useFeedbackQuery`) and
    `FeedbackSnapshotCard` shows "Get feedback" (to `feedbackStartRoute`) when none exists.
  - The feedback page generates on arrival with `?start=1` or when the candidate presses "Get feedback"; any error it
    doesn't know becomes the generic "We couldn't load your feedback".
- **A finished interview's room is read-only.** When `/interviews?session=<id>` opens an interview that is already
  completed or ended, `FinishedInterview` shows the transcript (open) and the closing card. The closed stage of a live
  room also has its own transcript toggle (`InterviewRoom`, phase `closed`).
- **After a live call completes** the screen is still `LiveInterview` with phase `lobby` (the turn hook never saw the
  completion), and "finished" is decided once, when `ActiveInterview` mounts. So staying on the screen after a custom
  call needs a way to show the closing card (a `/create-plan` matter).
- **Sidebar.** `navigation.constants.ts` holds the user's items; an item's `href` decides the active state and the page
  title (`findActiveNavItem`). `/custom-interviewer` doesn't share a prefix with `/interviews`.
- **Schemas.** `sessionSchema` and `interviewListItemSchema` don't know `mode`; the backend now sends it. Test fixtures
  that build sessions will need the field.
- **The lobby summary** for an interview with no minutes falls back to `estimateMinutes(question_count)` (3 min a
  question, rounded up to 5), shown as "about N min".

## User Flow
1. The candidate opens "Custom Interviewer" in the sidebar.
2. They paste their list into the text area, one question per line. The count under it updates ("4 questions").
3. They choose a role, a level, and behavioral or technical.
4. They press Start. The app sends the cleaned list with the three choices and opens the lobby for the new interview.
5. They use Join now or Join live as for any interview. Each pasted question is asked in order, answers are saved, and
   the last answer ends the interview with a closing line.
6. The room shows "Interview complete" with a transcript toggle and "Start a new interview". There is no feedback
   button anywhere for this interview; History and the dashboard offer its transcript.

## Requirements

### Functional
- **FR1: Page and sidebar item.** A user-role sidebar item "Custom Interviewer" (after "AI Mock Interview") links to
  `/custom-interviewer`, a protected page like `/interviews` (an unauthenticated visit goes to sign-in). The admin sidebar
  is unchanged. The page's title and description come from the item.
- **FR2: The form.** A form with role, level (the generated form's choices), `interview_type` (behavioral or technical
  only, with no default so the choice is deliberate), a text area "Your questions", a live count, a summary panel (role,
  level, style, number of questions) and a Start button. It has no duration, job description or résumé.
- **FR3: Cleaning the lines.** On every change and on send, the text is split into lines (`\n`, `\r\n`). Each line is
  trimmed; one leading list marker is removed (a number of up to 3 digits followed by `.` or `)`, or `-`, `*` or `•`,
  in each case followed by whitespace or the end of the line); the line is trimmed again; blank lines are dropped. A
  line that is only a marker becomes blank. A number glued to text (`1.5 million users…`) isn't a marker. The text area
  keeps exactly what was pasted.
- **FR4: Count and limits.** The count is the number of cleaned lines, shown as "N questions" ("1 question"), next to the
  limit (`N / 10`). Before any request: 0 cleaned lines, more than 10, a line over 500 characters (counted in characters,
  not bytes) or a line with a NUL character each show an error under the text area and send nothing. The long-line
  and NUL errors name the line by its position in the cleaned list ("Question 3"), never its text.
- **FR5: The request.** A valid form sends exactly `role`, `level`, `interview_type` and `questions` (the cleaned
  lines) to `POST /api/v1/interviews/custom` through the service and a mutation. The Start button and every field are
  disabled while it runs, so one press makes one request.
- **FR6: After the start.** A 201 opens `/interviews?session=<id>` (the lobby and rooms, unchanged). The interviews
  cached for History and the dashboard are refreshed as for a generated start.
- **FR7: Start errors.** A 422 whose field is `questions` or `questions.N` shows one generic line under the text area
  (never the backend's text or the question); a 422 for `role`, `level` or `interview_type` shows under that field;
  no response or a timeout shows the existing "took too long" toast; anything else shows the existing start toast.
- **FR8: `mode` in the client.** `mode` (`generated` or `custom`) is a required field of the session and of each list
  item. Everything below keys off it.
- **FR9: "Custom" label.** A "Custom" badge appears next to the role/title in History's role column, in the dashboard's
  continue card and recent list, and in the room's title bar. Generated interviews show no badge.
- **FR10: Closing card.** For a custom interview the closing card (completed variant) has no "Get feedback" button; its
  text says feedback isn't available for your own questions yet and points to the transcript. "Start a new interview"
  stays. The same applies in the live room and the finished room. The ended variant is unchanged.
- **FR11: Live-call completion.** For a custom interview, a live call that completes, a Leave that finds the interview
  completed, and "Continue with voice answers" that finds it completed don't navigate to feedback: the candidate stays
  on the interview screen, which shows the closing card, with the transcript up to date (all questions and answers).
  For a generated interview these three paths still open feedback.
- **FR12: History and recent list.** The row action of a completed custom interview is "Transcript", linking to
  `/interviews?session=<id>` (the read-only room with the transcript open). Completed generated rows keep their feedback
  link. In-progress and abandoned rows are unchanged.
- **FR13: Dashboard feedback card.** When the newest completed interview is custom, the card keeps its place, shows a
  short note that feedback isn't available for interviews made from your own questions yet, and links to its
  transcript. No feedback request is made for that interview (not on load, not by a button).
- **FR14: Feedback page safety net.** If a custom interview's feedback page is opened anyway (a typed or bookmarked
  address), and the backend answers `CUSTOM_FEEDBACK_UNAVAILABLE`, the page shows its own message (feedback isn't
  available for these interviews yet) with a link to the transcript, and no "Try again". Any other error keeps today's
  handling.
- **FR15: Generated unchanged.** The generated setup form, its start, the lobby, the rooms, the dashboard and History
  behave as before for generated interviews.

### Non-Functional
- Privacy: no pasted text in a URL, a toast, `console` output or an error message. Only counts and positions are shown
  in errors.
- The client's character count matches the backend's (characters, not UTF-16 units), so the client never accepts a line
  the backend refuses for length.
- Cost: a custom interview makes no model call anywhere (C1), and the client adds no request beyond today's.
- No new dependency.

## UX Requirements
- **Accessibility:** the text area and every field have a visible label linked to the input; errors are linked to the
  field with `aria-describedby`; the count sits in the field's description and is not announced on every keystroke; the
  new sidebar item and the Start button are keyboard-usable with visible focus; the new "Transcript" actions have an
  accessible name that says which interview ("View transcript of …").
- **Responsive:** the same layout as the generated setup form: form and sticky summary side by side from `xl`, stacked
  below it.
- **Copy** (all in `constants.ts`): label "Your questions", description "One question per line. Numbers and bullets at
  the start of a line are removed.", placeholder with an example list, errors "Add at least one question.", "Add at most
  10 questions.", "Question 3 is over 500 characters.", "Question 3 has a character that can't be used.", backend
  fallback "We couldn't use these questions. Check them and try again.", button "Start custom interview" ("Starting…"
  with a spinner while pending). The role, level and style errors reuse the existing messages.
- **Closing card** (custom, completed): the title stays "Interview complete"; the description says all questions were
  answered, that feedback isn't available for your own questions yet, and to open the transcript.
- **Loading:** a pending start shows the busy button and a disabled form. The generated form's full-screen overlay
  isn't used (nothing slow happens: no model runs).

## Constraints
- C1's contract is fixed: a gap found there is raised, not fixed here.
- The room, the live call's reducer and the answer flow stay as they are. The only change inside `ActiveInterview` is
  that custom interviews skip the feedback navigations and show the closing card.
- Feedback for custom interviews is C3's work. C2's copy says "yet", so C3 only has to remove the guards.

## Blockers
- None. Defaults chosen without asking (the maintainer's rule for `/feature`), open to change at review:
  - **D1:** route `/custom-interviewer`; button copy "Start custom interview".
  - **D2:** `interview_type` has no default; the generated form's default is "mixed", which this form can't send.
  - **D3:** no full-screen loading overlay on start (no slow step).
  - **D4:** "Start a new interview" on a custom interview's closing card goes to the generated setup (`/interviews`), as
    today, not to the custom page.
  - **D5:** a typed feedback address for a custom interview first shows the usual "Get feedback" screen (the read is a
    404), and the 409 on pressing it (or on `?start=1`) replaces it with the message in FR14. Avoiding that first
    screen would need a mode lookup on the feedback page; not worth it for a typed address.
  - **D6:** starting a custom interview while one is in progress abandons it silently, as the generated start does; the
    client adds no warning.
  - **D7:** the lobby's rough minutes stay `estimateMinutes(question_count)` for custom interviews.
  - **D8:** the dashboard's feedback card doesn't skip to an older generated interview; it only reflects the newest
    completed one (GET /interviews has no mode filter, a backend change).
- Decided by the maintainer in `/slice C2` (2026-12-11): list markers are stripped on send (FR3); the dashboard card
  shows a note (FR13); History opens the transcript (FR12).
- To verify in the hand check: the live call's closing line on the last answer is spoken before the call ends (C1's
  learnings mention a cut-off of the last words that belongs to the live-call line, U8c).

## Edge Cases
- **EC1:** the text area is empty, or every line is blank or only a marker -> "Add at least one question." under the
  field, nothing sent.
- **EC2:** 11 cleaned lines -> "Add at most 10 questions.", count shown in the error colour (`11 / 10`), nothing sent;
  10 lines -> sent.
- **EC3:** line 3 of the cleaned list has 501 characters -> "Question 3 is over 500 characters.", nothing sent; exactly
  500 -> sent.
- **EC4:** a pasted line contains a NUL character -> "Question N has a character that can't be used.", nothing sent.
- **EC5:** `1. Tell me about yourself`, `2) Why this role?`, `- What is a closure?`, `• Describe a conflict`, and
  `* Explain REST` -> sent as `Tell me about yourself`, `Why this role?`, `What is a closure?`, `Describe a conflict`,
  `Explain REST`; the text area is unchanged.
- **EC6:** `1.5 million users: how would you shard?` and `-5 degrees: how do you test it?` (marker not followed by
  whitespace) -> kept as typed.
- **EC7:** a line that is only `3.` or `-` -> dropped, not counted.
- **EC8:** a marker followed by another marker (`1. - tell me`) -> only the first is removed (`- tell me`).
- **EC9:** the paste uses Windows line endings, tabs or extra spaces around lines -> same result as plain `\n` text.
- **EC10:** two identical questions -> allowed, both sent (the backend allows duplicates).
- **EC11:** a question wrapped over two lines in the paste -> counted as two questions; the live count lets the
  candidate see it and fix the text.
- **EC12:** role, level or style not chosen -> the existing "Choose a …" message under the field, nothing sent.
- **EC13:** the candidate presses Start twice quickly -> one request, one interview.
- **EC14:** the backend answers 422 on `questions.N` anyway (a rule the client didn't know) -> the generic line under the
  text area; no question text or backend message shown.
- **EC15:** the session has expired -> the existing redirect to sign-in (unchanged).
- **EC16:** no response or a timeout on start -> the existing "Starting the interview took too long. Please try again."
  toast; the form stays filled.
- **EC17:** another interview is in progress -> it is abandoned by the backend and the new lobby opens (D6).
- **EC18:** a completed custom interview is opened from History, the recent list or the dashboard note -> the finished
  room with its transcript open and the closing card without a feedback button.
- **EC19:** a custom interview finishes in the live call (the agent says the closing and leaves) -> the candidate isn't
  sent to feedback; the closing card shows, and the transcript lists every question and answer.
- **EC20:** the candidate presses Leave during the closing line of a custom live call and the interview is already
  completed -> same as EC19.
- **EC21:** "Continue with voice answers" finds the custom interview already completed -> same as EC19.
- **EC22:** a custom interview is ended early (End interview) -> "Interview ended" as for any interview.
- **EC23:** the newest completed interview is custom and an older generated one has feedback -> the dashboard card shows
  the custom note, not the older feedback (D8).
- **EC24:** a user has no completed interview -> the dashboard card stays hidden as today.
- **EC25:** a generated interview completes in any room -> feedback opens as before (FR15).
- **EC26:** the typed feedback address of a custom interview -> the usual screen first (404 read), then FR14's message
  after the 409 (D5).
- **EC27:** an older cached response without `mode` -> not possible after deploy of C1; the schema requires `mode`, so
  a response without it is treated as invalid like any other schema mismatch (assumption — verify the backend always
  sends it).

## Acceptance Criteria
- [ ] **AC1:** unit tests of the line-cleaning function cover EC5 to EC9 (markers, glued numbers, marker-only lines,
  double markers, line endings, spaces) and return the cleaned list.
- [ ] **AC2:** schema tests: the form's output has exactly `role`, `level`, `interview_type` and `questions`; 0, 10 and
  11 lines, a 500- and a 501-character line, and a NUL character give the results in EC1 to EC4 with the messages in UX
  Requirements; `mixed` and a missing style are refused (EC12).
- [ ] **AC3:** the service posts to `/interviews/custom` and parses `InterviewOut`; a mutation test (or container test)
  shows a 201 opens `/interviews?session=<id>`, refreshes the cached lists, and a second press while pending sends
  nothing (FR5, FR6, EC13).
- [ ] **AC4:** error-mapping tests: a 422 on `questions` and on `questions.N` gives the generic line (EC14); a 422 on
  `role`, `level` or `interview_type` maps to that field; no response gives the timeout toast (EC16); other errors give
  the start toast. No test shows question text in any message (FR7).
- [ ] **AC5:** schema tests read `mode` in the session and the list item and reject a response without it (FR8,
  EC27); the sidebar test lists "Custom Interviewer" at `/custom-interviewer` for users and not for admins (FR1).
- [ ] **AC6:** tests show the closing card for a custom completed interview has no "Get feedback" and carries the
  transcript text, while a generated one still shows "Get feedback" (FR10, EC25), in the finished room and the live room.
- [ ] **AC7:** tests show that for a custom interview the three completion paths (call completed, Leave finding it
  completed, the fallback finding it completed) don't navigate to feedback and end on the closing card with refreshed
  messages, and that for a generated interview each still navigates to feedback (FR11, EC19 to EC21, EC25).
- [ ] **AC8:** tests show a completed custom row in History and in the recent list links to
  `/interviews?session=<id>` as "Transcript" with its accessible name, and a completed generated row still links to
  feedback (FR12, EC18).
- [ ] **AC9:** tests show the dashboard card for a custom newest-completed interview shows the note and the transcript
  link and makes no feedback request, and for a generated one is unchanged (FR13, EC23, EC24).
- [ ] **AC10:** tests show the feedback page maps `CUSTOM_FEEDBACK_UNAVAILABLE` to its own message with a transcript
  link and no retry, and other errors keep their screens (FR14, EC26).
- [ ] **AC11:** tests show the "Custom" badge in History's role column, the dashboard's continue card and recent
  list, and the room title bar for custom interviews, and no badge for generated ones (FR9).
- [ ] **AC12:** checked by hand (the maintainer), with the backend and the live agent running: a pasted
  three-question interview (with numbered or bulleted lines) runs to the end in each room, questions spoken and
  answers saved, no feedback offered anywhere along the way, the transcript lists the three answers, and History and
  the dashboard show it as Custom with a transcript link. The learnings record the result.
- [ ] **AC13:** `cuewise-fe`: `npm test`, `npm run lint`, `npx tsc --noEmit` and `npm run build` pass; the backend suite
  and the generated flows' existing tests pass unchanged except for fixtures gaining `mode`; no eval (stated).

## Out of Scope
- **Feedback for custom interviews:** C3 (it also deletes the temporary 409).
- **Importing questions from a file or URL, rich text, saved or shared lists:** one text area is enough for the first
  version.
- **Editing or reordering the questions after start, a per-question category, a mix of behavioral and technical in
  one list:** C1's decision (one category per list).
- **A duration or time cap for custom interviews:** the count is the number of questions (T1/P1 are for generated).
- **A mode filter on `GET /interviews`** or any backend change.
- **A timeout or forwarder change:** no model runs at start.
- **Warning before abandoning the interview in progress:** same as the generated start (D6).

# Learn: the Custom Interviewer page (C2)

Code paths are relative to `cuewise-fe`, the client repo (nothing changed in `cuewise-be`). C1's backend is in
`../c1-custom-backend/learnings.md`.

## 1. Why it exists
C1 made the API able to start an interview from the candidate's own questions, but nothing in the client called it. C2 is the
page that does: paste the questions you were given, pick a role, a level and a style, and rehearse them in the same two rooms as
a generated interview. Feedback for these interviews does not exist yet (C3), so C2 also makes every place that used to lead to
feedback lead to the transcript instead.

## 2. What it is
- A new route, `/custom-interviewer` (`src/app/(app)/custom-interviewer/page.tsx`), and a sidebar item after "AI Mock Interview".
- A form of its own, `CustomInterviewForm`: role, level, behavioral or technical (never mixed), and one text area. It has no
  duration, job posting or résumé, because none of them apply to questions the candidate brings.
- `mode` (`generated` or `custom`) is now part of the session and list schemas, shown as a "Custom" badge in History, the continue
  card, the recent list and the room's title bar.
- Six places that used to offer feedback now offer the transcript for a custom interview: the closing card, the live-call finish
  (three paths), History, the recent list, the dashboard's "Latest feedback" card and the feedback page itself.

## 3. When to use it
When the candidate has the real list. A generated interview is still the way to start from only a role and a level.

## 4. How it works
One start, from paste to lobby:
1. The text area holds a plain string. `customInterviewFormSchema` (`src/modules/interviews/schemas/interviews.schema.ts:65`) turns it
   into the request body: `cleanQuestionLines` (`src/modules/interviews/utils/custom.utils.ts:15`) trims each line, drops blank ones and
   strips a leading list marker (`1.`, `2)`, `-`, `*`, `•`), then `getQuestionsError` (`:27`) checks 1 to 10 lines of at most 500
   characters and no NUL. The output has exactly the four keys cuewise-be accepts (it forbids extra ones).
2. The same cleaned list drives the live count in the field and the summary, so what you see is what is sent.
3. `CustomInterviewContainer` (`src/app/(app)/custom-interviewer/_components/CustomInterviewContainer.tsx`) calls
   `useStartCustomInterviewMutation`, which posts to `/interviews/custom` with the default timeout (no model runs at start) and seeds
   the detail cache exactly like a generated start. Then it pushes `interviewSessionRoute(id)`, the existing lobby.
4. A 422 on `questions` or `questions.N` goes through `getCustomStartErrorResult` (`custom.utils.ts:45`) and becomes one line of our
   own copy, never the backend's text.

One finish, on the live screen:
1. `useInterviewCompletion` (`src/modules/interviews/hooks/use-interview-completion.ts:24`) is the single answer to "the interview is
   over". Generated: open the feedback start page, as before. Custom: refresh the interview, then call `onFinished`, also when the
   refresh fails.
2. `ActiveInterview` keeps `finishedHere` state with a stable `onFinished` (`ActiveInterview.tsx:78`). Setting it swaps the live room
   for the read-only room, so the candidate lands on the transcript and the custom closing card (`closingVariant`, `:430`).
3. While the refresh runs, `finishing` makes the live room render a skeleton (`:246`), so Join now or Join live never shows on a
   completed interview.

Decisions and why:
- **A form of its own, a shared `SectionCard`.** The generated form is built around duration and a job posting; sharing it would have
  meant switching off most of it. Only the card frame is shared (`components/setup/SectionCard.tsx`).
- **`complete()` has one identity.** `LiveCall` lists `onClose` in an effect's dependencies (`LiveCall.tsx:77`), so a new identity after
  the call closed would close it a second time. The hook holds `onFinished` in a ref and `complete` depends only on the router, the
  refresh and the session. This was a finding of the plan review.
- **A failed refresh still finishes.** The closing card with the cached transcript beats a dead end; the next visit loads the saved
  one.
- **The dashboard makes no request for a custom interview.** The feedback query gets no id (`DashboardContainer.tsx:32`), so no
  request is made and nothing can start a generation.
- **The feedback page has a safety net.** A custom interview's feedback page still exists as a URL. Its 409
  `CUSTOM_FEEDBACK_UNAVAILABLE` has its own screen with a transcript link, instead of the generic "try again".

## 5. What can go wrong
- Pasted text reaching a toast, URL or log: every message names a count or a position, never the text
  (`customInterviewFormSchema` tests in `tests/modules/interviews/schemas/interviews.schema.test.ts`, and the 422 mapping tests in
  `tests/modules/interviews/utils/custom.utils.test.ts`).
- A numbered paste (`1. Tell me...`) being sent with its numbers: `cleanQuestionLines` tests cover each marker kind, and that a number
  glued to a word (`2024 goals?`) is kept.
- A line of 500 emoji counted as 1000: length counts characters, not UTF-16 units (a schema test with an emoji).
- The live call closing twice: `use-interview-completion.test.tsx` ("keeps one complete() across renders"). That each of the three finish paths really calls `complete()`: `tests/app/(app)/interviews/_components/ActiveInterview.test.tsx`, with the devices mocked.
- The lobby flashing on a completed interview: `finishing` is true only during a custom refresh (same file).
- A custom row offering feedback in History or the recent list: `HistoryContainer.test.tsx` and `DashboardContainer.test.tsx`.
- Opening `/interviews/<custom id>/feedback` directly: `FeedbackStateMessage.test.tsx` and the `feedback.utils` tests.

## 6. Try it yourself
1. Start `cuewise-be` and `cuewise-fe`, open `/custom-interviewer`, and paste five lines, two of them numbered (`1.`, `2)`) and one
   blank. Before you press Start, predict the count shown and what the request body will hold. (Five lines minus one blank: 4.
   Markers are stripped.)
2. Paste 11 lines. Predict the colour of the counter and whether a request is sent. (Red `11 / 10`; none.)
3. Finish a custom interview with the Leave button on the last question. Predict where you land. (The read-only room with the
   transcript open and "Interview complete" without a feedback button.)
4. Type `/interviews/<id>/feedback` by hand for that interview. Predict the screen. (The "Feedback isn't available" card with a
   View transcript link.)

## 7. What surprised me
- Measurements (`cuewise-fe`, `npm test`, 2026-12-12): 58 files and 1006 tests before C2, 66 files and 1093 tests after the review fixes (64 and 1080 before them).
  `cuewise-be`: `uv run pytest` 3247 passed, 10 skipped, and `ruff check app tests` clean, unchanged from before.
- `npm run build` compiles (`✓ Compiled successfully`, `/custom-interviewer` is in the route list) but exits 1: Next.js 16.4.3 prints
  a known-vulnerability notice and stops. The message is about the installed Next.js version, not about code, but I did not run the build
  without C2's changes to confirm it; it is open for the maintainer: see section 9.
- The query for a feedback with no id reports `pending` forever (it is idle), so the dashboard's card status could not follow it
  for a custom interview; it follows the completed-interviews query alone.
- No model evaluation applies: C2 changes no prompt, model, retrieval or `app/ai/` code, so no eval or baseline comparison was run.

## 8. Check your understanding
1. Why does `complete()` read `onFinished` through a ref instead of listing it as a dependency?
2. Why does a custom interview refresh the interview before showing the closing card, and what happens if the refresh fails?
3. Why does the dashboard pass `undefined` to `useFeedbackQuery` for a custom interview instead of hiding the request's result?
4. Why does the form's schema output `questions` as an array while its input is a string?

<details>
<summary>Answers</summary>

1. The live call's close effect re-runs whenever its `onClose` changes. A new `complete` each render would close the call again.
   With a ref, `complete` keeps one identity per interview while still calling the latest `onFinished`.
2. The room must open on the saved transcript, including the last answer and the closing line, which only the refreshed interview
   has. If it fails, the card still shows with the cached transcript.
3. With no id, no request is made at all, so nothing can start a generation or show an error for an interview that is never scored.
4. The schema is the boundary: it turns what the person typed into exactly what the API accepts, so the form, the count and the
   request all use the same cleaned lines.

</details>

## 9. Go deeper / Still open
- **Hand check (AC12) is pending, the maintainer runs it:** paste three questions and run both rooms (Join now and Join live) with
  numbered and bulleted lines; confirm no feedback is offered anywhere, the transcript has all three answers, and History and the
  dashboard show "Custom".
- The `npm run build` exit 1 from the Next.js advisory (upgrade to a patched Next.js 16.4.x) is the maintainer's call; C2 did not
  touch the dependency.
- C3 will score custom interviews. When it does, the `customCompleted` closing variant, the dashboard note and the
  `customUnavailable` screen are the places to revisit.

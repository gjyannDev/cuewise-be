# Learn: the drill page (AF4b)

**Concepts:** a client flow built by swapping one injected port, a reducer that doesn't need to change, state that must never reach browser storage, and keeping answer text out of the cache. **Status:** built and tested (78 files, 1314 tests, `tsc`, lint and `npm run build` green on 2026-12-20); the two hand runs (AC18) and AF4a's marking latency are **pending**, the maintainer runs them.

Code paths are relative to `cuewise-fe`, the client repo. Nothing changed in `cuewise-be`: AF4a's API (`../af4a-drill-backend/learnings.md`) is the other half.

## 1. Why it exists
AF4a made the API able to run a drill: three questions of one answer type, up to three marked attempts each, a tip, a summary. Nothing in the client called it. AF4b is the page that does, so a candidate can practise one answer format (a story, a hypothetical, an opinion, a concept, a design) and see which parts of it they covered, instead of waiting for a whole interview's feedback.

## 2. What it is
- The setup page has a first choice, "Full interview" or "Practice a format". The drill form asks for role, level and one of five types, each card naming the parts of its format.
- The drill runs in the **same room** as an interview (`/interviews?session=<id>`): the same lobby, microphone, recording, transcription, review and spoken question. Only two things differ: an answer is an *attempt* that stays on the same question, and a result panel sits under the room.
- After each attempt the panel shows the format's parts (present, missing, or "not confirmed"), a fixed tip, the attempts left, and for a retry what changed since the attempt before. "Try again" records again; "Next question" (or "Finish drill" on the third) moves on.
- A finished drill shows a summary with each question's best checked attempt. History, the dashboard and the feedback page know that a drill has a summary, not feedback.

## 3. When to use it
| Do this | When | Why / limit |
|---|---|---|
| Practice a format | You know which kind of answer you struggle with | Three questions, three tries each; no overall score |
| Full interview | You want the whole experience and a scored report | Feedback is per interview, never per drill |

**I'd revisit this when** a drill needs its own route (for example a drill with typed answers, or a drill that must not open the lobby), because the room-branch design leans on the room's lobby and devices.

## 4. How it works
Options considered:

| Approach | Verdict |
|---|---|
| A. Branch the room route on `practice_style` and swap the turn hook's answer port | **Chosen.** Reuses the lobby, recorder, transcription and review; old `?session=` links to a drill land on the drill by construction |
| B. A separate drill route with its own reducer and hook | Rebuilds hundreds of lines of the room (DRY rule) and needs guards on the room route anyway |
| C. A text-only drill page | Drops the Join now voice flow the roadmap names |

One attempt, from the microphone to the panel:
1. `ActiveInterview` picks the wrapper from `session.practice_style` (`src/app/(app)/interviews/_components/ActiveInterview.tsx:128` interview, `:138` drill). Both render the same `LiveInterview`, handing it an `answer` port; the drill also hands it a `drill` object. Each wrapper calls its own answer hook, so hooks stay unconditional and the realistic room is untouched.
2. `useInterviewTurn` runs the same state machine (`reduceRoomTurn`). When the candidate sends, it calls `answer.send(question, text)`. For a drill that is `useDrillAnswer` (`src/modules/interviews/hooks/use-drill-answer.ts:54`), which posts the attempt.
3. A saved attempt returns `{ kind: "kept" }`. The turn hook dispatches `attemptKept` (`use-interview-turn.ts:89`), and the reducer goes back to "your turn" with the unsent text cleared and nothing spoken (`src/modules/interviews/utils/room.utils.ts:183`).
4. The hook keeps the reply as `fresh`; after a reload the same result is rebuilt from the stored drill by `storedResult` (`src/modules/interviews/utils/drill.utils.ts:115`), which compares the last attempt with the one before. A reply newer than the stored drill wins (`use-drill-answer.ts:47`).
5. `withDrillPanel` (`ActiveInterview.tsx:430`) puts the format-card switch and `DrillResultPanel` above the room controls. Both buttons are held unless it is the candidate's turn.
6. "Next question" calls `next()` (`use-drill-answer.ts:83`). The mutation writes the new interview into the cache, and the turn hook speaks the new question by itself: `followQuestionChanges` (`use-interview-turn.ts:231`) reacts to the open question changing, from any phase after Join. After the third question the interview is `completed`, and the container swaps the room for the summary (`InterviewsContainer.tsx:249`).

Decisions and why:
- **Attempts are not transcript messages.** The API never returns answer text. The previous answer lives in `useDrillAnswer`'s state only (never browser storage, never the Query cache), so a reload shows the result without the old text. The cost: a drill's transcript panel shows questions without answers (known, accepted).
- **`kept` instead of `saved`.** An interview answer produces a reply and a next question; an attempt produces neither. A third send result says exactly that, so the reducer and the existing interview tests needed no change beyond one new event.
- **The turn follows the question, not the send.** The plan had a `followNextQuestion()` action called after `next()`. Reacting to the open question changing is state-driven (no race with the reply) and also covers another tab moving the drill on.
- **Never resend on its own.** An attempt is a paid model call and counts toward the three. When no reply came back, `useDrillAnswer` drops the unsent text, says so and reloads the drill to see whether the attempt was saved (`use-drill-answer.ts:14` lists the two errors that keep the text instead: rate limit and a generic failure).
- **One boolean in `localStorage`.** The format card's choice is remembered per user under `cuewise:drill-format-card:<user id>` (`constants.ts:724`). `useFormatCardPreference` (`src/modules/interviews/hooks/use-format-card-preference.ts:34`) reads it through `useSyncExternalStore`, accepts only a real boolean, and falls back to "shown" in memory when storage throws. No token, no answer, no personal text is written.
- **Drills have no feedback.** `getCompletedLink` (`drill.utils.ts:132`) is the one place that says where a completed row goes. The dashboard asks for no feedback when the newest completed row is a drill (`DashboardContainer.tsx:32`), and the feedback page reads the interview first and replaces the route with the drill when it is one (`src/modules/interviews/hooks/use-interview-feedback.ts:26`, `:33`).
- **The forwarder needed budgets.** The BFF forwarder cut every call without a listed budget at 15 s, which would end a marking that was still succeeding. Drill start gets 60 s, attempts and next 45 s (`src/app/api/[...path]/route.ts:61`). The plan missed this; it was found in `/implement`.

## 5. What can go wrong
| Failure | What the user sees | What the code does | Proof (test) |
|---|---|---|---|
| Marking unavailable | "We couldn't check this answer, but it still counts as an attempt" | Reply has `marked: false`, no parts; Try again stays enabled | `use-drill-answer.test.tsx` "an unmarked attempt shows no parts but still counts"; `DrillResultPanel.test.tsx` "an unmarked attempt says so" |
| Words could not be matched | A neutral line: "not a mark against you" | `not_confirmed` is kept distinct from `missing` | `FeedbackFormatBreakdown.test.tsx` "shows the fixed sentence under a missing part and a neutral line for not confirmed" |
| Attempts used (409) | A message; the room reloads where the drill is | Drops the unsent text, reloads | `use-drill-answer.test.tsx` "a 409 DRILL_ATTEMPTS_USED drops the unsent answer…" |
| Question already moved (another tab) | A message; the new question is spoken | Reload, then `followQuestionChanges` speaks it | same test for `QUESTION_NOT_CURRENT`; `use-interview-turn.test.tsx` "speaks a new open question…" |
| Lost reply | "We couldn't tell whether your answer was saved" | No resend; reload shows the real state | `use-drill-answer.test.tsx` "when no reply came back it does not resend" |
| Rate limit | A message; the answer stays in review | `failed`, text kept | same file, `it.each` with 429 |
| Storage blocked | Nothing visible; the card toggle still works for this page | In-memory fallback | `use-format-card-preference.test.tsx` "throwing storage" |
| An old feedback link to a drill | The drill's own screen, never a feedback error | `router.replace`, no feedback request | `FeedbackContainer.test.tsx` |
| A drill in the dashboard's "latest feedback" | A summary link, no score | No feedback request, drill body in the card | `DashboardContainer.test.tsx` "latest result, drill" |
| Answer text in storage | Never | Text only in hook state | `use-drill-answer.test.tsx` "a retry keeps the previous answer's text and parts for the before/after view, in memory only" |
| A hostile answer or question text | Shown as text, never as markup | Rendered as React text | `DrillResultPanel.test.tsx` "a retry shows what changed since the attempt before and keeps the previous answer collapsed" (its answer text contains a `<b>` tag that stays visible as text) |

## 6. Try it yourself
1. Start `cuewise-be` and `cuewise-fe`, open `/interviews`, choose "Practice a format", pick Backend, Junior and Hypothetical. Predict what the Join screen offers. (Join now only; no "Join live".)
2. Answer the first question with one vague sentence. Predict the parts and the attempts line. (Parts mostly missing; "Attempt 1 of 3 · 2 left".)
3. Press Try again and say the approach, the steps and how you would check. Predict what each part says. (Present parts show "(was missing)"; the previous answer is collapsed under "Your previous answer".)
4. Reload the page. Predict what survives. (The result and the comparison, because they come from the stored drill; not the previous answer's text.)
5. Hide the format card, reload and open another drill. Predict the card. (Still hidden: the choice is remembered for you in this browser.)
6. Finish the third question with "Finish drill". Predict where you land and what History offers for the row. (The summary; History says "View summary", never "View feedback".)

## 7. What surprised me
- Measurements (`cuewise-fe`, `npm test`, 2026-12-20): 70 files and 1192 tests before AF4b; 78 files and 1314 tests after. `npx tsc --noEmit` and `npm run lint` clean.
- `npm run build` exits 0, but three times in six runs it printed a Next.js "known security vulnerability" notice and stopped, then built on the retry. The message is about the installed Next.js version, not about AF4b's code; it is the maintainer's call (section 9).
- The constants file is a trap for order: a `const` that uses another `const` defined further down fails at load time, not in the type check of a neighbouring file. The drill copy had to sit below `DRILL_MAX_ATTEMPTS` and `FORMAT_HINTS`.
- A modal loading overlay hides the form behind it from the accessibility tree, so the busy-button test needed `hidden: true`. That is correct behaviour for a screen reader, which is what the overlay is for.
- No model evaluation applies: AF4b changes no prompt, rubric, model, retrieval or `app/ai/` code (the marking is AF4a's), so no eval or baseline comparison was run.
- **Pending:** two hand runs in Join now (AC18) and AF4a's marking latency (its AC14).

## 8. Check your understanding
1. Why does a saved attempt return `kept` instead of reusing `saved`?
2. Why does `useDrillAnswer` not resend an attempt after a lost reply?
3. After a reload the result is back but the previous answer's text is not. Why, and where would you change that if you wanted it?
4. Why does the dashboard pass `undefined` to `useFeedbackQuery` for a drill?
5. What happens in the room if another tab presses "Next question" while this one is on your turn?

<details>
<summary>Answers</summary>

1. `saved` carries the interviewer's reply and a next question, which the turn speaks. An attempt has neither, so the turn must stay on the question and say nothing.
2. Each attempt is a paid model call and counts toward the three. It reloads the drill to see whether the attempt was saved; the candidate decides about a new one.
3. The API never returns answer text and nothing stores it in the browser, by design (privacy). To keep it you would need to store it in the backend (a decision for AF4a) or in session storage, which the rules forbid for personal text.
4. With no id no request is made, so nothing can start a generation or show an error for something that is never scored; the card links the summary instead.
5. This tab's interview refetches, the open question changes, `followQuestionChanges` cancels any recording or unsent text and speaks the new question.

</details>

## 9. Go deeper / Still open
- Spec: `spec.md`, plan: `plan.md`, task log: `task.md`, in this folder. The API half: `../af4a-drill-backend/`.
- **Hand runs (AC18) are pending, the maintainer runs them:** a story drill and a hypothetical drill in Join now (dev server): start, answer, retry once, hide the card, reload mid-drill, finish; confirm the summary, History and the dashboard. Write what was seen here.
- **AF4a's marking latency (its AC14)** is read from the Langfuse traces; the pending state in the panel was built on the expectation that it is acceptable.
- Confirm in the hand run that the transcript and speech endpoints answer for a drill (backend R5; checked in code, not yet seen live).
- The `npm run build` advisory (upgrade to a patched Next.js) is the maintainer's call; AF4b did not touch the dependency.
- Known gap: a drill's transcript panel shows earlier questions without answers (attempts are not messages).

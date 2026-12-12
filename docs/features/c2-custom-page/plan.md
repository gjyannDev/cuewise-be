# Implementation Plan: C2 — Custom Interviewer page

## Overview
Add a "Custom Interviewer" page in `cuewise-fe` where a candidate pastes their own questions and starts a C1 custom
interview in either room. Every place that leads to feedback stays closed for a custom interview, which shows its
transcript instead.

## Architecture & Design
- **The form.** A new setup form calls a new service method (`POST /interviews/custom`) through a new mutation, then
  opens the existing lobby at `/interviews?session=<id>`. Line cleaning and limits are pure functions behind the form's
  zod schema.
- **The mode.** `mode` enters the client through the session and list schemas. Each screen that offers feedback (the
  closing card, live-call completion, History, the dashboard, the feedback page) branches on it.
- **After a live call.** For a custom interview, `ActiveInterview` lifts its "finished" flag into state, so the
  read-only room with the closing card replaces the lobby. A small hook decides between "show the closing card" and
  "open feedback".

## Approaches Considered

**Form shape** (decided in `/create-plan` grilling, the maintainer, 2026-12-11)

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. Separate `CustomInterviewForm`, with `SectionCard` moved to its own file and shared | Two form files. The shared parts (role and level fields, cards, field components, constants) are reused, not copied | **Yes**. The two forms share 3 of about 7 fields, and their schemas and request types differ. |
| B. A `mode` prop on `InterviewConfigForm` | Follows the wording of cuewise-fe's "one form via a `mode` prop" rule | No. Nearly every section would branch, and both schemas, submit types and summaries would sit in one component. The rule's intent (no duplicated fields) is met by A's sharing. |

**After a custom live call completes** (decided in grilling)

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. Lift `finished` into `ActiveInterview` state. `useInterviewCompletion` refreshes, then calls `onFinished`, and the screen switches to `FinishedInterview` | Reuses the read-only room (transcript open, closing card). One small hook with its own test. The three call sites are wiring | **Yes** |
| B. Navigate to the same URL with a remount flag (`&done=1`) | No state change, but it adds a URL parameter only to remount, and the parameter must be cleaned up | No |
| C. A new reducer event that puts the live room's turn into `closed` | Touches `reduceRoomTurn` and the stage for a path that never used the turn | No |

**Feedback row actions**: one pure helper gives the "result" link of a completed row (feedback for generated, the
session for custom). History and the recent list both use it, and each keeps its own label and layout. The only other
option is to inline the `mode` check in both files, which duplicates the rule.

## Spec Requirements -> Implementation
- FR1 (page, sidebar) -> Step 5
- FR2 (form) -> Step 4
- FR3, FR4 (cleaning, count, limits) -> Step 2, shown by Step 4
- FR5, FR6 (request, after start) -> Step 3 (service, mutation), Step 5 (container navigation)
- FR7 (start errors) -> Step 3 (mapping), Step 5 (container routing to field or toast)
- FR8 (`mode`) -> Step 1
- FR9 (Custom badge) -> Step 6
- FR10 (closing card) -> Step 7
- FR11 (live-call completion) -> Step 8
- FR12 (History, recent list) -> Step 9
- FR13 (dashboard card) -> Step 10
- FR14 (feedback page) -> Step 11
- FR15 (generated unchanged) -> every step keeps the generated tests passing; explicit cases in Steps 7 to 11

## Implementation Steps
Checkpoint interval: every 3 steps (large plan).

All paths are in `cuewise-fe` unless they start with `cuewise-be/`. `FE gates` = `npm test`, `npm run lint` and
`npx tsc --noEmit` in `cuewise-fe`.

1. **`mode` in the client.**
   - Add `INTERVIEW_MODES = ["generated", "custom"]` with a keep-in-step comment, a `CUSTOM_MODE_LABEL` ("Custom"), and
     an `interviewSessionRoute(id)` helper (`/interviews?session=<id>`, encoded) next to `feedbackRoute`.
   - Add a required `mode` enum to `sessionSchema` and `interviewListItemSchema`.
   - Add `mode: "generated"` to every test fixture that builds a session or list item: `tests/helpers/interviews.ts`
     and the inline sessions in the 8 test files listed under Affected Files.
   - Files: `src/modules/interviews/constants.ts`, `src/modules/interviews/schemas/interviews.schema.ts`, the fixtures.
   - Verify: `npx vitest run tests/modules/interviews/schemas` + FE gates.
   - Test: first. Seam (confirmed): `interviewSchema.parse` / `interviewListItemSchema.parse`, which read `mode` and
     refuse a response without it (AC5, EC27).

2. **Line cleaning, limits and the form schema.**
   - Constants: `CUSTOM_QUESTIONS_MAX` (10) and `CUSTOM_QUESTION_MAX_LENGTH` (500), with a keep-in-step comment naming
     `MAX_QUESTION_COUNT` and `CUSTOM_QUESTION_MAX_LENGTH` in `interviews_constants.py`. The copy from the spec's UX
     Requirements goes in a `CUSTOM_INTERVIEW_COPY` object.
   - New `src/modules/interviews/utils/custom.utils.ts` with `cleanQuestionLines(text)`: split on `\r?\n`, trim, remove
     one leading marker (1–3 digits then `.` or `)`, or `-`, `*`, `•`, followed by whitespace or the end of the line),
     trim again, drop blanks.
   - `customInterviewFormSchema` in `interviews.schema.ts`. The form edits `role`, `level`, `interview_type` and
     `questions` (the raw text). The output is the request body: the three choices plus `questions` as the cleaned
     array. One refine reports every list error on the `questions` field: none, more than 10, the first line over 500
     characters (counted with the string's code points, as Python does), the first NUL. Each error uses the spec's
     message with the 1-based position. `interview_type` accepts `behavioral` and `technical` only, with the existing
     "Choose an interview style" message.
   - Types `CustomInterviewFormValues` (input) and `StartCustomInterviewRequest` (output) in `interviews.types.ts`.
   - Files: `constants.ts`, `utils/custom.utils.ts` (new), `schemas/interviews.schema.ts`, `types/interviews.types.ts`.
   - Verify: `npx vitest run tests/modules/interviews/utils/custom.utils.test.ts tests/modules/interviews/schemas` +
     FE gates.
   - Test: first. Seams (confirmed): `cleanQuestionLines(text)` and `customInterviewFormSchema.safeParse(values)`.
     Slices in order:
     1. trim and blank lines (EC9);
     2. each marker kind (EC5);
     3. a glued number and a negative number kept (EC6);
     4. marker-only lines dropped (EC7);
     5. a double marker (EC8);
     6. duplicates kept (EC10), and a wrapped line counted as two (EC11);
     7. the schema with 0, 10 and 11 lines (EC1, EC2);
     8. 500 and 501 characters, with an astral character counted once (EC3);
     9. NUL (EC4);
     10. `mixed` and a missing role, level or style (EC12);
     11. the output has exactly the four keys (AC2).

3. **Service, mutation and start-error mapping.**
   - `interviewsService.startCustom(request)` posts to `/interviews/custom` with the default timeout (no model runs)
     and parses `interviewSchema`.
   - `useStartCustomInterviewMutation` (new `interviewKeys.startCustom()` key) does what `useStartInterviewMutation`
     does on success: seed `detail(id)` and invalidate `lists()`. Both mutations share one `onSuccess` helper inside
     the queries file.
   - `getCustomStartErrorResult(error)` in `custom.utils.ts` returns field errors or null:
     - a 422 on `questions` or `questions.N` gives `{ questions: <generic copy> }`;
     - a 422 on `role`, `level` or `interview_type` gives that field the backend's issue text, as the generated form
       does (the issue names the rule, never the input);
     - anything else gives null (the container then toasts).
   - Files: `services/interviews.services.ts`, `queries/interviews.keys.ts`, `queries/interviews.queries.ts`,
     `utils/custom.utils.ts`, `types/interviews.types.ts` (`CustomInterviewFieldErrors`).
   - Verify: `npx vitest run tests/modules/interviews/services tests/modules/interviews/queries tests/modules/interviews/utils/custom.utils.test.ts`
     + FE gates.
   - Test: first. Seams (confirmed): `interviewsService.startCustom(request)`, `getCustomStartErrorResult(error)`, and
     the mutation's cache writes through renderHook (AC3, AC4, EC14).

   **Checkpoint 1.**

4. **The custom setup form.**
   - Move `SectionCard` out of `InterviewConfigForm` into `components/setup/SectionCard.tsx` (it is now used by two
     files) and import it in both.
   - New `components/setup/CustomInterviewForm.tsx`, presentational with props `isPending` and `onSubmit`, which
     resolves with field errors or nothing (the same contract as the generated form). It uses react-hook-form with
     `zodResolver(customInterviewFormSchema)` and `mode: "onTouched"`, and has three cards:
     - "Role & level": `SelectField`, segmented `RadioGroupField`;
     - "Interview style": `RadioGroupField` cards for behavioral and technical, with no default;
     - "Your questions": `TextAreaField` with the label, placeholder and description.
   - The text area's description holds the live count ("N questions · N / 10", in the error colour over 10), computed
     with `cleanQuestionLines` on the watched text. It isn't a live region.
   - A sticky summary card lists role, level, style and number of questions, with the Start button (spinner and
     "Starting…" while pending).
   - The fieldset and the button are disabled while busy. Server field errors go to `setError` with focus. There is no
     loading overlay (D3).
   - Files: `components/setup/SectionCard.tsx` (new), `components/setup/InterviewConfigForm.tsx`,
     `components/setup/CustomInterviewForm.tsx` (new), `constants.ts` (copy, two-option style list).
   - Verify: `npx vitest run tests/modules/interviews/components/setup` + FE gates.
   - Test: after (UI):
     - the count follows the text, and pasted markers don't change it;
     - limit errors show under the text area with `aria-describedby`;
     - a valid submit sends exactly the request (AC2);
     - the fieldset is disabled while pending, so a second press sends nothing (EC13);
     - server field errors appear (AC4);
     - the generated form's tests still pass.

5. **Page, container and sidebar item.**
   - New route `src/app/(app)/custom-interviewer/page.tsx`, built like `/interviews`: Suspense, `requireUser`, then the
     container.
   - New route-private `_components/CustomInterviewContainer.tsx`. It uses the mutation, then
     `router.push(interviewSessionRoute(id))` in a transition, so the form stays busy until the lobby replaces it. On
     error it maps with `getCustomStartErrorResult`; with no fields it shows the no-response toast or the start toast
     (`useMutationCallbacks`, the same messages as the generated start).
   - Add `CUSTOM_INTERVIEWER_ROUTE` and a user sidebar item "Custom Interviewer" (icon `ListChecks`, description "Practise
     the questions you were given.") after "AI Mock Interview" in `navigation.constants.ts`.
   - Files: `src/app/(app)/custom-interviewer/page.tsx` (new), `src/app/(app)/custom-interviewer/_components/CustomInterviewContainer.tsx`
     (new), `src/modules/interviews/constants.ts`, `src/modules/navigation/navigation.constants.ts`.
   - Verify: `npx vitest run "tests/app/(app)/custom-interviewer" tests/modules/navigation` + FE gates + `npm run build`
     (a new route).
   - Test: after:
     - a 201 pushes `/interviews?session=<id>` (AC3);
     - a mapped 422 reaches the form;
     - no response gives the timeout toast (EC16), and other errors the start toast (AC4);
     - the sidebar lists the item for users and not for admins (AC5);
     - EC15 (an expired session) and EC17 (the in-progress interview abandoned) are existing behaviour, with no new
       code.

6. **"Custom" badge.**
   - An inline outline `Badge` with `CUSTOM_MODE_LABEL` when `mode === "custom"`, in four places:
     - History's role column cell (`interview-history-columns.tsx`);
     - the continue card's title line (`ContinueInterviewCard.tsx`);
     - each recent-list row (`RecentInterviewsCard.tsx`);
     - the title bar, next to the "Résumé-aware" badge (`InterviewTitleBar.tsx`).
   - No new component: the rule forbids a file that renders one primitive with fixed props.
   - Files: the four above.
   - Verify: `npx vitest run tests/modules/interviews/components "tests/app/(app)"` + FE gates.
   - Test: after. The badge is shown for custom and absent for generated in the continue card, the title bar, the recent
     list (DashboardContainer test) and History (new HistoryContainer test, see Step 9) (AC11).

   **Checkpoint 2.**

7. **Closing card for custom interviews.**
   - `InterviewClosingCard` gets a third variant, `customCompleted`, in its `VARIANTS` map. Its title is "Interview
     complete" and its description is the spec's text (feedback isn't available for your own questions yet; open the
     transcript). It shows no feedback button, and "Start a new interview" stays primary.
   - In `ActiveInterview`, both `LiveInterview` (phase `closed`) and `FinishedInterview` pick the variant: ended,
     otherwise custom or completed. They pass no `feedbackHref` for custom.
   - The variant's copy stays in the card's `VARIANTS` map, like the other two variants.
   - Files: `components/room/InterviewClosingCard.tsx`, `src/app/(app)/interviews/_components/ActiveInterview.tsx`.
   - Verify: `npx vitest run tests/modules/interviews/components/room` + FE gates.
   - Test: after. The custom variant has no "Get feedback", carries the transcript text and focuses its heading when
     asked. The completed and ended variants are unchanged (AC6, EC22, EC25).

8. **Live-call completion for custom interviews.**
   - New hook `hooks/use-interview-completion.ts`, `useInterviewCompletion({ session, onFinished })`, returns
     `complete()`:
     - custom: `useRefreshInterview(id)`, then `onFinished()`, which also runs when the refresh fails (decided in
       grilling: the closing card with the cached transcript);
     - generated: `router.push(feedbackStartRoute(id))`.
     - It keeps one identity per interview: `onFinished` is held in a ref, so `complete()` depends only on the router,
       the refresh and the session. This matters because LiveCall's `onClose` effect lists `onClose` in its deps
       (`LiveCall.tsx:77`), so a new `closeLive` identity after the call closes would fire `onClose` again.
     - It also returns `finishing` (true from a custom `complete()` until `onFinished` runs).
   - In `ActiveInterview`, the once-only `finishedWhenOpened` becomes `[finished, setFinished]`. `LiveInterview` gets a
     stable `onFinished` (a `useCallback` over `setFinished(true)`), and the three paths call `complete()` instead of
     pushing feedback. `closeLive` adds `complete` to its deps. The three paths:
     - `closeLive` when completed (after `setLiveOpen(false)`);
     - `closeLive`'s status read after a Leave;
     - `voiceFallback.onCompleted`.
   - While `finishing`, `LiveInterview` renders the container's session skeleton instead of the lobby, so Join now and
     Join live never show on a completed interview during the refresh. The skeleton moves from `InterviewsContainer` to
     an export the room can use, or is passed as a prop; `/implement` picks the smaller change.
   - `FinishedInterview` then shows the transcript (open) and the custom closing card.
   - Files: `src/modules/interviews/hooks/use-interview-completion.ts` (new),
     `src/app/(app)/interviews/_components/ActiveInterview.tsx`, and possibly
     `src/app/(app)/interviews/_components/InterviewsContainer.tsx` (the skeleton).
   - Verify: `npx vitest run tests/modules/interviews/hooks/use-interview-completion.test.tsx tests/modules/interviews/hooks/use-voice-fallback.test.tsx`
     + FE gates.
   - Test: first. Seam (confirmed): `useInterviewCompletion(...).complete()` through renderHook, with `next/navigation`
     and the refresh mocked. Slices:
     1. custom refreshes, then finishes, and never pushes;
     2. custom finishes after a failed refresh;
     3. generated pushes the feedback start route and doesn't refresh;
     4. the returned function is stable across renders, even when a new `onFinished` is passed;
     5. `finishing` is true during a custom refresh and false otherwise.
   - That the three call sites use it (EC19 to EC21) is checked by the hand check (AC12), as decided in grilling.

9. **History and recent-list actions.**
   - New `interviewResultHref(item)` in `utils/history.utils.ts`: `feedbackRoute(id)` for generated,
     `interviewSessionRoute(id)` for custom.
   - History's completed row shows "View" (generated, to feedback, as today) or "Transcript" (custom, accessible name
     "View transcript of …").
   - The recent list's completed row shows "Feedback" or "Transcript" in the same way.
   - In-progress and abandoned rows don't change.
   - Files: `utils/history.utils.ts`, `components/history/interview-history-columns.tsx`,
     `components/dashboard/RecentInterviewsCard.tsx`, `constants.ts` (labels).
   - Verify: `npx vitest run tests/modules/interviews/utils/history.utils.test.ts "tests/app/(app)"` + FE gates.
   - Test: after. A new `tests/app/(app)/history/_components/HistoryContainer.test.tsx` mocks
     `useInterviewHistoryQuery` and `next/navigation` and renders the real table. It checks that a completed custom row
     has a Transcript link to the session with its accessible name, and that a generated row links to feedback (AC8,
     EC18). The DashboardContainer test covers the recent list, and the helper gets a unit test.

   **Checkpoint 3.**

10. **Dashboard "Latest feedback" card for a custom interview.**
    - In `DashboardContainer`, when `latestCompleted.mode === "custom"`, the feedback query gets no id, so no request
      is made. The card's status follows the completed query alone, and the snapshot is `{ kind: "custom" }`, a new
      member of `FeedbackSnapshot` in `dashboard.utils.ts`.
    - `FeedbackSnapshotCard` renders that kind as the spec's note with a "View transcript" link
      (`interviewSessionRoute`) and no "View feedback" action.
    - Files: `src/app/(app)/_components/DashboardContainer.tsx`, `components/dashboard/FeedbackSnapshotCard.tsx`,
      `utils/dashboard.utils.ts` (type), `constants.ts` (`DASHBOARD_COPY.feedback.custom`).
    - Verify: `npx vitest run "tests/app/(app)/_components/DashboardContainer.test.tsx"` + FE gates.
    - Test: after:
      - a custom newest-completed interview shows the note and the transcript link;
      - `useFeedbackQuery` was called with `undefined`;
      - generate is never called;
      - generated cases are unchanged;
      - the card stays hidden with no completed interview (AC9, EC23, EC24).

11. **Feedback page safety net.**
    - `FEEDBACK_ERROR_CODES.customUnavailable = "CUSTOM_FEEDBACK_UNAVAILABLE"`.
    - `getFeedbackErrorResult` maps that 409 to `{ kind: "customUnavailable" }`, and `getFeedbackView` passes it
      through as a screen. Both union types gain the kind.
    - `FeedbackStateMessage` gains the kind: an icon, `FEEDBACK_MESSAGES.customUnavailable` copy, and one action "View
      transcript" (`interviewSessionRoute`), with no Try again. It is not an alert.
    - Files: `constants.ts`, `utils/feedback.utils.ts`, `types/interviews.types.ts`,
      `components/feedback/FeedbackStateMessage.tsx`.
    - Verify: `npx vitest run tests/modules/interviews/utils/feedback.utils.test.ts tests/modules/interviews/components/feedback`
      + FE gates.
    - Test: first for the mapping (seam confirmed: `getFeedbackErrorResult`, `getFeedbackView`), then after for the
      message: a new `FeedbackStateMessage.test.tsx` checks the transcript link and the absence of a retry (AC10,
      EC26). The other codes keep their screens.

12. **Close-out.**
    - Run the full gates and `npm run build` in `cuewise-fe`, and `uv run pytest` in `cuewise-be` (it must be
      unchanged).
    - The maintainer runs the hand check (AC12; steps in the roadmap's C2 "Hand check").
    - Write `cuewise-be/docs/features/c2-custom-page/learnings.md` (the hand-check result included) and fill `task.md`.
    - Run `graphify update .` in both repos. Tick C2 in the roadmap's Progress once it is reviewed.
    - Files: `cuewise-be/docs/features/c2-custom-page/{task,learnings}.md`, `cuewise-be/docs/interview-modes-roadmap.md`.
    - Verify: FE gates + `npm run build`; `uv run pytest` and `uv run --with ruff ruff check app tests` in `cuewise-be`.
    - Test: skip (docs and checks only); the full suites above must pass.

## Affected Files & Patterns
- **New:**
  - `src/app/(app)/custom-interviewer/page.tsx` and `_components/CustomInterviewContainer.tsx`;
  - `components/setup/{CustomInterviewForm,SectionCard}.tsx`;
  - `utils/custom.utils.ts`;
  - `hooks/use-interview-completion.ts`.
- **Changed:**
  - `constants.ts`, `schemas/interviews.schema.ts`, `types/interviews.types.ts`;
  - `services/interviews.services.ts`, `queries/interviews.{keys,queries}.ts`;
  - `utils/{history,dashboard,feedback}.utils.ts`;
  - `components/setup/InterviewConfigForm.tsx`, `components/room/{InterviewClosingCard,InterviewTitleBar}.tsx`;
  - `components/dashboard/{ContinueInterviewCard,RecentInterviewsCard,FeedbackSnapshotCard}.tsx`;
  - `components/history/interview-history-columns.tsx`, `components/feedback/FeedbackStateMessage.tsx`;
  - `src/app/(app)/interviews/_components/ActiveInterview.tsx`, `src/app/(app)/_components/DashboardContainer.tsx`;
  - `src/modules/navigation/navigation.constants.ts`.
- **Fixtures gaining `mode`:**
  - `tests/helpers/interviews.ts`;
  - `ContinueInterviewCard`, `InterviewRoom`, `InterviewTitleBar` and `InterviewConfigForm` tests;
  - `interviews.schema`, `interviews.services`, `format.utils` and `interview.utils` tests.
- **New tests:**
  - `tests/modules/interviews/utils/custom.utils.test.ts`;
  - `tests/modules/interviews/components/setup/CustomInterviewForm.test.tsx`;
  - `tests/app/(app)/custom-interviewer/_components/CustomInterviewContainer.test.tsx`;
  - `tests/modules/interviews/hooks/use-interview-completion.test.tsx`;
  - `tests/app/(app)/history/_components/HistoryContainer.test.tsx`;
  - `tests/modules/interviews/components/feedback/FeedbackStateMessage.test.tsx`.
- **Patterns to follow:**
  - `InterviewsContainer.handleStart` (mutation, then push in a transition, field errors or toast);
  - `getStartErrorResult` (422 field mapping);
  - `useRefreshInterview` and `useVoiceFallback` (a refresh before a screen switch);
  - the DashboardContainer test (mocked queries, `@testing-library/react`, no jest-dom);
  - the `VARIANTS` map in the closing card;
  - `FEEDBACK_ERROR_CODES` and `FEEDBACK_MESSAGES`.
- **Risks:**
  - Whitespace: JS `trim()` and Python `strip()` trim slightly different sets of characters, and the backend is still
    the authority. EC14's generic 422 covers any line the client accepts and the backend refuses.
  - Unmounting `LiveInterview` on finish must release the camera and restore the sidebar. `useCamera` stops its tracks
    on unmount and `useRoomSidebar` restores the sidebar in its cleanup; verify by hand.
  - A completed custom live call that finishes while the agent's closing line is still playing: the call has already
    ended (completed), so nothing is cut that isn't cut today (U8c's line).

## Testing Strategy
- **Framework and command:** Vitest, `npm test` (or `npx vitest run <path>`). DOM tests start with
  `// @vitest-environment happy-dom` and use `@testing-library/react`, with no jest-dom (attribute checks). Imports use
  `@/` and `@tests/`.
- **Gate commands** (after every step, in `cuewise-fe`):
  - `npm test`, `npm run lint`, `npx tsc --noEmit`;
  - `npm run build` after Step 5 and in Step 12;
  - `cuewise-be`: `uv run pytest` once in Step 12 (no backend change expected).
- **Coverage map:**

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 2 | first | `cleanQuestionLines` |
| AC2 | 2, 4 | first, after | schema output keys; form submit |
| AC3 | 3, 5 | first, after | service and mutation cache; container push |
| AC4 | 3, 5 | first, after | `getCustomStartErrorResult`; container toasts |
| AC5 | 1, 5 | first, after | schemas read `mode`; sidebar test |
| AC6 | 7 | after | closing card variants |
| AC7 | 8 | first | hook seam; call sites by hand (AC12), decided in grilling |
| AC8 | 9 | after | HistoryContainer and DashboardContainer tests |
| AC9 | 10 | after | DashboardContainer test |
| AC10 | 11 | first, after | feedback utils; `FeedbackStateMessage` |
| AC11 | 6 | after | badge in four places |
| AC12 | 12 | after | hand check by the maintainer |
| AC13 | 12 | skip | full gates and build |
| EC1–EC4 | 2 | first | schema messages, with 1-based positions |
| EC5–EC11 | 2 | first | line cleaning |
| EC12 | 2 | first | missing or `mixed` choice |
| EC13 | 4 | after | disabled fieldset while pending |
| EC14 | 3 | first | generic 422 copy, no backend text |
| EC15 | 5 | skip | existing session redirect, unchanged (`api.helper` / axios tests) |
| EC16 | 5 | after | timeout toast |
| EC17 | 5 | skip | backend behaviour (C1 tested); no client code |
| EC18 | 7, 9 | after | finished room and transcript links |
| EC19–EC21 | 8 | first | hook; wiring by hand (AC12) |
| EC22 | 7 | after | ended variant unchanged |
| EC23, EC24 | 10 | after | dashboard card |
| EC25 | 7, 8, 9, 10 | after, first | generated paths unchanged |
| EC26 | 11 | first, after | 409 maps to its own screen |
| EC27 | 1 | first | schema refuses a missing `mode` |

- **Must verify, not assume** (hand check):
  - the live agent speaks the closing line on a custom interview's last answer before the call ends;
  - finishing a custom live call releases the camera and restores the sidebar;
  - the backend always sends `mode` (C1 tests say yes).
- **Open questions:** none. Every EC has an expected outcome.
- **Known baseline failures:**
  - `cuewise-be`: `test_a_valid_docx_gives_its_paragraphs_then_its_table` is flaky (it once failed in a full run, then
    passed on rerun; unrelated);
  - `ruff check .` reports 47 errors in old Alembic revisions, so check `app tests` only;
  - `cuewise-fe`: none known.

## Blockers & Resolutions
- After a live call the screen is stuck in the lobby -> lift `finished` into state and switch to the read-only room
  (Step 8, decided in grilling).
- A failed refresh after a custom completion -> show the closing card with the cached transcript (decided in grilling).
- The feedback card needs a mode filter the backend lacks -> no feedback request for a custom newest-completed
  interview; a note instead (Step 10, the maintainer in `/slice C2`).
- A typed feedback address -> mapped 409 screen (Step 11, D5).

## Trade-offs & Rationale
- **Separate form over a `mode` prop:** keeps both schemas and submits readable; shared pieces are reused, not copied
  (grilling).
- **The hook seam over a full `ActiveInterview` test:** the decision logic is tested; the wiring is three call sites
  checked by hand. A container test would need LiveKit, camera, recorder and voice fakes for a file with no tests today
  (grilling).
- **No overlay, no forwarder budget:** a custom start calls no model, so the default 15 s and a busy button are enough
  (D3, spec).
- **`interviewResultHref` helper:** one rule for "where a completed row's result lives", used by History and the recent
  list. C3 changes it in one place.
- **Inline badge:** the project's rule against one-primitive component files.

## Project Rules Applied
- `cuewise-fe/CLAUDE.md`:
  - service -> query -> component (Steps 3, 5);
  - dumb components with containers owning queries (Steps 4, 5, 10);
  - "earn its file" (`SectionCard` reused by two files, so it gets its own; the badge stays inline);
  - forms use react-hook-form + zod and the shared fields, with server errors through `setError` (Step 4);
  - tests mirror `src/` with no jest-dom (all steps);
  - copy lives in `constants.ts`; `apiClient` only in services.
- `cuewise-be/CLAUDE.md` and the roadmap rules: frontend code in `cuewise-fe` and docs here; pasted text is untrusted
  (never in URLs, toasts or logs; errors name positions only); no eval (no AI change); no commits.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx | The C1 schema (`CustomInterviewCreateIn`, `_clean_questions`), its constants, and the feedback guard in the backend. |
| graphify | In `cuewise-fe`: the closing card, `useReadInterviewStatus`, `LiveInterview` and `FinishedInterview`, and the dashboard community. |
| grilling | Form shape, the live-finish design and its seam, the failed-refresh outcome, and confirmation of all test seams. |
| ponytail | No new component for the badge, no overlay, no forwarder change, a hook seam instead of a container test, one helper for row links. |
| security-review | Pasted text is untrusted: no `dangerouslySetInnerHTML`, never in a URL, toast or console, errors name positions only. |
| ui-ux-pro-max | Not invoked. The page reuses the existing setup layout and components, and the accessibility needs are in the spec's UX Requirements. |

## Ready to Implement
- All spec requirements (FR1–FR15) are mapped to steps.
- Every step has a Test tag, and every AC and EC is mapped (no uncovered IDs; EC15 and EC17 are skipped as existing
  behaviour, with the reason given).
- Gate commands are listed, and every step names its files and a verification command.
- Approaches Considered is filled, and the checkpoint interval is every 3 steps.
- Blockers are resolved and trade-offs documented.
- Deviation from the letter of a project rule: the separate form instead of a `mode` prop, approved in grilling. No
  deviation from the spec.

## Plan Review
Reviewed: 2026-12-12 | Level: low | Plan hash: c459c232 | HEAD: 3bd0fd4 (cuewise-fe fb34494, clean)
Verdict: ready
Checked against code: 34 claims (0 graphify, 14 ctx_search/shell, 20 ctx_read earlier this session at the same HEADs): 34 ok, 0 failed, 0 unverified
Findings: none open.
Fixed:
- F1 (should-fix), Step 8: `complete()` must keep one identity. LiveCall's `onClose` effect lists `onClose` in its deps (`LiveCall.tsx:77`). The fix holds `onFinished` in a ref, passes a stable `onFinished` and adds `complete` to `closeLive`'s deps.
- F2 (nit), Step 8: the session skeleton shows instead of the lobby while a custom completion refreshes.
- F3 (nits): Step 1 now says 8 fixture files; Step 7's copy stays in `VARIANTS`.
Left open: none.

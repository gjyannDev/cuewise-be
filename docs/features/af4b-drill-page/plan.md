# Implementation Plan: Drill page (AF4b)

Spec: `docs/features/af4b-drill-page/spec.md`. All code is in `C:\Users\My PC\Cuewise\cuewise-fe` (paths below are
relative to it); docs stay here. No backend change.

## Overview

Let a candidate start a drill from the setup page, answer it in the existing Join now room with the format card, see
each attempt's parts, tip and before/after, retry up to 3 times, read a summary, and reach drills correctly from
history and the dashboard.

## Architecture & Design

The drill is a branch of the existing room route `/interviews?session=<id>`: `InterviewsContainer` reads
`session.practice_style` (already in `SessionOut`) and, for a drill, loads `GET /{id}/drill` beside the interview and
transcript. The room's turn hook (`useInterviewTurn`) is reused as is for recording, transcription, review and speaking
the question; only its injected `answer` port changes: a new `useDrillAnswer` hook sends attempts instead of realistic
answers and keeps the latest result. A drill result panel sits in the room's `footer` slot; a completed drill shows a
summary instead of `FinishedInterview`. History, dashboard and feedback links pick their target from one history util.

## Approaches Considered

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. Branch the room route on `practice_style`, reuse `useInterviewTurn` with a drill answer port | Reuses lobby, mic check, recorder, transcription, review, TTS and the room layout; the turn hook needs one new send result and one "follow the next question" call. Old `?session=` links to a drill land on the drill by construction (EC11). | **Yes**: the frontend rule "multi-step room flows are a reducer with injected collaborators" exists for exactly this swap; ponytail: smallest diff |
| B. A separate drill route with its own reducer and hook | Clean separation, but rebuilds the lobby, recording, transcription and review flow (hundreds of lines) and needs guards on the room route anyway | No: duplicates the room (DRY rule) |
| C. A text-only drill page (typed answers) | Simplest UI, but drops the Join now voice flow the roadmap names | No: contradicts the slice ("in the Join now room") |

Deviation from spec, applied there: AC14, AC15, EC11 and EC13 were worded for a separate drill route; they now say
`?session=<drill id>` opens the drill and `409 NOT_A_DRILL` refetches the interview.

## Spec Requirements -> Implementation

- Drill types in the client (session, list item, attempt, drill read) -> Step 1
- Start, attempt, next and read calls; cache updates -> Step 2
- Error mapping, part comparison, summary rows, link targets -> Step 3
- Remembered format-card toggle (per user, storage-safe) -> Step 4
- Turn hook: an attempt that stays on the question; follow the next question -> Step 5
- Drill answer port: send, latest result, previous answer text in memory, next, errors -> Step 6
- Setup choice and drill form -> Step 7
- Drill room: lobby without live call, format card with toggle, result panel, buttons -> Steps 8a, 8b
- Resume and summary -> Step 9
- History, dashboard, feedback page guards -> Step 10
- Hand runs, learnings, gates -> Step 11

## Implementation Steps

Checkpoint interval: every 3 steps.

Every step's Verify ends with the gate commands: `npm test`, `npm run lint`, `npx tsc --noEmit` (and `npm run build`
on steps 7–10, which touch routes and pages).

1. **Drill schemas and types.** Add `practice_style` and `drill_type` to `sessionSchema` and `interviewListItemSchema`;
   add schemas for the drill start request, attempt reply, attempt item, drill question and drill read; pull the part
   object written inline in feedback's `format_parts` (`interviews.schema.ts:286`) out into a named part schema that
   feedback and the drill schemas share; infer the types. — Files: `src/modules/interviews/schemas/interviews.schema.ts`,
   `src/modules/interviews/types/interviews.types.ts` — Verify: `npm test -- tests/modules/interviews/schemas` + gates
   — Test: first. Seam: the exported zod schemas' `parse` (default-confirmed). Slices: session with drill fields;
   list item with drill fields; attempt reply marked; attempt reply unmarked (null parts and tip); drill read in
   progress; drill read completed with `best_attempt` null.

2. **Service, keys and queries.** `interviewsService.startDrill`, `attemptDrill`, `nextDrill`, `getDrill` through
   `apiClient`, parsed with step 1's schemas. Keys: `interviewKeys.drill(id)`. Queries: `useStartDrillMutation`,
   `useDrillQuery(id, enabled)`, `useDrillAttemptMutation` (on success invalidates the drill read),
   `useDrillNextMutation` (writes the returned interview into the interview cache, invalidates transcript and drill
   read, and history). The BFF forwarder gives the model-backed drill calls their budgets (found in `/implement`: the
   default 15 s would cut off a marking that is still succeeding): start 60 s, attempts and next 45 s. — Files:
   `src/modules/interviews/services/interviews.services.ts`,
   `src/modules/interviews/queries/interviews.keys.ts`, `src/modules/interviews/queries/interviews.queries.ts`,
   `src/app/api/[...path]/route.ts` —
   Verify: `npm test -- tests/modules/interviews/services/interviews.services.test.ts
   tests/modules/interviews/queries/interviews.queries.test.tsx "tests/app/api/[...path]/route.test.ts"` + gates — Test: first. Seam:
   the `interviewsService` drill methods with `apiClient` mocked, as the existing service tests do (default-confirmed).
   Slices: start sends role, level, drill_type only (AC1); attempt posts question_id and answer (AC6); next; read.

3. **Drill utils.** In a new `drill.utils.ts`: `getDrillErrorResult(error)` maps to `attempts-used`, `not-current`,
   `not-active`, `rate-limited`, `answer-needed`, `not-a-drill`, `not-found`, `no-response`, `failed`;
   `compareParts(previous, parts)` returns one row per part with before and after state, or null when `previous` is
   null; `drillSummaryRows(drill)` returns each question with its best attempt or "none checked"; `getCompletedLink(item)`
   returns where a completed row leads (feedback for an interview, the room route's summary for a drill; `?session=<id>`
   already serves an in-progress drill once step 9 branches the room route, so no other link changes). Copy and
   messages go in `constants.ts` (`DRILL_ERROR_MESSAGES`, `DRILL_ERROR_CODES`). — Files:
   `src/modules/interviews/utils/drill.utils.ts`, `src/modules/interviews/types/interviews.types.ts`,
   `src/modules/interviews/constants.ts` — Verify:
   `npm test -- tests/modules/interviews/utils/drill.utils.test.ts`
   + gates — Test: first. Seam: the exported functions (default-confirmed). Slices: each error code (EC1–EC4, EC6, EC7,
   EC13, EC14); compare with and without previous (AC9, EC5); not-confirmed kept distinct (EC17); summary with a
   none-checked question (EC16); links for interview / drill in progress / drill completed (AC14).

4. **Remembered format-card toggle.** Hook `use-format-card-preference(userId)`: shown by default; reads and writes a
   boolean in `localStorage` under a key carrying the user id; a missing, non-boolean or throwing storage means
   "shown" and the toggle still works in memory. — Files: `src/modules/interviews/hooks/use-format-card-preference.ts`,
   `src/modules/interviews/constants.ts` (the key prefix) — Verify:
   `npm test -- tests/modules/interviews/hooks/use-format-card-preference.test.tsx` + gates — Test: first. Seam: the
   hook's return `{ shown, toggle }` under happy-dom (default-confirmed). Slices: default shown (AC4); toggle persists
   and a fresh hook reads it (AC5); throwing storage (EC8); non-boolean value (EC9); another user id gets its own value
   (EC10).

5. **Turn hook: drill sends and the next question.** Add a `kept` send result (the attempt is saved, nothing to speak,
   the candidate stays on the question): the turn goes back to "your turn" with the unsent answer cleared. Add
   the option `followQuestionChanges` (changed in `/implement`, from the `followNextQuestion()` action: state-driven,
   so no race with the next reply): whenever the open question changes, the turn speaks it through the existing
   `resynced` event, from any phase after Join. A `failed` send
   keeps the unsent answer, as today (EC4). — Files: `src/modules/interviews/hooks/use-interview-turn.ts`,
   `src/modules/interviews/types/interviews.types.ts` (`SendResult`), `src/modules/interviews/utils/room.utils.ts` only
   if the reducer needs a guard change — Verify: `npm test -- tests/modules/interviews/hooks/use-interview-turn.test.tsx
   tests/modules/interviews/utils/room.utils.test.ts` + gates — Test: first. Seam: `useInterviewTurn`'s return with the
   existing fakes (default-confirmed). Slices: `kept` returns to your-turn without speaking; `failed` keeps the unsent
   answer; `followNextQuestion` speaks the new open question once; realistic behaviour unchanged (existing tests).

6. **Drill answer port.** Hook `use-drill-answer(sessionId, drill)`: implements the turn's `answer` port (`send`,
   `viewOptions`); `send` posts the attempt and returns `kept`, or `failed` (message shown, unsent kept) or `resync`
   (drill and interview refetched: EC1, EC2, EC6, EC13); keeps the latest result (from the reply, or from the drill
   read's last attempt on resume), the previous attempt's parts, and the previous answer's text for the current
   question in memory only (cleared on next); `next()` posts next and reports `moved` or `completed`; exposes
   `pending` for the aria-live state, `attemptsLeft`, `canRetry`, `canNext`. Never resends on its own. — Files:
   `src/modules/interviews/hooks/use-drill-answer.ts` — Verify:
   `npm test -- tests/modules/interviews/hooks/use-drill-answer.test.tsx` + gates — Test: first. Seam: the hook's
   return with the drill query and mutations mocked at the queries module (default-confirmed). Slices: marked attempt
   (AC7); unmarked (AC8, EC5); retry keeps previous text and parts (AC9, AC10); no attempts left (AC11); next before an
   attempt disabled (AC11, EC7); each error kind (EC1–EC4, EC6, EC13); resume from the drill read (AC13, EC15);
   nothing written to storage (AC10).

7. **Setup choice.** On the setup page, a choice between "Full interview" and "Practice a format"; the drill form
   (react-hook-form + zod: role, level, drill type) lists the five types with their format from `FORMAT_HINTS`, starts
   through `useStartDrillMutation` and opens `?session=<id>`. — Files: `src/modules/interviews/components/setup/
   DrillSetupForm.tsx` (own form state), `src/modules/interviews/schemas/interviews.schema.ts` (drill form schema),
   `src/app/(app)/interviews/_components/InterviewsContainer.tsx`, `src/modules/interviews/constants.ts` — Verify:
   `npm test -- tests/modules/interviews/components/setup/DrillSetupForm.test.tsx` + gates + `npm run build` — Test:
   after. AC1, AC2.

8a. **Drill result panel.** `DrillResultPanel` (presentational): parts with before/after, the tip, the collapsed
   previous answer, the attempts left, the unmarked message, "Try again" and "Next question" / "Finish drill" with
   their disabled states, and a pending state with `aria-live` while an attempt is checked. Generalize
   `FeedbackFormatBreakdown` to take type, parts, tip and optional previous parts so the panel and the feedback
   accordion share it. — Files: `src/modules/interviews/components/room/DrillResultPanel.tsx`,
   `src/modules/interviews/components/feedback/FeedbackFormatBreakdown.tsx`,
   `src/modules/interviews/components/feedback/FeedbackQuestionAccordion.tsx`, `src/modules/interviews/constants.ts` —
   Verify: `npm test -- tests/modules/interviews/components/room/DrillResultPanel.test.tsx
   tests/modules/interviews/components/feedback` + gates — Test: after. AC7–AC11, AC16, EC17.

8b. **Drill room wiring.** In `ActiveInterview`'s live branch, for a drill: pass `useDrillAnswer` as the turn's port;
   no `live` prop to the lobby (AC3); the format card from the drill type with a toggle from step 4 (the user id
   reaches the container from `requireUser` in `page.tsx`, beside the initials); 8a's panel in the `footer` slot when a
   result exists and the turn is in "your turn", with "Try again" bound to `turn.answer` and "Next question" to
   `drill.next()` then `turn.followNextQuestion()`. — Files: `src/app/(app)/interviews/page.tsx`,
   `src/app/(app)/interviews/_components/InterviewsContainer.tsx`, `src/app/(app)/interviews/_components/
   ActiveInterview.tsx` — Verify: `npm test -- tests/modules/interviews/components/room
   tests/modules/interviews/hooks` + gates + `npm run build` — Test: after. AC3–AC6.

9. **Resume and summary.** `InterviewsContainer` loads the drill read for a drill session; an in-progress drill opens
   the room with the latest result restored (AC13, EC15); a completed drill (or one completed by "Finish drill") shows
   `DrillSummary` with each question's best attempt (AC12, EC16); `not-active` (EC3) shows a message with a link back
   to setup; 404 keeps the not-found card (EC14). — Files: `src/app/(app)/interviews/_components/
   InterviewsContainer.tsx`, `src/app/(app)/interviews/_components/ActiveInterview.tsx`,
   `src/modules/interviews/components/room/DrillSummary.tsx` — Verify:
   `npm test -- tests/modules/interviews/components/room/DrillSummary.test.tsx` + gates + `npm run build` — Test:
   after.

10. **History, dashboard and feedback guards.** History columns, the continue card and the recent list use
    `getCompletedLink` for a completed row's target and `formatInterviewTitle` / `formatInterviewKind` for drill
    labels (changed in `/implement`, from `sessionLinks`; AC14); the dashboard skips the feedback request when the newest completed row
    is a drill (`useFeedbackQuery` gets no id) and shows a summary link (EC18); the feedback page has no interview read
    today (`FeedbackContainer` → `useInterviewFeedback` → `useFeedbackQuery(id)`), so it adds `useInterviewQuery(id)`
    and holds the feedback request (no id) until that read says `practice_style: interview`; a drill replaces the route
    with `?session=<id>` (EC12). — Files:
    `src/modules/interviews/components/history/interview-history-columns.tsx`,
    `src/modules/interviews/components/dashboard/ContinueInterviewCard.tsx`,
    `src/modules/interviews/components/dashboard/RecentInterviewsCard.tsx`,
    `src/app/(app)/_components/DashboardContainer.tsx`,
    `src/app/(app)/interviews/[id]/feedback/_components/FeedbackContainer.tsx`,
    `src/modules/interviews/hooks/use-interview-feedback.ts` — Verify: `npm test --
    tests/modules/interviews/components/dashboard "tests/app/(app)/_components/DashboardContainer.test.tsx"
    "tests/app/(app)/history" "tests/app/(app)/interviews/[id]/feedback/_components/FeedbackContainer.test.tsx"` (the
    last one is new) + gates + `npm run build` — Test: after. AC14, AC15, EC11, EC12, EC18.

11. **Hand runs and learnings.** The maintainer runs a story and a hypothetical drill in Join now (dev server); write
    the steps, what was seen, and the no-eval reason to `docs/features/af4b-drill-page/learnings.md` (in cuewise-be);
    run `graphify update .` in `cuewise-fe` (and in `cuewise-be` for the docs). — Files:
    `cuewise-be/docs/features/af4b-drill-page/learnings.md` — Verify: all gates in `cuewise-fe` pass on the final tree
    — Test: skip (manual check). AC17, AC18.

## Affected Files & Patterns

- `interviews.schema.ts` / `interviews.types.ts`: drill schemas; `SendResult` gains `kept`.
- `interviews.services.ts`, `interviews.keys.ts`, `interviews.queries.ts`: four drill calls, one key, four hooks.
- `use-interview-turn.ts`: `kept` handling and `followNextQuestion`; everything else untouched.
- New: `use-drill-answer.ts`, `use-format-card-preference.ts`, `drill.utils.ts`, `DrillSetupForm.tsx`,
  `DrillResultPanel.tsx`, `DrillSummary.tsx` (each earns its file: own form state, own state and size, or reused by
  the summary and the room).
- `InterviewsContainer.tsx`, `ActiveInterview.tsx`, `page.tsx`: branch on `practice_style`, pass the user id.
- `FeedbackFormatBreakdown.tsx`: props generalized (shared by feedback and drill).
- History, dashboard, feedback containers: link targets from `sessionLinks`.
- Patterns to follow: `useInterviewAnswer` (the answer port shape), `getAnswerErrorResult` (error mapping),
  `useMutationCallbacks` (toasts), `FormatHintCard` (the card), `InterviewConfigForm` (form fields and pending state),
  `InterviewMessageCard` (error cards).
- Risks: the turn hook is shared with the realistic room; its existing tests must stay green (Step 5). The transcript
  of a drill holds only questions (attempts are not messages), so earlier drill questions show without answers in the
  transcript panel; acceptable, noted in learnings.

## Testing Strategy

- Framework & command: Vitest, `npm test -- <path>`; hooks and components use `// @vitest-environment happy-dom`,
  `@testing-library/react`, and `tests/helpers/media.ts` fakes; tests mirror `src/` under `tests/`.
- Gate commands: `npm test`, `npm run lint`, `npx tsc --noEmit`; plus `npm run build` on steps 7–10 and at the end
  (from `cuewise-fe/CLAUDE.md` and the roadmap).
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 2, 7 | first, after | request shape; form |
| AC2 | 7 | after | type options name their format |
| AC3 | 8b | after | lobby without live |
| AC4 | 4, 8b | first, after | |
| AC5 | 4 | first | |
| AC6 | 2, 6, 8a, 8b | first, after | pending aria-live in 8a |
| AC7 | 6, 8a | first, after | |
| AC8 | 6, 8a | first, after | |
| AC9 | 3, 6, 8 | first, after | |
| AC10 | 6, 8 | first, after | |
| AC11 | 6, 8a | first, after | |
| AC12 | 5, 6, 9 | first, after | |
| AC13 | 6, 9 | first, after | |
| AC14 | 3, 10 | first, after | |
| AC15 | 9, 10 | after | |
| AC16 | 3, 6, 8a | first, after | messages from constants |
| AC17 | all | — | gates on the final tree |
| AC18 | 11 | skip | manual, maintainer |
| EC1, EC2, EC6 | 3, 6 | first | refetch on resync |
| EC3 | 3, 9 | first, after | |
| EC4 | 3, 5, 6 | first | unsent kept |
| EC5 | 3, 6 | first | |
| EC7 | 3, 6 | first | |
| EC8, EC9, EC10 | 4 | first | |
| EC11 | 9 | after | branch on `practice_style` |
| EC12 | 10 | after | |
| EC13 | 3, 6 | first | |
| EC14 | 3, 9 | first, after | |
| EC15 | 6, 9 | first, after | |
| EC16 | 3, 9 | first, after | |
| EC17 | 3, 8a | first, after | |
| EC18 | 10 | after | |

- Must verify, not assume: the drill transcript and speech endpoints answer for a drill (backend R5 says read-only
  endpoints are not guarded; checked in code 2026-12-20, confirm in the hand run); marking latency feels acceptable
  with the pending state (AF4a AC14 pending); the migration `d6a2f8b31e75` is applied on the database the dev server
  uses.
- Open questions: none (every EC has an outcome).
- Known baseline failures: none seen; run `npm test` before Step 1 to record the baseline.

## Blockers & Resolutions

- Drill page route left open by the spec -> branch of the room route (Approaches, A); spec ACs reworded.
- Turn hook shared with the realistic room -> two additive changes only, guarded by its existing tests.
- User id for the storage key -> from `requireUser` in `page.tsx`, passed like the initials; no new query.
- Previous answer text -> held in `useDrillAnswer` state; never in storage or the Query cache.

## Trade-offs & Rationale

- Reuse the room over a new drill screen -> one recording and review flow to maintain; the turn hook stays the only
  place that touches devices.
- Result panel in the footer slot over a new room layout -> no change to `InterviewRoom`.
- `localStorage` over zustand persist -> one boolean; no new dependency, no store for server data.
- No automatic resend after a lost reply -> each attempt is a paid model call and counts toward the 3.

## Project Rules Applied

- `cuewise-fe/CLAUDE.md`: service → query → component; `apiClient` only; zod-parsed responses; reducer with injected
  collaborators for the room; components earn their file; copy in `constants.ts`; tests mirror `src/` under `tests/`;
  no tokens or PII in storage; untrusted AI text rendered as text.
- Roadmap rules: frontend code in `cuewise-fe`, docs here; no eval for a slice with no prompt, rubric, model or `ai/`
  change (said in learnings).
- `cuewise-be/CLAUDE.md`: never commit; `graphify update .` after code changes.

## Skills Consulted

| Skill | Contribution |
|-------|-------------|
| lean-ctx / graphify | room flow (`ActiveInterview`, `useInterviewTurn`, `useInterviewAnswer`), schemas, link sites, dashboard feedback fetch, backend guards on transcript and speech |
| ponytail | chose the room-branch design over a separate drill screen; no new dependency; no zustand |
| grilling | not run as questions: the maintainer's standing preference is defaults over confirmation; seams marked default-confirmed for `/review-plan` to check |
| ui-ux-pro-max | deferred to Step 8 during `/implement` (result panel, before/after, setup choice) |
| security-review | surface is browser storage (boolean only, per-user key) and untrusted AI text (rendered as text) |

## Ready to Implement

- All spec requirements mapped to steps; every AC/EC mapped above, none uncovered.
- Every step has a Test tag, exact files and a verification command; gate commands listed.
- Approaches filled; checkpoint every 3 steps.
- Deviation from spec (route) applied to spec.md and listed here.

## Plan Review
Reviewed: 2026-12-20 | Level: low | Plan hash: 7e3562f9 | HEAD: c8f51b2 (cuewise-fe), 6e485c2 (cuewise-be)
Verdict: ready
Checked against code: 18 claims (0 graphify, 14 ctx_search/git grep, 4 read): 16 ok, 2 failed (fixed), 0 unverified
Findings: none open (coverage complete: AC1–AC18, EC1–EC18 mapped; no project rule broken).
Fixed: Step 10 feedback page had no interview read to guard on (`FeedbackContainer` → `useInterviewFeedback` →
`useFeedbackQuery`), now adds `useInterviewQuery` and holds the feedback request, with named tests (one new);
Step 8 split into 8a (panel and shared breakdown) and 8b (room wiring); Step 1 extracts the inline part object
(`interviews.schema.ts:286`) into a named schema; Step 2 key factory is `interviewKeys`, not `interviewsKeys`.
Left open: seams are default-confirmed (maintainer's standing preference), not confirmed one by one.

# Implementation: Drill page (AF4b)

## Status
Ready for review (all 12 plan steps built; pending: the maintainer's hand runs, AC18, and AF4a's marking latency)
Health Check: all present (review level: low)
Plan review: ready (hash differs only by a trailing blank line; no plan-file overlap since review, `cuewise-fe` HEAD `c8f51b2` unchanged)
Checkpoint interval: every 3 steps. Code is in `cuewise-fe`; docs here.

## Completed Steps
- [x] 1. Drill schemas and types
- [x] 2. Service, keys and queries (+ BFF forwarder budgets)
- [x] 3. Drill utils (error mapping, part comparison, summary rows, completed-row link)
- [x] 4. Remembered format-card toggle
- [x] 5. Turn hook: drill sends and the next question
- [x] 6. Drill answer port
- [x] 7. Setup choice
- [x] 8a. Drill result panel
- [x] 8b. Drill room wiring
- [x] 9. Resume and summary
- [x] 10. History, dashboard and feedback guards
- [x] 11. Learnings written; hand runs pending (maintainer)

## Current Step
### Done
- All steps built. `/review-feature` is next.

## Changes Made
- Nothing committed (the user commits by hand). Suggested messages: steps 1-3 `feat(interviews): add the drill schemas, service, queries and error and part helpers`; steps 4-6 `feat(interviews): add the drill answer hook, the remembered card toggle and drill turns in the room hook`; steps 7-8b `feat(interviews): add the drill setup, the result panel and the drill room`; steps 9-11 `feat(interviews): add the drill summary, drill links in history and the dashboard, and the feedback page guard`

## Test Results
Baseline before step 1 (`cuewise-fe`, `npm test`): 70 files, 1192 tests passing.
After step 6: 73 files, 1274 tests passing; `npx tsc --noEmit` clean; `npm run lint` clean.
Final (steps 1-10, 2026-12-20): 78 files, 1314 tests passing; `npx tsc --noEmit` clean; `npm run lint` clean; `npm run build` exit 0 on retry. `graphify update .` run in `cuewise-fe` and `cuewise-be`.
After step 8b: 75 files, 1296 tests passing; `npx tsc --noEmit` clean; `npm run lint` clean; `npm run build` exit 0 (it sometimes printed a Next.js security advisory instead of building; a retry built; see Known Issues).

## Tests Pending
- AC18: two hand-run drills (story, hypothetical) in Join now; AF4a's marking latency (its AC14) from the Langfuse traces. Maintainer.

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 1 | session and history row read `practice_style` and `drill_type`; unknown or missing style refused | spec | AC1, AC14 | pass |
| T2 | 1 | attempt reply: marked, unmarked (null parts and tip), not confirmed kept | spec | AC7, AC8, EC5, EC17 | pass |
| T3 | 1 | drill read: in progress, completed with no checked attempt; start body is role, level, type only | spec | AC1, AC12, AC13, EC16 | pass |
| T4 | 2 | service: start, attempt (trimmed body, marking budget), next (completed allowed), read | spec | AC1, AC6, AC12, AC13 | pass |
| T5 | 2 | queries: start seeds cache, attempt and next refresh drill, conversation and history | spec | AC1, AC6, AC12, AC14 | pass |
| T6 | 2 | forwarder gives drill start 60 s, attempts and next 45 s, read 15 s | code-derived | deviation 1 | pass |
| T7 | 3 | error kinds for each drill code, no response, 422 field, fetch error | spec | EC1-EC4, EC6, EC7, EC13, EC14 | pass |
| T8 | 3 | part comparison with and without a previous attempt; summary rows; completed-row link | spec | AC9, AC12, AC14, EC5, EC16, EC17 | pass |
| T9 | 4 | card shown by default; toggle remembered per user; only a boolean stored; throwing storage, non-boolean value, other tab | spec | AC4, AC5, EC8-EC10 | pass |
| T10 | 5 | a kept attempt returns the turn to your-turn without speech; a failed one keeps the unsent answer | spec | AC9, AC11, EC4 | pass |
| T11 | 5 | a drill speaks a new open question when the conversation shows it; realistic interview and lobby untouched | spec | AC12, EC2 | pass |
| T12 | 6 | attempt result (marked, unmarked, retry with previous parts and text, none left, no next before an attempt), busy label, no browser storage | spec | AC6-AC11, EC5, EC7 | pass |
| T13 | 6 | each failure: 422 field, rate limit and generic keep the answer; attempts-used, not-current, not-active, not-a-drill, not-found and no response reload and drop it; never resends | spec | EC1-EC4, EC6, EC13, EC14 | pass |
| T15 | 7 | setup form: five types with their format parts, request is role, level and type only, format required, busy state | spec | AC1, AC2 | pass |
| T16 | 8a | result panel: parts with state words, tip, attempts left, unmarked text, before/after, collapsed previous answer as plain text, none left, finish label, polite live region; shared breakdown with and without a previous attempt | spec | AC6-AC11, AC16, EC17 | pass |
| T17 | 8b | drill room: lobby without live call, turn follows question changes (interview does not), format card shown/hidden by the remembered choice, panel on your turn with Try again and Next, Finish drill on question 3, buttons held while recording, no panel for an interview | spec | AC3-AC6, AC9, AC12 | pass |
| T18 | 9 | summary: each question with attempts and best checked attempt, none-checked note, new practice button; container: in-progress drill opens the room without a drill read, completed drill shows the summary, abandoned drill says it ended, interview unchanged | spec | AC12, AC15, EC3, EC11, EC16 | pass |
| T19 | 10 | drill title and kind labels; completed drill row opens its summary in History and the recent list; dashboard asks for no feedback of a drill and links its summary; feedback page reads the interview first and replaces the route for a drill, holds the request, shows not-found on 404 | spec | AC14, AC15, EC11, EC12, EC18 | pass |
| T14 | 6 | resume from the stored drill (latest attempt, comparison from the one before, no previous text); newer reply wins; next moved, completed, refused, unavailable | spec | AC12, AC13, EC7, EC15 | pass |

## Open Questions
- none

## Baseline Failures
- none

## Known Issues
- `npm run build` sometimes stops with a Next.js "known security vulnerability" notice and asks to retry and to offer `next upgrade`; the retry builds. Not part of this slice; the maintainer decides about the Next.js upgrade.
- A drill's transcript panel shows earlier questions without answers (attempts are not transcript messages).

## Deviations from Plan
- 1. Found in step 2: the BFF forwarder (`src/app/api/[...path]/route.ts`) cuts every call without a listed budget at 15 s, which would end a marking that is still succeeding. -> plan.md step 2 now names the forwarder and its budgets (start 60 s, attempts and next 45 s) -> approved by: small additive change inside the step's intent; flagged here for review.
- 2. Step 3: the completed-row link helper is `getCompletedLink` in `drill.utils.ts` (plan said `sessionLinks` in `history.utils.ts`). Only a completed row needs a new target: `?session=<id>` already opens a drill (in progress or completed) once step 9 branches the room route. -> plan.md step 3 and 10 updated -> approved by: same reasoning.
- 3. Step 5: the plan's `followNextQuestion()` action became an option `followQuestionChanges` on `useInterviewTurn`. The turn speaks any new open question while the candidate is in the room. This is state-driven, so it has no race with the "next" reply and also covers another tab moving the drill on (EC2). Realistic interviews leave it off, so their behaviour is unchanged. -> plan.md step 5 updated -> approved by: same reasoning, flagged here for review.
- 4. Step 6: on a failed attempt where the attempt may or may not be saved (no reply) or the drill moved (attempts used, question moved, drill not active, not a drill, not found) the hook returns `kept` (drops the unsent text, toasts, reloads the drill) instead of keeping the text, so a second send cannot silently count twice. Rate limit and generic failures keep the text. -> same as EC1-EC6 outcomes -> approved by: spec EC6 ("does not resend on its own").
- 6. Steps 9-10: `DrillSummary` shows `DRILL_SUMMARY_COPY`; History, the recent list and the continue card name a drill by its format (`formatInterviewTitle`, new `formatInterviewKind`), as the plan said under step 10. The dashboard's feedback card got a drill body (`DASHBOARD_COPY.feedback.drill`) instead of hiding, so EC18 keeps one card. -> plan.md step 10 text updated (`getCompletedLink`) -> flagged for review.
- 5. Step 8b: `ActiveInterview` takes its answer port as a prop. `LiveInterviewWithAnswers` (interview) and `LiveDrill` (drill) are thin wrappers that build the port and the drill extras, so hooks stay unconditional and the realistic room is untouched. The drill's format toggle sits in the room footer above the result panel (the plan did not place it). Plan said `drill.next()` then `turn.followNextQuestion()`; the turn follows the question change by itself (deviation 3). -> flagged for review.

## Debug Log
One entry per `/debug` invocation (written by debug).

## Review
Written by `/review-feature`. Re-runs append new IDs and keep existing statuses.

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | nit | manual (rules, plan) | `cuewise-fe/src/modules/interviews/hooks/use-drill-answer.ts:83` | The plan says the previous answer's text is "cleared on next", but `next()` does not clear `latest` or `answers` after a `moved` result. The text of earlier questions stays in this hook's React state (memory only, never stored) until the page closes. The test title "moves on, clearing the result and the previous answer" only asserts the result is null, so it overstates what it proves. | fixed |
| R2 | nit | manual (UX) | `cuewise-fe/src/modules/interviews/components/dashboard/FeedbackSnapshotCard.tsx:~104` | For a drill the card keeps the title "Latest feedback" over a body that says the practice has no score. Accurate but slightly confusing; a drill-specific title ("Latest practice") would read better. | fixed |
| R3 | nit | manual (project rules) | `cuewise-fe/src/app/(app)/interviews/_components/InterviewsContainer.tsx` (drill error card, mode group) | A few strings are inline ("We couldn't load this practice", "What to practise", "Check your connection and try again."), while the project rule puts copy in `constants.ts`. The container already has the same pattern for the interview error card, so it is consistent with the file, not with the rule. | fixed |
| R4 | nit | manual (security) | `cuewise-fe/src/modules/interviews/hooks/use-format-card-preference.ts:35` | The user's id (a UUID, not a secret) is part of the `localStorage` key name. The spec asks for a per-user value, so this is as designed; noted because the rules say no personal data in storage. The value is one boolean. | won't fix |

Fixes (2026-12-20): R1 `next()` now clears the result and attempt text (test asserts it); R2 the dashboard card says "Latest practice" for a drill; R3 the container's copy moved to `DRILL_PAGE_COPY`. After the fixes: 78 files, 1314 tests, `tsc` and lint clean, `npm run build` exit 0 on retry.

Coverage note (not a finding): the `code-review` pass (level `low`) read only the first ~730 lines of the ~64 KB diff and found no bug there. The rest (hooks, queries, `drill.utils`, the new components, the container and room wiring) was read by hand against the spec's ECs, not by a second reviewer. No blocker or should-fix was found in that reading.

### Check results (level: low, 2026-12-20)
| Check | Result |
|-------|--------|
| `npm run lint` (`cuewise-fe`) | pass |
| `npx tsc --noEmit` | pass |
| `npm test` (full suite) | not re-run: the final diff already has a green full-suite run (78 files, 1314 tests) recorded above |
| `npm run build` | not re-run at low level; exit 0 on the final tree (needs a retry when Next.js prints its advisory) |
| Static security scan, dependency audit, migration round-trip | not run: low level (no backend or migration change) |
| `code-review` (low) | partial: first ~730 lines of the diff only; no bug found there |
| `security-review` | not run as a skill; manual grep of changed `src/` files for storage, `innerHTML`, `eval`, `console`: only the two `localStorage` calls of the format-card hook, boolean only |
| `llm-security` | not run: no prompt or LLM-call code changed |
| `simplify` | not run: low level |
| Project rules and traceability | done by hand: every AC and EC has a passing test or a pending note (AC18 hand runs and AF4a's AC14 latency stay with the maintainer) |


## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|

## Links
- Spec: docs/features/af4b-drill-page/spec.md
- Plan: docs/features/af4b-drill-page/plan.md

---

## Validation Checklist (before PR)
- [x] All plan.md steps complete
- [x] Full test suite + build green (not just per-step tests) (build needs a retry when Next.js prints its advisory)
- [x] Gate commands green on every step
- [x] Every `/debug` invocation logged in Debug Log; no step left `blocked` (none needed)
- [x] Every spec.md acceptance criterion met by actual code and covered by a passing spec test (AC18 is the maintainer's hand run; AC14 latency is AF4a's)
- [x] Open Questions resolved or explicitly surfaced to the user
- [x] No skipped, deleted, or loosened tests; baseline failures listed separately (the existing breakdown and ActiveInterview tests were updated for the new props and mocks only)
- [x] task.md fully updated
- [x] learnings.md written; pending measurements marked and matching Tests Pending
- [x] Commits documented (suggested messages above; the maintainer commits)
- [x] No open blockers
- [x] Code follows project rules
- [x] No unresolved plan deviations (six logged, flagged for review)

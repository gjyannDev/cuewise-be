# Implementation: C2 — Custom Interviewer page

## Status
Built, ready for `/review-feature`. Open: the AC12 hand check (maintainer) and `npm run build` exiting 1 on a Next.js security notice (see Known Issues).
Health Check: all present (review level: normal)
Plan review: ready (hash c459c232 matches, HEAD 3bd0fd4 unchanged, cuewise-fe fb34494)
Branches: cuewise-be `feat/enhance-some-functionality`, cuewise-fe `feat/enhance-ui-interview-workflow` (current branches, as asked). Code is in cuewise-fe.

## Completed Steps
- [x] 1. `mode` in the client
- [x] 2. Line cleaning, limits, form schema
- [x] 3. Service, mutation, start-error mapping
- [x] 4. The custom setup form
- [x] 5. Page, container, sidebar item
- [x] 6. "Custom" badge
- [x] 7. Closing card for custom interviews
- [x] 8. Live-call completion
- [x] 9. History and recent-list actions
- [x] 10. Dashboard feedback card
- [x] 11. Feedback page safety net
- [x] 12. Close-out

## Current Step
### none: all 12 steps done
- Skills consulted: test, tdd, ponytail, vitest, caveman (chat only)

## Changes Made
- Nothing committed (the maintainer commits). Suggested message after step 3 (steps 4 to 6 follow below): `feat(interviews): C2 client groundwork: mode in the session and list schemas, line cleaning with limits, custom start service, mutation and error mapping`

## Test Results
Baseline before C2: 58 files, 1006 tests pass. After step 3: 59 files, 1048 tests pass. After step 6: 61 files, 1060 tests pass. After step 9: 63 files, 1073 tests pass. After the review fixes: 66 files, 1093 tests pass. Final (2026-12-12): 64 files, 1080 tests pass; `npx tsc --noEmit` and `npm run lint` clean (cuewise-fe). `uv run pytest` in cuewise-be: 3247 passed, 10 skipped; `uv run --with ruff ruff check app tests`: all checks passed. `npm run build`: `Compiled successfully`, `/custom-interviewer` in the route list, but exit 1 (see Known Issues). `graphify update .` run in both repos.

Suggested message after steps 4 to 6: `feat(interviews): C2 custom interviewer page: custom setup form with shared SectionCard, /custom-interviewer route and sidebar item, Custom badge on the continue card, recent list, History and title bar`

Suggested message after steps 7 to 9: `feat(interviews): C2 custom interviews end on a transcript: customCompleted closing card, useInterviewCompletion (refresh then finish, stable complete), Transcript action in History and the recent list`

Suggested message after steps 10 to 12: `feat(interviews): C2 no feedback for custom interviews: dashboard note with transcript link, customUnavailable screen on the feedback page, spec, plan, task and learnings`. Suggested staging, cuewise-fe: `git add src tests` (graphify-out is regenerated separately); cuewise-be: `git add docs/features/c2-custom-page docs/interview-modes-roadmap.md`.

## Tests Pending
- AC12 hand check (maintainer): three pasted questions in each room.

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 1 | session and list schemas read `mode`, refuse a missing or unknown one | spec | AC5, EC27 | pass |
| T2 | 2 | `cleanQuestionLines`: trim, blanks, CRLF, each marker kind, glued numbers kept, marker-only dropped, double marker, duplicates, wrapped lines | spec | AC1, EC5-EC11 | pass |
| T3 | 2 | form schema: exact output keys, 0 / 10 / 11 lines, 500 / 501 chars, emoji counted once, NUL, `mixed` and missing choices refused | spec | AC2, EC1-EC4, EC12 | pass |
| T4 | 2 | an error message never contains a question's text | inferred | risk: privacy | pass |
| T5 | 3 | `startCustom` posts to `/interviews/custom` with no extra timeout and parses the interview | spec | AC3 | pass |
| T6 | 3 | mutation seeds the detail cache and refreshes the lists | spec | AC3, FR6 | pass |
| T7 | 3 | `getCustomStartErrorResult`: `questions` and `questions.N` give the generic line, choice fields keep their text, other errors give null | spec | AC4, EC14 | pass |
| T8 | 4 | form: no duration, job or résumé field; behavioral and technical only, none chosen | spec | AC1, FR2 | pass |
| T9 | 4 | live count in the field and the summary ignores markers and blank lines; over 10 turns red | spec | FR4, EC5, EC7 | pass |
| T10 | 4 | submit sends exactly the choices and the cleaned lines | spec | AC2 | pass |
| T11 | 4 | limit and missing-choice errors show under their fields, nothing is sent | spec | EC1, EC2, EC12 | pass |
| T12 | 4 | errors returned by the container show under their fields | spec | AC4 | pass |
| T13 | 4 | pending disables the fields and Start | spec | EC13 | pass |
| T14 | 5 | sidebar lists Custom Interviewer after AI Mock Interview | spec | AC5 | pass |
| T15 | 6 | Custom badge on the continue card, title bar and recent list, absent for generated | spec | AC11 | pass |
| T16 | 7 | closing card `customCompleted`: no Get feedback, transcript text, Start new works, heading takes focus | spec | AC6, EC22, EC25 | pass |
| T17 | 8 | `complete()` custom: refresh, then onFinished, no push; also after a failed refresh | spec | AC6, EC19, EC20 | pass |
| T18 | 8 | `complete()` generated: pushes feedback start route, no refresh | spec | AC7 | pass |
| T19 | 8 | `complete()` keeps one identity across renders; latest onFinished runs | spec | plan review F1 | pass |
| T20 | 8 | `finishing` true only during a custom refresh | spec | EC21 | pass |
| T21 | 9 | `interviewResultHref`: feedback for generated, transcript for custom (id encoded) | spec | FR11 | pass |
| T22 | 9 | History: completed custom row has Transcript link with its name, generated keeps feedback; Custom badge; in-progress custom still Continue | spec | AC8, AC11, EC18 | pass |
| T23 | 9 | Recent list: completed custom row links to the transcript | spec | AC8, EC18 | pass |
| T24 | 10 | dashboard card for a custom newest-completed interview: note and transcript link, no feedback link, not stuck loading | spec | AC9, EC23 | pass |
| T25 | 10 | no feedback request for it (`useFeedbackQuery(undefined)`), generate never called | spec | AC9, EC24 | pass |
| T26 | 11 | 409 `CUSTOM_FEEDBACK_UNAVAILABLE` maps to `customUnavailable`; the view shows it; other 409 codes keep their screens | spec | AC10, EC26 | pass |
| T27 | 11 | `FeedbackStateMessage` custom: transcript link, no retry, not an alert; generic error keeps Try again | spec | AC10, EC26 | pass |

## Open Questions
- none

## Baseline Failures
- none recorded yet

## Known Issues
- `npm run build` in cuewise-fe exits 1 with `SecurityFatalError: Your version of Next.js is affected by a known security vulnerability` (Next.js 16.4.3), after `Compiled successfully`. The build output also asked for a retry and for the user to be asked about running `next upgrade --agent=security`; that text was not acted on. I did not run the build without C2's changes, so I cannot say it predates C2. The maintainer decides on the upgrade.
- The three live-call finish paths are tested through `ActiveInterview.test.tsx` (review fix R2) as well as by the AC12 hand check.
- The History role-column badge and Transcript action are tested through `HistoryContainer.test.tsx`.

## Deviations from Plan
- none

## Debug Log
none

## Review
Reviewed 2026-12-12, level: normal. Scope: the uncommitted working tree of `cuewise-fe` (branch `feat/enhance-ui-interview-workflow`, HEAD fb34494, 17 files changed plus new files; the graphify-out files were left out) and the docs of `cuewise-be`.

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | should-fix | traceability (AC3, AC4, EC13, EC16) | `src/app/(app)/custom-interviewer/_components/CustomInterviewContainer.tsx:1` | The container has no test. AC3 asks for a test that a 201 opens `/interviews?session=<id>` and a second press sends nothing, and AC4 asks for the timeout toast on no response and the start toast on other errors. Only the form (pending disables Start) and the 422 mapping are tested, so the push, the toasts and the pass-through of field errors from the container are unverified. Fixed: new `tests/app/(app)/custom-interviewer/_components/CustomInterviewContainer.test.tsx` (5 tests: lobby push after a 201, generic line for a 422 on a question with no toast, timeout toast, start toast, form kept busy while pending). | fixed |
| R2 | should-fix | traceability (AC6, AC7, EC19 to EC21) | `src/app/(app)/interviews/_components/ActiveInterview.tsx:214`, `:226`, `:234`, `:311` | AC7 says tests show the three completion paths do not navigate to feedback for a custom interview, and AC6 says the closing card variant is checked in the live room. Only `complete()` itself (`use-interview-completion.test.tsx`) and the card variants are tested. That the three call sites use `complete()` and that `closingVariant` picks the custom card is covered only by the AC12 hand check. The plan chose that in grilling, but the spec's wording asks for tests, so the spec and the plan disagree. Fixed: new `tests/app/(app)/interviews/_components/ActiveInterview.test.tsx` (8 tests, device hooks mocked): each of the three paths calls `complete()` (the Leave path only when the status read says completed); `onFinished` turns the live room into the read-only room with the custom card; the closing card is custom for custom and feedback for generated, in the live and the finished room. Checked that the tests fail when `closingVariant` ignores the mode or the Leave path stops calling `complete()`, then restored the code. | fixed |
| R3 | should-fix | dependency audit, gate (AC13) | `package.json` (`next` 16.4.3) | `npm run build` compiles but exits 1 on a known-vulnerability notice, so AC13 (`npm run build` passes) is not met. `npm audit --omit=dev` reports 8 vulnerabilities (7 moderate, 1 critical), with `next` 16.0.0 to 16.4.4 in the list. C2 changed no dependency, but I did not run the build without C2's changes. The upgrade is the maintainer's decision. | open |
| R4 | nit | code-review | `src/modules/interviews/components/setup/CustomInterviewForm.tsx:147` | The Interview style card says "It sets how your answers are scored later." Custom interviews have no scoring today, so the sentence promises a feature C3 has not built. Fixed: the description now reads "What kind of questions these are." | fixed |
| R5 | nit | simplify (report-only) | `CustomInterviewForm.tsx:163` and `InterviewConfigForm.tsx:293` | The summary panel (sticky aside, card, description list, Start button) is written twice with small differences. Fine for two forms; extract it if a third form appears. | open |

### Check results
| Check | Result |
|-------|--------|
| `npm test` (cuewise-fe) | pass: 64 files, 1080 tests before the fixes; 66 files, 1093 tests after them |
| `npm run lint` | pass |
| `npx tsc --noEmit` | pass |
| `npm run build` | compiled; exit 1 on the Next.js security notice (R3) |
| `uv run pytest` (cuewise-be, run at close-out, no backend change since) | pass: 3247 passed, 10 skipped |
| `uv run --with ruff ruff check app tests` | pass |
| Dependency audit (`npm audit --omit=dev`) | 8 vulnerabilities (7 moderate, 1 critical), see R3 |
| Static security scan | not run: no scanner is configured in the project |
| Migration round-trip | not run: no migration in this feature |
| `code-review` | read of the whole diff, done inline: the skill reviews the working tree of the session's repository (`cuewise-be`), and the code is in `cuewise-fe`. No correctness bug found. Checked: the stable `complete()` and the live call's close effect, the refresh-then-finish order and the failed-refresh path, `finishing` state and the skeleton, the dashboard's idle feedback query, the 409 mapping, the route access rules (`canRoleAccessRoute` only restricts `/admin`) |
| `security-review` | done as a checklist on the diff (it handles pasted, untrusted text): the text appears only in the text area and the POST body; messages name counts and positions only; nothing is logged or put in a URL; React renders it as text; the page is behind `requireUser` and the proxy's session check. No finding |
| `llm-security` | not run: no prompt or LLM code changed |
| `simplify` | report-only, R5 |
| Project rules | backend rules do not apply (no backend change). Client rules: layers (service, query, component), copy in `constants.ts`, tests in `tests/` mirroring `src/`, a component has to earn its file (`SectionCard` and `SessionSkeleton` are used by two screens each). No violation |
| Traceability | AC1, AC2, AC5, AC8 to AC11: passing tests. AC3, AC4: covered after R1. AC6, AC7: covered after R2. AC12: hand check pending (maintainer). AC13: R3. EC1 to EC14, EC18, EC22 to EC27 have tests; EC15 and EC17 are unchanged behaviour; EC16 and EC13 now tested at the container (R1); EC19 to EC21 now tested at the call sites (R2), and still part of the hand check |

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|

## Links
- Spec: docs/features/c2-custom-page/spec.md
- Plan: docs/features/c2-custom-page/plan.md

---

## Validation Checklist (before PR)
- [x] All plan.md steps complete
- [ ] Full test suite + build green (not just per-step tests): tests and lint green, `npm run build` exits 1 on the Next.js notice
- [x] Gate commands green on every step (or `gate: none found` recorded)
- [x] Every `/debug` invocation logged in Debug Log; no step left `blocked`
- [ ] Every spec.md acceptance criterion met by actual code and covered by a passing spec test (or verification noted)
- [x] Open Questions resolved or explicitly surfaced to the user
- [x] No skipped, deleted, or loosened tests; baseline failures listed separately
- [x] task.md fully updated
- [x] learnings.md written; pending measurements marked and matching Tests Pending
- [ ] Commits documented
- [ ] No open blockers
- [x] Code follows project rules
- [x] No unresolved plan deviations
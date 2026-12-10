# Implementation: U8c3 — Fallback to the old voice flow

## Status
Ready for PR (steps 1-5 done; step 6 = maintainer's hand check AC6 pending, docs written)
Health Check: all present
Plan review: ready (reviewed at hash 89991b15, HEAD a9f7386). Plan hash now differs (42c9a509): only a blank line before the review section; no plan file changed in `git diff a9f7386..HEAD`. Continued.
Code in `cuewise-fe` (branch `feat/live-call-interview-workflow-ui`), docs here.

## Completed Steps
- [x] 1. The offer on the ended screen (`LiveCallScreen`, constants), test first: 4 tests (6 cases)
- [x] 2. Pin the triggers in the reducer: no new tests; every sequence already covered in `live.utils.test.ts` (:245, :502, :332, :488, :177)
- [x] 3. `useRefreshInterview` (`interviews.queries.ts:102`), test first: 3 tests, mutant-checked (`throwOnError` removed -> the reject test fails)
- [x] 4. `useVoiceFallback` (`hooks/use-voice-fallback.ts`), test first: 6 tests incl. a guard with the real refresh and observed messages
- [x] 5. Wiring in `LiveCall.tsx` and `ActiveInterview.tsx` (test skip, as planned)
- [ ] 6. Hand check AC6 (maintainer); docs (task, learnings) written

## Current Step
none (waiting for the maintainer's hand check)

**Blocker (if any):** none

## Changes Made
Not committed (the maintainer commits). Suggested drafts, split per repo:
- cuewise-fe: `git add src/modules/interviews/constants.ts src/modules/interviews/components/live/LiveCallScreen.tsx src/modules/interviews/queries/interviews.queries.ts src/modules/interviews/hooks/use-voice-fallback.ts "src/app/(app)/interviews/_components/LiveCall.tsx" "src/app/(app)/interviews/_components/ActiveInterview.tsx" tests/modules/interviews/components/live/LiveCallScreen.test.tsx tests/modules/interviews/queries tests/modules/interviews/hooks/use-voice-fallback.test.tsx` then `git commit -m "feat(interviews): U8c3 offer Continue with voice answers when the interviewer didn't join, refresh the interview and its messages, then open the old room on the open question"`
- cuewise-be docs: `git add docs/features/u8c3-fallback docs/ai-engineering-upgrade-path.md graphify-out` then `git commit -m "docs(u8c3): spec, plan, task, learnings, roadmap hardening; update the graphify graph"`

## Test Results
- `cuewise-fe` `npm test`: 55 files, 988 passed (baseline 973, +15 new); `npm run lint`: clean; `npx tsc --noEmit`: clean; `npm run build`: passes (2026-12-11)
- backend `uv run pytest -q`: 3187 passed, 1 failed, 10 skipped. The failure, `tests/modules/profile/utils/test_profile_read_resume.py::test_a_valid_docx_gives_its_paragraphs_then_its_table`, passes alone (42 passed) and no backend code changed: order-dependent flake, not ours
- `graphify update .` (cuewise-be): done

## Tests Pending
- AC6 hand check (maintainer): start live, answer one question, stop the worker (or start without it), wait for "The interviewer didn't join.", press "Continue with voice answers": the old room speaks the open question, finish, feedback opens; the worker log shows no turn from a late agent (EC12). Also watch that the old room's audio plays after the click-to-open delay.

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 1 | no-agent shows Retry, fallback, Leave in order; click calls `onFallback` | spec | AC1, EC1, EC2 | pass |
| T2 | 1 | dropped / mic-lost / other-tab never offer it | spec | AC1, EC5 | pass |
| T3 | 1 | busy: disabled and `aria-busy` | spec | EC11 | pass |
| T4 | 1 | no `onFallback`: no button | inferred | FR1 | pass |
| T5 | 2 | trigger sequences (existing tests) | spec | AC2, AC3, EC1-EC4, EC6 | pass (existing) |
| T6 | 3 | refetches interview and messages, resolves after the new messages | spec | AC4, EC7 | pass |
| T7 | 3 | completed interview -> `"completed"` | spec | AC5, EC9 | pass |
| T8 | 3 | failed refetch rejects | spec | AC5, EC10 | pass |
| T9 | 4 | joins once, after refresh, with the latest render's join | spec | AC4, FR3 | pass |
| T10 | 4 | completed -> `onCompleted`, no join | spec | AC5, EC9 | pass |
| T11 | 4 | rejected -> `onFailed`, no join, not busy | spec | AC5, EC10 | pass |
| T12 | 4 | double start -> one refresh, one join | spec | AC5, EC11 | pass |
| T13 | 4 | start again after a failure | inferred | risk: stuck busy | pass |
| T14 | 4 | with the real refresh, join sees the refreshed messages | spec | AC4, EC7 | pass |

## Open Questions
- none

## Baseline Failures
- `test_profile_read_resume.py::test_a_valid_docx_gives_its_paragraphs_then_its_table`: fails in the full backend run, passes alone (order-dependent, not touched by U8c3)

## Known Issues
- The fallback appears about 15 s after an outage (the client waits for a replacement agent): accepted, see Out of Scope in the spec.

## Deviations from Plan
- Step 4 detail: the plan had the join in an effect "after the render that carries the refreshed messages". An effect-with-state version tripped the lint rule `react-hooks/set-state-in-effect`; the hook uses a `status` state and a once-guard ref instead. Behaviour is the same, no plan change needed. A one-tick wait I considered (observers are notified on a timer) turned out unnecessary: `useQuery` reads the cache at render time (shown by a mutant run).

## Debug Log
- none

## Review
Level: low (the maintainer's saved default). Diff reviewed: `cuewise-fe` working tree (6 modified, 3 new paths) against `main`.

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | nit | code-review (inline) | src/modules/interviews/queries/interviews.queries.ts:105 | `useRefreshInterview` returns `"in-progress"` for any status other than `completed`, including `abandoned` (`SESSION_STATUSES` has it). An abandoned interview would open the old room, where `getInterviewStep` says `ended` and no question can be answered (409). `useReadInterviewStatus` collapses the same way, and the spec has no edge case for it (expected: unknown). Rare: abandoned comes from idle cleanup, not from an outage. Fix, if wanted: return a third value for non-`in_progress` and send it to the lobby with a message. | won't fix (maintainer, 2026-12-11: rare, no spec edge case; revisit if it shows up) |
| R2 | nit | traceability | docs/features/u8c3-fallback/spec.md AC6, EC12 | The hand check (AC6) and the late-agent worker-log check (EC12) have no test; they are the maintainer's live run. Recorded in Tests Pending. | open |

Traceability: AC1 (`LiveCallScreen.test.tsx`), AC2 and AC3 (existing `live.utils.test.ts` :245, :502, :332, :488, :177 and the lobby message test `InterviewLobby.test.tsx:118`), AC4 and AC5 (`interviews.queries.test.tsx`, `use-voice-fallback.test.tsx`), AC7 (gates) are covered. AC6 pending.
Project rules: LiveKit imports stay in `LiveCall.tsx`; copy is in `constants.ts`; the screen takes plain props; no jest-dom, no browser storage, no backend change; the fallback hook calls no repository or vendor. No violation.
Checked and fine: a failed background refetch keeps the interview on screen (`InterviewsContainer.tsx:144`), so the lobby message shows instead of the "couldn't load" card; a 404 on refetch unmounts the page and the hook's state updates are harmless.

Check results:
- `npm run lint` (cuewise-fe) -> pass
- `npx tsc --noEmit` (cuewise-fe) -> pass
- `npm test` -> not re-run: low level; task.md records 988 passed on the final diff and no code changed since
- `npm run build` -> pass (recorded in Test Results, not re-run)
- security-review -> not run: low level, diff touches no auth, permission, user-data or secret code
- llm-security -> not run: no LLM or prompt code changed
- simplify -> not run: low level
- `code-review` skill -> not run as a separate pass: its target is the current repo's diff (cuewise-be, docs only); reviewed inline instead


## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| 1-4 | tdd / test | red -> green at the confirmed seams |
| all | ponytail | smallest code; no reducer change, no container test |
| all | lean-ctx, graphify | reads, edits, `graphify update .` |

## Links
- Spec: docs/features/u8c3-fallback/spec.md
- Plan: docs/features/u8c3-fallback/plan.md
- Learnings: docs/features/u8c3-fallback/learnings.md

---

## Validation Checklist (before PR)
- [x] All plan.md steps complete (step 6 = maintainer's hand check, pending)
- [x] Full test suite + build green (FE yes; backend 1 unrelated order-dependent flake, passes alone)
- [x] Gate commands green on every step
- [x] Every `/debug` invocation logged in Debug Log; no step left `blocked`
- [ ] Every spec.md acceptance criterion met by actual code and covered by a passing spec test (AC1-AC5, AC7 yes; AC6 hand check pending)
- [x] Open Questions resolved or explicitly surfaced to the user
- [x] No skipped, deleted, or loosened tests; baseline failures listed separately
- [x] task.md fully updated
- [x] learnings.md written; pending measurements marked and matching Tests Pending
- [x] Commits documented
- [x] No open blockers
- [x] Code follows project rules
- [x] No unresolved plan deviations

# Implementation: U8c2 — Barge-in

## Status
Ready for PR (steps 1-4 done; `/review-feature normal` ran, fixes R4-R6 applied)
Health Check: all present (level: normal)
Plan review: stale (plan hash now 0b5bb468, reviewed c6d386a5; review verdict "ready", fix to 1c applied after). Continued.

## Completed Steps
- [x] 1. Count question lines in the call (backend, test first): `question` flag on `_speak`, two counters, `counts()`; the two exact-dict asserts updated, not loosened
- [x] 2. Show the share in the live summary (backend, test first): two defaulted `TurnTakingCounts` fields, `_counts`, `render`
- [x] 3. The headphones line in the lobby (`cuewise-fe`, on its current branch `feat/live-call-interview-workflow-ui`, test after)
- [x] 4. Wrap up: full gates on both repos, `graphify update .`, learnings

## Current Step
none (all steps done)

**Blocker (if any):** none

## Changes Made
Not committed (the maintainer commits). Suggested drafts, split per repo:
- cuewise-be feat: `git add app/modules/interviews/agent/interviews_agent_call.py app/modules/interviews/agent/interviews_agent_main.py app/modules/interviews/tooling/reports/interviews_live_summary.py tests/modules/interviews/agent/test_agent_call.py tests/modules/interviews/agent/test_agent_livekit.py tests/modules/interviews/tooling/reports/test_live_summary.py` then `git commit -m "feat(interviews): U8c2 count question lines spoken and cut short by the candidate per call (questions_spoken, questions_interrupted in live_call_usage), live summary prints the interrupted share"`
- cuewise-be docs: `git add docs/features/u8c2-barge-in docs/ai-engineering-upgrade-path.md graphify-out` then `git commit -m "docs(u8c2): spec, plan, task, learnings, roadmap hardening; update the graphify graph"`
- cuewise-fe: `git add src/modules/interviews/constants.ts src/modules/interviews/components/room/InterviewLobby.tsx tests/modules/interviews/components/room/InterviewLobby.test.tsx` then `git commit -m "feat(interviews): U8c2 headphones-required line next to Join live in the lobby, linked with aria-describedby"`

## Test Results
- backend `uv run pytest`: 3186 passed, 10 skipped (2026-12-10); agent tests alone 98 passed; live summary tests 18 passed
- backend `uv run --with ruff ruff check app tests`: all checks passed. `ruff check .`: 47 errors, all in applied `alembic/` files (baseline, not touched)
- client `npm test`: 53 files, 973 tests passed; `npm run lint`: clean; `npx tsc --noEmit`: clean
- `graphify update .`: done (9900 nodes, 27275 edges)

## Tests Pending
- Live headphones check and EC6 on a real leave: deferred (maintainer's live run, not in U8c2).

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 1 | question played to the end: spoken 1, interrupted 0, counts are ints | spec | AC1, AC4 | pass |
| T2 | 1 | question reported interrupted: 1/1, discarded speech still counted | spec | AC1, EC1, EC2 | pass |
| T3 | 1 | repeat over a playing question: line interrupted once, repeat adds a spoken line, repeat_restarts 1 | spec | AC2, EC3 | pass |
| T4 | 1 | repeat over a line LiveKit already stopped: counted once (fake's `interrupted` cleared) | spec | AC2, EC3 | pass |
| T5 | 1 | second repeat over the lead-in: lead-in counted nowhere, newer question once | spec | AC2, EC4 | pass |
| T6 | 1 | reaction plus question cut short: one interrupted line | spec | EC5 | pass |
| T7 | 1 | opening, acknowledgement, closing cut short: neither count moves | spec | AC3, EC8 | pass |
| T8 | 1 | lead-in cut short: not a question | spec | AC3 | pass |
| T9 | 1 | leave while a question plays, line ends interrupted: spoken, not interrupted | spec | AC3, EC6 | pass |
| T10 | 1 | `say` raises on a question: nothing counted, outage runs | spec | AC3, EC7 | pass |
| T11 | 2 | question counts summed over calls | spec | AC5 | pass |
| T12 | 2 | render prints "interrupted questions 3 of 10 (30%)" and the overlap note | spec | AC5 | pass |
| T13 | 2 | old usage lines add 0, render prints n/a | spec | AC5, EC10 | pass |
| T14 | 3 | headphones line shown with `live`, button `aria-describedby` equals its id | spec | AC6 | pass |
| T15 | 3 | no headphones line without `live` | spec | EC11 | pass |

EC9 settled from the SDK source (no unit test, per plan).

## Open Questions
- none

## Baseline Failures
- one flaky docx test in the full suite; passes alone (handoff, U8c1). It did not fail in this run.
- `ruff check .` flags 47 style errors in applied alembic migrations (not edited, per project rules).

## Known Issues
- EC6 race (leave vs interrupt) accepted as a rare over-count; no live run in U8c2.

## Deviations from Plan
- none

## Debug Log
none

## Review
Written by `/review-feature` (level: normal, 2026-12-10). Scope: the uncommitted U8c2 changes against `HEAD` in `cuewise-be` and `cuewise-fe` (the branch diff against `main` also holds earlier slices and was not reviewed).

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | nit | code-review | app/modules/interviews/agent/interviews_agent_call.py:394 | A question line that the agent itself stopped to start a repeat counts as an interrupted question. A call with several repeat requests and no real barge-in raises the interrupted share, so the share mixes barge-in with repeat requests. This is the specified behaviour (spec FR2, D1, EC3), and the summary line already says a repeated line is also in repeat restarts, so the proposed change is a decision for the maintainer, not a defect. | won't fix (by design, spec FR2/D1/EC3; not selected) |
| R2 | nit | code-review | app/modules/interviews/agent/interviews_agent_call.py:353 | A reaction plus question line is one line, so a candidate who talks over only the reaction counts as an interrupted question. Specified (spec EC5: counted whole, not split). | won't fix (by design, spec EC5; not selected) |
| R3 | nit | code-review | app/modules/interviews/agent/interviews_agent_call.py:395 | The count happens after `say` returns: a cancelled or failed line counts nothing (EC7), and a leave that lands just after a real barge-in hides it because the state is read after the await (EC6). Both are specified and recorded as the accepted EC6 risk in learnings; taking the state before the await would not fix the race, which runs the other way. | won't fix (accepted risk, spec EC6/EC7; not selected) |
| R4 | nit | traceability | app/modules/interviews/agent/interviews_agent_main.py:121 | AC4 asks for a test on `counts()` and on the usage line's fields. `counts()` is tested, but the `live_call_usage` line itself is not: `log_usage` is a closure inside the entrypoint and spreads `**call.counts()` (checked by reading, line 128). No test would fail if the spread were removed. | fixed: the fields moved to `call_usage_log_fields` (`interviews_agent_main.py:63`), tested by `test_the_call_usage_line_carries_the_calls_counts_and_the_turn_detector_failures` (`test_agent_livekit.py:368`) |
| R5 | nit | simplify (manual) | app/modules/interviews/tooling/reports/interviews_live_summary.py:235 | `round()` rounds halves to even, so 1 of 8 prints 12%, not 13%. The plan says a whole percent; the difference is only at exact halves. | fixed: half-up (`int(x + 0.5)`) |
| R6 | nit | project rules (manual) | app/modules/interviews/tooling/reports/interviews_live_summary.py:240 | With logs from before and after U8c2, the block says "over N call(s)" while the interrupted share covers only the calls that logged the fields. This follows FR5 (old lines add 0). A wording change such as "over calls that logged it" would avoid a wrong reading. | fixed: the share line now says "over the calls that logged it" |

R5 and R6 share one test, `test_the_share_rounds_a_half_up_and_says_it_covers_only_the_calls_that_logged_the_counts` (`test_live_summary.py:182`).

No blockers and no should-fix findings.

Traceability: every AC and EC has a passing test or a recorded verification (the AC4 gap, R4, is closed). EC6 is covered for the ordered case only, as the plan accepts. EC9 was settled from the SDK source in the plan, not by a test.

Project rules: layers and import directions hold (`tests/test_layers.py` is in the green suite); logs hold integers only; no ID, route, schema or database change; no prompt, model or retrieval change, so no eval run is due; client copy is a constant, with no new component file; no commit made.

Check results:
- `uv run pytest` -> pass (3186 passed, 10 skipped, 2026-12-10); re-run after the R4-R6 fixes -> pass (3188 passed, 10 skipped)
- `uv run --with ruff ruff check app tests` -> pass (before and after the fixes). `ruff check .` shows 47 errors, all in applied `alembic/` files (baseline)
- `cuewise-fe`: `npm test` -> pass (973 tests); `npm run lint` -> pass; `npx tsc --noEmit` -> pass (no client change in the fixes)
- `graphify update .` -> run after the fixes
- `security-review` -> not run: the diff touches no auth, permission, user data, secret or external input (integers in logs, one static line of copy)
- `llm-security` -> not run: no prompt or LLM call code changed
- `simplify` -> not run as a skill (it applies edits); a manual report-only pass found R5 and nothing else
- dependency audit, migration round-trip -> not run: no dependency or schema change
- the `code-review` reviewer could not confirm the `live_call_usage` spread or the bool type of `Played.interrupted`; I checked both: `interviews_agent_main.py:128` spreads `call.counts()`, and `Played.interrupted` comes from LiveKit's `handle.interrupted` (`interviews_agent_livekit.py:145`).

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| 1 | ponytail | smallest code that passes the slice tests |

## Links
- Spec: docs/features/u8c2-barge-in/spec.md
- Plan: docs/features/u8c2-barge-in/plan.md

---

## Validation Checklist (before PR)
- [x] All plan.md steps complete
- [x] Full test suite + build green (backend suite, client tests, lint, tsc)
- [x] Gate commands green on every step (ruff on app and tests; alembic baseline noted)
- [x] Every `/debug` invocation logged in Debug Log; no step left `blocked` (none needed)
- [x] Every spec.md acceptance criterion met (AC1-AC7) and covered by a passing test; AC7 by the full gates
- [x] Open Questions resolved or explicitly surfaced to the user
- [x] No skipped, deleted, or loosened tests; baseline failures listed separately
- [x] task.md fully updated
- [x] learnings.md written; live measurements marked pending and matching Tests Pending
- [x] Commits documented (drafts above; the maintainer commits)
- [x] No open blockers
- [x] Code follows project rules
- [x] No unresolved plan deviations

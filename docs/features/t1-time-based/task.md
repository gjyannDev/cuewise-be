# Implementation: T1 — Time-based interviews

## Status
Ready for review (Steps 2–8 done, backend and `cuewise-fe`; Step 9 / AC7 hand check recorded in part, see Tests Pending)
Health Check: all present (review level: normal)
Plan review: ready (hash e047fe38 matches; no plan file changed since HEAD 0cd1fa8)

## Completed Steps
- [x] 1. (Dropped by the maintainer; rate set to 1.5 min per main question)
- [x] 2. Constants and the mapping helper
- [x] 3. Create input (`duration_minutes` xor `question_count`)
- [x] 4. Column, migration `c4d7e1a95b20`, output (`SessionOut`, `InterviewListItemOut`)
- [x] 5. Mapping wired into `start`
- [x] 5b. `MAX_FOLLOW_UPS` 2 → 1 (no eval, the maintainer's exception)
- [x] 6. FE schemas, constants and format helper
- [x] 7. FE setup form
- [x] 8. FE display
- [x] 9. Hand check (AC7) and wrap-up (partly: 5 minutes → 3 main questions on Join live; see Tests Pending)

## Current Step
All steps done. Next: `/review-feature` (default `low`).

## Changes Made
Nothing committed (the maintainer commits). Suggested commit for Steps 2–5b:
`feat(interviews): T1 minutes-based setup — duration_minutes maps to main questions at 1.5 min each, one follow-up per main question`
Suggested commit for `cuewise-fe` (Steps 6–8):
`feat(interviews): T1 pick 5, 10 or 15 minutes on setup and show "about N min" for new interviews`

## Test Results
- Baseline: `uv run pytest` 3194 passed, 10 skipped (run after Step 2, before Steps 3–5b).
- After Step 5b: `uv run pytest` 3208 passed, 10 skipped. The 3194 baseline was run after Step 2, so it already held the 6 helper tests; the +14 are Step 3–5b's tests (create route 11, list 1, EC14 2).
- `uv run --with ruff ruff check app tests`: all checks passed. `ruff check .` shows 47 old findings, all in `alembic/versions/*` and `alembic/env.py`, none in files T1 touched.
- `uv run alembic upgrade head` / `downgrade -1` / `upgrade head` clean; `uv run alembic check`: no new upgrade operations.
- After the review fixes (R1, R4, R5): `uv run pytest` 3211 passed, 10 skipped; ruff on `app tests` clean.
- `cuewise-fe` (branch `feat/live-call-interview-workflow-ui`) after Step 8: `npm test` 58 files, 1006 tests passed; `npm run lint` clean; `npx tsc --noEmit` clean; `npm run build` succeeded (the first run stopped on an unrelated upgrade nudge printed by the tool; the rerun built).

## Tests Pending
- Step 9 hand check (AC7), done in part on 2026-12-11 (maintainer): Join live with 5 minutes asked 3 main questions, and the maintainer reported the other lengths follow the same mapping. Still not recorded: a Join now run, per-run counts for 10 and 15 minutes, and any real length in minutes (so the 1.5 min rate is untested). The maintainer moved on to the next slice with this gap; it is recorded in `learnings.md` sections 7 and 9.
- Outside T1, found in the same run: the live call can drop the last words of a long answer (end-of-turn commit before the speech-to-text final). Candidate fix is `LIVE_AGENT_ANSWER_SILENCE_SECONDS` about 2; not changed here (`learnings.md` section 9).

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 2 | rate 1.5 and choices (5, 10, 15) pinned | spec | AC1 | pass |
| T2 | 2 | 5/10/15 min → 3/6/10 | spec | AC1, EC1, EC10 | pass |
| T3 | 2 | rate 1.0 and 15 min → 10 (cap) | spec | EC2 | pass |
| T4 | 2 | rate 6.0 and 5 min → 1 (floor) | spec | EC3 | pass |
| T5 | 3 | minutes 7, 0, -5, 20, 10.0, "10" → 422 | spec | EC4 | pass |
| T6 | 3 | both fields → 422; neither → 422 | spec | EC5, EC6 | pass |
| T7 | 5 | 5/10/15 min → 201, mapped `question_count`, both stored | spec | AC2, EC1 | pass |
| T8 | 5 | `question_count` alone → 201, `duration_minutes` null | spec | AC3, EC7 | pass |
| T9 | 4 | create response and list item carry `duration_minutes` (existing field-set tests updated) | spec | FR6, AC4 | pass |
| T10 | 4 | list: minutes interview (6, 10) and count interview (4, null) | spec | AC4, EC8 | pass |
| T11 | 5b | always-follow-up model: one follow-up per main, `cap_reached` on the second, 6 decide calls | spec | AC9, EC13 | pass |
| T12 | 5b | status strings "of 1" (write status, decide status ×2) | spec | AC9 | pass |
| T13 | 5b | thread over the cap (left −1) moves on / completes | spec | EC14 | pass |
| T14 | 6 | `formatInterviewLength`: minutes → "about 10 min", null → "4 questions" / "1 question" | spec | AC6, EC8, EC9 | pass |
| T15 | 6 | `formatLobbySummary` with and without minutes | spec | AC6, EC9 | pass |
| T16 | 6 | start-form schema: accepts 5/10/15; refuses 0, 7, 20, 10.5, "10", null and a missing value; output has no `question_count`; default is 10 | spec | FR7, AC5 | pass |
| T17 | 6 | session and list schemas keep `duration_minutes`; a session without the key is refused | spec | FR6, EC8 | pass |
| T18 | 6 | 409 and 422 field errors map onto `duration_minutes` | inferred | plan Blockers | pass |
| T19 | 7 | setup form: three options (5/10/15), 10 checked, summary follows the choice, request has `duration_minutes` and no `question_count` | spec | AC5 | pass |
| T20 | 8 | title bar: "Behavioral · about 10 min" with progress still "Question 1 of 4"; old session "5 questions" | spec | AC6, EC8, EC9 | pass |
| T21 | 8 | continue card: "about 10 min" with "2 of 6 answered"; old interview "5 questions" | spec | AC6, EC8, EC9 | pass |
| T22 | review R1 | detail route returns `duration_minutes` (10 → 6 questions) and null for a count interview (4) | spec | AC4, EC8 | pass |
| T23 | review R4 | decide status says "0 of 1", never "-1", for a thread already over the cap | spec | EC14 | pass |

## Open Questions
- None.

## Baseline Failures
- None.

## Known Issues
- Step 3's 422 tests (EC4–EC6) already passed before the schema change, because the old schema refused the unknown `duration_minutes` field (`extra="forbid"`). They are meaningful now that the schema accepts minutes: T7 proves a valid minute passes the same path, so `10.0` and `"10"` are refused by strictness, not by `extra`.
- Step 4's migration is hand-written (one additive column); `alembic check` confirms the model and database agree.
- T13 passed before `MAX_FOLLOW_UPS` changed: `apply_limits` already treats `left <= 0` as capped. It pins that behaviour for old in-progress threads.

## Deviations from Plan
- Step 5b: the test "a follow-up write call states the follow-up and its gap" and the decide-status test used turn data that is impossible under a cap of 1 (a second follow-up). Data changed to a thread with at most one follow-up, as the plan said ("pick turn data valid under a cap of 1"); no plan edit needed.
- Step 4: `test_start_creates_saved_session_and_returns_only_the_first_question` and `test_an_item_has_only_the_table_fields` pin the exact field set of the session and list item; both gained `duration_minutes` (FR6). Not a loosened test: the whitelist grew by the spec's new field.
- EC14 test is a unit test of `apply_limits` (`tests/modules/interviews/ai/turn/test_turn_limits.py`), not a seeded route test: seeding a two-follow-up thread through the route is impossible under the new cap, and `apply_limits` is where the rule lives.
- Step 5b, found only by the full suite (the plan named three status strings and `test_follow_ups.py`): the cap is in more places than the plan listed. Each is the cap's own value, not a loosened check:
  - `tests/modules/interviews/ai/context/test_profile_context.py`: 6 golden prompt hashes (16 keys) moved because the rendered prompts say "of 1" now. Proof the cap alone moved them: the full suite passed 3194 with the old hashes before any change.
  - `tests/modules/interviews/routes/test_follow_ups.py::test_injected_text_cannot_raise_the_follow_up_cap_or_reach_a_system_prompt`: script and expected rows changed from 2 follow-ups to 1 (still proves injected text cannot raise the cap).
  - `tests/modules/interviews/tooling/reports/test_interview_report.py` (integrity check "at most 1 follow-ups", main 1 with 2) and `tooling/data/legacy_interview_report.txt` (golden report line 76 "at most 1 follow-ups per main question").
- Step 7: `src/shared/forms/RadioGroupField.tsx` (not in the plan's file list) now accepts numeric option values and keeps them numbers in the form, because the Radix group deals only in strings and the form value must be the number the schema and the API take. Only the setup form uses the field. Not a plan change in scope, a file the step needed.
- Step 7: the setup form test replaces `SelectField` with a native select (Radix's Select needs pointer APIs happy-dom lacks), so the request assertion runs; the length choice itself is the real `RadioGroupField`.
- Step 7: the Length card's description and the field label changed to minutes copy ("How long do you have?"); `SliderField` stays in `src/shared/forms` unused by the interviews module.
- Two comments still say "2 follow-ups each" (`interviews_constants.py` token estimate, `interviews_schema.py` `TranscriptOut`); they stay true as upper bounds for older interviews, so left alone.
- AC2 says the cap and floor hold at route level "with the rate patched". They are tested on `question_count_for_minutes`, which takes the rate as a parameter (T3, T4), because the service always uses the real rate and patching the constant through the route would test the patch, not the rule. The route-level tests cover the three real choices (T7). Found by `/review-feature` (R3).

## Debug Log
- None.

## Review
Level: normal, run 2026-12-11. Scope: the uncommitted T1 changes in `cuewise-be` (diff against HEAD `0cd1fa8` plus the new migration and test files) and in `cuewise-fe` (diff against its HEAD `21b2dec`). The older commits on both branches belong to the U8 work and were not reviewed again. Nothing was changed by the review.

### Findings
| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | should-fix | traceability (AC4, EC8) | `tests/modules/interviews/routes/test_get_interview.py` | AC4 says the list and the detail response return `duration_minutes: null` for an interview made without minutes. The list is tested (`test_minutes_are_listed_and_a_count_interview_has_none`) and the create response is tested, but no test reads the detail route (`GET /interviews/{id}`) for a minutes interview or a count interview. The code is correct (`SessionOut` reads the column), so this is a missing test, not a bug. | fixed: `test_detail_returns_the_minutes_or_null` (minutes and count cases) in `test_get_interview.py` |
| R2 | should-fix | traceability (AC7) | `docs/features/t1-time-based/learnings.md` section 7 | The hand check is recorded in part: Join live with 5 minutes gave 3 main questions. No Join now run, no per-run counts for 10 and 15 minutes, and no real length in minutes were recorded. The 1.5 min rate is therefore untested. The maintainer chose to move on to the next slice with this gap. | open |
| R3 | nit | traceability (AC2) | `tests/modules/interviews/utils/test_question_count_for_minutes.py` | AC2 says the cap and floor hold at route level "with the rate patched". They are tested on the helper with the rate as a parameter (T3, T4), not through the route, and task.md Deviations does not say so. | fixed: recorded in Deviations from Plan (no code change) |
| R4 | nit | code-review | `app/modules/interviews/ai/context/interviews_context.py:373` | For an interview already running at deploy time whose current question has 2 follow-ups, `left` is -1 and the decide prompt says "Follow-ups left for this question: -1 of 1." `apply_limits` still moves on, so only the prompt text is odd. Fix: `max(0, ...)`. The spec (EC14) accepts a negative `left` in the cap code; this is the prompt text only. | fixed: `max(0, ...)` and `test_the_decide_status_never_goes_below_zero_for_an_old_thread_over_the_cap` (fails without the fix) |
| R5 | nit | code-review | `app/modules/interviews/services/interviews_service.py:101` | `question_count_for_minutes(data.duration_minutes)` receives `int | None`; the schema validator guarantees an int, but a caller that skips validation (`model_construct`) would get a `TypeError` and a 500. The project has no type checker, so nothing flags it today. | fixed: the service now branches on `duration_minutes is not None`, so the helper only ever gets an int |
| R6 | nit | code-review | `app/modules/interviews/dependencies/models/interviews_model.py:57` | The 5/10/15 choices are checked only in the schema, with no database check constraint. The schema is the only entry point, and `question_count` has no constraint either. Suggested: won't fix. | open (not selected for fixing; suggested won't fix) |

Also seen, not part of T1 and not in the table: `app/modules/interviews/agent/interviews_agent_main.py:113` uses `assert stt and tts`, which `python -O` removes. It is from the earlier live-call work. The live-call cut-off found in the hand-check log is the same kind of item (see `learnings.md` section 9).

### Check results
| Check | Result |
|-------|--------|
| Backend `uv run pytest` | 3208 passed, 10 skipped (106 s) before the fixes; 3211 passed, 10 skipped (101 s) after them (+3: two detail-route cases, one decide-status case) |
| Backend `uv run --with ruff ruff check app tests` | all checks passed (also after the fixes) |
| `uv run alembic check` | no new upgrade operations |
| Migration up/down/up on a scratch database | not run: no scratch database. The round trip ran on the dev database during Step 4 (clean) |
| Frontend `npm test` | 58 files, 1006 tests passed |
| Frontend `npm run lint` | clean |
| Frontend `npx tsc --noEmit` | clean |
| Frontend `npm run build` | passed (exit 0) on a separate re-run; in the combined run the output was cut off after a tool-printed upgrade nudge, which was ignored |
| Type checker (backend) | not run: none configured in the project |
| Static security scan | not run: none configured |
| Dependency audit | not run: no dependency added or changed (`pyproject.toml`, `uv.lock`, `package.json` untouched) |
| `code-review` | run (agent): 4 nits, no blockers; one of them (`agent_main.py:113`) is outside T1 |
| `security-review` | run inline (the create route takes untrusted input): no findings. Strict ints and an allowed-values check, exactly one length field, `extra="forbid"` keeps the model dump to declared fields, ORM only, no new logging, no new auth path, no unsafe rendering on the client |
| `llm-security` | not run: no prompt file or LLM call code changed; the follow-up cap reaches prompts only through the existing `{{max_follow_ups}}` variable |
| `simplify` | run read-only, nothing to report: the helper is one line, the service change is one `or`, the form swap removed code |

### Project rules
- Layers: schema checks shape and allowed values, the service holds the mapping rule, the repository is untouched, the controller only passes the new field through. `tests/test_layers.py` is part of the green suite.
- IDs, response models and `extra="forbid"`: unchanged and still in force. The new column is additive and nullable with an Alembic migration (no edit to applied migrations).
- Privacy: no raw text or personal data added to logs; no personal data in this file.
- Evals: the `MAX_FOLLOW_UPS` change skips the baseline comparison by the maintainer's recorded exception (spec "Out of Scope").
- Traceability: AC1, AC3, AC5, AC6, AC8, AC9 each have a passing test; AC2 and AC4 have gaps R3 and R1; AC7 is partly done (R2).

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| 2–5b | ponytail | smallest code: constants, one pure helper, one `or` in `start` |
| 2, 3, 5, 5b | test / tdd (red → green) | `Test: first` steps |
| 4 | sqlalchemy-alembic | additive nullable column, up/down/up and `alembic check` |
| 6–8 | test / tdd, vitest | schemas and format helpers test-first; components after |

## Links
- Spec: docs/features/t1-time-based/spec.md
- Plan: docs/features/t1-time-based/plan.md

---

## Validation Checklist (before PR)
- [x] All plan.md steps complete
- [x] Full test suite + build green (not just per-step tests): backend 3208 passed, 10 skipped; `cuewise-fe` 1006 passed, lint, `tsc` and build clean
- [x] Gate commands green on every step (or `gate: none found` recorded)
- [x] Every `/debug` invocation logged in Debug Log; no step left `blocked` (none needed)
- [ ] Every spec.md acceptance criterion met by actual code and covered by a passing spec test (or verification noted): AC1–AC6, AC8, AC9 covered by tests; AC7 hand check done in part (see Tests Pending)
- [x] Open Questions resolved or explicitly surfaced to the user
- [x] No skipped, deleted, or loosened tests; baseline failures listed separately
- [x] task.md fully updated
- [x] learnings.md written; pending measurements marked and matching Tests Pending
- [x] Commits documented (suggestions above; nothing committed)
- [x] No open blockers
- [x] Code follows project .claude/rules (or N/A)
- [x] No unresolved plan deviations

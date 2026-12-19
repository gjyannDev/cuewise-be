# Implementation: AF4a — Drill in the backend

## Status
Ready for PR (open items are maintainer-owned: see Tests Pending)
Health Check: all present
Plan review: stale (recorded hash 6a422518, current 7be6b66b; HEAD unchanged at 8d2e8fd, verdict was ready, no blockers)
Branch: feat/upgrade-question-format (current branch)

## Completed Steps
- [x] 1. Pure helpers (drill_tip, best_attempt, single-type plan, constants)
- [x] 2. Errors
- [x] 3. Model + migration
- [x] 4. Create a drill, end to end
- [x] 5. Attempts, end to end
- [x] 6. Next and the drill read
- [x] 7. Guards on realistic paths
- [x] 8. Docs and graph

## Current Step
### Done: all 8 steps built; next is `/review-feature low`
- Step 8 done: `learnings.md` written (marking latency pending), roadmap Progress line added, `graphify update .` run.
- Coverage: every AC and EC has a passing test, except AC8 (covered by the EC16/EC17 tests), AC14 (needs the maintainer's hand runs, recorded as pending in learnings.md) and AC15 (the gate commands below).
- Final run: full `uv run pytest` 3770 passed, 10 skipped; ruff on `app` and `tests` clean.- Step 7 done: `refuse_drill` guard in the answer, feedback and live services; history list gains `practice_style`, `drill_type` and a drill's own `answered_count`.

**Blocker (if any):** none

## Changes Made
- Nothing committed (the user commits by hand).
- Suggested commit after Step 7: `feat(interviews): refuse drills on the answer, feedback and live paths and list them in history (AF4a step 7)`
- Suggested commit after Step 6: `feat(interviews): add the drill endpoints (create, attempt, next, read) with attempt marking and limiter (AF4a steps 4-6)`
- Suggested commit after Step 3: `feat(interviews): add drill helpers, errors, session columns and attempts table (AF4a steps 1-3)`
- Files so far: `interviews_format_utils.py`, `interviews_plan_utils.py`, `interviews_constants.py`, `interviews_formats.py`, `interviews_model.py`, `app/core/errors.py`, `alembic/versions/d6a2f8b31e75_add_drill.py`, three test files, plan.md (Step 1 wording).

## Test Results
- Step 1: `uv run pytest` 3699 passed, 10 skipped (2m05s). New: 10 tests in `test_format_utils.py`, 7 cases in `test_interviews_plan.py` (after parametrize). `tests/test_layers.py` passes.
- Step 2 (skip): `tests/test_layers.py` and `tests/core` pass (254).
- Step 3: `tests/modules/interviews/models` 12 passed (5 new in `test_drill_columns.py`); migration SQL rendered offline with `alembic upgrade b3e7d1f94a62:d6a2f8b31e75 --sql` (nothing executed); full `uv run pytest` 3704 passed, 10 skipped (1m59s).
- Step 4: `tests/modules/interviews` 2620 passed, 5 skipped (11 new in `test_drill_create.py` cases). One existing test updated: `test_create_interview.py::test_start_creates_saved_session_and_returns_only_the_first_question` asserts the exact key set of the session response; the two additive fields (`practice_style`, `drill_type`) were added to that set (spec: additive fields, AC13).
- Step 5: `tests/modules/interviews` 2639 passed, 5 skipped (19 new in `test_drill_attempts.py`); `tests/test_layers.py` passes; ruff on `app` and `tests` clean.
- Step 6: full `uv run pytest` 3758 passed, 10 skipped (2m02s); 13 new cases in `test_drill_next.py`; `tests/test_layers.py` passes; ruff on `app` and `tests` clean.
- Step 7: full `uv run pytest` 3770 passed, 10 skipped (2m08s); 12 new cases in `test_drill_guards.py`; `tests/test_layers.py` passes; ruff on `app` and `tests` clean. One existing test updated: `test_list_interviews.py::ITEM_FIELDS` and `test_an_item_has_only_the_table_fields` assert the exact key set of a history item; the two additive fields were added (spec: additive fields, AC13).
- Ruff: no error in changed files; 46 errors left, all in old `alembic/versions` files (see Baseline Failures).

## Tests Pending
- Migration `d6a2f8b31e75` not run (the maintainer runs it against Neon).
- AC14: marking latency from hand-run drills (two types), after the maintainer sets `DIRECT_URL`, runs the migration and runs the drills
- `alembic check` (maintainer)

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 1 | tip is the note of the first missing required part in format order | spec | EC6 | pass |
| T2 | 1 | every required part present gives no part tip | spec | EC7 | pass |
| T3 | 1 | story with every required part gets the SOAR tip for its angle | spec | EC7, EC5 | pass |
| T4 | 1 | a missing optional part alone gives no part tip | spec | EC7 | pass |
| T5 | 1 | a missing required part beats the lens tip | spec | EC5 | pass |
| T6 | 1 | a not_confirmed required part gives no tip | spec | EC8 | pass |
| T7 | 1 | best attempt has the most required parts present | spec | AC9 | pass |
| T8 | 1 | later attempt is best on a tie | spec | EC19 | pass |
| T9 | 1 | unmarked attempts never best; all unmarked or none gives None | spec | EC18 | pass |
| T10 | 1 | optional parts do not count toward best | inferred | spec rule: required parts | pass |
| T11 | 1 | drill plan has only its one type (5 types) | spec | AC3 | pass |
| T12 | 1 | story drill plan alternates angles as an interview does | spec | AC3, EC5 | pass |
| T13 | 1 | non-story drill plan has no variants | inferred | variants only for stories | pass |
| T14 | 3 | session saved without the new columns reads `interview` / null | spec | AC1, EC4 | pass |
| T15 | 3 | drill session reads back style and type | inferred | model round trip | pass |
| T16 | 3 | unmarked attempt reads back with no parts or tip | spec | AC5 | pass |
| T17 | 3 | marked attempt keeps its parts in order | spec | AC4 | pass |
| T18 | 3 | two attempts cannot take the same number for a question | spec | EC11 backstop | pass |
| T19 | 4 | drill created: session shape, first typed question, writer told the type | spec | AC2, AC3 | pass |
| T20 | 4 | no decide call at start | spec | AC3 | pass |
| T21 | 4 | each of 5 types derives its interview type and category | spec | AC2 | pass |
| T22 | 4 | writer words it off-type: stored type is the drill's | spec | EC24 | pass |
| T23 | 4 | bad create body (unknown/missing type, extra fields) is 422, nothing created | spec | EC1 | pass |
| T24 | 4 | realistic and custom create refuse drill fields | spec | EC2 | pass |
| T25 | 4 | starting a drill abandons the active session | spec (corrected) | EC3 | pass |
| T26 | 4 | losing a concurrent start is 409, nothing created | spec | EC3 | pass |
| T27 | 4 | unusable writer reply is 503, nothing saved | inferred | start failure like interviews | pass |
| T28 | 4 | unauthenticated create is 401 | inferred | auth default-deny | pass |
| T29 | 5 | first attempt marked, stored, parts and tip returned | spec | AC4, EC6 | pass |
| T30 | 5 | second attempt carries previous parts | spec | AC4 | pass |
| T31 | 5 | marking failure stores unmarked attempt, 201, counts | spec | AC5, EC9 | pass |
| T32 | 5 | unexpected exception from marking is stored as not marked | inferred | risk: unexpected error | pass |
| T33 | 5 | 4th attempt is 409, nothing stored, no model call | spec | AC6, EC10 | pass |
| T34 | 5 | attempt on a completed drill is 409 | spec | EC15 | pass |
| T35 | 5 | other question id is 409 QUESTION_NOT_CURRENT | inferred | same rule as answers | pass |
| T36 | 5 | other user's drill is 404, no model call | spec | EC20, AC10 | pass |
| T37 | 5 | an interview id is 409 NOT_A_DRILL | inferred | drill endpoint on an interview | pass |
| T38 | 5 | unauthenticated attempt is 401 | inferred | auth default-deny | pass |
| T39 | 5 | bad answer (empty, blank, too long, extra field) is 422, nothing runs | spec | EC22, AC12 | pass |
| T40 | 5 | past the limiter is 429, nothing stored, no model call | spec | EC21, AC11 | pass |
| T41 | 5 | instruction-like answer gives not_confirmed parts, nothing logged | spec | EC23, AC12 | pass |
| T42 | 5 | same attempt number cannot be stored twice (repository) | spec | EC11 | pass |
| T43 | 5 | attempt loses when the drill moved on (repository) | spec | EC11 | pass |
| T44 | 5 | rival attempt stored during marking makes this one 409 (API) | spec | EC11 | pass |
| T45 | 6 | next without an attempt is 409 DRILL_ANSWER_NEEDED | spec | EC12 | pass |
| T46 | 6 | next writes the next typed main question, history sent, no decide call | spec | AC7, AC3 | pass |
| T47 | 6 | a new question takes its own attempts; the old one is no longer current | inferred | position moves | pass |
| T48 | 6 | write failure is 503, drill stays, next can be sent again | spec | EC13 | pass |
| T49 | 6 | next on the last question completes with no write; then 409 | spec | EC14, EC15 | pass |
| T50 | 6 | other user's drill is 404 for next and read | spec | EC20, AC10 | pass |
| T51 | 6 | an interview is 409 NOT_A_DRILL for next and read | inferred | drill endpoint on an interview | pass |
| T52 | 6 | next and read need a signed-in user | inferred | auth default-deny | pass |
| T53 | 6 | a drill in progress can be resumed (attempts, attempts left, best) | spec | AC9 | pass |
| T54 | 6 | summary: best attempt per question, tie goes to the later, all-unmarked has none | spec | AC9, EC18, EC19 | pass |
| T55 | 6 | a second advance from the same position loses the swap (repository) | spec | EC11 | pass |
| T56 | 6 | a drill not in progress cannot be advanced (repository) | inferred | status guard | pass |
| T57 | 7 | realistic answer to a drill is 409 DRILL_SESSION, no model call, nothing stored | spec | EC16 | pass |
| T58 | 7 | streamed answer to a drill is 409 as plain JSON before the stream opens | spec | EC16 | pass |
| T59 | 7 | POST feedback on a drill in progress is 409 DRILL_SESSION, no model call | spec | EC17 | pass |
| T60 | 7 | POST feedback on a completed drill is 409, GET feedback is 404, nothing stored | spec | EC17 | pass |
| T61 | 7 | live token for a drill is 409 DRILL_SESSION, nothing issued or dispatched | spec | EC-L1 | pass |
| T62 | 7 | a stranger's live token request for a drill is still 404 | inferred | ownership before drill check | pass |
| T63 | 7 | history lists a drill and an interview, each with `practice_style` and `drill_type` | spec | EC25 | pass |
| T64 | 7 | a drill's `answered_count` is the questions with an attempt (two attempts on one count once) | spec | EC25 | pass |
| T65 | 7 | a completed drill's count is the questions attempted | spec | EC25 | pass |
| T66 | 7 | a realistic interview's `answered_count` is unchanged (0 and 1 answered) | spec | AC13 | pass |
| T67 | 7 | another user's drill is not listed | inferred | history is per user | pass |

## Open Questions
- none

## Baseline Failures
- `uv run --with ruff ruff check .`: 46 errors, all in `alembic/versions/*.py` (old migrations), none in files this feature touches. Gate for each step: no new ruff error.

## Known Issues
- none

## Deviations from Plan
- Step 4: EC3 said starting a drill with another session in progress is a 409. The code abandons the old session (409 only on a race), as for every start. -> spec.md EC3 and plan.md Step 4 corrected. -> Approved by: maintainer (asked, chose "Abandon the old session").
- Step 5-6: the plan's Step 6 said `advance_drill(question, expected_position, completes)`; built as `advance_drill(session_id, next_question, expected_position, *, completes)` (the repository needs the session id when there is no question). The read schema is `DrillOut` / `DrillQuestionOut` / `DrillAttemptItemOut`. -> plan.md Step 6 unchanged (names only). -> Approved by: not asked (detail).
- Step 4: the create response reuses `InterviewOut` (session + first question) instead of a new `DrillOut`; the summary read in Step 6 gets its own schema. -> plan.md not changed (the plan named `DrillOut` only as the controller's mapping). -> Approved by: not asked (smaller code, same fields).
- Step 1 signatures: `drill_tip(question_type, variant, states)` has no `notes` argument (the notes are the fixed `MISSING_SENTENCES` copy); `best_attempt(question_type, attempts)` takes the type and returns the index; the `plan_questions` argument is `drill_type`. -> plan.md Step 1 updated. -> Approved by: not asked (detail inside the plan's intent; the maintainer can object at the checkpoint).

## Debug Log
One entry per `/debug` invocation (written by debug).

## Review
Written by `/review-feature`.

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| 4-5 | ponytail, lean-ctx | reuse `InterviewOut`, `AnswerIn`, `FeedbackPartOut`, `mark_format_parts`, `limit_feedback` pattern |
| 1 | ponytail | smallest code; red-green loop run by hand from the implement skill (tdd and test skills not loaded) |

## Links
- Spec: docs/features/af4a-drill-backend/spec.md
- Plan: docs/features/af4a-drill-backend/plan.md

---

## Validation Checklist (before PR)
- [ ] All plan.md steps complete
- [ ] Full test suite + build green (not just per-step tests)
- [ ] Gate commands green on every step (or `gate: none found` recorded)
- [ ] Every `/debug` invocation logged in Debug Log; no step left `blocked`
- [ ] Every spec.md acceptance criterion met by actual code and covered by a passing spec test (or verification noted)
- [ ] Open Questions resolved or explicitly surfaced to the user
- [ ] No skipped, deleted, or loosened tests; baseline failures listed separately
- [ ] task.md fully updated
- [ ] learnings.md written; pending measurements marked and matching Tests Pending
- [ ] Commits documented
- [ ] No open blockers
- [ ] Code follows project rules
- [ ] No unresolved plan deviations

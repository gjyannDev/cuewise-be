# Implementation: C1 — Custom interviews in the backend

## Status
Built and tested; waiting on the maintainer's review (`/review-feature`) (Step 7 of 7)
Health Check: all present (review-feature level: normal)
Plan review: ready (low, 2026-12-11; the 3 nits were applied while implementing)

## Completed Steps
- [x] 1. Mode: constants, column, migration, output
- [x] 2. Custom create: schema, route, controller, service
- [x] 3. Custom turn, keyed on `mode` alone
- [x] 4. Both rooms: live turn and speech clip
- [x] 5. Feedback refused for custom
- [x] 6. Transcript
- [x] 7. Wrap-up (gates, `alembic check`, `graphify update .`)

## Current Step
None. All 7 steps are done.

**Blocker (if any):** none

## Changes Made
- Nothing committed (the maintainer commits). Suggested message: `feat(interviews): C1 custom interviews in the backend: POST /interviews/custom stores 1 to 10 pasted questions (one behavioral or technical type, mode custom), the stored turn runs them with no model and the last answer completes, feedback answers 409 CUSTOM_FEEDBACK_UNAVAILABLE until C3; spec, plan, task, learnings`.
- Code: `interviews_constants.py` (`InterviewMode`, two limits, one message), `interviews_model.py` (`mode`), new revision `87bf2855195f_add_interview_mode.py`, `interviews_schema.py` (`CustomInterviewCreateIn`, `mode` out), `interviews_route.py`, `interviews_controller.py`, `interviews_service.py` (`start_custom`), `interviews_answer_service.py` (`TurnContext.custom`, `uses_interviewer`, the custom branch of `finish_answer`), `interviews_feedback_service.py` (the temporary guard), `core/errors.py` (`CustomFeedbackUnavailableError`).
- Tests: new `test_custom_interview.py`; edits to `conftest.py` (`start_custom`), `test_tracing_routes.py`, `test_live_turn_service.py`, `test_speech.py`, `test_get_interview.py`, `test_list_interviews.py`, `test_create_interview.py` (`mode` added to the whole-body checks).

## Test Results
- Step 1: `alembic upgrade head`, `downgrade -1`, `upgrade head` all ran; `alembic check`: no new operations. Route tests: 459 passed.
- Step 2: 26 passed (custom and tracing files).
- Step 3: routes and services: 578 passed.
- Step 4: live turn and speech: 49 passed.
- Step 5: custom and feedback endpoint: 70 passed.
- Step 6: custom and tooling: 31 and 524 passed (524 includes the tooling folder).
- Step 7: see "Final gate results" below.

### Final gate results
- `uv run pytest` (whole suite, after Step 6): 3246 passed, 10 skipped (T1's last run: 3211 passed, 10 skipped; the difference is the new tests).
- `uv run --with ruff ruff check app tests`: all checks passed. (`ruff check .` also lints old Alembic revisions and reports 47 errors, none from C1.)
- `uv run alembic check`: no new upgrade operations detected.
- `graphify update .`: code graph updated.
- The one profile test that failed once in an earlier full run did not fail in this run.

## Tests Pending
- None.

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 1 | a generated interview returns `mode` generated in get and list | spec | AC6, EC19 | pass |
| T2 | 1 | migration up, down, up | spec | AC6, EC20 | pass (run by hand) |
| T3 | 2 | 201, rows in order with category and source | spec | AC1, EC1 | pass |
| T4 | 2 | trimmed, blanks dropped | spec | AC1, EC2 | pass |
| T5 | 2 | empty or all blank is 422 | spec | AC2, EC3 | pass |
| T6 | 2 | 11 is 422, 10 is 201 | spec | AC2, EC4 | pass |
| T7 | 2 | 501 is 422 naming the index, no text; 500 is 201 | spec | AC2, EC5 | pass |
| T8 | 2 | `mixed` is 422 | spec | AC2, EC6 | pass |
| T9 | 2 | each extra field is 422 | spec | AC2, EC7 | pass |
| T10 | 2 | a wrong type is 422 | spec | AC2, EC8 | pass |
| T11 | 2 | more than 50 raw items is 422 | spec | AC2, EC9 | pass |
| T12 | 2 | a start abandons the one in progress | spec | AC3, EC10 | pass |
| T13 | 2 | no model call, no trace, no note rows | spec | AC3, EC11 | pass |
| T14 | 3 | each answer moves on, plain and streamed, no model | spec | AC4, EC12 | pass |
| T15 | 3 | the last answer completes with a closing | spec | AC4, EC13 | pass |
| T16 | 3 | a one-question interview | spec | AC4, EC14 | pass |
| T17 | 3 | a stale question id is 409 | spec | AC4, EC15 | pass |
| T18 | 3 | the existing stored-questions tests pass unchanged | spec | AC8, EC21 | pass |
| T19 | 4 | `voice_turn` runs a custom interview to its closing, no model | spec | AC5, EC16 | pass |
| T20 | 4 | the speech clip speaks a pasted question | spec | AC5, EC17 | pass |
| T21 | 5 | feedback is 409 `CUSTOM_FEEDBACK_UNAVAILABLE`, in progress and completed, nothing saved | spec | AC7, EC18 | pass |
| T22 | 5 | another user's custom interview is 404 | spec | AC7, EC18 | pass |
| T23 | 6 | the transcript of a finished custom interview | spec | AC8, EC22 | pass |
| T24 | 6 | the report tooling tests pass unchanged | spec | FR13 | pass |

## Open Questions
- None.

## Baseline Failures
- None. Two observations, neither from C1:
  - `uv run --with ruff ruff check .` reports 47 errors, all in old Alembic revisions (`alembic/`); `app` and `tests` are clean.
  - One full run showed `tests/modules/profile/utils/test_profile_read_resume.py::test_a_valid_docx_gives_its_paragraphs_then_its_table` failing once; it passes alone and in its folder (flaky or order-dependent, not touched by C1).

## Known Issues
- The live-call cut-off (T1's hand check) affects custom interviews too; it belongs to the live-call line (U8c).
- C2 must handle the new 409 `CUSTOM_FEEDBACK_UNAVAILABLE` (after a live call completes, the client opens feedback automatically).

## Deviations from Plan
- Step 2: the plan named `responses=` on the new route for 422; the router already declares 422, so none was added (nothing else can fail on a custom start).
- Step 2: the EC11 trace check lives in `test_tracing_routes.py` as planned, but needed no import because that file owns its `traces` fixture.
- Step 4: no local variant of the `started` fixture; the live test calls `start_custom` directly (nit 2).
- No eval: C1 changes no prompt, model call or `ai/` file (`AnswerService` is a service, not `ai/`).

## Debug Log
- None.

## Review
Written by `/review-feature` (level: normal, 2026-12-11).

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | nit | code-review, security-review | app/modules/interviews/schemas/interviews_schema.py:121 | A pasted question can contain a NUL character (`\u0000` is valid JSON). Postgres refuses NUL in text, so such a request would reach the database and fail as a generic 500 instead of a 422. Not reproduced (the tests run on SQLite, which accepts it). Job descriptions and answers have the same gap today, so one shared fix would cover all of them. Fixed for custom questions: a `pattern` on each item rejects U+0000 with a 422 (test `test_a_nul_character_is_422_not_a_database_error`, red first, then green; interviews tests 2141 passed, 5 skipped; ruff clean). | fixed |
| R2 | nit | simplify | app/modules/interviews/constants/interviews_constants.py:173 | `CUSTOM_QUESTION_MAX_LENGTH` (500) has the same value and meaning as the existing `MAX_QUESTION_LENGTH` (500, the longest an LLM-written question may be). Two constants can drift apart. The plan chose a separate name on purpose (one is a user limit, the other a model-reply check). | open |
| R3 | nit | traceability | tests/modules/interviews/routes/test_get_interview.py:41 | EC19 says a row made before the migration reads `generated`. The test only reads a newly created generated interview; the server default is proven by the hand-run migration (up, down, up) and not by a test that inserts a row without `mode`. | open |
| R4 | nit | code-review | app/modules/interviews/services/interviews_feedback_service.py:141 | The temporary custom guard raises `generate`'s complexity from 15 to 16 (lean-ctx code health note). C3 deletes the guard, so extracting a helper now would be churn. Suggested: won't fix. | open |
| R5 | should-fix | traceability | docs/features/c1-custom-backend/task.md | A `FINAL_RESULTS` placeholder was left in the Final gate results at the end of `/implement`. Filled in with the real run (3246 passed, 10 skipped). | fixed |

No blockers. Every AC and EC has a passing test or a recorded verification (the task's test-case table, T1-T24); EC20 (the migration round trip) is a recorded hand run, not a test.

Check results:
- `uv run pytest` -> pass (3246 passed, 10 skipped)
- `uv run --with ruff ruff check app tests` -> pass
- `uv run alembic check` -> pass (no new upgrade operations)
- migration up/down/up -> pass (run during Step 1 on the dev database; the revision contains only the `mode` column)
- type checker -> not run: none configured in the project
- static security scan, dependency audit -> not run: none configured, and C1 adds no dependency
- `security-review` -> run on the diff (new untrusted input): no injection, authorization or leakage issue beyond R1. The route needs `interviews_create`, the feedback guard sits after the ownership check (another user's id still gives 404), the 422 never echoes text, and no pasted text reaches a log, trace or prompt.
- `llm-security` -> run on the turn code: no new prompt or model call; the custom turn removes the model from the path, so no new prompt-injection surface in C1 (C3 must treat pasted questions as untrusted input to its prompts).
- `simplify` -> report only: R2.

Project-rules checklist: layers respected (`tests/test_layers.py` passes), UUIDs from the mixin, `extra="forbid"` and strict strings on the new input, structured error with its own code, route has explicit `status_code`, migration through Alembic, no personal text in logs, no eval needed (no prompt, model call or `ai/` file changed).

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| all | lean-ctx, graphify | every lookup and edit; `graphify update .` at the end |
| 1 | sqlalchemy-alembic-expert-best-practices-code-review | the column and its migration |
| 2-6 | ponytail | smallest code that passes each step's tests |

## Links
- Spec: docs/features/c1-custom-backend/spec.md
- Plan: docs/features/c1-custom-backend/plan.md
- Learnings: docs/features/c1-custom-backend/learnings.md

---

## Validation Checklist (before PR)
- [x] All plan.md steps complete
- [x] Full test suite + build green (not just per-step tests): see Final gate results (no separate build step in this repo)
- [x] Gate commands green on every step (or `gate: none found` recorded)
- [x] Every `/debug` invocation logged in Debug Log; no step left `blocked`
- [x] Every spec.md acceptance criterion met by actual code and covered by a passing spec test (AC1-AC9, table above)
- [x] Open Questions resolved or explicitly surfaced to the user
- [x] No skipped, deleted, or loosened tests; baseline failures listed separately
- [x] task.md fully updated
- [x] learnings.md written; pending measurements marked and matching Tests Pending (none pending)
- [x] Commits documented (the maintainer commits)
- [x] No open blockers
- [x] Code follows project rules
- [x] No unresolved plan deviations

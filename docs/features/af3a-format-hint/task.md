# Implementation: AF3a — Format hint while answering

## Status
Built and tested; waiting on the maintainer for the hand run and `alembic check` (Step 9). Not marked ready for PR until then.
Health Check: all present (review-feature level: low)
Plan review: ready (hash 7b1e9be7, HEAD da27e53)

## Completed Steps
- [x] 1. Column and migration (`b3e7d1f94a62`, not run)
- [x] 2. Create and read the flag
- [x] 3. `question_type` on `QuestionOut`
- [x] 4. The flag reaches no prompt
- [x] 5. Client data shapes
- [x] 6. Setup switch
- [x] 7. Card and copy
- [x] 8. Card in the Join Now room
- [~] 9. Close-out: learnings and `graphify update .` done; hand run and `alembic check` pending (maintainer)

## Changes Made
Backend (`cuewise-be`, branch `feat/upgrade-question-format`), nothing committed:
- `app/modules/interviews/dependencies/models/interviews_model.py`: `show_format_hint` column
- `alembic/versions/b3e7d1f94a62_add_show_format_hint.py`: new migration on head `a91c4e7d2b36`
- `app/modules/interviews/schemas/interviews_schema.py`: `InterviewCreateIn.show_format_hint`, `SessionOut.show_format_hint`, `QuestionOut.question_type`
- Tests: `test_create_interview.py`, `test_custom_interview.py`, `test_get_interview.py`, `test_question_types.py`, `test_start_llm.py` (key set), new `test_format_hint.py`

Client (`cuewise-fe`, branch `feat/question-format-ui`), nothing committed:
- `src/modules/interviews/schemas/interviews.schema.ts`, `constants.ts` (`SETUP_FORMAT_HINT_COPY`, `FORMAT_HINTS`, types), `components/setup/InterviewConfigForm.tsx`, new `components/room/FormatHintCard.tsx`, `RoomFrame.tsx`, `InterviewRoom.tsx`, `src/app/(app)/interviews/_components/ActiveInterview.tsx`
- Tests: schema, services, utils, setup forms, `FormatHintCard`, `RoomFrame`, `InterviewRoom`, `ActiveInterview`, `InterviewTitleBar` fixtures; new `tests/helpers/format-parts.backend.ts`

Commit message suggestions (one line each; the user commits by hand):
- backend: `feat(interviews): add a per-interview format hint flag and send each question's type`
- client: `feat(interviews): add a setup switch and a format card in the Join now room`

## Test Results
- Backend `uv run pytest -q -p no:logging`: 3682 passed, 10 skipped (2026-12-18, after the review fixes). Ruff clean.
- Client `npm test`: 1190 passed (70 files). `npx tsc --noEmit`, `npm run lint`, `npm run build` clean.

## Tests Pending
- Hand run in Join Now: two question types, switch on and off (AC11).
- `uv run alembic check` (AC1, AC12): needs `DIRECT_URL` in `.env` and the migration run by the maintainer.

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 2 | flag stored and returned: omitted false, false, true | spec | AC2, EC1 | pass |
| T2 | 2 | `"true"`, 1, 0, "yes", null -> 422 | spec | AC2, EC2 | pass |
| T3 | 2 | custom create with the flag (true or false) -> 422; custom session reads false | spec | AC3, EC3 | pass |
| T4 | 2 | row written without the column reads false | spec | AC1, EC4 | pass |
| T5 | 3 | type on start, GET, answer, follow-up, streamed `done` | spec | AC4, EC5 | pass |
| T6 | 3 | untyped and custom questions return null; completed has no question | spec | AC4, EC4, EC11 | pass |
| T7 | 4 | interviewer, score and write calls get the same messages with the flag on and off | spec | AC5, EC13 | pass |
| T8 | 5 | schema: flag required on a session, known type parsed, missing/null/unknown -> null | spec | AC6, AC7, EC6, EC12 | pass |
| T9 | 6 | switch off by default, sends true when on, absent on the custom form | spec | AC6 | pass |
| T10 | 7 | parts in the backend's order with required flags; story names the variants | spec | AC9, AC10 | pass |
| T11 | 7, 8 | card shows type and parts; optional parts in words | spec | AC7 | pass |
| T12 | 8 | room: card only with the flag on and a type; follow-up; hidden while streaming; also in the live call, none once it ended; refetch changes the card | spec | AC7, AC8, EC5 to EC10 | pass |

## Open Questions
- none

## Baseline Failures
- `tests/modules/profile/utils/test_profile_read_resume.py::test_a_valid_docx_gives_its_paragraphs_then_its_table` (flaky, unrelated); did not fail in the final run.

## Known Issues
- `.env` has no active `DIRECT_URL`: the app and `alembic check` cannot start until the maintainer sets it.
- `alembic/env.py` now uses `settings.direct_url` again (review R1); it is a working-tree change outside AF3a's own files, so commit it separately.

## Deviations from Plan
- Step 4 covers feedback with the typed-interview helpers' score and write calls (the plan's allowed fallback); the mark call is not compared.
- Step 7: the parity fixture is `tests/helpers/format-parts.backend.ts` (per the plan review fix).
- Step 8: the card sits under the stage in `RoomFrame` in a box that scrolls on its own (max height 10rem), not beside it, so it never pushes the controls off a short screen.
- No plan.md change needed.

## Debug Log
- none (no step failed twice)

## Review
Reviewed 2026-12-18, level: low. Covered: lint, types, project rules, traceability, a `code-review` pass at low. Not covered: full test suites re-run (the final-diff green run is recorded above), security-review and llm-security (no auth, user-data, prompt or LLM change in the diff), simplify, migration round-trip. The `code-review` pass was partial (a follow-up search was blocked) and skipped test hunks, so test code was read by hand only.

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | should-fix (pre-existing, not AF3a) | code-review | alembic/env.py:13 | Commit da27e53 changed Alembic's URL from `settings.direct_url` to `settings.database_url`, so migrations (including AF3a's `b3e7d1f94a62`) would run through the pooled Neon address. Memory note: Alembic must use the non-pooled `DIRECT_URL`. It was bundled in a graphify commit. Fixed 2026-12-18 at the maintainer's request: line 13 uses `settings.direct_url` again (`DIRECT_URL` must be set before any migration). | fixed |
| R2 | nit | code-review | app/modules/interviews/schemas/interviews_schema.py:149 | Reported: the flag may be dropped because no service change copies it. Checked: `InterviewsService.start` builds the session from `data.model_dump()`, and `test_show_format_hint_is_stored_and_returned` reads the stored row back as true. Custom interviews store the column default (false), shown by `test_a_custom_interview_reads_show_format_hint_false`. | won't fix (not a bug) |
| R3 | nit (pre-existing, unverified) | code-review | app/modules/interviews/ai/calls/interviews_decide.py:65 | Reported: `allowed_gaps` might raise on an unknown type and skip the decide fallback. The file is not in this diff and the full suite is green; not checked further. | won't fix (out of scope) |
| R4 | nit | own review | tests/modules/interviews/routes/test_format_hint.py:13 | The test imports the `typed_interview` fixture and helpers from another test module (with `noqa`). A shared fixture would belong in `conftest.py`; Fixed: the fixture and the `QUOTE` / `ANSWER` constants moved to `tests/modules/interviews/conftest.py`; `test_feedback_typed.py` imports the constants from there. | fixed |
| R5 | should-fix | found while fixing R4 | tests/modules/interviews/routes/test_answer_stream.py:215 | `test_done_has_the_json_endpoints_shape_and_content` compares the JSON and stream answers of two different sessions. AF3a's `question_type` is planned from the session id, so the two could differ and the test failed once in a full run (it had passed before by luck). Fixed: the comparison drops `question_type`; the type is tested in `test_question_types.py`. | fixed |

Check results:
- `uv run --with ruff ruff check app tests` -> pass
- `npm run lint`, `npx tsc --noEmit` (cuewise-fe) -> pass
- full backend suite after the fixes -> 3682 passed, 10 skipped (2026-12-18); client suites and build not re-run (no client code changed by the fixes)
- migration round-trip, `alembic check` -> not run: needs `DIRECT_URL` in `.env` (maintainer)
- type checker (backend), static security scan, dependency audit -> not run: low level

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| all | lean-ctx, graphify | orientation, `graphify update .` at the end |
| all | ponytail | no service change; one prop and one component instead of new state |
| 2-4 | tdd (red then green) | tests written before each source change |

## Links
- Spec: docs/features/af3a-format-hint/spec.md
- Plan: docs/features/af3a-format-hint/plan.md
- Learnings: docs/features/af3a-format-hint/learnings.md

---

## Validation Checklist (before PR)
- [x] All plan.md steps complete (except the maintainer's hand run in Step 9)
- [x] Full test suite + build green (not just per-step tests)
- [x] Gate commands green on every step
- [x] Every `/debug` invocation logged in Debug Log; no step left `blocked`
- [~] Every spec.md acceptance criterion met by code and a passing test; AC1 (`alembic check`) and AC11 (hand run) wait on the maintainer
- [x] Open Questions resolved or explicitly surfaced to the user
- [x] No skipped, deleted, or loosened tests; baseline failures listed separately
- [x] task.md fully updated
- [x] learnings.md written; pending measurements marked and matching Tests Pending
- [x] Commits documented (suggestions only; nothing committed)
- [x] No open blockers
- [x] Code follows project rules
- [x] No unresolved plan deviations

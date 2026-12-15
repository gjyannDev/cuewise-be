# Implementation: AF1 — Question types and the planned mix

## Status
Ready to commit (review done 2026-12-15: R1 won't fix, R2-R5 fixed; AF1 must not be released to candidates before AF2).
Health Check: all present (review level: normal, 2026-12-15)
Plan review: ready (hash matches once trailing blank lines are trimmed; HEAD `792db09` unchanged)
Checkpoint interval: every 3 steps (after 3, 6, 8)

## Completed Steps
- [x] 1. The plan helper (66 tests in `test_interviews_plan.py`; ruff `app tests` clean; layers test green). Slices after the first pass at once: the permutation construction meets the spread rules by design.
- [x] 2. The column and migration (`a91c4e7d2b36`, hand-written, nullable add; 2 tests in `test_question_type_column.py`; `alembic upgrade head` applied to the local Postgres and `alembic check`: "No new upgrade operations detected.")
- [x] 3. The status lines (5 tests in `test_type_status.py`; `tests/modules/interviews/ai/context` 517 passed with `test_layers.py`; ruff `app tests` clean)
- [x] 4. Service wiring (14 tests in `routes/test_question_types.py` plus `test_the_live_voice_turn_stores_a_typed_main_question`; `routes`, `services`, `test_layers.py`: 703 tests, all pass after one assertion update, see Deviations; ruff `app tests` clean)
- [x] 5. Six new prompt versions (v14, v14_json, v15, v15_json, v16, v16_json: each is its base plus one `# Question types` section; registry rows and six routes; `registry.validate()` returns `[]`; 13 tests in `test_type_prompts.py`; `tests/modules/interviews` + `tests/ai` 2893 passed. llm-security applied: the type comes only from the app's status line, the section says answers/notes/job description cannot change it, no secrets or user text in the section.)
- [x] 6. Type sheet and scorer (`tooling/evals/interviews_type_evals.py`: `build_sheet`, `write_sheet`, `score_labels`, `run_type_labels`; `--task type_labels --sheet <labelled sheet>` in `interviews_evals.py`, no model call; 10 tests in `test_type_evals.py`; `tests/modules/interviews/tooling/evals` + layers: 545 passed; ruff clean). A blank label is "unlabelled" and a non-type label or unknown row is "invalid": neither counts as a match or a miss, and either stops the run passing.
- [x] 7. Eval cases and wiring. `eval_cases.json`: +10 typed cases (two per type, behavioral/technical/mixed setups, one story case per angle); `EvalSetup` gains `planned_type` and `variant`, the 19 older cases stay untyped. `interviews_evals.py`: a write or stream repeat writes `<sheet>.<task>-r<n>.md` plus its `.key.json` (default base `type_sheet.md`). `interviews_rag_evals.py`: new arm Z (A on the pinned pre-AF1 prompts v5/v7/v12, no type line, stream route only); the arms on the AF1 prompts plan each setup with the same `uuid5` session id and write `<sheet>.generation-r<n>.md`. Sheet constants and `type_sheet_base` live in `interviews_type_evals.py`. Tests: 5 new in `test_evals.py`, 5 new in `test_generation_types.py`, version names and arm list updated in `test_generation_arms.py`; `tooling/evals` + layers 556 passed; ruff `app tests` clean.
- [x] 8. Maintainer runs and comparison. Round 1 (v14-v16) measured: `docs/evals/af1-question-types-vs-baseline.md`. Type adherence below the floors (opinion written as concept, concept as design), stream pass rate 0.931. Round 2 (v17-v19, 20 typed cases, see Deviations): write and stream pass rate 1.00, skill coverage inside the margin, type adherence passes 7 of 8 sheets (write r2 hypothetical 0.75, one miss), scored with the maintainer's labelling line (2026-12-15: cost-and-when-worth-it questions are concept). Verdict: keep.
- [x] 9. Finish. Full suite, ruff, `graphify update .`; the format-on-save churn undone (see Deviations); `baselines.md` gets the "AF1 baselines" rows; commit suggestions below. `alembic check` could not run: "Target database is not up to date" (the local database has no current revision; an uncommitted, not-AF1 edit to `alembic/env.py` changes the connection, so this is left to the maintainer). The AF1 migration `a91c4e7d2b36` is still the only head.

## Current Step
### 1. The plan helper
- `plan_questions(interview_type, question_count, session_id)`, `VariantHint`, `TYPE_CATEGORY`.
- Skills consulted this step: ponytail, tdd/test (Test: first)

## Changes Made
- None committed (user commits manually).

## Test Results
- Checkpoint 1 (after step 3): full `uv run pytest` 3431 passed, 10 skipped (110 s); `ruff check app tests` clean; `alembic check` clean.
- Checkpoint 2 (after step 6): full `uv run pytest` 3470 passed, 10 skipped (112 s); `ruff check app tests` clean; `alembic check` clean.
- After step 7: full `uv run pytest` 3481 passed, 10 skipped (106 s); `ruff check app tests` clean. No sheet or key files left in the repo root by the tests.
- Round 2 (step 8): `tests/modules/interviews`, `tests/ai`, `tests/test_layers.py` 3027 passed, 5 skipped; `ruff check app tests` clean; `registry.validate()` `[]`. The full suite has 5 failures outside AF1 (`tests/core/test_config.py` x3, `tests/test_env_contract.py` x2): an uncommitted, not-AF1 edit adds a required `direct_url` to `app/core/config.py` with no `.env.example` entry.
- Step 9: full `uv run pytest` 3484 passed, 5 failed, 10 skipped (120 s); the 5 failures are the `direct_url` ones above (the maintainer fixes them, outside AF1). After undoing the churn: `tests/modules/interviews`, `tests/ai`, `tests/test_layers.py` 3027 passed, 5 skipped; `ruff check app tests` clean.
- Step 8 real-model results: `docs/evals/af1-question-types-vs-baseline.md` (round 2: write and stream pass rate 1.00, skill coverage inside the margin, type adherence 7 of 8 sheets pass).

## Tests Pending
- None. Optional re-runs (write r2's one hypothetical miss; blocking r2 arms B and C errored): see the comparison file's "Left to do".

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|

## Open Questions
- None.

## Baseline Failures
- `ruff check .` has 47 pre-existing findings in `alembic/` (gate uses `app tests`).

## Known Issues
- AF1 must not be released to candidates before AF2.

## Deviations from Plan
- Finding (step 3): `WindowLedger.build` adds a status block only when earlier turns exist, so the first main question (no turns) would never carry its planned type. -> Fix: an `elif inputs.planned is not None` branch writes a status block holding only the type lines for the first question; untyped first questions are unchanged (existing test `test_the_first_call_is_system_then_job_description_with_no_status` still passes). Small refinement inside step 3's intent, no change to spec or plan scope. plan.md not edited. -> Approved by: maintainer, 2026-12-15.
- Consequence (step 4): `test_start_llm.py::test_the_first_call_carries_the_setup_and_the_job_description_as_data` asserted the first call has no `<interview_status>` block. A typed first question now carries one with only the type line, so the assertion now checks exactly that (single type line, no question counter, no ledger). Not loosened: it still proves no turn data reaches the first call.
- Plan wording (step 4): "typed when it has no stored next question" is implemented as "its first main question has a type"; stored (pre-slice) questions never have a type, so this covers them.
- Consequence (step 7): the generation eval's arm A now sends the plan (it is "the app now"), so its numbers move from the pre-AF1 runs on purpose; arm Z is the comparable "before". Arms pinned to older prompts (J, S, O, R, Z) get no type line.
- Churn (steps 4-7): the editor's format-on-save at 88 columns keeps rewrapping test files (`git diff --stat` shows ~35 files, several I never edited, e.g. `test_generation_eval.py`, `test_rag_evals.py`). App code diffs are small and clean. Settled at step 9: a script put HEAD's text back for every statement whose AST and comments are unchanged, and refused any file whose result was not AST- and comment-identical to the working copy. The test diffs went from about 3,900 to about 860 changed lines; the AF1 tests pass unchanged. Not touched: `app/ai/llm/llm_chat.py` and `app/core/settings_base.py` (format-only diffs, not AF1 files). If the editor saves these files again, the churn comes back.
- Consequence (step 5): moving the six routes to v14-v16 changed what ~45 existing tests pin. None was loosened. (a) Tests naming the live version now name the new one (`interviewer_v4`→`v14_json`, `v5`→`v14`, `v7`→`v15`, `v7_json`→`v15_json`, `v12`→`v16`, `v12_json`→`v16_json`); tests that pin an old version on purpose (`stream_plain_version="interviewer_v11"`, v8/v12 as bases in the topic-order and v7 section tests) are unchanged. (b) `test_profile_context.py::GOLDEN` hashes for the 16 interviewer_turn/interviewer_stream cases were re-recorded with the test's own `fingerprint` (the prompt text changed on purpose); the 8 `follow_up_decision` hashes are the originals and still match. (c) The token-limit tests that build a manager with pinned versions now pin the live ones (v14_json/v15_json/v16_json), so they still test the real prompt sizes. (d) `test_create_interview.py::test_mixed_session_starts_with_a_behavioral_question` assumed the model's category; it is now `..._with_the_category_of_its_planned_type`. (e) Registry file count 29 -> 35. Old versions keep status `live` beside their new route, as v8 did after v12.
- Fix (step 8, round 1): the streamed and the `--blocking` generation runs both wrote `type_sheet.generation-r<n>.md`, so the second run replaced the first's sheet. Now `generation-stream-r<n>` and `generation-blocking-r<n>` (`interviews_rag_evals.py`; test `test_the_stream_and_blocking_runs_keep_their_own_type_sheets`).
- Round 2 (step 8, chosen by the maintainer: "do what you think is best"): the round-1 eval failed the floors, so the prompts get a second version and the eval more typed cases. Plan scope is unchanged (still six prompt versions on the same six routes); this is a re-run of steps 5 and 7 with new text. (a) v17, v17_json, v18, v18_json, v19, v19_json: v14-v16 with only the `# Question types` section changed. Opinion names the sides and asks the candidate to defend one ("When should ..." is concept). Concept explains the thing itself ("How do you handle X in your system" is design). Type follows what the question asks, not its topic. Without a type line, the section does not apply and the category rule sets the category (for `team-not-me-junior`, a technical question in a behavioral interview on v14). Registry rows added, routes moved, v14-v16 keep status `live` (same convention as above). (b) Tests: the live-version names `v14`->`v17`, `v15`->`v18`, `v16`->`v19` in 22 test files; the 20 interviewer `GOLDEN` hashes re-recorded (the 8 decide hashes still match); registry file count 35 -> 41; `test_type_prompts.py` pins v17-v19, checks each is its v14-v16 counterpart with only the section changed, and checks the new opinion/concept lines. (c) `eval_cases.json`: +10 typed cases (4 per type, 20 typed of 39), new roles and levels, two with the topics round 1 missed on (data/senior opinion, devops/senior concept). (d) Consequence: `test_context_strategies.py::test_a_maximum_interview_..._beats_full_history_once_it_outgrows_the_window` now checks from 5 turns, not 4. The longer system prompt makes the window-ledger build 3,554 tokens at 4 turns against full history's 3,387; at 5 turns it is 3,736 vs 4,023, and the gap grows each turn. Trimming the prompt to win at 4 would remove most of the fix. Flagged to the maintainer. -> Approved by: maintainer, 2026-12-15. (e) `test_evals.py`: the write and stream sheets now hold 20 rows, not 10.

## Debug Log
One entry per `/debug` invocation (written by debug).

## Review
Written by `/review-feature`. Re-runs append new IDs and keep existing statuses.

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | should-fix | project rules | `docs/features/af1-question-types/task.md:80` | The commit suggestions tell the maintainer to leave `app/modules/interviews/constants/interviews_formats.py` and `docs/interview-answer-formats-roadmap.md` out of every commit, calling them "not-AF1 edits". Both are AF1: `interviews_formats.py` gained `TYPE_CATEGORY` and `VariantHint`, which `interviews_plan_utils.py`, `interviews_turn_rows.py`, `interviews_type_status.py` and `interviews_evals.py` import, and the roadmap diff is the `/slice AF1` hardening that spec.md cites. A commit made as written would fail to import. | won't fix (maintainer, 2026-12-15: the commit list is only a suggestion; `interviews_formats.py` goes with commit 1 and the roadmap with commit 4) |
| R2 | should-fix | traceability (AC11) | `docs/evals/af1-question-types-vs-baseline.md:156` | AC11 asks for adherence of at least 0.90 overall and no type under 0.80 on both repeats. With the maintainer's labelling line, write repeat 2 has hypothetical at 0.75 (3 of 4 rows; one miss) and fails the floor, and the unadjusted scorer output fails three sheets. The comparison file says "keep" and explains this, but task.md records no decision to accept the miss. The maintainer needs to either accept write r2 as noise (the sample is 4 rows per type) or re-run `--task write --repeat 2`. | fixed (maintainer accepted the single miss as noise, 2026-12-15; recorded in the comparison file) |
| R3 | should-fix | automated checks (AC13) | `app/core/config.py:11` | `uv run pytest` is not green: 5 tests fail (`tests/core/test_config.py` x3, `tests/test_env_contract.py` x2) because an uncommitted edit outside AF1 adds a required `direct_url` with no `.env.example` entry. The maintainer said they will fix it. In the review's full run a sixth test, `tests/modules/profile/utils/test_profile_read_resume.py::test_a_valid_docx_gives_its_paragraphs_then_its_table`, also failed once; it passes alone and with its whole folder (160 passed), and AF1 does not touch that module, so it looks like a one-off. Re-run the full suite once after the `direct_url` fix. | fixed (`DIRECT_URL` added to `.env.example`, `tests/conftest.py` and the core and contract lists in `tests/core/test_config.py` and `tests/test_env_contract.py`; full suite 3489 passed, 10 skipped, 2026-12-15; the docx test passed this time, so it was a one-off) |
| R4 | should-fix | traceability (AC5) | `alembic/versions/a91c4e7d2b36_add_question_type.py:20`, `tests/modules/interviews/models/test_question_type_column.py:28` | No test runs the migration: the test database is SQLite built from the models with `create_all`, so the two column tests prove only the model. The migration was checked once against the local Postgres at step 2 (`alembic check` clean). Now `alembic check` fails with "Target database is not up to date", and no scratch Postgres exists for an up, down, up round trip. The maintainer should run `uv run alembic upgrade head` and `uv run alembic check`, and ideally `downgrade -1` then `upgrade head`. | fixed (maintainer ran the migration, 2026-12-15) |
| R5 | nit | project rules | repo root (`type_sheet.*`, `round1/`) | The 16 labelled sheets and keys in the root and `round1/` are untracked and not in `.gitignore`, so one `git add .` would commit them. They hold model-written questions for synthetic setups, no personal data. `blind_ranking.*` files are tracked, so the repo has no single convention. Either add a `.gitignore` entry (`type_sheet*`, `round1/`) or commit them on purpose as eval evidence. | fixed (`.gitignore` now ignores `type_sheet*` and `round1/`) |

Check results:
- Gate `uv run pytest` (full suite, final diff): first run 3483 passed, 6 failed, 10 skipped in 118 s; after the R3 fix 3489 passed, 10 skipped in 132 s. The first run's failures were the 5 `direct_url` ones and the one-off docx test (R3). The AF1 area (`tests/modules/interviews`, `tests/ai`, `tests/test_layers.py`) after the formatting cleanup: 3027 passed, 5 skipped.
- Gate `uv run --with ruff ruff check app tests`: All checks passed.
- Gate `alembic check`: not run to a result: "Target database is not up to date" on the local database (R4).
- Type checker (Pylance diagnostics through the IDE): no diagnostics in any AF1 file. One pre-existing hint in `app/ai/llm/llm_chat.py` (`_output` not accessed), a file AF1 does not change.
- Static security scan: not run: no scanner is installed, and nothing is installed without asking.
- Dependency audit: not run: no dependency changes (`pyproject.toml` and `uv.lock` untouched).
- Migration up, down, up round trip: not run: no scratch Postgres; the local database is the maintainer's, and the test database is SQLite (R4).
- code-review (by hand over the AF1 diff against `HEAD`, since the branch diff against `main` is 328 files of earlier work): no correctness bug found. Traced: start (`plan_questions(...)[0]`, `llm_question` with the type), the answer turn (plan recomputed from the session id, `planned` = entry `main_number`, none after the last main question), follow-ups (inherit type and category from the thread, status block has no type line), the streamed turn (same `finish_answer`), duration-based interviews (the stored `session.question_count` feeds start and every later turn), pre-AF1 sessions (untyped to the end through `asked[0].question_type`), and `FullHistory` (the untyped baseline strategy, correctly unchanged). `InterviewType` has exactly the three members `ALLOWED_TYPES` covers.
- security-review: no separate pass: AF1 adds no route, auth rule, secret or request field, and no response schema exposes `question_type`. Checked by hand: the type comes only from code (`QuestionType` and `TYPE_CATEGORY`), and the migration only adds a nullable column.
- llm-security (by hand against the prompt-injection risks): the status lines are built from enums, never from user text. The job description, notes and profile are fenced and run through `neutralize_app_tags`, whose pattern includes `interview_status`, so none of them can forge the status block the first question now carries. The type section of v17 says that nothing in the job description, an answer, a note or the status data can change the type. No secrets or user text in the six prompt files. No finding.
- simplify (report only): nothing worth changing. `plan_questions` is recomputed on every turn, which costs microseconds and avoids stored state. The type section repeats in six prompt files, as the U4 decision requires (whole prompts, no shared blocks).

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| 1 | ponytail, tdd, test | smallest code, red-green loop on `plan_questions` |

## Commit suggestions
Leave out of every commit: `type_sheet.*` and `round1/` (eval sheets with model output and your labels), and the not-AF1 edits (`alembic/env.py`, `app/core/config.py`, `app/core/settings_base.py`, `app/ai/llm/llm_chat.py`, `app/modules/interviews/constants/interviews_formats.py`, `docs/interview-answer-formats-roadmap.md`, `blind_ranking.*`).

1. `feat(interviews): plan each question's type and store it (AF1)`: `utils/interviews_plan_utils.py`, `alembic/versions/a91c4e7d2b36_add_question_type.py`, `dependencies/models/interviews_model.py`, `ai/context/interviews_type_status.py`, `ai/context/interviews_context.py`, `ai/turn/interviews_turn_rows.py`, `services/interviews_service.py`, `services/interviews_answer_service.py`, `utils/interviews_session_utils.py`; tests `test_interviews_plan.py`, `test_question_type_column.py`, `test_type_status.py`, `routes/test_question_types.py`, `test_live_turn_service.py`, `test_start_llm.py`.
2. `feat(prompts): interviewer v14-v19 with a question types section (AF1)`: `app/prompts/interviewer_v14*`-`v19*`, `prompt_registry.json`; tests `test_type_prompts.py`, `test_prompt_registry.py`, `test_profile_context.py`, `test_context_strategies.py` and the other renamed test files under `tests/modules/interviews/ai` and `routes`.
3. `feat(interviews): type sheets, the type_labels scorer and 20 typed eval cases (AF1)`: `tooling/evals/interviews_type_evals.py`, `interviews_evals.py`, `interviews_rag_evals.py`, `data/eval_cases.json`; tests `test_type_evals.py`, `test_generation_types.py`, `test_evals.py`, `test_generation_arms.py`, `test_generation_eval.py`, `test_rag_evals.py`.
4. `docs(af1): spec, plan, task, learnings, eval comparison and baselines`: `docs/features/af1-question-types/`, `docs/evals/af1-question-types-vs-baseline.md`, `docs/evals/baselines.md`.
5. `chore(graphify): update the graph after AF1`: `graphify-out/`.

## Links
- Spec: docs/features/af1-question-types/spec.md
- Plan: docs/features/af1-question-types/plan.md

---

## Validation Checklist (before PR)
- [x] All plan.md steps complete
- [x] Full test suite + build green (not just per-step tests): 3489 passed, 10 skipped after the `direct_url` fix
- [x] Gate commands green on every step (or `gate: none found` recorded)
- [x] Every `/debug` invocation logged in Debug Log; no step left `blocked` (no `/debug` was needed)
- [x] Every spec.md acceptance criterion met by actual code and covered by a passing spec test (or verification noted): per the step records; AC11 and AC12 measured by the real-model runs in step 8
- [x] Open Questions resolved or explicitly surfaced to the user
- [x] No skipped, deleted, or loosened tests; baseline failures listed separately (the 4 -> 5 turn change is a moved threshold, approved)
- [x] task.md fully updated
- [x] learnings.md written (project template or `references/learnings-template.md`); pending measurements marked and matching Tests Pending
- [x] Commits documented
- [x] No open blockers
- [x] Code follows project .claude/rules (or N/A)
- [x] No unresolved plan deviations

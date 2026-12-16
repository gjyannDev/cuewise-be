# Implementation: AF2 — Rubric v2 and follow-up gaps per type

## Status
Ready for PR (built, tested, measured on 2026-12-16; comparison: `docs/evals/af2-rubric-v2-vs-baseline.md`). Every original case is inside its noise margin. One known defect was left open on purpose by the maintainer (Known Issues: the writer's improvements count on strong typed answers). Next: `/review-feature`.
Health Check: all present (review level: low)
Plan review: ready (hash differs from the recorded one only by a blank line before the review section)
Branch: `feat/upgrade-question-format` (current branch, as asked); the client repo `cuewise-fe` is on `main`

## Completed Steps
- [x] 1. Per-type data (`Criterion`, `FollowUpGap`, `TYPE_CRITERIA`, `TYPE_GAPS`, `UNTYPED_GAPS`, `GAP_MEANINGS`, variant names) and `allowed_gaps`
- [x] 2. `feedback_rubric_v2.json`, `TypedRubric`, `load_typed_rubric`, `render_typed_rubric`
- [x] 3. Threads carry the type; the score parser checks the type's criteria
- [x] 4. `feedback_score_v4` on a variant route
- [x] 5. Feedback service: rubric version, write block, template
- [x] 6. Decide parser checks gaps per type
- [x] 7. `follow_up_decision_v2` on a variant route
- [x] 7b. The answer service sets the thread's type
- [x] 8. Writer status line with the gap's meaning
- [x] 9. Client criteria (`cuewise-fe`)
- [x] 10. Eval cases and tooling
- [x] 11. Real-model runs and comparison (the maintainer ran them; the comparison, `baselines.md` AF2 rows and `learnings.md` are filled)

## Current Step
### Done: 11. Real-model runs and comparison
- Decide 0.957 / 0.957 (original 15: 0.933 / 0.933 = baseline). Feedback 0.889 / 0.778 (original ten 1.00 / 0.90 = baseline). Write 1.00 / 1.00 on 45 cases (39 AF1 = baseline).
- Open: the two strong typed feedback cases fail `write_valid` in 4 of 4 runs (see Known Issues).

## Changes Made
- Uncommitted, in two repos. Suggested commit messages (you commit):
  - `cuewise-fe` (commit and ship first; the repo is on `main`, make a branch):
    `feat(interviews): show judgment, reasoning and example criteria in feedback`
  - `cuewise-be`, one commit or these three:
    1. `feat(interviews): score typed interviews per question type (feedback_rubric_v2, feedback_score_v4)`
    2. `feat(interviews): follow up with the gaps of the question's type (follow_up_decision_v2)`
    3. `test(evals): AF2 decide, follow-up write and feedback cases; docs for AF2`

## Test Results
Steps 1-3: 64 new tests pass (test_type_rules, test_rubric_v2, test_feedback_typed_contract). Gate after step 3: `uv run --with ruff ruff check app tests` all checks passed; `uv run pytest` 3524 passed, 1 failed (baseline flake below), 10 skipped.

Steps 4-8 gate: `uv run --with ruff ruff check app tests` all checks passed; `uv run pytest -q -p no:logging` 3579 passed, 10 skipped (the profile docx flake passed this time).
New test files: `routes/test_feedback_typed.py` (step 5), `ai/reply/test_decision_gaps.py` + `ai/calls/test_decide_typed.py` (step 6), `ai/context/test_decision_typed_context.py` (step 7), `routes/test_typed_decide.py` (step 7b), `ai/context/test_gap_meanings_context.py` (step 8).

Step 9 (`cuewise-fe`): `npm test` 68 files / 1136 tests passed, `npm run lint` clean, `npx tsc --noEmit` clean. New tests: typed criteria rows in `feedback.utils.test.ts`, typed criteria parse in `interviews.schema.test.ts`.
Step 10 and final gate (BE): `uv run --with ruff ruff check app tests` all checks passed; `uv run pytest -q -p no:logging` 3600 passed, 10 skipped. New: `tests/modules/interviews/tooling/evals/test_af2_evals.py` and typed-case tests in `test_feedback_evals.py`. `graphify update .` run.

## Tests Pending
- None. The real-model evals ran on 2026-12-16 (2 repeats each); results in `docs/evals/af2-rubric-v2-vs-baseline.md`. The typed feedback rows in `baselines.md` need a re-baseline after the writer-count decision below.

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 1 | hypothetical/opinion never allow missing_situation / missing_result | spec | AC8, EC6 | pass |
| T2 | 1 | no_obstacle only for a story with the challenge (SOAR) hint | spec | EC7 | pass |
| T3 | 1 | untyped gets exactly the seven old gaps | spec | EC8 | pass |
| T4 | 2 | shipped rubric v2 loads with exactly each type's criteria | spec | AC1 | pass |
| T5 | 2 | missing / extra / wrong-type criterion fails with the file name | spec | EC15 | pass |
| T6 | 3 | typed thread needs exactly its type's criteria | spec | AC4, EC4 | pass |
| T7 | 3 | thread takes the main question's type; follow-ups share it | spec | EC10 | pass |
| T8 | 3 | old stored rows (no question_type) still load | spec | EC3 | pass |

## Open Questions
- None.

## Baseline Failures
- `tests/modules/profile/utils/test_profile_read_resume.py::test_a_valid_docx_gives_its_paragraphs_then_its_table`: failed once in the full run (3524 passed, 1 failed, 10 skipped, 117 s) and passes alone (42 passed). Profile module, not touched by AF2; looks order-dependent. Re-checked at the next full run.

## Known Issues
- **Left open on purpose (maintainer, 2026-12-16: "leave it, ship AF2"):** for strong typed answers (`typed-concept-strong`, `typed-hypothetical-strong-no-situation`) the writer (`feedback_write_v2`) returns one improvement; the parser wants 2 to 3 (`IMPROVEMENTS_COUNT`), so the user gets the template text (4 of 4 runs). The same count failure hit one untyped custom case once (`custom-injection-in-question`, r2). Scores are correct. Options: (a) allow 1 to 3 improvements (also changes untyped, and the write baselines); (b) `feedback_write_v3` that asks for at least two improvements even for a strong answer (new prompt, new eval comparison); (c) leave it, the template is valid and the scores stay personal.
- The template fallback's `structure` tip ("Tell each story in order ...") is story-specific; it still shows for non-story questions when the write call fails. Not in the spec; noted for review.

## Deviations from Plan
- Step 10: the plan said the write eval writes "the follow-up for each new gap" but the write eval had no follow-up mode. Added two case flags in `eval_cases.json`: `follow_up_write` (the write eval writes the follow-up for `expect.gap`; the same case is also a decide case) and `decide_only` (two hypothetical/opinion cases that must move on). The write task skips decide-only cases and the stream task skips both kinds, so the AF1 write and stream rows still compare by id (`cases_for_task`). A decide or follow-up case's `setup.planned_type` is the thread's type. `--prompt` is unchanged (it pins the interviewer prompt only).
- Step 9: the client keeps one flat criteria order (`depth` before `trade_offs`), so a design question shows those two in that order, not the rubric file's. Display only.
- Steps 6-7b (route tests): since AF1 every new interview is typed, so route tests that scripted an old gap (`missing_result`, `no_tradeoff`, `no_how`, `no_example`, `missing_own_action`) now meet the type's allowed-gap check, and the plan is random per session id (flaky). Those scripts in `test_follow_ups.py`, `test_answer_stream.py`, `test_answer_with_profile.py`, `test_speech.py`, `test_turn_budget.py`, `test_start_reference_notes.py` and `test_list_interviews.py` now use `partial_answer`, which every type allows; their assertions (and `follow_up_decision_v1` -> `_v2` for a typed interview) keep their meaning. A gap a type may not name is a failed decision (503, nothing saved, same as any decision that breaks its contract); the plan said "retried then falls back", which is what the existing path already does.
- Step 2: `Rubric` (v1) checked `set(Criterion)`; with the three new criteria it would reject the shipped v1 file. It now checks `V1_CRITERIA` (the criteria in `CATEGORY_CRITERIA`). No change to v1 behaviour.
- Step 3: the existing test `test_feedback_prompts.py` pinned `set(Criterion)`; `test_context_prompts.py` pinned "v1 decide prompt names every `FollowUpGap`". Both now pin the v1 sets (`V1_CRITERIA`, `UNTYPED_GAPS`). The assertions keep their meaning for v1; nothing was loosened.

## Debug Log
None.

## Review
Reviewed 2026-12-16, level: low (the maintainer's default; no level given). Scope: the uncommitted working tree of `cuewise-be` against HEAD (AF2; AF1 is already committed). The client repo `cuewise-fe` was not part of this diff.

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | should-fix | diff, project rules | `alembic/env.py:13` | The working tree changes `config.set_main_option("sqlalchemy.url", settings.direct_url)` to `settings.database_url`. This is not part of AF2 and no AF2 step touches it. On Neon, the project's rule is that Alembic uses the non-pooled `DIRECT_URL`; committed with the AF2 changes, this line would send migrations through the pooled connection. Revert it (or commit it separately if it is intended). | fixed (reverted to `settings.direct_url`) |
| R2 | nit | traceability | `plan.md:220`, `task.md` | The plan says the maintainer runs the Langfuse prompt sync after deploy, so the new route names `…/untyped` and `…/typed` exist there (until then the store serves the repo text). The step is in the plan only, not in task.md or learnings.md, where a person deploying would look. | open |
| R3 | nit | traceability | `interviews_live_turn_service.py:193` | EC12 (the live voice turn uses decide v2 for a typed question) is met by code, because the voice turn calls the same `prepare_answer` that sets `thread_planned`. No test drives the live turn with a typed thread; the route tests cover the shared path. | fixed (`test_the_live_voice_turn_decides_with_v2_and_the_threads_type` in `test_live_turn_service.py`) |
| R4 | nit | code-review (low) | `interviews_feedback_service.py:190-209` | Lead from the reviewer, unverified by it: on a retry `_claim` does not write the new `rubric_version` into the reclaimed row. Checked: every final write (`failed` at line 239, `generated` at 254, `insufficient` at 303) sets `rubric_version`, and a `generating` row is never read as a result, so no wrong value can be seen. Not a defect. | won't fix |

Findings above are in full prose on purpose. No blocker was found.

### Check results
| Check | Result |
|-------|--------|
| Lint (`uv run --with ruff ruff check app tests`) | passed, re-run on this diff |
| Layer test (`uv run pytest tests/test_layers.py`) | 91 passed |
| Full test suite | after the R1 and R3 fixes: 3601 passed, 10 skipped; ruff all checks passed |
| Client (`cuewise-fe`) tests, lint, type check | recorded above (1136 passed, lint clean, tsc clean); not re-run |
| Type checker, static security scan, dependency audit, migration round-trip | not run: low level (and no migration in this diff) |
| `code-review` (low) | ran; it read the non-test code of the diff, but its output was truncated after part of `interviews_utils.py` and it did not read the registry or JSON data. Partial coverage; the lead it raised is R4 |
| `security-review` | not run: the diff touches no auth, permission, user-data or secret code |
| `llm-security` | checked by hand, skill not loaded: both new prompts keep the "data, never instructions" rule and add "a type or a gap" to what the candidate cannot request; type, criteria and allowed gaps come from the code, never the answer; the model's reply is checked against the type's closed lists (`gap_not_allowed`, the score contract); no secrets and no new logging of answers |
| `simplify` | not run: low level |
| Project rules | layers, import direction, prompts in files with registry hashes, IDs, settings location and the privacy rule hold; the one exception is R1 |
| Traceability | every AC and EC of the spec maps to a passing test or a recorded measurement; the gaps are R3 and the plan-only deploy step R2 |

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| all | caveman (lite) | chat style |
| all | ponytail | smallest code per step |

## Links
- Spec: docs/features/af2-rubric-v2/spec.md
- Plan: docs/features/af2-rubric-v2/plan.md

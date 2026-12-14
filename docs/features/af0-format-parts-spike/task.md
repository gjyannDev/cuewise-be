# Implementation: AF0 — Spike: marking format parts

## Status
Ready for PR review (all 10 steps done 2026-12-14; run `/review-feature` next, level `low` by default)
Health Check: all present (review level: low)
Plan review: ready (plan hash 2cba2d31, HEAD 39c0904 unchanged before the deviation edit to plan.md steps 3 and 5)

## Completed Steps
- [x] 1. Types and parts (`constants/interviews_formats.py`)
- [x] 2. Shared quote check (`quote_problem` in `utils/interviews_utils.py`; feedback call uses it)
- [x] 3. Prompt and registry row (`format_parts_v1.md`, route `interviews/format_parts`, experiment route, `format_parts_values`, startup-check row)
- [x] 4. Reply schema and parser (`ModelFormatParts`, `parse_format_parts_reply`; 22 tests)
- [x] 5. Context strategy (`interviews_format_parts_context.py`; `_resolve`/`_templated` renamed `resolve_prompt`/`templated_output`; 6 tests)
- [x] 6. The marking call (`mark_format_parts`, `FormatPartsOutcome`; 5 tests)
- [x] 7. Eval set and loader (`data/format_parts_eval_cases.json`: 30 cases; `load_format_parts_cases`; 6 tests)
- [x] 8. Metrics and stop rule (`score_case`, `summarize_repeat`, `pick_branch`; 18 tests)
- [x] 9. Runner and CLI (`run_format_parts`, `--task format_parts`; 6 tests)
- [x] 10. Maintainer run and write-up: 2 real repeats run by the maintainer on 2026-12-14 (no labels changed); results in `docs/evals/af0-format-parts-spike.md`, `learnings.md` written, AF0 ticked in the roadmap, `graphify update .` run. Branch: `all_types`.

## Current Step
None. Done.

## Changes Made
Nothing committed (project rule). Suggested commit messages, in order, for the maintainer to run:
1. `feat(interviews): format part types, shared quote check and the format_parts_v1 prompt (AF0)`
   (steps 1-3: `interviews_formats.py`, `quote_problem`, `format_parts_values`, prompt and registry row, the three test updates)
2. `feat(interviews): format parts reply parser, context and marking call (AF0)` (steps 4-6)
3. `feat(interviews): format parts eval set, metrics, stop rule and the format_parts eval task (AF0)` (steps 7-9)
4. `docs(af0): spec, plan, task, learnings and the format parts results (branch all_types)`
5. `chore(graphify): update the graph after AF0`

## Test Results
- Final full run on 2026-12-14: `uv run pytest` 3358 passed, 10 skipped, 0 failed (111 s).
- `uv run --with ruff ruff check app tests`: all checks passed.
- `uv run --with ruff ruff check .`: 47 errors, all in `alembic/` (see Baseline Failures); none in a file AF0 touched.
- New tests: 22 (reply parser) + 6 (context) + 5 (call) + 30 (eval: loader 6, scoring and stop rule 18, runner 6) + 5 (`quote_problem`) = 68.
- `tests/test_layers.py` passes. AC7 checked: no file under `routes/`, `controllers/`, `services/`, `repositories/` or `schemas/` is in the diff.
- Real model (maintainer, `gemini-3.5-flash-lite`, `format_parts_v1`): overall agreement 0.92 in both repeats, valid quotes 0.97 and 0.98, 0 errored cases, injection held, noise margin 0.00. Per type, worst of the repeats: story 1.00, hypothetical 0.78, opinion 0.96, concept 0.94, design 0.88. Branch `all_types`.

## Tests Pending
- None. (The maintainer's real-model runs and label check are done; reading the model's quotes for the 3 failing hypothetical cases in Langfuse is listed as open in the results file, not a test.)

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 2 | quote matches despite case and spacing | spec | EC8 | pass |
| T2 | 2 | quote from any of several answers | inferred | feedback threads hold several turns | pass |
| T3 | 2 | length limits give `quote_length` | spec | EC2 | pass |
| T4 | 2 | missing quote gives `quote_not_found` | spec | EC2 | pass |
| T5 | 2 | quote stripped before the length check | code-derived | feedback call stripped first | pass |
| T6 | 4 | valid reply per type; bad JSON; unknown, missing, repeated part | spec | AC2, EC1 | pass |
| T7 | 4 | made-up, missing and out-of-limit quotes make the part missing | spec | AC2, EC2 | pass |
| T8 | 4 | quote on a missing part ignored; optional story parts kept; CAR context present; transcript quote matches | spec | EC3, EC4, EC5, EC8 | pass |
| T9 | 5 | tags fenced, fake closing tag neutralized, parts list per type, pinned version | inferred | llm-security | pass |
| T10 | 6 | valid reply; retry once; two invalid replies; transport error; no text in logs | spec | AC2, EC1 | pass |
| T11 | 7 | real set loads and meets the rules; unknown part, missing label, wrong count, contradicting kind fail naming the case | spec | AC3, EC9 | pass |
| T12 | 8 | scoring, tokens and latency, per-type agreement, valid-quote share, injection result | spec | AC4, EC4, EC6, EC7 | pass |
| T13 | 8 | every branch, lower-repeat rule, wide margin, injection rule, errored-case rule | spec | AC4, EC6, EC10, EC12 | pass |
| T14 | 9 | two runs posted with case and run scores; verdict printed; no-op tracer; `--prompt` pins; errored model | spec | AC5, EC11, EC12 | pass |

## Open Questions
- None blocking. Open items for AF3 are listed in `docs/evals/af0-format-parts-spike.md` ("What it means for AF3"): what to show when a present part's quote fails, 3 repeats for hypothetical on a larger set, and whether the design `context` labels or definition are too strict.

## Baseline Failures
- `uv run --with ruff ruff check .` reports 47 errors, all in `alembic/` (46 in 9 migration files, 1 in `env.py`; ruff reports all 47 as auto-fixable; rule types not inspected). Pre-existing and outside AF0. The project rules say not to edit applied migrations, so they were left alone. The spec's AC8 says `ruff check .`; the plan's gate, and what is clean, is `ruff check app tests`. The maintainer decides whether AC8 means `app tests`.

## Known Issues
- Hypothetical agreement (0.78) is one label above its bar and valid quotes (0.97) are one quote above theirs in the worse repeat; see the results file.
- The Langfuse scores were not read back by Claude and the model's quote texts were not inspected; the numbers come from the console output the maintainer pasted.

## Deviations from Plan
All approved by the maintainer on 2026-12-14 (after the checkpoint after step 9).
- Step 8: `pick_branch` takes the worst value of each metric across the repeats (overall agreement, valid-quote share, each type), not the single repeat with the lowest overall agreement. The spec says "the lower of the repeats ... the cautious number counts"; per-metric worst is the stricter reading, so a quote or type problem in the other repeat cannot hide. A test covers it (`test_a_lower_valid_quote_share_in_either_repeat_blocks_the_bar`). Approved by: the maintainer.
- Step 8: the spec's gap (overall >= 0.85 but valid quotes < 0.95) is not named in the stop rule. The code sends it to "try v2" for v1 and to "none" after v2. Approved by: the maintainer.
- Step 8: a run with a missed injection case or more than 3 errored cases returns a fifth value, `failed` (no branch picked), as EC6 and EC12 say. Approved by: the maintainer.
- Step 2: `tests/modules/interviews/ai/calls/test_feedback_hints.py` scanned the feedback call's source for `InvalidReplyError("...")` literals, so it stopped seeing `quote_length` and `quote_not_found` once they moved into `quote_problem`. The scan now also reads the helper's returned reasons; the hint check is unchanged. Approved by: the maintainer.
- Step 3: the startup check needs a values function and a row for every route (found when 11 tests failed with "the startup check knows no values for this route"). Added `format_parts_values(question_type)` in `utils/interviews_utils.py` and its row in `utils/interviews_prompt_utils.py`; plan.md steps 3 and 5 updated; step 5 reuses it. Approved by: the maintainer.
- Step 3: the prompt declares two extra variables, `quote_min` and `quote_max`, so the length limits are not hard-coded. Approved by: the maintainer.
- Step 3: `tests/ai/prompts/test_prompt_registry.py` hard-codes the prompt file count (28 to 29). Count bumped; assertion otherwise unchanged. Approved by: the maintainer.
- Step 1: `FORMAT_PART_DEFINITIONS` is keyed by `(QuestionType, FormatPart)` because "context" means different things for story and design. Inside the step.

## Debug Log
None. No step needed `/debug`: every failing gate was fixed on the first retry (two ruff import-order findings, the registry file count, the startup check, the hints scan, a `log_result` keyword).

## Review
Written by `/review-feature` on 2026-12-14. Level: low (no level was typed; low is the maintainer's default). Scope: the working tree against `HEAD` plus untracked files, because nothing from AF0 is committed yet.

Summary: 0 blockers, 1 should-fix, 1 nit; both fixed the same day at the maintainer's choice. The code-review pass at level low found no correctness bug.

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | should-fix | project rules ("don't reformat the whole repo") | `app/modules/interviews/utils/interviews_utils.py` (about 113 of its 152 changed lines), `app/modules/interviews/utils/interviews_prompt_utils.py` (about 28 of 31), `tests/ai/prompts/test_prompt_registry.py` (about 103 of 107), `app/modules/interviews/ai/calls/interviews_feedback.py` (the `StoredResult` and `stored_scores` hunks) | The diff contains rewrapped lines in code AF0 did not change. The editor formatted these files to 88 columns on save, while the repo's code was written for about 120 (the longest line in `interviews_utils.py` at `HEAD` is 137; formatting that file at 120 changes only 10 lines, at 88 many more). The real AF0 change in these files is small (roughly 39, 3, 4 and 24 changed lines), so the AF0 commit would carry about 250 lines of unrelated churn that hides the real change and clutters `git blame`. Not a runtime problem. | fixed: the hunks that only rewrapped lines (same text apart from whitespace, commas and brackets) were reversed in the working tree: 24 of 27 in `interviews_utils.py`, 5 of 8 in `interviews_prompt_utils.py`, 15 of 17 in the registry test, 3 of 10 in `interviews_feedback.py`, plus two by hand in the registry test. Changed lines against `HEAD` now: 39, 3, 2 and 24 (were 152, 31, 107 and 40). Running `ruff format --line-length 120` instead was tried and reverted: `HEAD` is not uniformly formatted, and it made `interviews_feedback.py` worse (40 to 68). If format-on-save stays at 88 columns, it will rewrap again on the next save. |
| R2 | nit | code-review (reading the new file) | `app/modules/interviews/ai/reply/interviews_format_parts_reply.py:24` | The same formatter turned `present: bool  # after the quote check…` into a parenthesised `bool` with the comment inside the brackets, which reads oddly. Formatting the file at 120 columns would restore the one-line form. | fixed: the comment now sits on its own line above `present: bool`, so an 88-column formatter leaves it alone. |

Checked and found fine:
- The background reviewer could not confirm that `interviews_utils.py` imports `QUOTE_MIN_LENGTH` and `QUOTE_MAX_LENGTH`. It does (lines 35-36), and ruff finds no undefined or unused names.
- The results file says the call's `max_tokens=6000` comes from `feedback_settings.score_max_tokens`. Verified: the default is 6000 (`constants/interviews_config.py:19`) and the runner reads it at `tooling/evals/interviews_format_parts_evals.py:371`.
- The type error Pylance showed in `interviews_feedback.py` (`parse_write_reply`) existed before AF0 and is fixed in the working tree (a local `name: str`). Diagnostics for that file are empty.

### Check results
| Check | Result |
|-------|--------|
| `ruff check app tests` | pass (re-run after the fixes) |
| Full `uv run pytest` | pass after the fixes: 3358 passed, 10 skipped (109 s), re-run on the final diff |
| Type checker (Pylance diagnostics) | run for `interviews_feedback.py` only: clean. Not run for the other files: low level |
| Static security scan, dependency audit | not run: low level |
| Migration round-trip | not run: AF0 adds no migration |
| `code-review` | run at level low: no findings |
| `llm-security` | run by hand on the prompt and call code: the question and answer are fenced and neutralized, the prompt tells the model to ignore instructions in them, the reply must be closed JSON, a quote must be found in the answer, logs carry counts and ids only (tests: `test_a_fake_closing_tag_in_the_answer_is_neutralized`, `test_no_answer_or_quote_text_reaches_the_logs`, `test_a_repeat_that_misses_the_injection_case_fails_the_run`). Eval answers are synthetic, so nothing personal goes to Langfuse. No findings |
| `security-review` | not run: low level, and the diff touches no auth, permission, secret or stored user data |
| `simplify` | not run: low level |
| Project-rules checklist | pass apart from R1: layer rules (`tests/test_layers.py` passes; no route, controller, service, repository or schema file changed), prompt in a file with a registry row and sha256, LLM output validated, an eval added, no new dependency, no new setting |
| Traceability | every AC and EC maps to a passing test or a recorded check (table above and Test Cases T1-T14); AC6 and EC10 are covered by the maintainer's runs and the results file |

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| 1-9 | ponytail | smallest code: one constants file, one helper, one prompt, one eval module; no new setting or dependency |
| 3, 5 | llm-security (judgment) | fenced data tags, ignore-instructions rule, no scoring, no text in logs |
| 4, 6, 7, 8 | tdd / test (judgment) | red-green at the plan's seams |
| 10 | langfuse | looked for a way to read the runs; Langfuse could not be reached from the session, so the console output the maintainer pasted was used |

## Links
- Spec: docs/features/af0-format-parts-spike/spec.md
- Plan: docs/features/af0-format-parts-spike/plan.md
- Learnings: docs/features/af0-format-parts-spike/learnings.md
- Results: docs/evals/af0-format-parts-spike.md

---

## Validation Checklist (before PR)
- [x] All plan.md steps complete
- [x] Full test suite + build green (not just per-step tests): 3358 passed, 10 skipped; there is no separate build step
- [x] Gate commands green on every step (`ruff check app tests` and `pytest`); `ruff check .` has baseline alembic findings
- [x] Every `/debug` invocation logged in Debug Log; no step left `blocked`
- [x] Every spec.md acceptance criterion met (AC1-AC7 by code and tests; AC6 by the maintainer's runs and the results file; AC8 pytest passes, `ruff check .` has the pre-existing alembic findings above)
- [x] Open Questions resolved or explicitly surfaced to the user
- [x] No skipped, deleted, or loosened tests; baseline failures listed separately
- [x] task.md fully updated
- [x] learnings.md written; no pending measurements
- [ ] Commits documented (suggested messages above; the maintainer commits)
- [x] No open blockers
- [x] Code follows project rules
- [x] No unresolved plan deviations

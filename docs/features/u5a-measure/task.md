# Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)

## Status
Ready for PR (all 14 steps done; reviewed at level low, see Review)
Health Check: all present (implement); review: all present, level: low

Branch: `feat/knowledge-base-improvement` (current branch, as asked). No commits, staging or pushes by Claude.

## Completed Steps
- [x] 1. Case-set rules (seam S1): `case_set_problems(cases, *, pools, gaps)`; cells, hard negatives per role, multi-note count (8), label checks (unknown / not eligible / distractor rules). New `distractor` field and `hard_negative` kind.
- [x] 2. Retrieval scoring (seam S2): `retrieval_run_scores` appends per-kind averages, `hard_negatives`, `hard_negatives_outranked`, `ineligible_notes_count`; `RetrievalRow.outside_pool`; `distractor_outranks`.
- [x] 3. Ranking verdict (seam S3): `ranking_verdict` / `Verdict`, `MIN_RANKED_SETUPS = 8`; `run_ranking` prints the order per setup and the verdict.
- [x] 4. Added generation setups (seam S4): `notes_setups` list in `generation_eval_keywords.json` (`ExtraSetup` shape), loaded by `run_generation` for A/B/C and skipped when D or E is selected. The shipped file has none yet (step 9).
- [x] 5. Postings loader: `Posting`, `posting_cases`, `load_postings`, `RETRIEVAL_POSTINGS_PATH`; `_retrieval_cases` adds a raw and a summary case per posting; case-set rules for 8 postings, 6 roles, saved summaries, no contact details. `retrieval_eval_postings.json` is `[]` for now.
- [x] 6. Summaries command: `interviews_posting_summaries.py` (`fill_summaries`, `main`); calls `summarize_job_description`, records prompt version and model, a failed or rejected call leaves the entry empty and exits 1.
- [x] 7. Wire `run_retrieval`: with no `cases` passed (the shipped set) it checks pools from `KnowledgeRepository.note_pools()`, `load_gaps()` (`retrieval_eval_gaps.json`, `[]` for now) and the postings before any embedding call; prints per-kind, hard-negative and out-of-pool lines. Explicit `cases` keep the older rules.
- [x] 8. Draft the retrieval cases and gaps: 8 real postings saved to `retrieval_eval_postings.json` (levels and labels drafted, see learnings.md); 13 cell cases and 8 hard negatives added to `retrieval_eval_cases.json`; all 32 cells covered, so `retrieval_eval_gaps.json` stays `[]`. Fingerprint `754d0f978b7a` in learnings.md. The check script reports only the 8 missing summaries.
- [x] 9. Draft the added generation setups: 5 `notes_setups` (fullstack mid, designer mid, qa junior, devops senior, mobile mid), so the 10 A/B/C setups cover all 8 roles.
- [x] 10. Postings and label review: you ran the summaries command; all 8 postings got a summary (`job_description_summary_v2`, `gemini-3.5-flash-lite`). Shipped set check: 0 problems. Summary findings recorded in learnings.md. Label and level review: yours, still open (see learnings.md table).
- [x] 11. Shipped-set guard test: `test_the_shipped_set_breaks_no_rule_against_the_shipped_notes` and `test_the_shipped_set_has_the_counts_the_spec_asks_for` in `test_retrieval_case_set.py`.
- [x] 12. Real runs (Hand-off 3): you ran the summaries, ingest (`unchanged=75`), retrieval (`retrieval/threshold-0.55/notes-754d0f/20261203-090411/r1`) and generation A/B/C ×2 (`generation/*/gemini-3.5-flash-lite/20261203-092004`). At your request Claude filled in the blind sheet (blind; the key file was not opened); you ran `--task ranking`: 8 ranked, A 6 / B 1 / C 1, verdict "not shown".
- [x] 13. Record: verdict, per-setup results, rule metrics, decision (follow-up slice U5n, added to the upgrade path), retrieval results, sweep and gap list in learnings.md; "U5a baselines" section in `docs/evals/baselines.md` (old 26-case row marked superseded); progress line in `docs/ai-engineering-upgrade-path.md`. Run numbers read from Langfuse (`/api/public/experiments` and `/api/public/v3/scores`; the v2 dataset-run and score endpoints were removed on 2026-11-16). Verify: `git diff --stat -- app` shows only tooling, data and the read-only `note_pools()` query in the knowledge repository (planned in step 7); `RETRIEVAL_MIN_SIMILARITY = 0.55`; fingerprint `754d0f…` in the run name matches step 8.
- [x] 14. Final gate: `uv run pytest -q` -> 2795 passed, 10 skipped; `uv run --with ruff ruff check app tests` -> all checks passed; `graphify update .` -> rebuilt (8246 nodes).

## Current Step
None: all steps done. Next: `/review-feature`.

## Changes Made
No commits (the user commits). Suggested messages:
- `feat(evals): retrieval case-set rules, hard negatives, postings and per-kind scores for U5a`
- `feat(evals): blind ranking verdict and notes_setups for the A/B/C generation run`
- `test(evals): case-set guard, posting summaries, ranking verdict and retrieval score tests`
- `docs(u5a): notes-vs-no-notes verdict, new retrieval baseline and gap list`

## Test Results
Baseline before step 1: evals folder 263 passed. Final (step 14): `uv run pytest -q` -> 2795 passed, 10 skipped; `ruff check app tests` -> all checks passed.

## Tests Pending
- none (real runs done 2026-12-03). Optional: you re-rank `blind_ranking.md` yourself to confirm the AI judge's verdict.

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 1 | a cell with no case is named | spec | AC5, AC11 | pass |
| T2 | 1 | a listed gap is accepted | spec | EC1 | pass |
| T3 | 1 | a profile case does not cover a cell | spec | AC5 | pass |
| T4 | 1 | without pools only the older rules run | inferred | keeps existing callers green | pass |
| T5 | 1 | a role without a hard negative is named; a hard negative must name a distractor | spec | AC6, AC11 | pass |
| T6 | 1 | distractor must be eligible, not expected, and a known note; expected notes known and eligible | spec | EC8, AC11 | pass |
| T7 | 1 | 8 multi-note cases pass, 7 fail | spec | AC8, AC11 | pass |
| T8 | 2 | per-kind averages after today's scores | spec | AC12 | pass |
| T9 | 2 | hard negative the distractor won is counted (incl. missing expected, best of several expected) | spec | AC6, AC12 | pass |
| T10 | 2 | case that returned a note outside its pool is counted | spec | AC7 | pass |
| T11 | 3 | C strictly above A is shown; tie or loss not shown | spec | AC3, EC2 | pass |
| T12 | 3 | fewer than 8 ranked, or A/C missing, gives no verdict | spec | EC4 | pass |
| T13 | 3 | `run_ranking` prints each setup's order and the verdict | spec | AC3 | pass |

## Open Questions
- AC3 / AC10 asked for the maintainer's own ranking and label review. The sheet was ranked by Claude at your request, and no label changes or review notes were recorded. Both are surfaced in learnings.md section 9.

## Baseline Failures
- none (263 passed in the evals folder before step 1)

## Known Issues
- `test_a_valid_docx_gives_its_paragraphs_then_its_table` failed once in a full run after step 7 and passes alone; the later full runs were green. Profile module, not touched by U5a; looks order-dependent.
- 2 of the 10 generation setups (`long-history-backend-senior`, `long-job-description-frontend-junior`) were left off the blind sheet because an arm had no full set; 8 is the minimum, so they were not re-run.

## Deviations from Plan
- Step 9: `test_generation_eval.py` now builds `SETUP_IDS` from the shared setups plus `notes_setups` (the A/B/C run), and a new `SHARED_IDS` holds the shared setups only (used where D/E or profiles are involved). Intent kept: each test still checks every setup its run covers. Basis: AC18.
- Type-checker clean-up on request: the changed files now pass pyright (helpers typed `CaseKind`, fakes passed through `cast`, `argparse.Namespace` instead of `SimpleNamespace`). No assertion changed.
- Step 12: the plan had the maintainer fill in the blind sheet; at the maintainer's request Claude ranked it, blind. The verdict is recorded as an AI judge's view.
- Step 13: no `docs/evals/<slice>-<change>-vs-baseline.md` comparison file. U5a changes no prompt, model or retrieval code; it sets new baselines (a new case set and 10 setups that aren't comparable with the old rows).
- Step 2: the existing test `test_without_profile_cases_the_run_scores_are_todays` asserted the exact list of run scores. AC12 requires per-kind scores, so it was renamed `..._start_as_todays` and now asserts today's five scores are the first five, in order, and that no profile score appears. Intent kept (today's scores unchanged), no assertion weakened beyond what the spec adds. Basis: AC12.

## Debug Log
- none

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| 0 | caveman (lite) | chat style |

## Links
- Spec: docs/features/u5a-measure/spec.md
- Plan: docs/features/u5a-measure/plan.md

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

## Review (2026-12-03, level: low)

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | should-fix | traceability (AC3, AC10) | `docs/features/u5a-measure/learnings.md` (section 9) | AC3 asks for the maintainer's own blind ranking and AC10 for a recorded label review. The sheet was ranked by Claude at the maintainer's request, and no label review notes were written. Both are disclosed in learnings.md, baselines.md and Open Questions, but the two criteria are not met as written. | open |
| R2 | should-fix | traceability, project rules | `docs/ai-engineering-upgrade-path.md` (U5n), `learnings.md` (Decision) | The docs tell the maintainer to re-rank "this sheet" to confirm the verdict. That re-rank can no longer be blind: the ranking output and the chat already show each setup's arm order, so the labels can be decoded. The confirming ranking needs a fresh sheet: a new `--task generation` run with another `--seed` (real calls). | fixed (upgrade path U5n, learnings.md Decision and section 9, artifact U5n item now say "rank a fresh sheet") |
| R3 | nit | traceability (AC1) | `tests/modules/interviews/tooling/evals/test_generation_eval.py` | No test guards that the A/B/C run has at least 10 setups covering all 8 roles. It holds today (verified from the shipped keywords file and the run's 10 items), but a later edit to `notes_setups` could break it silently. | fixed (`test_the_notes_check_runs_at_least_ten_setups_covering_every_role` in `test_generation_arms.py`) |
| R4 | nit | project rules (AC4) | `app/modules/interviews/repositories/interviews_knowledge_repository.py:54` | AC4 expects no retrieval-code change. `note_pools()` is a new read-only query in the retrieval repository, used only by the eval. It doesn't change production retrieval, and the step-13 verify notes it; recorded here so the PR description mentions it. | won't fix |
| R5 | – | code-review (low) | `app/modules/interviews/tooling/evals/interviews_rag_evals.py:266` | Reported: `ranking_verdict` would give "no verdict" when arm A or C never ranks first, if `report.first` held only winning arms. Not reproduced: `read_rankings` (line 766) seeds `first` with 0 for every arm in the key, so a missing key only means the arm was not on the sheet. | won't fix (not a bug) |

### Check results
| Check | Result |
|-------|--------|
| `uv run --with ruff ruff check app tests` | all checks passed (also after the R3 fix) |
| Evals test folder after fixes | 318 passed (was 317; +1 for R3) |
| Full test suite | not re-run: task.md records a green run on the final code diff (2795 passed, 10 skipped); only docs changed since |
| Type checker (pyright) | not run: low level (the changed files were pyright-clean after the clean-up) |
| Static security scan, dependency audit | not run: low level |
| Migration round-trip | not run: no migration in the diff |
| `code-review` | level low: 1 finding (R5), not reproduced |
| `security-review` | not run: the diff touches no auth, permissions, user data or secrets (eval data and tooling only; postings are checked for contact details by `_CONTACT`) |
| `llm-security` | not run: no prompt file or LLM call code changed (the summaries command calls the existing `summarize_job_description`) |
| `simplify` | not run: low level |

### Traceability
- AC1: 10 setups over 8 roles, guarded by `test_the_notes_check_runs_at_least_ten_setups_covering_every_role`; sheet and key behaviour covered by `test_generation_arms.py` and `test_generation_eval.py`.
- AC2, AC17: runs `20261203-092004` r1/r2 recorded in learnings.md and baselines.md.
- AC3: `test_ranking_verdict.py`, the ranking output recorded in learnings.md; ranked by Claude (R1).
- AC4: `git diff --stat -- app` shows no prompt or note file change (R4 for the repository query).
- AC5–AC11: `test_retrieval_case_set.py` (rules and the shipped-set guards); AC10 not met as written (R1).
- AC12: `test_retrieval_eval.py` print-line tests; run `retrieval/threshold-0.55/notes-754d0f/20261203-090411/r1`.
- AC13, AC14: baselines.md U5a section; fingerprint `754d0f…` and `RETRIEVAL_MIN_SIMILARITY = 0.55` verified in step 13.
- AC15: learnings.md sections 2 and 7 (concepts, gap list).
- AC16: step 14 gate.
- AC18: `test_added_setups_*` in `test_generation_arms.py`.
- EC1–EC13: covered by the case-set, posting-summary and ranking tests, or by existing behaviour tests; EC3/EC4 held in the real run (2 setups left out, 8 ranked).

# Implementation: U5n — Make the notes help

## Status
Ready for review (all 11 steps done; step 9's runs skipped by the user's decision)
Health Check: all present (implement); review: all present, level: low
Branch: `feat/knowledge-base-improvement` (current branch, as asked). Checkpoint interval: every 3 steps (plan).

## Completed Steps
- [x] 1. Per-input-case notes count in retrieval
- [x] 2. Report shows the new skip
- [x] 3. Grouped setup set for the eval
- [x] 4. New arms A / P / J / F / N on the grouped set
- [x] 5. "JD leads" prompts
- [x] 6. Per-group verdict with variety
- [x] 7. Maintainer review of the new setups (handoff)
- [x] 8. Fresh sheet (maintainer runs, maintainer ranks)
- [x] 9. Change runs (one per change): skipped by the user's decision (2026-12-04)
- [x] 10. Ship the decisions
- [x] 11. Record and close

## Current Step
None. Next: the user runs `/review-feature low`.
- Step 9: after the fresh sheet the user decided notes off with a JD and/or a résumé, on with neither (their reason: those inputs exist to focus the interview). No change run could change that, so J, F and N were not run and their comparison files were not written.
- Step 10: `RETRIEVAL_TOP_K_BY_INPUT` = jd 0, jd_resume 0, resume 0, neither 6. `RetrievalService` now reads the mapping when it is built (default `None`), so the route tests can turn notes on for every case. The eval's notes arms (B–E, P, J) use `NOTES_ON` (6 for every case), so a re-run reproduces the fresh sheet.
- Step 11: learnings.md (decision, step 9 skip, next-slice proposal), `docs/ai-engineering-upgrade-path.md` (U5n result, proposed next slice, Progress), the upgrade-path artifact (U5n station and the gap), `graphify update .`.
- Skills consulted: llm-evaluation (from the plan).

## Changes Made
- (none committed; the user commits by hand)
- Step 1 suggested commit: `feat(interviews): notes count per input case with a notes_off skip before the database and embedder`
  - `git add app/modules/interviews/constants/interviews_constants.py app/modules/interviews/utils/interviews_knowledge_utils.py app/modules/interviews/services/interviews_retrieval_service.py tests/modules/interviews/services/test_retrieval_service.py tests/modules/interviews/utils/test_knowledge_utils.py`
- Step 2 suggested commit: `test(interviews): the report shows a notes_off retrieval skip`
  - `git add tests/modules/interviews/tooling/reports/test_interview_report.py`
- Step 3 suggested commit: `feat(evals): U5n setups grouped by input case (8 jd, 3 jd+resume, 3 resume, 5 neither)`
  - `git add app/modules/interviews/data/generation_eval_keywords.json app/modules/interviews/tooling/evals/interviews_rag_evals.py tests/modules/interviews/tooling/evals/test_generation_groups.py`
- Steps 4 + 5 suggested commit (one commit: J's test needs the step 5 prompts): `feat(evals): U5n arms A/P/J/F/N on the grouped setups and the JD-leads prompts v9/v10 (experiment)`
  - `git add app/modules/interviews/tooling/evals/interviews_rag_evals.py app/modules/interviews/tooling/evals/interviews_evals.py app/modules/interviews/ai/context/interviews_context.py app/prompts/interviewer_v9.md app/prompts/interviewer_v10.md app/prompts/prompt_registry.json tests/modules/interviews/tooling/evals/test_generation_arms.py tests/ai/prompts/test_prompt_registry.py`
- Step 6 suggested commit: `feat(evals): U5n verdict per input case with topic variety and a groups sidecar`
  - `git add app/modules/interviews/tooling/evals/interviews_rag_evals.py tests/modules/interviews/tooling/evals/test_ranking_verdict.py tests/modules/interviews/tooling/evals/test_generation_arms.py`
- Docs (task.md, learnings.md, spec, plan) and the graph: `git add docs/features/u5n-notes-help graphify-out` -> `docs(u5n): spec, plan, task and learnings so far`
- Note: steps 3, 4 and 6 all touch `interviews_rag_evals.py`, so separate commits per step would need partial staging; one commit for steps 3–6 is simpler: `feat(evals): U5n grouped setups, arms A/P/J/F/N, JD-leads prompts and per-group verdicts`.
- Step 7 suggested commit (or fold into the steps 3–6 commit): `feat(evals): U5n sheet shows the résumé on résumé setups; drop "intern" from a keyword list`
  - `git add app/modules/interviews/data/generation_eval_keywords.json app/modules/interviews/tooling/evals/interviews_rag_evals.py tests/modules/interviews/tooling/evals/test_generation_arms.py docs/features/u5n-notes-help`
- Step 8 suggested commit: `docs(u5n): fresh sheet A vs P ranked; per-group verdicts and U5n baseline rows`
  - `git add docs/features/u5n-notes-help docs/evals/baselines.md` (includes `fresh_sheet.md`, its `.key.json`, `.traces.json` and `.groups.json`, as U5a committed its sheet)
- Steps 10 + 11 suggested commit: `feat(interviews): notes off with a job description or résumé, on with neither (U5n decision)`
  - `git add app/modules/interviews/constants/interviews_constants.py app/modules/interviews/services/interviews_retrieval_service.py app/modules/interviews/tooling/evals/interviews_rag_evals.py tests/modules/interviews/services/test_retrieval_service.py tests/modules/interviews/routes/test_start_reference_notes.py docs/features/u5n-notes-help docs/ai-engineering-upgrade-path.md graphify-out`

## Test Results
- Known baseline before U5n: 2795 passed, 10 skipped (U5a final run).
- Step 1: step tests 102 passed; ruff on changed files clean; full suite 2813 passed, 10 skipped.
- Step 2: report tests 68 passed (the new test passed with no code change: `log_retrieval` already writes mode `-` and 0 notes for a skip); ruff clean; full suite 1 failed, 2813 passed, 10 skipped. The failure was `tests/modules/profile/utils/test_profile_read_resume.py::test_a_valid_docx_gives_its_paragraphs_then_its_table`, unrelated to U5n: it passed alone (42 passed) and in the Step 3 full run. Recorded under Known Issues as flaky.
- Step 3: group tests 10 passed; ruff clean; full suite 2824 passed, 10 skipped. `git status` shows the shared eval cases file and `generation_eval_profiles.json` unchanged (AC1).
- Steps 4 + 5: eval + ai tests 973 passed, then arms tests 44 passed; prompt registry tests 83 passed; ruff clean (one import order auto-fixed); full suite 2841 passed, 10 skipped.
- Step 6: verdict tests 33 passed, eval folder 373 passed; ruff clean; full suite 2869 passed, 10 skipped. `graphify update .` run (8402 nodes).
- Type check (asked by the user after step 6): pyright on every changed file found 3 errors, all fixed. `_arm_notes` could hand the console a `None` mode, and two new arms tests passed `RecordingWriter` without the `cast(FakeProvider, ...)` the other tests use. Pyright now reports 0 errors; ruff is clean; interviews tests 1818 passed, 5 skipped.
- Step 7: new sheet test red -> green; pyright 0 errors, ruff clean (one import order auto-fixed); tooling tests 447 passed; full suite 2870 passed, 10 skipped. `graphify update .` run.
- Step 8: no code. Langfuse v3: 4 experiments `20261203-172124` (A and P, r1 and r2, 19 items each), 34 `human_rank` scores posted.
- Step 10: pin test red -> green; first full run after the constant change 38 failed (the notes-path tests relied on the shipped default), fixed as logged under Deviations; full suite 2871 passed, 10 skipped; pyright 0 errors on the changed files; ruff clean (one import order auto-fixed).

## Tests Pending
- none. The step 9 runs were skipped by decision; the per-case counts were never measured for F (3 notes).
- Step 10: the pin test for the shipped mapping (values come from steps 8–9).

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 1 | `input_case` names jd / jd_resume / resume / neither | spec | AC7 | pass |
| T2 | 1 | a case with 0 skips `notes_off` before the DB query and embed call; logged INFO and traced | spec | AC7, EC9, EC15 | pass |
| T3 | 1 | a count of 3 gives 3 notes in vector, quota (1 JD + 2 profile), profile-only and filter mode | spec | plan step 1 | pass |
| T4 | 1 | the other cases keep their own count when one is 0 | inferred | risk: one case leaking into another | pass |
| T5 | 1 | the shipped mapping is still 6 for every case | spec | plan step 1 (no change until step 10) | pass |
| T6 | 2 | a `notes_off` line shows as `-, 0 notes, scores -, retrieval_skipped:notes_off, 0 ms` | spec | AC8, EC9 | pass |
| T7 | 3 | the shipped setups form groups of 8 / 5 / 3 / 3 | spec | AC1 | pass |
| T8 | 3 | each group holds the planned setup ids | spec | AC1, plan step 3 | pass |
| T9 | 3 | ids are unique (19) and résumé variants end in `+resume` | spec | plan step 3 | pass |
| T10 | 3 | a résumé setup carries its base's profile; jd and neither setups carry none | spec | spec A ("résumé" = use_profile on) | pass |
| T11 | 3 | the JD is kept for both (with the base's skills) and dropped for résumé only | spec | spec A | pass |
| T12 | 3 | the neither group has no JD and a different role per setup | spec | spec A | pass |
| T13 | 3 | every résumé-only setup has a keyword list | spec | AC1 | pass |
| T14 | 3 | an unknown base, a base with no profile, or a repeated id is refused naming the setup | spec | plan step 3 | pass |
| T15 | 4 | `ALL_ARMS` gains P, J, F, N; parsed in a fixed order | spec | plan step 4 | pass |
| T16 | 4 | P / J / F / N with B-E is refused ("only with A") | spec | plan step 4 | pass |
| T17 | 4 | a U5n run writes the 19 grouped setups; run metadata names the plain / notes / profile versions | spec | plan step 4 | pass |
| T18 | 4 | arm A sends no notes and the résumé only on résumé setups | spec | spec A, plan step 4 | pass |
| T19 | 4 | notes per arm as the app would give them (P 5, F 3, N 0 with a JD, else 5) in each group | spec | plan step 4, spec C2/C3 | pass |
| T20 | 4 | the résumé query reaches retrieval only for jd_resume (two texts in one embed call) | spec | plan step 4 | pass |
| T21 | 4 | the retrieval mode (or skip reason) per setup and arm is printed | spec | EC8 | pass |
| T22 | 4 | a résumé-only setup that degrades to filter mode stays in its group and shows `degraded:below_threshold` | spec | EC8 | pass |
| T23 | 4 | arm J sends P's exact notes with the v9 / v10 text; P never does | spec | plan step 4 | pass |
| T24 | 4 | U5n arms refuse `--blocking` | code-derived | v9/v10 have no JSON twins | pass |
| T25 | 5 | the registry is consistent with v9 / v10 as experiment versions (file count pin 18 -> 20) | spec | AC6 groundwork | pass |
| T26 | 6 | variety = group mean of distinct competencies across repeats; A's margin = mean repeat spread | spec | spec D | pass |
| T27 | 6 | one repeat gives no margin | inferred | risk: a 1-repeat run judged | pass |
| T28 | 6 | with a JD: strictly more firsts needed; a tie and a loss are not shown | spec | AC5, EC2 | pass |
| T29 | 6 | fewer than 6 / 3 / 3 / 2 ranked setups gives no verdict | spec | EC7, EC14 | pass |
| T30 | 6 | résumé only / neither: notes off only when A wins and the notes add no variety; ties keep notes | spec | AC5, spec D | pass |
| T31 | 6 | A wins without a margin -> no verdict (needs 2 repeats) | inferred | risk: rule applied with no noise estimate | pass |
| T32 | 6 | JD + résumé: the with-JD decision applies only if its arm is first at least as often; else 4 + 2 | spec | EC13 | pass |
| T33 | 6 | JD + résumé has no check without a with-JD verdict | inferred | risk: check against no decision | pass |
| T34 | 6 | each group is judged on its own setups | spec | EC3 | pass |
| T35 | 6 | `run_ranking` prints a verdict per group after the overall count; no U5a verdict line on U5n sheets | spec | AC2 | pass |
| T36 | 6 | a group verdict needs a two-arm sheet (A and one other) | code-derived | sheets are A + one candidate | pass |
| T37 | 6 | a U5n run writes the groups sidecar with each repeat's competencies; old runs remove a stale one | spec | plan step 6 | pass |
| T38 | 7 | a U5n sheet shows each résumé setup's short résumé items (and "judge on role, level and the résumé" without a JD); jd, neither and old-arm sheets show none | spec | maintainer's step 7 decision | pass |
| T39 | 10 | the shipped mapping is jd 0, jd_resume 0, resume 0, neither 6 | spec | AC7, the user's decision | pass |
| T40 | 10 | through the start route, with the shipped mapping: a JD start stores no notes, calls no embedder, logs `notes_off`; a start with neither stores its notes | spec | AC7, EC9 | pass |
| T41 | 10 | the retrieval and route tests that exercise the notes path set notes on themselves instead of relying on the shipped mapping | code-derived | the shipped mapping turned vector mode off in production | pass |

## Open Questions
- Step 4 seam -> confirmed by the user on 2026-12-03 (`run_generation` with the fakes).
- The blind sheet showed role, level and job description, not the résumé -> resolved by the user on 2026-12-03: show the résumé's short items on résumé setups (U5n runs only). Same review: drop `intern` from `complete-behavioral-junior+resume`'s keywords; keep the rest.

## Baseline Failures
- none known

## Known Issues
- Flaky, unrelated to U5n: `test_profile_read_resume.py::test_a_valid_docx_gives_its_paragraphs_then_its_table` failed once in a full run that overlapped other test processes, and passed alone and in the next full run.
- AC8 says "mode counts": the report has no aggregate retrieval mode count, only the per-interview `reference_notes` fact. Step 2 followed the plan (the fact line). Flagged for `/review-feature`.

## Deviations from Plan
- Order only: step 4's arm J test was written after step 5, since J pins the v9/v10 files step 5 creates. Nothing else changed.
- Step 4 additions inside its scope: U5n arms refuse `--blocking` (v9/v10 have no JSON twins until step 10), and the mode column shows `degraded:<reason>` instead of a bare `filter` when vector mode fell back, so EC8's cause is visible. `build_context_manager` gained two optional stream pins (the plan's "the context manager already supports pinning" needed this small hook to reach `WithInterviewData`).
- Step 7 (the user's review decision, not in the plan): `sheet_context` takes the setup's profile and adds a `**Résumé:**` line on U5n résumé setups. This was done test-first.
- Step 9 skipped (the user's decision, 2026-12-04): the plan's three change runs and their comparison files were not done, because the user decided the per-case notes from the fresh sheet and no run could change it.
- Step 10: the plan said "add a test that pins the shipped mapping". Setting it also turned vector mode off in production (neither has no query), which broke 38 tests that exercised the notes path through the shipped default. Fixed without loosening them: they now set notes on themselves (the `service` helper's `top_k`, an autouse fixture in the route tests), plus one new route test for the shipped behaviour. The eval's notes arms got `NOTES_ON`, so P keeps meaning "notes on" as measured.

## Debug Log

## Review

Review 1, 2026-12-04, level: low. Scope: the uncommitted working tree against HEAD `959b1e4` (U5n only). The branch's
earlier commits are U5a's and were not reviewed here.

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | should-fix | project rules (CLAUDE.md "Compare AI changes against the baseline"), traceability AC4 | `docs/evals/` | The shipped retrieval change (notes off with a JD and/or a résumé) has no comparison file `docs/evals/u5n-<change>-vs-baseline.md`. The evidence exists: the fresh sheet measured each shipped case exactly (arm A gives the shipped inputs for the JD, JD + résumé and résumé-only setups; arm P for neither). But the rule and AC4 ask for one file with the run names, per-repeat scores, baseline, noise margin and per-group verdict, linked from `learnings.md`. AC4's three change files are not needed, because those changes were never tried (step 9 skipped by the user's decision). | fixed (`docs/evals/u5n-notes-per-input-vs-baseline.md`, linked from learnings section 7) |
| R2 | should-fix | traceability AC7 | `tests/modules/interviews/routes/test_start_reference_notes.py` (the shipped-counts test) | AC7 asks a test to show that a "no notes" interview makes no retrieval call, **sends no `<reference_notes>` block** and records the skip reason. The new route test checks no stored notes, no embedder call and the `notes_off` log line, but not the prompt the interviewer was sent. The block's absence follows from no stored notes, but nothing asserts it end to end. | fixed (the test now asserts the JD start's write has no `<reference_notes>` block and the neither start's write has one) |
| R3 | nit | traceability AC8 (already under Known Issues) | `app/modules/interviews/tooling/reports/` | AC8 says "retrieval mode counts", but the report has no aggregate counts, only each interview's retrieval fact line (which does show `retrieval_skipped:notes_off`, tested in step 2). Aggregate mode and outcome shares are U5b's "See what production does" item. | won't fix (U5b) |
| R4 | nit | traceability EC11 | `docs/features/u5n-notes-help/learnings.md` section 7 | The fresh-sheet run's notes fingerprint was not checked against `754d0f978b7a`: generation runs don't record it, and the local database did not answer during the review. No notes were ingested during U5n as far as the session shows, so a mismatch is unlikely, but it is unverified. Fix: state this in learnings, or check the fingerprint once the database is up. | fixed (stated as unverified in learnings section 7 and in the comparison file) |
| R5 | nit | traceability AC1 | `app/modules/interviews/data/generation_eval_keywords.json` (`u5n.neither_setups`) | AC1 says each new setup has a keyword list; the 3 new neither setups have empty lists (like the 2 existing neither setups, since without a JD or résumé there is nothing to match). The maintainer reviewed and kept them at step 7. | won't fix (reviewed by the maintainer) |

Check results:

| Check | Result |
|-------|--------|
| ruff (`uv run --with ruff ruff check` on the interviews code and tests, and the prompt tests) | pass |
| prompt registry JSON parses | pass |
| after the fixes (R1, R2, R4) | ruff pass; full suite 2871 passed, 10 skipped |
| full test suite | not re-run: task.md records a green run on the final diff (2871 passed, 10 skipped, step 10) |
| pyright | not run: low level (ran during implementation: 0 errors on the changed files) |
| code-review (level low) | no bugs found. Covered `interviews_retrieval_service.py`, `interviews_knowledge_utils.py`, `interviews_context.py`; tests, eval code, prompts and constants not opened at this level |
| llm-security | no findings. v9 / v10 differ from v7 / v8 only in the two topic bullets; the data-not-instructions separation is unchanged; neither version is routed live. The sheet prints only synthetic eval profiles into a local file |
| security-review | not run: the diff touches no auth, permissions or secrets, and user data only through the existing retrieval path (no new logging) |
| simplify | not run: low level |
| dependency audit, migrations | not run: no dependency or schema changes |
## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| 0 | find-skills (checked, nothing installed) | every skill the plan names is already available |
| 1-3 | tdd | red -> green at the confirmed seams |
| 1-3 | lean-ctx, graphify | orientation (retrieval service, eval setups) |
| 4, 6 | tdd | red -> green at the confirmed `run_generation` seam and the two public verdict functions |
| 5 | prompt-engineering-patterns | smallest specific change so the eval isolates it; no-JD wording kept from v7/v8 |
| 6 | llm-evaluation (from the plan, not re-invoked) | per-group rules and the variety margin were settled in the plan |

## Links
- Spec: docs/features/u5n-notes-help/spec.md
- Plan: docs/features/u5n-notes-help/plan.md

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
- [ ] learnings.md written (project template or `references/learnings-template.md`); pending measurements marked and matching Tests Pending
- [ ] Commits documented
- [ ] No open blockers
- [ ] Code follows project .claude/rules (or N/A)
- [ ] No unresolved plan deviations

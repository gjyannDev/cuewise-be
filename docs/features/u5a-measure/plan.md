# Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)

## Overview
Make the retrieval eval hard and honest (full role/level coverage, hard negatives, multi-note cases, messy postings with their real summaries), run the blind notes-vs-no-notes ranking on 10 setups, and record the result plus a new retrieval baseline. Only eval data, eval tooling and tests change; no app behaviour, prompt, note or floor changes.

## Architecture & Design
All code stays in `app/modules/interviews/tooling/evals/` (eval tooling; the layer test keeps it out of the request path). The case-set rules are pure functions fed the corpus's note pools, so one rule set runs both in unit tests (shipped files via `tests/note_parsing.py`) and at eval time (the database's active chunks) and stops before any paid call. Messy postings live once, in a postings data file; their raw and summary cases are derived from it at load time, so a pair can never be half-present. Added generation setups live in a new generation-only list inside `generation_eval_keywords.json`, run for arms A, B, C only. Data steps are drafted by Claude and reviewed by you; real-model runs are yours.

## Approaches Considered
| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| **Added setups.** A: new generation-only list in the keywords file, A/B/C runs only | Leaves the 19 shared eval cases, D/E profiles and their baselines alone; needs a small loader change | **Yes** — settled with you; the shared file would change the write/stream/decide item counts |
| B: add to `eval_cases.json` | No loader change, but breaks the U0/U3b1 baselines | No |
| **Posting cases.** A: one postings file, raw and summary cases derived at load | One source of text, pairs by construction, provenance sits next to each summary | **Yes** — YAGNI: no duplicated text to keep in sync |
| B: paste both texts into the cases file | No new loader, but the summary and its prompt version can drift apart | No |
| **Coverage check.** A: pure function taking note pools (files in tests, database chunks at run time) | One rule set, no real calls, covers the "stop before any call" rule | **Yes** |
| B: a database-only check | Cannot run in `uv run pytest` | No |
| **Summaries command.** A: standalone module you run, filling the postings file | Records the prompt version and model by itself; not wired into `--task` | **Yes** — settled with you |
| B: paste by hand | Metadata typed by hand | No |

## Spec Requirements -> Implementation
- A. Notes vs no notes -> Steps 3, 4, 9, 12, 13
- B. Retrieval case set -> Steps 1, 5, 8, 10, 11
- C. Guard test -> Steps 1, 5, 11
- D. Run and record -> Steps 2, 7, 12, 13
- Spec changes made today (5 existing setups, generation baseline row, EC4 re-run rule, settled assumptions) -> Steps 4, 9, 13

## Implementation Steps
Checkpoint interval: pause at the four hand-offs only (after step 7, after step 10, after step 11, after step 12). Gate commands after every step: `uv run pytest tests/modules/interviews/tooling/evals -q`, then the full `uv run pytest` and `uv run --with ruff ruff check <changed files>` at steps 7, 11 and 14.

1. **Case-set rules (seam S1).** Extend `RetrievalCase` with a `distractor` list and the `hard_negative` kind; extend `case_set_problems` with optional note pools and a gap list: every role and level cell (8 roles × junior, mid, senior, plus intern) has a non-profile case or is a listed gap; at least 8 hard negatives with at least one per role; at least 8 cases with 2+ expected notes; a distractor must be in the same role and level pool and not be an expected note; every expected and distractor key must exist. Without pools the old rules run unchanged, so the current shipped-set tests stay green. Each message names the case id, cell or key. Files: `app/modules/interviews/tooling/evals/interviews_rag_evals.py`, `tests/modules/interviews/tooling/evals/test_retrieval_case_set.py` (new). Verify: `uv run pytest tests/modules/interviews/tooling/evals/test_retrieval_case_set.py tests/modules/interviews/tooling/evals/test_rag_evals.py tests/modules/interviews/tooling/evals/test_retrieval_profile_cases.py -q` + gate. Test: first.
2. **Retrieval scoring (seam S2).** `retrieval_run_scores` adds per-kind averages of vector and filter recall@5 and MRR, how many hard negatives had the distractor outrank the best expected note, and how many cases returned a note outside their eligible pool (the AC7 check). Files: `interviews_rag_evals.py`, `tests/modules/interviews/tooling/evals/test_retrieval_eval.py`. Verify: `uv run pytest tests/modules/interviews/tooling/evals/test_retrieval_eval.py tests/modules/interviews/tooling/evals/test_retrieval_profile_cases.py -q` + gate. Test: first.
3. **Ranking verdict (seam S3).** A new `ranking_verdict(report)` returns "shown" only when C was ranked first in strictly more setups than A, "not shown" on a tie or loss, and "no verdict: needs N more ranked setups" below 8 ranked setups; `run_ranking` prints it with the first-place counts and the per-setup order. Files: `interviews_rag_evals.py`, `tests/modules/interviews/tooling/evals/test_ranking_verdict.py` (new). Verify: `uv run pytest tests/modules/interviews/tooling/evals/test_ranking_verdict.py tests/modules/interviews/tooling/evals/test_generation_eval.py -q` + gate. Test: first.
4. **Added generation setups (seam S4).** Load a generation-only list of setups (id, setup, job description, skills; the existing `ExtraSetup` shape) from the keywords file, run for arms A, B, C and skipped when D or E is selected; the sheet, traces and scores treat them like the existing setups. Files: `interviews_rag_evals.py`, `tests/modules/interviews/tooling/evals/test_generation_arms.py`. Verify: `uv run pytest tests/modules/interviews/tooling/evals/test_generation_arms.py tests/modules/interviews/tooling/evals/test_generation_eval.py -q` + gate. Test: first.
5. **Postings loader.** A postings data file (id, role, level, expected notes, raw text, and after step 6 the summary, its prompt version and its model); `_retrieval_cases` adds a raw and a summary case per posting (kinds `posting_raw`, `posting_summary`). Case-set rules also require at least 8 postings from at least 6 roles, every posting to have a summary, and no email address or phone number in any query. Files: `interviews_rag_evals.py`, `app/modules/interviews/data/retrieval_eval_postings.json` (new, empty list for now), `tests/modules/interviews/tooling/evals/test_retrieval_case_set.py`. Verify: `uv run pytest tests/modules/interviews/tooling/evals/test_retrieval_case_set.py -q` + gate. Test: first.
6. **Summaries command.** A standalone module that reads the postings file, calls the real `summarize_job_description` once per posting that has no summary, and writes the summary, prompt version and model back into the file; a failed or rejected summary leaves the entry empty and is reported (nothing hand-written is substituted). Tested with the fake chat model. Files: `app/modules/interviews/tooling/evals/interviews_posting_summaries.py` (new), `tests/modules/interviews/tooling/evals/test_posting_summaries.py` (new). Verify: `uv run pytest tests/modules/interviews/tooling/evals/test_posting_summaries.py -q` + gate. Test: after (the real summary call is checked when you run it at hand-off 2).
7. **Wire `run_retrieval`.** Build the pools from the database's active chunks and run the case-set rules before any call; print the per-kind lines, the hard-negative result and the ineligible-note count; record them as run scores in Langfuse; stop before any call on any rule failure. Files: `interviews_rag_evals.py`, `tests/modules/interviews/tooling/evals/test_retrieval_eval.py`. Verify: `uv run pytest tests/modules/interviews/tooling/evals -q`, then the full `uv run pytest` and ruff + gate. Test: after. **Hand-off 1:** tooling is done; you supply the 8 real postings.
8. **Draft the retrieval cases and gaps.** Before drafting, print the corpus fingerprint from the note files and write it in `learnings.md`. Then add the cases that fill the empty cells (14 today: intern for 8 roles; senior for frontend, fullstack, data, designer; mid for mobile, qa), 8 hard negatives with distractors, and enough 2+ expected-note cases, written without copying note wording. Record any cell with no fitting note in a gaps file. Files: `app/modules/interviews/data/retrieval_eval_cases.json`, `app/modules/interviews/data/retrieval_eval_gaps.json` (new), `docs/features/u5a-measure/learnings.md` (new). Verify: a one-line script that runs `case_set_problems` with the shipped corpus pools and prints the problems left (only the postings rules may remain) + gate. Test: skip (data only; the shipped-set test lands in step 11).
9. **Draft the added generation setups.** At least 5 setups so the 10 cover all 8 roles (fullstack, designer, qa, devops plus one), each with a realistic job description and a keyword list. Files: `app/modules/interviews/data/generation_eval_keywords.json`. Verify: `uv run pytest tests/modules/interviews/tooling/evals/test_generation_arms.py tests/modules/interviews/tooling/evals/test_generation_eval.py -q` + gate. Test: skip (data; step 4's tests cover the loading).
10. **Postings and label review.** Save your 8 postings (contact details removed) and their drafted expected notes into the postings file; you run the summaries command (real calls) and review every new label, every new setup's keywords and each saved summary. Record the review in `learnings.md`. Files: `retrieval_eval_postings.json`, `learnings.md`. Verify: `uv run pytest tests/modules/interviews/tooling/evals/test_retrieval_case_set.py -q` + gate. Test: skip (data and review). **Hand-off 2:** you review.
11. **Shipped-set guard test.** A test that loads the shipped cases, postings, gaps and corpus and asserts no problems: the 32 cells, 8 hard negatives with same-pool distractors, 8 multi-note cases, 8 postings in 6 roles with summaries, no contact details, all keys real. Files: `tests/modules/interviews/tooling/evals/test_retrieval_case_set.py`. Verify: `uv run pytest tests/modules/interviews/tooling/evals/test_retrieval_case_set.py -q`, then full gate. Test: first. **Hand-off 3:** you run the real evals.
12. **Real runs (yours).** Claude gives the exact commands; you run them. Generation for arms A, B, C with at least 2 repeats and the blind sheet; fill in the sheet; the ranking command; the retrieval eval on the new set with a note naming U5a. Left-out setups are re-run until 8 are ranked (EC4); a repeat cut off by the daily limit is re-run (EC13). Files: none (runs). Verify: Langfuse run names exist and the ranking report prints a verdict. Test: after. **Hand-off 4:** you tell Claude the runs are done.
13. **Record.** Claude reads the runs from Langfuse and writes: the verdict, per-setup results and decision, the rule metrics, the generation baseline row, the new retrieval baseline row with the fingerprint (the old 26-case row stays, marked superseded), the sweep, the U5b gap list, the plain-words concept explanations, and the follow-up if the notes did not win. Files: `docs/features/u5a-measure/learnings.md`, `docs/evals/baselines.md`, `docs/ai-engineering-upgrade-path.md` (progress), `docs/features/u5a-measure/task.md`. Verify: `git diff --stat` shows no change under `app/` outside tooling and data, `RETRIEVAL_MIN_SIMILARITY` is still 0.55, and the fingerprint matches step 8. Test: skip (docs; steps 1–11 and the gate cover the code).
14. **Final gate.** Full `uv run pytest`, `uv run --with ruff ruff check` on changed files, `graphify update .`. Files: none. Verify: those commands. Test: skip (gate commands only).

## Affected Files & Patterns
- `app/modules/interviews/tooling/evals/interviews_rag_evals.py` — case model, case-set rules, scoring, verdict, loaders (about 1,400 lines already; new rules stay compact, a split into its own file is a later option if it grows).
- `app/modules/interviews/tooling/evals/interviews_posting_summaries.py` (new) — the summaries command; calls `app/modules/interviews/ai/calls/interviews_summary.py::summarize_job_description`.
- Data under `app/modules/interviews/data/`: `retrieval_eval_cases.json`, `retrieval_eval_postings.json` (new), `retrieval_eval_gaps.json` (new), `generation_eval_keywords.json`.
- Tests under `tests/modules/interviews/tooling/evals/`: `test_retrieval_case_set.py`, `test_ranking_verdict.py`, `test_posting_summaries.py` (new); `test_rag_evals.py`, `test_retrieval_eval.py`, `test_retrieval_profile_cases.py`, `test_generation_arms.py`, `test_generation_eval.py` (existing).
- Docs: `docs/evals/baselines.md`, `docs/features/u5a-measure/learnings.md`, `task.md`, upgrade-path progress.
- Patterns to follow: `ExtraSetup` for generation-only setups; `case_set_problems` list-of-messages style; `tests/note_parsing.py::load_corpus` for the shipped pools; the `FakeChatModel` and `FakeEmbedder` fakes in `tests/fakes/`.
- Risks: existing tests assert the 5 current setups and the current case set, so each step re-runs the whole evals test folder; the shipped-set guard stays out until data is complete; a repeat can hit the provider's daily limit.

## Testing Strategy
- Framework & command: `uv run pytest` (tests mirror `app/`; real-model runs are never part of it).
- Gate commands: `uv run pytest tests/modules/interviews/tooling/evals -q` after every step; full `uv run pytest` (includes `tests/test_layers.py`) and `uv run --with ruff ruff check <changed files>` at steps 7, 11, 14; `graphify update .` at step 14.
- Test seams (confirmed by you): S1 `case_set_problems`; S2 `retrieval_run_scores`; S3 `ranking_verdict`; S4 `run_generation` through the existing fake-driven helper.
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 4, 9, 12 | first / after | sheet built for 10 setups, 8 roles, in the run |
| AC2 | 12, 13 | after | real repeats, recorded in learnings |
| AC3 | 3, 12, 13 | first | verdict function tested; real verdict recorded |
| AC4 | 13 | skip | `git diff` check |
| AC5 | 1, 8, 11 | first | |
| AC6 | 1, 2, 8, 11 | first | |
| AC7 | 2, 7 | first | ineligible-note count |
| AC8 | 1, 8, 11 | first | |
| AC9 | 5, 6, 10, 11 | first / after | summary provenance checked in the guard |
| AC10 | 10, 13 | skip | review recorded in learnings |
| AC11 | 1, 5, 11 | first | one test per rule |
| AC12 | 2, 7, 12 | first / after | |
| AC13 | 13 | skip | baseline row |
| AC14 | 8, 13 | skip | fingerprint compare, floor unchanged |
| AC15 | 13 | skip | |
| AC16 | 14 | skip | gate |
| AC17 | 13 | skip | |
| AC18 | 4 | first | |
| EC1 | 1, 8 | first | listed gap accepted |
| EC2 | 3 | first | tie and loss |
| EC3 | 4, 12 | after | existing left-out behaviour, checked on 10 setups |
| EC4 | 3, 12 | first / after | below 8 gives no verdict; re-run |
| EC5 | 13 | skip | fingerprint recorded in the row |
| EC6 | 6 | after | failed summary leaves the entry empty |
| EC7 | 13 | skip | noted in learnings |
| EC8 | 1, 11 | first | |
| EC9 | 5 | first | email and phone check |
| EC10 | 7 | after | existing stop-before-call behaviour |
| EC11 | 3 | after | existing bad-sheet message, checked on the larger sheet |
| EC12 | 7, 13 | after | local results print without Langfuse; row only from a run |
| EC13 | 12 | after | re-run partial repeats |

- Must verify, not assume: that the summaries command's real call returns a usable summary for all 8 postings; that a 10-setup sheet is practical to rank; that the active-chunk rows expose note key, roles and levels (step 7 reads them); EC11 and EC12 behaviours against the real tool.
- Open questions: none.
- Known baseline failures: none seen; run the evals test folder once before step 1 to confirm.

## Blockers & Resolutions
- 8 real postings -> you supply them at hand-off 1; steps 8 and 9 do not wait for them.
- Spec said 7 setups exist -> corrected to 5 (spec updated with your OK).
- EC4 unknown -> settled: re-run the missing setups.
- Corpus must not change -> fingerprint printed at step 8 and compared at step 13.

## Trade-offs & Rationale
- Derive posting cases at load instead of storing two copies: one source of text, pairs by construction.
- Rules take pools as input, not the database: runs in `uv run pytest` and at eval time with one rule set.
- Generation baseline row added beyond the original spec (your OK): U5c's "unused notes only" change needs the same setups to compare against.
- The shipped-set guard lands last, so existing tests stay green while data is drafted.

## Project Rules Applied
- `CLAUDE.md` (Evaluation, Tests, AI Engineering): eval set and baseline recorded; no AI behaviour change, so no before/after comparison file, the new rows are the baseline; mocks only in unit tests; privacy (public ad text only, contact details checked).
- Git rules: no commit, stage or push.
- Don'ts: no new dependency, no model names or paths hard-coded outside constants.
- Memory: you run the real evals; Claude reads Langfuse and writes the baseline rows.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| graphify | eval module, tests and data files map |
| lean-ctx | signatures of the eval module, loaders, existing tests |
| grilling | setup location, EC4, seams, spec changes, summaries command, checkpoints |
| ponytail | standalone summaries command, no extra file for case rules, derived posting cases |

## Ready to Implement
- All spec requirements mapped to steps
- Every step has a Test tag; every AC# and EC# is in the coverage map
- Gate commands listed
- Every step names its files and a verification command
- Approaches Considered filled; checkpoint interval set
- Affected files identified
- Blockers resolved or scheduled; edge cases handled
- Trade-offs documented
- One deviation from the original spec (generation baseline row and the setup count), approved

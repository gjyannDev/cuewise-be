# Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)

## Problem
The MVP ships on the current retrieval, but the maintainer cannot show that it works. Two things are missing:

1. **No answer to "do the notes make interviews better?"** The blind ranking planned in the original RAG slice (Slice 8a) was never run (its rows in `docs/features/knowledge-base-rag/learnings.md` still say "pending"). The rule metric that stands in for it, skill coverage, moves by 0.18 to 0.28 between repeats of the same code, so it cannot answer the question.
2. **The retrieval eval is too easy to trust.** It reports vector recall@5 1.00 and MRR 0.909, but it has 26 clean, hand-written cases. Only 23 of 75 chunks are ever an expected answer, 22 cases have a single expected note, there are no intern cases, 14 of the 32 role and level cells (junior/mid/senior/intern for 8 roles) hold no case (intern for all 8 roles; senior for frontend, fullstack, data and designer; mid for mobile and qa) and the cases are written by the same author as the notes. Production embeds the LLM-written summary of a messy job posting, which no case resembles. Because role and level leave a pool of 10 to 15 chunks and top-k is 6, a score of 1.00 proves little.

## Goal
Replace both blind spots with evidence, without changing any app behaviour:
- A recorded **notes-vs-no-notes verdict** from a blind ranking by the maintainer, and the decision it led to.
- A **retrieval eval set that covers every role at junior, mid and senior plus intern**, includes hard negatives, multi-note cases and cases built from messy real postings and their summaries.
- A **new retrieval baseline row** in `docs/evals/baselines.md` (recall@k, MRR, corpus fingerprint, threshold sweep) that U5b and U5c compare against.

## Project Conventions
- Rules consulted: `CLAUDE.md` (project), `docs/ai-engineering-upgrade-path.md` (U5, U5a), `docs/evals/baselines.md`, memory notes `user-runs-evals-themselves`, `baselines-from-langfuse`, `guide-defines-every-concept`, `mvp-rag-improve-not-advance`.
- Constraints they impose:
  - U5a changes eval data and eval tooling only. It changes no prompt, model, retrieval code, floor or note, so the "compare against the baseline" rule does not apply to it; U5a produces the new baseline.
  - The user runs the real-model evals and the blind ranking. Claude drafts, gives the commands, and reads the results from Langfuse afterwards. Claude does not launch real-model runs.
  - Tests mock the embedder and the LLM and never make real calls; real-model runs stay opt-in (`uv run pytest` only runs the pure parts).
  - Eval tooling lives under `app/modules/interviews/tooling/evals/` and shared eval helpers under `app/ai/evals/`; tests mirror these folders. A feature never imports another feature's `tooling/`.
  - No new dependency. No commit, push or staging: changes stay in the working tree.
  - Privacy: the saved postings are public job-ad text only; recruiter names, emails and phone numbers are removed. No interview answers or résumés enter the case files.
  - Run lint (`uv run --with ruff ruff check .`) and `uv run pytest`, then `graphify update .`.
  - `learnings.md` explains the concepts it uses in plain words first (recall@k, MRR, hard negative, distractor, corpus fingerprint, blind ranking), then where each lives in Cuewise.

## User Flow
The user of this slice is the maintainer, not a candidate. Nothing changes in the product.

1. Claude drafts the new retrieval cases and the extra generation setups; the maintainer supplies 8 real public postings.
2. The maintainer reviews every new expected-note label (and the new setups' keyword lists) before any baseline run.
3. The maintainer runs the generation eval (arms A, B, C, at least 2 repeats) and fills in the blind ranking sheet, then runs the ranking report.
4. The maintainer runs the retrieval eval on the new set. Claude reads both runs from Langfuse and writes the verdict, the decision, the gap list and the new baseline row.

## Requirements

### Functional
**A. Notes vs no notes (blind ranking)**
- Compare three arms with today's shipped prompt: A (no notes), B (notes by role and level only), C (notes ranked against the job description). The verdict is **A vs C**. B is reported, because interviews without a job description get filter notes.
- The blind sheet covers **about 10 setups that together cover all 8 roles**. Only 5 exist today for arms A, B and C (the 7 in the older baselines included 2 résumé-only extras), so at least 5 are added: fullstack, designer, qa and devops, plus one more. The added setups are generation-only (kept out of the shared eval cases, so the write, stream and decide baselines are untouched) and run only when no résumé arm (D or E) is selected. Each added setup gets its own keyword list, drafted by Claude and reviewed by the maintainer.
- The existing sheet behaviour holds for the larger set: arms in random order under neutral labels, the key in a separate file, a setup where an arm fails to produce a full question set is left out and counted.
- The rule metrics (competencies, skill coverage, valid replies, prompt tokens, retrieval start time) run for the same arms with at least 2 repeats on the same model, and are reported next to the verdict.
- **Verdict rule:** the notes arm (C) wins when it is ranked first in strictly more setups than A. A tie counts as "not shown". The per-setup results and the maintainer's free-text reasons are kept in `learnings.md`.
- **If the notes do not win**, U5a records the verdict and the decision to open a follow-up; it does not edit notes or prompts (that follow-up has its own spec and baseline comparison).

**B. Retrieval case set**
- Every cell of **role (8) × level (junior, mid, senior)** plus **intern for each of the 8 roles** (32 cells) has at least 1 case. Profile-kind cases (short-item queries) do not count toward a cell.
- At least **8 hard negatives**, one per role. A hard negative names a **distractor**: a note in the *same eligible pool* (same role and level) that looks similar but is wrong. The case passes when the expected note ranks above the distractor. The eval reports how many hard negatives the distractor outranked. A check also confirms that notes from another role or level never come back (the SQL filter removes them before ranking).
- At least **8 cases with two or more expected notes** (4 today).
- At least **8 messy postings**, from at least 6 different roles, each giving **two cases**: the raw posting text (what production embeds when there is no summary) and the saved summary (what production embeds normally). Boilerplate, benefits and company text stay in the posting.
- Each saved summary comes from the real summary prompt run once, by a small command the maintainer runs, and is stored with the prompt version and model the command recorded. It is not hand-edited; a poor summary is a finding, not something to fix by hand.
- New queries are written without copying note wording (the old set shared words with the notes because one author wrote both).
- Claude drafts the new cases and expected-note labels; **the maintainer reviews every label before the baseline run**, and the review is recorded.
- The corpus is not changed during U5a (a changed note moves the fingerprint and invalidates the measurement). A cell with no note that fits a realistic query is **not forced**: the case is left out and the cell is written into a gap list handed to U5b.

**C. Guard test**
- A unit test (no real calls) fails when: a cell has no case and is not a listed gap; there are fewer than 8 hard negatives, 8 multi-note cases or 8 messy postings; a hard negative's distractor is outside the case's eligible pool; a messy posting lacks its raw or summary case; an expected or distractor note key does not exist in the corpus. It passes on the shipped set.

**D. Run and record**
- The retrieval eval runs on the new set and reports, for vector and filter ranking, recall@5 and MRR overall and **per case kind**, so easy and hard cases can be told apart; plus the profile-vector result, the hard-negative result and the threshold sweep.
- `docs/evals/baselines.md` gets a **new retrieval row** (Langfuse run name, case count, corpus fingerprint, embedding model, vector and filter recall@5 and MRR, profile-vector result, hard-negative result, sweep summary). The old 26-case row stays, marked superseded.
- The 0.55 floor is not changed; the sweep is only recorded for U5c.
- The A/B/C generation run with the 10 or more setups is also recorded in `docs/evals/baselines.md` as a new generation row (per-arm skill coverage, valid replies, prompt tokens, noise margin from the repeats), so U5c's "only unused notes" change has a baseline on the same setups.
- The corpus fingerprint at the baseline run equals the fingerprint at the start of the slice.

### Non-Functional
- Real-model cost stays bounded: the retrieval eval costs embeddings only and is deterministic; the generation run costs real LLM calls and is run by the maintainer.
- The retrieval eval stays deterministic (saved summaries, no live summary call), so it has no noise margin of its own.
- Case and key files stay human-reviewable (one reviewable entry per case, stable ids).

## UX Requirements
Operator-facing only:
- The eval and the guard test name the problem precisely (which cell, which case id, which note key) and stop before any paid call when the set is invalid, the database is down or the notes are not ingested.
- The ranking report prints first-place counts per arm, the per-setup ranking and the verdict wording ("shown" / "not shown"), so it can be pasted into `learnings.md`.

## Constraints
- No change to app behaviour, prompts, models, note files, the 0.55 floor, or retrieval code (changes are limited to eval data, eval tooling and tests).
- Same model as the existing baselines (`gemini-3.5-flash-lite`) for the generation arms; same embedding model for retrieval.
- Provider request limits: an earlier generation run hit the daily request limit part-way (`docs/evals/baselines.md`), so the run may need to be split across days (assumption — verify).
- Depends on the pgvector database being up with the corpus ingested, and Langfuse keys in `.env`, for the baseline row.

## Blockers
- **Input needed from the maintainer:** 8 real public postings (at least 6 roles) before the messy-posting cases can be built.
- Settled with the maintainer: profile-kind cases do not count toward a cell; Claude drafts the keyword lists for the added setups and the maintainer reviews them; fewer than 8 ranked setups means re-running the missing ones (EC4).

## Edge Cases
Format: condition -> expected outcome.

- **EC1:** a role and level cell has no note that fits a realistic query -> the case is not written; the cell goes in the gap list in `learnings.md`, which is handed to U5b; the guard test accepts the listed gap; the corpus is not changed.
- **EC2:** the blind ranking is a tie, or the notes arm ranks first in fewer setups than A -> recorded as "not shown"; the decision is a follow-up slice; no notes or prompts are edited in U5a.
- **EC3:** an arm fails to produce a full question set for a setup -> that setup is left out of the sheet and counted in the report (existing behaviour, must hold for the larger set).
- **EC4:** fewer than 8 setups end up ranked after exclusions -> no verdict is written; the generation run is repeated for only the left-out setups and they are added to the sheet until at least 8 are ranked.
- **EC5:** the corpus is edited after the baseline run (fingerprint differs) -> the baseline row is not edited; a new baseline run and row are needed, and the mismatch is visible because the fingerprint is recorded in the row.
- **EC6:** the summary call fails or times out while saving a posting's summary -> retry later; no hand-written summary is substituted; the posting's two cases are only added once the real summary exists.
- **EC7:** a saved summary drops the job's key skills -> kept as produced and noted in `learnings.md` as a finding about the summary path; it is not hand-fixed.
- **EC8:** a hard negative's distractor is not in the same role and level pool, or an expected/distractor key is not in the corpus -> the guard test fails naming the case id and key; the eval refuses to run before any call.
- **EC9:** a posting contains a recruiter name, email address or phone number -> removed before the posting is saved; no contact details in any case file.
- **EC10:** the database is down or the notes are not ingested when the retrieval eval starts -> it stops before any call with a message (existing behaviour, must hold).
- **EC11:** the ranking sheet is filled in incompletely or with a bad value -> the report fails with the line and reason (existing behaviour, assumption — verify it still holds for the larger sheet).
- **EC12:** Langfuse keys are missing -> the retrieval eval still prints its local results, but the baseline row is not written until a Langfuse run exists, because the row names the run (assumption — verify).
- **EC13:** a generation repeat hits the provider's daily limit part-way -> the partial run is not used as a baseline; the missing repeats are run again, and the rows record which run each score came from.

## Acceptance Criteria
- [ ] **AC1:** The generation eval has at least 10 setups that together cover all 8 roles, and the blind sheet built from them (arms A, B, C) has random order, neutral labels and a separate key file.
- [ ] **AC2:** The rule-metric generation run for arms A, B, C has at least 2 repeats on the same model, and its numbers are written in `learnings.md` next to the ranking.
- [ ] **AC3:** After the maintainer fills in the sheet, the ranking report prints first-place counts per arm and the per-setup order, and `learnings.md` records the verdict ("shown" only if C was first in strictly more setups than A), the per-setup results and the decision it led to.
- [ ] **AC4:** If the verdict is "not shown", `git diff` shows no change to prompts, note files or retrieval code for U5a, and a follow-up is named in `learnings.md`.
- [ ] **AC5:** The retrieval case file has at least 1 non-profile case in each of the 32 role and level cells (8 roles × junior, mid, senior, plus intern), except cells listed as gaps in `learnings.md` (EC1).
- [ ] **AC6:** The case file has at least 8 hard negatives (at least one per role), each with a distractor in the same role and level pool, and the retrieval report prints how many were outranked by their distractor.
- [ ] **AC7:** A check shows that, for every case, no note from another role or level appears in the ranked list.
- [ ] **AC8:** The case file has at least 8 cases with 2 or more expected notes.
- [ ] **AC9:** The case file has at least 8 messy postings from at least 6 roles, each present as a raw-text case and a saved-summary case; each saved summary records the summary prompt version and model; no case contains an email address or phone number.
- [ ] **AC10:** `learnings.md` records that the maintainer reviewed every new expected-note label and the new setups' keyword lists before the baseline run.
- [ ] **AC11:** The guard test fails for each rule in the Guard test section (uncovered cell, too few hard negatives, multi-note cases or postings, distractor outside the pool, missing pair, unknown note key) and passes on the shipped set; each failure message names the case id, cell or key.
- [ ] **AC12:** The retrieval eval run on the new set prints recall@5 and MRR for vector and filter ranking overall and per case kind, plus the profile-vector result, and a Langfuse run exists for it.
- [ ] **AC13:** `docs/evals/baselines.md` has a new retrieval row with the Langfuse run name, case count, corpus fingerprint, embedding model, vector and filter recall@5 and MRR, profile-vector result, hard-negative result and sweep summary; the old 26-case row is kept and marked superseded.
- [ ] **AC14:** The corpus fingerprint recorded in the new row equals the one recorded at the start of the slice, and `RETRIEVAL_MIN_SIMILARITY` is still 0.55.
- [ ] **AC15:** `learnings.md` holds the gap list for U5b (role, level, topic of each cell that could not be covered) and explains recall@k, MRR, hard negative, distractor, corpus fingerprint and blind ranking in plain words first.
- [ ] **AC16:** `uv run pytest` and `uv run --with ruff ruff check` on the changed files pass, and `graphify update .` has been run.
- [ ] **AC17:** `docs/evals/baselines.md` has a new generation row for arms A, B and C on the 10 or more setups (at least 2 repeats), with the Langfuse run names, per-arm skill coverage, valid replies, prompt tokens and noise margin.
- [ ] **AC18:** The added setups run for arms A, B and C and are not run when arm D or E is selected; the shared eval cases file and the résumé profiles are unchanged.

## Out of Scope
- Editing notes or prompts when the notes do not win (separate follow-up; needs its own baseline comparison).
- Adding notes, fixing the note guide, ingest warnings, the report's retrieval shares and the test-log fix (U5b).
- Moving the 0.55 floor, round-robin filter mode, a per-file cap, passing only unused notes (U5c).
- An LLM judge or online evals (U6); hybrid search, reranking, query rewriting (removed from the path).
- Grounding feedback scoring in the notes (candidate follow-up slice).
- Claude launching real-model evals (the maintainer runs them).
- Expanding the profile-kind cases.

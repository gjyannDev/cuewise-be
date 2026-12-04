# Implementation Plan: U5n — Make the notes help

## Overview
Give the app a per-input-case switch for the reference notes (how many reach the prompt, 0 = none), teach the generation eval to compare arms per input case (with a JD, JD + résumé, résumé only, neither), run the maintainer's fresh sheet and three changes, then ship what the evidence says.

## Architecture & Design
- **App:** the input case is derived from what an interview has (a job description query, a profile query, both, neither). `RetrievalService` looks up how many notes that case gets from one constant mapping; 0 means it returns a skip with reason `notes_off` before any database or embedding call, so it logs and traces like every other outcome. The mapping starts at 6 for every case (no behaviour change) and is set in step 10 from the decisions.
- **Eval:** new arms run on a grouped set of 19 setups. Each arm is defined by what production would do, so a kept arm ships as a constant or prompt change with nothing re-implemented: A (no notes; profile kept when the setup has one), P (today's production notes), J (P's notes with the "JD leads" prompts), F (production with top 3 notes), N (production with no notes when a JD is given). The generation run writes a small sidecar next to the blind key with each setup's group and each arm's per-repeat competencies. The ranking step reads it to print a verdict per group with that group's rule.
- **Prompts:** "JD leads" is two new experiment versions (stream route, notes and profile variants). JSON twins for the blocking route are written only if the change is kept.

## Approaches Considered
| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. Per-input-case notes count inside `RetrievalService` | One place decides. The skip is logged and traced like the other outcomes, and the eval builds the same service with other counts, so eval = production. | **Yes**: business rule in the service layer (CLAUDE.md layers); no duplicate logic |
| B. `InterviewService.start` skips calling `retrieve` | No retrieval log or trace line for the skip unless duplicated; the eval could not reuse it | No |
| C. A setting per case in `.env` | Values change only through an eval decision, never per environment; adds config surface (YAGNI) | No |
| D. Extend the old arms B–E to the groups | Changes the meaning of arms the U5a and 8d baselines name; their runs could not be reproduced | No: new letters, old arms untouched |
| E. Ranking resolves groups by reloading eval data | Breaks when the data files change between run and ranking; no place for the variety numbers | No: a sidecar written at run time |

## Spec Requirements -> Implementation
- A. Setups and groups (4 groups, 8 / 5 / 3 / 3, keyword lists, per-group report) -> Steps 3, 6, 7
- B. Fresh starting verdict -> Step 8
- C. Changes to try (JD leads, top 3, no notes with a JD) -> Steps 4, 5, 9
- D. Keep rules (JD strict, résumé/neither rank + variety, check group, two winners) -> Steps 6, 10
- E. Ship the decision (per-case notes count, skip reason, prompt version, baseline row) -> Steps 1, 2, 10
- F. Record (learnings, observations, comparison files, upgrade path, artifact) -> Steps 8, 9, 11

## Implementation Steps
Checkpoint interval: every 3 steps. Steps 7, 8 and 9 also wait on the maintainer by nature.

1. **Per-input-case notes count in retrieval.**
   - Changes:
     - `InputCase` enum (jd, jd_resume, resume, neither) and `RetrievalSkip.notes_off` in constants.
     - `RETRIEVAL_TOP_K_BY_INPUT` mapping, every case 6.
     - A pure `input_case(query, profile_query)` helper.
     - `RetrievalService` takes the mapping (default: the constant). It reads the count for the interview's case before any database call: 0 returns `retrieval_skipped:notes_off` (no embed call, no notes); any other count is used for the ranking, the quota merge and the filter pick. The existing `top_k` argument stays as the value for every case when given.
   - Seam (confirmed): `RetrievalService.retrieve` and `input_case`.
   - Slices: each case maps correctly; 0 skips with the reason and the fake embedder is never called (EC9, EC15); a count of 3 gives 3 notes in vector, quota and filter mode; the default mapping returns exactly what it does today.
   - Files: `app/modules/interviews/constants/interviews_constants.py`, `app/modules/interviews/utils/interviews_knowledge_utils.py`, `app/modules/interviews/services/interviews_retrieval_service.py`, `tests/modules/interviews/services/test_retrieval_service.py`, `tests/modules/interviews/utils/test_knowledge_utils.py`.
   - Verify: `uv run pytest tests/modules/interviews/services/test_retrieval_service.py tests/modules/interviews/utils/test_knowledge_utils.py -q` + gate commands.
   - Test: first

2. **Report shows the new skip.** A retrieval line with `retrieval_skipped:notes_off` appears in the interview report's `reference_notes` fact (no mode, 0 notes, the outcome).
   - Seam: the report's public builder, as its existing tests use it.
   - Files: `app/modules/interviews/tooling/reports/interviews_report.py` (only if the line needs a change), the report's existing test file under `tests/modules/interviews/tooling/reports/`.
   - Verify: `uv run pytest tests/modules/interviews/tooling/reports -q` + gate commands.
   - Test: first

3. **Grouped setup set for the eval.**
   - Data in `generation_eval_keywords.json`, a new `u5n` section:
     - 3 new neither setups (role and level only, roles not yet in that group, keyword list empty like the 2 existing neither setups).
     - 3 résumé-only setups: `near-empty-data-intern` and `complete-behavioral-junior` with their existing profiles, plus one built from `strong-backend-mid`'s profile with the JD dropped; keyword lists drafted from the profile.
     - The 3 JD + résumé setups (same base setups as the profile arms D and E, new ids such as `strong-backend-mid+resume`).
   - A public loader returns the 19 setups with their group, derived by `input_case` from step 1, so eval and app agree on what a group is.
   - The shared eval cases file and `generation_eval_profiles.json` stay unchanged (AC1).
   - Seam (confirmed): the public setup loader.
   - Slices: group counts 8 / 5 / 3 / 3; ids are unique and the résumé variants differ from their base ids; each résumé setup resolves an existing profile; a data error names the setup id.
   - Files: `app/modules/interviews/data/generation_eval_keywords.json`, `app/modules/interviews/tooling/evals/interviews_rag_evals.py`, `tests/modules/interviews/tooling/evals/test_generation_groups.py` (new).
   - Verify: `uv run pytest tests/modules/interviews/tooling/evals -q` + gate commands.
   - Test: first

4. **New arms A / P / J / F / N on the grouped set.**
   - `ALL_ARMS` gains P, J, F, N.
   - A run whose arms include any of them uses the grouped set and only accepts A plus those letters. Mixing with B–E is refused with a message, and the old arms behave exactly as before.
   - Per setup:
     - A: no notes; the profile when the setup has one.
     - P: `RetrievalService` with the production mapping, the JD and the profile query, as the app calls it.
     - J: P's notes, with the prompt pinned to the step 5 versions.
     - F: the service with 3 for every case.
     - N: the service with 0 for jd and jd_resume.
   - `simulate_main_questions` gains optional pinned prompt versions (the context manager already supports pinning).
   - Each run records its notes fingerprint as today (EC11) and prints the retrieval mode per setup, so a résumé-only fallback to filter mode is visible (EC8).
   - Seam (unconfirmed, confirm at implement): `run_generation` with the fake chat model, fake embedder and SQLite repo, as `test_generation_arms.py` does.
   - Files: `app/modules/interviews/tooling/evals/interviews_rag_evals.py`, `app/modules/interviews/tooling/evals/interviews_evals.py` (the `--arms` help text), `tests/modules/interviews/tooling/evals/test_generation_arms.py`.
   - Verify: `uv run pytest tests/modules/interviews/tooling/evals -q` + gate commands.
   - Test: first

5. **"JD leads" prompts.**
   - New `interviewer_v9.md` (v7 with the notes framed as a check on level and coverage, not topics; the JD picks the topics) and `interviewer_v10.md` (v8 with the same change), registered as `experiment` versions with version, sha256, date, note and variables. v7 and v8 stay live.
   - Use `prompt-engineering-patterns` for the wording; a one-line diff note in each registry entry.
   - Files: `app/prompts/interviewer_v9.md`, `app/prompts/interviewer_v10.md`, `app/prompts/prompt_registry.json`.
   - Verify: existing `uv run pytest tests/ai/prompts -q` (the registry and sha checks) + gate commands.
   - Test: skip (prompt text; the eval judges it)

6. **Per-group verdict with variety.**
   - The generation run writes `<sheet>.groups.json`: setup -> group, and per arm the competencies each repeat's main questions hit (from the keyword map).
   - Public pure functions:
     - **Variety summary:** per group and arm, the mean distinct competencies across both repeats, and A's noise margin as the mean |r1 − r2| of A's per-repeat distinct competencies.
     - **Group verdicts:**
       - jd: the notes arm must be first in strictly more setups than A; a tie is not shown (EC2).
       - resume and neither: notes stay unless A is first in strictly more setups and the notes don't beat A's variety by more than A's margin; ties keep the notes.
       - jd_resume: only prints both counts, and whether the jd decision's arm is first in at least as many setups there (EC13).
       - Minimum ranked setups: jd 6, resume and neither 3, jd_resume 2. Fewer gives "no verdict" (EC7, EC14).
   - `run_ranking` prints these per group after the overall count; a sheet without a sidecar prints only the overall count, as today. A bad sheet still fails with line and reason.
   - Seam (confirmed): the two public functions.
   - Slices: one per rule and edge case above.
   - Files: `app/modules/interviews/tooling/evals/interviews_rag_evals.py`, `tests/modules/interviews/tooling/evals/test_ranking_verdict.py`.
   - Verify: `uv run pytest tests/modules/interviews/tooling/evals -q` + gate commands.
   - Test: first

7. **Maintainer review of the new setups (handoff).**
   - Claude lists the 6 new setups and their keyword lists; the maintainer reviews them; the review and any changes are recorded in `learnings.md`. No paid run before this.
   - Files: `docs/features/u5n-notes-help/learnings.md` (new), `docs/features/u5n-notes-help/task.md`.
   - Verify: gate commands.
   - Test: skip (human review)

8. **Fresh sheet (maintainer runs, maintainer ranks).**
   - Command: `--task generation --arms A,P --repeat 2 --seed <new> --note "U5n fresh sheet"`. The maintainer ranks `blind_ranking.md` without opening the key, then runs `--task ranking`.
   - Claude reads the runs and scores from Langfuse (v3 endpoints) and records in `learnings.md`: the run names, the per-group verdicts, variety, the rule metrics, and a new generation baseline row in `docs/evals/baselines.md`.
   - **EC1:** if the jd group favours P, stop: steps 9's runs are skipped, the decisions come from this sheet, and `learnings.md` notes that U5b may go first.
   - Files: `docs/features/u5n-notes-help/learnings.md`, `docs/evals/baselines.md`.
   - Verify: gate commands.
   - Test: skip (real-model run; the maintainer runs it)

9. **Change runs (one per change).**
   - Commands: `--arms A,J`, `--arms A,F`, `--arms A,N`, each with `--repeat 2`, a new seed and a note.
   - Each sheet that could keep a change is ranked by the maintainer. Claude may pre-rank a clearly losing one, labelled as an AI judge (EC12).
   - Claude writes `docs/evals/u5n-jd-leads-vs-baseline.md`, `u5n-top3-vs-baseline.md` and `u5n-no-notes-with-jd-vs-baseline.md`: Langfuse run names, per-repeat scores, baseline (step 8), noise margin, per-group verdict.
   - A run hit by the daily limit is re-run, never used partially (EC6). A sheet whose key was seen is redone with a new seed (EC10). A fingerprint differing from `754d0f978b7a` is not compared (EC11).
   - Files: the three comparison files, `docs/features/u5n-notes-help/learnings.md`.
   - Verify: gate commands.
   - Test: skip (real-model runs; the maintainer runs them)

10. **Ship the decisions.**
    - Set `RETRIEVAL_TOP_K_BY_INPUT` per group from steps 8–9:
      - 0 where the notes are off.
      - 3 where top 3 was kept.
      - jd_resume follows the jd decision only if the check allows (EC13).
      - Two winners in one group: more first places, then fewer prompt tokens (EC4).
      - None kept: the written decision still sets the mapping (EC5).
    - If "JD leads" is kept: add `interviewer_v9_json.md` and `interviewer_v10_json.md`, route v9/v10 and their JSON twins live, archive v7/v8 and their twins, and sync per the U4 workflow. This applies only if J was kept with a JD and, in every other group where notes stay, J was first over A in at least as many setups as P was on the fresh sheet; otherwise it is not shipped.
    - Add a test that pins the shipped mapping per case.
    - Files: `app/modules/interviews/constants/interviews_constants.py`, `tests/modules/interviews/services/test_retrieval_service.py`, and if J is kept `app/prompts/interviewer_v9_json.md`, `app/prompts/interviewer_v10_json.md`, `app/prompts/prompt_registry.json`.
    - Verify: `uv run pytest -q` + gate commands.
    - Test: after (the values come from the runs)

11. **Record and close.**
    - `learnings.md`:
      - every change and its result
      - the decision per group
      - observations handed on: the note format suits feedback and follow-ups; multi-skill postings need query rewriting
      - plain-words definitions: blind ranking, arm, input case, topic variety, noise margin, filter and vector mode
      - the eval log
    - `docs/evals/baselines.md` row(s) for each kept change or "no notes" decision.
    - The U5n section and Progress list in `docs/ai-engineering-upgrade-path.md`, including the per-group keep rule.
    - The "Cuewise Upgrade Path" artifact (slug `cc707d38-2777-44e5-a91f-0c8da4783b5a`).
    - Run `graphify update .`.
    - Files: those docs, `docs/features/u5n-notes-help/task.md`.
    - Verify: gate commands.
    - Test: skip (docs)

## Affected Files & Patterns
- `interviews_retrieval_service.py`: count per input case, new skip. Follow the existing `_skipped` / `_finish` pattern so the skip is logged and traced with ids and counts only.
- `interviews_constants.py`: `InputCase`, `RetrievalSkip.notes_off`, `RETRIEVAL_TOP_K_BY_INPUT`, next to `RETRIEVAL_TOP_K` and `RETRIEVAL_PROFILE_SLOTS`.
- `interviews_knowledge_utils.py`: `input_case`, beside `query_text`.
- `interviews_rag_evals.py`: grouped setups, new arms, sidecar, per-group verdict. Follow the existing `ExtraSetup`, `build_sheet`, `ranking_verdict` and `_arm_notes` patterns; the old arms and sheets keep working.
- `app/prompts/`: v9, v10 (and JSON twins if kept). Follow the U4 registry entry format.
- Risks:
  - `interviews_rag_evals.py` is 1,675 lines with a complex `run_generation`. Keep the new code in small public functions and avoid growing `run_generation`'s branches.
  - The step 1 skip must happen before the eligible-chunks query so a "no notes" case costs nothing.
  - The JD + résumé quota with a count of 3 gives 1 JD note + 2 profile notes. F measures exactly that, so it ships as measured.

## Testing Strategy
- Framework & command: pytest, `uv run pytest -q` (doubles in `tests/fakes/`, SQLite repo for retrieval, no real calls).
- Gate commands: `uv run pytest -q`, `uv run --with ruff ruff check app tests`, `tests/test_layers.py` (part of pytest; layer and import rules), `graphify update .` at the end.
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 3, 7 | first / skip | review recorded by hand |
| AC2 | 6 | first | |
| AC3 | 8 | skip | real run; Langfuse read |
| AC4 | 9 | skip | comparison files |
| AC5 | 6, 9 | first / skip | rules tested; applied by hand to real sheets |
| AC6 | 5, 10 | skip / after | |
| AC7 | 1, 10 | first / after | |
| AC8 | 2 | first | |
| AC9 | 8, 10, 11 | skip | |
| AC10 | 11 | skip | |
| AC11 | 11 | skip | |
| AC12 | every step | gate | |
| EC1 | 8 | skip | decision branch |
| EC2 | 6 | first | |
| EC3 | 6, 10 | first / after | |
| EC4 | 10 | after | |
| EC5 | 10 | after | |
| EC6 | 9 | skip | process |
| EC7 | 6 | first | |
| EC8 | 4 | first | mode printed per setup |
| EC9 | 1 | first | |
| EC10 | 8, 9 | skip | process |
| EC11 | 4, 9 | first / skip | fingerprint recorded; compared by hand |
| EC12 | 9 | skip | process |
| EC13 | 6, 10 | first / after | |
| EC14 | 6 | first | |
| EC15 | 1 | first | |

- Must verify, not assume: provider daily limits on a 19-setup × 2-arm × 2-repeat run (about 228 calls); Langfuse v3 scores endpoint shape.
- Open questions: none (every EC has an outcome).
- Known baseline failures: none seen (U5a final: 2795 passed, 10 skipped).

## Blockers & Resolutions
- The maintainer's review of the new setups -> Step 7 checkpoint; no paid run before it.
- The maintainer's fresh ranking may end the change runs -> Step 8, EC1 branch.
- Change 3 duplicates part of the fresh sheet's comparison -> run anyway as its own arm (the maintainer's choice during grilling), so its sheet is a second, independent judgement.

## Trade-offs & Rationale
- A count of 0 rather than a separate on/off flag: one constant covers "off", "fewer" and "today". Every decision is one value per case.
- A prompt change ships for all groups or none: per-group prompt routing would add variants and routes for a change that may not be kept.
- Top 3 rather than a floor of 0.60: U5a's sweep shows 0.60 drops about 0.4 notes and does nothing in filter mode, so it can't move the ranking.
- Sidecar file: ranking needs the groups and variety from the run. Putting them in the key file would break its format; reloading data at ranking time could drift.

## Project Rules Applied
- CLAUDE.md layers: the rule lives in a service, the eval in `tooling/`. No LangChain or vendor SDK outside `app/ai/` and the feature's `ai/` folder.
- Prompts are data: new versions are registry files, never inline. The old versions stay for the A arm and comparison.
- AI-change rule: same model, at least 2 repeats, a comparison file per change, baseline rows.
- The maintainer runs real-model evals; no commits by Claude; privacy (ids and counts only in logs and traces; synthetic setups).

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx | eval runner, arms, prompt routes, retrieval service, report fact located |
| graphify | interviewer prompt and notes, eval arms and ranking map |
| grilling (direct via AskUserQuestion) | change 3 run, top 3, one prompt for all groups, seams |
| ponytail (applied) | one count mapping instead of flags or settings; JSON twins only on keep |
| prompt-engineering-patterns | to be used in step 5 for the v9/v10 wording |
| llm-evaluation | per-group rules, variety margin, AI-judge caveat |

## Ready to Implement
- All spec requirements mapped to steps; every AC and EC mapped, none uncovered.
- Gate commands listed; every step names files and a verification command.
- Approaches considered; checkpoint every 3 steps.
- Deviations from spec: none. The spec's with-JD group wording was corrected (8 JD setups, 6 ranked in U5a) during planning.

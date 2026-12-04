# Feature: U5n — Make the notes help

## Problem
Every interview gets up to 6 reference notes at start, from the notes for its role and level: ranked against the job description (with a résumé too: 4 from the job description and up to 2 from the profile, by a fixed quota), ranked against the résumé's profile when there is no job description, or a seeded pick when there is neither. The notes reach the interviewer prompt for every main question (follow-ups never see them). They cost about 610 extra prompt tokens per call and about 350 ms of retrieval before the first question.

U5a's blind ranking (2026-12-03, `docs/features/u5a-measure/learnings.md`) put the no-notes arm A first in 6 of 8 setups and the production notes arm C first in 1: verdict "not shown". Without notes the model built questions from the job description and named its details; with notes the questions drifted to the notes' general topics. The notes only won on the broad senior DevOps posting. Two caveats keep this from being the final word:

1. The verdict is an AI judge's (Claude ranked the sheet at the maintainer's request), and that sheet is no longer blind.
2. The 8 ranked setups were mostly job-description setups. Only 2 had neither a job description nor a résumé (`near-empty-data-intern`, `complete-behavioral-junior`), none was résumé-only and none had a job description and a résumé together, so the cases where the notes are most likely to help were barely measured.

## Goal
A written, eval-backed decision, **per input case**, on whether and how the notes reach the interviewer prompt, shipped in the app:
- **With a job description**, **résumé only**, **neither**: each gets its own verdict from a blind ranking. **Job description + résumé** is a small check group: the with-JD decision reaches it only if it is not worse there.
- A change is kept only when the evidence says so; "none kept" is a valid end, with the decision (for example "no notes when a job description is given") written down and shipped.
- The starting verdict is the maintainer's own, on a fresh blind sheet.

## Project Conventions
- Rules consulted: `CLAUDE.md` (project), `docs/ai-engineering-upgrade-path.md` (U5n, U5c), `docs/evals/baselines.md`, `docs/features/u5a-measure/` (spec, learnings), memory notes `user-runs-evals-themselves`, `baselines-from-langfuse`, `guide-defines-every-concept`, `u4-prompt-registry-decision`, `mvp-rag-improve-not-advance`.
- Constraints they impose:
  - This is an AI change (prompt, retrieval use): every change is run against the baseline with the same model (`gemini-3.5-flash-lite`) and at least 2 repeats, and each comparison gets its own file `docs/evals/u5n-<change>-vs-baseline.md` (Langfuse run names, score per repeat, baseline, noise margin, verdict), linked from `learnings.md`.
  - The maintainer runs every real-model eval; Claude gives the commands and reads results from Langfuse (v3 endpoints). Claude never launches real-model runs. Whoever ranks a sheet never opens its key file.
  - A changed interviewer prompt is a new version in the central prompt registry (version, sha256, date, note, variables); the old version stays for the A arm and for comparison. Prompt text stays out of code.
  - Layers: route → controller → service → repository. Retrieval decisions stay in the service; LangChain and the embedder stay in `app/ai/` and the feature's `ai/` folder. Eval tooling stays under `app/modules/interviews/tooling/evals/`.
  - Tests mock the LLM and embedder (doubles in `tests/fakes/`); real-model runs stay opt-in.
  - Privacy: new setups and résumé-only profiles use made-up or public text; no real candidate data; nothing logs raw answers or résumés.
  - No new dependency. No commit, push or staging.
  - Gates: `uv run pytest`, `uv run --with ruff ruff check` on changed files, `graphify update .`.
  - `learnings.md` defines each concept in plain words first (blind ranking, arm, input case, topic variety, noise margin, filter vs vector mode), then where it lives in Cuewise.
  - Keep `docs/ai-engineering-upgrade-path.md` (U5n section, Progress list) and the "Cuewise Upgrade Path" artifact in step when U5n's status changes.

## User Flow
The user of this slice is the maintainer. Candidates see the result only through the shipped decision.

1. Claude adds the new setups (3 with neither, 3 résumé-only) and their keyword lists; the maintainer reviews them before any run.
2. **Fresh sheet.** The maintainer runs the generation eval (arm A and the production notes arm, all setups, 2 repeats, a new `--seed`), ranks the new blind sheet without opening the key, then runs the ranking report. Claude records the per-group verdict as U5n's starting point.
3. If the with-JD verdict already favours today's notes (EC1), U5n stops trying changes; the per-group decisions are recorded and shipped.
4. Otherwise, for each change (one per run): Claude implements it as a selectable arm, the maintainer runs A + candidate (2 repeats), Claude may pre-rank a clearly losing sheet as an AI judge (labelled as such), and the maintainer ranks any sheet whose change could be kept. Claude writes the comparison file.
5. Claude ships the decision per input case in the app, adds the baseline row(s), and updates the upgrade path and the artifact.

## Requirements

### Functional
**A. Setups and groups**
- "Résumé" means the stored candidate profile with `use_profile` on. An interview whose user has a profile but leaves `use_profile` off belongs to the with-JD or neither group, as today.
- On every sheet, the notes arm means today's production behaviour for that group: notes ranked against the job description (with the 4 + 2 profile quota when there is a résumé), against the profile alone, or picked at random when there is neither.
- The generation eval groups its setups by input case:
  - **With a job description:** the 8 job-description setups of U5a's run (`strong-backend-mid`, `long-history-backend-senior`, `long-job-description-frontend-junior` and the 5 `notes-*` setups; 6 were ranked in U5a, 2 were left off its sheet).
  - **Neither:** the 2 existing (`near-empty-data-intern`, `complete-behavioral-junior`) plus 3 new ones with role and level only, each a different role from the others in the group.
  - **Résumé only:** 3 new ones, each built from an existing résumé profile with no job description.
  - **Job description + résumé (check group):** the 3 existing setups with both (`strong-backend-mid`, `long-history-backend-senior`, `long-job-description-frontend-junior` with their résumé profiles). Their sheet ids differ from the same setups without a résumé, so the two are never confused.
- Each new setup has its own keyword list, drafted by Claude and reviewed by the maintainer before any run. The shared eval cases (write, stream, decide baselines) and the existing résumé profiles stay unchanged.
- The ranking report prints first-place counts and the verdict **per group**, next to the overall count.

**B. Fresh starting verdict**
- A new generation run with a new seed builds a fresh blind sheet for arm A and the production notes arm on every setup (random order, neutral labels, separate key file, as today).
- The maintainer ranks it. Its per-group verdict and the rule metrics become U5n's starting point and are recorded in `learnings.md` and as a baseline row.

**C. Changes to try (one per eval run)**
1. **JD leads:** a new interviewer prompt version in which the job description decides the topics and the notes only check level and coverage (not topics to ask about).
2. **Fewer notes:** fewer notes reach the prompt (a smaller top count, or a higher similarity floor where vector mode applies; the U5a sweep showed recall holding up to 0.60).
3. **Notes only without a job description:** no notes when a job description is entered; unchanged otherwise. "Without" means no job description entered; there is no vague-JD detector.
- Each change runs as A + candidate arm on all three groups, 2 repeats, same model as the baseline.

**D. Keep rules**
- **With a job description:** a change is kept only if its notes arm is first in strictly more setups of the group than arm A. A tie is "not shown".
- **Résumé only and neither:** notes stay on unless arm A is first in strictly more setups of the group **and** the notes add no topic variety. **Topic variety** = distinct competencies across both repeats' main questions, per setup. Notes add variety when their group mean beats A's by more than the spread between A's own repeats (A's noise margin). Ties keep the notes.
- **Job description + résumé (check group):** it gets no keep rule of its own. The with-JD decision applies to it only if, on its setups, the arm that decision picks is first in at least as many setups as the other arm. Otherwise these interviews keep today's behaviour (4 job-description notes and up to 2 profile notes), and the mismatch is recorded.
- Two changes that are both kept in a group: keep the one with more first places over A; on a tie, the one with fewer prompt tokens. Changes are not combined without a run of their own.
- Every verdict reports the rule metrics next to it: skill coverage, valid share, distinct competencies, prompt tokens, retrieval start time, errored items.

**E. Ship the decision**
- The app applies the decision per input case. If the decision for a group is "no notes", interviews in that group skip retrieval and send no notes, and the skip is recorded with its own reason, so the interview report's mode counts show it.
- A kept prompt change becomes the production interviewer prompt version; the old version stays in the registry.
- Each kept change, or a "no notes" decision, gets a new generation baseline row in `docs/evals/baselines.md`.

**F. Record**
- `learnings.md` holds every change tried with its result (kept or not), the per-group decisions and the reasons.
- It also records, as observations handed on (not acted on): the Probe/Strong/Weak/Follow-up note format suits follow-up decisions and feedback scoring more than first questions (the feedback-grounding candidate slice), and multi-skill postings get notes for only one skill (query rewriting, a later slice).

### Non-Functional
- No interview fails or slows because of U5n: retrieval keeps its time cap and fallbacks; a "no notes" decision removes the retrieval wait for that group.
- Cost stays bounded: change runs carry two arms, not three; a run hit by the provider's daily limit is split, not used partially (EC6).
- Sheets and key files stay human-readable with stable setup ids.

## UX Requirements
Operator-facing only:
- The ranking report prints per-group first-place counts, the per-setup order and the verdict wording ("shown" / "not shown" for with-JD; "notes stay" / "notes off" for the other groups), ready to paste into `learnings.md`.
- Pre-ranked sheets by Claude are labelled as an AI judge's ranking in `learnings.md` and in the comparison file.

## Constraints
- Same generation model as the U5a baselines (`gemini-3.5-flash-lite`), same embedding model, notes corpus unchanged (fingerprint `754d0f978b7a`). A corpus change belongs to U5b and would invalidate the comparison.
- Provider request limits may split a run across days (assumption — verify).
- Needs the pgvector database with the corpus ingested and Langfuse keys in `.env`.
- The maintainer's time for ranking: one fresh sheet (about 19 setups × 2 arms) plus one sheet per change that could be kept.

## Blockers
- **Before any run:** the maintainer's review of the 6 new setups and their keyword lists.
- **Before any change run:** the maintainer's fresh ranking (step 2), since it may end the change runs (EC1).

## Edge Cases
- **EC1:** the fresh sheet puts the production notes arm first in strictly more with-JD setups than A -> U5n tries no changes; the decision is "notes stay as they are" for that group; the résumé-only and neither verdicts from the same sheet are still recorded and shipped; `learnings.md` notes that U5b may come first.
- **EC2:** a change ties A in the with-JD group (equal first places) -> "not shown"; not kept.
- **EC3:** a change wins with a job description but loses on the résumé-only or neither group -> kept for the group it won only; each group's decision is applied on its own.
- **EC4:** two changes are both kept in the same group -> the one with more first places over A is kept; on a tie, the one with fewer prompt tokens; the other is recorded as "also won" and not shipped.
- **EC5:** no change is kept in any group -> valid end; the decision per group is written down (for example "no notes when a job description is given", notes stay for résumé only and neither) and shipped.
- **EC6:** a repeat hits the provider's daily limit part-way -> the partial run is not used; the missing repeats are run again and the rows name the run each score came from.
- **EC7:** an arm fails to produce a full question set for a setup -> that setup is left off the sheet and counted (existing behaviour). If a group then has fewer than 3 ranked setups (with JD: fewer than 6), no verdict for that group; only the left-out setups are re-run.
- **EC8:** a résumé-only setup's résumé ranking clears no note above the floor -> retrieval falls back to filter mode as today; the setup stays in the résumé-only group and its retrieval mode is reported.
- **EC9:** a "no notes" decision is shipped for a group and an interview of that group starts -> no retrieval call, no notes in the prompt, the interview runs as arm A; the skip reason is recorded and visible in the report.
- **EC10:** the ranker opens the key file or the sheet's order was already shown -> the sheet is not blind any more; it is not used for a verdict and a fresh run with another seed is needed.
- **EC11:** the corpus fingerprint differs from `754d0f978b7a` at a run -> that run is not compared to the baseline; the cause (a U5b edit) is resolved first.
- **EC12:** Claude pre-ranks a sheet and the change looks keepable -> the maintainer ranks it; only the maintainer's ranking can keep a change.
- **EC13:** "no notes with a job description" is decided, but in the job description + résumé group the notes arm is first in more setups than A -> interviews with both keep today's notes (4 + up to 2 profile notes); interviews with a job description and no résumé get no notes; the split is recorded in `learnings.md`.
- **EC14:** fewer than 2 job description + résumé setups end up ranked -> no check result; that group keeps today's behaviour and only the left-out setups are re-run.
- **EC15:** a group's decision is "no notes" and the embedder is down or slow at start -> no change: that group makes no retrieval call, so it can't degrade; other groups degrade to the random pick as today.

## Acceptance Criteria
- [ ] **AC1:** The generation eval has the three groups with 8, 5 and 3 setups plus the job description + résumé check group with 3, each new setup has a keyword list, `learnings.md` records the maintainer's review of them, and the shared eval cases and existing résumé profiles are unchanged.
- [ ] **AC2:** The ranking report prints first-place counts and a verdict per group plus the overall count, and fails with the line and reason on an incomplete or bad sheet.
- [ ] **AC3:** `learnings.md` records the maintainer's fresh-sheet verdict per group (run names, first places, rule metrics, 2 repeats, new seed) and a baseline row for it exists in `docs/evals/baselines.md`.
- [ ] **AC4:** Each change tried (JD leads, fewer notes, notes only without a JD; unless EC1 ends them) has a comparison file `docs/evals/u5n-<change>-vs-baseline.md` with Langfuse run names, per-repeat scores, baseline, noise margin and per-group verdict, linked from `learnings.md`.
- [ ] **AC5:** A with-JD change is marked kept only if its notes arm was first in strictly more setups than A on a sheet the maintainer ranked; résumé-only and neither verdicts follow the rank + variety rule, with topic variety and A's noise margin reported.
- [ ] **AC6:** A kept prompt change exists as a new registered interviewer prompt version and is the production version; the previous version is still in the registry.
- [ ] **AC7:** For a group whose decision is "no notes", a unit test (fake embedder) shows that an interview of that group makes no retrieval call, sends no `<reference_notes>` block, and records the skip reason; groups whose decision is "notes stay" behave as before. A job description + résumé interview follows the check group's outcome (EC13).
- [ ] **AC8:** The interview report shows the new skip reason in its retrieval mode counts.
- [ ] **AC9:** `docs/evals/baselines.md` has a new generation row for each kept change or "no notes" decision (run names, per-arm skill coverage, valid share, prompt tokens, noise margin).
- [ ] **AC10:** `learnings.md` lists every change tried with its result, the decision per group, the feedback-format and query-rewriting observations, and plain-words definitions of blind ranking, arm, input case, topic variety, noise margin, filter and vector mode.
- [ ] **AC11:** The U5n section and Progress list in `docs/ai-engineering-upgrade-path.md` and the "Cuewise Upgrade Path" artifact show U5n's outcome.
- [ ] **AC12:** `uv run pytest` and `uv run --with ruff ruff check` on changed files pass, and `graphify update .` has been run.

## Out of Scope
- **Note content edits** (rewording or adding notes): U5b; they change the corpus fingerprint.
- **Query rewriting** for multi-skill postings: later slice; recorded as an observation.
- **Notes for follow-ups or feedback scoring:** the feedback-grounding candidate slice; recorded as an observation.
- **Detecting a vague job description:** needs its own eval; U5n treats only "no job description entered" as without.
- **Filter-mode pick order (round-robin) and the floor as a retrieval-quality change:** U5c. U5n only uses a higher floor as one way of passing fewer notes.
- **Combining kept changes** without a run of their own.

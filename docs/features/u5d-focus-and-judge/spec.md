# Feature: U5d — Focus the questions

Trimmed for the MVP on 2026-12-06. The third part of the original U5d (one note per main question for the follow-up decision and the feedback scoring) moved to the post-MVP slice **PM1** in `docs/ai-engineering-upgrade-path.md` ("After the MVP"). Its settled design is kept in `plan.md`, section "Moved to PM1".

## Problem
U5n (2026-12-04, `docs/features/u5n-notes-help/learnings.md`) showed that, when writing questions, the reference notes compete with the job description and the résumé, which are there to focus the interview. It shipped `RETRIEVAL_TOP_K_BY_INPUT`: interviews with a job description, a résumé or both get no notes, and interviews with neither keep 6. Two smaller problems remain for the MVP:

1. **Loose topics.** With a job description and/or a résumé, the interviewer picks each main question's topic with no deliberate order tied to what the candidate gave. It may skip the skills the job and the résumé both name, or never probe a gap between them.
2. **Notes not checked as rubrics.** Each note is meant as a rubric (what to probe, a strong answer, a weak answer), but nothing checks that a section has both a Strong and a Weak answer. Some don't, for example `backend-fundamentals.md#SQL and data modelling`. The note guide's commands are also stale: the ingest module moved to `tooling.ingest`, and `parse_note` now takes the splitter.

## Goal
Two parts, each with its own evidence:
- **Part 1 (step 5), notes ready to judge with:** ingest warns about sections that can't serve as a rubric, and the note guide's commands run as written. Plain code and docs, no eval. This prepares the notes for PM1.
- **Part 2 (step 6), a topic order per input case** in the interviewer prompt. It's kept **per input case** only if the maintainer's blind ranking puts it first in strictly more setups than U5n's shipped behaviour.

Notes stay exactly as U5n shipped them: no notes with a job description and/or a résumé, 6 notes with neither, used only when writing questions. The guiding principle: what the candidate gave decides what to ask.

## Project Conventions
- Rules consulted: `CLAUDE.md` (project), `docs/ai-engineering-upgrade-path.md` (U5d, U5c, PM1), `docs/evals/baselines.md`, `docs/features/u5n-notes-help/` (spec, learnings section 9), memory notes `user-runs-evals-themselves`, `baselines-from-langfuse`, `guide-defines-every-concept`, `u4-prompt-registry-decision`, `u5n-notes-decision-u5d-next`, `ai-restructure-followups`.
- Constraints they impose:
  - **Part 2 is an AI change:**
    - It's run against the baseline with the same model (`gemini-3.5-flash-lite`, as U5n) and at least 2 repeats.
    - The comparison gets its own file, `docs/evals/u5d-topic-order-vs-baseline.md`: Langfuse run names, the count for each repeat, the baseline, the noise margin and the verdict. `learnings.md` links to it.
    - Each kept case gets a baseline row in `docs/evals/baselines.md`.
  - The maintainer runs every real-model eval. Claude gives the commands and reads results from Langfuse (v3 endpoints, keys from `.env`, never printed). Whoever ranks a sheet never opens its key file first.
  - Every changed prompt is a new version in the central prompt registry (`app/prompts/prompt_registry.json`), as whole files with no blocks or sets. The old versions stay for the baseline arm. Prompt text stays out of code.
  - Layers: route → controller → service → repository. Eval tooling stays under `app/modules/interviews/tooling/`.
  - Tests mock the LLM (doubles in `tests/fakes/`). Real-model runs stay opt-in.
  - Privacy: setups use made-up or public text. Warnings and logs never quote note, answer or résumé text.
  - No new dependency, no migration. No commit, push or staging.
  - Gates: `uv run pytest` (known baseline after U5n: 2871 passed, 10 skipped), `uv run --with ruff ruff check` on changed files, `graphify update .`.
  - `learnings.md` defines each concept in plain words first (rubric, topic order, input case, blind ranking, noise margin), then says where it lives in Cuewise.
  - Keep `docs/ai-engineering-upgrade-path.md` (U5d section, Progress list) and the "Cuewise Upgrade Path" artifact in step when U5d's status changes.
  - AI restructure follow-ups F1–F6 aren't part of U5d (F5, splitting `interviews_context.py`, stays for later by the maintainer's decision).

## User Flow
The maintainer is the user of this slice. Candidates see the result only through better-focused questions.

1. **Part 1.** Claude adds the ingest warnings and fixes the note guide. The maintainer runs ingest and sees which sections lack a Strong or Weak answer.
2. **Part 2.**
   1. Claude adds the topic-order interviewer prompt versions as a selectable arm.
   2. The maintainer runs the generation eval (U5n's shipped behaviour vs the topic order, all grouped setups, 2 repeats, a new seed) and ranks the blind sheet without opening the key.
   3. Claude reads the per-case verdict and ships the order for the input cases that won.
3. Claude writes the comparison file, the baseline rows, `learnings.md`, and updates the upgrade path and the artifact.

## Requirements

### Functional
**Part 1: notes ready to judge with**
- At ingest, each note section is checked for its Strong and Weak answers. It warns if the section has no Strong answer, no Weak answer, more than one Strong, or more than one Weak. The last two are the "looks like two ideas" check.
- A warning names the note key (`file.md#Heading`) and the reason, never note text. Warnings don't stop ingest and sit alongside the existing corpus warnings.
- Every command in `docs/features/knowledge-base-rag/note-guide.md` runs as written against the current code.

**Part 2: a topic order per input case**
- The interviewer prompt used for each input case states the order for choosing main-question topics:
  - **Job description + résumé:** first, skills both name (verify the claim at the job's level). Then skills the job description needs that the résumé doesn't show (probe the gap). Then standout résumé experience relevant to the role.
  - **Job description only:** the job description's must-haves, one per question. Then its nice-to-haves. Then the role's core competencies.
  - **Résumé only:** skills used in real roles or projects (verify depth). Then skills listed with no project behind them. Then the role's core competencies the résumé doesn't show.
  - **Neither:** unchanged (role and level, the 6 notes suggest topics).
- The order applies to main questions only. Follow-up behaviour is unchanged.
- The generation eval can run U5n's shipped behaviour (baseline arm) and the topic order (candidate arm) on U5n's grouped setups, and prints the first-place count and verdict per input case.
- Shipping is per input case: a case whose ranking doesn't favour the topic order keeps U5n's prompt.

### Non-Functional
- **Latency and cost:** the topic order adds a few prompt lines and no calls. Start and answer turns gain no measurable wait. Prompt tokens per write call stay logged as today.
- **Security:** the job description and résumé stay untrusted input in their existing tagged blocks. The order is an instruction in the prompt, not taken from candidate text.

## UX Requirements
- No API or client change. Responses keep their current shape.
- Ingest warnings and eval reports are maintainer-facing, in plain words, and name note keys and input cases.

## Constraints
- Same model as U5n's baseline (`gemini-3.5-flash-lite`), at least 2 repeats.
- Builds on U5n's eval tooling (grouped setups, arms, group verdicts in `interviews_rag_evals.py`) rather than a new harness.
- Parts in order: Part 1 → Part 2.

## Blockers
- None.

## Edge Cases
- **EC1:** A note section has a Strong answer but no Weak answer → ingest warns `<file.md#Heading>: no Weak answer` and still ingests the section.
- **EC2:** A section has two "Strong" answers (or two "Weak") → ingest warns that it looks like two ideas, naming the note key, and still ingests.
- **EC3:** A section has neither Strong nor Weak → one warning naming both missing, and ingest still succeeds.
- **EC4:** The ranking favours the topic order for some input cases but not others → the job-description-only case (prompt v11) is decided on its own. JD + résumé and résumé-only share one prompt (v12), because the prompt registry picks a prompt per data variant, so they are decided together (decided 2026-12-06, before any ranking): v12 ships only if the topic order is first in strictly more of the pooled setups of the two cases and is not behind in either one; otherwise both keep U5n's prompt. Each verdict is recorded.
- **EC5:** A tie in the blind ranking for an input case (same first-place count) → not kept for that case ("strictly more" rule).

## Acceptance Criteria
**Part 1**
- [x] **AC1:** Ingesting a note with a section that lacks Strong, lacks Weak, or has more than one of either produces one warning per problem, naming the note key and reason without note text, and ingest succeeds.
- [x] **AC2:** Every command in `note-guide.md` runs successfully as written against the current code.

**Part 2**
- [x] **AC3:** For each of the three input cases with inputs, a registered interviewer prompt version states that case's topic order. Neither keeps its current prompt.
- [x] **AC4:** The generation eval runs the U5n baseline arm and the topic-order arm on the grouped setups and prints first-place counts and a verdict per input case.
- [x] **AC5:** The app uses the topic-order prompt only where the blind ranking (by the maintainer) says so: v11 for job-description-only interviews if it was first in strictly more setups than the baseline there; v12 for both résumé cases only under EC4's joint rule. Everything else uses U5n's prompt. The neither case is not ranked and keeps its prompt.
- [x] **AC6:** A comparison file `docs/evals/u5d-topic-order-vs-baseline.md` and, for each kept case, a baseline row exist.

**Wrap-up**
- [x] **AC7:** Tests cover AC1, AC3, AC5 and EC1–EC3 with a fake LLM. `uv run pytest` passes, with no fewer passing tests than 2871. Ruff on changed files adds no new errors.
- [x] **AC8:** `learnings.md` (plain-words concepts, results, decisions), the upgrade path's U5d section and Progress list, and the "Cuewise Upgrade Path" artifact all reflect U5d's outcome.

## Out of Scope
- **Notes for judging answers (the original step 7):** moved to the post-MVP slice PM1, because it needs a migration, a background lookup, new prompts and about 40 new labelled eval cases, too much for the MVP. Its design is kept in `plan.md` ("Moved to PM1") and in the upgrade path.
- **The stop rule (keep notes for neither only, or remove the knowledge base):** belongs to PM1. Until then, notes stay as U5n shipped them.
- **Notes back in question writing for job description, résumé or both cases:** U5n decided this, and U5d doesn't reopen it.
- **U5c items** (outcome shares in reports, the test-log fix, the filter-mode round-robin, unused notes only): the next slice. Its vector-mode items and "add notes" moved with PM1.
- **F1–F6** (AI restructure follow-ups): not part of this.

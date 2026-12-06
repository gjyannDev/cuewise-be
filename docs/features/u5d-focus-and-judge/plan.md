# Implementation Plan: U5d — Focus the questions

## Overview
Two parts, trimmed for the MVP on 2026-12-06:
- **Part 1:** ingest checks that each note section can serve as a rubric (Strong and Weak answers), and the note guide's commands are fixed.
- **Part 2:** a topic order per input case in the interviewer prompt, kept per case by the maintainer's blind ranking.

Spec: `docs/features/u5d-focus-and-judge/spec.md`. The original Part 3 (notes judging answers) is the post-MVP slice PM1; its settled design is kept at the end of this file.

## Architecture & Design
- **Part 1** extends the note parser's existing warnings, the same list the corpus warnings already use.
- **Part 2** adds two whole interviewer prompts, each with a JSON version. No new table or constant: the registry's `routes` already map a data variant to a version, and the variants follow the input cases (plain = job description only, profile = a résumé with or without a job description, notes = neither). Shipping a topic order for a case is therefore one route entry in `prompt_registry.json`, and a case that loses keeps U5n's version. (Changed during implementation, 2026-12-06: the plan first had an `INTERVIEWER_PROMPT_BY_INPUT` constant and context changes; the existing routes made them unnecessary.)
- No migration, no new service, no new calls.

## Approaches Considered

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. 4 new prompts (v11 + v11_json for JD only; v12 + v12_json for both résumé cases, each order stated for when it applies) + an input-case route table | Fewer files to keep in step; the table still allows per-case keep or drop | **Yes**, chosen by the maintainer in planning; keeps the registry rule of whole prompts with no blocks or sets |
| B. 6 prompts, one per case (v11, v12, v13 + JSON versions) | No conditions inside a prompt, but 6 files to keep in step | No |
| C. A `{{topic_order}}` variable filled from constants | One prompt, but prompt text moves into code, which breaks "prompts are data" and the whole-file registry decision | No |

## Spec Requirements -> Implementation
- Part 1, ingest warnings (AC1, EC1–EC3) -> Step 1
- Part 1, note guide commands (AC2) -> Step 2
- Part 2, topic-order prompts and route table (AC3) -> Step 3
- Part 2, generation eval arm and per-case verdict (AC4) -> Step 4
- Part 2, ship per case, comparison file, baseline rows (AC5, AC6, EC4, EC5) -> Step 5
- Wrap-up (AC7, AC8) -> Step 6

## Implementation Steps
Checkpoint interval: none for the code steps. `/implement` pauses at the end of Step 4, where the maintainer runs and ranks the generation eval.

1. **Rubric checks at ingest.**
   - The note parser counts each section's Strong and Weak answers and adds one warning per problem: no Strong, no Weak, more than one Strong, more than one Weak.
   - Each warning names `file.md#Heading` and the reason, never note text.
   - Ingest prints them with the existing warnings and still succeeds.
   - Thin slices, in order: EC1, EC3, EC2.
   - Files: `app/modules/interviews/utils/interviews_knowledge_utils.py`, `app/modules/interviews/tooling/ingest/interviews_knowledge_ingest.py`, new `tests/modules/interviews/utils/test_note_rubric_warnings.py`
   - Verify: `uv run pytest tests/modules/interviews/utils -q` + gate commands
   - Test: first. Seam: `parse_note(file_name, text, split)` → `ParsedNote.warnings` (user-confirmed)
2. **Note guide commands.**
   - Update `note-guide.md` for the moved ingest module (`tooling.ingest`) and for `parse_note` taking the splitter.
   - Run each command as written: the module ones with `--help` or a dry run, and the Python snippet against the corpus.
   - Files: `docs/features/knowledge-base-rag/note-guide.md`
   - Verify: run every command in the guide as written; existing `uv run pytest tests/modules/interviews/tooling -q` + gate commands
   - Test: skip (docs only)
3. **Topic-order prompts, registered and pinnable.**
   - New prompts, each its parent with only the topic rules changed:
     - `interviewer_v11` (from v5) and `interviewer_v11_json` (from v4): add the JD-only order.
     - `interviewer_v12` (from v8) and `interviewer_v12_json` (from v8_json): add the JD + résumé order and the résumé-only order, each stated for when it applies.
     - Register all four with sha256, date, note, variables and `status: experiment`. The `routes` stay on U5n's versions, so production is unchanged until Step 5.
   - A new `stream_plain_version` pin on `build_context_manager`, next to the existing notes and profile pins, so the eval can run the plain variant's new version.
   - Tests:
     - the routes still send v5 / v8 / v7 by input case (regression guard until Step 5)
     - pinning v11 or v12 makes the job-description-only and résumé interviews send them, and the neither case stays on v7
     - the follow-up rules of v11 equal v5's
     - each new prompt changes only the topic and profile rules of its parent
     - the JSON twins carry the same order
   - Files: `app/prompts/interviewer_v11.md`, `interviewer_v11_json.md`, `interviewer_v12.md`, `interviewer_v12_json.md`, `app/prompts/prompt_registry.json`, `app/modules/interviews/ai/context/interviews_context.py`, `tests/ai/prompts/test_prompt_registry.py` (file count), new `tests/modules/interviews/ai/context/test_topic_order_routing.py`
   - Verify: `uv run pytest tests/modules/interviews tests/ai tests/test_layers.py -q` + gate commands
   - Test: first. Seam: the context manager's built messages for an `InterviewerInputs` per input case (user-confirmed)
4. **Generation eval: topic-order arm.**
   - Add arm `O` (the route table with v11/v12) next to U5n's shipped arm `S` on `load_grouped_setups`.
   - Reuse `group_verdicts`, so the ranking report prints first-place counts and a verdict per input case ("strictly more" rule; a tie keeps the baseline).
   - Claude gives the maintainer the run command (new seed, 2 repeats, same model). The maintainer runs it and ranks the sheet without opening the key.
   - Files: `app/modules/interviews/tooling/evals/interviews_rag_evals.py`, `tests/modules/interviews/tooling/` (existing rag-eval tests extended)
   - Verify: `uv run pytest tests/modules/interviews/tooling -q` + gate commands
   - Test: after (tooling around real-model output)
5. **Ship the topic order per case.** From the maintainer's ranking:
   - For each winning case, point that variant's route in `prompt_registry.json` at v11 or v12 (the JSON twin too) and set the prompt's status to `live`. A losing or tied case keeps U5n's version.
   - Write `docs/evals/u5d-topic-order-vs-baseline.md`: Langfuse run names, per-repeat counts, baseline, noise margin, verdict per case.
   - Add baseline rows for the kept cases.
   - Update the shipped-routes assertions.
   - Files: `app/prompts/prompt_registry.json`, `docs/evals/u5d-topic-order-vs-baseline.md`, `docs/evals/baselines.md`, `tests/modules/interviews/ai/context/test_topic_order_routing.py`
   - Verify: `uv run pytest tests/modules/interviews -q` + gate commands
   - Test: after (the values depend on the ranking)
6. **Wrap-up.**
   - Write `docs/features/u5d-focus-and-judge/learnings.md`: the plain-words concepts first (rubric, topic order, input case, blind ranking, noise margin), then results and decisions, linking the comparison file.
   - Update the upgrade path's U5d section and Progress list, and the "Cuewise Upgrade Path" artifact.
   - Run the full gates, then `graphify update .`.
   - Files: `docs/features/u5d-focus-and-judge/learnings.md`, `docs/ai-engineering-upgrade-path.md`, the artifact `cc707d38-2777-44e5-a91f-0c8da4783b5a`
   - Verify: `uv run pytest` (no fewer than 2871 passed) + `uv run --with ruff ruff check <changed files>` + `graphify update .`
   - Test: skip (docs; the full suite is the check)

## Affected Files & Patterns
- `interviews_knowledge_utils.py`: rubric checks join `ParsedNote.warnings`. Follow the `CorpusError` rule of naming the file and never quoting note text.
- `interviews_context.py`: only a `stream_plain_version` pin is added to `build_context_manager` (F5, splitting this file, stays out by the maintainer's decision).
- `prompt_registry.json`: the `routes` section is the per-case table; shipping a case is one route edit.
- `interviews_rag_evals.py`: reuse U5n's `load_grouped_setups`, arms and `group_verdicts`.
- Risks:
  - The plain variant is also used for follow-ups, and for a neither interview whose retrieval failed. v11's order is worded "with a job description" and sits under "For a main question", and a test pins its follow-up rules to v5's.
  - Résumé-only and JD + résumé share one prompt (v12). It states each order with its condition (a job description present or not).
  - The shipped corpus has 30 of 75 sections without a Strong or a Weak answer; fixing them is note content work (PM1). The shipped-corpus test holds the count as a ceiling.

## Testing Strategy
- Framework and command: pytest, `uv run pytest <path> -q`. The LLM is a double (`tests/fakes/fakes_chat.py`).
- Gate commands (after every step): `uv run pytest tests/modules/interviews tests/ai tests/test_layers.py -q`; `uv run --with ruff ruff check <changed files>`. Full `uv run pytest` and `graphify update .` at Step 6.
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 1 | first | seam `parse_note` |
| AC2 | 2 | skip | commands run as written |
| AC3 | 3 | first | built messages per input case |
| AC4 | 4 | after | |
| AC5 | 5 | after | depends on the maintainer's ranking |
| AC6 | 5 | skip | docs |
| AC7 | all, 6 | first/after | full suite at 6 |
| AC8 | 6 | skip | docs and artifact |
| EC1, EC2, EC3 | 1 | first | |
| EC4, EC5 | 4, 5 | after | verdict rule in `group_verdicts` |

- Must verify, not assume: v12's two orders are followed per case. The blind ranking judges this, per group.
- Open questions: none.
- Known baseline failures: none (2871 passed, 10 skipped after U5n).

## Blockers & Resolutions
- None open.

## Trade-offs & Rationale
- A route table over per-call conditions: per-case keep or drop is a one-line change, and the registry rule of whole prompts is kept.
- Prompts marked experiment until the ranking decides: production doesn't change before Step 5.
- Part 3 is deferred to PM1 to keep the MVP small. Notes stay as U5n shipped them.

## Project Rules Applied
- `CLAUDE.md`, AI guidelines: prompts are registry files; the candidate's text stays untrusted in its tagged blocks; the change gets an eval vs baseline, a comparison file and a baseline row; the LLM is mocked in tests.
- Memory: the maintainer runs real-model evals and ranks blind sheets; prompts are whole files in one registry; `/review-feature` defaults to low; no commit, push or staging.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx / graphify | prompt choice in `interviews_context.py` (v5/v7/v8 by notes or profile), registry layout, U5n eval tooling, baselines |
| grilling (direct via AskUserQuestion) | 4 prompts + route table, test seams, then the MVP trim (Option A) |
| prompt-engineering-patterns (applied) | per-case ordered instructions with explicit conditions |
| ponytail (applied) | Part 3 deferred to PM1; 4 prompts instead of 6 |

## Ready to Implement
- Every spec requirement is mapped to a step, and every step has a Test tag.
- Every AC and EC is mapped; there are no uncovered IDs.
- Gate commands are listed.
- Every step names its files and a verification command.
- Approaches are compared and the checkpoint is set (the pause after Step 4).
- Deviation from spec: none.

## Moved to PM1 (post-MVP; not part of U5d)
The design settled for the original Part 3 on 2026-12-06, kept so PM1 starts from it. The upgrade path's PM1 section is the source of truth for scope and the keep rules.
- **Lookup:**
  - Per main question, embed only its text and take the nearest note for role and level above a floor. This brings vector retrieval back.
  - For neither interviews, search all eligible notes.
  - Follow-ups reuse their main question's note.
- **When:**
  - A background task after `/start`, a blocking answer, or the stream's last frame (`StreamingResponse(background=...)`), with its own `SessionLocal`.
  - It fills every main question of the session that has no outcome yet. It works by session id, because the stream only knows the new question's id inside the generator. A NULL-only update makes it idempotent.
- **Storage:** nullable `note_chunk_id` (FK, `ON DELETE SET NULL`), `note_score` and `note_outcome` on the question row, via a migration.
- **Judging:**
  - New prompts `follow_up_decision_v2` and `feedback_score_v3`, with the note in a `<judging_note>` block (added to the escaped tags), each behind a per-call `JUDGING_NOTES` switch.
  - Without an `ok` note, both calls build exactly today's messages.
  - An answer that arrives before the lookup is judged without a note and logged `not_ready`. Feedback still uses a note saved later.
- **Evals:**
  - The decide (0.933, margin 0.067) and feedback (0.90–1.00, margin 0.10) sets are at their ceiling.
  - New note-sensitive sets: about 12 decide and about 8 feedback cases with hand-picked notes. The old sets run with notes only as a drop check.
  - A `--task lookup` check: about 20 labelled main questions, top-1 accuracy per floor.
  - Each call is kept only if it beats its margin with no drop, and the lookup is at least 70% top-1.
- **Test seams (confirmed):** `QuestionNoteService.fill` with a fake embedder and the test DB; the built decide and feedback messages; the start, answer, stream and feedback routes.
- **Stop rule:** if notes help neither call, keep them for neither interviews only, or remove the knowledge base.

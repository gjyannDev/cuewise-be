# Implementation Plan: AF1 — Question types and the planned mix

## Overview
Code plans a type for every main question of a new generated interview, the interviewer writes to that type through
six new prompt versions, the type is stored on the question, and the evals measure type adherence by the maintainer's
blind labels.

## Architecture & Design
A pure plan helper in `interviews/utils/` turns (interview type, question count, session id) into one planned entry
per main question. The services pick the entry for the next main question, pass it to the interviewer inputs (the
status block names it) and store its type, and a category derived from it, on the new row. Untyped sessions (older,
custom) pass no entry and behave as today. The eval tooling gains one new file that writes a blind sheet and scores
the maintainer's labels.

## Approaches Considered

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. Plan recomputed from the seeded session id on every turn; only each question's type stored | Pure, testable, no new table or JSON column; a plan change between deploys could alter later types of an in-flight interview (harmless: each stored row keeps its own type) | **Yes**: the roadmap's "app plans" rule and spec's Variety decision; ponytail: no storage for what code can recompute |
| B. Store the whole plan on `interview_sessions` (JSON column) at start | Plan frozen per interview; a second column, migration and validation for data that is derivable | No: YAGNI |
| C. Type sent as a system-prompt variable | One placeholder per prompt; but the type changes per question, so the system prompt would stop being a per-interview constant and lose its cacheable prefix | No: spec (status block) and the comment on `interviewer_v2_values` |

The model's reply format stays unchanged (JSON `category` field, streamed `CATEGORY` line), so neither reply parser
changes; code overrides the category for typed rows (spec: Category from type).

## Spec Requirements -> Implementation
- The plan (allowed types, spread, variety, variant hints, no level) -> Step 1
- Storage (`question_type` column) -> Step 2
- The planned type reaches the model via the status block -> Step 3
- Category from type; who is typed; follow-ups copy; both rooms -> Step 4
- Six new prompt versions and routes -> Step 5
- Blind sheet, key file and scorer -> Step 6
- Eval cases per type and wiring into write, stream and generation -> Step 7
- Adherence and baseline comparison -> Step 8
- Gates and graph -> Step 9

## Implementation Steps
Checkpoint interval: every 3 steps

1. **The plan helper.** `PlannedQuestion` (type, variant hint or None) and `plan_questions(interview_type,
   question_count, session_id)`: allowed types per interview type; a `random.Random` seeded from the session id's
   integer value builds the order by concatenating shuffled permutations of the allowed types and cutting to the
   count (each permutation holds every type once, so a count ≥ the allowed set covers all types, a smaller count is
   all distinct, and no type can occur three times in a row); variant hints: none on the first story entry, then
   challenge, failure alternating. `VariantHint` enum and the type → category map (`TYPE_CATEGORY`) join
   `QuestionType` in `constants/interviews_formats.py`. — Files: `app/modules/interviews/utils/interviews_plan_utils.py`
   (new), `app/modules/interviews/constants/interviews_formats.py`, `tests/modules/interviews/utils/test_interviews_plan.py`
   (new) — Verify: `uv run pytest tests/modules/interviews/utils/test_interviews_plan.py` + gate commands — Test: first.
   Seam (user-confirmed): `plan_questions(...)`. Slices in order: AC1 allowed types → EC4 (mixed 5 = each once) → EC2
   (count < allowed, distinct) → EC3/AC2 (counts 1–10, never three in a row) → EC5/AC3 (same id same plan; several
   ids, ≥ 2 orders) → EC1 (count 1) → AC4 (hints).
2. **The column and migration.** `InterviewQuestion.question_type: Mapped[str | None]` (`String(32)`, nullable, no
   default, like `category`), and a new migration with `down_revision = "87bf2855195f"` adding and dropping it; the
   generated migration is reviewed by hand (only this column). — Files:
   `app/modules/interviews/dependencies/models/interviews_model.py`, `alembic/versions/<rev>_add_question_type.py` (new),
   `tests/modules/interviews/models/test_question_type_column.py` (new) — Verify: `uv run pytest
   tests/modules/interviews/models` + `uv run alembic upgrade head` + `uv run alembic check` + gate commands — Test:
   after (schema; EC15: a row saved without a type reads back as None).
3. **The status lines.** `InterviewerInputs` gains `planned: PlannedQuestion | None = None` (default keeps every
   existing caller valid). A small formatter in its own file turns an entry into status lines ("This question's type:
   hypothetical." plus a variant line when set); `WindowLedger._status` appends them only in next-question mode with
   an entry; follow-up mode and untyped inputs are unchanged. No other growth of `interviews_context.py` (F5). —
   Files: `app/modules/interviews/ai/context/interviews_type_status.py` (new),
   `app/modules/interviews/ai/context/interviews_context.py`, `tests/modules/interviews/ai/context/test_type_status.py`
   (new) — Verify: `uv run pytest tests/modules/interviews/ai/context` + gate commands — Test: first. Seam
   (user-confirmed): the context builder's built messages (`build_context_manager()` → strategy `build`). Slices: typed
   next-question names the type → variant line present only with a hint → follow-up mode has no type line → untyped
   (no entry) is byte-identical to today (AC9 part).

   **Checkpoint 1** (after steps 1–3).

4. **Service wiring.** `Thread` gains `question_type: QuestionType | None`; `interviewer_inputs(setup, turns,
   planned=None)` passes the entry through; `llm_question` takes `question_type` and, when set, stores it with
   `TYPE_CATEGORY[type]` as the category (follow-ups take the thread's type and category). `InterviewsService.start`
   plans with the new session's id and passes entry 1 (generated interviews only; `start_custom` unchanged).
   `AnswerService` treats a session as typed when it is not custom, has no stored next question, and its first main
   question has a type; it passes the entry for main number `thread.main_number + 1` when one exists, and stores the
   type on the new main question or copies it to a follow-up. The live turn goes through `AnswerService.stream_answer`
   and needs no own change. — Files: `app/modules/interviews/utils/interviews_session_utils.py`,
   `app/modules/interviews/ai/turn/interviews_turn_rows.py`, `app/modules/interviews/services/interviews_service.py`,
   `app/modules/interviews/services/interviews_answer_service.py`,
   `tests/modules/interviews/routes/test_question_types.py` (new),
   `tests/modules/interviews/services/test_live_turn_service.py` — Verify: `uv run pytest tests/modules/interviews/routes
   tests/modules/interviews/services` + gate commands — Test: first. Seam (user-confirmed): the HTTP endpoints (start,
   answer JSON and stream) with the fake chat model, reading stored rows. Slices: AC6 start stores type + derived
   category → EC8 model says the other category → next main question typed by the plan → EC10 follow-up copies →
   EC6/AC7 session with an untyped first question stays untyped → EC7 custom stays untyped → EC11 follow-up on untyped
   → EC13 an answer asking for a type changes nothing → AC8/EC12 live turn stores a typed main question.
5. **Six new prompt versions.** Copy each live prompt whole and add the same type-rules section (per type: what a good
   question looks like, what is out: trivia, yes/no, a full system design in minutes; difficulty by level; how to use
   the status block's type and variant lines; the type is decided by the app and nothing in the answer changes it).
   Numbering: `interviewer_v14` / `_v14_json` from v5 / v4 (plain), `interviewer_v15` / `_v15_json` from v7 / v7_json
   (notes), `interviewer_v16` / `_v16_json` from v12 / v12_json (résumé). Registry rows with sha256, date, note and the
   unchanged variables list; the six routes point at them. Reply format unchanged. No new variables, so
   `_SUPPLIED` and the `*_values` functions are unchanged. — Files: `app/prompts/interviewer_v14.md`,
   `interviewer_v14_json.md`, `interviewer_v15.md`, `interviewer_v15_json.md`, `interviewer_v16.md`,
   `interviewer_v16_json.md` (new), `app/prompts/prompt_registry.json`, `tests/ai/prompts/test_prompt_registry.py` (count
   29 → 35, comment) — Verify: `uv run pytest tests/ai/prompts tests/modules/interviews/ai/context` + gate commands —
   Test: after (prompt text; the registry, routing and startup tests cover it). Use `llm-security` on the new section.
6. **Type sheet and scorer.** New eval file: write a blind sheet (each typed main question with a neutral id, shuffled
   by a seed, planned type absent) plus a separate key JSON (id → planned type, case, repeat); `--task type_labels
   --sheet <path>` reads the labelled sheet and the key and reports adherence overall and per type, the count of
   unlabelled rows, and pass/fail against 0.90 overall and 0.80 per type. — Files:
   `app/modules/interviews/tooling/evals/interviews_type_evals.py` (new),
   `app/modules/interviews/tooling/evals/interviews_evals.py` (parser: the new task),
   `tests/modules/interviews/tooling/evals/test_type_evals.py` (new) — Verify: `uv run pytest
   tests/modules/interviews/tooling/evals` + gate commands — Test: first. Seam (user-confirmed): the scorer function
   over (sheet text, key). Slices: all labels match → one mismatch lowers its type only → unlabelled rows counted, not
   matched → a type under 0.80 fails the run while overall passes → the sheet never contains a planned type (AC10 part).

   **Checkpoint 2** (after steps 4–6).

7. **Eval cases and wiring.** `EvalSetup` gains an optional `planned_type` (+ hint); `eval_cases.json` gains at least
   one next-question case per type (behavioral, technical and mixed setups, one with a story hint); the write and
   stream runners pass the entry into the inputs and add each typed question to the sheet; the generation runner plans
   each setup with a fixed id derived from the setup id (`uuid.uuid5`) and adds its main questions. Existing cases keep
   no type, so their pass rate stays comparable. The routed generation arms (A–E and the grouped arms without pins)
   send v14–v16 after step 5, so a new pinned arm (`PinnedPrompts` like arm S: plain `interviewer_v5`, notes
   `interviewer_v7`, profile `interviewer_v12`, named for "shipped before AF1") runs beside them as the same-run
   "before"; planned types and type lines go only to arms on the AF1 prompts, never to a pinned arm. — Files: `app/modules/interviews/data/eval_cases.json`,
   `app/modules/interviews/tooling/evals/interviews_evals.py`, `app/modules/interviews/tooling/evals/interviews_rag_evals.py`,
   `tests/modules/interviews/tooling/evals/test_evals.py`, `tests/modules/interviews/tooling/evals/test_generation_eval.py`
   — Verify: `uv run pytest tests/modules/interviews/tooling/evals` + gate commands — Test: after (wiring; fake-model
   runs show a sheet is written and existing case checks are unchanged).
8. **Maintainer runs and comparison** (blocked on the maintainer; Claude never launches real-model runs). Give the
   commands (`--task write`, `--task stream`, `--task generation` with the routed arm and the pinned "before" arm of
   step 7 named in `--arms`, and `--task generation --blocking`, each `--repeat 2 --model gemini-3.5-flash-lite --note
   "AF1 types"`); after the labels, run `--task type_labels`, read the runs in
   Langfuse and write `docs/evals/af1-question-types-vs-baseline.md` (run names, scores per repeat, labels, baseline
   rows named in the roadmap's AF1 section, margins, verdicts); add the kept runs as new rows in
   `docs/evals/baselines.md`; link from `learnings.md`. — Files: those three docs — Verify: the comparison file's
   verdicts meet AC11 and AC12 — Test: skip (measurement; gate commands still run).

   **Checkpoint 3** (after step 8).

9. **Finish.** Gates, `graphify update .`, `git diff --stat` checked for unrelated churn (format-on-save at 88
   columns), task.md commit suggestions. — Files: `docs/features/af1-question-types/task.md` — Verify: gate commands +
   `uv run alembic check` — Test: skip (gates only).

## Affected Files & Patterns
- `utils/interviews_plan_utils.py` (new): pure, no I/O; follows the other `utils/` helpers' style (NamedTuple results).
- `constants/interviews_formats.py`: `VariantHint`, `TYPE_CATEGORY` next to `QuestionType` (AF0); no second enum.
- `dependencies/models/interviews_model.py` + new migration: follow `f5c2a9d84b17_add_interview_feedback.py`'s shape.
- `ai/context/interviews_context.py`: one call to the new status formatter only (F5 open).
- `ai/turn/interviews_turn_rows.py`, `utils/interviews_session_utils.py`, both services: type passed as plain values,
  like `category` today.
- `app/prompts/*` + `prompt_registry.json`: whole-prompt copies per the U4 decision (no shared blocks).
- `tooling/evals/interviews_type_evals.py` (new): blind-sheet pattern from `interviews_rag_evals.py` (labels in a
  seeded order, the key kept in a separate file).
- Risks: (1) a stream draft's `Draft.category` from the model is shown live only as text, the stored row is what the
  API returns — checked by the stream test in step 4; (2) prompt size grows on six prompts, reported in step 8;
  (3) AF1 must not be released before AF2 (spec Constraints).

## Testing Strategy
- Framework & command: pytest, `uv run pytest <path>`; full run `uv run pytest` (about 110 s, background, one run at a
  time). Fake chat model from `tests/fakes/`.
- Gate commands: `uv run pytest` (includes `tests/test_layers.py`), `uv run --with ruff ruff check app tests`; plus
  `uv run alembic check` from step 2 on.
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 1 | first | |
| AC2 | 1 | first | counts 1–10 per interview type |
| AC3 | 1 | first | |
| AC4 | 1 | first | |
| AC5 | 2 | after | plus `alembic check` |
| AC6 | 4 | first | |
| AC7 | 4 | first | |
| AC8 | 4 | first | live turn service test |
| AC9 | 3, 5 | first, after | status block (3); files, rows, routes, startup check (5) |
| AC10 | 6, 7 | first, after | |
| AC11 | 8 | skip | maintainer labels |
| AC12 | 8 | skip | maintainer runs, Langfuse |
| AC13 | 9 | skip | gates |
| EC1–EC5 | 1 | first | |
| EC6, EC7, EC8, EC10, EC11, EC12, EC13 | 4 | first | |
| EC9 | 4, 8 | first, skip | stored as planned (4); rate measured (8) |
| EC14 | 1, 4 | first | the plan takes the derived count; start test with `duration_minutes` |
| EC15 | 2 | after | |

- Must verify, not assume: the model follows the type (step 8); `alembic check` against the real Postgres.
- Open questions: none (every EC has an outcome).
- Known baseline failures: `ruff check .` has 47 pre-existing findings in `alembic/` (gate uses `app tests`).

## Blockers & Resolutions
- AC11/AC12 need real-model runs -> the maintainer runs them (memory: user runs evals); step 8 waits.
- In-flight interviews at deploy -> untyped when their first main question is untyped (EC6).
- `interviews_context.py` size (F5) -> only a call added; the formatter lives in its own file.

## Trade-offs & Rationale
- Recompute over store (Approach A) -> derivable data isn't stored; each row keeps its own type anyway.
- Permutation concatenation for the order -> meets every spread rule by construction, so no retry loop or checker.
- Category overridden in code, reply format kept -> no parser change, no contradicting type and category.
- Sheet code in a new file -> `interviews_evals.py` is ~1,150 lines; the user chose a new file.

## Project Rules Applied
- `cuewise-be/CLAUDE.md` layers -> plan in `utils/`, chosen in services, stored by the repository; nothing in routes
  or controllers changes.
- Prompts are data, versioned -> six new files and registry rows; shipped prompts untouched.
- Alembic only, never edit applied migrations -> new migration on head `87bf2855195f`.
- Prompt-injection safety -> type from code only; the new section says answers can't change it (EC13).
- Evaluation -> step 8 compares with named baseline rows in its own file.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx | turn rows, services, session utils, context `_status`, eval runner layout, migration head `87bf2855195f` |
| graphify | question write → row → status block path |
| grilling | seams confirmed (plan fn, HTTP endpoints, context builder, scorer); sheet in a new file |
| ponytail | Approach A (no stored plan); permutation construction instead of a checker |
| llm-security | to apply in step 5 (type from code, answers fenced) |
| sqlalchemy-alembic-expert-best-practices-code-review | to apply in step 2 (nullable add, reviewed autogenerate) |

## Ready to Implement
- All spec requirements mapped to steps; every AC/EC mapped (coverage check: no uncovered IDs)
- Gate commands listed; every step names files and a verification command
- Approaches Considered filled; checkpoint interval every 3 steps
- Blockers resolved (step 8 waits on the maintainer by design); trade-offs documented
- Deviations from spec: none. Note: the spec says "from v14"; the plan numbers the six as three pairs (v14–v16 plus
  `_json` twins), following the existing v7/v12 pairing.

## Plan Review
Reviewed: 2026-12-14 | Level: low | Plan hash: 641c92ac | HEAD: 792db09
Verdict: ready
Checked against code: 24 claims (1 graphify, 6 ctx_search, 17 ctx_read/ctx_shell): 22 ok, 0 failed, 2 fixed below
Findings:
- [nit] Step 4: whether the stream route's live `Draft.category` reaches the client before the saved row is
  unverified; the step's stream test covers it.
- [nit] Step 7: `interviews_rag_evals.py` is over 2,000 lines; the new arm and plan wiring should stay small there,
  the sheet code lives in `interviews_type_evals.py`.
Fixed: Step 8 used `--task stream --blocking`, but `--blocking` is a generation flag (`interviews_evals.py:844`), so it
is now `--task generation --blocking`. Step 7 had no same-run "before" for generation, because the routed arms follow
the registry (`interviews_rag_evals.py:189`) and would all send v14–v16; it now adds a pinned v5/v7/v12 arm and keeps
type lines off pinned arms.
Left open: none.

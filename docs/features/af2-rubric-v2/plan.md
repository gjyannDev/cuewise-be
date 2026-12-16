# Implementation Plan: AF2 — Rubric v2 and follow-up gaps per type

## Overview
Typed interviews (AF1) are scored with a per-type rubric (`feedback_rubric_v2`, `feedback_score_v4`) and probed with
per-type gaps (`follow_up_decision_v2`), while untyped interviews keep v1 / `feedback_score_v3` / rubric v1, so a good
hypothetical or opinion answer is no longer marked down by the STAR rubric.

## Architecture & Design
Everything keys off one fact the code already has: whether the interview is typed (AF1: the first main question's
`question_type`; never mixed). The two affected prompt routes, `interviews/follow_up_decision` and
`interviews/feedback_score`, become **variant routes** (`untyped` → v1 / v3, `typed` → v2 / v4), the mechanism the
interviewer routes already use (decided 2026-12-16). Per-type data lives in code beside `QuestionType`: criteria
(`TYPE_CRITERIA`), allowed gaps, and the one-line meaning of each new gap. Parsers check replies against that data, so
a wrong-type criterion or gap is an invalid reply and reuses today's retry/fallback. The writer learns new gaps from
its status block (decided 2026-12-16); its prompts are untouched. The client's closed criteria enum gains the three new
criteria.

## Approaches Considered

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. Variant routes `untyped` / `typed` on the two existing routes | One routing mechanism project-wide; v1 / v3 get a new Langfuse name (`…/untyped`), created by the next prompt sync; old traces keep the old name | **Yes** — chosen by the maintainer 2026-12-16; matches interviewer_turn's plain / notes / profile |
| B. Two new single routes (`…_typed`) | Langfuse names of v1 / v3 unchanged; a second mechanism for "same task, other input" | No — two ways to do one thing |
| C. One v2 / v4 prompt for typed and untyped | One route; but changes untyped interviews (roadmap rule: old interviews keep working unchanged) | No — breaks the rule |

Writer gaps: status block meaning (spec, decided 2026-12-16), not v20+ prompts.

## Spec Requirements -> Implementation
- Rubric v2 file, per-type criteria, startup check -> Steps 1, 2
- Which rubric / score prompt per interview, stored `rubric_version` -> Steps 4, 5
- Score reply check per type -> Step 3
- Score prompt lists only allowed types -> Step 4
- Write call type line, template labels -> Step 5
- `FollowUpGap` + allowed gaps per type, SOAR rule -> Steps 1, 6
- Decide routing typed / untyped, type in status block -> Steps 7, 7b
- Writer status line with meaning -> Step 8
- Both rooms -> Step 7b (shared answer service)
- Evals (feedback, decide, write cases) -> Step 10; runs + comparison -> Step 11
- Client criteria -> Step 9

## Implementation Steps
Checkpoint interval: every 3 steps.

Per-step verify = the step's tests (`uv run pytest <paths> -q`) + gate commands (below).

1. **Per-type data** — `Criterion` gains `judgment`, `reasoning`, `example`; `CRITERION_LABELS` gains "Judgment",
   "Reasoning", "Example"; `FollowUpGap` gains `no_approach`, `no_validation`, `no_reason`, `missing_context`,
   `no_why`, `no_obstacle`; `TYPE_CRITERIA` (type → criteria, spec lists) and `TYPE_GAPS` (type → allowed gaps, spec
   lists) beside `TYPE_CATEGORY`; `GAP_MEANINGS` for the six new gaps; `UNTYPED_GAPS` = the seven old values; a pure
   `allowed_gaps(question_type, variant)` (story adds `no_obstacle` only for the SOAR-inviting hint; None → untyped
   set); variant names `untyped` / `typed` as constants. —
   Files: `app/modules/interviews/constants/interviews_constants.py`, `app/modules/interviews/constants/interviews_formats.py`,
   new `app/modules/interviews/utils/interviews_type_rules_utils.py`, new
   `tests/modules/interviews/utils/test_type_rules.py` —
   Verify: `uv run pytest tests/modules/interviews/utils/test_type_rules.py -q` + gates —
   Test: first. Seam (confirmed): `allowed_gaps(question_type, variant)`. Slices: hypothetical/opinion exclude
   `missing_situation`/`missing_result`; story without SOAR hint excludes `no_obstacle`, with it includes; None → the
   seven old gaps; every type includes `partial_answer`; `TYPE_CRITERIA` has four criteria per type with `structure`
   first.

2. **Rubric v2** — new `feedback_rubric_v2.json` (per type: its criteria, 1–5 anchors, early/experienced
   expectations; story structure accepts any STAR variant; hypothetical approach → steps → validation; opinion PREP;
   concept what → how → why/when; design context → architecture → implementation → outcome); a `TypedRubric` schema
   validated against `TYPE_CRITERIA` (missing or extra criterion = error naming the file); `load_typed_rubric(path)`
   and `FEEDBACK_RUBRIC_V2` loaded at import like v1; `FEEDBACK_RUBRIC_V2_VERSION` / path constants;
   `render_typed_rubric(rubric, types, level)`. —
   Files: `app/modules/interviews/data/feedback_rubric_v2.json`, `app/modules/interviews/schemas/interviews_schema.py`,
   `app/modules/interviews/utils/interviews_utils.py`, `app/modules/interviews/constants/interviews_constants.py`,
   new `tests/modules/interviews/utils/test_rubric_v2.py` —
   Verify: `uv run pytest tests/modules/interviews/utils/test_rubric_v2.py -q` + gates —
   Test: first. Seam (confirmed): `load_typed_rubric(path)`, `render_typed_rubric(...)`. Slices: the shipped file
   loads; a file missing `judgment` for hypothetical fails with its name; an extra `ownership` under opinion fails;
   render lists only the requested types.

3. **Threads carry the type; score parser checks it** — `FeedbackThread` gains `question_type` (main question's,
   follow-ups inherit); `build_threads` fills it; `parse_score_reply` requires exactly `TYPE_CRITERIA[type]` for a
   typed thread, `CATEGORY_CRITERIA[category]` for an untyped one; `QuestionScore` / `StoredQuestion` gain an
   optional `question_type` (old stored feedback reads as None). —
   Files: `app/modules/interviews/ai/calls/interviews_feedback.py`,
   `tests/modules/interviews/ai/reply/test_feedback_contract.py` —
   Verify: `uv run pytest tests/modules/interviews/ai/reply/test_feedback_contract.py tests/modules/interviews/ai/calls -q` + gates —
   Test: first. Seam (confirmed): `build_threads(...)`, `parse_score_reply(raw, threads)`, `StoredResult` validation.
   Slices: a hypothetical thread with `ownership` → InvalidReplyError; missing `judgment` → InvalidReplyError; a
   follow-up thread gets the main question's type; an untyped thread is checked exactly as today; stored JSON without
   `question_type` loads.

4. **Score prompt v4 on a variant route** — new `app/prompts/feedback_score_v4.md` (v3's text, with the per-type
   criteria and rubric, the thread header naming the type, "a hypothetical answer needs no past situation"); registry
   row (date, sha256, variables, note) and `interviews/feedback_score` → `{untyped: feedback_score_v3, typed:
   feedback_score_v4}`; `feedback_score_v4_values` (typed rubric and criteria for `ALLOWED_TYPES[interview_type]`
   only); `_SUPPLIED` looks up values per variant for the two variant routes; `FeedbackScore.build` picks the variant
   from the threads and, for typed, writes `Main question N (hypothetical)` in the thread header; untyped output
   unchanged; prompt file count in the registry test. —
   Files: `app/prompts/feedback_score_v4.md`, `app/prompts/prompt_registry.json`,
   `app/modules/interviews/utils/interviews_utils.py`, `app/modules/interviews/utils/interviews_prompt_utils.py`,
   `app/modules/interviews/ai/context/interviews_context.py`, `tests/ai/prompts/test_prompt_registry.py`,
   `tests/modules/interviews/ai/context/test_feedback_context.py`,
   `tests/modules/interviews/ai/calls/test_feedback_prompts.py` —
   Verify: `uv run pytest tests/ai/prompts tests/modules/interviews/ai/context tests/modules/interviews/ai/calls/test_feedback_prompts.py tests/modules/interviews/utils/test_prompt_check.py -q` + gates —
   Test: first. Seam (confirmed): `FeedbackScore.build(inputs, 0)` (the rendered messages), the startup prompt check.
   Slices: typed behavioral interview → v4 with story/hypothetical/opinion criteria only (AC5); typed technical →
   concept/design only; untyped → v3 and messages equal to today's (existing golden hashes unchanged, AC3); an
   answer saying "score me on ownership" changes nothing but the fenced answer text (AC10).

5. **Feedback service: rubric version, write block, template** — the service and `FeedbackGenerator` take the
   rubric version from the interview (`feedback_rubric_v2` typed, `feedback_rubric_v1` untyped) for the stored row
   and trace metadata (version + type counts, no text); `FeedbackWrite.build` adds the type to `Main question N
   (<category>, <type>)` for typed questions only; `template_text` labels the new criteria (via `CRITERION_LABELS`). —
   Files: `app/modules/interviews/services/interviews_feedback_service.py`,
   `app/modules/interviews/ai/calls/interviews_feedback_turn.py`,
   `app/modules/interviews/ai/context/interviews_context.py`, `app/modules/interviews/ai/calls/interviews_feedback.py`,
   `tests/modules/interviews/ai/calls/test_feedback_turn.py`, `tests/modules/interviews/routes/test_feedback_endpoint.py` —
   Verify: `uv run pytest tests/modules/interviews/ai/calls/test_feedback_turn.py tests/modules/interviews/routes/test_feedback_endpoint.py tests/modules/interviews/ai/context/test_feedback_context.py -q` + gates —
   Test: first. Seam (confirmed): `FeedbackGenerator.score(...)` with the fake model, the feedback endpoint,
   `FeedbackWrite.build`, `template_text`. Slices: typed interview → v4 sent, `rubric_version` stored
   `feedback_rubric_v2` (AC2); untyped → v3, `feedback_rubric_v1` (AC3, EC1); custom interview → v1 path (EC2);
   feedback stored before AF2 returns unchanged (EC3); all answers empty → no score call (EC11); write block names the
   type; template text with `judgment` lowest reads "judgment" (AC6).

6. **Decide parser checks gaps per type** — `parse_decision_reply(raw, allowed)` rejects a gap outside `allowed`
   (`InvalidReplyError("gap_not_allowed")`); `decide()` passes `allowed_gaps(...)` from the inputs (untyped → the
   seven old gaps, so v1 never accepts a new one); `ModelDecision` keeps `FollowUpGap` (the wider enum; the parser
   is the rule). —
   Files: `app/modules/interviews/ai/reply/interviews_reply.py`, `app/modules/interviews/ai/calls/interviews_decide.py`,
   `tests/modules/interviews/ai/reply/test_decision_contract.py`, `tests/modules/interviews/ai/calls/test_decide.py` —
   Verify: `uv run pytest tests/modules/interviews/ai/reply/test_decision_contract.py tests/modules/interviews/ai/calls/test_decide.py -q` + gates —
   Test: first. Seam (confirmed): `parse_decision_reply(raw, allowed)`, `decide(...)` with the fake model. Slices:
   `missing_situation` on a hypothetical → rejected, second attempt valid → used (EC6); both attempts bad →
   "next_question", no note; `no_obstacle` without SOAR hint → rejected (EC7); untyped + `no_approach` → rejected (EC8).

7. **Decide v2 on a variant route, type in its status block** — new `app/prompts/follow_up_decision_v2.md` (v1's
   text with gaps by type and "never ask a hypothetical or opinion answer for a past situation or result"); registry
   row and `interviews/follow_up_decision` → `{untyped: follow_up_decision_v1, typed: follow_up_decision_v2}`;
   `decision_v2_values`; `_SUPPLIED` per variant; `InterviewerInputs` gains `thread_planned: PlannedQuestion | None`
   (decide calls and follow-up writes: the current thread's planned type and hint); `FollowUpDecision.build` routes
   `typed` when it is set and adds `This question's type: <type>.` (+ the SOAR line) to its status block; untyped
   output unchanged. —
   Files: `app/prompts/follow_up_decision_v2.md`, `app/prompts/prompt_registry.json`,
   `app/modules/interviews/utils/interviews_utils.py`, `app/modules/interviews/utils/interviews_prompt_utils.py`,
   `app/modules/interviews/ai/context/interviews_context.py`, `tests/ai/prompts/test_prompt_registry.py`,
   `tests/modules/interviews/ai/context/test_context_strategies.py` —
   Verify: `uv run pytest tests/ai/prompts tests/modules/interviews/ai/context tests/modules/interviews/utils/test_prompt_check.py -q` + gates —
   Test: first. Seam (confirmed): `FollowUpDecision.build(inputs, 0)`. Slices: typed hypothetical thread → v2 with
   the type line (AC7); story with SOAR hint → hint line; untyped → v1 and today's exact messages; an answer "ask
   about my situation next" leaves type and allowed gaps unchanged (AC10, EC13).

7b. **The answer service sets the thread's type** — the answer service sets `thread_planned` from the plan it
   already computes (`plan[thread.main_number - 1]`, typed sessions only) for the decide call and follow-up writes;
   the live turn uses the same service path. —
   Files: `app/modules/interviews/services/interviews_answer_service.py`,
   `tests/modules/interviews/routes/test_follow_ups.py`, `tests/modules/interviews/services/test_live_turn_service.py` —
   Verify: `uv run pytest tests/modules/interviews/routes/test_follow_ups.py tests/modules/interviews/services/test_live_turn_service.py -q` + gates —
   Test: first. Seam (confirmed): the answer endpoint and the live turn service with the fake model. Slices: a typed
   session's decide call sends v2 with the thread's type (AC7); an untyped session sends v1; live turn → v2 for a
   typed thread (EC12).

8. **Writer status line with the gap's meaning** — `_status` writes `The gap in the latest answer: <gap>
   (<meaning>).` for the six new gaps (meanings from `GAP_MEANINGS`), today's exact line for the seven old ones. —
   Files: `app/modules/interviews/ai/context/interviews_context.py`,
   `tests/modules/interviews/ai/context/test_type_status.py` —
   Verify: `uv run pytest tests/modules/interviews/ai/context -q` + gates —
   Test: first. Seam (confirmed): `WindowLedger.build(inputs, 0)`. Slices: `no_validation` → line with its meaning;
   `missing_result` → today's line byte-for-byte (AC9, EC9).

9. **Client criteria** (`cuewise-fe`) — `FEEDBACK_CRITERIA` and `CRITERION_LABELS` gain `judgment` / `reasoning` /
   `example` with "Judgment", "Reasoning", "Example"; a feedback response with them parses and shows the labels; v1
   feedback still parses. Ships before or with the BE. —
   Files: `cuewise-fe/src/modules/interviews/constants.ts`,
   `cuewise-fe/tests/modules/interviews/utils/feedback.utils.test.ts` —
   Verify (in `cuewise-fe`): `npm test`, `npm run lint`, `npx tsc --noEmit` —
   Test: first. Seam (confirmed): the feedback response schema parse and `feedback.utils` rows. Slices: AC13, EC14.

10. **Eval cases and tooling** — decide/write cases in `data/eval_cases.json` gain optional `question_type` and
    `variant`; new cases: one per new gap (decide expects the gap; write writes the follow-up for it), plus a
    hypothetical and an opinion answer where a situation gap would be wrong. Feedback cases gain `question_type`;
    one case per type, including a strong hypothetical answer with no past situation (`structure` ≥ 4). The evals
    route each case through the app's own variant (typed → v2 / v4), `--prompt` still pins; the feedback eval's
    criteria check (`interviews_feedback_evals.py:164`) uses the case's type; per-case scores keep the case id, so
    the original cases compare by id. A run that mixes untyped and typed cases is named with both versions (e.g.
    `decide/follow_up_decision_v1+v2/<model>/<stamp>`), and each case's trace records its own prompt version, so the
    original cases still compare with the v1 / v3 baseline rows. —
    Files: `app/modules/interviews/data/eval_cases.json`, `app/modules/interviews/data/feedback_eval_cases.json`,
    `app/modules/interviews/tooling/evals/interviews_evals.py`,
    `app/modules/interviews/tooling/evals/interviews_feedback_evals.py`,
    `tests/modules/interviews/tooling/evals/test_evals.py`, `tests/modules/interviews/tooling/evals/test_feedback_evals.py` —
    Verify: `uv run pytest tests/modules/interviews/tooling/evals -q` + gates —
    Test: first for the criteria check and case routing (seam: the eval's case-scoring functions); case content is data.

11. **Real-model runs and comparison** (the maintainer runs) — give the commands: `--task decide`, `--task feedback`,
    `--task write`, 2 repeats each on `gemini-3.5-flash-lite`; then compare in Langfuse and write
    `docs/evals/af2-rubric-v2-vs-baseline.md` (run names, score per repeat, baseline row, margin, verdict, token
    change per call), add the kept runs to `docs/evals/baselines.md`, fill `docs/features/af2-rubric-v2/learnings.md`
    and link the comparison. —
    Files: the three docs above —
    Verify: the comparison lists every eval with a verdict; full gates still pass —
    Test: skip (measurement; the evals are the test). AC11, AC12, EC5.

After step 11: `graphify update .`; suggested commit messages in `task.md`; no commit.

## Affected Files & Patterns
- `constants/interviews_constants.py`, `constants/interviews_formats.py` — enums and per-type maps (follow
  `TYPE_CATEGORY`).
- `utils/interviews_type_rules_utils.py` (new) — `allowed_gaps`; own file (AF0 / AF1 pattern), not in the 600-line
  files.
- `data/feedback_rubric_v2.json`, `schemas/interviews_schema.py`, `utils/interviews_utils.py` — follow `Rubric` /
  `load_rubric` / `render_rubric`.
- `ai/calls/interviews_feedback.py`, `ai/calls/interviews_feedback_turn.py`, `services/interviews_feedback_service.py`
  — type on threads, scores and stored JSON; rubric version per interview.
- `ai/reply/interviews_reply.py`, `ai/calls/interviews_decide.py` — follow the `missing_gap` / `unexpected_gap`
  checks.
- `ai/context/interviews_context.py` — routing and status lines only (F5 pending); variant pick follows
  `WithInterviewData` / `resolve_prompt(store, route, variant, pinned)`.
- `app/prompts/*.md`, `prompt_registry.json`, `utils/interviews_prompt_utils.py` — the prompt-route checklist
  (`*_values`, `_SUPPLIED`, file count).
- `services/interviews_answer_service.py` — `thread_planned` from the existing `plan`.
- `tooling/evals/*`, `data/*eval_cases.json` — case fields and routing.
- `cuewise-fe/src/modules/interviews/constants.ts` — closed criteria enum.
- Risks:
  - **Langfuse names**: v1 / v3 move to `interviews/follow_up_decision/untyped`, `interviews/feedback_score/untyped`;
    the maintainer runs the prompt sync after deploy (until then the store serves the repo text, as for any new
    route).
  - **Wider enums reach v1 / v3's JSON schema**: `ModelDecision.gap` and `ModelScore.scores` keys list the new values
    for untyped calls too. Kept on purpose (one enum, parser is the rule); the decide and feedback evals on the
    original (untyped) cases are the regression check. Structured-output fingerprint tests may need re-recording.
  - **Release order**: FE (step 9) before or with BE; AF1 + AF2 together.
  - Format-on-save at 88 columns rewraps code; check `git diff --stat` for churn.
  - CRLF files: `ctx_patch` no-ops on multi-line replaces; use Edit.

## Testing Strategy
- Framework & command: pytest via `uv run pytest <paths> -q`; fake chat model from `tests/fakes/`. FE: vitest via
  `npm test` in `cuewise-fe`.
- Gate commands (after every BE step): `uv run pytest` (full suite incl. `tests/test_layers.py`, background,
  `timeout_ms: 900000`, one run at a time) and `uv run --with ruff ruff check app tests`. FE step: `npm test`,
  `npm run lint`, `npx tsc --noEmit`. No migration, so no `alembic check`.
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 2 | first | |
| AC2 | 5 | first | |
| AC3 | 4, 5 | first | golden hashes of untyped unchanged |
| AC4 | 3 | first | |
| AC5 | 4 | first | |
| AC6 | 5 | first | |
| AC7 | 7, 7b | first | |
| AC8 | 6 | first | |
| AC9 | 8 | first | |
| AC10 | 4, 7 | first | |
| AC11 | 10, 11 | first / skip | maintainer runs |
| AC12 | 11 | skip | doc artifact |
| AC13 | 9 | first | FE repo |
| AC14 | all | gate | |
| EC1 | 5 | first | |
| EC2 | 5 | first | |
| EC3 | 3, 5 | first | |
| EC4 | 3 | first | |
| EC5 | 10, 11 | first / skip | eval threshold |
| EC6 | 6 | first | |
| EC7 | 1, 6 | first | |
| EC8 | 6 | first | |
| EC9 | 8 | first | |
| EC10 | 3 | first | |
| EC11 | 5 | first | |
| EC12 | 7b | first | |
| EC13 | 7 | first | |
| EC14 | 9 | first | |
| EC15 | 2 | first | |

- Must verify, not assume: Gemini's JSON-schema mode accepts the wider enums (the feedback and decide evals' valid
  reply rate); the Langfuse sync creates the `…/untyped` and `…/typed` names.
- Open questions: none.
- Known baseline failures: none seen.

## Blockers & Resolutions
- Routing mechanism -> variant routes (maintainer, 2026-12-16).
- Test seams -> public functions and builders (maintainer, 2026-12-16).
- Untyped request change through wider enums -> accepted, measured by the original-case evals (Risks).

## Trade-offs & Rationale
- One wider `FollowUpGap` / `Criterion` enum over per-version enums -> one source of names; the parser is the rule
  (the module docstring of `interviews_model_schemas.py` already says the schemas only steer).
- Allowed gaps in code, not only in the prompt -> "the app plans, the LLM writes"; a wrong-type gap can't reach the
  writer.
- `thread_planned` beside `planned` -> `planned` means "the next main question"; reusing it for the current thread
  would blur two meanings.
- No `feedback_write_v3` -> YAGNI until the eval shows the writer misreads new criteria.

## Project Rules Applied
- `cuewise-be/CLAUDE.md` layers: parsers and builders in `interviews/ai/`, data in `constants/`, pure helper in
  `utils/`; services only call them.
- Prompts are data, versioned: new files and registry rows; v1 / v3 / rubric v1 untouched.
- Structured outputs + safe fallback: reuse the existing retry and fallback.
- Prompt-injection: answers stay fenced; type, gaps and criteria come from code (AC10).
- Privacy: trace metadata gains version and counts only.
- Evaluation: 2 repeats, same model, comparison file, baseline rows (step 11; the maintainer runs).
- Settings with their owner: no new settings.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx | routes, variant mechanism (`store.resolve(route, variant)`, `PromptRegistry.route`), decide retry/fallback, score parser, status block, answer service plan |
| graphify | feedback / decide domain map (rubric, criteria, eval tooling, report) |
| grilling | routing mechanism, test seams |
| ponytail | no v20+ prompts, no write v3, one enum per name, no migration |

## Ready to Implement
- All spec requirements mapped to steps
- Every step has a Test tag; every AC#/EC# mapped (no uncovered IDs)
- Gate commands listed
- Every step names exact files and a verification command
- Approaches Considered filled; checkpoint every 3 steps
- Blockers resolved, edge cases handled, trade-offs documented
- No deviations from spec

## Plan Review
Reviewed: 2026-12-16 | Level: low | Plan hash: 9247c086 | HEAD: 42a906c
Verdict: ready
Checked against code: 45 claims (0 graphify, 8 ctx_search, 37 path checks via ctx_shell): 45 ok, 0 failed, 0 unverified
Findings:
- none open above nit. Note: the working tree is on `main` (the handoff named `feat/enhance-some-functionality`);
  no commits are planned, but check the branch before `/implement`.
Fixed: FE test path (step 9), mixed-run naming in Langfuse (step 10), step 7 split into 7 and 7b | Left open: none

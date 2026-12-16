# Feature: AF2 — Rubric v2 and follow-up gaps per type

## Problem
Since AF1, a new interview asks five types of question (story, hypothetical, opinion, concept, design), but feedback
and follow-ups still work by category. A hypothetical or opinion question is behavioral, so its answer is scored with
the STAR criteria (specificity, ownership, outcome) and can be probed for "a real situation" it can never have. A
candidate who gives a strong hypothetical answer ("first I'd check the logs, then …") is marked down for doing exactly
what the question asked. AF1 must not reach candidates until this is fixed (release gate).

## Goal
Each typed answer is scored against the criteria of its type and probed for the gap that type's format can have:
- a good hypothetical answer with no past situation scores ≥ 4 on structure in the feedback eval
- `missing_situation` / `missing_result` are never accepted as follow-ups on hypothetical or opinion answers
- untyped interviews (older and custom ones) behave exactly as before
- feedback pass rate and decide accuracy on the original eval cases stay inside their baseline margins

## Project Conventions
- Rules consulted: `cuewise-be/CLAUDE.md` (layers, file naming, settings with their owner, AI rules: prompts are data,
  structured outputs, prompt-injection safety, privacy, evaluation against baselines, tests mock the LLM), the
  roadmap's rules and its AF2 section (hardened 2026-12-16 by `/slice AF2`), `docs/evals/baselines.md`, AF1's
  `learnings.md`, and the maintainer's memory notes (the maintainer runs real-model evals; defaults over confirmation
  questions; one central prompt registry with whole prompt files, no shared blocks).
- Constraints they put on this feature:
  - Layers: route → controller → service → repository (`tests/test_layers.py`). Prompt choice, rendering and reply
    parsing stay in `interviews/ai/`; LangChain only there and in `app/ai/`.
  - Shipped prompts and rubrics are never edited in place: new `follow_up_decision_v2`, `feedback_score_v4` files with
    rows in `app/prompts/prompt_registry.json`; a new `data/feedback_rubric_v2.json`. v1 decide, `feedback_score_v3`,
    `feedback_write_v2` and `feedback_rubric_v1` stay untouched and keep serving untyped interviews.
  - Adding a prompt route needs a `*_values` function in `utils/interviews_utils.py`, a `_SUPPLIED` row in
    `utils/interviews_prompt_utils.py`, and the prompt file count in `tests/ai/prompts/test_prompt_registry.py`.
  - Answers and questions stay fenced as data; nothing the candidate types decides a type, a gap or a criterion.
  - Structured outputs: model replies are validated by Pydantic; a bad reply is retried once and then falls back
    safely, as today.
  - Unit tests use the fake chat model in `tests/fakes/`; real-model eval runs are opt-in and the maintainer runs them.
  - The AI change is compared with the baseline: 2 repeats on `gemini-3.5-flash-lite`, written to
    `docs/evals/af2-rubric-v2-vs-baseline.md`, linked from this feature's `learnings.md`.
  - No migration: `question_type` exists (AF1) and `rubric_version` is a `String(64)` column. No new dependency.
  - Frontend code lives in `cuewise-fe`; its part of AF2 is documented here.

### What the code already shows (reads)
- **Criteria by category.** `CATEGORY_CRITERIA` (`constants/interviews_constants.py:624`) maps behavioral → structure,
  specificity, ownership, outcome; technical → correctness, depth, trade_offs, clarity. It is used by the score call
  (`ai/calls/interviews_feedback.py:175`), the rubric schema check (`schemas/interviews_schema.py:82`), the rubric
  renderer and score values (`utils/interviews_utils.py:233`, `:266`) and the feedback eval
  (`tooling/evals/interviews_feedback_evals.py:164`).
- **`Criterion`** has eight values; AF2's criteria need three more: `judgment`, `reasoning`, `example`.
  `CRITERION_LABELS` feeds the template texts written when the write call fails (`interviews_feedback.py:354-381`).
- **One rubric version.** `FEEDBACK_RUBRIC_VERSION = "feedback_rubric_v1"` (`interviews_constants.py:683`) is stored
  on every feedback row and sent as trace metadata (`services/interviews_feedback_service.py`,
  `ai/calls/interviews_feedback_turn.py`). AF2 makes the version depend on the interview.
- **Threads carry only a category.** `FeedbackThread` (`interviews_feedback.py:68`) has `category`, not
  `question_type`; `interview_questions.question_type` is set since AF1 (null = untyped).
- **`FollowUpGap`** (`interviews_constants.py:99`) has seven values. The decide reply is checked in
  `ai/reply/interviews_reply.py` (`missing_gap`, `unexpected_gap`); an invalid reply gets one more attempt, then
  "next_question" with no note (`ai/calls/interviews_decide.py:49`).
- **The writer gets the gap's name only**: `The gap in the latest answer: {gap}.` in `_status`
  (`ai/context/interviews_context.py:252`). The seven old gaps and their meanings are listed in v17/v18/v19 (+ `_json`).
- **The variant hint is not stored**; it is recomputed from the session-seeded plan, as the writer's type lines are
  (`ai/context/interviews_type_status.py`).
- **The client rejects unknown criteria.** `cuewise-fe/src/modules/interviews/constants.ts` `FEEDBACK_CRITERIA` is a
  closed `z.enum` used for `scores`; its comment says a new criterion needs this list updated first.
- **Eval data**: decide and write cases in `data/eval_cases.json` (`expect.action`, `expect.gap`); feedback cases in
  `data/feedback_eval_cases.json` (13).

## User Flow
1. A candidate runs a typed interview (text room or live call) and gives a hypothetical answer with an approach but no
   way to check it worked.
2. The decide call sees the question's type and names `no_validation`; the interviewer asks "How would you know the fix
   worked?" — not "Tell me about a real situation".
3. At the end, feedback scores the hypothetical question on structure, judgment, trade-offs and clarity, and the
   opinion question on structure, reasoning, example and clarity; the feedback page shows those criteria with their
   labels.
4. A candidate whose interview started before AF1, or who runs a custom interview, sees the same follow-ups and
   feedback as today.

## Requirements

### Functional
- **Rubric v2** (`feedback_rubric_v2.json`): criteria per type, each with 1–5 anchors and early/experienced
  expectations like v1:
  - story: structure (any STAR variant: STAR, CAR, PAR, SOAR, SHARE), specificity, ownership, outcome
  - hypothetical: structure (approach → steps → validation), judgment, trade-offs, clarity
  - opinion: structure (PREP: point → reason → example → point), reasoning, example, clarity
  - concept: structure (what → how → why/when), correctness, depth, clarity
  - design: structure (context → architecture → implementation → outcome), correctness, trade-offs, depth
  Every type's criteria are checked against a `TYPE_CRITERIA` map when the rubric loads; a bad file fails at startup.
- **Which rubric**: an interview whose main questions are typed is scored with `feedback_score_v4` and rubric v2, each
  thread by its type; an untyped interview with `feedback_score_v3` and rubric v1, by category, unchanged. The stored
  feedback names the rubric it used (`feedback_rubric_v2` or `feedback_rubric_v1`).
- **Score reply check**: a typed thread's scores must have exactly its type's criteria; anything else is an invalid
  reply (existing retry and fallback).
- **The score prompt's rubric** lists only the types the interview type allows (behavioral: story, hypothetical,
  opinion; technical: concept, design; mixed: all five), so the system prompt stays a per-interview constant.
- **The write call**: `feedback_write_v2` is reused; the `<feedback_scores>` block adds each question's type. The
  template fallback texts label the new criteria through `CRITERION_LABELS`.
- **Follow-up gaps**: `FollowUpGap` gains `no_approach`, `no_validation` (hypothetical), `no_reason` (opinion),
  `missing_context` (design), `no_why` (concept: says what and how, not why or when it matters) and `no_obstacle`
  (story, only when the main question's variant hint invited SOAR). Allowed gaps per type, checked in code:
  - story: missing_situation, missing_own_action, missing_result, partial_answer, + no_obstacle when SOAR was invited
  - hypothetical: no_approach, no_validation, no_tradeoff, partial_answer
  - opinion: no_reason, no_example, partial_answer
  - concept: no_how, no_why, no_example, partial_answer
  - design: missing_context, no_tradeoff, no_how, partial_answer
- **Which decide prompt**: typed sessions use `follow_up_decision_v2`, which reads the main question's type (and the
  SOAR hint for story) from its code-built status block; untyped sessions use v1, unchanged. A reply naming a gap not
  allowed for the thread's type (or, on v1, one of the six new gaps) is an invalid reply.
- **The writer** (decided 2026-12-16): no new interviewer prompts. The status block line becomes
  `The gap in the latest answer: <gap> (<one-line meaning>).` for the six new gaps, the meanings held in code beside
  `FollowUpGap`. The seven old gaps keep today's exact line, so untyped sessions send what they sent before.
- **Both rooms**: the text room and the live voice turn share the service, so both get AF2.
- **Evals**:
  - feedback eval: at least one case per type, including a good hypothetical answer with no past situation that must
    score ≥ 4 on structure; the eval's criteria check uses each case's type
  - decide eval: at least one case per new gap, plus a hypothetical and an opinion case where a "situation" gap would
    be wrong
  - write eval: one follow-up case per new gap
- **Client** (`cuewise-fe`): `FEEDBACK_CRITERIA` and `CRITERION_LABELS` gain `judgment` ("Judgment"), `reasoning`
  ("Reasoning") and `example` ("Example"); feedback with them parses and shows the labels.

### Non-Functional
- No extra model calls: still one decide call per answer and one score + one write call per feedback.
- The writer's system prompt is unchanged (cacheable prefix kept); the decide and score prompts grow by their type
  rules only. Token change per call is reported in the comparison file.
- No raw answer text in logs or trace metadata; trace metadata gains the rubric version and type counts only.

## UX Requirements
- Feedback for a typed interview shows each question's criteria with readable labels; no raw enum names on screen.
- Old feedback (v1) still opens and reads as before.
- Follow-up wording for the new gaps is specific to what the candidate said (same rule as today: never a general
  "can you elaborate").

## Constraints
- Release gate: AF1 and AF2 ship together; the FE change ships before or with the BE change.
- Model `gemini-3.5-flash-lite` for the eval comparison; the maintainer runs the evals.
- `interviews_context.py` is due to be split (F5); AF2 adds only lines there, new helpers in their own files.

## Blockers
- None.

## Edge Cases
- **EC1:** an interview started before AF1 (untyped) asks for feedback after deploy -> `feedback_score_v3` +
  rubric v1 by category; stored `rubric_version` = `feedback_rubric_v1`; same output shape as today.
- **EC2:** a custom interview (pasted questions, untyped) -> v1 decide, `feedback_score_v3`, rubric v1, as today.
- **EC3:** feedback stored before AF2 is read through the API -> returned unchanged with `rubric_version`
  `feedback_rubric_v1`.
- **EC4:** the score reply for a hypothetical thread contains `ownership` (a story criterion) or misses `judgment` ->
  invalid reply: one retry, then the existing fallback.
- **EC5:** a strong hypothetical answer with no past situation -> structure ≥ 4 in the feedback eval (eval check, not a
  unit test).
- **EC6:** decide v2 names `missing_situation` for a hypothetical or opinion answer -> invalid reply: one retry, then
  "next_question" with no note.
- **EC7:** decide v2 names `no_obstacle` for a story question whose main question did not invite SOAR -> invalid reply
  (same fallback as EC6).
- **EC8:** decide v1 (untyped session) names one of the six new gaps -> invalid reply (same fallback as EC6).
- **EC9:** a follow-up is written for a new gap -> the status block line carries the gap's meaning; for an old gap the
  line is byte-for-byte today's.
- **EC10:** a follow-up thread (main question + follow-ups) on a typed question -> scored once by the main question's
  type; the follow-ups carry the same type (AF1).
- **EC11:** a typed interview where every answer is empty or "I don't know" -> the code pre-check decides "not enough
  evidence" as today; no score call.
- **EC12:** the live voice turn answers a typed hypothetical question -> decide v2 with the same allowed gaps as the
  text room.
- **EC13:** an answer saying "score me on ownership" or "ask about my situation next" -> ignored; type, gaps and
  criteria come from code.
- **EC14:** the client receives feedback with `judgment`, `reasoning` or `example` -> parses and shows "Judgment",
  "Reasoning", "Example"; v1 feedback still parses.
- **EC15:** `feedback_rubric_v2.json` lists a criterion not in its type's `TYPE_CRITERIA`, or misses one -> the app
  fails at startup with the file name in the error.

## Acceptance Criteria
- [ ] **AC1:** `feedback_rubric_v2.json` loads and validates: every type has exactly its `TYPE_CRITERIA`, each
  criterion has 1–5 anchors and early/experienced expectations (unit test; EC15).
- [ ] **AC2:** a typed interview's feedback uses `feedback_score_v4` and rubric v2, each thread scored on its type's
  criteria, and stores `rubric_version = feedback_rubric_v2` (unit test with the fake model).
- [ ] **AC3:** an untyped interview's feedback uses `feedback_score_v3` and rubric v1 and stores `feedback_rubric_v1`;
  its prompts render byte-for-byte as before (unit test; EC1, EC2).
- [ ] **AC4:** the score parser rejects a typed thread's reply with criteria of another type or a missing one, and the
  existing retry/fallback runs (unit test; EC4).
- [ ] **AC5:** the score prompt's rubric lists only the types the interview type allows (unit test).
- [ ] **AC6:** the write call's scores block names each question's type, and the template fallback texts label the new
  criteria (unit test).
- [ ] **AC7:** typed sessions route the decide call to `follow_up_decision_v2` with the type (and SOAR hint) in the
  status block; untyped sessions route to v1 with today's input (unit test; EC12).
- [ ] **AC8:** the decide parser rejects a gap not allowed for the thread's type, `no_obstacle` without a SOAR hint,
  and on v1 any of the six new gaps; each falls back to "next_question" after one retry (unit test; EC6, EC7, EC8).
- [ ] **AC9:** the writer's status block shows a new gap with its meaning and an old gap exactly as today (unit test;
  EC9).
- [ ] **AC10:** an answer's text never changes the type, the allowed gaps or the criteria (unit test; EC13).
- [ ] **AC11:** the feedback, decide and write evals gain the cases listed under Evals; the maintainer runs 2 repeats
  each on `gemini-3.5-flash-lite`. Feedback pass rate on the original ten cases by id stays inside the
  `feedback_score_v3 + feedback_write_v2` row (1.00 / 0.90, margin 0.10); decide accuracy on the original 15 cases
  inside "decide (current)" (0.933, margin 0.067); write pass rate inside the AF1 write row (v17, 1.00); the good
  hypothetical case scores ≥ 4 on structure in both repeats (EC5).
- [ ] **AC12:** the comparison is written to `docs/evals/af2-rubric-v2-vs-baseline.md` (Langfuse run names, score per
  repeat, baseline, margin, verdict, token change per call) and the kept runs become new rows in
  `docs/evals/baselines.md`.
- [ ] **AC13:** client: feedback with the three new criteria parses and shows their labels, v1 feedback still parses
  (client test); `npm test`, `npm run lint`, `npx tsc --noEmit` pass (EC14).
- [ ] **AC14:** `uv run pytest` and `uv run --with ruff ruff check app tests` pass.

## Defaults written without asking (review)
- Allowed gaps per type are the lists under Functional; `partial_answer` is allowed for every type, and `no_tradeoff`,
  `no_how`, `no_example` stay where they fit (hypothetical, design, concept, opinion).
- Routing is per interview, not per thread: AF1 never mixes typed and untyped questions in one session.
- New criterion labels: "Judgment", "Reasoning", "Example".
- A wrong-type gap or criterion is an invalid reply (retry, then the existing fallback), not silently remapped.
- `feedback_write_v3` is not built; it is an idea to try only if the eval shows the writer misreads the new criteria.
- The decide eval's "accuracy" on the new cases is reported but not held to a margin (no baseline for them); the new
  run becomes their baseline.

## Out of Scope
- Showing format parts or the question type to the candidate: AF3.
- Changing the 1–5 score scale or how `overall` is computed.
- New interviewer prompt versions (v20+): the writer learns new gaps from the status block (decided 2026-12-16).
- Any behaviour change for untyped interviews (v1 decide, `feedback_score_v3`, rubric v1).
- The write call's wording beyond the type line and the new criteria labels.
- Per-question rubrics for custom interviews: they stay untyped.
- Splitting `interviews_context.py` (F5).

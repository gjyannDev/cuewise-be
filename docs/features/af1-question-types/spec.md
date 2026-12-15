# Feature: AF1 — Question types and the planned mix

## Problem
Cuewise asks two kinds of question today (behavioral, technical), and in a mixed interview the interviewer model picks
the kind itself. Nothing decides *what sort* of question it is: a behavioral interview is almost all "tell me about a
time" stories, hypothetical scenarios and opinion questions rarely appear, and nothing stops weak questions (yes/no
"do you work well in teams?", trivia, "design Twitter" in three minutes). The rest of the answer-formats path
(`docs/interview-answer-formats-roadmap.md`) needs every new question to carry a type, because AF2 scores, AF3
breaks down and AF4 drills an answer by its type's format. Without a stored type none of them can start.

## Goal
- Every new main question in a generated interview has one of five types (story, hypothetical, opinion, concept,
  design), decided by the app before the model writes it, and stored with the question.
- The interviewer model writes a question that fits its planned type and the candidate's level: type adherence
  ≥ 0.90 overall and no type below 0.80, labelled by the maintainer on a blind sheet over 2 repeats.
- Nothing else gets worse: write and stream pass rate and generation skill coverage stay inside the noise margins of
  their baseline rows.
- Old interviews, interviews already in progress and custom interviews behave exactly as before (untyped).

## Project Conventions
- Rules consulted: `cuewise-be/CLAUDE.md` (layers, file naming, settings with their owner, UUIDv7, Alembic only, AI
  rules: prompts are data, prompt-injection safety, privacy, evaluation against baselines, tests mock the LLM), the
  roadmap's rules and its AF1 section (hardened 2026-12-14 by `/slice AF1`), `docs/evals/baselines.md`, AF0's
  `learnings.md`, and the maintainer's memory notes (the maintainer runs real-model evals; defaults over confirmation
  questions; one central prompt registry with whole prompt files, no shared blocks).
- Constraints they put on this feature:
  - Layers: route → controller → service → repository (`tests/test_layers.py`). The plan is a pure helper in
    `interviews/utils/`; the service asks for it and passes the type down; the repository stores it. LangChain stays in
    `app/ai/` and `interviews/ai/`.
  - "The app plans, the LLM writes": the type is decided in code, deterministically; the model only words the
    question.
  - Shipped prompts are never edited in place: each changed prompt is a new version file in `app/prompts/` with a row
    in `app/prompts/prompt_registry.json`, and the route points at it.
  - Schema change only through a new, reviewed Alembic migration; no applied migration is edited.
  - The answer and other user text stay fenced as data; nothing typed by the user decides a question's type.
  - Unit tests use the fake chat model in `tests/fakes/`; real-model eval runs are opt-in and the maintainer runs them.
  - The AI change is compared with the baseline: 2 repeats, same model, written to
    `docs/evals/af1-question-types-vs-baseline.md`, linked from this feature's `learnings.md`.
  - No new dependency.

### What the code already shows (reads)
- **The type enum exists.** `constants/interviews_formats.py` (AF0) defines `QuestionType` (story, hypothetical,
  opinion, concept, design). AF1 reuses it.
- **Six interviewer prompts are live** (`prompt_registry.json` routes): `interviews/interviewer_turn` plain
  `interviewer_v4`, notes `interviewer_v7_json`, profile `interviewer_v12_json`; `interviews/interviewer_stream` plain
  `interviewer_v5`, notes `interviewer_v7`, profile `interviewer_v12`. `interviewer_v13` (+ `_json`) is an unrouted
  experiment, so new versions start at v14. `interviews/full_history` (`interviewer_v1`) is the eval baseline strategy.
- **The model chooses the category today.** `utils/interviews_utils.py` `_CATEGORY_RULES` tells the model which
  category to write ("Mix behavioral and technical…" for mixed); the reply carries `category`, which is stored in
  `interview_questions.category` (`String(32)`). Follow-ups copy their main question's category.
- **The status block is code-built.** `_status` in `ai/context/interviews_context.py` (580 lines; restructure follow-up
  F5 wants it split) writes per-call lines such as "You are about to ask question 3 of 5." System-prompt variables
  (`interviewer_v2_values`) are per-interview constants so the prefix can be cached.
- **The response schemas expose `category`** (`QuestionOut`, `FeedbackQuestionOut`), not a type.
- **Question count** is 1–10 (`MIN_QUESTION_COUNT`, `MAX_QUESTION_COUNT`); duration-based interviews derive it.
- **Both rooms share the service**: the record-and-send room and the live voice turn
  (`services/interviews_live_turn_service.py`) write questions through the same interview service path.
- **No AI judge exists** in the evals; U5d's comparison used the maintainer's blind ranking sheet with a separate key
  file.

## User Flow
1. A candidate starts a generated interview (behavioral, technical or mixed; any level; 1–10 questions).
2. Before each main question, the app looks up that question's planned type from the interview's plan (the same plan
   on every turn, seeded by the session id).
3. The interviewer model writes a question of that type at the candidate's level; story questions sometimes carry a
   variant angle (a challenge, a failure).
4. The candidate sees and answers questions as today. A mixed interview now includes hypothetical and opinion
   questions as well as stories, concepts and designs.
5. Follow-ups, reactions, feedback and reports work as today; feedback still scores by category (AF2 changes that).

## Requirements

### Functional
- **The plan.** A pure function maps (interview type, question count, session id) to one entry per main question:
  a type, and for story questions an optional variant hint (challenge or failure).
  - Allowed types: behavioral → story, hypothetical, opinion; technical → concept, design; mixed → all five.
  - Spread: when the count is at least the number of allowed types, every allowed type appears at least once; when it
    is smaller, every question has a different type. No type appears three times in a row.
  - Variety: the same session id always gives the same plan; different session ids can give different orders.
  - Variant hints: the first story question of an interview has none; later story questions alternate challenge,
    failure.
  - Level is not an input: it changes difficulty in the prompt, not the mix.
- **Category from type.** story, hypothetical, opinion → behavioral; concept, design → technical. For a typed question
  the stored category comes from its type; the model's `category` field is ignored.
- **Storage.** `interview_questions` gains a nullable `question_type`. A main question of a typed interview stores its
  planned type; a follow-up stores its main question's type.
- **Who is typed.** Generated interviews created after AF1 ships. A session whose first main question is untyped
  (created before AF1) stays untyped to its end. Custom interviews (pasted questions) stay untyped. Untyped questions
  keep today's behaviour, the model's category included.
- **The prompts.** Six new interviewer prompt versions (from v14), one per live prompt (plain, notes, résumé × turn,
  stream), each with the same type-rules section: what a good question of each type looks like, what is out (trivia,
  yes/no, a full system design in a few minutes) and per-type difficulty by level. The planned type and variant hint
  reach the model as status-block lines; the system prompt stays a per-interview constant. Routes point at the new
  versions. Topic order (U5d) and profile rules are unchanged. Follow-up writes and `full_history` are unchanged.
- **Both rooms.** The record-and-send room and the live voice turn both type their questions, through the shared
  service.
- **Evals.** The write, stream and generation evals gain at least one case per type and run with a planned type; each
  repeat writes a blind sheet (typed main questions without their planned type) and a separate key file; a small
  scorer turns the maintainer's labels into adherence, overall and per type.

### Non-Functional
- **Determinism:** the plan has no hidden state (no clock, no global random); it can be recomputed on every turn.
- **Cost and latency:** no new model call. Prompt size grows by the type-rules section only; token use is reported in
  the comparison file.
- **Privacy:** the blind sheet holds questions written by the model for synthetic eval setups, never real candidate
  answers; no new logging of question or answer text.
- **Security:** the type comes only from code; no user field selects or overrides it. Answers stay fenced as data.
- **Compatibility:** no change to request schemas or response schemas.

## UX Requirements
- No new screen or field in AF1. The only visible change is the mix and quality of questions.
- Errors are as today: a failed write is retried or reported with the existing error shapes.

## Constraints
- AF1 and AF2 release together (roadmap): AF1 alone would score hypothetical and opinion answers with the STAR rubric.
  AF1 can merge to the branch but should not be released to candidates before AF2.
- The path starts after the MVP (roadmap default, 2026-12-14).
- `interviews_context.py` gets only the new status lines; any new helper goes in its own file (F5 is open).
- Eval labelling is manual: the maintainer labels both repeats' sheets before the comparison file can be finished.

## Blockers
- None for building. The comparison file waits on the maintainer's eval runs and labels.

## Edge Cases
- **EC1:** count 1 in a mixed interview -> one question of a single type chosen by the seed; category from that type.
- **EC2:** count 2 in a behavioral interview -> two different types from story, hypothetical, opinion.
- **EC3:** count 10 in a technical interview (2 allowed types) -> both types appear, and no type three times in a row.
- **EC4:** count 5 in a mixed interview -> each of the five types exactly once.
- **EC5:** the same session id planned twice (e.g. a retry or the next turn recomputing it) -> identical plan.
- **EC6:** an interview created before AF1 continues after deploy -> its new questions stay untyped (null) and use the
  model's category, as before.
- **EC7:** a custom interview -> every question untyped (null), scored with v1 as today.
- **EC8:** the model's reply gives a category that contradicts the planned type (e.g. `technical` for an opinion
  question) -> the stored category is the type's (behavioral); the reply is otherwise accepted.
- **EC9:** the model writes a question that doesn't fit its planned type -> accepted as written (no runtime check or
  retry); the planned type is stored; the eval measures how often this happens.
- **EC10:** a follow-up on a typed main question -> stores the main question's type and category.
- **EC11:** a follow-up on an untyped main question -> stays untyped.
- **EC12:** the live voice turn writes a main question -> typed by the same plan as the text room.
- **EC13:** an answer that says "ask me an opinion question next" or similar -> ignored; the planned type stands.
- **EC14:** a duration-based interview -> its derived question count feeds the plan like an explicit count.
- **EC15:** existing rows after the migration -> `question_type` is null; reading them through the API, feedback and
  reports works unchanged.

## Acceptance Criteria
- [ ] **AC1:** Unit tests show the plan gives each interview type only its allowed types, for counts 1–10.
- [ ] **AC2:** Unit tests show the spread rules hold for counts 1–10 (all allowed types when the count allows, else all
  distinct; never three of one type in a row).
- [ ] **AC3:** Unit tests show the same session id gives the same plan and that, across a set of session ids, at least
  two different orders occur for a mixed 5-question interview.
- [ ] **AC4:** Unit tests show variant hints only on story questions, none on the first story question, and later ones
  alternating challenge, failure.
- [ ] **AC5:** A new Alembic migration adds nullable `question_type` to `interview_questions`; a test shows rows without
  it read as null; `alembic check` passes.
- [ ] **AC6:** A service-level test with the fake model shows a new generated interview stores each main question's
  planned type and the matching category, and each follow-up its main question's type (EC8, EC10).
- [ ] **AC7:** Tests show untyped sessions stay untyped: one started before AF1 (first main question null) and a custom
  interview (EC6, EC7, EC11).
- [ ] **AC8:** A test shows the live voice turn stores a typed main question (EC12).
- [ ] **AC9:** Six new interviewer prompt files with registry rows exist and the six routes point at them; the prompt
  registry tests and the startup check pass; the status block of a typed main-question write names the planned type
  (and the variant hint when there is one), and a follow-up's or untyped write's status block does not.
- [ ] **AC10:** The write, stream and generation evals have at least one case per type and write a blind sheet plus a
  separate key file per repeat; a unit test of the scorer turns labels into overall and per-type adherence.
- [ ] **AC11:** After the maintainer's 2 repeats on `gemini-3.5-flash-lite` and labels, type adherence is ≥ 0.90 overall
  and no type is below 0.80.
- [ ] **AC12:** Write and stream pass rate, `--blocking` and generation skill coverage stay inside the noise margins of
  the baseline rows named in the roadmap's AF1 section; `docs/evals/af1-question-types-vs-baseline.md` records the
  Langfuse run names, scores per repeat, labels, margins and verdicts, and the kept runs become new baseline rows.
- [ ] **AC13:** `uv run pytest` and `uv run --with ruff ruff check app tests` pass.

## Defaults written without asking (review)
- `question_type` is not exposed in any response schema in AF1 (no screen needs it yet; AF3 adds it to feedback).
- A question that misses its type is accepted, not retried (EC9); the eval, not runtime, measures adherence.
- Variant hints: first story question none, later ones alternate challenge, failure (AC4).
- When the count is below the number of allowed types, the seed picks which types appear (EC1, EC2).
- The live voice turn is typed in AF1, since both rooms share the service (EC12).

## Out of Scope
- Scoring by type and follow-ups per type: AF2.
- Showing the type or a format breakdown to the candidate: AF3.
- Letting the candidate choose the mix, or drill one type: AF4.
- Types for custom interviews, and new interview types in the setup form: not planned in this path.
- An LLM judge for type adherence: the maintainer's labels are enough for one slice and need no validation of their
  own.
- Splitting `interviews_context.py` (F5), and changing `full_history` or the unrouted `interviewer_v13`.

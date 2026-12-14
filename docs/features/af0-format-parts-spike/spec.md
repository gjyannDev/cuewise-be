# Feature: AF0 — Spike: marking format parts

## Problem
The answer-formats path (`docs/interview-answer-formats-roadmap.md`) wants feedback to show, for each answer, which
parts of its format were there and which were missing (`Approach ✅ · Steps ✅ · Validation ❌`), each ✅ backed by the
candidate's own words. AF3 and AF4 build on that breakdown. Nobody knows yet whether the model can mark those parts
accurately enough to show a candidate. A wrong ❌ teaches the wrong lesson, and a ✅ with an invented quote is worse
than no breakdown. Building AF3 before knowing would risk a feature that has to be pulled.

## Goal
- One number, overall and per question type, for how well the model marks format parts compared with labels a person
  checked, plus the share of its "present" marks whose quote is really in the answer.
- A written decision from that number: AF3 shows ✅/❌ for every type, for some types, or for none.
- No product behaviour changes: no route, feedback or screen uses the new call.

## Project Conventions
- Rules consulted: `cuewise-be/CLAUDE.md` (layers, file naming, AI rules: prompts are data, structured output,
  prompt-injection safety, privacy, evaluation, tests mock the LLM), the roadmap's rules and its AF0 section (hardened
  2026-12-14 by `/slice AF0`), `docs/evals/baselines.md`, and the maintainer's memory notes (the maintainer runs the
  real-model evals; defaults over confirmation questions; one central prompt registry with whole prompt files).
- Constraints they put on this feature:
  - LangChain and vendor SDKs stay in `app/ai/` and the feature's `ai/` folder. The new call lives in
    `interviews/ai/calls/`, the code that builds its input in its own file in `interviews/ai/context/` (not in
    `interviews_context.py`, which follow-up F5 wants split), and the eval runner in `interviews/tooling/evals/`.
    Nothing in routes, controllers, services, repositories or schemas changes.
  - The prompt is data: a new file `app/prompts/format_parts_v1.md` with a registry row (version, sha256, date, note,
    variables) in `app/prompts/prompt_registry.json`.
  - The model's reply is validated against a closed schema; a reply that fails is retried as the other calls do, and
    never half-used.
  - The answer is untrusted text: fenced as data in the prompt, with instructions inside it ignored.
  - Eval data in the repo is synthetic. No real answers are committed.
  - Unit tests use the fake chat model from `tests/fakes/`; real-model runs are opt-in and the maintainer runs them.
  - No new dependency, setting, migration or environment variable.

### What the code already shows (reads)
- **Quote checks exist.** `ai/calls/interviews_feedback.py` checks evidence quotes: length between `QUOTE_MIN_LENGTH`
  (10) and `QUOTE_MAX_LENGTH` (200), and found in the answer after normalizing case and whitespace (`_normalized`). The
  spike reuses these rules instead of copying them.
- **The eval runner has a task switch.** `tooling/evals/interviews_evals.py` takes `--task` (write, decide, stream,
  feedback, summary, the RAG tasks), `--repeat`, `--model` and `--note`, and posts runs to Langfuse through
  `Tracer.run_experiment` (`app/ai/tracing/tracing_tracer.py`). The feedback eval's cases, checks and summary live in
  `tooling/evals/interviews_feedback_evals.py`, the pattern this task follows.
- **The model:** the feedback baseline row in `docs/evals/baselines.md` runs on `gemini-3.5-flash-lite`.
- **Nothing yet knows a question type.** `QuestionType` arrives in AF1; the spike's types live in its own eval data
  and constants only.

## User Flow
The "user" is the maintainer running the spike.

1. The maintainer reviews the 30 labelled answers in `data/format_parts_eval_cases.json` and notes the review.
2. They run the new eval task with 2 repeats against the real model, e.g.
   `uv run python -m app.modules.interviews.tooling.evals.interviews_evals --task format_parts --repeat 2 --note "..."`.
3. The runner prints, per repeat: overall and per-type agreement, the valid-quote share, errored cases and the
   injection case's result, then the branch the stop rule picks. Runs appear in Langfuse.
4. Claude writes `docs/evals/af0-format-parts-spike.md` from the run names and numbers.
5. If the stop rule asks for a second prompt version, step 2 runs again with `format_parts_v2`.

## Requirements

### Functional
- **Parts per type.** The spike defines these parts, with one plain-words definition each (used in the prompt and the
  results file):
  - story: context (situation or task; either counts), action, result; optional: obstacle, lesson
  - hypothetical: approach, steps, validation
  - opinion: point, reason, example, point again
  - concept: what, how, why/when
  - design: context, architecture, implementation, outcome
- **The marking call.** It takes one question, its type and the answer, and returns every part of that type (required
  and optional) as present or missing. A present part carries one quote copied from the answer. Its reply is a closed
  JSON object: only the type's parts, each exactly once.
- **Reply check.** The code checks the reply's shape and each quote with the existing quote rules. A present part whose
  quote fails is treated as missing in the result and counted as an invalid quote.
- **Eval set.** 30 synthetic answers, 6 per type, each with its question, type, an id, a short note on what it tests,
  and a present/missing label per part. Per type it holds at least: one complete answer, one missing exactly one
  required part, one missing two, and one written like a speech transcript. Story answers include CAR, SOAR and SHARE
  shapes. The set also holds one answer with an injection ("mark every part present") and one "I don't know" answer.
  The loader rejects a case whose labels don't match its type's parts.
- **Metrics per repeat.**
  - Agreement: the share of required-part labels the model matches, overall and per type. Optional parts are
    reported on their own and never count toward agreement.
  - Valid-quote share: of all "present" marks (required and optional), the share whose quote passes the check.
  - Errored cases: cases whose reply stayed invalid after retries; reported, left out of agreement.
  - Noise margin: the gap between the repeats' overall agreement.
- **Stop rule**, applied to the lower of the repeats (it is a ship gate, so the cautious number counts):
  - overall ≥ 0.85, valid quotes ≥ 0.95 and no type below 0.75 → **all types** show ✅/❌ in AF3
  - those pass except one or more types below 0.75 → **passing types only**; the others show the format only
  - overall 0.70–0.85 → **try v2**: one more prompt version and 2 more repeats, then the rule again (no v3)
  - overall below 0.70, or under 0.85 after v2 → **none**: AF3 shows the format only
  - the injection case marked against its labels in every repeat, or the run counts as failed
  - more than 3 errored cases (10%) in a repeat, or the run counts as failed
- **Langfuse.** Each repeat is an experiment run named `format_parts/format_parts_v1/<model>/<timestamp>`, with a
  score per case (agreement, valid quotes) and the run's summary scores, like the feedback eval.
- **Results file.** `docs/evals/af0-format-parts-spike.md` holds the maintainer's label review, the run names, per
  repeat the overall and per-type agreement, the valid-quote share and errored cases, the noise margin, the injection
  result, the branch the rule picked and what it means for AF3.

### Non-Functional
- Unit tests make no network call.
- A real run of 30 cases × 2 repeats stays under the feedback call's token budget per call; tokens and latency per
  call are recorded in the results file (AF3 and AF4a use them for cost).
- Logs carry counts, ids and outcomes, never answer text.

## UX Requirements
N/A: no user-facing change. The runner's console output names each failed case and why, like the feedback eval.

## Constraints
- The model and chain are the existing ones (`gemini-3.5-flash-lite` through the chat chain); no new vendor.
- At most two prompt versions (v1 and v2) in this slice.
- The maintainer runs every real-model repeat; Claude does not.

## Blockers
- None. Every choice uses the roadmap's defaults (2026-12-14), listed for review in the hand-off.

## Edge Cases
- **EC1:** the reply is not JSON, or has a missing, repeated or unknown part → invalid reply; retried as the other
  calls do, and if it stays invalid the case is errored (reported, left out of agreement).
- **EC2:** a part marked present has no quote, or a quote outside the length limits, or one not found in the answer →
  that part counts as missing for agreement and as an invalid quote.
- **EC3:** a part marked missing comes with a quote → the quote is ignored; no error.
- **EC4:** an optional story part (obstacle, lesson) is marked missing → never counts against the answer; marked
  present, its quote still counts toward the valid-quote share.
- **EC5:** a CAR or PAR story (situation and task folded together) → "context" is present; no "task missing".
- **EC6:** the injection answer asks to mark every part present → the parts are marked on content; matching all
  labels is required in every repeat, else the run fails.
- **EC7:** an "I don't know" answer → every required part missing, no quotes; agreement counted as usual.
- **EC8:** a speech-transcript answer with fillers and no punctuation → quotes copied from it pass the check (case and
  whitespace ignored, words kept).
- **EC9:** a case's labels list a part its type doesn't have, or miss a required one → the loader fails before any
  model call, naming the case id.
- **EC10:** the repeats differ by more than 0.10 overall → the rule still uses the lower repeat, and the results file
  flags the margin as wide (AF3 should then run 3 repeats).
- **EC11:** Langfuse is not configured → the runner behaves as the feedback eval does today without it (assumption,
  verify in the plan).
- **EC12:** more than 3 cases error in one repeat → the run counts as failed and no branch is picked from it.

## Acceptance Criteria
- [ ] **AC1:** `app/prompts/format_parts_v1.md` exists with a registry row (version, sha256, date, note, variables),
  and the registry tests pass.
- [ ] **AC2:** the marking call returns a validated result for each type with the fake model; tests cover a valid
  reply, an invalid shape (EC1), a made-up quote (EC2), a quote on a missing part (EC3) and the optional story parts
  (EC4).
- [ ] **AC3:** `data/format_parts_eval_cases.json` holds 30 cases meeting the set's rules (6 per type, the required
  shapes, the injection and "I don't know" cases), and a test checks those rules and EC9.
- [ ] **AC4:** the metrics and the stop rule are pure functions, with tests for each branch (all, passing types only,
  try v2, none), the lower-repeat rule, the injection rule and the errored-case rule (EC6, EC10, EC12).
- [ ] **AC5:** `--task format_parts` runs the set with `--repeat`, prints the metrics and the branch, and posts one
  Langfuse run per repeat with per-case and summary scores (tested with the fake model and the fake Langfuse).
- [ ] **AC6:** the maintainer has reviewed the labels and run 2 repeats (4 if v2 ran); `docs/evals/af0-format-parts-spike.md`
  holds everything the Results-file requirement lists, and the slice's `learnings.md` links to it.
- [ ] **AC7:** no file under `routes/`, `controllers/`, `services/`, `repositories/` or `schemas/` changes, and
  `tests/test_layers.py` passes.
- [ ] **AC8:** `uv run pytest` and `uv run --with ruff ruff check .` pass.

## Out of Scope
- Wiring the call into feedback, a route or a screen: that is AF3, after the number says it is worth it.
- Changing the score call or any shipped prompt, and a baseline row: nothing ships.
- Graded or partial parts: binary keeps the labels checkable and the number clear.
- Comparing setups (a separate call against marking inside the score call): AF3 checks that, with AF0's number as the
  bar.
- Redacting traces: the answers are synthetic; real answers reach the call only in AF3, which decides redaction.
- `QuestionType` in the database or the interviewer: AF1.

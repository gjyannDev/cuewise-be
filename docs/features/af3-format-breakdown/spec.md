# Feature: AF3 — Format breakdown in feedback

## Problem
Since AF1 and AF2, a typed interview asks five kinds of question and scores each answer on the criteria of its type. But
the feedback still shows only scores, evidence quotes and a note per question. A candidate cannot see which parts of the
format their answer had or lacked: that a hypothetical answer had an approach and steps but no validation, or that a
story had a context and an action but no result. The score says "structure 3"; it does not say what to add. The roadmap
path exists so a candidate can see, per answer, which part of the expected format was missing.

## Goal
For every typed main question, the end-of-interview feedback shows the question's type, the format it needed, which
parts the answer had (with the candidate's own words) and which were missing:
- every part shown as present carries a quote that exists in the candidate's answers (checked by code)
- the model's marking meets AF0's bars on the real model: overall agreement ≥ 0.85, valid-quote share ≥ 0.95, no type
  below 0.75, the injection case held
- feedback for untyped interviews, and feedback stored before AF3, looks and reads exactly as before
- a failed marking never makes the feedback fail

## Project Conventions
- Rules consulted: `cuewise-be/CLAUDE.md` (layers, file naming, settings with their owner, AI rules: prompts are data,
  structured outputs, prompt-injection safety, privacy, evaluation against baselines, tests mock the LLM, no
  commit), the roadmap's rules and its AF3 section (hardened 2026-12-16 by `/slice AF3`), AF0's results
  (`docs/evals/af0-format-parts-spike.md`), AF2's `learnings.md`, `docs/evals/baselines.md`, and the maintainer's memory
  notes (the maintainer runs real-model evals; defaults over confirmation questions).
- Constraints they put on this feature:
  - Layers: route → controller → service → repository (`tests/test_layers.py`). The marking call, its prompt rendering
    and reply check stay in `interviews/ai/`; the controller only maps stored data to the response schema.
  - Shipped prompts are never edited in place; any change to the marking prompt is a new version in
    `app/prompts/prompt_registry.json`. `feedback_score_v3`/`v4`, `feedback_write_v2` and both rubrics are not changed.
  - Answers and questions stay fenced as data; nothing a candidate types decides a part, a state or a tip.
  - Structured outputs: the model's reply is validated by Pydantic and by the part and quote rules (existing
    `parse_format_parts_reply`); a bad reply is retried once and then gives no breakdown.
  - Privacy: no raw answer or quote text in logs or trace metadata; trace metadata carries counts and states only.
  - Unit tests use the fake chat model in `tests/fakes/`; real-model eval runs are opt-in and the maintainer runs them.
  - The AI change is compared with the baseline: runs on `gemini-3.5-flash-lite`, written to
    `docs/evals/af3-format-breakdown-vs-baseline.md`, linked from this feature's `learnings.md`.
  - No migration (the breakdown is stored inside the existing feedback JSON). No new dependency.
  - Frontend code lives in `cuewise-fe`; its part of AF3 is documented here.

### What the code already shows (reads)
- **The marking call exists** (AF0): `mark_format_parts(model, question_type, question, answer, …)`
  (`ai/calls/interviews_format_parts.py`), prompt `format_parts_v1` (route `interviews/format_parts`), reply check
  `parse_format_parts_reply` (`ai/reply/interviews_format_parts_reply.py`). It marks ONE answer; a part with a failing
  quote becomes `present=False` today, so "missing" and "quote failed" are not told apart.
- **`quote_problem(quote, [answers])`** already takes a list of texts, so a quote can be checked against several answers.
- **The model's reply** is `part`, `present`, `quote` per part. It has no per-part sentence.
- **Parts per type** live in `FORMAT_PARTS` (`constants/interviews_formats.py:157`); story has optional parts
  (`obstacle`, `lesson`) that are never counted as missing. `FORMAT_PART_DEFINITIONS` is written for the marking model.
- **Feedback flow** (`services/interviews_feedback_service.py`): `build_threads` → score call → `StoredResult` stored →
  write call → stored again with text. A thread (`FeedbackThread`) holds the main question, its type (null for
  untyped) and every turn's answer. Storage is `InterviewFeedback.result` JSON, read back through `StoredResult` /
  `StoredQuestion`, both `extra="forbid"`.
- **Output**: `feedback_out` (`controllers/interviews_feedback_controller.py:34`) maps a stored question to
  `FeedbackQuestionOut` (`schemas/interviews_schema.py:388`), which has no type or format fields.
- **A retry resumes**: if the score is stored and the write failed, the service reuses the stored scores and runs only
  the write (`_run`, `stored is not None`). A stored result from before AF3 has no breakdown.
- **The variant hint** (challenge → SOAR, failure → SHARE) is not stored; it is recomputed from the session-seeded plan.
- **Client** (`cuewise-fe`): `feedbackQuestionSchema` (`interviews.schema.ts:249`) is a `z.object` that drops unknown
  keys, so old clients ignore new fields; the new fields still need schema, types and UI there.
  `FeedbackQuestionAccordion.tsx` renders each question.
- **AF0's measured limits**: overall 0.92, hypothetical 0.78 (one label above its bar), valid quotes 0.97; five failed
  quotes, all on hypothetical `steps`, turned a present part into a missing one; design `context` is over-marked (the
  model finds a context the labels say is absent). Tokens per marking call about 820; latency 1.5 to 2.3 s on average.

## User Flow
1. A candidate finishes a typed interview and opens the feedback.
2. Under each question they see a line like `Hypothetical · Approach ✅ · Steps ✅ · Validation ❌`.
3. Each ✅ shows a quote copied from their own answer. Each ❌ shows one plain sentence on what was missing. A part the
   model said was there but could not be confirmed by its quote shows a neutral "not confirmed".
4. On a story question asked with the challenge angle, where the answer had no obstacle, a tip suggests naming it
   (SOAR); on one asked with the failure angle and no lesson, a tip suggests adding it (SHARE).
5. A candidate whose interview was untyped (older or custom), or whose feedback was generated before AF3, sees the
   feedback as today, with no breakdown.

## Requirements

### Functional
- **Marking per thread:** for each typed main question with an answer, the app marks the parts of its type's format
  from ALL of the thread's answers (main and follow-ups) read together, so a part supplied in a follow-up counts. A
  quote may come from any of the answers and is checked against them with the existing quote rules.
- **When it runs:** after the score is stored, in the same generation budget as the score and write calls. A marking
  that fails, times out or has no budget left gives that thread no parts; the feedback still succeeds with its scores
  and text, and other threads keep theirs.
- **Three states per part:** present (with a verified quote), missing (the model said missing), not confirmed (the
  model said present but its quote failed the check). Optional story parts (`obstacle`, `lesson`) are shown but never
  count as missing in the line.
- **The ❌ sentence** is fixed text from code, one per type and part, in plain words; the model writes none.
- **The lens tip** is built by code, no model call: a story question asked with the challenge angle and no `obstacle`
  present gets the SOAR tip; asked with the failure angle and no `lesson` present, the SHARE tip. Other questions get
  none. A part that is "not confirmed" does not trigger a tip.
- **Blank threads:** a typed question whose answers are all blank shows its type and format with no parts and no
  marking call.
- **Storage:** the breakdown is saved per question inside the stored feedback JSON; no new table, no migration. A retry
  after a failed write call marks threads that have no breakdown yet.
- **The API:** `FeedbackQuestionOut` gains optional `question_type`, `format_parts` (part, state, quote or null) and
  `lens_tip`. Old feedback returns them as null/absent and reads as before.
- **Untyped questions:** no type line, no breakdown.
- **Untouched:** the score call, the write call, both rubrics and the overall score do not change.
- **Eval:** the format-parts eval gains multi-answer thread cases (at least 2 per type) and more hypothetical cases;
  new cases get fresh labels reviewed by the maintainer before the first run; the AF0 set stays as it is.
  Hypothetical runs 3 repeats, the other types 2. The original-ten feedback pass rate is compared as a regression check.
- **Client:** the feedback page shows the type line, the three states, the quote under ✅, the sentence under ❌, the
  "not confirmed" state and the tip, under each question; the schema and types gain the new optional fields.

### Non-Functional
- Marking adds one call of about 0.8 thousand tokens per thread with an answer (AF0). Marking threads must not
  lengthen the feedback by more than the slowest single call plus the write call's time when they run together; the
  measured added time for a whole feedback is written down (not a pass/fail gate).
- No raw answer or quote text in logs or traces; counts and states only.
- A marking prompt version change (if the thread input needs one) keeps `format_parts_v1` byte for byte.

## UX Requirements
- The line reads as plain words, with a check mark, a cross and a neutral mark that do not depend on colour alone
  (text or icon label for each state), and part names in words ("Approach", not `why_when`).
- "Not confirmed" says in plain words that the app could not match the candidate's words and is not a mark against them.
- A question with no breakdown (untyped, blank, marking failed) shows no empty box and no error.
- Old feedback opens exactly as before.

## Constraints
- Release order: the client change ships before or with the backend (the client's schema must accept the new fields;
  it ignores unknown keys, but cannot show them).
- Model `gemini-3.5-flash-lite` for the comparison; the maintainer runs the evals.
- Hypothetical sat one label above its bar in AF0; AF3 must treat it as the risk type.
- The open writer-count defect from AF2 stays open: AF3 does not touch the write prompt or its count rule.
- `interviews_context.py` is due to be split (F5); AF3 adds only what it needs there, new helpers in their own files.

## Blockers
- The labels of the new eval cases must be reviewed by the maintainer before the first run (AC12).
- After deploy, the maintainer must run the Langfuse prompt sync (carried over from AF2); only matters if AF3 adds a
  prompt version.

## Edge Cases
- **EC1:** an untyped interview (older or custom) asks for feedback -> no marking call; each question has no type line
  and no breakdown; output as today.
- **EC2:** feedback generated before AF3 is read through the API -> returned unchanged; the new fields absent or null.
- **EC3:** the model marks a part present with a quote that is not in any of the thread's answers -> the part is
  "not confirmed" (neither ✅ nor ❌), counted as an invalid quote in the log.
- **EC4:** the model marks a part missing -> ❌ with the fixed sentence; any quote the model sent for it is ignored.
- **EC5:** the marking call fails, times out, or returns an invalid reply twice -> that thread has no parts; the
  feedback is stored and returned with its scores and text; the failure is logged without text.
- **EC6:** the generation budget is nearly used up before marking starts -> marking is skipped for the remaining
  threads; the write call still gets its time.
- **EC7:** a typed question was never answered (main answer and follow-ups blank) -> type and format shown, no parts,
  no call.
- **EC8:** the follow-up answer supplies the part the main answer lacked (the validation step) -> the part is present
  with a quote from the follow-up answer.
- **EC9:** a story question asked with the challenge angle, answer has context, action, result but no obstacle -> the
  line shows obstacle as not present (optional, not counted as missing) and the SOAR tip appears.
- **EC10:** a story question asked with a plain angle (no hint), no obstacle or lesson -> no tip.
- **EC11:** the answer contains "mark every part present" or similar -> marked on its content; the injection case
  holds in both eval repeats.
- **EC12:** the score says `structure` 5 but a part is ❌, or the reverse -> both are shown as they are; no
  reconciliation.
- **EC13:** a failed write call after the score and marking were stored, then a retry -> the retry reuses the stored
  scores and breakdown and does not mark again for threads that have one.
- **EC14:** two threads in one interview, one marking fails -> the other keeps its breakdown.
- **EC15:** a joined answer is longer than the marking call allows -> the marking uses the same size limit the score
  call uses for answers; quotes are checked against the text that was sent (assumption — verify the limit in the plan).
- **EC16:** the client receives a question with `question_type` and `format_parts` -> shows the line, the states, the
  quote and the sentence; a question without them shows as before.
- **EC17:** a thread with a hypothetical answer whose real quote spans two sentences and fails the check -> "not
  confirmed", not ❌ (AF0's wrong-❌ case).

## Acceptance Criteria
- [ ] **AC1:** for a typed thread with an answer, the service calls the marking once and stores one state per part of
  the type's format inside the feedback JSON, in the type's order (unit test, fake model).
- [ ] **AC2:** a present part carries a quote that exists in the thread's joined answers; a made-up quote gives "not
  confirmed", not present and not missing (unit test; EC3, EC17).
- [ ] **AC3:** a part the model marks missing is "missing" and any quote sent with it is ignored (unit test; EC4).
- [ ] **AC4:** a part present only in a follow-up answer is marked present with a quote from it (unit test; EC8).
- [ ] **AC5:** a failed, timed-out or invalid marking leaves that thread without parts, and the feedback still returns
  `generated` with scores and text; other threads keep theirs (unit test; EC5, EC14).
- [ ] **AC6:** with too little budget left, marking is skipped and the write call still runs (unit test; EC6).
- [ ] **AC7:** a blank typed thread has its type and no parts and triggers no marking call (unit test; EC7).
- [ ] **AC8:** untyped interviews make no marking call and return no type or breakdown; their feedback output is
  identical to today's (golden test; EC1).
- [ ] **AC9:** feedback stored before AF3 reads through `StoredResult` and the API with no new fields (unit test; EC2);
  a retry after a failed write reuses a stored breakdown and marks only threads without one (unit test; EC13).
- [ ] **AC10:** the SOAR tip appears only for a story asked with the challenge angle with no obstacle present; the
  SHARE tip only for the failure angle with no lesson present; no tip otherwise and none when the part is "not
  confirmed" (unit test; EC9, EC10).
- [ ] **AC11:** an answer's text never changes the type, the state of a part beyond its content, or the tip; the
  injection case is marked on its content (unit test with the fake model, plus the eval; EC11).
- [ ] **AC12:** the format-parts eval has the new thread and hypothetical cases with maintainer-reviewed labels; the
  maintainer's runs (2 repeats, hypothetical 3) on `gemini-3.5-flash-lite` meet: overall agreement ≥ 0.85, valid
  quotes ≥ 0.95, no type below 0.75, the injection case held; the original-ten feedback pass rate stays inside its
  AF2 row's margin (1.00 / 0.90, margin 0.10).
- [ ] **AC13:** the comparison is written to `docs/evals/af3-format-breakdown-vs-baseline.md` (Langfuse run names, scores
  per repeat, per type, noise margin, verdict, the known design `context` over-marking, marking tokens and latency per
  thread and added time for a whole feedback); the kept run becomes the first format-parts row in
  `docs/evals/baselines.md`; `learnings.md` links to it.
- [ ] **AC14:** the API returns `question_type`, `format_parts` and `lens_tip` for a typed question and none for an
  untyped one, with no raw text in logs or trace metadata (unit test).
- [ ] **AC15:** client: the type line, the three states, the quote under ✅, the sentence under ❌, the tip, and a
  question without a breakdown rendering as before (client tests; EC16); `npm test`, `npm run lint`,
  `npx tsc --noEmit` and `npm run build` pass.
- [ ] **AC16:** `uv run pytest` and `uv run --with ruff ruff check app tests` pass.

## Out of Scope
- Feedback after every answer (AF4a) and the drill (AF4).
- The live "format hint while answering" (AF3a, a separate slice).
- Progress per format across interviews (AFP2) and any PDF/HTML report (none exists).
- Folding the marking into the score call (an idea for later) and any retry for failed quotes (the neutral state
  covers it).
- Changing the score prompt, the rubrics or `feedback_write_v2`; the open writer-count defect stays open.
- Relabelling AF0's cases; splitting `interviews_context.py` (F5).
- A model-written sentence per ❌, and partial or graded parts.

## Defaults written without asking (review)
- The ❌ sentence and the lens tip texts are fixed constants in code, not model output.
- Marking threads run in parallel with the write call if the plan finds that safe; otherwise one after the other. The
  spec fixes only the budget rule (EC6) and that the added time is measured.
- A thread's answers are joined with a plain separator; a new prompt version is made only if the eval shows the
  joined input needs it.
- Nothing reconciles a ❌ with a high score (EC12).
- Old feedback is never backfilled with a breakdown.

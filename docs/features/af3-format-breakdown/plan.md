# Implementation Plan: AF3 — Format breakdown in feedback

## Overview
After the score is stored, the app marks the parts of each typed question's format with AF0's call (all of the thread's
answers read together), stores the marks inside the feedback JSON, and the API and the client show a type line, ✅ with
a quote, ❌ with a fixed sentence, a neutral "not confirmed", and a code-built SOAR/SHARE tip.

## Architecture & Design
Spec: `docs/features/af3-format-breakdown/spec.md`. Flow inside `FeedbackService._run`: score (unchanged) → store →
**mark** (new, one AF0 call per typed thread that has an answer, in parallel threads, inside the feedback deadline) →
store → write (unchanged) → store. The mark step never raises into the feedback: a thread whose call fails, times out
or has no budget has no breakdown. The reply check from AF0 gains a third state (present / missing / not confirmed);
the lens tip and the ❌ sentences are code (constants and one pure function). The stored question keeps the part
states and the tip's key, so the wording can change later without a migration; the controller turns them into labels,
sentences and tip text for `FeedbackQuestionOut`. No prompt, rubric, score or write call changes, so no new prompt
version and no Langfuse sync. No migration.

## Approaches Considered

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. A separate marking step after the score, results stored in the feedback JSON | Reuses AF0's measured call and its quote rules; score and write stay untouched (old baselines still apply); one more call per thread | **Yes** — spec and roadmap rule (marking is AF0's call; folding into the score prompt is a later idea) |
| B. Fold the marking into `feedback_score_v4` | One call fewer, but changes the shipped score prompt and re-opens its baseline; not measured | No — out of scope in the spec |
| C. Mark when the feedback is read (GET) | No stored data, but a paid LLM call on every read and slow pages | No — breaks "stored feedback reads as before" |

Decided in the spec and the grilling: all answers joined with a blank line into the existing `<answer>` block (keeps
`format_parts_v1` unchanged, and quotes are checked against the separate answers); parallel threads
(`ThreadPoolExecutor`, stdlib); ❌ sentences and tips in code; backend serves labels, sentences and tip text (one
source of copy; the client does not duplicate them).

## Spec Requirements -> Implementation
- Part states, labels, ❌ sentences, tip texts (constants) -> Step 1
- Three states, quote check across answers, ignored quote on a missing part -> Step 2
- Marking call reads all answers; per-call time cap -> Step 2
- Lens tip rule -> Step 3
- Test double for the marking route -> Step 4
- Marking per thread, parallel, no-time skip, failure isolation, blank thread -> Step 5
- Storage in the feedback JSON, when it runs, retry reuse, untyped none, old feedback -> Step 6
- API fields and mapping -> Step 7
- Eval cases (thread, hypothetical), runner, `--cases` flag -> Step 8
- Maintainer runs, comparison file, baseline row, cost note, learnings -> Step 9
- Client schema, types, breakdown component, tests -> Steps 10, 11
- Gates, roadmap Progress, graphify, tracker -> Step 12

## Implementation Steps
Checkpoint interval: every 3 steps. Step 8 ends with a mandatory stop for the maintainer's label review.

Per-step verify = the step's tests plus the gate commands (Testing Strategy).

1. **Part states and copy** — new `PartState` (present, missing, not_confirmed), `LensTip` (soar, share) enums; per
   `(type, part)` a plain-words label and a ❌ sentence; the two tip texts; `MARK_MIN_SECONDS` and `MARK_MAX_WORKERS`
   constants (read through the module at call time, so a test can change them). Copy lives in its own file (the
   formats file is already large). —
   Files: new `app/modules/interviews/constants/interviews_format_copy.py`,
   `app/modules/interviews/constants/interviews_formats.py` (enums only), new
   `tests/modules/interviews/constants/test_format_copy.py` —
   Verify: `uv run pytest tests/modules/interviews/constants/test_format_copy.py -q` + gates —
   Test: first. Seam (user-confirmed): the public constants. Slices: every `(type, part)` of `FORMAT_PARTS` has a label
   and a sentence; no extra keys; labels hold no enum names (no underscores); both tips named by `LensTip`.

2. **Reply check with three states, call reads many answers** — `PartMark` gains `state`, keeping `present` as
   "state is present" so AF0's agreement metric is unchanged; a part marked present whose quote fails is
   `not_confirmed`, a part marked missing is `missing` and its quote is ignored; `parse_format_parts_reply` takes the
   answers as a sequence and checks quotes against each; `mark_format_parts` takes `answers`, joins them with a blank
   line for the prompt, and a `budget_seconds` upper bound on top of the 15 s cap. The AF0 eval runner and tests are
   updated to the new signature (`[case.answer]`). —
   Files: `app/modules/interviews/ai/reply/interviews_format_parts_reply.py`,
   `app/modules/interviews/ai/calls/interviews_format_parts.py`,
   `app/modules/interviews/tooling/evals/interviews_format_parts_evals.py`,
   `tests/modules/interviews/ai/reply/test_format_parts_contract.py`,
   `tests/modules/interviews/ai/calls/test_format_parts.py`,
   `tests/modules/interviews/tooling/evals/test_format_parts_evals.py` —
   Verify: `uv run pytest tests/modules/interviews/ai/reply/test_format_parts_contract.py tests/modules/interviews/ai/calls/test_format_parts.py tests/modules/interviews/tooling/evals/test_format_parts_evals.py -q` + gates —
   Test: first. Seam (user-confirmed): `parse_format_parts_reply(type, answers, text)`, plus `mark_format_parts` with
   the fake model. Slices (one behaviour each): a real quote → present; a made-up quote → not_confirmed (EC3); a
   multi-sentence quote that is not in any answer → not_confirmed (EC17); present only in the second answer →
   present with that quote (EC8, AC4); a missing part with a quote → missing, quote dropped (EC4); a joined-answer
   prompt carries every answer inside the answer block (AC4); an injected "mark every part present" answer with a
   fake all-present reply gives only not_confirmed (EC11, AC11); the AF0 numbers computed from `present` do not
   change for the AF0 cases.

3. **The lens tip** — a pure function from (type, variant hint, marks) to `LensTip | None`: story + challenge angle +
   `obstacle` not present → soar; story + failure angle + `lesson` not present → share; a `not_confirmed` part gives
   no tip; everything else none. —
   Files: new `app/modules/interviews/utils/interviews_format_utils.py`, new
   `tests/modules/interviews/utils/test_format_utils.py` —
   Verify: `uv run pytest tests/modules/interviews/utils/test_format_utils.py -q` + gates —
   Test: first. Seam (user-confirmed): `lens_tip(question_type, variant, marks)`. Slices: challenge without obstacle →
   soar (EC9); challenge with obstacle → none; failure without lesson → share; no hint → none (EC10); hypothetical
   with any marks → none; obstacle `not_confirmed` → none.

4. **Test double for the marking route** — the `llm` fixture routes by the system prompt's role line; unscripted, the
   marking prompt would fall to the interviewer fake and consume its scripted replies. Add a marker for
   `format_parts_v1`, an `llm.parts` fake and `script_parts(...)`; unscripted it replies with an invalid marking
   (so nothing gets a breakdown). An autouse fixture sets `MARK_MAX_WORKERS` to 1 on the step 1 constants module (not
   on the generator, which does not exist yet) so scripted replies are consumed in thread order; step 5 reads the
   value from that module at call time. —
   Files: `tests/modules/interviews/conftest.py` —
   Verify: existing `uv run pytest tests/modules/interviews -q` still green + gates — Test: skip (test
   infrastructure; proven by the whole interviews suite staying green and by step 5's tests).

5. **Marking per thread** — `FeedbackGenerator.mark(session_id, threads, deadline)` returns, per marked thread, the
   result or none plus the model results; runs only typed threads with at least one non-blank answer, in a
   `ThreadPoolExecutor` of at most `MARK_MAX_WORKERS`; skips remaining threads when `deadline.remaining()` is under
   `MARK_MIN_SECONDS` plus the write reserve, and gives each call `min(15 s, remaining − write reserve)`; a thread's
   failure never affects another; one tracer step (`feedback-mark`) with counts only (marked, skipped, failed,
   not_confirmed), never text, opened only when at least one thread is eligible, so an untyped or fully blank
   interview's trace is exactly today's. The generator takes the format-parts context and token limit as keyword
   arguments with defaults (`FORMAT_PARTS_CONTEXT`, the score token limit), so its other construction sites stay
   unchanged: `FeedbackService.__init__` (`interviews_feedback_service.py:119`), the feedback eval
   (`tooling/evals/interviews_feedback_evals.py:344`) and the test helper (`test_feedback_turn.py:87`). —
   Files: `app/modules/interviews/ai/calls/interviews_feedback_turn.py`,
   `app/modules/interviews/constants/interviews_constants.py` (a step-name constant),
   `tests/modules/interviews/ai/calls/test_feedback_mark.py` (new) —
   Verify: `uv run pytest tests/modules/interviews/ai/calls/test_feedback_mark.py -q` + gates — Test: first. Seam
   (user-confirmed): `FeedbackGenerator.mark(...)` with the fake model. Slices: one typed thread → one call and its
   marks (AC1); a follow-up answer carries the part (EC8); a blank thread → no call (AC7, EC7); an untyped thread → no
   call (AC8); one failing call among two → the other keeps its marks (AC5, EC14); a provider error and an invalid
   reply twice → no marks, no raise (EC5); not enough budget → no call, the rest of the deadline untouched (AC6, EC6);
   several threads run on more than one worker and each gets its own thread's marks (the fake keys its reply on the
   question text).

6. **Storage and service flow** — `StoredPart` (part, state, quote) and `StoredQuestion` gain optional
   `format_parts` and `lens_tip` (key); old rows read as none; `_Interview` gains `question_count`; after the score is
   stored (and on a resume that has a stored score), `_run` marks the threads whose stored question has no breakdown,
   computes each tip from the session-seeded plan's variant, stores the result, then runs the write call;
   `StoredResult.with_text` keeps the new fields; marking usage goes to the trace and the summary log (counts), not to
   new columns. —
   Files: `app/modules/interviews/ai/calls/interviews_feedback.py`,
   `app/modules/interviews/services/interviews_feedback_service.py`,
   `app/modules/interviews/ai/calls/interviews_feedback_turn.py` (`log_feedback_summary` gains mark counts only),
   `tests/modules/interviews/routes/test_feedback_format_breakdown.py` (new) —
   Verify: `uv run pytest tests/modules/interviews/routes/test_feedback_format_breakdown.py tests/modules/interviews/routes/test_feedback_endpoint.py tests/modules/interviews/routes/test_feedback_typed.py -q` + gates —
   Test: first. Seam (user-confirmed): the feedback endpoint (POST/GET) with the scripted LLM. Slices: a typed
   interview's feedback stores one breakdown per typed answered thread (AC1); marking failure still returns
   `generated` with scores and text (AC5); an untyped interview makes no marking call, and the existing untyped
   tests stay green unchanged, including the exact trace-step and trace-score assertions
   (`test_feedback_endpoint.py`: `test_a_completed_interview_gets_scored_written_and_stored`, the trace tests, and
   `test_a_feedback_row_stored_on_the_old_versions_is_returned_unchanged`) (AC8, EC1); a custom interview likewise
   (EC1); a stored result without the
   new fields reads (AC9, EC2); a write failure then a retry reuses the stored breakdown and marks nothing again
   (AC9, EC13); a retry marks a thread that has none; the story tip is stored for a challenge question (AC10); no
   answer or quote text appears in the log records (AC14).

7. **API shape** — `FeedbackPartOut` (part, label, state, quote, note); `FeedbackQuestionOut` gains optional
   `question_type`, `format_parts`, `lens_tip`; `feedback_out` maps stored data through the copy constants (a missing
   part's `note` is its fixed sentence; present parts carry the quote; not-confirmed has neither a quote nor ❌ text);
   scores and parts are returned independently (a high structure score next to a missing part, EC12). —
   Files: `app/modules/interviews/schemas/interviews_schema.py`,
   `app/modules/interviews/controllers/interviews_feedback_controller.py`,
   `tests/modules/interviews/controllers/test_feedback_out.py` (new) —
   Verify: `uv run pytest tests/modules/interviews/controllers tests/modules/interviews/routes/test_feedback_format_breakdown.py -q` + gates — Test: first. Seam (user-confirmed):
   the feedback endpoint response and `feedback_out`. Slices: typed question → type, parts in the type's order with
   labels, states, quote and note; untyped → the three fields null/absent (AC14); a stored not-confirmed part → state
   only; score 5 beside a missing part → both returned (EC12); the new fields never carry the part keys' raw names as
   labels.

8. **Eval cases and runner** — a second case file `format_parts_thread_eval_cases.json`: at least 2 multi-answer
   thread cases per type (main answer plus follow-up answers, one with a part supplied only in the follow-up) and more
   hypothetical cases; `FormatPartsCase` gains optional `follow_ups`; the loader keeps AF0's 6-per-type rule for the
   AF0 file only; `--cases af0|af3|all` (default all) chooses the sets so AF0's own numbers can be re-run; the runner
   joins and checks as the app does. Claude writes the cases and labels; the maintainer reviews them before any run. —
   Files: `app/modules/interviews/data/format_parts_thread_eval_cases.json` (new),
   `app/modules/interviews/tooling/evals/interviews_format_parts_evals.py`,
   `app/modules/interviews/tooling/evals/interviews_evals.py` (flag),
   `tests/modules/interviews/tooling/evals/test_af3_evals.py` (new, like the existing `test_af2_evals.py`) —
   Verify: `uv run pytest tests/modules/interviews/tooling/evals -q` + gates — Test: first. Seam: the case loader
   and `run_format_parts_case` with the fake model. Slices: both files load and validate (fresh labels fit their
   types); a thread case reaches the call as joined answers; `--cases af0` equals today's set; the stop-rule function
   is unchanged (AF0's tests pass).
   **Stop here: the maintainer reviews the new labels (AC12 blocker).**

9. **Maintainer runs and the comparison** — the maintainer runs the commands below (not me); Claude then reads
   Langfuse and writes `docs/evals/af3-format-breakdown-vs-baseline.md` (run names, scores per repeat per type, noise
   margin, bars, verdict, the known design `context` over-marking, marking tokens and latency per thread, the added
   time of a whole feedback read from one real 5-question feedback trace), adds the first format-parts row to
   `docs/evals/baselines.md`, and writes `learnings.md`. Commands (all start with
   `uv run python -m app.modules.interviews.tooling.evals.interviews_evals`): `--task format_parts --repeat 3
   --pause-seconds 15 --note "AF3 breakdown"` (all cases); `--task format_parts --cases af0 --repeat 2 --note "AF3
   regression af0"` (AF0's set alone); `--task feedback --repeat 2 --note "AF3 regression"` (original ten). —
   Files: `docs/evals/af3-format-breakdown-vs-baseline.md`, `docs/evals/baselines.md`,
   `docs/features/af3-format-breakdown/learnings.md` —
   Verify: gate commands; the file names every Langfuse run — Test: skip (documentation; the numbers come from the
   maintainer's runs). If a bar fails, stop and report; do not retune the prompt in this slice.

10. **Client schema and types** — `feedbackQuestionSchema` gains optional nullable `question_type`, `format_parts`
    (part, label, state enum, quote, note) and `lens_tip`; types follow. Ships before or with the backend. —
    Files (repo `cuewise-fe`): `src/modules/interviews/schemas/interviews.schema.ts`,
    `src/modules/interviews/types/interviews.types.ts`,
    `tests/modules/interviews/schemas/interviews.schema.test.ts` —
    Verify: `npm test -- tests/modules/interviews/schemas` + client gates — Test: first. Seam (user-confirmed): the
    schema's parse. Slices: a question with all three fields parses; a question without them parses (old feedback);
    an unknown state is rejected.

11. **Client breakdown UI** — a `FeedbackFormatBreakdown` component under each question in
    `FeedbackQuestionAccordion`: type line (`Hypothetical · Approach ✅ · …`), the three states each with text or icon
    label (not colour alone), the quote under ✅, the sentence under ❌, the plain "not confirmed" line, the tip; no
    box when there is nothing to show. —
    Files (`cuewise-fe`): `src/modules/interviews/components/feedback/FeedbackFormatBreakdown.tsx` (new),
    `src/modules/interviews/components/feedback/FeedbackQuestionAccordion.tsx`,
    `tests/modules/interviews/components/feedback/` (new test) —
    Verify: `npm test -- tests/modules/interviews/components/feedback` + client gates — Test: after (UI behaviour,
    checked against the rendered output). Seam (user-confirmed): the question component. Slices: the line and the
    three states render with their labels; a quote only under ✅; a tip renders; a question without a breakdown
    renders as before (EC16).

12. **Close-out** — tick AF3 in the roadmap's Progress with a dated result line; `graphify update .`; refresh the
    tracker data (see the handoff: `python ~/.claude/skills/slice/tracker/build.py`, republish `data.json` only). —
    Files: `docs/interview-answer-formats-roadmap.md`, `graphify-out/` —
    Verify: all gate commands, backend and client — Test: skip (documentation and generated files; gates cover code).

## Affected Files & Patterns
- Backend: `ai/calls/interviews_format_parts.py`, `ai/reply/interviews_format_parts_reply.py`,
  `ai/calls/interviews_feedback_turn.py`, `ai/calls/interviews_feedback.py` (`StoredQuestion`, `StoredResult`),
  `services/interviews_feedback_service.py`, `schemas/interviews_schema.py`,
  `controllers/interviews_feedback_controller.py`, `constants/interviews_formats.py`, new
  `constants/interviews_format_copy.py`, new `utils/interviews_format_utils.py`, the eval runner and cases.
- Patterns to follow: AF0's `mark_format_parts` shape (never raises, at most two attempts, usage logged); the feedback
  generator's `Deadline` and tracer-step pattern; `plan_questions` for the angle (same call as the answer service,
  typed only when the first main question is typed); variant-free prompt routes (no registry change).
- Risks: (1) the `llm` test fake and thread safety: tests run one worker, one generator test uses several with a fake
  keyed on the question text; (2) the stored-JSON models are `extra="forbid"`: new fields must default to none so old
  rows validate; (3) the AF0 signature change touches the eval runner and its tests (one mechanical edit); (4)
  hypothetical sat one label above its bar in AF0, so the new run may fail the bar: the plan then stops and reports
  (no prompt retune here); (5) `interviews_context.py` is untouched (F5).

## Testing Strategy
- Framework & command: `uv run pytest <paths> -q -p no:logging`; client `npm test -- <path>`.
- Gate commands: `uv run pytest -q -p no:logging` (includes `tests/test_layers.py`), `uv run --with ruff ruff check app tests`;
  client (`cuewise-fe`): `npm test`, `npm run lint`, `npx tsc --noEmit`, `npm run build`.
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 5, 6 | first | marks stored once per typed answered thread |
| AC2 | 2 | first | made-up quote → not_confirmed |
| AC3 | 2 | first | |
| AC4 | 2, 5 | first | follow-up supplies the part; joined prompt |
| AC5 | 5, 6 | first | failure isolation; feedback still generated |
| AC6 | 5 | first | no-budget skip |
| AC7 | 5, 6 | first | blank thread |
| AC8 | 5, 6 | first | untyped: no call, byte-identical response |
| AC9 | 6, 7 | first | old rows; retry reuse |
| AC10 | 3, 6 | first | tip rule; stored key |
| AC11 | 2, 5, 9 | first / eval | unit with fake; real model in the eval |
| AC12 | 8, 9 | first / eval | maintainer-run; labels reviewed |
| AC13 | 9 | skip | documentation from runs |
| AC14 | 6, 7 | first | API fields; no text in logs |
| AC15 | 10, 11 | first / after | client tests and client gates |
| AC16 | all | gates | `uv run pytest`, ruff |
| EC1 | 6 | first | |
| EC2 | 6, 7 | first | |
| EC3 | 2 | first | |
| EC4 | 2 | first | |
| EC5 | 5, 6 | first | |
| EC6 | 5 | first | |
| EC7 | 5, 6 | first | |
| EC8 | 2, 5 | first | |
| EC9, EC10 | 3 | first | |
| EC11 | 2, 9 | first / eval | |
| EC12 | 7 | first | both shown as they are |
| EC13 | 6 | first | |
| EC14 | 5 | first | |
| EC15 | 2 | first | see Must verify |
| EC16 | 10, 11 | first / after | |
| EC17 | 2 | first | |

- Settled by the code (EC15): `MAX_ANSWER_LENGTH = 2000` and `MAX_FOLLOW_UPS = 1`, so a joined thread is at most two
  answers, 4,000 characters; the marking call needs no extra cut, and quotes are checked against the answers as sent.
- Must verify, not assume: (b) the real model on joined answers and the
  hypothetical bar (step 9); (c) the end-to-end added time of a whole feedback on a real interview (step 9); (d)
  `FakeProvider` behaviour under several worker threads (step 5's several-workers test).
- Open questions: none (EC12 and EC15 have decided outcomes).
- Known baseline failures: one flaky test seen once,
  `tests/modules/profile/utils/test_profile_read_resume.py::test_a_valid_docx_gives_its_paragraphs_then_its_table`
  (unrelated).

## Blockers & Resolutions
- New eval labels need the maintainer's review -> step 8 stops there; the maintainer runs steps 9's commands.
- Prompt sync after deploy -> not needed: no new prompt version (joined answers fit `format_parts_v1`; if the eval
  shows otherwise, a `format_parts_v2` is a separate decision, with the sync).
- Client before backend -> steps 10 and 11 ship before or with the backend (the old client ignores the new fields, but
  cannot show them).

## Trade-offs & Rationale
- Store states and a tip key, send labels from the backend: copy fixes need no data change, and the client has one
  source of wording.
- Marks stored before the write call: a failed write never repeats the marking (same reason the score is stored first).
- No marking tokens in new DB columns: no migration; the cost is in the trace and the log, which is where AF0 read it.
- Parallel marking in stdlib threads: the service is synchronous, so no async change; bounded by a small worker count.

## Project Rules Applied
- `cuewise-be/CLAUDE.md`: layers (the call and its checks in `ai/`, copy in `constants/`, the controller only maps);
  prompts are data (no prompt text in code; the ❌ sentences are UI copy, not model prompts); privacy (counts only in
  logs and traces); tests mock the LLM; baselines (step 9, maintainer-run); no commit, graphify update (step 12);
  no new dependency; file names prefixed with the feature.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| graphify | the AF3 domain: feedback service, stored result, AF0 call and eval |
| lean-ctx | feedback flow, test fixture routing, plan helper, eval runner, client files |
| grilling | parallel threads; five test seams confirmed |
| security-review | untrusted answers stay fenced and never set a state or tip; no text in logs (covered by AC11, AC14) |
| ui-ux-pro-max | non-colour-only states, plain "not confirmed" (applied in step 11) |

## Ready to Implement
- All spec requirements mapped to steps; every AC and EC mapped, none uncovered
- Every step has a Test tag, exact files and a verify command; gate commands listed
- Approaches Considered filled; checkpoint interval every 3 steps
- Blockers resolved (labels review and eval runs are the maintainer's, steps 8 and 9)
- No deviations from the spec

## Plan Review
Reviewed: 2026-12-16 | Level: low | Plan hash: 0085f6e8 | HEAD: c2a5cdf
Verdict: ready
Checked against code: 46 claims (1 graphify, 28 ctx_search, 17 ctx_read/ctx_shell): 43 ok, 1 failed (fixed), 2 unverified
Findings (all fixed): [should-fix] step 4 patched a constant on a module only step 5 creates; [should-fix] new generator
kwargs needed defaults (3 other construction sites); [should-fix] the mark trace step must not appear for untyped
interviews (existing exact trace tests); [should-fix] `log_feedback_summary` lives in `interviews_feedback_turn.py`,
not `interviews_turn_log.py`; [nit] no feedback "golden" exists, named the real untyped tests; [nit] exact AF0 test
files; [nit] EC15 settled by `MAX_FOLLOW_UPS = 1`, `MAX_ANSWER_LENGTH = 2000`; [nit] exact eval commands in step 9.
Left open: unverified: `FakeProvider` under several worker threads (step 5's several-workers test decides), client
test file contents (not opened). The plan is 312 lines, above the 250-300 guideline; kept, since 12 steps carry named
slices.

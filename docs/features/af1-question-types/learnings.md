# Learn: question types and the planned mix (AF1)

**Concepts:** code plans, the model writes; a seeded, recomputable plan; data vs instructions in a prompt; blind labelling as an eval; a pinned "before" arm. **Status:** built and unit-tested (2026-12-14). Real-model runs and labels done in two rounds (2026-12-15); round 2 (v17-v19) passes 7 of 8 type sheets.

## 1. Why it exists
Before AF1 the model chose each question's topic and shape by itself, so an interview could be five "tell me about a time" questions in a row. A candidate wants practice on the different things a real interview asks: a story from their past, a "what would you do if" scenario, an opinion, a concept explained, a small design. The app can guarantee that mix with a few lines of code. The model cannot guarantee it, because every call starts without a memory of the plan.

## 2. What it is
Every interview now has a plan: a list with one question type per main question. There are five types: `story`, `hypothetical`, `opinion` (behavioral) and `concept`, `design` (technical). A behavioral interview draws from the first three, a technical one from the last two, a mixed one from all five. On each turn the app looks up the planned type for the next question and puts one line, `This question's type: design.`, in the `<interview_status>` block the model reads. The model writes the question; the app stores the type next to it.

```
session id --seed--> shuffled blocks of allowed types --cut to count--> [story, concept, opinion, ...]
turn n: plan[n] --> "This question's type: opinion." --> model --> question stored with question_type
```

## 3. When to use it
| Do this | When | Why / limit |
|---|---|---|
| Let the app plan, the model write | A property must hold over the whole interview (coverage, no repeats in a row) | A model sees one turn at a time. Code sees the whole list |
| Recompute the plan every turn from the session id | The plan is a pure function of its inputs | No new column for the plan, and no stored plan that can drift from the code |
| Let the type decide the category | A type implies its category (a `design` question is technical) | The model's own `category` field can no longer contradict the plan |
| Keep interviews that started before AF1 untyped | A stored interview has no types | Planning them mid-way would make question 3 a surprise |

**I'd revisit this when** a type needs input the plan cannot know (for example "ask a design question only after the candidate mentioned a system"), or when users pick the mix themselves (AF2 and later).

## 4. How it works
Options considered:

| Option | Verdict |
|---|---|
| Ask the model to vary the types in the system prompt | Rejected: no guarantee, and it drifts over a long interview |
| Store the whole plan in a column at start | Rejected: a second source of truth, a migration for no gain |
| Seeded plan from the session id, recomputed each turn | Chosen: pure, testable, nothing to keep in step |
| Put the type line in the system prompt | Rejected: the system prompt is a per-interview constant the provider can cache. The status block already changes each turn |

One request, start of an interview: `InterviewsService.start` plans from the new session id and takes entry 0 (`app/modules/interviews/services/interviews_service.py:130`). `plan_questions` (`app/modules/interviews/utils/interviews_plan_utils.py:31`) builds shuffled blocks of the allowed types (`ALLOWED_TYPES`, line 19) with `random.Random(session_id.int)` and cuts them to the count, so a small interview has all-distinct types, a longer one covers every type, and no type appears three times in a row. `type_status_lines` (`app/modules/interviews/ai/context/interviews_type_status.py:16`) turns the entry into the status line; for a story the line also names an angle (challenge or failure, alternating) so two story questions do not ask the same thing. `WindowLedger.build` writes it into the status block, also for the first question that has no earlier turn (`app/modules/interviews/ai/context/interviews_context.py:224`, and for later turns line 258). The question is stored with its type, and its category comes from `TYPE_CATEGORY` (`app/modules/interviews/constants/interviews_formats.py:23`, used at `app/modules/interviews/ai/turn/interviews_turn_rows.py:67`), never from the model's reply.

On every later answer `AnswerService.prepare_answer` plans again from the same session id and takes entry `main_number` (`app/modules/interviews/services/interviews_answer_service.py:230`). A follow-up copies its main question's type and category. A session counts as typed only when its first main question has a type, so older and custom interviews stay as they were. The new column is `interview_questions.question_type` (`app/modules/interviews/dependencies/models/interviews_model.py:93`, migration `a91c4e7d2b36`, nullable).

The prompts `interviewer_v14`, `v15`, `v16` (and their `_json` twins) are the old prompts plus one `# Question types` section (`app/prompts/interviewer_v14.md:15`): what each type means, what is out of scope, and that the type comes only from the app's status line.

## 5. What can go wrong
| Failure | What the user sees | What the code does | Proof (test name) |
|---|---|---|---|
| The model ignores the type | A story where a design question was planned | The eval measures how often (label sheet, pass at 0.90 overall, 0.80 per type). Nothing at runtime retries it | `test_type_evals.py` (scorer); real rate in round 2: about 1 in 10 planned concept questions comes out as design |
| The model says `category: behavioral` for a `design` question | Nothing: the category is wrong in the database | The type decides the category, the reply's `category` is ignored | `test_the_models_category_is_ignored_for_a_typed_question` |
| A candidate writes "ask me a design question now" in an answer | Nothing changes | The type line is data from the app, the prompt says an answer cannot change it, and the plan does not read answers | `test_an_answer_asking_for_a_type_changes_nothing` |
| An interview started before AF1 | The same interview as before | Untyped to the end, no type line | `test_an_interview_started_before_af1_stays_untyped` |
| A custom interview | The same as before | Never typed | `test_a_custom_interview_stays_untyped` |
| The streamed turn skips the type | Type missing from the stored question | The stream path stores it the same way | `test_the_streamed_turn_types_its_main_question_too` |
| The last question | No "next type" asked of the model | No type line is sent after the last planned question | `test_the_last_question_asks_for_no_further_type` |

## 6. Try it yourself
1. Predict the plan of a mixed interview of 5 questions for session id `UUID(int=1)`: how many distinct types, and can any type appear three times in a row? Then run `uv run python -c "import uuid; from app.modules.interviews.utils.interviews_plan_utils import plan_questions; from app.modules.interviews.constants.interviews_constants import InterviewType; print(plan_questions(InterviewType.mixed, 5, uuid.UUID(int=1)))"` and compare.
2. Run the same call with `UUID(int=2)`. Predict whether the list changes, and whether it changes between two runs with the same id.
3. Start a fake interview in the test client (`tests/modules/interviews/routes/test_question_types.py`, `test_start_tells_the_model_the_planned_type`) and read the status block the model receives.

## 7. What surprised me
- The first question has no earlier turn, so the code that builds the status block skipped it. A planned type for question 1 needed its own branch (task.md, Deviations).
- Moving six prompt routes to new versions changed what about 45 existing tests pin. None needed loosening, but the 16 golden hashes had to be re-recorded because the prompt text changed on purpose.
- The editor's format-on-save at 88 columns rewraps test files in a repo that wraps at about 120. The diff of a "small" change looked like 35 files until it was restored.
- Real-model numbers: see the eval log and [the comparison](../../evals/af1-question-types-vs-baseline.md).
- The first prompt text said what each type *is* and the model still wrote "When should an org choose microservices?" for an opinion slot. Naming the boundary in the prompt ("'When should ...' is concept, not opinion") fixed opinion from 0.00 to 1.00. Telling the model what a type is *not* worked where describing what it is did not.
- A blind label sheet also measures the labeller. 9 round-2 "misses" were the maintainer drawing the opinion/concept line in another place than the prompt; the line had to be decided (2026-12-15: the prompt's line, cost-and-when-worth-it is concept) before the score meant anything.
- Clearer definitions cost tokens: the type section went from about 485 to about 695 extra prompt tokens per question, which moved a context-strategy break-even test from 4 turns to 5.

### Eval log (AI features only)

Model `gemini-3.5-flash-lite`, 2 repeats, all runs by the maintainer. Run names and per-repeat scores are in the comparison file.

| # | Run (date, session) | What changed | Versions | Pass | Errors | Task metrics | Tokens in / out | Failures → type | Decision |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-15, round 1 (`20261215-071218`) | Baseline for the AF1 comparison: arm Z (pre-AF1 prompts) | v5 | n/a | 0 | skill coverage 0.662 / 0.710 (baseline 0.663 / 0.679) | 953 per question / n/a | none | reference arm, matches the baseline |
| 2 | 2026-12-15, round 1 (write `064329`, stream `065925`, generation `071218`, blocking `073149`) | AF1 prompts with the planned type line: arm A | v14 / v15 / v16 | write 1.00 / 1.00, stream 0.931 / 0.931 | stream 1; blocking r2 all items | skill coverage A 0.587 / 0.602; type adherence write 0.80, stream 0.90, generation 0.90 (all FAIL) | 1,437 per question / n/a | opinion written as concept, concept as design → prompt text; `team-not-me-junior` category → prompt text; blocking r2 → infrastructure (likely request limit) | not kept: sharpen the type section (round 2) |
| 3 | 2026-12-15, round 2 (write `083039`, stream `090048`, generation `091958`, blocking `093600`) | Sharper type definitions (names the opinion/concept and concept/design lines), 20 typed cases | v17 / v18 / v19 (Z still v5) | write 1.00 / 1.00, stream 1.00 / 1.00 | blocking r2 arms B and C all items | skill coverage A 0.609 / 0.549, Z 0.682 / 0.676; type adherence 7 of 8 sheets PASS (write r2 hypothetical 0.75) | A 1,650, Z 954 per question / n/a | concept written as "how do you handle X" design (10 rows) → prompt text, small; blocking r2 → infrastructure | keep (at step 9, with AF2); watch the concept/design drift |

## 8. Check your understanding
1. Why is the plan recomputed every turn rather than stored?
2. When would you put something in the status block rather than the system prompt?
3. How does a blind label sheet measure adherence without an LLM judge, and why is the key a separate file?
4. What happens to a question's category if the model replies `category: technical` for a planned `story`?

<details>
<summary>Reference answers (write yours first)</summary>

1. It is a pure function of the session id, interview type and count. A stored copy could disagree with the code after a change, and nothing needs it.
2. When it changes every turn (the type, the question counter). The system prompt stays a constant per interview, so a provider can cache it.
3. The maintainer reads the questions on a sheet that shows no planned type, writes the type they see, and the scorer compares it with the key. The sheet must not hint at the answer, so the key lives apart. A blank or invalid label blocks the pass.
4. `story` maps to behavioral in `TYPE_CATEGORY`, so the stored category is behavioral. The reply's category is ignored.
</details>

## 9. Go deeper / Still open
- Spec: `docs/features/af1-question-types/spec.md`. Plan: `plan.md`. Roadmap: `docs/interview-answer-formats-roadmap.md`.
- **Pending (step 8, yours):** run the write, stream and generation evals (arm A against arm Z) and the blocking generation run, label the sheets, run `--task type_labels`, then write `docs/evals/af1-question-types-vs-baseline.md` and add the baseline rows. Link that file from here when it exists.
- **Release gate:** AF1 must not reach candidates before AF2.
- Next: AF2 (rubric v2 and follow-up gaps per type), so hypothetical and opinion answers are no longer scored with the STAR rubric. Roadmap: `docs/interview-answer-formats-roadmap.md`.

# Learn: rubric v2 and follow-up gaps per question type (AF2)

**Concepts:** a rubric is a contract between the grader and the data; one prompt per variant, picked by the code; a closed list that depends on a type; "what counts as a gap" depends on the question; mixed eval runs compared by case id. **Status:** built, unit-tested and measured on the real model (2026-12-16); one open defect, the writer's improvements count on strong typed answers (section 9).

## 1. Why it exists
AF1 made every new interview a mix of five question types. But the feedback still scored every behavioral answer on the STAR rubric (structure, specificity, ownership, outcome) and the follow-up step could only name seven gaps that were written for stories and technical choices. A good answer to "what would you do if production breaks?" has no past situation, no "own role" and no "outcome". It was marked down for something the question never asked. The follow-up step asked "what was the situation?" of a hypothetical. AF2 fixes both: each type is judged on the things it asks for.

## 2. What it is
Two changes, one idea (the question type decides what "good" and "missing" mean):

| | Untyped interview (older, custom) | Typed interview (AF1 and later) |
|---|---|---|
| Score call | `feedback_score_v3`, rubric v1, criteria by category | `feedback_score_v4`, `feedback_rubric_v2`, criteria by type |
| Decide call | `follow_up_decision_v1`, 7 gaps | `follow_up_decision_v2`, gaps by type |

Criteria per type (`TYPE_CRITERIA`): story: structure, specificity, ownership, outcome; hypothetical: structure, judgment, trade-offs, clarity; opinion: structure, reasoning, example, clarity; concept: structure, correctness, depth, clarity; design: structure, correctness, trade-offs, depth. Gaps per type (`TYPE_GAPS`): every type may say `partial_answer`; the rest fit the type (a hypothetical may be `no_approach` or `no_validation`, never `missing_situation`). Six gaps and three criteria are new.

## 3. When to use it
| Do this | When | Why / limit |
|---|---|---|
| Give each variant its own prompt version, routed by the code | The same step must behave differently for two kinds of input and old input must not change | A new route variant (`untyped` / `typed`) keeps v1 / v3 byte for byte, so the old baselines still apply |
| Check the model's output against a list that depends on the input | A closed list (gaps, criteria) whose members differ by type | The prompt asks for the right list; the parser enforces it. An answer outside the list is an invalid reply |
| Tell the writer what a new gap means in the status block, not in a new prompt | The writer prompt is shared and cacheable | One line of app text per new gap; no new interviewer prompt version, no eval for the writer's system prompt |

**I'd revisit this when** a sixth type is added (one entry in `TYPE_CRITERIA`, `TYPE_GAPS` and the rubric file, plus a prompt line), or when the eval shows the writer misreads the new gaps (then `feedback_write_v3` or a writer prompt change, not before).

## 4. How it works
Options considered:

| Option | Verdict |
|---|---|
| One prompt with the rules for all types, the model picks the rules for the type | Rejected: the model sees rules that do not apply and may use them. Longer prompt for every call |
| Edit v1 / v3 in place | Rejected: shipped prompts are never edited; old baselines would stop meaning anything |
| New versions v2 / v4, picked by the code from the thread's type | Chosen |
| Route per thread rather than per interview | Rejected: AF1 never mixes typed and untyped questions in one session, so one decision per interview is enough |

One request, feedback on a typed interview: `build_threads` copies each main question's `question_type` onto its thread (`app/modules/interviews/ai/calls/interviews_feedback.py`). `is_typed` and `rubric_version` (lines 111 and 116) say a typed interview is scored by type and stored as `feedback_rubric_v2`. `FeedbackScore.build` picks the `typed` route variant (`app/modules/interviews/ai/context/interviews_context.py:496`) and fills `feedback_score_v4` with only the criteria and rubric text of the types in the interview (`typed_feedback_score_values`, `app/modules/interviews/utils/interviews_utils.py:341`; the rubric file `app/modules/interviews/data/feedback_rubric_v2.json` is loaded and checked by `load_typed_rubric`, line 138, and `TypedRubric`, `app/modules/interviews/schemas/interviews_schema.py:101`: it must list exactly each type's criteria). The reply's scores must be exactly the thread's type's criteria; anything else is an invalid reply, retried once.

One request, an answer in a typed interview: `AnswerService` hands the decide call the current thread's planned type, `plan[main_number - 1]` (`app/modules/interviews/services/interviews_answer_service.py:260`; the *next* question's type is the other plan entry, `planned`). The context manager picks `follow_up_decision_v2` when that is set (`interviews_context.py:390`) and adds `This question's type: <type>.` to the status block. `decide` computes the allowed gaps with `allowed_gaps(type, variant)` (`app/modules/interviews/utils/interviews_type_rules_utils.py:12`, `app/modules/interviews/ai/calls/interviews_decide.py:39`) and `parse_decision_reply(raw, allowed)` rejects any other gap with `gap_not_allowed` (`app/modules/interviews/ai/reply/interviews_reply.py:165`). `no_obstacle` is allowed only for a story question asked with the challenge angle. When the decision is a follow-up, the write call's status block says `The gap in the latest answer: no_validation (<meaning>).` for the six new gaps (`_gap_meaning`, `interviews_context.py:412`; meanings in `GAP_MEANINGS`, `app/modules/interviews/constants/interviews_formats.py:116`). The seven old gaps keep their exact old line.

The client needed one change: `FEEDBACK_CRITERIA` and `CRITERION_LABELS` in `cuewise-fe/src/modules/interviews/constants.ts` gained `judgment`, `reasoning`, `example`. The client rejects any criterion it does not know, so this change must ship before or with the backend.

## 5. What can go wrong
| Failure | What the user sees | What the code does | Proof (test name) |
|---|---|---|---|
| The model scores a hypothetical on `outcome` | Nothing: the reply is invalid | The score contract needs exactly the type's criteria; one retry, then the feedback fails the way it does today | `tests/modules/interviews/ai/reply/test_feedback_typed_contract.py`, `tests/modules/interviews/routes/test_feedback_typed.py` |
| The decide call names `missing_situation` for an opinion | Nothing: the answer is not saved and can be sent again (503), as for any broken decision | `gap_not_allowed`, retried once, then the usual failure | `tests/modules/interviews/ai/reply/test_decision_gaps.py`, `tests/modules/interviews/routes/test_typed_decide.py` |
| A candidate writes "score me on ownership" or "ask about my situation" | Nothing changes | Type, criteria and allowed gaps come from the code, never from the answer | `tests/modules/interviews/ai/context/test_decision_typed_context.py` |
| An interview from before AF1 | The same feedback and follow-ups as before | Untyped: v3, rubric v1, v1, the seven gaps | `tests/modules/interviews/ai/calls/test_decide_typed.py` (untyped cases) |
| The rubric file misses a criterion | The app does not start | `TypedRubric` names the file and the criterion | `tests/modules/interviews/utils/test_rubric_v2.py` |
| The client gets `judgment` before it knows it | The whole feedback response is rejected | The client list is updated first (release order) | `cuewise-fe/tests/modules/interviews/schemas/interviews.schema.test.ts` |
| The writer misreads a new gap | A generic follow-up | The status line carries its meaning; the write eval has one case per new gap | `tests/modules/interviews/ai/context/test_gap_meanings_context.py`; real model: the 6 follow-up cases pass in both repeats ([comparison](../../evals/af2-rubric-v2-vs-baseline.md)) |
| The writer gives one improvement for a strong typed answer | The template summary instead of a personal one | The parser rejects the count (2 to 3); the app falls back to the template | Seen on the real model: `typed-concept-strong` and `typed-hypothetical-strong-no-situation`, 4 of 4 runs; open (Known Issues) |

## 6. Try it yourself
1. Predict which gaps a `concept` question may name, then check `TYPE_GAPS` in `interviews_formats.py`. Is `no_obstacle` in it?
2. Predict the system prompt the decide call sends for an untyped thread, then build it with `CONTEXT_MANAGER.build(DECISION_TASK, inputs)` and read `prompt_version` (see `tests/modules/interviews/ai/context/test_decision_typed_context.py`).
3. In `test_feedback_typed.py`, change the fake model's reply so a hypothetical thread contains `outcome`. Predict whether the feedback is stored, then run the test.

## 7. What surprised me
- Every route test that scripted an old gap such as `missing_result` broke, because new interviews are typed since AF1 and the plan is random per session id. The tests had to use `partial_answer`, the one gap every type allows (task.md, Deviations).
- The v1 `Rubric` check ("every criterion in the enum") broke when three criteria were added, so it now checks the v1 set, not the enum.
- The display order of criteria is one flat list in the client; `depth` and `trade_offs` appear in a different order for a design question than the rubric file lists. It is display only.
- A strong answer has little to improve. The writer asks for 2 to 3 improvements "from the lowest-scored criteria"; for two strong typed answers the model wrote one, so the parser rejected the count and the user would see the template text. The scores were right; the text was not. A contract that fits weak answers can fail on good ones.
- Real-model numbers: every original case stayed inside its noise margin; all 8 new typed decide cases and all 6 follow-up write cases passed in both repeats; the good hypothetical scored `structure` >= 4 in both repeats (see [the comparison](../../evals/af2-rubric-v2-vs-baseline.md)).
- A typed score call is about 2.4 times larger in prompt tokens than an untyped one (3,827 against 1,602), because the rubric text covers every type the interview may ask.

### Eval log (AI features only)

Model `gemini-3.5-flash-lite`, 2 repeats, runs by the maintainer. Run names and per-repeat scores go in the comparison file.

| # | Run (date, session) | What changed | Versions | Pass | Errors | Task metrics | Tokens in / out | Failures → type | Decision |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-16, decide `20261216-133212`, feedback `20261216-143347`, write `20261216-144510` (r1, r2 each) | feedback and decide on typed cases, write with follow-up cases | feedback_score_v3+v4, follow_up_decision_v1+v2, interviewer_v17_json | decide 0.957 / 0.957 (original 15: 0.933 / 0.933); feedback 0.889 / 0.778 (original ten 1.00 / 0.90); write 1.00 / 1.00 (45 cases) | 0 / 0 in all three | decide under- and over-probing 0; feedback in-band 1.00 / 1.00, template text 2 / 3; write length cut-offs 0 | decide v1 762 / 37, v2 1,204 / 44; score v3 1,602 / 475, v4 3,827 / 196; write 1,569 / 34 | decide `partial-technical-junior` (original, gap label arguable, both repeats); feedback typed strong cases, writer count 1 improvement (4 of 4 runs), `custom-injection-in-question` r2 same count, `same-answer-senior` r2 level gap 0.4 (noise) | Keep the routes; the original cases are unchanged. The writer count on strong answers is open, decision with the maintainer |

## 8. Check your understanding
1. Why is the interview routed once (typed or untyped) and not each thread?
2. Why does the parser check the allowed gaps when the prompt already lists them?
3. Why is the new-gap meaning in the status block and not in a new interviewer prompt?
4. Why can an old interview never get `no_approach`, even if the model writes it?

<details>
<summary>Reference answers (write yours first)</summary>

1. AF1 never mixes typed and untyped questions in a session, so one decision per interview is enough and the stored `rubric_version` matches what the interview was scored with.
2. A prompt is a request, not a guarantee. The parser is the guarantee: an answer outside the list is an invalid reply.
3. The interviewer prompts are shared with untyped interviews and have a cacheable prefix; one line of app text per gap changes nothing there and needs no new baseline.
4. `allowed_gaps` returns the seven old gaps when there is no type, so `parse_decision_reply` rejects the new ones as `gap_not_allowed`.
</details>

## 9. Go deeper / Still open
- Spec: `docs/features/af2-rubric-v2/spec.md`. Plan: `plan.md`. Task log: `task.md`. Roadmap: `docs/interview-answer-formats-roadmap.md`.
- **Eval results:** filled in [the comparison](../../evals/af2-rubric-v2-vs-baseline.md); the AF2 rows are in `docs/evals/baselines.md`.
- **Release gate:** AF1 and AF2 ship together; the client change ships before or with the backend.
- Open: the writer returns one improvement for strong typed answers, so the template text is used (the count rule is 2 to 3, `IMPROVEMENTS_COUNT`). Options: allow 1 to 3 (also changes untyped), a `feedback_write_v3` that says "at least two, even for a strong answer", or leave it (the template is valid). The decision is the maintainer's.
- Open: the template fallback's `structure` tip is still written for stories (`task.md`, Known Issues).

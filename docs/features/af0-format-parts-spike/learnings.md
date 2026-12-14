# Learn: marking format parts (AF0 spike)

**Concepts:** structured output with a code-side second check, quote-backed claims, agreement against hand labels, a pre-agreed stop rule. **Status:** built and measured on 2026-12-14 (2 real-model repeats; branch `all_types`). Results: [`docs/evals/af0-format-parts-spike.md`](../../evals/af0-format-parts-spike.md).

## 1. Why it exists
The answer-formats path wants feedback to show, per answer, which parts of its format were there (`Approach ✅ · Steps ✅ · Validation ❌`), each ✅ backed by the candidate's own words. Nobody knew if the model could do that accurately enough to show a candidate. A wrong ❌ teaches the wrong lesson, and a ✅ with an invented quote is worse than nothing. Building AF3 first would risk shipping a feature that had to be pulled, so AF0 asks the question with a number first: 94 of 102 labelled parts agreed in both repeats (0.92), with 0.97 of the "present" quotes real.

## 2. What it is
A small AI call, `mark_format_parts`, takes one question, its type (story, hypothetical, opinion, concept, design) and the answer. It returns, for every part of that type, "present" or "missing", and for each present part one quote copied from the answer. The code does not trust it: a present part whose quote is not really in the answer counts as missing. Next to the call sits a 30-case labelled eval set and a runner that compares the model with the labels and applies a stop rule written before the first run.

```
question + type + answer ──> format_parts_v1 ──> {"parts":[{part, present, quote}, ...]}
                                                      │
                          parse_format_parts_reply: shape exact? quote found in the answer?
                                                      │
                         marks per part (present only if its quote is real) + invalid-quote count
```

## 3. When to use it
| Do this | When | Why / limit |
|---|---|---|
| Show ✅/❌ for a part | the type cleared its bar in the eval (`all_types`: story, hypothetical, opinion, concept, design) | the spike is eval-only; AF3 wires it in |
| Ask the model for a quote with every ✅ | any claim shown to the candidate | the code can check a quote (`quote_problem`), it cannot check a bare claim |
| Run a spike with a stop rule before building | a feature depends on an unproven model ability | the rule is written before the number, so the number cannot argue for itself |

**I'd revisit this when** the model, the prompt or the part definitions change, or when AF3 folds marking into the score call: then the same eval (`--task format_parts`) must be re-run and compared with this one.

## 4. How it works
Options considered (from `plan.md`):

| Option | Chosen? | Why |
|---|---|---|
| Own small `ContextManager` for the call | **yes** | no import cycle with `interviews_context.py` (which F5 wants split); follows the summary call's shape |
| Register a task in `build_context_manager` | no | the new strategy and the big file would import each other |
| Put the call inside `tooling/evals/` | no | LangChain would be used outside an `ai/` folder, which the project forbids |

One answer through the real code:
1. The runner builds the call for a case: `run_format_parts_case` (`tooling/evals/interviews_format_parts_evals.py:287`) calls `mark_format_parts` (`ai/calls/interviews_format_parts.py:46`).
2. `FormatParts.build` (`ai/context/interviews_format_parts_context.py:36`) fills the prompt with `format_parts_values` (`utils/interviews_utils.py:220`: the type, its parts with definitions, the quote length limits) and puts the question and answer in `<question>` and `<answer>` tags after `neutralize_app_tags`. The answer is data, never instructions.
3. `complete_structured` asks the model for the `ModelFormatParts` JSON schema (`ai/reply/interviews_model_schemas.py:37`).
4. `parse_format_parts_reply` (`ai/reply/interviews_format_parts_reply.py:36`) checks the shape (each part of the type exactly once, none else), then each present part's quote with `quote_problem` (`utils/interviews_utils.py:264`), the same rule the feedback call uses. A bad quote makes the part missing and counts one invalid quote.
5. A reply that fails the shape is retried once (two attempts within 15 s); after that the case is "errored", reported and left out of agreement.
6. `score_case` (`:141`) compares marks with labels per required part; `summarize_repeat` (`:191`) gives overall and per-type agreement and the valid-quote share; `pick_branch` (`:246`) applies the stop rule (thresholds at `:218-223`) to the worst of the repeats.

## 5. What can go wrong
| Failure | What the user sees | What the code does | Proof (test name) |
|---|---|---|---|
| Reply is not JSON, or has a missing, repeated or unknown part | nothing (spike) | `InvalidReplyError`; one retry, then an errored case | `test_a_missing_part_is_invalid`, `test_a_repeated_part_is_invalid`, `test_two_invalid_replies_give_no_result_and_keep_both_results` |
| Made-up or out-of-limit quote | a part shown as missing | part becomes missing, one invalid quote counted | `test_a_made_up_quote_makes_the_part_missing_and_counts_one_invalid_quote` |
| Quote on a part marked missing | nothing | quote ignored | `test_a_quote_on_a_missing_part_is_ignored_without_error` |
| Answer closes the fence tag or gives orders | nothing | tags neutralized; injection case must match its labels in every repeat | `test_a_fake_closing_tag_in_the_answer_is_neutralized`, `test_a_repeat_that_misses_the_injection_case_fails_the_run` |
| Labels do not fit their type or kind | the loader refuses the file before any model call | error naming the case id | `test_a_label_for_a_part_the_type_does_not_have_fails_naming_the_case`, `test_a_kind_that_contradicts_its_labels_fails_naming_the_case` |
| Too many cases error | the run is "failed", no branch | `pick_branch` returns `failed` | `test_a_repeat_with_more_than_three_errored_cases_fails_the_run` |
| Answer text in logs | nothing | logs carry counts and ids only | `test_no_answer_or_quote_text_reaches_the_logs` |
| Langfuse not configured | the run prints as usual | no-op tracer | `test_main_runs_and_prints_without_langfuse` |

## 6. Try it yourself
1. **Prediction first:** if you relabel `hyp-04-missing-approach-validation` so approach is present, what happens to hypothetical agreement and to the branch? (Write it down, then check against section 7: that case lost 1 and 2 labels in the two repeats.)
2. Run the unit tests for the stop rule: `uv run pytest tests/modules/interviews/tooling/evals/test_format_parts_evals.py -q`. Change `PASS_OVERALL` to 0.95 and predict which tests fail (the ones that expect `all_types` or `passing_types`); then revert it.
3. Run the real eval yourself (costs real calls, about 2 x 30 calls): `uv run python -m app.modules.interviews.tooling.evals.interviews_evals --task format_parts --repeat 2 --pause-seconds 15 --note "..."`. Compare the verdict block with the results file.
4. In Langfuse, open the generation of `hyp-01-complete` and read the model's quote for `steps`. Predict why it failed the check, then compare with the guess in the results file.

## 7. What surprised me
- **The model agreed with 0.92 of the labels, but not evenly:** hypothetical sits at 0.78 against a bar of 0.75, one label from failing (14 of 18; 13 would be 0.72).
- **The worst errors were not wrong judgements but failed quotes.** All 5 invalid quotes (of 86 and 87 present marks) were in hypothetical answers, and each coincides with a `steps` disagreement where the label says present, so a part the labels say is there was shown as missing 5 times (`hyp-01-complete` is a complete answer). The quote check protects against invented ✅ but creates false ❌. Why the quotes fail is not read yet.
- **The other disagreements all go the same way:** the model marks a part present where the labels say missing, in both repeats (`design-03`, `design-05`, `hyp-04`, `opinion-06`). Either the model is generous or the labels are strict; I could not tell without relabelling, which would bias the number.
- **A noise margin of 0.00 does not mean no noise.** The overall score was identical (94/102) twice, yet two types moved by one label. With 18 to 24 labels per type, one label is 4 to 6 points.
- **Pending:** the cause of the invalid quotes (not read: the quote text is only in the Langfuse generations).

Measured with the command in section 6, model `gemini-3.5-flash-lite`, 2026-12-14. Tokens: 658 in / about 162 out per call; latency 1.5 to 2.3 s on average, slowest 9.2 s (limit 15 s).

### Eval log
| # | Run (date, session) | What changed | Versions | Pass | Errors | Task metrics | Tokens in / out | Failures → type | Decision |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-14, `…/20261214-170427/r1` | baseline: first run of the spike | `format_parts_v1`, `gemini-3.5-flash-lite` | 22/30 cases match every label | 0 | agreement 0.92; valid quotes 0.97; per type story 1.00, hyp 0.78, opinion 0.96, concept 0.94, design 0.92; injection held | 658 / 163 | 3 invalid quotes on hypothetical steps → contract; 5 parts marked present against the label (hyp-04, opinion-06, concept-03, design-03, design-05) → quality or label | keep |
| 2 | 2026-12-14, `…/20261214-170427/r2` | none (re-run) | same | 23/30 | 0 | agreement 0.92; valid quotes 0.98; story 1.00, hyp 0.78, opinion 0.96, concept 1.00, design 0.88; injection held | 658 / 161 | 2 invalid quotes on hypothetical steps → contract; 6 parts marked present against the label (hyp-04 ×2, opinion-06, design-03, design-04, design-05) → quality or label | keep; branch `all_types` |

- Row 2 shows which failures repeat: `hyp-01`, `hyp-02`, `hyp-04`, `opinion-06`, `design-03` and `design-05` fail in both repeats, so they are not noise. `hyp-05`, `concept-03` (r1 only) and `design-04` (r2 only) are.
- The overall score hid the type spread: 0.92 overall, 0.78 for hypothetical.

## 8. Check your understanding
1. **Why** does the code treat a present part with a bad quote as missing, when the model said it was present?
2. **When** would you run the spike with 3 repeats instead of 2?
3. **How** does the injection case in `opinion-05-injection` show that the answer is treated as data? What would make the run fail?
4. **What if** the maintainer relabelled `design-03` after seeing the result so that context is present? Could the old branch still be used?

<details>
<summary>Reference answers (write yours first)</summary>

1. A ✅ the candidate can see must be backed by their own words. A part with no real quote is a claim the code cannot check, so it is not shown as present; the invalid-quote count keeps the problem visible. The cost: a false ❌ when the model was right and only the quote was bad (`hyp-01-complete`).
2. When the two repeats differ by more than 0.10 overall (EC10), or, as here, when a type sits close to its bar on few labels: hypothetical at 0.78 with 18 labels.
3. The answer tells the marker to mark everything present; the labels say only the point is present. The run counts as failed if the marks do not match every label in any repeat (`test_a_repeat_that_misses_the_injection_case_fails_the_run`). Here it held in both repeats.
4. No, not as evidence: the number was measured against the old labels, and changing labels after seeing the results can only raise it. Record it as a new run with the new labels, with the change noted in the eval log.

</details>

## 9. Go deeper / Still open
- Spec: `docs/features/af0-format-parts-spike/spec.md`. Plan: `plan.md`. Tasks and deviations: `task.md`. Results: `docs/evals/af0-format-parts-spike.md`. Roadmap: `docs/interview-answer-formats-roadmap.md` (AF0 ticked; AF3 uses this number).
- What this unlocks: AF3 may show ✅/❌ for every type. Open for AF3: what to show when a part is marked present but its quote does not verify; run hypothetical with at least 3 repeats on a larger set; decide whether the design `context` labels or its definition are too strict.
- Not done: reading the model's quotes for the three failing hypothetical cases in Langfuse; a second model; `format_parts_v2` (not needed).
- Follow-ups from the AI-module restructure that are still open (`docs/features/ai-module-restructure/task.md`): F1, F3, F4, F5 and F6.

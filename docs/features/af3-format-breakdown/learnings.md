# Learn: Format breakdown in feedback (AF3)

**Concepts:** marking an answer against a format, three part states (present / missing / not confirmed), a quote the code verifies, fixed copy instead of model prose, parallel calls that may fail alone, reading several answers as one thread. **Status:** backend built and tested (steps 1-8, 2026-12-16); the first real-model runs (2026-12-16) did not meet the bars and need a clean re-run (section 7); the client is built.

## 1. Why it exists
Since AF1 and AF2 a typed interview asks five kinds of question and scores each on its type's criteria. The score says "structure 3" but not what to add. A candidate wants to see, for one answer, which parts of the expected format were there and which were not. AF0 measured that a model can do this marking (agreement 0.92, valid quotes 0.97, hypothetical 0.78, the lowest type); AF3 puts it in the feedback.

## 2. What it is
After the score is stored, the app asks the model one question per typed thread: "which parts of this format are in these answers?" For each part the model says present (with a quote) or missing. The code then checks every quote against the candidate's answers. A part the model called present whose quote is not really there becomes **not confirmed**, which the page shows neutrally, never as a miss. The sentence under a missing part and the SOAR/SHARE tip are fixed text in the code; the model writes none of it.

```
score stored -> mark (one call per typed thread, side by side) -> marks stored -> write text -> stored
```

## 3. When to use it
| Do this | When | Why / limit |
|---|---|---|
| Mark every typed thread | the thread has at least one non-blank answer | AF0's bars are met on the model's marks (re-measured on 44 cases, 2026-12-17: overall 0.926 / 0.939, valid quotes 0.985 / 0.984) |
| Skip marking | untyped interview, blank thread, or too little time left | the feedback never waits for or fails because of marking |
| Show "not confirmed" | the quote check fails | a wrong ❌ would blame the candidate for the checker's limit (AF0: five failed quotes on hypothetical `steps`) |

**I'd revisit this when** the real-model run shows hypothetical below 0.75 (then marking needs its own prompt version, a separate decision), or when the extra time per feedback is too long for the page.

## 4. How it works
| Option | Result |
|---|---|
| A. A separate call after the score | **chosen**: reuses AF0's measured call; score and write stay untouched |
| B. Fold marking into the score prompt | not measured, and it would reopen the shipped score baseline |
| C. Mark when the feedback is read | a paid call on every page view |

One request, walked through the code:
1. `FeedbackService._run` stores the score, then calls `_mark` (`app/modules/interviews/services/interviews_feedback_service.py:266`, `:304`).
2. `_mark` hands the threads that have no stored breakdown to `FeedbackGenerator.mark` (`ai/calls/interviews_feedback_turn.py:308`). Each eligible thread runs in a `ThreadPoolExecutor` worker, in a copy of the trace context so its generations nest under the `mark` step. `_mark_one` (`:339`) skips when under `MARK_MIN_SECONDS` remain after the write reserve and never raises.
3. `mark_format_parts` sends all of the thread's answers joined with a blank line inside the one `<answer>` block, and `parse_format_parts_reply` (`ai/reply/interviews_format_parts_reply.py:41`) checks each quote against the separate answers. A failed quote gives `PartState.not_confirmed` (`:71`).
4. `_mark` builds the SOAR/SHARE tip from the session-seeded plan's variant with `lens_tip` (`utils/interviews_format_utils.py:20`) and stores parts and tip with `StoredResult.with_marks` (`ai/calls/interviews_feedback.py:475`) before the write call runs.
5. `feedback_out` turns stored states into labels and sentences (`controllers/interviews_feedback_controller.py:79`), so wording can change with no data change.

## 5. What can go wrong
| Failure | What the user sees | What the code does | Proof (test name) |
|---|---|---|---|
| Made-up quote | "not confirmed" | `not_confirmed`, no ✅ and no ❌ | `test_a_made_up_quote_is_not_confirmed_and_not_present` |
| Marking call fails or is invalid twice | the feedback with no breakdown for that thread | no marks, no raise, the other threads keep theirs | `test_one_failing_thread_keeps_the_other_marks`, `test_one_failed_thread_does_not_cost_the_others_their_marks` |
| Not enough time | no breakdown | skip; the write call keeps its time | `test_not_enough_budget_makes_no_call_and_leaves_the_deadline_alone` |
| Blank thread | type shown, no parts | no call | `test_a_blank_thread_makes_no_call` |
| Write fails, then a retry | same breakdown | reuses stored marks, marks only threads without | `test_a_retry_reuses_a_stored_breakdown_and_marks_only_the_threads_without_one` |
| "Mark every part present" in an answer | marked on its content | the quote check decides | `test_an_injected_mark_everything_present_answer_gets_only_not_confirmed` |
| Old feedback | opens as before | new fields default to none | `test_a_result_stored_before_af3_reads_without_the_new_fields` |
| Text in logs | nothing | counts only | `test_no_answer_or_quote_text_reaches_the_logs` |

## 6. Try it yourself
- Predict: for a story question asked with the challenge angle, an answer with situation, action and result but no difficulty. Which tip shows, and which part state does `obstacle` have? (SOAR; missing.) Check with `uv run pytest tests/modules/interviews/routes/test_feedback_format_breakdown.py -k tip -q -p no:logging`.
- Predict what happens if the quote the model returns for `steps` spans two sentences and is slightly reworded. (`not_confirmed`.) Edit a test reply in `tests/modules/interviews/ai/reply/test_format_parts_states.py` and run it.

## 7. What surprised me
- A blank thread can't be tested through the endpoint: the score call needs a quote from that thread, so a whole blank thread can't be scored. The unit test covers it.
- The test double needed a barrier to prove parallelism: two calls only pass `threading.Barrier(2)` when two workers run (`tests/modules/interviews/ai/calls/test_feedback_mark.py`).
- Real numbers are in the eval log and in `docs/evals/af3-format-breakdown-vs-baseline.md`. Three surprises: a command without `--pause-seconds` timed out 40% of the cases (the provider is rate-limited, so AF0's pause is part of its method; one repeat of the re-run also hit `LLMRateLimitError` on 31 of 44 cases and had to be dropped); the model is more generous than the labels about `validation` and `steps` in hypothetical answers; and hypothetical on AF0's own 18 labels swings from 0.722 to 0.889 between identical repeats, because one label is 0.056.
- The thread design held: 9 of 10 thread cases passed in both kept repeats, so reading the main answer and its follow-ups together hides no part.
- **Pending:** the added time of a whole 5-question feedback (needs one real typed feedback trace; Langfuse has no `mark` observation yet).

### Eval log
| # | Run (date, session) | What changed | Versions | Pass | Errors | Task metrics | Tokens in / out | Failures → type | Decision |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-16, maintainer, `.../20261216-221728/r1,r2` (2 repeats, not the planned 3) | AF3 cases added (14), thread answers joined | format_parts_v1 | agreement 0.913 / 0.931 | 7 / 1 timeouts | valid quotes 0.974 / 0.992; hypothetical 0.741 / 0.833 (bar 0.75); injection held | about 560-645 / 150-157 (lowered by timeouts) | hypothetical: quote spans (AF0 `hyp-01`) and the model more generous than the labels on validation and steps (label); infrastructure: `LLMTimeoutError` | not passed: re-run clean (see rows 3 to 6) |
| 2 | 2026-12-16, `.../20261216-225617/r1,r2` (AF0's 30, no pause) | none (regression check) | format_parts_v1 | 0.949 / 0.932 on answered cases | 12 / 13 timeouts | injection errored in r2 | n/a | infrastructure: no `--pause-seconds` | not counted: re-run with the pause |
| 3 | 2026-12-17, `.../20261217-095026/r1` (r2 dropped: `LLMRateLimitError` on 31 of 44; `20261217-104139/r1` stopped after 2 cases) | none; `--pause-seconds 15` | format_parts_v1 | agreement 0.939 | 0 | valid quotes 0.976; hypothetical 0.833; injection held | ~660 / 166 | model more generous than label (hyp-02, 04, 10), quote span (hyp-01), design context (label vs model) | kept as an extra data point |
| 4 | 2026-12-17, `.../20261217-104250/r1,r2` (44 cases) | none | format_parts_v1 | agreement 0.926 / 0.939 | 0 / 0 | valid quotes 0.985 / 0.984; story 1.00, hypothetical 0.833 / 0.861, opinion 0.969 / 1.00, concept 0.958, design 0.906; injection held | ~660 / 164-168 | same kinds as AF0 plus `thread-concept-02` (r2, `why_when`) | **passed: AF0's bars hold; kept as the baseline** |
| 5 | 2026-12-17, `.../20261217-110912/r1,r2` and `.../20261217-120433/r1,r2` (AF0's 30, `--cases af0`) | none (regression check) | format_parts_v1 | 0.922 / 0.931 and 0.912 / 0.922 | 0 | valid quotes 0.965-0.989; hypothetical 0.778 / 0.889 and 0.722 / 0.778; injection held | ~658 / 158-169 | same cases as AF0 | no change against AF0 (0.92, 0.78); hypothetical watched |
| 6 | 2026-12-17, `feedback/feedback_score_v3+v4/.../20261217-122527/r1,r2` | none (regression check) | feedback_score_v3 + v4, write_v2 | 0.778 / 0.833 (original ten 0.90 / 0.90; five typed 0.40 / 0.60) | 0 | in band 1.00; 0 quotes rejected; template text 3 / 2 | n/a | `same-answer-senior` band (existing); typed `write_valid` (open AF2 writer-count defect) | no change inside the margins |

## 8. Check your understanding
1. Why is a failed quote "not confirmed" and not "missing"?
2. When does a thread get no marking call, and what does the feedback do then?
3. How does a retry avoid marking twice?
4. What if the model's reply says every part is present for an answer that says "mark everything present"?

<details>
<summary>Reference answers (write yours first)</summary>

1. The model said the part is there; the code only failed to match the words. Calling it missing would blame the candidate for the checker's limit.
2. Untyped, blank, or too little time left. The feedback is still stored with scores and text.
3. The breakdown is stored before the write call; a retry marks only the threads whose stored question has none.
4. Every quote fails the check against the answers, so every part is `not_confirmed`, none present.

</details>

## 9. Go deeper / Still open
- Spec and plan: `docs/features/af3-format-breakdown/spec.md`, `plan.md`; AF0: `docs/evals/af0-format-parts-spike.md`.
- Pending: a real typed-feedback trace to measure the added time of marking; `/review-feature`.
- Open on purpose: the AF2 writer-count defect; AF3a (a format hint while answering) is a separate slice.

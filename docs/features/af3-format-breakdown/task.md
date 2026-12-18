# Implementation: AF3 — Format breakdown in feedback

## Status
Steps 1-11 built, tested and measured. Step 9 PASSED on the clean re-run of 2026-12-17: every AF0 bar holds (overall 0.926 / 0.939, valid quotes 0.985 / 0.984, hypothetical 0.833 / 0.861, injection held, 0 errored); comparison in `docs/evals/af3-format-breakdown-vs-baseline.md`, baseline rows in `baselines.md`. Step 12 (roadmap tick, graphify, tracker) and `/review-feature` remain. Open: the added time of a whole typed feedback is not measured from a real trace.
Health Check: all present; review level: low (2026-12-17)
Plan review: ready (hash 0085f6e8 matches the recorded one; HEAD c2a5cdf matches)
Branch: `feat/upgrade-question-format` (current branch, as asked); the client repo `cuewise-fe` is not touched until steps 10 and 11.

## Completed Steps
- [x] 1. Part states and copy
- [x] 2. Reply check with three states, call reads many answers
- [x] 3. The lens tip
- [x] 4. Test double for the marking route
- [x] 5. Marking per thread
- [x] 6. Storage and service flow
- [x] 7. API shape
- [x] 8. Eval cases and runner (built; stop: maintainer reviews labels in `app/modules/interviews/data/format_parts_thread_eval_cases.json`)
- [x] 9. Maintainer runs and the comparison (first attempt 2026-12-16 hit timeouts; clean re-run 2026-12-17 passed; baseline rows written)
- [x] 10. Client schema and types (`cuewise-fe`; types are inferred from the schema, so `interviews.types.ts` is unchanged)
- [x] 11. Client breakdown UI (`FeedbackFormatBreakdown.tsx`, used in `FeedbackQuestionAccordion.tsx`)
- [ ] 12. Close-out

## Current Step
### Step 12: close-out
- Steps 1-11 done and the eval bars hold. Left: roadmap tick, graphify, tracker, then `/review-feature`.
- Skills consulted so far: ponytail, lean-ctx

## Changes Made
- Uncommitted. The maintainer commits by hand.

## Test Results
- Step 1: 5 new tests (`test_format_copy.py`); full suite 3606 passed, 10 skipped (the full suite takes ~110 s, so it runs at checkpoints; steps run their own tests plus ruff).
- Step 2: 9 new tests (`test_format_parts_states.py`, `test_format_parts_answers.py`); AF0 reply, call and eval tests unchanged except the mechanical signature edit (answers as a list, `PartMark` state); all pass.
- Step 3: 8 new tests (`test_format_utils.py`).
- Step 4: `tests/modules/interviews` 2517 passed, 5 skipped; `ruff check app tests` clean.
- Step 5: 10 new tests (`test_feedback_mark.py`), including two threads running at once (a barrier only passes with two workers).
- Step 6: 9 new tests (`test_feedback_format_breakdown.py`); the existing feedback endpoint and typed route tests pass unchanged.
- Step 7: 8 new tests (`test_feedback_out.py`).
- Checkpoint gate after step 7: `uv run pytest -q -p no:logging` 3650 passed, 10 skipped (114 s); `ruff check app tests` clean.
- Step 8: 8 new tests (`test_af3_evals.py`); the AF0 eval tests now pass `--cases af0` (mechanical). Full gate: 3658 passed, 10 skipped, 1 failed = the known flaky `test_profile_read_resume` baseline failure; ruff clean.
- Steps 10-11 (`cuewise-fe`, branch `feat/question-format-ui`): 4 schema tests and 8 component tests; `npm test` 1148 passed, `npm run lint` clean, `npx tsc --noEmit` clean, `npm run build` ok (a Next.js security-advisory warning is printed by the build, unrelated).

## Tests Pending
- Real typed 5-question feedback trace in Langfuse (observation `mark`) for the added time of a whole feedback; not measurable by the evals.
- Step 12: roadmap Progress tick (needs the step 9 result line) and the tracker refresh.

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|

## Open Questions
- none

## Baseline Failures
- `tests/modules/profile/utils/test_profile_read_resume.py::test_a_valid_docx_gives_its_paragraphs_then_its_table` (flaky, unrelated)

## Known Issues
- Step 9 (2026-12-17): the bars pass, but hypothetical is the fragile type: 0.722 to 0.889 across all kept repeats (AF0's own 6 hypothetical cases gave 0.722 in one repeat, one label under the bar; the 44-case set stays at 0.833 or higher). Watch it on every later change to `format_parts_v1` or the model.
- The 2026-12-16 attempt is not counted (timeouts, no `--pause-seconds`); `20261217-095026/r2` hit `LLMRateLimitError` on 31 of 44 cases and `20261217-104139/r1` stopped after 2 cases; neither is used.
- `lens_tip` takes a `Mapping[FormatPart, PartState]` (not `PartMark`s) so `utils/` does not import `ai/reply`; the plan said "marks". Same behaviour, same seam name.
- Step 2 tests live in two new files (`test_format_parts_states.py`, `test_format_parts_answers.py`) instead of the plan's existing files, which are CRLF; the existing three files got only the mechanical edit.
- The trace step for marking is named `mark` (like `score` and `write`), not `feedback-mark` as the plan wrote.
- The API's `lens_tip` is the tip's text (a string), not a key; `question_type` is the type's value.
- The step 6 plan listed a blank-thread end-to-end case; a fully blank thread cannot get a valid score quote, so that case lives in step 5's unit test (no call for a blank thread).
- The AF2 writer-count defect stays open on purpose (AF3 does not touch the write path).

## Deviations from Plan
- none

## Debug Log
One entry per `/debug` invocation (written by debug).

## Review
Written by `/review-feature`.

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| all | ponytail | smallest code that passes each step |
| all | caveman | chat style |

## Links
- Spec: docs/features/af3-format-breakdown/spec.md
- Plan: docs/features/af3-format-breakdown/plan.md

---

## Validation Checklist (before PR)
- [ ] All plan.md steps complete
- [ ] Full test suite + build green (not just per-step tests)
- [ ] Gate commands green on every step (or `gate: none found` recorded)
- [ ] Every `/debug` invocation logged in Debug Log; no step left `blocked`
- [ ] Every spec.md acceptance criterion met by actual code and covered by a passing spec test (or verification noted)
- [ ] Open Questions resolved or explicitly surfaced to the user
- [ ] No skipped, deleted, or loosened tests; baseline failures listed separately
- [ ] task.md fully updated
- [ ] learnings.md written; pending measurements marked and matching Tests Pending
- [ ] Commits documented
- [ ] No open blockers
- [ ] Code follows project rules
- [ ] No unresolved plan deviations

## Review
Level: low. Diff reviewed: the AF3 working tree against HEAD (17 modified and 13 new files in `cuewise-be`, 6 files in `cuewise-fe`); the earlier AF1 and AF2 commits on the branch are other slices and are not part of this diff.

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | nit | code-review | `app/modules/interviews/controllers/interviews_feedback_controller.py:86` | `_parts_out` reads `PART_LABELS[type, part]` and `MISSING_SENTENCES[type, part]` with plain indexing. A stored part with no copy entry (for example after a later change to the part list) would raise `KeyError` and fail the whole feedback read. Today every pair has an entry (`test_every_part_of_every_type_has_a_label_and_a_missing_sentence`), so it cannot happen with the current code. Fixed 2026-12-17: `_parts_out` leaves out a part with no copy entry and reads the sentence with `.get`; test `test_a_stored_part_the_type_has_no_copy_for_is_left_out_not_a_failed_read`. `tests/modules/interviews` 2645 passed, 5 skipped; ruff clean. | fixed |
| R2 | nit | code-review (reported as important, checked and downgraded) | `app/modules/interviews/ai/calls/interviews_feedback.py:488` | The reviewer could not read `with_text` and asked whether it keeps `format_parts` and `lens_tip`. It does: it uses `q.model_copy(update={"note": ...})`, which keeps every other field. `test_every_typed_thread_with_an_answer_is_marked_and_stored_in_the_types_order` goes through the write call and then reads the stored result, so a drop would fail it. Not a defect. | won't fix |
| R3 | nit | traceability | `docs/features/af3-format-breakdown/spec.md` AC12 | AC12 asks for maintainer-reviewed labels. The maintainer ran the evals on the 14 new cases unchanged, but no explicit review of the labels is recorded. Three hypothetical labels were called borderline in the comparison file. Closed 2026-12-17 at the maintainer's request: the three were re-read against their texts and all 14 labels are kept unchanged. `thread-hyp-02` ("look at the numbers first", "be careful not to break anything") has no concrete step or check. `hyp-08` has an approach and a check (compare row counts daily for a week) but no investigation step. `hyp-10` is the weakest: a staged rollout with a way to stop, but no stated way to see that it worked. Relabelling after seeing the model's marks would make the eval agree by construction, so a label change needs its own new run. | fixed |
| R4 | nit | code-review (re-run, reported as important, checked and downgraded) | `app/modules/interviews/controllers/interviews_feedback_controller.py:68` | `LENS_TIP_TEXTS[q.lens_tip]` is an unguarded lookup next to the guarded part lookup. The stored `lens_tip` is a `LensTip` enum validated when the row is read, and `test_both_lens_tips_have_a_text` checks that every member has a text, so an unknown key would fail at the read, before the lookup. Nothing to guard. | won't fix |
| R5 | nit | code-review (re-run) | `app/modules/interviews/controllers/interviews_feedback_controller.py:87` | `p.state is PartState.present` compares by identity. `StoredPart.state` is typed `PartState`, so pydantic always gives the enum member; `test_a_missing_part_carries_its_fixed_sentence_and_others_carry_none` and `test_a_not_confirmed_part_has_neither_quote_nor_sentence` would fail otherwise. Not a defect. | won't fix |
| R6 | nit | code-review (re-run) | `cuewise-fe/src/modules/interviews/schemas/interviews.schema.ts:274` | The client reads `question_type` and `format_parts[].part` with strict `z.enum`, so a type or part added by the backend before the client is updated would fail the whole feedback parse. This is the client's convention for every enum field (`category`, `status`, `mode` and others), and the API and client ship together. Kept as is; if the two ever deploy apart, relax these two fields with `.catch`. | won't fix |

No blocker and no should-fix finding. Re-run (2026-12-17, level low) added the client diff (`cuewise-fe`) and the R1 fix to the reviewed scope: R4 to R6, all nits, none a defect.

### Check results
| Check | Result |
|---|---|
| `uv run --with ruff ruff check app tests` | pass |
| `tests/test_layers.py` | 91 passed |
| Full backend suite | pass: 3660 passed, 10 skipped (2026-12-17, re-run after the R1 fix, which added one test) |
| Client (`cuewise-fe`): lint, `tsc`, `npm test` (1148), `npm run build` | green when the client was finished; no client code changed since; not re-run in this review. The client diff was read by `code-review` in the re-run |
| Type checker, static security scan, dependency audit, migration round-trip | not run: low level (there is no migration in AF3) |
| `security-review` | not run separately: low level runs it only for auth, permissions or secrets; this diff adds no new auth path. Checked by hand: the new code logs only error types and counts (`test_no_answer_or_quote_text_reaches_the_logs`) |
| `llm-security` | not run: low level; checked by hand: the marking call reads answers inside the `<answer>` block, `format_parts_v1` is unchanged, and the injection case is held in every kept eval repeat |
| `simplify` | not run: low level |

### Traceability
All 17 edge cases and 16 acceptance criteria have a passing test or a recorded verification, except the AC12 note in R3. EC12 and EC15 are settled by code and recorded in the plan. AC13 is `docs/evals/af3-format-breakdown-vs-baseline.md`; AC16 is the gate results above.

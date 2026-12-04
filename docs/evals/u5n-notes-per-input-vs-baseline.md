# U5n: notes per input case vs the notes-on baseline

**Change:** `RETRIEVAL_TOP_K_BY_INPUT` goes from 6 notes for every interview to 0 notes with a job description, a
job description + résumé or a résumé only, and 6 with neither (shipped 2026-12-04). No prompt changed: the interview
code picks v5 (no notes, no résumé), v7 (notes) or v8 (résumé) from what the interview has.

**Eval:** `--task generation --arms A,P --repeat 2 --seed 2612`, 19 setups grouped by input case, stream route, model
`gemini-3.5-flash-lite`, run 2026-12-03 (note "U5n fresh sheet"). Blind ranking by the maintainer (not an AI judge).

**Why one run covers the shipped change.** The shipped behaviour was measured case by case:
- **JD, JD + résumé, résumé only:** arm A gets exactly the shipped inputs (no notes; v5, or v8 with the résumé).
- **Neither:** arm P gets exactly the shipped inputs (6 filter-mode notes, v7).

So the baseline is arm P everywhere (notes on, production before U5n), and the change is arm A on the three cases
where notes are now off.

## Langfuse runs

| Arm | Runs |
|-----|------|
| A (no notes) | `generation/interviewer_v5/gemini-3.5-flash-lite/20261203-172124/r1/arm-A`, `.../r2/arm-A` |
| P (notes on, the baseline) | `generation/interviewer_v7/gemini-3.5-flash-lite/20261203-172124/r1/arm-P`, `.../r2/arm-P` |

## Scores per repeat (run-level means over the 19 setups)

| Score | A r1 / r2 | P r1 / r2 | A minus P (mean) | Noise margin (larger repeat spread) |
|-------|-----------|-----------|------------------|-------------------------------------|
| skill coverage | 0.662 / 0.634 | 0.454 / 0.513 | +0.165 | 0.059 here; 0.18–0.28 in earlier generation runs |
| distinct competencies | 3.11 / 3.32 | 3.74 / 3.68 | −0.50 | 0.21 |
| valid share | 0.953 / 0.968 | 0.958 / 0.968 | −0.003 | 0.015 |
| prompt tokens | ~1,069 / ~1,075 | ~1,612 / ~1,610 | about −540 | ~6 |
| retrieval start (ms) | 0 / 0 | ~345 / ~355 | about −350 | ~10 |
| errored items | 2 / 1 | 0 / 1 | | provider errors, not judged |

Skill coverage counts how many of a setup's keywords the questions name, so it favours no notes by design. The
difference (+0.165) is beyond this run's margin, but inside the 0.18–0.28 spread earlier generation runs showed, so on
its own it is no change. The blind ranking decides.

## Blind ranking per group (repeat 1, 17 of 19 setups ranked)

`long-history-backend-senior` and its `+resume` variant left the sheet: arm A hit a provider error on both in repeat 1.

| Input case | Ranked | A first | P first | Topic variety P minus A (A's margin) | Rule verdict | Shipped |
|------------|--------|---------|---------|--------------------------------------|--------------|---------|
| JD | 7 (min 6) | 5 | 2 | n/a | not shown (P needs strictly more firsts) | 0 notes |
| JD + résumé | 2 (min 2) | 1 | 1 | n/a | check passes: the JD decision applies | 0 notes |
| Résumé only | 3 (min 3) | 2 | 1 | −1.33 (1.67) | notes off | 0 notes |
| Neither | 5 (min 3) | 2 | 3 | +0.40 (0.80) | notes stay | 6 notes |

## Verdict

Kept. In each case the shipped setting is the arm the maintainer ranked first more often (or, for JD + résumé, the
one the check allowed), and it removes about 540 prompt tokens per question and about 350 ms of retrieval at the start
of every interview with a job description or a résumé. Valid share is unchanged within its margin. The groups are
small (2–7 ranked setups), so each per-group verdict rests on one ranker and a few setups.

**Not compared:** the notes corpus fingerprint of this run was not recorded (generation runs don't name it); see
`docs/features/u5n-notes-help/learnings.md`, section 7. Details and the decision:
`docs/features/u5n-notes-help/learnings.md`. Baseline rows: the U5n section of `docs/evals/baselines.md`.

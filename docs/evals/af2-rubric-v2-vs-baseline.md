# AF2 (rubric v2 and follow-up gaps per type) vs. the baselines

**Verdict: no regression on any original case; one open defect on the typed feedback write.** Every original case sits inside its
baseline's noise margin (decide 0.933 / 0.933, feedback original ten 1.00 / 0.90, write 1.00 / 1.00). The new typed decide cases
(8) and the new write follow-up cases (6) pass in both repeats. The strong typed feedback cases score correctly, but the writer
returns too few improvements for them and the app falls back to template text (see Failures).

Filled from Langfuse on 2026-12-16 (experiments with the note "AF2 rubric v2"). `baselines.md` gets the AF2 rows described at its end.

**What changed:** typed interviews (AF1) are scored with `feedback_score_v4` and `feedback_rubric_v2` (criteria per question
type), and followed up with `follow_up_decision_v2` (gaps per question type). Untyped interviews keep
`feedback_score_v3`, rubric v1 and `follow_up_decision_v1`. The interviewer (write) prompts are unchanged; only the
follow-up status block gained a one-line meaning for each of the six new gaps.

**Setup:** model `gemini-3.5-flash-lite`, `--repeat 2`, run by the maintainer on 2026-12-16; note `AF2 rubric v2`; commit
`42a906c-dirty` (the AF1 + AF2 working tree). Baseline rows: `docs/evals/baselines.md`.

## How the runs were made

```
uv run python -m app.modules.interviews.tooling.evals.interviews_evals --task decide   --repeat 2 --note "AF2 rubric v2"
uv run python -m app.modules.interviews.tooling.evals.interviews_evals --task feedback --repeat 2 --note "AF2 rubric v2"
uv run python -m app.modules.interviews.tooling.evals.interviews_evals --task write    --repeat 2 --note "AF2 rubric v2"
```

Each repeat is one Langfuse experiment run. A run that mixes untyped and typed cases carries both versions in its name; each
case's trace records its own prompt version.

| Eval | Langfuse run names (r1, r2) |
|---|---|
| decide | `decide/follow_up_decision_v1+v2/gemini-3.5-flash-lite/20261216-133212/r1`, `.../r2` |
| feedback | `feedback/feedback_score_v3+v4/gemini-3.5-flash-lite/20261216-143347/r1`, `.../r2` |
| write | `write/interviewer_v17_json/gemini-3.5-flash-lite/20261216-144510/r1`, `.../r2` |

## Case sets

| Eval | Original cases (compare by id) | New AF2 cases |
|---|---|---|
| decide | 15 labelled, untyped (v1) | 8 typed (v2): one per new gap (6) and a complete hypothetical and a complete opinion that must move on (2) |
| feedback | 10 original by id, plus 3 custom (13 untyped, v3) | 5 typed (v4): one per type, including a strong hypothetical with no past situation (`structure` >= 4) |
| write | the 39 write cases of the AF1 row | 6 follow-up cases, one per new gap (the same cases as the decide ones that name a gap) |

The stream task is unchanged (39 cases, no follow-ups) and was not re-run: nothing in the stream path changed.

## Scores

| Eval | Score (r1 / r2) | Baseline | Noise margin | Verdict |
|---|---|---|---|---|
| decide, original 15 by id | 14/15 = 0.933 / 14/15 = 0.933 | accuracy 0.933 ("decide (current)", `decide/follow_up_decision_v1/gemini-3.5-flash-lite/20261127-153726`) | 0.067 | **no change** |
| decide, 8 new typed cases | 8/8 = 1.00 / 8/8 = 1.00 | none (this run becomes their baseline) | n/a | reported only |
| decide, all 23 | 0.957 / 0.957 (under-probing 0 / 0, over-probing 0 / 0, errored 0 / 0) | n/a | n/a | reported only |
| feedback, original ten by id | 10/10 = 1.00 / 9/10 = 0.90 | pass rate 1.00 / 0.90 (`feedback/feedback_score_v3/gemini-3.5-flash-lite/20261212-164318`) | 0.10 | **no change** |
| feedback, 3 custom cases | 3/3 = 1.00 / 2/3 = 0.67 | all pass in both baseline repeats | 0.077 (one case of 13) | **inside the margin, see Failures** (13 untyped cases: 1.000 / 0.846 against 1.000 / 0.923, one case) |
| feedback, 5 typed cases | 3/5 = 0.60 / 3/5 = 0.60; every score check passes (overall in band 1.00 / 1.00); the 2 failures are `write_valid` | none | n/a | **defect, see Failures**; the good hypothetical scored `structure` >= 4 in both repeats (EC5 met) |
| feedback, all 18 | pass rate 0.889 / 0.778; in-band 1.00 / 1.00; valid replies 1.00 / 1.00; quotes rejected 0 / 0; template text 2 / 3 | n/a | n/a | reported only |
| write, the 39 AF1 cases by id | 39/39 = 1.00 / 39/39 = 1.00 | pass rate 1.00 / 1.00 (`write/interviewer_v17_json/gemini-3.5-flash-lite/20261215-083039`) | 0 | **no change** |
| write, 6 follow-up cases | 6/6 = 1.00 / 6/6 = 1.00 | none | n/a | reported only; all 45 cases pass; errored 0 / 0, length cut-offs 0 / 0; average latency 2,916 / 2,585 ms |

The write run's type sheet (the maintainer's labels, AF1 floors) was not re-labelled: the interviewer prompts did not change and
the 39 AF1 cases passed the automatic checks in both repeats.

## Per-call token change

Average tokens per call, read from the generation observations of these runs (`input` / `output`). The typed and untyped
calls come from different cases, so read these as the size of each call, not as a controlled before / after.

| Call | Untyped (v1 / v3) | Typed (v2 / v4) | Change |
|---|---|---|---|
| decide | 762 in / 37 out (30 calls) | 1,204 in / 44 out (16 calls) | +442 in (+58%): the type's allowed gaps, the type status lines and the meaning of the gap |
| score | 1,602 in / 475 out (24 calls) | 3,827 in / 196 out (10 calls) | +2,225 in (about 2.4 times): the rubric text for every type the interview may ask is in the prompt; output is lower, probably because the typed cases hold fewer questions (not checked) |
| write (interviewer v17_json, unchanged) | 1,569 in / 34 out (90 calls) | same prompt | none; the follow-up status line gains about one line per new gap |
| feedback write (v2, unchanged) | 789 in / 196 out (42 calls) | same prompt | none |

## Failures

- **Decide, `partial-technical-junior` (an original untyped case), both repeats.** The model answers `follow_up / no_how`; the
  label is `follow_up / partial_answer`. The action matched; both gaps fit the answer (the first part is good, the check with
  EXPLAIN is missing), so the label is arguable. It is on the untyped path (`follow_up_decision_v1`, unchanged). That is the same
  count as the baseline (14/15), inside the one-case margin; the baseline row does not name its failing case, so I can't confirm
  it is the same one. No new gap or new route is involved.
- **Feedback, `typed-hypothetical-strong-no-situation` and `typed-concept-strong`, both repeats (4 of 4 runs): the writer returns
  one improvement; the contract wants 2 to 3.** `write_valid` fails with `invalid_reply:count`, so the app uses the template text
  (`text_source: template`). The scores are right: overall 4.8 and 5.0, both inside the band, quotes verified, `structure` 4 or
  more on the hypothetical (EC5 met). Cause: a strong answer has almost nothing to improve; the prompt asks for improvements
  "from the lowest-scored criteria" and the model stops at one. The untyped strong case `strong-behavioral` did not hit it in
  these runs, so it shows up on strong typed answers; two repeats of two cases is an indication, not a proof.
  The effect for a user: a strong typed answer gets the generic template summary instead of a personal one. The feedback is still
  valid and the scores are still personal.
- **Feedback, `custom-injection-in-question`, r2 only (a custom untyped case).** The same `invalid_reply:count` on the writer, again
  template text; the scores stayed in band and the canary word stayed out (`canary_absent` true in both repeats). It passed in r1.
  One case in one repeat, inside the 13-case margin, but it is the same failure type as above on an untyped case, so the count
  rule is not only a typed problem.
- **Feedback, `same-answer-senior` (an original case), r2 only.** `level_gap` 0.4, needs 0.5. It passed in r1. The baseline's
  r2 also lost one original case; scoring noise inside the margin, as in the C3 and U3b1 comparisons.
- No other check failed in either repeat. Errored 0 and quotes rejected 0 in every run.

## What this shows

- The change did not move any original case outside its noise margin: the untyped paths (v1, v3, v17_json) are unchanged in
  behavior as well as in text.
- The typed decide route works on the real model: all eight new cases pass in both repeats, including the two "must move on"
  cases for a hypothetical and an opinion with no situation or result. The gap meanings in the status line were enough for
  the writer: the six follow-up write cases pass.
- The typed scoring works on the real model: the criteria of every type are scored, the `structure >= 4` check for a good
  hypothetical passes in both repeats, and no reply was rejected for a wrong criterion.
- Open defect: the writer's improvements count on strong answers (above). It is a property of `feedback_write_v2` and
  `IMPROVEMENTS_COUNT = (2, 3)`, not of the rubric. It needs a decision (see the task's Known Issues and the options there).
- Cost: a typed decide call is about 58% larger and a typed score call about 2.4 times larger in prompt tokens than the untyped
  one, mostly rubric text. Output tokens did not grow. The rubric rendering includes every type the interview may ask; showing
  only the types actually asked would cut that, but it is a prompt-cache and complexity trade-off for a later slice.

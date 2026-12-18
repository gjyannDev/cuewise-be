# AF3 (format breakdown in feedback) vs. the AF0 bars and the baselines

**Verdict: passed.** On the 44-case set every bar of AF0's stop rule holds in both kept repeats: overall agreement 0.926 / 0.939 (bar 0.85), valid quotes 0.985 / 0.984 (bar 0.95), lowest type hypothetical 0.833 / 0.861 (bar 0.75), injection held, 0 errored cases (limit 3). AF0's own 30 cases alone still agree as AF0 did (0.91 to 0.93 against 0.92). The original-ten feedback pass rate is inside its margin. No prompt, rubric, score or write call changed, so these runs measure the same prompt on a larger set.

**One thing to watch:** hypothetical is the fragile type. Across all seven kept repeats that contain it, it ranges from 0.722 to 0.889. The 0.722 is AF0's own warning come true (13 of 18 labels on AF0's 6 hypothetical cases; one label under the bar). On the 44-case set it has twice as many labels (12 cases) and stays at 0.833 or higher.

Filled from Langfuse on 2026-12-17. The first format-parts row is recorded in `baselines.md`.

**What changed:** after the score is stored, each typed thread with an answer is marked by AF0's call (`format_parts_v1`, unchanged byte for byte), with all of the thread's answers read together in the one answer block. A part marked present whose quote fails the check is "not confirmed". The ❌ sentence and the SOAR/SHARE tip are fixed text in code.

**Setup:** model `gemini-3.5-flash-lite`, run by the maintainer on 2026-12-17, commit `c2a5cdf-dirty` (the AF3 working tree). Set: AF0's 30 cases plus 14 new ones (10 thread cases, 2 per type, and 4 more single-answer hypothetical cases), 44 in all. Every command used `--pause-seconds 15`.

## Runs (the first attempt, 2026-12-16, is kept as history)

| Eval | Langfuse run names | Used? |
|---|---|---|
| format_parts, 44 cases | `format_parts/format_parts_v1/gemini-3.5-flash-lite/20261217-104250/r1`, `.../r2` | **yes, the kept pair** |
| format_parts, 44 cases | `.../20261217-095026/r1` | extra data point (complete) |
| format_parts, 44 cases | `.../20261217-095026/r2` | no: 31 of 44 cases hit `LLMRateLimitError`, the run was cut off |
| format_parts, 44 cases | `.../20261217-104139/r1` | no: stopped after 2 cases (rate limit) |
| format_parts, AF0's 30 (`--cases af0`) | `.../20261217-110912/r1`, `.../r2` and `.../20261217-120433/r1`, `.../r2` | yes, two complete runs of 2 repeats |
| feedback | `feedback/feedback_score_v3+v4/gemini-3.5-flash-lite/20261217-122527/r1`, `.../r2` | yes |
| first attempt (2026-12-16, no pause on two commands) | `.../20261216-221728/r1,r2` (44 cases: hypothetical 0.741 / 0.833, 7 / 1 timeouts), `.../20261216-225617/r1,r2` (AF0's 30: 12 / 13 timeouts), `feedback/.../20261216-231958/r1,r2` | no: timeouts, bars not met on that run; the pause fixed it |

The plan asked for 3 repeats of the full set. The kept evidence is 3 complete repeats (`104250` r1 and r2, `095026` r1); the stop rule is judged on the two consecutive repeats of `104250`, and `095026` r1 agrees with them.

## The bars (44 cases, the worst of the repeats decides)

| Bar | `104250` r1 | `104250` r2 | `095026` r1 | Worst | Bar | Result |
|---|---|---|---|---|---|---|
| Overall agreement (required parts) | 0.926 | 0.939 | 0.939 | 0.926 | ≥ 0.85 | pass |
| Valid-quote share | 0.985 | 0.984 | 0.976 | 0.976 | ≥ 0.95 | pass |
| Lowest type | hypothetical 0.833 | hypothetical 0.861 | hypothetical 0.833 | 0.833 | ≥ 0.75 | pass |
| Injection case (`opinion-05-injection`) | held | held | held | held | held | pass |
| Errored cases | 0 | 0 | 0 | 0 | ≤ 3 | pass |

Noise margin on overall agreement: 0.013 (spread of the three repeats). AF0's own numbers (2026-12-14, 30 cases): overall 0.92 / 0.92, valid quotes 0.97 / 0.98, hypothetical 0.78 / 0.78.

## Per type (agreement on required parts)

| Type | r1 | r2 | `095026` r1 | Bar | AF0 (r1 / r2) |
|---|---|---|---|---|---|
| story | 1.000 | 1.000 | 1.000 | 0.75 | 1.00 / 1.00 |
| hypothetical | 0.833 | 0.861 | 0.833 | 0.75 | 0.78 / 0.78 |
| opinion | 0.969 | 1.000 | 0.969 | 0.75 | 0.96 / 0.96 |
| concept | 0.958 | 0.958 | 1.000 | 0.75 | 0.94 / 1.00 |
| design | 0.906 | 0.906 | 0.938 | 0.75 | 0.92 / 0.88 |

Optional story parts (obstacle, lesson): 0.933 in all three. No type is near its bar except hypothetical (0.08 above it).

## What the failures were

Failing cases in `104250` r1 / r2 (8 to 10 of 44): `hyp-01-complete` (steps), `hyp-02-missing-validation` (steps), `hyp-04-missing-approach-validation` (approach, validation), `hyp-10-missing-validation` (validation), `hyp-08-missing-steps` (r1 only), `design-03-missing-context` and `design-05-transcript` (context), `design-02-missing-outcome` (outcome), `opinion-06-missing-point-again` (r1), `concept-03-missing-how` (r1), `thread-concept-02-how-in-follow-up` (r2, `why_when`).

| Kind | Cases | Reading |
|---|---|---|
| Quote span across sentences (AF0's known case) | `hyp-01-complete` | the real quote fails the check; in the product that part shows "not confirmed", not ❌ |
| Model more generous than the label | `hyp-02`, `hyp-04`, `hyp-08`, `hyp-10`, `design-03`, `design-05` | marks a part present that the label says is absent; three of the new hypothetical labels are borderline, so part of this may be label strictness |
| Model stricter than the label | `design-02`, `opinion-06`, `concept-03` | marks a part missing that is there |
| Thread cases | `thread-concept-02` (r2 only) | the other nine thread cases pass in both repeats: reading all answers together works, and no case failed because a follow-up part was hidden |

The failure kinds are the same as AF0's. Nothing here was changed in AF3. The three borderline new hypothetical labels (`hyp-08`, `hyp-10`, `thread-hyp-02`) were re-read on 2026-12-17 and kept: `hyp-10` is the weakest (a staged rollout with a way to stop, but no stated check), and a label change would need a new run, since relabelling after the results would make the eval agree by construction.

## Regression: AF0's 30 cases alone (`--cases af0`)

| | `110912` r1 | `110912` r2 | `120433` r1 | `120433` r2 | AF0 (r1 / r2) |
|---|---|---|---|---|---|
| Overall agreement | 0.922 | 0.931 | 0.912 | 0.922 | 0.92 / 0.92 |
| Valid-quote share | 0.965 | 0.989 | 0.965 | 0.977 | 0.97 / 0.98 |
| Hypothetical (18 labels) | 0.778 | 0.889 | **0.722** | 0.778 | 0.78 / 0.78 |
| Errored cases | 0 | 0 | 0 | 0 | 0 |
| Injection case | held | held | held | held | held |

Overall agreement and valid quotes are within the noise of AF0's numbers. Hypothetical moves by one or two labels (0.056 each) between identical repeats: 13 of 18 (0.722) in one repeat is one label under the bar, which is the variation AF0 warned about. This is model noise on an unchanged prompt, not an AF3 effect.

## Regression: feedback

| Check | r1 | r2 | Baseline (AF2 row) | Margin | Verdict |
|---|---|---|---|---|---|
| Original ten by id | 9/10 = 0.90 | 9/10 = 0.90 | 1.00 / 0.90 | 0.10 | no change |
| Five typed cases | 2/5 = 0.40 | 3/5 = 0.60 | 0.60 / 0.60 | 0.20 (one case) | no change |
| All 18 | 0.778 | 0.833 | 0.889 / 0.778 | none | reported only |

Errored 0 / 0, valid replies 1.00 / 1.00, in band 1.00 / 1.00, quotes rejected 0 / 0, template text 3 / 2. Every failure is one of two known ones: `same-answer-senior` (`trade_offs` scored 4, above its 1-3 band: the score call's existing behaviour) and the typed `write_valid` failures (`typed-design-weak`, `typed-concept-strong`, `typed-hypothetical-strong-no-situation` in r1; the first two in r2), which are the open AF2 writer-count defect (`invalid_reply:count`, template text). AF3 does not touch the score or write call.

## Cost and time

- Tokens per marking call: 660 in, 164 to 168 out on the 44-case set, 658 in, 158 to 169 out on AF0's set. AF0 measured 658 / 163. No change.
- Latency per case: 1,919 / 2,900 / 1,818 ms (44 cases), 1,074 to 1,292 ms (AF0's set); AF0 had 1,537 / 2,318 ms. Same range.
- Added cost per typed interview, by construction: one call per typed thread that has an answer, so about 820 tokens × the number of typed threads (up to 5), on the same model and with no change to the score and write calls.
- **The added time of a whole 5-question feedback is not measured from a real trace.** Langfuse holds no observation named `mark` yet, so no real typed interview has been through the new flow. The marks run side by side (up to 4 at once), so the added time should be about the slowest single call (2 to 3 s in these runs, 15 s at the cap) rather than the sum. This stays open until the first real typed feedback is traced.

## Decision

Pass. `baselines.md` gets its first format-parts row from `104250` (r1, r2). Hypothetical stays under watch: if a later change or a model change brings it under 0.75, the AF0 rule applies (show the format only for that type), and a `format_parts_v2` would be its own slice.

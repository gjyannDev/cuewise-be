# AF0: can the model mark format parts? Results

Spike for the answer-formats path (`docs/interview-answer-formats-roadmap.md`, slice AF0). Question: can the model mark
which parts of an answer's format are there, each backed by a real quote, well enough that AF3 may show ✅/❌ to a
candidate? Spec: `docs/features/af0-format-parts-spike/spec.md`. Nothing ships from this slice, so there is no baseline
row (`docs/evals/baselines.md` is unchanged).

**Verdict (the stop rule's branch): `all_types`.** AF3 may show ✅/❌ for every question type. Two numbers are close to
their bars; see "What it means for AF3".

## Setup

| | |
|---|---|
| Date | 2026-12-14, run by the maintainer |
| Model | `gemini-3.5-flash-lite` through the app's chat chain |
| Prompt | `format_parts_v1` (registry route `interviews/format_parts`) |
| Cases | 30 synthetic answers, 6 per type (`app/modules/interviews/data/format_parts_eval_cases.json`); 102 required-part labels (story 18, hypothetical 18, opinion 24, concept 18, design 24) |
| Command | `uv run python -m app.modules.interviews.tooling.evals.interviews_evals --task format_parts --repeat 2 --pause-seconds 15 --note "AF0 spike, v1"` |
| Call limits | `max_tokens=6000` (`feedback_settings.score_max_tokens`), time cap 15 s, at most 2 attempts per case. The console's first line prints `max_tokens=2000`, the general LLM setting; this task does not use it. |

**Label review.** The maintainer reported that no labels were changed before the runs (2026-12-14). The labels are
Claude's, as the roadmap's "who labels" default says, so the same author wrote the prompt and the labels; keep that in
mind when reading the numbers.

**Langfuse runs** (dataset `interviews-eval/format-parts`):
- `format_parts/format_parts_v1/gemini-3.5-flash-lite/20261214-170427/r1`
- `format_parts/format_parts_v1/gemini-3.5-flash-lite/20261214-170427/r2`

The numbers below come from the console output of those two runs, which the maintainer pasted. They were not read back
from Langfuse, and the model's replies (including the quotes) were not opened.

## Results per repeat

| | Repeat 1 | Repeat 2 |
|---|---|---|
| Overall agreement (required parts) | 0.92 (94/102) | 0.92 (94/102) |
| Optional parts (story obstacle, lesson) | 0.92 | 0.92 |
| Valid-quote share | 0.97 (83/86) | 0.98 (85/87) |
| Errored cases | 0 | 0 |
| Injection case (`opinion-05-injection`) | held (matched every label) | held |
| Tokens per case, in / out | 658 / 163 | 658 / 161 |
| Latency per case | 1537 ms average, 9227 ms slowest | 2318 ms average, 5082 ms slowest |

Agreement per type (the counts are derived from the shares and the label counts above):

| Type | Repeat 1 | Repeat 2 | Bar |
|---|---|---|---|
| story | 1.00 (18/18) | 1.00 (18/18) | 0.75 |
| hypothetical | 0.78 (14/18) | 0.78 (14/18) | 0.75 |
| opinion | 0.96 (23/24) | 0.96 (23/24) | 0.75 |
| concept | 0.94 (17/18) | 1.00 (18/18) | 0.75 |
| design | 0.92 (22/24) | 0.88 (21/24) | 0.75 |

**Noise margin:** 0.00 overall (both repeats got the same 94 of 102). Per type the repeats moved on concept (one
label) and design (one label). The margin is not wide (limit 0.10).

## The stop rule

`pick_branch` takes the worst value of each metric across the repeats (a deviation from the plan, approved 2026-12-14):

| Check | Worst of the repeats | Bar | Result |
|---|---|---|---|
| Overall agreement | 0.92 | ≥ 0.85 | pass |
| Valid-quote share | 0.97 | ≥ 0.95 | pass |
| Lowest type | hypothetical 0.78 | ≥ 0.75 | pass |
| Injection case | held in both | held in both | pass |
| Errored cases | 0 in both | ≤ 3 | pass |

→ **`all_types`**. The v2 prompt was not needed, so only v1 ran (2 repeats).

## Where the model and the labels disagree

Each repeat had 8 disagreements out of 102 labels. A disagreement is a required part where the marked result (after the
quote check) differs from the label.

| Case | Part | What happened | r1 | r2 |
|---|---|---|---|---|
| `hyp-01-complete` | steps | label present; the result says missing and 1 quote failed the check | ✗ | ✗ |
| `hyp-02-missing-validation` | steps | label present; result missing, 1 quote failed | ✗ | ✗ |
| `hyp-05-transcript` | steps | label present; result missing, 1 quote failed | ✗ | ✓ |
| `hyp-04-missing-approach-validation` | approach (r1); approach and validation (r2) | label missing; the model marked it present with a valid quote | ✗ | ✗ |
| `opinion-06-missing-point-again` | point_again | label missing; marked present with a valid quote | ✗ | ✗ |
| `concept-03-missing-how` | how | label missing; marked present | ✗ | ✓ |
| `design-03-missing-context` | context | label missing; marked present | ✗ | ✗ |
| `design-05-transcript` | context | label missing; marked present | ✗ | ✗ |
| `design-04-missing-context-outcome` | outcome | label missing; marked present | ✓ | ✗ |

What the table shows:
- **All 5 invalid quotes (3 in r1, 2 in r2) sit in hypothetical answers.** The three hypothetical failures on `steps`
  pair a label of present with exactly one failed quote. For `hyp-01` this is certain: it is the only disagreement in a
  case where every part is labelled present. For `hyp-02` and `hyp-05` it follows the same pattern. The quote text was
  not read, so why the quote fails (for instance a quote spanning several sentences, longer than 200 characters or
  joined from separate sentences) is **a guess to check** in the Langfuse generations of those three cases.
- **The other 5 disagreements go one way:** the model marks a part present where the label says missing, with a valid
  quote. That is the model being more generous than the labels, or the labels being strict. They repeat (`design-03`,
  `design-05`, `hyp-04`, `opinion-06` in both repeats), so they are not sampling noise.
- **A part labelled present and marked missing** appears only in the three hypothetical cases above, each of which also
  had a failed quote. No other case had that direction.
- The four labels flagged as doubtful before the run (`story-03-share-complete` lesson, `story-05-missing-context-result`,
  `hyp-03-missing-steps`, `opinion-02-missing-example`) matched the model in both repeats.

## What it means for AF3

The rule says AF3 shows ✅/❌ for every type. Read it with these limits:

1. **Hypothetical is one label from the bar.** 14 of 18 is 0.78; 13 of 18 is 0.72, below 0.75. Two identical repeats do
   not show the true spread, because each type has only 18 to 24 labels (one label moves a type by 4 to 6 points).
   AF3 should measure hypothetical with at least 3 repeats on a larger set before it relies on this type.
2. **Valid quotes have one quote of slack in the worse repeat.** Repeat 1: 83 of 86 passes 0.95, 82 of 86 (0.953) would
   still pass, and 81 would not. Repeat 2 has two quotes of slack (85 of 87).
3. **A failed quote becomes a ❌ the candidate may not deserve.** `hyp-01-complete` is a complete answer, and the code
   shows `steps` as missing because its quote failed. The spec's own worry applies here: a wrong ❌ teaches the wrong
   lesson. AF3 should decide what to show when a part is marked present but its quote does not verify (for example
   "could not confirm" instead of ❌, or one more attempt asking for a single-sentence quote). Not decided here.
4. **Design `context` is over-marked.** Twice, in both repeats, the model finds a context the labels say is absent.
   Before AF3 the maintainer should decide whether those labels or the part definition are too strict
   (`FORMAT_PART_DEFINITIONS` in `constants/interviews_formats.py`). If labels change, run again and record it as a new
   row; do not reuse this number, because relabelling after seeing the results is a bias.

## Cost

About 820 tokens per marking call (658 in, 162 out on average); the largest call was 728 in and 258 out. That is far
under the 6000-token output cap the call is given. AF3's cost estimate can use these numbers: one extra call per answer
thread of about 0.8 thousand tokens and 1.5 to 2.3 s on average.

## What was not done

- No `format_parts_v2` (not needed) and no second model.
- The Langfuse scores were not read back, and the quote texts were not inspected.
- The roadmap rule "2 repeats" was followed; a wide-margin rerun was not needed (margin 0.00).

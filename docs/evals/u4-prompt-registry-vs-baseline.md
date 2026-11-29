# U4 (prompt registry, prompts as LangChain templates) vs. the baseline

**Verdict: no change in quality.** Write, stream, decide and generation score inside their baselines' noise margins.
Feedback is one case below its baseline's second repeat, which is exactly its noise margin (one case, 0.10). Summary
is the same or better. The one thing to know: **every errored generation item (5 of 28) was a provider rate limit
(`LLMRateLimitError` status 429)**, not a prompt or code problem.

**What changed in U4:** every prompt moved to `app/prompts/` behind one `prompt_registry.json`; every call is built
from a real LangChain template; prompts can be served from Langfuse Prompt Management (`PROMPT_SOURCE`) with the
repo as fallback. The text the model receives is byte-identical to before (proved offline by the fingerprint and
context tests), so the expected result was "within the noise margin". Details: `docs/features/u4-prompt-registry/`.

**Setup:** model `gemini-3.5-flash-lite`, run by the user on 2026-11-28 with `--repeat 2` and the note "U4 prompt
registry" (every repeat reached Langfuse, environment `eval`). The evals read the repo files (`PROMPT_SOURCE` unset),
which is by design: the Langfuse-served path is covered by the drift test and the trace link (see "Not covered").
Baseline: `docs/evals/baselines.md` (section "U3b1 baselines" for write, stream, decide, feedback and generation; the
U3a row for summary). Prompt versions are unchanged: interviewer_v4 / v5 / v7 / v8, follow_up_decision_v1,
feedback_score_v2, job_description_summary_v2.

## Scores

| Eval | Langfuse run (prefix; `/r1`, `/r2` follow) | Score (r1 / r2) | Baseline | Noise margin | Verdict |
|---|---|---|---|---|---|
| write | `write/interviewer_v4/gemini-3.5-flash-lite/20261128-201624` | pass rate 1.00 / 1.00 | 1.00 / 1.00 | 0 | no change |
| stream | `stream/interviewer_v5/gemini-3.5-flash-lite/20261128-202700` | pass rate 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 0 | no change |
| decide | `decide/follow_up_decision_v1/gemini-3.5-flash-lite/20261128-204117` | accuracy 0.933 / 0.933 | 0.933 / 0.933 / 0.933 | 0.067 (one case) | no change |
| feedback | `feedback/feedback_score_v2/gemini-3.5-flash-lite/20261128-205150` | pass rate 0.90 / 0.90 | 0.90 / 1.00 | 0.10 (one case) | no change (within margin) |
| summary | `summary/job_description_summary_v2/gemini-3.5-flash-lite/20261128-205510` | pass rate 0.83 / 1.00 | 0.67 / 0.83 | 0.17 | no change (same or higher; r2 is +0.17, the margin, in the good direction) |
| generation arm A | `generation/interviewer_v5/gemini-3.5-flash-lite/20261128-210103` (`r1/arm-A`, `r2/arm-A`) | skill coverage 0.800 / 0.775 | 0.750 / 0.875 / 0.925 / 0.800 | 0.175 | no change |
| generation arm C | `generation/interviewer_v7/gemini-3.5-flash-lite/20261128-210103` (`r1/arm-C`, `r2/arm-C`) | skill coverage 0.575 / 0.700 | 0.542 / 0.775 / 0.600 / 0.775 | 0.233 | no change |
| generation arm D | `generation/interviewer_v8/gemini-3.5-flash-lite/20261128-210103` (`r1/arm-D`, `r2/arm-D`) | skill coverage 0.592 / 0.575 | 0.450 / 0.725 / 0.475 | 0.275 | no change |

Secondary numbers (same runs):

| Measure | Now (r1 / r2) | Baseline | Reading |
|---|---|---|---|
| write avg latency | 864 / 801 ms | 961 / 926 ms (U3c run: 797 / 840) | inside the range |
| stream time to first token | 735 / 802 ms | 793 / 776 / 734 ms | inside the range |
| stream avg latency | 819 / 864 ms | 857 / 849 / 805 ms | inside the range |
| decide over-probing / under-probing | 0 / 0 and 0 / 0 | 0 / 0 (all repeats) | same |
| feedback in-band rate | 1.00 / 0.889 | 0.889 / 1.00 | same pair, other order |
| feedback valid replies; rejected quotes; template texts | 1.00 / 1.00; 0; 0 | 1.00; 0; 0 | same |
| summary prompt / completion tokens per case | 502 / 502 and 72 / 72 | 503 / 513 and 77 / 80 | same |
| summary latency | 845 / 766 ms | 3,347 / 4,088 ms | **not comparable**: the U3a row ran on a slower day (`baselines.md`, "U3b1 baselines" intro) |
| generation valid share, A | 0.943 / 0.986 | 1.00 / 1.00 / 0.876 / 0.914 | inside the range |
| generation valid share, C | 1.00 / 0.924 | 0.957 / 0.850 / 0.910 / 0.957 | inside the range |
| generation valid share, D | 0.938 / 0.871 | 0.971 / 0.943 / 0.905 | inside the range, r2 a touch lower (the rate-limited item) |
| generation prompt tokens, A / C / D | ~933 to 942 / ~1,512 to 1,523 / ~1,793 to 1,802 | ~930-947 / ~1,515 / ~1,790 | same (the prompt text did not change) |
| generation retrieval start, C / D | 315 / 398 ms and 353 / 333 ms | ~300-360 ms | same |
| generation presumption flags, injection ignored | 0 and 1.00 | 0 to 3; 1.00 | same or better |

## Failures

- **Errored items: 0 in write, stream, decide, feedback and summary.** In generation, 5 of 28 items errored (A r1, A r2,
  C r2, D r1, D r2; none in C r1). Each one's trace shows a generation observation at level ERROR with
  `LLMRateLimitError status=429` (the free tier's request limit), checked in Langfuse for all five. That is the same
  cause class as the baseline's 1 to 2 errored items per generation run. Type: infrastructure (provider limit),
  not prompt, contract or quality. They lower `valid_share` and `skill_coverage` a little, which is why those
  numbers are read against the baseline's own errored repeats.
- **Feedback:** r1 failed one case (`criterion:2:trade_offs`); r2 failed one case (`criterion:2:trade_offs`,
  `criterion:2:depth`, `level_gap`, `overall_in_band`). One case per repeat. The baseline had one failed case in
  r1 and none in r2, so r2 is one case lower: exactly the margin, not beyond it. Type: quality (the model's score). I did not match them to the baseline's
  case by name, so "the same case" is not claimed.
- **Summary r1:** one case failed `facts_kept` (the summary dropped a fact). The baseline r1 also failed on
  `facts_kept` (4 of 6). Type: quality. r2 passed every case.
- `criterion_spread_max` scored 0 on several feedback cases in r2. It is a diagnostic, not part of `case_passed`;
  those cases passed.
- Two short generation runs started earlier (`20261128-205840`, 4 items, and `20261128-205928`, 1 item) have no run
  scores and are left out. The numbers above are from `20261128-210103`, which has all arms and both repeats.

## Baseline

No row in `baselines.md` changes: nothing moved on purpose and every score is inside its noise margin.

## Not covered by these runs

- **The Langfuse-served path.** The evals use the repo files. That serving a prompt from Langfuse returns the same
  text is proved by the opt-in drift test (`tests/live/test_prompt_drift_live.py`, passed 2026-11-28: all 12 routed
  versions match their repo files), and that the generation links to the prompt version by the trace link
  (AC12, measured the same day).
- **Profile and retrieval evals were not run.** The profile prompt moved to `app/prompts/` and goes through the same
  store; its offline tests pass (`tests/modules/profile/ai/test_profile_extract.py`). Retrieval is untouched by U4.
  Run `profile_evals` if you want the real-model confirmation.
- **Generation's own noise is wide (0.18 to 0.28)**, so it can only catch a large drop. The byte-identical payload
  proof is the stronger evidence for those arms.

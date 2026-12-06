# U5d: topic order per input case vs U5n's shipped prompts

**Change:** two interviewer prompts that state the order of main-question topics (only the topic rules differ from their
parents, which a test pins):
- `interviewer_v11` (from v5), job description only: the job description's must-haves, then its nice-to-haves, then the
  role's core competencies. **Not shipped.**
- `interviewer_v12` (from v8), a résumé with or without a job description: with both, skills both name, then the job
  description's skills the résumé doesn't show, then standout résumé experience; with a résumé only, proven skills, then
  listed-only skills, then core competencies the résumé doesn't show. **Shipped 2026-12-06** for the profile variant
  (`interviewer_v12` streamed, `interviewer_v12_json` for the blocking route).

The neither case is unchanged (v7 with 6 notes) and was not ranked.

**Eval:** `--task generation --arms S,O --repeat 2 --seed 2613 --pause-seconds 10`, note "U5d topic order", 14 setups
grouped by input case (neither left out), stream route, model `gemini-3.5-flash-lite`, run 2026-12-06. Blind ranking by the
maintainer (not an AI judge) of repeat 1. Arm S is what the app sent after U5n (no notes with a job description or a
résumé; v5, or v8 with a résumé), pinned to those versions; arm O is the same with v11 / v12.

## Langfuse runs

| Arm | Runs |
|-----|------|
| S (U5n as shipped, the baseline) | `generation/interviewer_v5/gemini-3.5-flash-lite/20261206-073830/r1/arm-S`, `.../r2/arm-S` |
| O (topic order) | `generation/interviewer_v11/gemini-3.5-flash-lite/20261206-073830/r1/arm-O`, `.../r2/arm-O` |

An earlier start of the run (`.../20261206-073429/r1/arm-S`, 9 of 14 items) was stopped and is not used.

## Scores per repeat (run-level means over the 14 setups)

| Score | S r1 / r2 | O r1 / r2 | O minus S (mean) | Noise margin (S's repeat spread) |
|-------|-----------|-----------|------------------|----------------------------------|
| skill coverage | 0.600 / 0.631 | 0.662 / 0.638 | +0.034 | 0.031; 0.18–0.28 in earlier generation runs |
| distinct competencies | 4.14 / 3.29 | 3.29 / 3.64 | −0.25 | 0.86 |
| valid share | 0.964 / 0.964 | 0.986 / 1.000 | +0.029 | 0 |
| prompt tokens | 1,154 / 1,155 | 1,243 / 1,244 | about +89 | ~1 |
| retrieval start (ms) | 0.65 / 0.69 | 0.64 / 0.80 | none | no retrieval (notes off) |
| errored items | 1 / 1 | 1 / 0 | | provider errors, not judged |

Nothing moved beyond what earlier runs showed as noise. Skill coverage rose by 0.034, just over S's own repeat spread
(0.031) and far inside the 0.18–0.28 spread of earlier runs. Distinct competencies fell by 0.25, well inside S's 0.86
spread. The keyword scores don't separate the arms, so the blind ranking decides, as in U5n.

## Blind ranking per input case (repeat 1, 13 of 14 setups ranked)

`long-history-backend-senior+resume` (JD + résumé) is not on the sheet, so it has no ranking.

| Input case | Ranked | O first | S first | Verdict | Shipped |
|------------|--------|---------|---------|---------|---------|
| JD only (v11) | 8 (min 6) | 3 | 5 | keep v5: O needs strictly more | v5 (no change) |
| JD + résumé (v12) | 2 (min 2) | 1 | 1 | tie | decided jointly with résumé only |
| Résumé only (v12) | 3 (min 3) | 2 | 1 | | decided jointly with JD + résumé |
| JD + résumé and résumé only together | 5 | 3 | 2 | ship v12: O first in strictly more of the pool and not behind in either case | v12 |
| Neither | not ranked | | | unchanged | v7 |

The two résumé cases share one prompt version (v12), so they were decided together by a rule fixed before the ranking
(spec EC4): ship only if O is first in strictly more of the pooled setups and not behind in either case.

## Verdict

- **Job description only: v11 not kept.** The shipped prompt was ranked first in 5 of 8 setups.
- **Résumé cases: v12 kept**, under the rule above. **The evidence is thin:** 3 against 2 over 5 setups from one ranker,
  and one setup ranked the other way would have tied it (a tie keeps v8). It stays because the rule was set before the
  ranking and v12 is not behind in either case. A second sheet with more résumé setups would settle it.
- **Cost:** about +89 prompt tokens per question over the 14 setups (v12's rules and topic order; the v11 runs on JD-only
  setups are part of this mean but did not ship). `PROFILE_TOKEN_ALLOWANCE` went from 1,200 to 1,300 so the largest
  profile still fits the input limit with v12 (the context test measured an increase of 1,210 tokens).
- **Not checked:** the JSON twin `interviewer_v12_json` (blocking route) was not ranked; it carries the same order lines
  as `interviewer_v12` (a test pins this) and only the reply format differs.
- **Older arms:** after this change, arms D, E and P send v12 where they sent v8 (they follow the routes). U0 and U5n
  baseline rows were measured with v8 and stay valid as measured.

Details and the decision: `docs/features/u5d-focus-and-judge/learnings.md`. Baseline rows: the U5d section of
`docs/evals/baselines.md`.

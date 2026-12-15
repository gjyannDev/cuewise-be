# AF1 (question types and the planned mix) vs. the baselines

Round 2 (prompts v17-v19) is at the end of this file; its verdict replaces round 1's. Round 1 stays below as the record.

# Round 1 (prompts v14-v16)

**Verdict: not ready to keep.** Question quality (skill coverage) shows no change. Three things block it:

1. **Type adherence is under the floors** on the write and stream sheets (overall 0.80 / 0.90 against 0.90) and on the
   generation sheet (concept 0.79 against 0.80). Opinion questions are the weakest.
2. **The stream pass rate fell** from 1.00 to 0.931 in both repeats, which is beyond the baseline's noise margin of 0.
3. **The blocking generation run is incomplete.** Repeat 2 errored on every item, and only repeat 1 is usable.

`baselines.md` is **not** changed: no row is replaced until the change is kept on purpose.

**Setup:** model `gemini-3.5-flash-lite`, run by the maintainer on 2026-12-14/15 (UTC dates in Langfuse) with `--repeat 2`
and the note "AF1 types", branch `feat/enhance-some-functionality`, working tree not clean. The case set is now 29
cases (the 19 older ones plus 10 typed ones), against 19 in the write and stream baselines. The generation runs use the
10 setups of the U5a rows. Baseline: `docs/evals/baselines.md`.

## Scores

| Eval | Langfuse run (prefix) | Score (r1 / r2) | Baseline | Noise margin | Verdict |
|---|---|---|---|---|---|
| write | `write/interviewer_v14_json/gemini-3.5-flash-lite/20261215-064329` | pass rate 1.00 / 1.00 | 1.00 / 1.00 (v4, 19 items, `20261127-140210`) | 0 | no change |
| stream | `stream/interviewer_v14/gemini-3.5-flash-lite/20261215-065925` | pass rate 0.931 / 0.931 (27 of 29) | 1.00 / 1.00 / 1.00 (v5, 19 items, `20261127-163159`) | 0 | **lower, to look into** (see Failures) |
| generation arm A (AF1) | `generation/interviewer_v14/.../20261215-071218` (`arm-A`) | skill coverage 0.587 / 0.602 | 0.663 / 0.679 (U5a arm A, v5, 10 setups) | 0.175 (U3b1 row) | no change |
| generation arm Z (before AF1) | `generation/interviewer_v5/.../20261215-071218` (`arm-Z`) | skill coverage 0.662 / 0.710 | 0.663 / 0.679 | 0.175 | no change, matches the baseline: the pinned old prompts still behave as before |
| generation `--blocking` arm A | `generation/interviewer_v14_json/.../20261215-073149` (`arm-A`) | skill coverage 0.589 / (r2 errored) | no baseline for the blocking 10-setup arms | n/a | reported only, 1 repeat |
| generation `--blocking` arm B | `generation/interviewer_v15_json/.../20261215-073149` (`arm-B`) | skill coverage 0.608 / (r2 errored) | no baseline for the blocking 10-setup arms | n/a | reported only, 1 repeat |
| generation `--blocking` arm C | same run, `arm-C` | skill coverage 0.405 / (r2 errored) | no baseline for the blocking 10-setup arms | n/a | reported only, 4 of 10 setups errored in r1 |

A against Z in the same run is the cleanest comparison: A is lower by 0.075 and 0.108, the same direction in both
repeats, but inside the 0.175 margin. Treat it as no change, and watch it.

Secondary numbers (same runs):

| Eval | Measure | Now (r1 / r2) | Baseline | Reading |
|---|---|---|---|---|
| write | errored items, length cut-offs | 0 / 0, 0 / 0 | 0 / 0, 0 / 0 | same |
| write | avg latency | 3,515 / 2,400 ms | 961 / 926 ms | not comparable: latency changes by day (see below); reported only |
| stream | time to first token, latency | 2,235 / 1,767 ms, 2,586 / 1,895 ms | 793 / 776 / 734 ms, 857 / 849 / 805 ms | slower, but the model's speed differs by day: the U0 baseline was 2,591 / 2,698 ms first token. Not tied to AF1 |
| stream | errored items, length cut-offs | 0 / 1, 0 / 0 | 0 / 0 | the one error is an infrastructure failure (see Failures) |
| generation A vs Z | valid share | 1.00 / 0.975 vs 1.00 / 1.00 | 0.94 / 1.00 | same |
| generation A vs Z | distinct competencies | 3.4 / 3.0 vs 3.8 / 3.6 | 2.7 / 4.1 | same range |
| generation A vs Z | prompt tokens per question | A 1,437 / 1,430, Z 953 / 951 | ~942 / 952 | **A sends about 485 more prompt tokens per question than Z (+51%)**: the `# Question types` section plus the status lines |
| generation A vs Z | errored items | 0 / 0 vs 0 / 0 | 1 / 0 | same |

## Failures

- **Stream pass rate 0.931 (2 of 29 cases each repeat).** All are older, untyped cases:
  - `write:team-not-me-junior` fails in both repeats with `valid_reply(category)`: in a behavioral interview the model
    asked an API-debugging question ("An API endpoint is returning 500 errors… how would you go about diagnosing…").
    This is a technical question in a behavioral interview. A typed case never reaches this check with a type line.
    It points at the v14 `# Question types` section reaching an untyped interview (the planned type is absent
    there, so the model has the type list but no assignment). The blocking write (`v14_json`) passed the same case in
    both repeats, so the cause is not settled.
  - `write:vague-behavioral-junior` failed in r1 with `valid_reply(header)` and passed in r2: noise.
  - `write:idk-behavioral-mid` in r2 is an errored item (an infrastructure failure, not a content failure).
- **Blocking generation repeat 2 errored on every item** (A, B, C all 10 of 10; valid share 0.087 / 0.010 / 0.000).
  The error class is not recorded in the scores. A request-limit hit is the likely cause, unconfirmed. Repeat 2 is
  left out. Arm C repeat 1 had 4 errored setups (valid share 0.70), so its 0.405 is not a quality number.
- **The blocking arms have no baseline at 10 setups.** The `--blocking` baselines are 7 setups (arms C v7_json and
  D v8_json). Comparing r1 with the streamed 10-setup rows (A 0.663 / 0.679, B 0.601 / 0.539, C 0.577 / 0.604) is
  indicative only: A is 0.07-0.09 lower, B is the same, and C is not judged.
- **A type sheet was overwritten.** The two generation runs both write `type_sheet.generation-r<n>.md`, so the second
  (`--blocking`) replaced the first. The labelled `generation-r1` holds arms A, B and C of the `--blocking` run
  (115 rows). The A,Z stream run's sheet is gone, so type adherence for the streamed arm A is **not measured**.

## Type adherence (maintainer's labels; no baseline, the floors are the bar: overall 0.90, each type 0.80)

| Sheet | Rows | Overall | Types under 0.80 | Result |
|---|---|---|---|---|
| write r1 / r2 | 10 / 10 | 0.80 / 0.80 | opinion 0.00 / 0.00 | FAIL |
| stream r1 / r2 | 10 / 10 | 0.90 / 0.90 | opinion 0.50 / 0.50 | FAIL |
| generation r1 (`--blocking` A, B, C) | 115 | 0.904 | concept 0.788 (41 of 52) | FAIL |
| generation r2 | 5 | 1.00 | none | not usable (r2 errored, 5 rows) |

- Every write and stream miss is a planned **opinion** question that the maintainer labelled **concept** ("When should
  an organization choose microservices over a monolith…?").
- All 11 generation misses are planned **concept** questions labelled **design** ("How do you handle X in a
  distributed system…").
- Each type has 2 rows per write or stream repeat, so one miss moves a type by 0.50. The generation sheet is 103
  concept or design rows out of 115, so its opinion, story and hypothetical rows (3, 3 and 6) say little.

## What this shows

- Skill coverage, validity and variety are inside the baseline's margins, with arm A leaning lower than arm Z in both
  repeats. AF1 does not break question quality.
- The model does not reliably write the planned type for opinion and concept: it writes a concept question where
  opinion is planned, and a design question where concept is planned. The `# Question types` text of v14, v15 and v16
  needs sharper opinion and concept descriptions (a new prompt version, because shipped prompts are never edited).
- The type section costs about 485 prompt tokens per question.
- One untyped case (`team-not-me-junior`) fails on the stream prompt in both repeats. It needs a look before AF1 is
  kept, because untyped interviews (pre-AF1 and custom) also get the v14 prompt.

## Left to do

- Re-run `--task generation --blocking --repeat 2` on its own (repeat 2 errored). The sheet names are fixed now:
  the stream run writes `type_sheet.generation-stream-r<n>.md` and the blocking run
  `type_sheet.generation-blocking-r<n>.md`, so neither replaces the other. The labelled `type_sheet.generation-r1.md`
  from this round is the blocking run's.
- Re-run the typed arm of `--task generation --arms A,Z`, then label its sheet.
- Re-run `--task stream` after any prompt change, to see whether `team-not-me-junior` clears.

# Round 2 (prompts v17-v19, sharper type definitions)

**Verdict: keep, with two small gaps to watch.** Type adherence now passes on 7 of 8 sheets, the stream pass rate is
back at 1.00, and skill coverage is still inside the baseline's margin. The two gaps:

1. **write r2 fails one floor:** hypothetical is 0.75 (3 of 4 rows), from one miss. Overall is 0.95.
2. **A planned concept question sometimes comes out as a "How do you handle / manage / verify X" design question**
   (8 of 57 concept rows in blocking r1, 1 in each of blocking r2 and generation-stream r2), mostly in the `notes-*`
   cases. The prompt already names this line; the model does not always keep it.

`baselines.md` has the round-2 runs as the new "AF1 baselines" rows (added at step 9, 2026-12-15).
AF1 is not released to candidates before AF2.

**Setup:** model `gemini-3.5-flash-lite`, run by the maintainer on 2026-12-15 with `--repeat 2` and the note
"AF1 types round 2", branch `feat/enhance-some-functionality`, working tree not clean. The case set is 39 cases (the
19 older ones plus 20 typed ones, 4 per type). The generation runs use the 10 setups of the U5a rows.

**Labelling line (maintainer's decision, 2026-12-15):** a question that asks what a practice costs and when it is worth
it ("What does a canary deployment cost you…, and when is that trade-off worth making?"), or how to decide when to use
something ("How do you decide when…?"), is **concept**, as the v17-v19 prompts define it, not opinion. 9 rows were
labelled opinion where the plan said concept; they are scored as concept below. The raw scorer output (with them as
misses) is in the last column.

## Scores

| Eval | Langfuse run (prefix) | Score (r1 / r2) | Baseline | Noise margin | Verdict |
|---|---|---|---|---|---|
| write | `write/interviewer_v17_json/gemini-3.5-flash-lite/20261215-083039` | pass rate 1.00 / 1.00 | 1.00 / 1.00 (v4, 19 items, `20261127-140210`) | 0 | no change |
| stream | `stream/interviewer_v17/gemini-3.5-flash-lite/20261215-090048` | pass rate 1.00 / 1.00 | 1.00 / 1.00 / 1.00 (v5, 19 items, `20261127-163159`) | 0 | no change (round 1's 0.931 is gone, `team-not-me-junior` passes) |
| generation arm A (AF1) | `generation/interviewer_v17/.../20261215-091958` (`arm-A`) | skill coverage 0.609 / 0.549 | 0.663 / 0.679 (U5a arm A, v5, 10 setups) | 0.175 (U3b1 row) | no change |
| generation arm Z (before AF1) | `generation/interviewer_v5/.../20261215-091958` (`arm-Z`) | skill coverage 0.682 / 0.676 | 0.663 / 0.679 | 0.175 | no change, matches the baseline |
| generation `--blocking` arm A | `generation/interviewer_v17_json/.../20261215-093600` (`arm-A`) | skill coverage 0.621 / 0.591 | no baseline for the blocking 10-setup arms | n/a | reported only |
| generation `--blocking` arm B | `generation/interviewer_v18_json/.../20261215-093600` (`arm-B`) | skill coverage 0.625 / (r2 errored) | none | n/a | reported only, 1 repeat |
| generation `--blocking` arm C | same run, `arm-C` | skill coverage 0.558 / (r2 errored) | none | n/a | reported only, 1 repeat, 0 errored in r1 (round 1: 4) |

A against Z in the same run is lower by 0.073 and 0.127: the same direction as round 1 (0.075 / 0.108) and inside the
0.175 margin. No change, still worth watching.

Secondary numbers (same runs):

| Eval | Measure | Now (r1 / r2) | Round 1 | Reading |
|---|---|---|---|---|
| write | errored items, length cut-offs | 0 / 0, 0 / 0 | 0 / 0, 0 / 0 | same |
| stream | errored items, length cut-offs | 0 / 0, 0 / 0 | 0 / 1, 0 / 0 | same |
| write, stream | latency | write 2,792 / 3,424 ms; stream first token 3,751 / 2,997 ms | 3,515 / 2,400; 2,235 / 1,767 ms | reported only: the model's speed differs by day |
| generation A vs Z | valid share | 1.00 / 1.00 vs 1.00 / 0.99 | 1.00 / 0.975 vs 1.00 / 1.00 | same |
| generation A vs Z | distinct competencies | 2.9 / 3.3 vs 3.5 / 3.3 | 3.4 / 3.0 vs 3.8 / 3.6 | same range |
| generation A vs Z | prompt tokens per question | A 1,651 / 1,648, Z 955 / 952 | A 1,437 / 1,430 | **A sends about 695 more prompt tokens than Z (+73%)**; the sharper type section added about 215 over round 1 |
| generation `--blocking` | errored items | A 0 / 0, B 0 / 10, C 0 / 10 | r2: 10 / 10 / 10 | B and C repeat 2 errored on every item again (questions all null); A ran first and finished. A request-limit hit is the likely cause, unconfirmed |

## Type adherence (maintainer's labels, scored with the labelling line above; floors: overall 0.90, each type 0.80)

| Sheet | Rows | Overall | Types under 0.80 | Result | Raw scorer output |
|---|---|---|---|---|---|
| write r1 / r2 | 20 / 20 | 1.00 / 0.95 | none / hypothetical 0.75 | PASS / **FAIL** | 1.00 PASS / 0.90 FAIL (concept 0.75, hypothetical 0.75) |
| stream r1 / r2 | 20 / 20 | 1.00 / 1.00 | none | PASS | same |
| generation-stream r1 / r2 (A, Z) | 42 / 42 | 1.00 / 0.95 | none | PASS | 0.95 / 0.95 PASS |
| generation-blocking r1 (A, B, C) | 125 | 0.93 | none (concept 0.84, 48 of 57) | PASS | 0.88 FAIL (concept 0.74) |
| generation-blocking r2 | 46 | 0.98 | none | PASS | same (r2 is arm A only: B and C errored) |

Round 1 for comparison: write 0.80 / 0.80, stream 0.90 / 0.90 (opinion 0.00 and 0.50), generation 0.90 (concept 0.79).
**Opinion is 1.00 on every round-2 sheet.**

The misses that remain:

- **Planned concept, labelled design (10 rows):** "How do you handle dual-write…", "How do you manage remote state…
  in Terraform", "How do you verify that an order… updates both the API response and the database?". 8 are in blocking
  r1 (arms A, B and C alike), mostly `notes-devops-senior`, `notes-qa-junior` and `long-history-backend-senior`.
- **Planned concept, labelled hypothetical (1 row, blocking r1):** "How do staged rollouts differ… and how do you handle
  a critical crash…": a two-part question whose second half is a situation.
- **Planned hypothetical, labelled design (1 row, write r2, `type-hypothetical-mixed-junior`):** "Imagine you need to
  write a daily script that pulls data from an unreliable API… ". It opens as a situation and asks for a build.
- **Planned design, labelled hypothetical (1 row, generation-stream r2, `near-empty-data-intern`):** "Imagine you are
  building a dashboard… how would you design a caching strategy?". The mirror image of the row above.

The write and stream sheets have 4 rows per type per repeat, so one miss moves a type by 0.25. That is why write r2's
single hypothetical miss fails its floor.

**Decision on AC11 (maintainer, 2026-12-15, `/review-feature` finding R2):** write r2's single hypothetical miss is
accepted as noise, with no re-run. AC11 is therefore met on 7 of 8 sheets and accepted, not met, on the eighth. The
sample is small (4 hypothetical rows in that repeat) and write r1 scores 1.00 on every type.

## What this shows

- The sharper definitions fixed what round 1 found: opinion questions now come out as opinion, and the untyped
  `team-not-me-junior` case passes the stream eval again.
- Question quality holds: skill coverage, validity and variety are inside the margins, with arm A still leaning lower
  than arm Z by about 0.1.
- The cost grew: the type section is now about 695 prompt tokens per question (+73% over the prompt without it).
  This also moved the context-strategies break-even from 4 turns to 5 (see task.md, Deviations).
- "How do you handle X" for a concept slot is the one pattern left. It is small (about 1 in 10 concept rows on the
  blocking prompts, rarer on the streamed one) and does not fail a floor once labelled by the prompt's line.

## Left to do

- Optional: re-run `--task generation --blocking --repeat 2` to get repeat 2 of arms B and C (they errored again).
- Optional: re-run `--task write --repeat 2` to see whether write r2's single hypothetical miss is noise.
- Watch the concept-to-design drift; a round 3 only if it grows, or if AF2's per-type scoring shows it matters.

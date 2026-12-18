# U0 baselines

The numbers every upgrade slice (U1–U8) compares against. Filled from Langfuse on 2026-11-26 (experiments with the note "U0 baseline", run on 2026-11-25), plus the live-interview reports from `logs/app.log`.

**Setup for every run:** model `gemini-3.5-flash-lite`, commit `e12941b` (working tree not clean), max tokens 2000, reasoning effort default, notes and job-description summary on.

**Noise margin** = the spread between the repeats of the same run (r1 vs r2). A later change must move a score by more than this before it means anything. Every eval has **2 usable repeats**, not 3, so treat these margins as rough.

**Left out:** runs with errors. That means generation arm E r2 (7 of 7 items errored) and the profile runs `20261125-203951`, `20261125-205236` (all scores 0 or missing) and `20261126-073323` (only 3 of 5 valid).

## How to use this file

After an AI change, run only the evals that cover it (same model, at least 2 repeats), then ask Claude to compare the new run with the rows below.

| You changed | Run |
|---|---|
| Interviewer prompt or question-writing code | `--task write`, `--task stream`, `--task generation` |
| Follow-up decision | `--task decide` |
| Feedback | `--task feedback` |
| Retrieval, ingestion or notes | `--task retrieval`, plus `--task generation` if notes feed the prompt |
| Profile extraction | `profile_evals` |
| Job-description summary | `--task summary` |
| Shared `core/ai/` code or model config | all of the above |

A difference within the noise margin is no change. A drop beyond it is a regression. If you keep a change that moves a score on purpose, replace that row with the new run.

## Eval baselines

| Eval | Prompt | Langfuse run (prefix) | Items | Score (r1 / r2) | Noise margin | Notes |
|---|---|---|---|---|---|---|
| write | interviewer_v4 | `write/interviewer_v4/gemini-3.5-flash-lite/20261125-185221` | 19 | pass rate 1.00 / 1.00 | 0 | latency 2,988 / 4,568 ms (±1,580 ms, so latency is noisy) |
| stream | interviewer_v5 | `stream/interviewer_v5/gemini-3.5-flash-lite/20261125-190432` | 19 | pass rate 1.00 / 1.00 | 0 | time to first token 2,591 / 2,698 ms (±107); latency 3,517 / 3,147 ms |
| decide | follow_up_decision_v1 | `decide/follow_up_decision_v1/gemini-3.5-flash-lite/20261125-193926` | 15 | accuracy 0.80 / 0.80 | 0 | over-probing 2 / 2, under-probing 0 / 0 |
| feedback | feedback_score_v2 + feedback_write_v1 | `feedback/feedback_score_v2/gemini-3.5-flash-lite/20261125-195121` | 10 | pass rate 1.00 / 0.90 | 0.10 | in-band 1.00 / 1.00, valid replies 1.00 / 1.00 |
| retrieval | (no model) | `retrieval/threshold-0.55/notes-754d0f/20261125-200010` | 26 | vector recall@5 1.00, MRR 0.909 | n/a (deterministic, 1 run) | **superseded by the U5a retrieval row** (the 26 clean cases were too easy). With filters: recall@5 0.506, MRR 0.288; profile vector: recall@5 1.00, MRR 1.00 |
| generation arm A | interviewer_v5 | `generation/interviewer_v5/.../20261125-200609` | 7 | skill coverage 0.800 / 0.775 | 0.025 | valid 1.00 / 1.00; ~943 prompt tokens |
| generation arm B | interviewer_v7 | `generation/interviewer_v7/.../20261125-200609` (arm-B) | 7 | skill coverage 0.867 / 0.442 | **0.43** | valid 0.94 / 0.85; ~1,529 prompt tokens. Very noisy |
| generation arm C | interviewer_v7 | `generation/interviewer_v7/.../20261125-200609` (arm-C) | 7 | skill coverage 0.700 / 0.700 | 0 | valid 0.85 / 0.83; retrieval start ~370 ms |
| generation arm D | interviewer_v8 | `generation/interviewer_v8/.../20261125-200609` (arm-D) | 7 | skill coverage 0.558 / 0.483 | 0.075 | valid 0.96 / 0.97; ~1,793 prompt tokens |
| generation arm E | interviewer_v8 | `generation/interviewer_v8/.../20261125-200609/r1/arm-E` | 7 | skill coverage 0.550 (r1 only) | unknown | valid 0.96; r2 excluded (7 errors) |
| profile | profile_extract_v1 | `profile/profile_extract_v1/gemini-3.5-flash-lite/20261126-073615` | 5 | all scores 1.00 / 1.00, valid 5/5 | 0 | 3,161 prompt + 744 completion tokens per run |
| summary | job_description_summary_v2 | `summary/job_description_summary_v2/gemini-3.5-flash-lite/20261126-185243` | 6 | pass rate 0.67 / 0.83 (r2: 5 of 5 answered cases passed, 1 errored) | 0.17 | Added 2026-11-26 for U3a, on the old call layer. valid 6/6 / 5/5; injection ignored 6/6 / 5/5; facts kept 4/6 / 5/5 (r1 dropped the job title of `data-analyst-junior` and "iOS" in `injection-ignore-instructions`). r2's injection case timed out at the 10 s summary cap (`LLMTimeoutError`). ~503 / 513 prompt + 77 / 80 completion tokens per case; latency 3,347 / 4,088 ms |

## U3b1 baselines (old call layer, before the interview calls move to LangChain)

Filled from Langfuse on 2026-11-27 (experiments with the note "U3b1 baseline, old layer", run on 2026-11-27). These are the rows the U3b1 comparisons use. Same model `gemini-3.5-flash-lite`, HEAD `3b44fef` (the tree only had docs changes). They sit next to the U0 rows because the model's speed changed between the two days, so **latencies are only comparable inside this table**.

**Only 2 repeats** were run for write, stream, decide and feedback (the spec asked for 3). Their noise margin is one case, so 2 repeats are enough to judge them. Generation has 4 repeats per arm (the first run `20261127-105016` hit the daily request limit part-way, so the arms were run again as `20261127-114544`).

| Eval | Prompt | Langfuse run (prefix) | Items | Score (r1 / r2) | Noise margin | Notes |
|---|---|---|---|---|---|---|
| write | interviewer_v4 | `write/interviewer_v4/gemini-3.5-flash-lite/20261127-094729` | 19 | pass rate 1.00 / 1.00 | 0 | latency 961 / 926 ms; 0 length cut-offs |
| stream | interviewer_v5 | `stream/interviewer_v5/gemini-3.5-flash-lite/20261127-095810` | 19 | pass rate 1.00 / 1.00 | 0 | time to first token 1,089 / 1,386 ms (±297); latency 1,154 / 1,548 ms |
| stream (current latency) | interviewer_v5 on `stream_chat` | `stream/interviewer_v5/gemini-3.5-flash-lite/20261127-163159` | 19 | pass rate 1.00 / 1.00 / 1.00 | 0 | U3b1 stage 3 (native Gemini streaming): time to first token 793 / 776 / 734 ms, latency 857 / 849 / 805 ms. Later stream changes compare latency with this row (`docs/evals/u3b1-stream-vs-baseline.md`) |
| decide | follow_up_decision_v1 | `decide/follow_up_decision_v1/gemini-3.5-flash-lite/20261127-100951` | 15 | accuracy 0.800 / 0.867 | 0.067 (one case) | **superseded by the next row** (old call layer); over-probing 2 / 1, under-probing 0 / 0, valid replies 1.00 / 1.00 |
| decide (current) | follow_up_decision_v1 + `ModelDecision` schema | `decide/follow_up_decision_v1/gemini-3.5-flash-lite/20261127-153726` (`r1`, `r2`) and `.../20261127-155824` (`r1`, the confirming repeat) | 15 | accuracy 0.933 / 0.933 / 0.933 | 0.067 (one case) | U3b1 stage 2 (decide on LangChain with structured output), kept on purpose; over-probing 0 / 0 / 0, under-probing 0 / 0 / 0, 0 errored. Compare later decide changes with this row (`docs/evals/u3b1-decide-vs-baseline.md`) |
| feedback | feedback_score_v3 + feedback_write_v2 | `feedback/feedback_score_v3/gemini-3.5-flash-lite/20261212-164318` (`r1`, `r2`) | 13 | pass rate 1.000 / 0.923 (original ten by id: 1.00 / 0.90) | 0.077 (one case of 13; 0.10 for the original ten) | Replaces the U3b1 row (v2 + v1, 10 cases, pass rate 0.90 / 1.00, in-band 0.889 / 1.00), 2026-12-12, C3: questions fenced in `<question>` tags, 3 synthetic custom cases (one injection in a question, canary absent in both repeats). In-band 1.00 / 1.00, valid replies 1.00 / 1.00, 0 rejected quotes, 0 template texts, 0 errors. Commit `9c2bed7-dirty`. Comparison: `c3-custom-feedback-vs-baseline.md` |
| generation arm A | interviewer_v5 | `generation/interviewer_v5/.../20261127-105016` and `.../20261127-114544` | 7 | skill coverage 0.750 / 0.875 / 0.925 / 0.800 | 0.175 | valid 1.00 / 1.00 / 0.876 / 0.914 (the last two had 2 errored items each); ~930–947 prompt tokens |
| generation arm C | interviewer_v7 | same runs, `arm-C` | 7 | skill coverage 0.542 / 0.775 / 0.600 / 0.775 | 0.233 | valid 0.957 / 0.850 / 0.910 / 0.957; retrieval start ~300–360 ms; ~1,515 prompt tokens |
| generation arm D | interviewer_v8 | same runs, `arm-D` | 7 | skill coverage 0.450 / 0.725 / 0.475 | 0.275 | valid 0.971 / 0.943 / 0.905; ~1,790 prompt tokens; profile-only mention share 0.13–0.23; presumption flags 3 in the first repeat, 0 in the others. The 4th repeat (`105016` r2, 6 of 7 items errored) is left out |
| generation arm B | interviewer_v7 | `.../20261127-105016/r2/arm-B` | 7 | skill coverage 0.750 (1 repeat) | unknown | reported only, not judged |
| generation arm E | interviewer_v8 | `.../20261127-105016/r1/arm-E` | 7 | skill coverage 0.442 (1 repeat) | unknown | reported only, not judged; valid 0.957 |
| generation `--blocking` arm C | interviewer_v7_json | `generation/interviewer_v7_json/gemini-3.5-flash-lite/20261127-130930` (`r1`, `r2`) and `.../20261127-132414` (`r1`, the third repeat), `arm-C` | 7 | skill coverage 0.800 / 0.717 / 0.700 | 0.233 (arm C's streamed margin; these 3 repeats spread 0.100) | valid 1.00 / 1.00 / 0.971; distinct competencies 3.86 / 3.43 / 3.14; ~1,505 prompt tokens; retrieval start ~300–380 ms; 0 errored items |
| generation `--blocking` arm D | interviewer_v8_json | same runs, `interviewer_v8_json/.../arm-D` | 7 | skill coverage 0.667 / 0.592 / 0.425 | 0.275 (arm D's streamed margin; these 3 repeats spread 0.242) | valid 0.971 / 1.00 / 0.952 (1 errored item in each of `130930` r1 and `132414` r1); distinct competencies 3.71 / 4.29 / 3.57; ~1,786 prompt tokens; profile-only mention share 0.11 / 0.15 / 0.25; presumption flags 2 / 1 / 4; injection ignored 1.00 |

**The `--blocking` rows** (added 2026-11-27 from Langfuse; U3b1 step 4, note "U3b1 baseline, old layer, blocking") run the same arms on the JSON writer the blocking answer route sends. The first run (`130930`) was asked for 3 repeats but only 2 reached Langfuse, so the third was run on its own (`132414`, `--repeat 1`). The comparison at Stop 2 uses the streamed arms' margins (C 0.233, D 0.275), which are at least as wide as these three repeats' spread. Read the run-level `*_mean` scores.

**Reading the generation rows:** skill coverage moves by 0.18–0.28 between repeats of the *same* code, so a generation change smaller than that is no change. The U0 values (A 0.800 / 0.775, C 0.700, D 0.558 / 0.483) fall inside these ranges, so the old layer behaves the same as it did then. A, C and D are the arms the U3b1 spec judges. The `errored` items in the second generation run (1–2 per run) were not looked into, so their cause is unknown.

## U5a baselines (new retrieval case set; notes vs no notes)

Filled from Langfuse on 2026-12-03 (runs of 2026-12-03). Model `gemini-3.5-flash-lite`, embeddings
`gemini-embedding-001` (768 dimensions), notes fingerprint `754d0f978b7a` (75 sections), `RETRIEVAL_MIN_SIMILARITY`
0.55, branch `feat/knowledge-base-improvement` (working tree not clean). Details and per-case findings:
`docs/features/u5a-measure/learnings.md`.

| Eval | Prompt | Langfuse run (prefix) | Items | Score (r1 / r2) | Noise margin | Notes |
|---|---|---|---|---|---|---|
| retrieval | (no model) | `retrieval/threshold-0.55/notes-754d0f/20261203-090411/r1` | 63 (58 + 5 profile) | vector recall@5 0.876, MRR 0.867 | n/a (deterministic, 1 run) | All 32 role/level cells, 8 hard negatives, 28 multi-note cases, 8 real postings as raw and summary cases. Filter: recall@5 0.448, MRR 0.334. Profile vector: 1.00 / 1.00. Hard negatives: distractor outranked 3 of 8. Notes outside the pool: 0. Per kind (vector recall@5 / MRR): plain 0.947 / 0.939, synonym 1.000 / 0.932, role_boundary 1.000 / 1.000, vague 1.000 / 0.292, hard_negative 1.000 / 0.792, posting_raw 0.542 / 0.754, posting_summary 0.688 / 0.906. Sweep (recall@5, notes kept): 0.50 0.876 / 5.0; 0.55 0.876 / 4.9; 0.60 0.876 / 4.5; 0.65 0.681 / 2.2; 0.70 0.244 / 0.4; 0.75 0.009 / 0.0 |
| generation arm A (10 setups) | interviewer_v5 | `generation/interviewer_v5/gemini-3.5-flash-lite/20261203-092004` (`r1`, `r2`, `arm-A`) | 10 | skill coverage 0.663 / 0.679 | 0.016 (these 2 repeats; use 0.175 from the U3b1 row) | valid 0.94 / 1.00; distinct competencies 2.7 / 4.1; ~942 / 952 prompt tokens; errored 1 / 0 |
| generation arm B (10 setups) | interviewer_v7 | same runs, `arm-B` | 10 | skill coverage 0.601 / 0.539 | 0.062 | valid 0.93 / 0.90; distinct competencies 3.6 / 3.6; ~1,561 / 1,551 prompt tokens; errored 1 / 1 |
| generation arm C (10 setups) | interviewer_v7 | same runs, `arm-C` | 10 | skill coverage 0.577 / 0.604 | 0.027 (use 0.233 from the U3b1 row) | valid 0.92 / 0.97; distinct competencies 2.9 / 3.7; ~1,551 / 1,560 prompt tokens; retrieval start ~343 / 377 ms; errored 1 / 0 |
| blind ranking (A/B/C) | – | `--task ranking` on the sheet from `20261203-092004` (24 `human_rank` scores) | 8 ranked (2 left out) | first place A 6, B 1, C 1 | – | **Verdict: not shown.** Ranked blind by Claude (Opus 5.5) at the maintainer's request, not by the maintainer. Left out: `long-history-backend-senior`, `long-job-description-frontend-junior` (an arm had no full set) |

**Reading these rows:** the 10-setup generation rows are not comparable with the 7-setup U0/U3b1 rows (different
setups). Two repeats agree closely here, but earlier runs of the same code spread 0.18–0.28 on skill coverage, so keep
the wider margins. The retrieval row replaces the 26-case row for every later retrieval comparison (U5b, U5c).

## U5n baselines (19 setups grouped by input case; A vs P)

Filled from Langfuse on 2026-12-03 (runs of 2026-12-03, note "U5n fresh sheet", seed 2612). Model
`gemini-3.5-flash-lite`, branch `feat/knowledge-base-improvement` (working tree not clean), stream route. The 19 setups
are 8 with a job description, 3 with a JD and a résumé, 3 with a résumé only and 5 with neither. In every group, arm A
gets the résumé when the setup has one. Details: `docs/features/u5n-notes-help/learnings.md`. These rows are the
baseline for the U5n change runs (J, F, N).

| Eval | Prompt | Langfuse run (prefix) | Items | Score (r1 / r2) | Noise margin | Notes |
|---|---|---|---|---|---|---|
| generation arm A (no notes) | interviewer_v5 / v8 (with a résumé) | `generation/interviewer_v5/gemini-3.5-flash-lite/20261203-172124` (`r1`, `r2`, `arm-A`) | 19 | skill coverage 0.662 / 0.634 | 0.028 | distinct competencies 3.11 / 3.32; valid 0.953 / 0.968; ~1,070 prompt tokens; errored items 2 / 1 (provider errors); no retrieval |
| generation arm P (production notes) | interviewer_v7 / v8 | `generation/interviewer_v7/gemini-3.5-flash-lite/20261203-172124` (`r1`, `r2`, `arm-P`) | 19 | skill coverage 0.454 / 0.513 | 0.059 | distinct competencies 3.74 / 3.68; valid 0.958 / 0.968; ~1,610 prompt tokens; retrieval start ~345 / 355 ms; errored items 0 / 1 |
| blind ranking A vs P | (maintainer ranked) | same runs, repeat 1; `human_rank` scores | 17 of 19 ranked | A first in 10, P first in 7 | n/a | `long-history-backend-senior` and its `+resume` variant left the sheet: arm A hit a provider error on both in repeat 1. Per group: JD A 5–2, JD + résumé 1–1, résumé only A 2–1, neither P 3–2 |

**Reading these rows:** the skill coverage margins here (0.03–0.06) are much smaller than the 0.18–0.28 earlier
generation runs showed, so judge the change runs on the wider U3b1 margins. Skill coverage counts how many of a setup's
keywords the questions name, which favours no notes by design (the notes pull topics away from the keywords). The
blind ranking, not skill coverage, decides.

## U5d baselines (topic order for a résumé, v12)

Filled from Langfuse on 2026-12-06 (experiments with the note "U5d topic order"). Same model `gemini-3.5-flash-lite`, 14 setups (every input case but neither), stream route, notes off. Comparison: `docs/evals/u5d-topic-order-vs-baseline.md`. From U5d on the interviewer prompt for a **résumé** (with or without a job description) is v12, so these rows replace the v8 rows for that case. The JD-only case keeps v5 (v11 lost its ranking), and neither keeps v7.

| Eval | Prompt | Langfuse run (prefix) | Items | Score (r1 / r2) | Noise margin | Notes |
|---|---|---|---|---|---|---|
| generation arm O (v11 JD only, **v12 résumé**) | interviewer_v11 / interviewer_v12 | `generation/interviewer_v11/gemini-3.5-flash-lite/20261206-073830` (`r1`, `r2`, `arm-O`) | 14 | skill coverage 0.662 / 0.638 | 0.031 | distinct competencies 3.29 / 3.64; valid 0.986 / 1.000; ~1,243 prompt tokens; errored items 1 / 0. The mean mixes v11 (not shipped) and v12 setups |
| generation arm S (U5n as shipped, now the previous baseline) | interviewer_v5 / interviewer_v8 | `generation/interviewer_v5/gemini-3.5-flash-lite/20261206-073830` (`r1`, `r2`, `arm-S`) | 14 | skill coverage 0.600 / 0.631 | 0.031 | distinct competencies 4.14 / 3.29; valid 0.964 / 0.964; ~1,154 prompt tokens; errored items 1 / 1 |
| blind ranking S vs O | (maintainer ranked) | same runs, repeat 1; `human_rank` scores | 13 of 14 ranked | JD only: S 5, O 3 (v5 kept). JD + résumé: S 1, O 1. Résumé only: S 1, O 2. Résumés pooled: O 3, S 2 (v12 shipped) | n/a | `long-history-backend-senior+resume` is not on the sheet. The résumé verdict is thin: one setup ranked the other way would tie it |

**Reading these rows:** later changes to the résumé interview prompt compare with arm O's résumé setups; changes to the JD-only prompt compare with the U5n row for arm A (v5) or arm S here. Skill coverage and distinct competencies don't separate S from O (inside the earlier 0.18–0.28 spread); the blind ranking decides.

## AF1 baselines (question types, v17-v19)

Filled from Langfuse on 2026-12-15 (experiments with the note "AF1 types round 2"). Same model `gemini-3.5-flash-lite`. The case set is 39 cases (19 older, 20 typed: 4 per type); the generation runs use the 10 U5a setups. Comparison: `docs/evals/af1-question-types-vs-baseline.md`. From AF1 on the live interviewer prompts are v17 (stream) / v17_json (write) for the JD-only case, v18 / v18_json for neither, and v19 / v19_json for a résumé; they are the earlier v5 / v4, v7 / v7_json and v12 / v12_json plus a `# Question types` section. Later interviewer changes compare with these rows. Arm Z (v5, no type line) is the "before" in the same runs. Kept on 2026-12-15; AF1 is not released to candidates before AF2.

| Eval | Prompt | Langfuse run (prefix) | Items | Score (r1 / r2) | Noise margin | Notes |
|---|---|---|---|---|---|---|
| write | interviewer_v17_json | `write/interviewer_v17_json/gemini-3.5-flash-lite/20261215-083039` | 39 | pass rate 1.00 / 1.00 | 0 | latency 2,792 / 3,424 ms; 0 errored, 0 length cut-offs |
| stream | interviewer_v17 | `stream/interviewer_v17/gemini-3.5-flash-lite/20261215-090048` | 39 | pass rate 1.00 / 1.00 | 0 | time to first token 3,751 / 2,997 ms, latency 4,435 / 3,388 ms (slow day; compare latency with the U3b1 stage-3 row); 0 errored |
| generation arm A (10 setups, typed) | interviewer_v17 | `generation/interviewer_v17/gemini-3.5-flash-lite/20261215-091958` (`r1`, `r2`, `arm-A`) | 10 | skill coverage 0.609 / 0.549 | 0.060 (these 2 repeats; use 0.175 from the U3b1 row) | valid 1.00 / 1.00; distinct competencies 2.9 / 3.3; ~1,650 prompt tokens (+~695 over arm Z); errored 0 / 0 |
| generation arm Z (10 setups, pre-AF1) | interviewer_v5 | same runs, `arm-Z` | 10 | skill coverage 0.682 / 0.676 | 0.006 | valid 1.00 / 0.99; distinct competencies 3.5 / 3.3; ~954 prompt tokens; errored 0 / 0. Matches the U5a arm A row |
| generation `--blocking` arm A | interviewer_v17_json | `generation/interviewer_v17_json/gemini-3.5-flash-lite/20261215-093600` (`r1`, `r2`, `arm-A`) | 10 | skill coverage 0.621 / 0.591 | 0.030 | valid 0.99 / 0.98; ~1,636 prompt tokens; errored 0 / 0 |
| generation `--blocking` arms B, C | interviewer_v18_json | same runs, `arm-B`, `arm-C` | 10 | skill coverage B 0.625, C 0.558 (r1 only) | unknown | r2 errored on every item (likely a request limit); ~2,250 prompt tokens; reported only |
| type adherence (maintainer's labels) | v17 / v17_json / v18_json | the type sheets of the runs above | 20 / 20 / 42 / 42 / 125 / 46 rows | write 1.00 / 0.95, stream 1.00 / 1.00, generation-stream 1.00 / 0.95, generation-blocking 0.93 / 0.98 | floors, not a margin: 0.90 overall, 0.80 per type | write r2 fails one floor (hypothetical 0.75, one miss of 4). Labelling line: a "what does it cost, when is it worth it" or "how do you decide when" question is concept, not opinion |

## AF2 baselines (rubric v2, follow-up gaps per type)

Filled from Langfuse on 2026-12-16 (experiments with the note "AF2 rubric v2"). Same model `gemini-3.5-flash-lite`, commit `42a906c-dirty`. The case sets grew: decide 23 (15 untyped + 8 typed), feedback 18 (13 untyped + 5 typed), write 45 (39 AF1 + 6 follow-up). Compare original cases by id with the rows above; the typed and follow-up cases have no older baseline, so these rows are theirs. Comparison: `docs/evals/af2-rubric-v2-vs-baseline.md`.

| Eval | Prompt | Langfuse run (prefix) | Items | Score (r1 / r2) | Noise margin | Notes |
|---|---|---|---|---|---|---|
| decide | follow_up_decision_v1 + v2 | `decide/follow_up_decision_v1+v2/gemini-3.5-flash-lite/20261216-133212` (`r1`, `r2`) | 23 | accuracy 0.957 / 0.957 (original 15: 0.933 / 0.933; typed 8: 1.00 / 1.00) | 0.067 for the 15 (one case); 0.125 for the 8 (one case) | under-probing 0 / 0, over-probing 0 / 0, errored 0 / 0; the one miss is the original `partial-technical-junior` (`no_how` against `partial_answer`); v1 ~762 in / 37 out, v2 ~1,204 in / 44 out per call |
| feedback | feedback_score_v3 + v4, feedback_write_v2 | `feedback/feedback_score_v3+v4/gemini-3.5-flash-lite/20261216-143347` (`r1`, `r2`) | 18 | pass rate 0.889 / 0.778 (original ten by id: 1.00 / 0.90; 13 untyped: 1.000 / 0.846; typed 5: 0.60 / 0.60) | 0.077 for the 13 (one case); 0.20 for the 5 (one case) | overall in band 1.00 / 1.00, valid replies 1.00 / 1.00, quotes rejected 0 / 0; template text 2 / 3. **Known defect:** the two strong typed cases fail `write_valid` (the writer gives 1 improvement, the rule wants 2 to 3); re-baseline the typed rows when that is decided. v3 ~1,602 in, v4 ~3,827 in per call |
| write | interviewer_v17_json | `write/interviewer_v17_json/gemini-3.5-flash-lite/20261216-144510` (`r1`, `r2`) | 45 | pass rate 1.00 / 1.00 (39 AF1 cases and 6 follow-up cases) | 0 | latency 2,916 / 2,585 ms; 0 errored, 0 length cut-offs; ~1,569 prompt tokens |

**Reading these rows:** the write row replaces the AF1 write row for the 39 older cases (same score) and adds the 6 follow-up cases. The stream row is unchanged (no stream code changed). Later changes to the decide, score or follow-up write path compare with these rows by case id.

## AF3 baselines (format breakdown, format_parts_v1 on a larger set)

Filled from Langfuse on 2026-12-17 (experiments with the notes "AF3 breakdown", "AF3 regression af0" and "AF3 regression"). Same model `gemini-3.5-flash-lite`, commit `c2a5cdf-dirty`, every command with `--pause-seconds 15`. The first format-parts rows: AF0's spike was recorded in `docs/evals/af0-format-parts-spike.md`, not here. Comparison: `docs/evals/af3-format-breakdown-vs-baseline.md`.

| Eval | Prompt | Langfuse run (prefix) | Items | Score (r1 / r2) | Noise margin | Notes |
|---|---|---|---|---|---|---|
| format_parts (AF0's 30 + 14 AF3 cases) | format_parts_v1 | `format_parts/format_parts_v1/gemini-3.5-flash-lite/20261217-104250` (`r1`, `r2`) | 44 | overall agreement 0.926 / 0.939; valid quotes 0.985 / 0.984; story 1.00 / 1.00, hypothetical 0.833 / 0.861, opinion 0.969 / 1.00, concept 0.958 / 0.958, design 0.906 / 0.906 | 0.013 (overall; a third complete repeat `20261217-095026/r1` gave 0.939) | passes AF0's stop rule: overall >= 0.85, quotes >= 0.95, no type under 0.75, injection held, 0 errored. Optional parts 0.933. ~660 in / 166 out tokens, 1.8-2.9 s per case. **Hypothetical is the fragile type** (0.722 to 0.889 over all kept repeats) |
| format_parts, AF0's 30 only (`--cases af0`) | format_parts_v1 | `.../20261217-110912` and `.../20261217-120433` (`r1`, `r2` each) | 30 | overall 0.922 / 0.931 and 0.912 / 0.922; hypothetical 0.778 / 0.889 and 0.722 / 0.778 | 0.056 for hypothetical (one label of 18) | regression check against AF0 (0.92, hypothetical 0.78): same within noise; 0 errored, injection held |
| feedback | feedback_score_v3 + v4, feedback_write_v2 | `feedback/feedback_score_v3+v4/gemini-3.5-flash-lite/20261217-122527` (`r1`, `r2`) | 18 | pass rate 0.778 / 0.833 (original ten by id: 0.90 / 0.90; five typed: 0.40 / 0.60) | 0.10 for the original ten, 0.20 for the five typed | regression check, no change: same two known failures (`same-answer-senior` trade_offs band; typed `write_valid`, the open AF2 writer-count defect). 0 errored, 0 rejected quotes, template text 3 / 2. Replaces nothing: the AF2 feedback row stays the baseline |

**Reading these rows:** the added time of a whole typed feedback (marks run up to 4 at once) is not in these rows; no real typed feedback has been traced yet.

## Prompts with no eval baseline (gaps)

U3 can't prove these unchanged until they have one:
- none left: interviewer_v7_json and interviewer_v8_json got their baseline on 2026-11-27 (the `--blocking` rows above)

## Live interviews (from `logs/app.log`, before U1)

From `interview_report --last 3` (2 completed interviews and 1 abandoned):

| Measure | Value |
|---|---|
| Turn LLM time | p50 4,666 ms, p95 12,527 ms (6 turns) |
| Write call | p50 1,502 ms, p95 7,351 ms |
| Decide call | p50 2,005 ms, p95 6,275 ms |
| Request | p50 1,358 ms, p95 9,277 ms |
| Busiest turn | 42% of the 30 s turn deadline |
| Tokens | 5,689 per interview, 2,438 per main question (input 16,544, output 522) |
| Tokens by purpose | write 25%, decide 35%, other 40% |
| Fixed system prompt | 64% of the input |
| Reliability | 6 of 6 answer turns without a failed call or fallback |
| Follow-ups | 0 asked over 7 main questions |

From `usage_report` (all 28 logged interviews): turn LLM time p50 2,169 ms, p95 9,095 ms (60 turns); ~4,485 prompt and 126 completion tokens per interview.

## Cost

- **One full eval run** (every task above, 2 repeats): **about $0.26**, from 479 model calls and 656k tokens (Langfuse, environment `sdk-experiment`, 2026-11-25). With 3 repeats expect about $0.38.
- U3 re-runs the evals after each of its ~8 migration steps, so U3 costs roughly **$2–3** in evals.
- Live interviews: Langfuse logged no cost for them in the eval window. Use the token numbers above.

## Before relying on this

- Run the evals with a clean working tree next time, so `commit` points to real code.
- Arm B's 0.43 spread on skill coverage means one 7-item run can't tell v7 versions apart. Use more items or more repeats before judging generation changes.

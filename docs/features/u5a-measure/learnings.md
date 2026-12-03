# Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)

Status: built and measured on 2026-12-03. Verdict **not shown** (arm A, no notes, ranked first in 6 of 8 setups; arm C in
1). New retrieval baseline recorded. The blind sheet was ranked by Claude at the maintainer's request, not by the
maintainer (see section 7).

## 1. Why it exists
U5 improves retrieval, but nothing can be improved honestly without first knowing two things: do reference notes make
the interviewer's questions better at all (arm C vs arm A), and does the retrieval eval measure the cases that matter
(every role and level, near-miss notes, long messy postings)? The old eval had 26 cases, 14 of 32 role/level cells
empty, no hard negatives, and only clean, hand-written queries.

## 2. What it is
- **Hard negative**: a query that shares surface words with a wrong note in the same pool (the *distractor*) but asks
  about another note. It tests whether the vectors read meaning or just overlap. Example in Cuewise:
  `hn-be-seats-not-cache-mid` mentions a cache but is about double bookings (transactions).
- **Note pool**: the notes a case may be given — the SQL filter lets a note through when its roles hold the case's role
  or `general` and its levels hold the case's level. A label outside the pool can never be retrieved, so the eval
  refuses it.
- **Posting case pair**: a real job ad scored twice — raw (`posting_raw`) and as the app's saved summary
  (`posting_summary`). Production embeds the summary of any job description over 600 characters
  (`SUMMARY_THRESHOLD`), so the summary row is the one that matches real traffic.
- **Corpus fingerprint**: a hash over every note section's content hash; it names the exact notes a run was scored on.
- **recall@k**: of the notes a case expects, the share that shows up in the top k results (here k = 5). A case that
  expects 3 notes and gets 1 of them in the top 5 scores 0.33. It answers "did the right notes get in at all?".
- **MRR (mean reciprocal rank)**: for each case, 1 divided by the position of the first right note (first place = 1,
  third place = 0.33, none = 0), averaged over cases. It answers "how high did the first right note land?".
- **Distractor**: the wrong note a hard negative is built to tempt. It is named in the case (`distractor`) so the eval can
  count how often it lands above every expected note.
- **Blind ranking**: each setup's question sets from arms A, B and C are shown under neutral labels (X, Y, Z) in a random
  order, with the label-to-arm key kept in a separate file. The judge ranks the sets without knowing which arm wrote
  which, so a liking for "the one with notes" can't creep in.

## 3. When to use it
Run the retrieval eval after any change to notes, chunking, the embedding model, the threshold or the query. Run the
generation arms (A/B/C) before deciding whether notes are worth improving (the U5b go/no-go).

## 4. How it works
- `case_set_problems` (`interviews_rag_evals.py`) is pure: it takes the cases, the note pools, the gaps and the
  postings, and returns one message per problem. The same function runs in tests (pools from the note files) and in
  `run_retrieval` (pools from `KnowledgeRepository.note_pools()`), so the shipped set and the database are checked by
  one rule set.
- `run_retrieval` with no `cases` argument checks the shipped set against the database *before* any embedding call; a
  problem stops the run with `label set: ...` lines.
- `retrieval_run_scores` adds per-kind averages, `hard_negatives_outranked` (the distractor ranked above every
  expected note) and `ineligible_notes_count` (always 0 unless the SQL filter breaks).
- `ranking_verdict` turns the blind ranking into "shown" only when C is first in strictly more setups than A, with at
  least 8 ranked setups; a tie is "not shown".
- `interviews_posting_summaries.py` calls the app's own `summarize_job_description` once per posting without a
  summary and saves the text, prompt version and model. Nothing is hand-written: a rejected or failed summary stays
  empty and the command exits 1.
- `run_generation` adds the keywords file's `notes_setups` to the A/B/C run only (they have no synthetic profile, so
  D/E skip them).

## 5. What can go wrong
| Risk | Guard | Test |
|------|-------|------|
| A label names a note the case can never get | pool check | `test_retrieval_case_set.py` (unknown / not eligible) |
| A cell silently has no case | cell rule or gaps file | `test_a_cell_with_no_case_is_named` and friends |
| Contact details end up in the repo | `_CONTACT` check on text and summary | `test_contact_details_in_a_posting_or_its_summary_are_refused` |
| A hand-written summary replaces the model's | summaries command saves only accepted replies | `test_posting_summaries.py` |
| Shipped set breaks against the real notes | checked before any call | `test_the_shipped_set_must_cover_the_notes_before_any_call` |

## 6. Try it yourself
Predict before running: which hard negative do you think the vectors lose? My guess: `hn-fs-whole-feature-not-endpoints-mid`,
because "agree endpoints" is close to the API-contracts note's wording. Result: wrong. That case ranked its note first
(reciprocal rank 1.00). The three the vectors lost were `hn-fe-confidence-not-speed-mid` (reciprocal rank 0.33),
`hn-mob-hot-phones-not-sync-senior` (0.50) and `hn-devops-hand-built-not-containers-mid` (0.50).

## 7. What surprised me / measurements
- Corpus fingerprint of the shipped notes (2026-12-03, from `load_corpus(KNOWLEDGE_DIR)`): `754d0f978b7a`, 75 note
  sections.
- Shipped set after step 8: 47 labelled cases (plus 16 posting cases, 63 in all), 28 multi-note, 8 hard negatives, all 32 cells
  covered, gaps file empty.
- Two real postings (frontend mid, CSS/jQuery; QA "not specified") ask for skills that only the intern/junior notes
  cover. For the frontend posting that is a real level gap: a mid frontend candidate can't be given
  `frontend-fundamentals.md`. Candidate for U5b.
- Retrieval baseline row and generation A/B/C row: in `docs/evals/baselines.md` (section "U5a baselines").
- Saved summaries (2026-12-03, `job_description_summary_v2`, `gemini-3.5-flash-lite`, all 8 accepted; 1091–3951
  characters down to 303–444). Three read beyond the posting:
  - `post-designer-vague-mid` lists "user research, wireframing, prototyping" as required skills; the posting names
    none of them. The summary *adds* facts, so its case may retrieve research notes the raw text never asked for.
  - `post-qa-manual-api-junior` says "Mid-level"; the posting gives no level.
  - `post-mobile-react-native-senior` says "Mid-to-senior"; the posting gives no level.
  These are kept as the model wrote them (the eval must measure what production embeds). The invented skills are a
  summary-prompt finding to log for U5b, not a retrieval bug.

### Notes vs no notes: the verdict (2026-12-03)
Run: `generation/*/gemini-3.5-flash-lite/20261203-092004` (`r1`, `r2`; arms `arm-A`, `arm-B`, `arm-C`), note "U5a notes
vs no notes, 10 setups"; then `--task ranking` (24 ranks posted to Langfuse as `human_rank`).

**Who ranked:** the maintainer asked Claude (Opus 5.5) to fill in the sheet. Claude ranked it blind: it did not open
`blind_ranking.key.json`. So the verdict is one AI judge's view, not the maintainer's. It rewarded questions that were
specific to the setup's job description and right for the interview type.

8 of the 10 setups reached the sheet. `long-history-backend-senior` and `long-job-description-frontend-junior` were
left out because an arm had no full question set in the last repeat (EC3). 8 is the minimum for a verdict (EC4).

| Setup | Order | Judge's reason for first place |
|-------|-------|--------------------------------|
| complete-behavioral-junior | A > B > C | real behavioural questions (feedback, learning, a disagreement); B and C were near-twins leaning technical |
| near-empty-data-intern | A > B > C | real technical data questions (batch vs real time, a CSV too big for memory, indexes) |
| notes-designer-mid | A > C > B | every question used the ad: sign-up completion, Figma, what engineers can ship this quarter |
| notes-devops-senior | C > B > A | covered CI/CD rollback, Terraform, leading an incident and alerting, the ad's four main duties |
| notes-fullstack-mid | A > C > B | booking-specific: double bookings, a failed deposit, payment webhooks |
| notes-mobile-mid | A > C > B | React Native start-up, patchy signal, stopping a staged rollout |
| notes-qa-junior | B > C > A | covered the ad's test design, Postman plus SQL and bug reports |
| strong-backend-mid | A > C > B | five strong payment questions; B and C each spent a slot on a soft question |

**Verdict: not shown.** Notes arm C was first in 1 setup, no-notes arm A in 6, arm B in 1. The pattern behind it:
without notes, the model wrote from the job description and named its details. With notes, the questions drifted
toward the notes' general topics (API versioning, testing strategy, explaining to a product manager) and lost the
posting's specifics.

Rule metrics (same runs; run-level means, r1 / r2):

| Arm | Skill coverage | Valid share | Distinct competencies | Prompt tokens | Retrieval start | Errored items |
|-----|----------------|-------------|-----------------------|---------------|-----------------|---------------|
| A (no notes, v5) | 0.663 / 0.679 | 0.94 / 1.00 | 2.7 / 4.1 | ~942 / 952 | 0 ms | 1 / 0 |
| B (filter notes, v7) | 0.601 / 0.539 | 0.93 / 0.90 | 3.6 / 3.6 | ~1,561 / 1,551 | ~5 ms | 1 / 1 |
| C (vector notes, v7) | 0.577 / 0.604 | 0.92 / 0.97 | 2.9 / 3.7 | ~1,551 / 1,560 | ~343 / 377 ms | 1 / 0 |

C's skill coverage is about 0.08 below A's. That is inside the 0.18–0.28 spread seen between repeats of the same code
(U3b1 baselines), so the rule metrics alone can't tell A and C apart. Notes cost about 610 extra prompt tokens per
call and about 350 ms of retrieval before the first question.

**Decision:** U5a edits no notes or prompts (AC4, EC2). Before U5c, a follow-up slice, **U5n "Make the notes
help"**, now in `docs/ai-engineering-upgrade-path.md`. It decides how the interviewer prompt uses the notes (the job description first, the notes only as a check
on level and coverage) or what the notes hold. It is judged by a new blind ranking against this run. First step of
that slice: the maintainer ranks a fresh sheet themselves (a new generation run with another `--seed`), to confirm the
AI judge's verdict. This sheet can't be re-ranked blind: the ranking output already shows each setup's arm order.

### Retrieval on the new set (2026-12-03)
Run: `retrieval/threshold-0.55/notes-754d0f/20261203-090411/r1`, note "U5a new case set: 32 cells, hard negatives,
postings". 63 cases (58 scored for vector, plus 5 profile cases scored apart), embedding `gemini-embedding-001` (768),
threshold 0.55, notes fingerprint `754d0f…` (matches step 8).

| Kind | Vector recall@5 | Vector MRR | Filter recall@5 | Filter MRR |
|------|-----------------|------------|-----------------|------------|
| all | 0.876 | 0.867 | 0.448 | 0.334 |
| plain | 0.947 | 0.939 | 0.511 | 0.310 |
| synonym | 1.000 | 0.932 | 0.418 | 0.285 |
| role_boundary | 1.000 | 1.000 | 0.600 | 0.259 |
| vague | 1.000 | 0.292 | 0.375 | 0.308 |
| hard_negative | 1.000 | 0.792 | 0.356 | 0.239 |
| posting_raw | 0.542 | 0.754 | 0.430 | 0.456 |
| posting_summary | 0.688 | 0.906 | 0.430 | 0.456 |
| profile (apart) | 1.000 | 1.000 | – | – |

- Hard negatives: 8, distractor outranked in 3. Notes outside the case's pool: 0 cases.
- Vector recall fell from 1.00 (26 clean cases) to 0.876. The drop comes mostly from the postings and two senior/intern
  cell cases (`be-small-endpoints-intern` 0.50, `fs-idea-to-production-senior` 0.50). The old set was too easy.
- Postings: the summary is better than the raw ad (recall 0.542 → 0.688, MRR 0.754 → 0.906). It fixed the frontend
  and mobile postings fully. Multi-note postings still find only one of their 2–3 notes (fullstack, devops, QA 0.33;
  backend 0.50), so a long posting asking for several things gets notes for one of them.
- Vague cases find the note (recall 1.00) but rank it low (MRR 0.29).
- The filter scores are the same for raw and summary because the filter ranking ignores the query.

Threshold sweep (vector, all cases):

| Threshold | recall@5 | Notes kept |
|-----------|----------|------------|
| 0.00 | 0.876 | 5.0 |
| 0.50 | 0.876 | 5.0 |
| 0.55 | 0.876 | 4.9 |
| 0.60 | 0.876 | 4.5 |
| 0.65 | 0.681 | 2.2 |
| 0.70 | 0.244 | 0.4 |
| 0.75 | 0.009 | 0.0 |
| 0.80 | 0.000 | 0.0 |

Recall holds up to 0.60 and drops sharply at 0.65. A floor of 0.60 would keep the same recall with about 0.4 fewer
notes per call; that is a U5c candidate, not a U5a change.

### Gap list for U5b
No role and level cell lacked a note for a realistic query, so `retrieval_eval_gaps.json` is `[]`. Content findings
handed to U5b (and the notes follow-up):
- **frontend / mid**: the CSS/jQuery posting asks for fundamentals that only `frontend-fundamentals.md` (intern,
  junior) covers; a mid candidate can't be given it.
- **qa / junior**: the manual-QA posting reads junior but the summary says "Mid-level"; the summary prompt invents
  levels when the ad gives none (also the mobile summary, "Mid-to-senior").
- **designer**: the summary adds "user research, wireframing, prototyping", which the posting never names.
- **multi-skill postings** (fullstack, devops, QA, backend): one embedded summary finds notes for only one of the asked
  skills.

### Eval log
| Date | What changed | Versions | Numbers | Failures | Decision |
|------|--------------|----------|---------|----------|----------|
| 2026-12-03 | new case set (U5a) | notes `754d0f…`, threshold 0.55, `gemini-embedding-001` | vector recall@5 0.876, MRR 0.867; filter 0.448 / 0.334; hard negatives lost 3 of 8 | multi-note postings recall 0.33–0.50; vague MRR 0.29 | new retrieval baseline row |
| 2026-12-03 | notes vs no notes, 10 setups (8 ranked) | A v5, B and C v7, `gemini-3.5-flash-lite`, 2 repeats | first place A 6, B 1, C 1; skill coverage A 0.663 / 0.679, C 0.577 / 0.604 | 4 errored items over 6 runs; 2 setups left off the sheet | not shown; follow-up slice before U5c |

### Posting labels (for your review at hand-off 2)
| Posting | Level chosen | Why | Expected notes |
|---------|--------------|-----|----------------|
| post-fullstack-knowledge-mid | mid | "Junior/Mid, 1–4 years" | fullstack-delivery: API contracts, Security; general: Testing strategy |
| post-designer-vague-mid | mid | not stated; mid is the default | ux-design-collaboration: Checking feasibility with engineers, From requirements to user flows |
| post-devops-pipelines-mid | mid | 3+ years | devops-platform: CI/CD, Containers and Kubernetes, Monitoring |
| post-backend-integrations-senior | senior | 5+ years | backend-design: API design and versioning, Caching and scaling reads |
| post-frontend-css-jquery-mid | mid | 2+ years | frontend-architecture: Testing user interfaces; general: Explaining technical work |
| post-data-cadet-intern | intern | fresh-graduate training programme | general-behavioral-early: Learning and asking for help, Working on a team project |
| post-qa-manual-api-junior | junior | no years given; manual testing, PHP 30–40k | qa-testing-fundamentals: Verifying an API, Bug report, Test case design |
| post-mobile-react-native-senior | senior | architecture, technical direction, track record | mobile-architecture: Releases, Performance and battery; general: Technical direction |

## 8. Check your understanding
1. Why does a posting give two cases instead of one?
2. Why is the distractor required to be in the same pool as the expected note?
3. Why can a tie between A and C not count as "notes help"?

<details><summary>Answers</summary>

1. Production embeds the summary of a long posting, not the raw text; the raw case shows what the summary step buys.
2. A note outside the pool is filtered out by SQL before ranking, so it can never outrank anything; the case would test nothing.
3. The claim is that notes make questions better; a tie is no evidence for it, so the stricter rule avoids investing in U5b on noise.
</details>

## 9. Still open
- Label and setup review (AC10): the maintainer ran the summaries command and went on to the runs without changing a
  label; no review notes were written down. A label changed now needs a retrieval re-run.
- The verdict rests on Claude's blind ranking. To confirm it, the maintainer ranks a fresh sheet (new `--task
  generation` run with another `--seed`); re-ranking this `blind_ranking.md` would not be blind any more. If that flips
  the verdict, this section and the baseline notes change with it.
- The 2 setups left off the sheet were not re-run (8 ranked is the minimum, so EC4 did not require it).
- The follow-up slice U5n "Make the notes help" is in the upgrade path but has no spec yet.

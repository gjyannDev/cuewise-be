# Learnings: U5n — Make the notes help

Status: done. The maintainer's blind ranking of a fresh sheet (A vs P, 19 setups grouped by input case) decided it:
the notes are **off** for interviews with a job description, a résumé, or both, and **on** (6) for interviews with
neither. The change runs (J, F, N) were skipped by the maintainer's decision (see "Change runs" below).

## 1. Why it exists

U5a's blind ranking put the no-notes arm first in 6 of 8 setups: with notes, the questions drifted from the job
description's details to the notes' general topics. But that verdict came from an AI judge, and it barely covered the
interviews where notes should help most (no job description, a résumé only). U5n asks the question again **per input
case** and ships whatever the evidence says, including "no notes" for a case.

## 2. What it is

Plain-words definitions first, then where each lives in Cuewise.

- **Input case.** What an interview gives retrieval to rank notes with: a job description (`jd`), a job description and a
  résumé (`jd_resume`), a résumé only (`resume`), or neither (`neither`). "Résumé" means the stored candidate profile
  with `use_profile` on. In Cuewise: `InputCase` (`app/modules/interviews/constants/interviews_constants.py:682`), worked
  out by `input_case` (`app/modules/interviews/utils/interviews_knowledge_utils.py:192`).
- **Notes count per input case.** How many reference notes an interview of each case gets; 0 means none, and then
  retrieval stops before any database query or embedding call. In Cuewise: `RETRIEVAL_TOP_K_BY_INPUT`
  (`interviews_constants.py:706`): jd 0, jd_resume 0, resume 0, neither 6, shipped from the step 8 decision.
- **Filter mode vs vector mode.** Vector mode ranks the eligible notes by meaning against a query (the job description,
  the résumé's short items, or both) and keeps the most similar. Filter mode picks eligible notes in an order seeded by
  the interview id, with no ranking: used without any query, or when vector mode can't work (no embedder, an error,
  the time cap, nothing similar enough). In Cuewise: `RetrievalService` (`app/modules/interviews/services/interviews_retrieval_service.py`).
- **Arm.** One way of writing an interview's questions that the eval compares with another, everything else equal. U5n
  arms: A (no notes; the résumé when the setup has one), P (notes on: 6 for every case, production before U5n), J (P's notes with the "JD leads"
  prompts v9/v10), F (3 notes for every case), N (P with no notes when a job description is given). In
  Cuewise: `ALL_ARMS`, `U5N_COUNTS` (`app/modules/interviews/tooling/evals/interviews_rag_evals.py:150`) and
  `u5n_arm_prompts` (`interviews_rag_evals.py:164`).
- **Blind ranking.** A person orders each setup's question sets from best to worst without knowing which arm wrote which:
  the sets carry neutral labels in a seeded random order, and the label-to-arm key sits in a separate file the ranker
  never opens. It is the main quality signal, because keyword metrics can be gamed.
- **Topic variety.** For one setup and arm, how many distinct competencies (from the keyword map) the main questions
  touch across both repeats. A group's variety is the mean over its setups. In Cuewise: `variety_summary`
  (`interviews_rag_evals.py:357`).
- **Noise margin.** How much arm A alone moves between two repeats of the same setup (the mean spread of A's
  per-repeat counts). A difference smaller than that is noise, not a real gain. Same function as variety.

## 3. When to use it

- Before changing how notes reach the interviewer prompt for any input case.
- Whenever the notes corpus changes (U5b): the decision was measured on fingerprint `754d0f978b7a` and holds only for it.

## 4. How it works

**Shipping a decision is one constant.** `RetrievalService.retrieve` works out the interview's input case and reads its
count (`interviews_retrieval_service.py:123`). A count of 0 returns `retrieval_skipped:notes_off` at once
(`interviews_retrieval_service.py:124`), logged and traced like every other outcome, so the interview report shows it.
Any other count is used for the vector ranking, the 4 + 2 quota merge and the filter pick.

**The eval builds what production would do.** P, J, F and N each construct the same `RetrievalService` with their own
mapping (`_arm_notes`, `interviews_rag_evals.py:1830`), so a kept arm ships as a constant or a prompt change, never as
re-implemented logic. J pins v9/v10 on the stream route through `build_context_manager`'s stream pins
(`app/modules/interviews/ai/context/interviews_context.py:585`, used by `_pinned_context`, `interviews_rag_evals.py:744`).

**Groups come from the same function as the app.** `load_grouped_setups` (`interviews_rag_evals.py:902`) builds the 19
setups (8 with a JD, 3 with both, 3 résumé only, 5 neither) and groups each with `input_case`, so "résumé only" means
the same thing in the eval and in production.

**One run, one verdict per input case.** A U5n run writes a fourth file next to the blind sheet,
`<sheet>.groups.json` (`_write_groups`, `interviews_rag_evals.py:1795`): each setup's group and, per arm, each repeat's
competencies. `run_ranking` reads it and prints `group_verdicts` (`interviews_rag_evals.py:384`):

| Input case | Keep rule | Fewest ranked setups |
|------------|-----------|----------------------|
| With a JD | the notes arm first in strictly more setups than A; a tie is "not shown" | 6 |
| Résumé only, neither | notes stay unless A is first in strictly more setups **and** the notes' variety doesn't beat A's by more than A's margin; ties keep the notes | 3 |
| JD + résumé | no rule of its own: the with-JD decision applies only if its arm is first there at least as often as the other; else today's 4 + 2 | 2 |

**"JD leads" (v9/v10).** v7 already said the notes never pick the topic, yet the questions drifted. v9 makes it
stricter with a job description: the job description decides every topic and is named in the question; a note may only
check depth and what a strong answer covers, and may never bring in a competency the job description lacks. Without a
job description nothing changes from v7 (a note may still suggest the competency), so the other groups aren't moved.
v10 is v8 with the same change. Both are `experiment` versions in the registry; v7 and v8 stay live.

## 5. What can go wrong

| Risk | What happens | Test |
|------|--------------|------|
| A "no notes" case still pays for retrieval | the skip runs before the database and the embedder | `test_a_case_with_no_notes_skips_before_the_database_and_the_embedder` |
| One case's count leaks into another | each case keeps its own count | `test_the_other_cases_keep_their_own_count` |
| A count of 3 breaks the quota | 3 gives 1 JD note + 2 résumé notes | `test_a_smaller_count_for_a_case_is_used_in_every_mode` |
| A résumé-only setup silently falls back to filter mode | the console shows `degraded:below_threshold` per setup | `test_a_resume_setup_that_falls_back_to_filter_mode_stays_in_its_group_and_shows_why` |
| J differs from P in more than the prompt | J's notes equal P's, and only J sends the v9 text | `test_arm_j_sends_p_notes_with_the_jd_leads_prompts` |
| A tie is read as a win | a with-JD tie is "not shown" | `test_with_a_job_description_the_notes_arm_must_be_first_in_strictly_more_setups` |
| A group verdict on too few setups | "no verdict" below 6 / 3 / 3 / 2 | `test_too_few_ranked_setups_in_a_group_gives_no_verdict` |
| An old A/B/C sheet gets group verdicts | old runs remove a stale sidecar | `test_a_run_of_the_old_arms_writes_no_sidecar_and_removes_a_stale_one` |

## 6. Try it yourself

1. Predict: with `RETRIEVAL_TOP_K_BY_INPUT[InputCase.jd] = 0`, what does an interview with a job description and no
   résumé log at start? Check with `test_a_case_with_no_notes_skips_before_the_database_and_the_embedder`.
2. Predict: arm F on `strong-backend-mid+resume` gets how many JD notes and how many résumé notes? Check with
   `test_each_arm_gets_the_notes_the_app_would_with_its_count`.

## 7. What surprised me / measurements

### Step 7: the new setups, reviewed by the maintainer (2026-12-03)

The 6 new setups are in `app/modules/interviews/data/generation_eval_keywords.json`, section `u5n`. The keyword list holds
the words skill coverage looks for in the questions.

| Setup | Group | Built from | Keyword list |
|-------|-------|------------|--------------|
| `neither-backend-junior` | neither | backend, junior, technical, 3 questions | none (like the 2 existing neither setups) |
| `neither-frontend-senior` | neither | frontend, senior, technical, 3 questions | none |
| `neither-devops-mid` | neither | devops, mid, technical, 3 questions | none |
| `near-empty-data-intern+resume` | résumé only | `near-empty-data-intern` and its profile | sql, python, pandas, dbt, duckdb, bike |
| `complete-behavioral-junior+resume` | résumé only | `complete-behavioral-junior` and its profile | kotlin, swift, flutter, sqlite, gym |
| `strong-backend-mid-no-jd+resume` | résumé only | `strong-backend-mid`'s profile, its JD dropped | python, postgresql, redis, celery, docker, ledger |

The 3 JD + résumé setups (`strong-backend-mid+resume`, `long-history-backend-senior+resume`,
`long-job-description-frontend-junior+resume`) reuse their base's JD and keyword list.

Maintainer's review:
- **`intern` dropped** from `complete-behavioral-junior+resume`'s list. If the match counts parts of words, "internal"
  and "internship" would score as false hits.
- **Everything else kept.** That includes the narrow project-name words (`bike`, `gym`, `ledger`) and the behavioral
  résumé setup. A behavioral interview may rightly ask about teamwork rather than Kotlin, so a low keyword score there
  is expected and doesn't mean the questions are bad.
- **The sheet shows the résumé.** On a U5n run, each résumé setup's context on the blind sheet now ends with
  `**Résumé:**` and the résumé's short items (skills and technologies, then role titles and project names, as
  `profile_items` gives them). The ranker can then judge whether a question fits the candidate. Every arm in a U5n run
  is given the résumé on these setups (A included), so showing it gives away no arm. Old A–E runs don't show it,
  because there only D and E were given a résumé. In Cuewise: `sheet_context`
  (`app/modules/interviews/tooling/evals/interviews_rag_evals.py`), checked by
  `test_a_u5n_sheet_shows_each_resume_setups_resume_items_and_no_resume_elsewhere`.

### Fresh sheet (step 8): A vs P, ranked by the maintainer (2026-12-03)

Command: `--task generation --arms A,P --repeat 2 --seed 2612 --note "U5n fresh sheet" --sheet
docs/features/u5n-notes-help/fresh_sheet.md`, then `--task ranking` on the same sheet. Model `gemini-3.5-flash-lite`.
Langfuse runs: `generation/interviewer_v5/gemini-3.5-flash-lite/20261203-172124/{r1,r2}/arm-A` and
`generation/interviewer_v7/gemini-3.5-flash-lite/20261203-172124/{r1,r2}/arm-P`. The maintainer ranked the sheet
blind (not an AI judge), and 34 `human_rank` scores were posted.

**Who reached the sheet:** 17 of 19 setups. Arm A hit a provider error on `long-history-backend-senior` and its
`+resume` variant in repeat 1 (the 10-question setup; it was also missing from U5a's sheet), so those two have no
ranking. That leaves the JD group with 7 ranked setups (minimum 6) and the JD + résumé group with 2 (minimum 2).

**Per-group verdicts** (as `--task ranking` printed them):

| Input case | First places | Variety (P minus A) | A's margin | Verdict |
|------------|--------------|---------------------|------------|---------|
| With a JD | A 5, P 2 (of 7) | n/a | n/a | **not shown**: notes don't help with a JD |
| JD + résumé | A 1, P 1 (of 2) | n/a | n/a | **check passes**: the with-JD decision (no notes) applies here too |
| Résumé only | A 2, P 1 (of 3) | −1.33 | 1.67 | **notes off**: A wins, and the notes add no variety |
| Neither | P 3, A 2 (of 5) | +0.40 | 0.80 | **notes stay**: P wins |

Overall, A was first in 10 setups and P in 7.

**Run-level scores** (Langfuse, `*_mean` per repeat):

| Arm | Skill coverage | Distinct competencies | Valid share | Prompt tokens | Retrieval start | Errored items |
|-----|----------------|-----------------------|-------------|---------------|-----------------|---------------|
| A | 0.662 / 0.634 | 3.11 / 3.32 | 0.953 / 0.968 | ~1,070 | none | 2 / 1 |
| P | 0.454 / 0.513 | 3.74 / 3.68 | 0.958 / 0.968 | ~1,610 | ~345 / 355 ms | 0 / 1 |

**What it says.**
- **With a JD, the notes still don't help.** The maintainer's blind ranking confirms the AI judge's U5a verdict (A 6 of 8
  there, A 5 of 7 here). The questions with notes cover more competencies overall (3.7 vs 3.2), but fewer of the JD's
  own skills (skill coverage 0.45–0.51 vs 0.63–0.66), and the ranker preferred the questions that stayed on the JD.
- **Without anything to go on, the notes help a little.** With role and level only, P won 3 of 5.
- **With a résumé, they don't.** On the résumé-only setups P won once, and its questions were *less* varied than A's
  across the two repeats. The résumé apparently gives the interviewer enough to work with.
- **The samples are small.** These are 3–7 setups per group, ranked once by one person. A 2–1 result is one setup
  away from a tie. The change runs (step 9) test whether a different way of using the notes changes these verdicts.

**EC1 check:** the JD group doesn't favour P, so step 9's change runs go ahead.

**Notes fingerprint (EC11): not verified.** Generation runs don't record the corpus fingerprint, and the local database
did not answer when the review tried to compute it (2026-12-04). No notes were ingested during U5n as far as the
session shows, so it is most likely still `754d0f978b7a`, but this is an assumption. To check it, run the retrieval
eval or hash the active chunks once the database is up; if it differs, this sheet's comparison with U5a doesn't hold.

**Comparison file:** `docs/evals/u5n-notes-per-input-vs-baseline.md` (run names, per-repeat scores, margins and the
per-group verdict for the shipped change).

### Change runs (step 9): skipped by the maintainer's decision (2026-12-04)

After the fresh sheet, the maintainer decided: notes off with a job description and/or a résumé, on with neither. The
reason was their goal for those interviews: the job description and résumé are there to focus the interview, and the
notes pulled it away. With that decided, none of the change runs could change a shipped value:
- **J ("JD leads")** could only have kept the notes with a job description, and that case is now off by decision.
- **N** gets exactly A's inputs on the job-description setups (0 notes, the same v5 / v8 prompt) and exactly P's on
  the others, so the fresh sheet already answers it.
- **F (3 notes)** would only tune the neither case, where 6 won. It's a minor question, not worth about 228 calls now.

So the comparison files `u5n-jd-leads-vs-baseline.md`, `u5n-top3-vs-baseline.md` and
`u5n-no-notes-with-jd-vs-baseline.md` were not written. v9 and v10 stay registered as `experiment` versions, never
routed live; the arms J, F and N stay in the eval for a later run.

### Decision (step 10, 2026-12-04)

| Input case | Notes | Why |
|------------|-------|-----|
| With a JD | 0 | blind ranking A 5, P 2 |
| JD + résumé | 0 | follows the JD decision (the check passed, 1–1 on 2 setups) |
| Résumé only | 0 | A 2, P 1, and the notes made the questions less varied (−1.33, margin 1.67) |
| Neither | 6 | P 3, A 2 |

Shipped as `RETRIEVAL_TOP_K_BY_INPUT`, pinned by
`test_the_shipped_counts_turn_the_notes_off_wherever_the_interview_has_a_job_description_or_a_resume`. An interview with
a job description or a résumé now logs `retrieval_skipped:notes_off` and makes no database query or embedding call, so
it starts about 350 ms sooner and each main question's prompt is about 540 tokens shorter (fresh-sheet averages).
`test_with_the_shipped_counts_a_start_with_a_job_description_stores_no_notes_and_calls_no_embedder` checks this
through the start route.

**The retrieval code stays.** Vector mode, the quota merge and the profile query no longer run in production (the
neither case has no query, so it always uses filter mode). They stay because the eval's notes arms use them (P, J, F,
C, D, E all run with `NOTES_ON`, 6 for every case), and turning a case back on is one constant. Their tests now set the
counts themselves instead of relying on the shipped mapping.

### Eval log

| Date | Run | What changed | Versions | Summary | Failures | Decision |
|------|-----|--------------|----------|---------|----------|----------|
| 2026-12-03 | fresh sheet A,P (`20261203-172124`, 2 repeats, 19 setups) | none (baseline) | A: v5 / v8; P: v7 / v8 | skill coverage A 0.662 / 0.634, P 0.454 / 0.513; distinct competencies A 3.11 / 3.32, P 3.74 / 3.68; blind ranking A 10, P 7 of 17 | 3 + 1 provider errors (A's 2 in r1 took both long-history setups off the sheet) | JD: notes not shown; JD + résumé: follows JD; résumé only: notes off; neither: notes stay |
| 2026-12-04 | none (J, F, N skipped) | shipped jd 0, jd_resume 0, resume 0, neither 6 | v5 / v7 / v8 unchanged | n/a | n/a | the maintainer's decision from the fresh sheet; no run could change it |

## 8. Check your understanding

1. Why does a "no notes" decision use a count of 0 instead of a separate on/off flag?
2. Why can a résumé-only interview still end up in filter mode?
3. Why does the JD + résumé group get no keep rule of its own?

<details>
<summary>Answers</summary>

1. One mapping then covers "off", "fewer" and "today", so every decision is one value per case, and the skip is logged
   and traced by the same code path as every other retrieval outcome.
2. Vector mode needs at least one note above the similarity floor; when the résumé's items match nothing well enough,
   retrieval falls back to the seeded filter pick (EC8). The console shows it as `degraded:below_threshold`.
3. It has only 3 setups, too few to decide on its own. It only checks whether the with-JD decision also holds when a
   résumé is added; if not, those interviews keep today's 4 + 2 notes (EC13).

</details>

## 9. Still open

- **Next slice (proposed): use the notes to judge answers, not to pick questions.** Each note is a rubric (what to
  probe, a strong and a weak answer, a follow-up), which suits the follow-up decision and the feedback scoring, and
  neither uses notes today. The principle for every input case: what the candidate gave decides what to ask; the notes
  only help judge the answers, except with neither, where they may also suggest topics.

  | Input case | Who picks the topics (priority order) | Notes while writing questions | Notes after a topic is chosen (one per question) |
  |------------|---------------------------------------|-------------------------------|--------------------------------------------------|
  | JD + résumé | 1. skills both name (verify the claim at the job's level); 2. skills the JD needs that the résumé doesn't show (probe the gap); 3. standout résumé experience relevant to the role | off | set depth for the level, judge the answer, pick the follow-up, ground the feedback |
  | JD only | 1. the JD's must-haves, one per question; 2. its nice-to-haves; 3. the role's core competencies | off | same |
  | Résumé only | 1. skills used in real roles or projects (verify depth); 2. listed skills with no project behind them; 3. the role's core competencies the résumé doesn't show | off | same |
  | Neither | role and level; the notes suggest topics, spread across competencies | on (6) | same |

  How to measure it: the topic order per case with a blind ranking (as U5n); one note per question with `--task
  decide` and `--task feedback`, with and without notes. Fetch the notes for the chosen topics once at the start, so
  answer turns get no extra retrieval latency. **Stop rule:** if the notes don't help judge answers either, keep them
  only for neither interviews, or remove the knowledge base.
- **Note content (U5b) comes after**, once the notes have a job they're proven good at. The most useful addition is
  sharper per-level criteria (junior: names the tool; senior: explains the trade-off). U5a's gap list shows the role and
  level pairs with few or no notes.
- Arm F (3 notes) for the neither case and the "JD leads" prompts v9 / v10 were never run. They're kept in the eval if
  ever needed.
- Multi-skill postings get notes for one skill only (query rewriting); this matters only if notes return for
  job-description interviews.

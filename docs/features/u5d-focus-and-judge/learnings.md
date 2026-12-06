# Learnings: U5d — Focus the questions

Status: built and decided (2026-12-06). Part 1 (notes checked as rubrics at ingest) is done. Part 2 (a topic order per
input case) was decided by the maintainer's blind ranking: **v12 shipped for interviews with a résumé** (with or without a
job description), **v11 not kept** for job-description-only interviews, **neither unchanged**. The third part of the
original slice (notes judging answers) moved to the post-MVP slice **PM1**. The résumé verdict is thin (see section 7).

## 1. Why it exists

U5n (2026-12-04) turned the notes off for interviews that have a job description and/or a résumé, because the notes
competed with what the candidate gave. That left two gaps for the MVP:
1. **Loose topics.** With a job description and/or a résumé, nothing told the interviewer in which order to pick the
   topics, so it could skip the skills the job and the résumé both name, or never probe a gap between them.
2. **Notes not checked as rubrics.** Each note is meant as a rubric, but nothing checked that a section has both a Strong
   and a Weak answer.

## 2. What it is

Plain-words definitions first, then where each lives in Cuewise.

- **Rubric.** A checklist you judge an answer against: what to probe, what a strong answer sounds like, what a weak one
  sounds like. In Cuewise each note section is meant to be one. The ingest check looks for one capitalised `Strong:` (or
  `Strong answers`) and one `Weak:` (or `Weak answers`). In Cuewise: `_STRONG`, `_WEAK` and `_rubric_problems`
  (`app/modules/interviews/utils/interviews_knowledge_utils.py:57`, `:58`, `:221`).
- **Topic order.** The order in which the interviewer picks the topic of each main question, written as a rule in the
  prompt: for example, first the skills the job description and the résumé both name, then the job description's skills
  the résumé doesn't show. In Cuewise it is a few lines in `app/prompts/interviewer_v11.md` (job description only) and
  `interviewer_v12.md` (a résumé), plus their JSON twins `_json.md` for the blocking route.
- **Input case.** What the interview gave: a job description (`jd`), both (`jd_resume`), a résumé only (`resume`) or
  neither. Defined in U5n (`docs/features/u5n-notes-help/learnings.md`).
- **Data variant.** The prompt registry picks the interviewer prompt by what data the call carries: `plain` (no notes, no
  résumé), `notes`, `profile` (a résumé). The variants line up with the input cases: plain = job description only,
  profile = a résumé with or without a job description, notes = neither. That is why a topic order for a case is
  shipped by editing one route (`app/prompts/prompt_registry.json:385`), with no new code.
- **Arm.** One way of writing the interviews that the eval compares with another. U5d adds **S** (what the app sent after
  U5n, pinned to v5 / v7 / v8) and **O** (the same with v11 / v12). In Cuewise: `SHIPPED_BEFORE_U5D` and
  `TOPIC_ORDER_PROMPTS` (`app/modules/interviews/tooling/evals/interviews_rag_evals.py:167`, `:169`), pinned through
  `build_context_manager(stream_plain_version=...)` (`app/modules/interviews/ai/context/interviews_context.py:556`).
- **Blind ranking.** The maintainer ranks the arms' question sets for each setup without knowing which arm wrote which
  (the arm names sit in a separate key file, opened only after ranking). Not an AI judge.
- **Noise margin.** How much a score moves between two repeats of the same run. A difference smaller than it is no
  change.

## 3. When to use it

- The ingest warnings run on every ingest of the notes; read them when you add or edit a note.
- The topic order applies to every **main question** of an interview with a résumé. Follow-ups are unchanged (a test pins
  v11's follow-up rules to v5's).
- The eval arms S and O are for comparing a later change to the interview prompts against what is shipped now:
  `--arms S,O` (see section 6).

## 4. How it works

**Part 1.** `parse_note` calls `_rubric_problems` for each section and adds a reason (never note text) to the warnings it
already returns: no Strong answer, no Weak answer, more than one of either ("looks like two ideas"). Warnings don't stop
ingest. Tests: `tests/modules/interviews/utils/test_note_rubric_warnings.py`. The note guide's commands were fixed too
(`docs/features/knowledge-base-rag/note-guide.md`).

**Part 2, one interview walked through.** A candidate starts an interview with a résumé and a job description. The context
manager sees a profile block and picks the `profile` variant of the stream route, which now routes to `interviewer_v12`.
The prompt tells the writer: skills both name, then the job description's gaps, then standout experience, one topic per
main question. Notes are off (`RETRIEVAL_TOP_K_BY_INPUT` is 0 for this case), so the prompt carries the job description,
the résumé block and the order, nothing else new.

**The eval.** `run_generation` with `--arms S,O` loads the grouped setups without the neither case (`_grouped_for`,
`interviews_rag_evals.py:221`), runs S and O with the shipped note counts (so only the prompt differs), and writes the
blind sheet plus a groups file. `--task ranking` prints a verdict per input case through `topic_order_verdicts`
(`interviews_rag_evals.py:456`): the job-description case alone (strictly more first places, a tie keeps the baseline), the
two résumé cases together (strictly more in the pool and not behind in either, because they share v12).

## 5. What can go wrong

| Risk | How it is handled | Test |
|------|-------------------|------|
| A new prompt changes more than the topic rules | each new prompt is checked line by line against its parent | `test_each_new_prompt_changes_only_the_topic_rules_of_its_parent` |
| The plain prompt is also used for follow-ups | v11's follow-up rules equal v5's | `test_the_topic_order_applies_to_main_questions_only` |
| The JSON twin drifts from the streamed prompt | the order lines must match | `test_the_json_twins_carry_the_same_order_as_their_streamed_prompts` |
| v12 is longer, so a maximum résumé no longer fits | `PROFILE_TOKEN_ALLOWANCE` 1,200 → 1,300 (the measured increase was 1,210) | `test_the_allowance_covers_the_largest_profile_block_and_v12s_extra_rules` |
| A tie or a loss ships the new prompt | verdicts need strictly more first places | `tests/modules/interviews/tooling/evals/test_topic_order_verdict.py` |
| The baseline arm moves when routes change | S is pinned to v5 / v7 / v8 | `test_the_u5d_arms_are_named_after_the_versions_they_send` |
| Too few ranked setups | "no verdict" and a re-run of the left-out setups | `test_too_few_ranked_setups_gives_no_verdict` |

Known and accepted: 30 of the 75 shipped note sections have no Strong or no Weak answer. Fixing them is note content
work (PM1) and would change the corpus fingerprint, so `test_shipped_corpus.py` holds the rubric warnings as a ceiling
of 30 and requires zero other warnings.

## 6. Try it yourself

- Run the note-guide commands (`docs/features/knowledge-base-rag/note-guide.md`) on a note file: they print the rubric
  warnings for it.
- Predict, then check: remove the `Weak:` line from one section of a scratch note and parse it. Expect one warning naming
  the section and "no Weak answer", and the section still ingested.
- Re-run the comparison: `--task generation --arms S,O --repeat 2 --seed <new> --pause-seconds 10 --sheet <file>`, rank,
  then `--task ranking --sheet <file>`. Prediction: with a different seed the résumé verdict can flip, because it rests
  on 5 setups.

## 7. What surprised me / measurements

Run 2026-12-06, model `gemini-3.5-flash-lite`, 14 setups, 2 repeats, seed 2613, pause 10 s. Full tables, run names and
noise margins: `docs/evals/u5d-topic-order-vs-baseline.md`.

- **Keyword scores don't separate the arms.** Skill coverage S 0.600 / 0.631 vs O 0.662 / 0.638; distinct competencies
  S 4.14 / 3.29 vs O 3.29 / 3.64. Both differences are inside the 0.18–0.28 spread earlier generation runs showed.
- **Blind ranking (repeat 1, 13 of 14 setups; `long-history-backend-senior+resume` is not on the sheet):** job description
  only S 5, O 3 (v5 kept); JD + résumé S 1, O 1; résumé only S 1, O 2; the two résumé cases together O 3, S 2, not
  behind in either, so v12 shipped under the rule fixed before ranking.
- **The résumé verdict is thin:** one setup ranked the other way would have tied it, and a tie keeps v8. It shipped
  because the rule was fixed in advance and v12 is not behind. More résumé setups would settle it.
- **The cost is prompt tokens:** about +89 per question over the 14 setups (the mean includes v11 setups, which did not
  ship), which also pushed one existing allowance test over its limit by 10 tokens.
- **A routing change reaches more than the new prompt:** 21 tests and the older eval arms (D, E, P) hard-coded v8 as "the
  profile prompt", so shipping v12 changed them. The baseline arm S is pinned so it stays the reference.
- **The review found a cost the ranking could not show (2026-12-06).** Checking the JSON twin (`--arms C,D --blocking`,
  run `20261206-105258`) gave a clean result for the format (68 of 68 questions valid, coverage and mention share inside
  the earlier v8_json range), but flagged 3 presumption phrases on one setup. Re-reading the U5d S/O outputs with the same
  check showed v12 does it on the streamed route too: 0 hits for v8 and 2 for v12 on the résumé setups, the same setup in
  both repeats ("In the refunds service you built, …" where the prompt asks for "a project you listed"). The S/O run
  never computed résumé metrics, so the blind ranking was the only measure, and it does not see a phrasing rule. This is
  review finding R6 in `task.md`.

### Eval log

| Date | Run | What changed | Versions | Summary | Failures | Decision |
|------|-----|--------------|----------|---------|----------|----------|
| 2026-12-06 | S vs O (`20261206-073830`, 2 repeats, 14 setups) | topic order | S: v5 / v8; O: v11 / v12 | skill coverage S 0.600 / 0.631, O 0.662 / 0.638; distinct competencies S 4.14 / 3.29, O 3.29 / 3.64; blind ranking JD S 5–O 3, résumés O 3–S 2 | provider errors S 1 / 1, O 1 / 0; one JD + résumé setup left the sheet | JD only keeps v5; v12 shipped for both résumé cases |
| 2026-12-06 | C vs D, blocking (`20261206-105258`, 2 repeats, 7 setups) | none (checks `interviewer_v12_json`) | C: v7_json; D: v12_json | valid 64 / 68 (C), 68 / 68 (D); skill coverage C 0.70, D 0.57; profile-only mention share D 0.19; prompt tokens C 1,521, D 1,941 | presumption flags D 3 on one setup (C 0); 4 invalid replies in C | JSON twin works; presumption wording opened as R6 |
| 2026-12-06 | S vs O vs R (`20261206-121054`, 2 repeats, 6 résumé setups, 5 ranked) | stricter "you listed" rule (v13) | S: v8; O: v12; R: v13 | valid 62 / 64, 64 / 64, 61 / 64; skill coverage 0.67 / 0.46 / 0.70; presumption flags 1 / 2 / 0; blind first places 2 / 1 / 2 | an earlier attempt (`20261206-113753`) lost repeat 2 to 429 rate limits and is not used; one setup left off the sheet (an arm failed) | v13 does not beat S or O on the ranking rule (tie, JD + résumé behind); stays experiment; v12 stays shipped |

## 8. Check your understanding

1. Why were JD + résumé and résumé only decided together, but job description only on its own?
2. Why is S pinned to v5 / v7 / v8 instead of following the routes?
3. Why does a tie in the ranking not ship the new prompt?

<details>
<summary>Answers</summary>

1. The registry picks a prompt per data variant, and both résumé cases use the `profile` variant, so they share v12;
   shipping it for one ships it for both. Job description only uses the `plain` variant, which is also v5 for follow-ups.
2. S is the baseline of the comparison. If it followed the routes, shipping v12 would turn S into O and a re-run could
   no longer show whether the order helps.
3. Evidence has to beat the shipped behaviour, not match it; a prompt that only ties adds length (about +89 tokens per
   question here) for no shown gain.

</details>

## 9. Still open

- **PM1 (post-MVP): notes that judge answers.** Moved out of this slice: one note per main question for the follow-up
  decision and the feedback scoring, with its migration, background lookup, new prompts and about 40 labelled eval cases.
  Its settled design is in `plan.md`, section "Moved to PM1", and in `docs/ai-engineering-upgrade-path.md`. It also owns
  the 30 note sections without a Strong or Weak answer, and the stop rule for the knowledge base.
- **The résumé verdict:** thin (3 against 2). A larger résumé setup set would settle it; until then v12 stays.
- **`interviewer_v12_json`** (blocking route) was not ranked on its own; it only differs in reply format.
- **AI restructure follow-ups F1–F6** (`docs/features/ai-module-restructure/task.md`) are untouched; F5 stays for later.

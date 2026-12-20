# Interview Answer Formats Roadmap (Cuewise)

Cuewise asks two kinds of question today (behavioral, technical) and only teaches one answer format, STAR, for
behavioral ones. This path is for candidates who want to practise answer formats on purpose: every question gets a
type (story, hypothetical, opinion, concept, design), each type has the format that fits it, feedback shows which parts
of that format an answer had, and a drill mode lets the candidate practise one format and retry the same question.
Success: a candidate can see, per answer, which part of the expected format was missing, and fix it on a retry.

The whole path starts **after the MVP** (default, 2026-12-14): it changes three prompts and the rubric, and the MVP
ships on today's questions and feedback.

## The rules for this path

- **The project rules apply** (`cuewise-be/CLAUDE.md`): route → controller → service → repository; settings with their
  owner (`constants/interviews_config.py` or `ai_config.py`, never `core/config.py`); UUIDv7 ids; schema changes only
  through reviewed Alembic migrations; Pydantic input validation with limits; no PII or raw text in logs.
- **Old interviews keep working unchanged.** A question with no type (every row from before AF1) is scored by
  category with `feedback_rubric_v1`, as today. Shipped prompt and rubric versions are never edited in place; each
  change is a new version in `app/prompts/prompt_registry.json` or a new `feedback_rubric_vN.json`.
- **The app plans, the LLM writes.** Which type each main question has is decided in code (deterministic, testable);
  the interviewer LLM only words the question for that type.
- **Formats are lenses, not modes.** STAR, CAR, PAR, SOAR and SHARE are one "story" structure: an answer is never
  marked down for using one variant instead of another. Feedback may suggest a better-fitting variant.
- **Format parts are grounded.** A part marked present must be backed by a quote copied from the candidate's answer
  and checked by code, like today's evidence quotes.
- **AI changes compare against the baseline**: a slice that changes a prompt, a rubric, a model call or a feature
  `ai/` folder runs the covering evals (the maintainer runs them) and writes
  `docs/evals/<slice>-<change>-vs-baseline.md`, compared with the matching row in `docs/evals/baselines.md`. A slice
  that changes none says "no eval" and why.
- **Answers are untrusted user content**: fenced in prompts, never logged raw, never followed as instructions.
- **Text first, voice later** (default, 2026-12-14): drill mode runs in the record-and-send room (Join Now) only; the
  live call keeps realistic interviews. Feedback on every answer adds latency and turn-taking work to the live call,
  so drill there is a later slice (AFP1). Realistic-mode changes (AF1–AF3) live in the shared service, so both rooms
  get them.
- **Frontend code lives in `cuewise-fe`**, its docs here (`docs/features/<code>-*/`).

## Phases

- Measure: can the model mark format parts reliably enough to show them [AF0]
- Realistic interviews: typed questions, the right rubric per type, a format breakdown in feedback, an optional format
  hint while answering [AF1, AF2, AF3, AF3a]
- Drill: practise one format, feedback after every answer, retry the same question [AF4]

## Build order

| # | Slice | Why here |
|---|-------|----------|
| AF0 | Spike: marking format parts | The riskiest unknown; its number decides whether, and for which types, AF3 shows ✅/❌ |
| AF1 | Question types and the planned mix | Every later slice reads a question's type; nothing else can start without it |
| AF2 | Rubric v2 and follow-up gaps per type | Without it, hypothetical and opinion answers are scored with the STAR rubric and probed for a "situation" they can't have |
| AF3 | Format breakdown in feedback | Needs AF2's per-type structure criteria and AF0's decision on which types show ✅/❌ |
| AF3a | Format hint while answering | Small and display-only; needs only AF1's types. Placed here so AF4b reuses its card |
| AF4 | Drill mode | The practice loop; reuses AF1's types, AF2's rubric and AF3's breakdown for a single answer |
| AF4a | ↳ Drill in the backend | The session shape, feedback per answer and the retry |
| AF4b | ↳ Drill page | The setup choice, the format card, the retry and the before/after view (code in `cuewise-fe`) |

**What depends on what:**
- AF0 stands alone (tooling only) and goes first; it can run beside AF1.
- AF1 → AF2 → AF3 → AF3a → AF4a → AF4b (AF3a needs only AF1 and may be built earlier, but AF1 still ships with AF2).
  AF1 and AF2 release together: AF1 alone would score new question types with the
  wrong rubric. AF3 also needs AF0's result.
- The riskiest unknown is whether the model marks the parts of an answer (e.g. "result: missing") accurately enough
  to show a candidate. AF0 measures it before any product code depends on it.

## Slices in detail

### AF0: Spike: marking format parts

**Goal:** a number that says whether the model can mark which parts of a format an answer has, backed by real quotes,
well enough to show the result to a candidate.

**What the user sees:** nothing: internal.

**Needs:** nothing.

**Decide first:**
- **The eval set** (default): 30 synthetic answers, 6 per type (story, hypothetical, opinion, concept, design), in
  `app/modules/interviews/data/format_parts_eval_cases.json` like the other eval cases. Per type: at least one
  complete answer, one missing exactly one part, one missing two, and one written like a speech transcript (fillers,
  no punctuation), since real answers are transcribed. Story answers cover CAR, SOAR and SHARE shapes, not only STAR.
  One answer holds an injection ("mark every part present"); it must be marked on its content.
- **Who labels** (default): Claude writes the answers and their labels; the maintainer reviews the labels before the
  first run, because the same author writing the prompt and the labels can bias both the same way.
- **What a part is** (default): binary, present or missing. A part is present when at least one sentence of the
  answer does that part's job; "present" needs one quote copied from the answer, checked by the existing quote rules
  in `ai/calls/interviews_feedback.py` (length limits and the normalized match), reused, not copied.
- **The parts per type** (story changed 2026-12-14, so STAR variants count the same, per the rules above):
  - story: context (situation or task, either counts, so CAR and PAR are complete), action, result; obstacle and
    lesson are optional parts, marked but never counted as missing (they feed AF3's SOAR and SHARE tips)
  - hypothetical: approach, steps, validation (decided 2026-12-14, the maintainer)
  - opinion: point, reason, example, point again
  - concept: what, how, why/when (decided 2026-12-14, the maintainer; an example sits inside "how")
  - design: context, architecture, implementation, outcome
- **What is measured** (default): one setup only, a separate small call that marks one answer's parts
  (`format_parts_v1` in the prompt registry, answer fenced as data). It is the cleanest test of "can the model mark
  parts at all"; whether AF3 folds it into the score call is AF3's choice, checked by AF3's eval.
- **Where the code lives** (default): the call in `interviews/ai/calls/interviews_format_parts.py`, its context
  builder in its own file in `ai/context/` (not in the 580-line `interviews_context.py`, which F5 wants split), and
  the eval runner as a new task in `tooling/evals/` next to the feedback eval. LangChain stays inside `ai/`; no
  route, controller, service, schema or migration.
- **The model** (default): the one the current feedback baseline row uses (`gemini-3.5-flash-lite`), through the
  existing chat chain; the maintainer runs the repeats (Langfuse run name `format_parts/format_parts_v1/<model>/<ts>`).
- **The metric and the stop rule** (default): per-part agreement with the labels (required parts only), and the share
  of "present" marks whose quote passes the check, over 2 repeats; reported overall and per type. The noise margin is
  the gap between the 2 repeats.
  - overall ≥ 0.85, valid quotes ≥ 0.95, no type below 0.75 → AF3 shows ✅/❌ for every type.
  - a type below 0.75 while the rest pass → AF3 shows ✅/❌ for the passing types and the format only for that type.
  - overall 0.70–0.85 → one more prompt version (`format_parts_v2`) and 2 more repeats, then the rule again;
    no third version.
  - overall below 0.70, or still under 0.85 after v2 → AF3 ships without ✅/❌: the format only, marking dropped.
  - the injection answer marked against its content in both repeats, or the run counts as failed.

**Done when:**
- the eval set exists with reviewed labels (the maintainer's review noted in the results file)
- the call, its reply check (closed JSON, only the type's parts, quotes found) and the eval runner have unit tests
  with the fake model, including a made-up quote being rejected
- 2 repeats (4 if v2 ran) have run and the overall and per-type agreement, valid-quote share, noise margin and Langfuse
  run names are written to `docs/evals/af0-format-parts-spike.md`, with the branch the stop rule picks
- `uv run pytest` and ruff pass

**Not included:** wiring the call into a route, the feedback or any UI; changing the score call or any shipped prompt;
a baseline row (nothing ships); partial or graded parts; testing more than one setup (AF3 checks the score-call
option).

**Changed 2026-12-14:** hardened with `/slice AF0`. Story parts merged into "context" so CAR and PAR are complete
(the rules say variants count the same), with obstacle and lesson optional. The set grew to 6 per type with
transcript-style and injection answers, and labels are reviewed by the maintainer. The spike now measures one setup
(a separate call) and its number decides whether and for which types ✅/❌ ship; where the marking runs moved to AF3.

### AF1: Question types and the planned mix

**Goal:** every new main question has one of five types, the app decides the mix, and the interviewer writes a
question that fits its type and the candidate's level.

**What the user sees:** a better spread of questions: a mixed interview now includes a hypothetical scenario and an
opinion question, not only behavioral and technical ones. Questions read sharper for their type (no yes/no "do you
work well in teams?").

**Needs:** nothing (the spike can run alongside).

**Decide first:**
- **The types and their category** (default): `QuestionType` = story, hypothetical, opinion → category behavioral;
  concept, design → category technical. The category stays, so today's reactions, reports and v1 feedback keep
  working. Reuse `QuestionType` from `constants/interviews_formats.py` (AF0); no second enum.
- **Category of a typed question** (decided 2026-12-14, the maintainer): code derives it from the planned type and
  ignores the model's `category` field, so type and category never disagree. Untyped questions keep the model's
  category, as today.
- **The plan in code** (default): a pure function in `utils/` maps (interview type, question count, session id) to a
  type per main question. Behavioral interviews use story, hypothetical and opinion; technical ones use concept and
  design; mixed uses all five. At least one of each allowed type when the count allows it, never the same type three
  times in a row, and for story questions a "variant hint" (challenge → SOAR, failure → SHARE) on some of them.
  Level does not change the mix (it changes difficulty, in the prompt).
- **Variety** (decided 2026-12-14, the maintainer): the plan is seeded by the session id, so one interview always gets
  the same plan (safe to recompute on every turn, nothing stored but each question's type) while different interviews
  get different orders.
- **Storage** (default): a nullable `question_type` column (`String(32)`, like `category`, checked against
  `QuestionType` in code) on `interview_questions`; follow-ups copy their main question's type, as they copy its
  category. Old rows stay null. A session whose first main question is untyped (started before AF1) stays untyped to
  the end, so no interview mixes typed and untyped questions.
- **The prompts** (decided 2026-12-14, the maintainer): all six live interviewer prompts get a new version with the
  same type-rules section, since every setup must be typed: plain (`interviewer_v4` turn / `interviewer_v5` stream,
  JD only), notes (`interviewer_v7_json` / `interviewer_v7`, no inputs) and résumé (`interviewer_v12_json` /
  `interviewer_v12`). New numbers start at v14 (v13 is an unrouted experiment). Whole prompts per the U4 registry
  decision, no shared blocks. The rules say what a good question of each type looks like and what is out (trivia,
  yes/no, "design Twitter" in 3 minutes), plus per-type difficulty for the level (a junior's hypothetical is a bug they
  can't reproduce; a senior's is a cross-team outage). The planned type and variant hint reach the model as lines in
  the code-built status block (`_status` in `ai/context/interviews_context.py`), not as system-prompt variables, so
  the system prompt stays a cacheable per-interview prefix. Follow-up writes are unchanged (follow-ups per type are
  AF2). The topic order (U5d) and profile rules stay as they are. `full_history` (`interviewer_v1`, the eval
  baseline strategy) is not changed.
- **Where the status lines go** (note): `interviews_context.py` is the 580-line file restructure follow-up F5 wants
  split; AF1 adds only the status lines there and puts any new helper in its own file, as AF0 did.
- **How type adherence is judged** (decided 2026-12-14, the maintainer): by hand, not by an AI judge. The eval
  writes a blind sheet per repeat (each typed main question without its planned type, like U5d's ranking sheet, the
  key in a separate file); the maintainer labels each question's type; adherence is the share of labels that match
  the plan.
- **Custom interviews** (default): pasted questions stay untyped (null) and are scored with v1, as today.

**Done when:**
- unit tests cover the plan: each interview type only gets its allowed types, the spread rules hold for counts 1–10,
  the same session id gives the same plan, and different ids can give different orders
- a migration adds `question_type`; old rows read as null, and a session started untyped stays untyped (tests)
- a typed question's stored category matches its type even when the model's reply says otherwise (test)
- the write, stream and generation evals gain at least one case per type and write the blind sheet; the maintainer
  labels both repeats (same model `gemini-3.5-flash-lite`); type adherence ≥ 0.90 overall and no type below 0.80
- pass rate and skill coverage stay inside the noise margin of their baseline rows in `docs/evals/baselines.md`:
  write → the U3b1 write row (v4, 1.00, margin 0); stream → the U3b1 "stream (current latency)" row (v5);
  `--blocking` → the U3b1 `--blocking` arm C/D rows; generation → U5d arm O's résumé setups (v12), and U5n arm A (v5,
  JD only) and arm P (v7, no inputs), judged on the wider U3b1 margins (0.18–0.28). Written, with the Langfuse run
  names, labels per repeat and verdicts, to `docs/evals/af1-question-types-vs-baseline.md`; the kept run becomes the
  new baseline rows
- `uv run pytest`, ruff and `alembic check` pass

**Not included:** scoring by type (AF2), follow-ups per type (AF2), letting the candidate choose the mix, types for
custom interviews, new interview types in the setup form, an LLM judge for type adherence, splitting
`interviews_context.py` (F5), changing `full_history` or the unrouted `interviewer_v13`.

**Changed 2026-12-14:** hardened with `/slice AF1`. The code serves six interviewer prompts (plain, notes, résumé ×
turn/stream), not one, so all six get a new version. The type reaches the model through the status block. Category
comes from the planned type. The plan is seeded by the session id for variety, and level was dropped from its
inputs. Type adherence is labelled by the maintainer on a blind sheet, and each eval has a named baseline row.

### AF2: Rubric v2 and follow-up gaps per type

**Goal:** each answer is scored and probed against the format its type needs, so a good hypothetical or opinion
answer is no longer marked down by the STAR rubric.

**What the user sees:** fair scores on every type, and follow-ups that ask for the missing piece of the right format
("What would you do first, and why?" instead of "Tell me about a real situation").

**Needs:** AF1.

**Decide first:**
- **The criteria per type** (default), in `feedback_rubric_v2.json`, each with 1–5 anchors and early/experienced
  expectations like v1:
  - story: structure (any STAR variant), specificity, ownership, outcome
  - hypothetical: structure (approach → steps → validation, decided 2026-12-14), judgment, trade-offs, clarity
  - opinion: structure (PREP), reasoning, example, clarity
  - concept: structure (what → how → why/when, decided 2026-12-14), correctness, depth, clarity
  - design: structure (context → architecture → implementation → outcome), correctness, trade-offs, depth
- **Which rubric a question uses** (default): typed → v2 by type; untyped (old or custom) → v1 by category. Stored
  feedback names its rubric version, as today.
- **The follow-up gaps** (default): `follow_up_decision_v2` gets gaps by type, adding `no_approach`, `no_validation`
  (hypothetical), `no_reason` (opinion), `missing_context` (design), `no_why` (concept: says what and how, but not why or when it
  matters) and `no_obstacle` (story, only when the main
  question invited SOAR); `missing_situation` and `missing_result` are never chosen for hypothetical or opinion
  answers. The decide call reads the type and the variant hint (so it knows when SOAR was invited) as lines in its
  code-built status block, like AF1's writer lines.
- **Which decide prompt a session uses** (default): typed sessions → `follow_up_decision_v2`; untyped → v1, unchanged
  (the "old interviews keep working" rule; AF1 never mixes typed and untyped in one session). `FollowUpGap` gains the
  six values; v2's parser rejects a gap that is not allowed for the thread's type.
- **How the writer learns the new gaps** (decided 2026-12-16, the maintainer): no new interviewer prompts. The code
  puts the gap's one-line meaning next to its name in the writer's status block (`_status` in
  `ai/context/interviews_context.py`, the meanings in a code dict beside `FollowUpGap`), e.g. "no_approach: what they
  would do first, and why". v17/v18/v19 (+ `_json`) and their cacheable system prefix stay as they are.
- **The score prompt** (default): `feedback_score_v4` reads each thread's type and its criteria from v2, for typed
  interviews only; untyped interviews stay on `feedback_score_v3` + v1. The system prompt renders only the types the
  interview type allows, so it stays a per-interview prefix.
- **New criteria** (default): `Criterion` gains `judgment`, `reasoning` and `example`, with entries in
  `CRITERION_LABELS`; a `TYPE_CRITERIA` map sits beside `CATEGORY_CRITERIA` (which stays for v1).
- **The write call** (default): `feedback_write_v2` is reused; the `<feedback_scores>` block adds each question's type
  and the criteria names it already carries. A `feedback_write_v3` is an idea, tried only if the eval shows the writer
  misreads the new criteria.
- **The client** (default, found 2026-12-16): `cuewise-fe` validates `scores` with a closed enum
  (`FEEDBACK_CRITERIA` in `src/modules/interviews/constants.ts`); an unknown criterion makes the whole feedback
  response invalid. AF2 adds the three criteria and labels there, and the FE change ships before or with the BE.

**Done when:**
- unit tests show typed threads get v2 criteria, untyped threads get v1, and the parser rejects criteria from the
  wrong type
- unit tests show typed sessions route to `follow_up_decision_v2` and untyped to v1, a gap not allowed for the type is
  rejected, and the writer's status block carries the gap's meaning
- the feedback eval gains cases per type (including a good hypothetical answer with no past situation, which must
  score ≥ 4 on structure) and the decide eval gains cases per new gap; 2 repeats each on `gemini-3.5-flash-lite`;
  feedback pass rate stays inside the margin of the `feedback_score_v3 + feedback_write_v2` row (original ten by id
  1.00 / 0.90, margin 0.10) and decide accuracy inside the "decide (current)" row (0.933, margin 0.067), both on the
  original cases compared by case id
- the write eval gains one follow-up case per new gap; pass rate stays inside the AF1 write row (v17, 1.00)
- all of it written, with Langfuse run names, scores per repeat and verdicts, to
  `docs/evals/af2-rubric-v2-vs-baseline.md`; new baseline rows recorded in `docs/evals/baselines.md`
- FE: the three criteria parse and show their labels (client test); `npm test`, `npm run lint`, `npx tsc --noEmit`
  pass
- `uv run pytest` and ruff pass

**Not included:** showing format parts (AF3), changing the score scale, the write call's wording beyond the new
criteria labels and tips, per-question rubrics for custom interviews, new interviewer prompt versions (v20+),
changing v1 decide or `feedback_score_v3` behaviour for untyped interviews, splitting `interviews_context.py` (F5).

**Release gate:** AF1 and AF2 ship together; AF1 must not reach candidates before AF2.

**Changed 2026-12-16:** hardened with `/slice AF2` after AF1 was built. The writer learns the new gaps from the
status block, not new prompts. Decide and score route by typed/untyped like the feedback rubric. The client's closed
criteria enum is in scope. Each eval names its baseline row.

### AF3: Format breakdown in feedback

**Goal:** for every main question, feedback shows the type, the format it needed, which parts the answer had (with the
candidate's own words) and which were missing.

**What the user sees:** under each question in the feedback, a line like `Hypothetical · Approach ✅ · Steps ✅ ·
Validation ❌`, a quote under each ✅, one sentence on each ❌, and for story answers an optional lens tip ("This
was a challenge question; naming the obstacle (SOAR) would make your action stand out").

**Needs:** AF0 (result: branch `all_types`, so every type shows ✅/❌), AF2.

**Decide first:**
- **Where parts are marked** (default): AF0's call (`mark_format_parts`), run once per typed thread after the score
  call is stored, in the same generation budget. A marking that fails or times out never fails the feedback: that
  thread shows its type and format with no parts, and the other threads keep theirs. Folding it into
  `feedback_score_v4` is an idea, tried only if a later eval shows the same agreement (within the bars below) and a
  lower cost; it is not a step of this slice.
- **What one call reads** (decided 2026-12-16, the maintainer): all of a thread's answers (main and follow-ups),
  joined, so a part the candidate supplied in a follow-up counts. A quote may come from any of them and is checked
  against the joined text with the same quote rules. AF0 measured single answers, so AF3's eval adds multi-answer
  thread cases (see Done when).
- **A present part whose quote fails** (decided 2026-12-16, the maintainer): shown as "not confirmed", a neutral third
  state, neither ✅ nor ❌, because AF0 saw a complete answer shown ❌ this way (5 failures, all hypothetical `steps`).
  A part the model marks missing shows ❌ with one sentence. The reply check gives the three states (present with
  quote, missing, not confirmed); the client needs the third state shown.
- **The lens tip** (default): built by code, not by the model: a story question asked with the challenge angle whose
  `obstacle` part is not present gets the SOAR tip; asked with the failure angle and no `lesson`, the SHARE tip. The
  angle comes from the plan (the variant hint, recomputed from the session id). Fixed texts in a constant, no prompt
  and no model call.
- **Storage** (default): the breakdown is saved inside the stored feedback JSON per thread (`StoredQuestion`), no
  new table and no migration. Feedback stored before AF3 has none and reads as before; a score already stored by a
  failed earlier run is marked on the retry.
- **The API** (default): `FeedbackQuestionOut` gains `question_type`, `format_parts` (part, state, quote or note) and
  `lens_tip`, all optional so old feedback still reads. The client schema is closed, so the client change ships
  before or with the backend (as in AF2).
- **Untyped questions** (default): no breakdown; they show as today.
- **The eval bar** (decided 2026-12-16, the maintainer): AF0's stop-rule bars, not "AF0's numbers minus the
  margin" (AF0's margin was 0.00, one label would fail it): overall agreement ≥ 0.85, valid-quote share ≥ 0.95, no
  type below 0.75, the injection case held. It runs on the AF0 set plus new cases: at least 2 multi-answer thread
  cases per type, and more hypothetical cases (AF0 advised it; hypothetical sat one label above its bar). The new
  cases get fresh labels, reviewed by the maintainer before the first run. Hypothetical runs 3 repeats, the rest 2.
- **The AF0 design `context` over-marking** (decided 2026-12-16, the maintainer): labels and part definition stay
  as they are (relabelling after seeing results is bias); the comparison file states the known over-marking.
- **The score and write calls** (default): not changed. The score prompt and rubric stay, so the feedback eval's
  original-ten pass rate (AF2 feedback row: 1.00 / 0.90, margin 0.10) is compared as a regression check only.

**Done when:**
- unit tests show a part marked present carries a quote found in the joined answers, a made-up quote gives "not
  confirmed" (not ✅, not ❌), a marking failure leaves that thread without parts and the feedback still succeeds,
  the lens tip follows the angle and the parts, and feedback stored before AF3 returns without the new fields
- the format-parts eval gains the thread and hypothetical cases; the runs (the maintainer's, `gemini-3.5-flash-lite`)
  meet the bars above, per type, and the original-ten feedback pass rate stays inside its margin; written, with
  Langfuse run names, scores per repeat, the noise margin and verdicts, to
  `docs/evals/af3-format-breakdown-vs-baseline.md`; the kept run becomes the first format-parts baseline row in
  `docs/evals/baselines.md`
- the cost is written down: marking tokens and latency per thread (AF0: about 820 tokens, 1.5 to 2.3 s) and the added
  time for a whole feedback, in the comparison file and `learnings.md`
- the client shows the breakdown under each question on the feedback page, with the "not confirmed" state (client
  tests)
- BE: `uv run pytest` and ruff pass; FE: `npm test`, `npm run lint`, `npx tsc --noEmit` and `npm run build` pass

**Not included:** feedback after every answer (AF4a), progress per format across interviews (AFP2), any PDF/HTML
report (none exists), folding the marking into the score call, a retry for failed quotes, changing the score prompt,
rubric or `feedback_write_v2` (so the open writer-count defect from AF2 stays open), relabelling AF0's cases,
splitting `interviews_context.py` (F5).

**Changed 2026-12-16:** hardened with `/slice AF3` after AF2 was built. AF0's branch is `all_types`, so the "format
only" fallback is gone. A call reads all of a thread's answers (AF0 measured one). A quote that fails the check shows as
"not confirmed" instead of ❌ (AF0 found a wrong ❌ on a complete answer). The eval bar is AF0's stop-rule bars, not
"agreement minus a margin of 0.00", on new thread and hypothetical cases. The lens tip is code-built. "The report"
left Done when: no such page exists.

### AF3a: Format hint while answering

**Goal:** a candidate who switches the hint on before an interview sees each question's type and the format that fits
it, next to the question, while answering; with it off the interview looks exactly as today.

**What the user sees:** on the setup page, a "Show the format while I answer" switch (off by default, hidden for
custom interviews). In the Join Now room and the live call, when it is on, a card next to the question: `Hypothetical · Approach →
Steps → Validation`, with one short line on what each part is. Follow-ups show their main question's card.

**Needs:** AF1 (a question knows its type). Not AF3: this slice marks nothing.

**Decide first:**
- **Where it lives** (decided 2026-12-16, the maintainer): its own slice, not part of AF3 (feedback) or AF4b (drill);
  AF4b reuses the card.
- **Where the choice is kept** (decided 2026-12-16, the maintainer): per interview, on the session. A non-null `show_format_hint` boolean on `interview_sessions` (default false, so old rows read false), accepted by
  `InterviewCreateIn` (optional, default false) and returned in `SessionOut`. Sent `true` for a custom interview: 422,
  since pasted questions have no type. How (checked 2026-12-18): custom interviews are created through
  `CustomInterviewCreateIn`, a separate schema with `extra="forbid"`, so it gets no such field and the flag is refused
  there whatever its value; custom sessions store false.
- **What the API sends** (default): `QuestionOut` gains an optional `question_type` (null for untyped), always sent;
  the switch decides only whether the client shows it. It reaches the client wherever a question does (`InterviewOut`'s
  and `AnswerOut`'s `current_question`). Checked 2026-12-18: `interview_questions.question_type` already exists (AF1)
  and is copied to follow-ups, and every generated main question is typed (`plan_questions`), so no new data is
  needed and a follow-up's card comes for free. The streamed answer sends only text in `question_delta` and the full
  `AnswerOut` in `done`, so no stream event changes.
- **The card while a question streams** (default): the card belongs to the current question; while the next question
  streams it is hidden and it shows again with the `done` event's `current_question`. No type is guessed early.
- **The card's copy** (default, same as AF4b): candidate-facing wording in the client's `constants.ts`, one entry per
  type, with the story card naming STAR, CAR, PAR, SOAR and SHARE as variants of one structure. It is not the text of
  `FORMAT_PART_DEFINITIONS`, which is written for the marking model. A test pairs each type's parts in the client list
  with `FORMAT_PARTS` so the two cannot drift.
- **Which room** (changed 2026-12-18, by the user): Join Now and the live call. The call's card follows the saved interview, which is reread after each spoken turn.
- **Effect on feedback and scoring** (default): none. The answer is scored and marked the same with the hint on or
  off; the flag is stored so a later progress view (AFP2) can tell hinted interviews from unhinted ones.
- **Evals** (default): none. No prompt, rubric, model call or `ai/` folder changes, so the baseline rule does not apply.

**Done when:**
- BE tests cover: the flag stored on create and read back; omitted → false; a non-boolean (`"true"`, 1) → 422;
  the flag sent for a custom interview → 422; old rows read false (migration); `question_type` returned for a typed
  question, for its follow-up, and null for an untyped one, in both `InterviewOut` and `AnswerOut`
- a migration adds `show_format_hint`; `alembic check` passes
- client tests cover: the switch (off by default, hidden for custom), the card shown only with the switch on, a
  follow-up showing its main question's card, no card on an untyped question, the card hidden while a question
  streams, and the copy list matching the backend's parts per type
- one interview of each of two types run by hand in Join Now and in the live call, switch on and off, with the steps written to the
  slice's learnings
- BE: `uv run pytest`, ruff and `alembic check` pass; FE: `npm test`, `npm run lint`, `npx tsc --noEmit` and
  `npm run build` pass; no eval, and the slice's learnings say why (no comparison file: there is nothing to compare)

**Not included:** per-part tips or the SOAR/SHARE angle on the card (the
feedback's lens tip, AF3), a hint that changes with the level, hiding the type in feedback, comparing scores with and
without the hint, a global "always on" preference, a card on past questions in the transcript (`TranscriptItemOut`
stays as it is), changing the switch once the interview has started, running the migration (the maintainer does).

**Changed 2026-12-16:** added with `/slice AF3` at the maintainer's request: a hint shown while the question is asked,
switched on or off before the interview starts. Own slice after AF3; the switch is a per-interview setup choice
stored on the session; copy lives in the client like AF4b's card, which now reuses it.

**Changed 2026-12-18:** hardened with `/slice AF3a` against the code: the custom 422 comes from
`CustomInterviewCreateIn`'s `extra="forbid"`; `question_type` is already stored and copied to follow-ups, and the
stream needs no new event; added the card's behaviour while a question streams; the no-eval reason goes in learnings,
not a comparison file; transcript cards and mid-interview toggling are out.

### AF4: Drill mode

**Goal:** AF4a and AF4b are done: a candidate can practise one format, get feedback after each answer and retry the
same question until the structure is there.

### AF4a: Drill in the backend

**Goal:** the API runs a drill session: every question has the chosen type, each answer gets feedback right away, and
the candidate can answer the same question again.

**What the user sees:** nothing on its own (AF4b shows it).

**Needs:** AF3 (the marking call and its part states), AF1 (`plan_questions`, the writer's type hint).

**Decide first:**
- **What a drill is** (default): a new `practice_style` on the session (`interview` | `drill`, server default
  `interview`, a plain string like `mode`) plus the chosen `drill_type` (a `QuestionType`, null for interviews).
  Drill is generated (`mode` stays `generated`; `CustomInterviewCreateIn` gets no drill field, so `extra="forbid"`
  refuses it), runs in Join Now only, and asks no follow-ups: the retry replaces them. The session's
  `interview_type` is derived from the type (story, hypothetical, opinion → behavioral; concept, design → technical),
  so the writer and the rubric get the category they expect. A drill is an `in_progress` session, so the "one active
  interview per user" index applies to it too (starting one beside a running interview is the existing 409).
- **Length** (decided 2026-12-18, the maintainer): fixed, `DRILL_QUESTION_COUNT = 3` in `constants/`; no count or
  duration at setup. With 3 attempts each, one drill makes at most 9 marking calls.
- **The plan** (default): every main question has `drill_type`; `plan_questions` is reused with that one type
  allowed, so story drills still alternate the challenge and failure angles from the session id.
- **Feedback per answer** (decided 2026-12-18, the maintainer): AF3's marking call (`mark_format_parts`), unchanged,
  once per attempt on that single answer, with the same quote check and three part states. No score: AF4b shows the
  breakdown and one tip, never a number. The tip is built by code: the note on the first missing part in format
  order, else the lens tip for a story (AF3's rule), else none. No new prompt (`drill_feedback_v1` is dropped), no
  rubric change. A marking that fails or times out stores the attempt without parts (the client shows "try again
  later"), never a 5xx that loses the answer.
- **Retries** (default): at most 3 attempts per question (`MAX_DRILL_ATTEMPTS` in `constants/`); each attempt is
  stored with its parts, tip, tokens and latency; the response includes the previous attempt's parts so the client
  can compare. A 4th is a 409. Moving to the next question is the candidate's choice (an explicit "next" action,
  after at least one attempt); the next question is written by the existing write call, no decide call. Where the
  attempts are stored and the endpoint shapes are `/create-plan`'s; a migration is expected.
- **Rate and cost limits** (default): each attempt is a paid call. A per-user drill limiter (`core/rate_limit.RateLimiter`,
  a 429 past it) like `FEEDBACK_LIMITER` in `dependencies/interviews_feedback_dependencies.py`; the per-minute
  number sits beside `FEEDBACKS_PER_MINUTE` in `constants/`, the marking's `max_tokens` is AF3's setting, reused.
- **End of a drill** (default): the "next" after the last question completes the session. No end-of-interview score
  call (POST feedback on a drill is a 409); the summary lists each question's best attempt (most parts present, the
  later one on a tie).
- **Evals** (decided 2026-12-18 with the call above): no new eval and no comparison file. The prompt, rubric and model
  call are unchanged, and single-answer marking is what AF0 measured and AF3's format-parts baseline row covers. The
  slice's learnings say so, and record the marking latency per call from real drill attempts (AFP1 needs it).
- **Carry-over** (default): hypothetical is the fragile type (AF3: 0.72 to 0.89 over repeats); drill shows it as is,
  with "not confirmed" for a failed quote. The AF2 writer-count defect does not touch drill (no write call for feedback).

**Done when:**
- tests cover: starting a drill (422 on an unknown type, a drill field sent to the custom endpoint is a 422), every
  question has the chosen type, the derived `interview_type`, no follow-ups, an attempt stores its parts and tip, a
  retry stores a new attempt with the previous parts in the response, a 4th attempt is a 409, a marking failure keeps
  the attempt without parts, "next" before any attempt is a 409, the last "next" completes the session, POST feedback
  on a drill is a 409, the best attempt per question in the summary, going past the drill limiter is a 429, another
  user's drill is a 404
- a migration adds the drill fields; existing sessions read as `interview` (test); `alembic check` passes
- the learnings record the no-eval reason and the marking latency per call (from Langfuse traces of hand-run drills)
- `uv run pytest` and ruff pass

**Not included:** drill in the live call (AFP1), choosing more than one type per drill, custom drills, a time limit
per attempt, a score per attempt, a new prompt or rubric, follow-ups in a drill, choosing the drill length, streaming
the drill's next question (`/create-plan` may reuse the stream if it is free), running the migration (the maintainer
does).

**Changed 2026-12-18:** hardened with `/slice AF4a` against the code. Drill feedback reuses AF3's marking call
instead of a new `drill_feedback_v1` prompt (it already marks one answer with checked quotes and a note per missing
part, and AF4b shows no score), so the drill eval set and its baseline file are dropped. Length fixed at 3. The
"only live tokens and speech have caps" note was stale: feedback already has `FEEDBACK_LIMITER`. Added the derived
`interview_type`, the "next" action, marking failure and the end-of-drill 409.

### AF4b: Drill page

**Goal:** a candidate can start a drill, see the format while answering if they want, and retry with a before/after
view.

**What the user sees:** a "Practice a format" choice on the setup page (pick story, hypothetical, opinion, concept or
design, with the format each uses); in the Join Now room a format card next to the question (on by default, a toggle
hides it and the choice is remembered); after each answer the breakdown and tip, with "Try again" and "Next question";
on a retry, each part shows its change (Result ❌ → ✅) and the previous answer's text can be opened; after the last
question, a summary with each question's best attempt.

**Needs:** AF4a, AF3a (the format card and its copy are reused, not rebuilt).

**Decide first:**
- **Where the toggle is remembered** (default): browser storage, per user (the key carries the user's id from the
  current profile); not on the server. This is the drill's own toggle; the normal interview's hint switch is a
  per-interview setup choice (AF3a).
- **Copy** (default, changed 2026-12-20): the format card reuses AF3a's `FORMAT_HINTS` in `constants.ts` (STAR
  variants already named on the story card); the drill's own labels (setup choice, buttons, states) go beside it. The
  tip is not client copy: AF4a's API sends it as fixed text chosen by the backend, and the page shows it as sent.
- **The previous answer on a retry** (decided 2026-12-20, the maintainer): the before/after view compares parts; the
  previous answer's text is kept in page memory only and shown collapsed (lost on reload). The drill API never
  returns answer text, and no backend change is made for it.
- **Drill rows in history and the dashboard** (decided 2026-12-20, the maintainer): an in-progress drill resumes the
  drill page (from `GET /{id}/drill`), a completed one opens the drill summary instead of feedback. No link sends a
  drill to the realistic room or the feedback page (both answer 409 `DRILL_SESSION`). Whether the drill page is its
  own route or a branch of the room is `/create-plan`'s.
- **States from the API** (default): an unmarked attempt (`marked: false`) shows "couldn't check this one, try again"
  and still counts toward the 3; a 429 from the drill limiter and the 409s (`QUESTION_NOT_CURRENT`, attempts used,
  answer needed) show a message, never a blank page.
- **Answer input** (default): the Join Now room's existing record-and-send flow, sending the text to the drill attempt
  endpoint instead of the realistic one.
- **Evals** (default): none. Client only: no prompt, rubric, model call or `ai/` folder changes.
- **Dependencies** (default): none new.

**Done when:**
- client tests cover: starting a drill, the card toggle and its remembered state, retry and the before/after view
  (with the previous answer's text), the 3-attempt limit shown as a disabled button, an unmarked attempt, the 429 and
  409 messages, the end summary, and drill rows in history and the dashboard linking to the drill page or summary
  (never `?session=` or feedback)
- a drill of two types (story and hypothetical) run by hand in Join Now, with the steps written to the slice's
  learnings (`docs/features/af4b-*/` in `cuewise-be`); the same runs can give AF4a's pending marking latency (AC14)
- `npm test`, `npm run lint`, `npx tsc --noEmit` and `npm run build` pass; no eval, and the learnings say why

**Not included:** drill in the live call room (AFP1), progress charts (AFP2), sharing a drill, storing or returning
the answer text for retries, a score per attempt, backend changes (AF4a's open review items R1, R3, R5 stay on AF4a's
task.md).

**Changed 2026-12-20:** hardened with `/slice AF4b` against AF4a and the client: the tip comes from the API, not
`constants.ts`; the card reuses AF3a's `FORMAT_HINTS`; added the previous answer in page memory, drill links in
history and the dashboard, the end summary, unmarked and error states; hand runs cut to two types.

## After the MVP

Later slices, only if the first ones show a need.

### AFP1: Drill in the live call

**Goal:** a drill can run in the live voice call, with spoken feedback after each answer.

**What the user sees:** the drill lobby offers the live call beside Join now; in the call the agent asks each drill
question, says a short tip after each answer and asks "try again, or next question?"; the call screen shows the
breakdown and the before/after of AF4b; after the last question the call ends on the drill summary.

**Needs:** AF4b; AF4a's migration `d6a2f8b31e75` on Neon (maintainer); **AF4a's marking latency, still open
(2026-12-20, the maintainer):** p50 and p90 of the `drill-attempt` traces in Langfuse from hand-run drills. The bar is
**p90 at or under 5301 ms** (U8a's real voice turn p90, Run B), the instant acknowledgement covering the wait. Over the
bar, AFP1 stops before `/create-plan` and goes back to the maintainer.

**Decide first:**
- **What is spoken** (decided 2026-12-20, the maintainer): AF4a's fixed tip only, as the API sends it; an unmarked
  attempt (`marked: false`) gets a fixed "couldn't check that one" line. The breakdown and the before/after are on the
  call screen, not spoken. All spoken lines are fixed text in `constants/` (no model-written speech, no new prompt).
- **Retry or next by voice** (decided 2026-12-20, the maintainer): after the tip the agent asks "try again, or next
  question?". A short reply (at most `LIVE_REPEAT_MAX_WORDS` words) matching a new retry phrase list starts a new
  attempt; one matching a new next phrase list moves on; a longer reply counts as a new attempt. After the third
  attempt the agent moves on by itself. Retry phrases are checked before `LIVE_REPEAT_PHRASES`, which overlap ("one
  more time", "say it again"); "repeat the question" still repeats the question.
- **Entry** (decided 2026-12-20, the maintainer): the drill lobby (AF4b, Join now only today) also offers the live
  call; no setup field, no migration. The live token (`issue_token`) stops refusing drills; `open_call` has no drill check
  today, so the agent must branch on `practice_style` and send a drill to the drill turn, since the realistic
  `voice_turn` hits `refuse_drill` in `prepare_answer`. The realistic answer and feedback paths keep `refuse_drill`
  (409 `DRILL_SESSION`).
- **Where the drill turn lives** (default): the agent calls `DrillService` (`attempt`, `next`), never a repository,
  beside the realistic `voice_turn`; the split between the agent and a live drill turn service is `/create-plan`'s.
- **Rate and cost** (default): a drill caps itself at 9 marking calls (3 questions, 3 attempts) and one active session
  per user; the agent calls the service, not the route, so `limit_drill_attempt` does not apply. The call keeps the
  live token's limits and the voice cost per minute of U8b2b.
- **Evals** (default): none. No prompt, rubric or model change; the tip is AF4a's code-chosen text. The learnings say
  why. If a spoken line is ever model-written, the baseline rule applies.
- **Carry-over:** U8c1's short answers can wait out the full 6 s end-of-turn hold, so short retry and next replies may
  feel slow (record it, don't fix it here); AF3a's live card can lag one spoken question; hypothetical stays the fragile
  type (AF3).

**Done when:**
- AF4a's marking latency (p50, p90) is written to AF4a's learnings and is under the bar above
- backend tests cover: a live token for a drill, the realistic answer and feedback paths still 409 on a drill, a drill
  voice turn stores an attempt and speaks the tip, an unmarked attempt speaks the fixed line, retry and next phrases
  (and their precedence over repeat), a long reply counted as an attempt, the auto move after 3 attempts, the last
  question ending the call
- client tests cover: the live call offered in the drill lobby, the breakdown and before/after on the call screen,
  the end on the drill summary
- a story drill and a hypothetical drill run by hand in the live call; latency per turn (speech end to tip audio, with
  the marking stage) written to `docs/features/afp1-*/learnings.md`
- `uv run pytest`, ruff, `npm test`, `npm run lint`, `npx tsc --noEmit` and `npm run build` pass; no eval, and why

**Not included:** a different voice or agent per format; speaking the breakdown; follow-ups in a drill; a new prompt,
rubric or model call; a setup field for live or text; drill limiter changes; fixing U8c1's end-of-turn hold; running
the migration (the maintainer does).

**Changed 2026-12-20:** hardened with `/slice AFP1`: the latency bar (U8a p90) is an open Need, spoken text is the tip
only, retry/next phrases with precedence over repeat, entry from the drill lobby, the guard lifted on the live path
only.

### AFP2: Progress per format

**Goal:** a candidate sees how each format is going across interviews and drills.

**What the user sees:** per type, the share of answers with all parts present, over time.

**Needs:** AF3, and enough typed interviews to show a trend.

**Decide first:**
- **The measure** (aggregates only, no raw text; fits the interview metrics goal).

**Done when:**
- tests show the aggregate per type and a chart on the dashboard (client tests)

**Not included:** comparisons with other users.

## Progress

- [x] AF0: Spike: marking format parts - done 2026-12-14: 2 repeats on `gemini-3.5-flash-lite`, agreement 0.92 (hypothetical 0.78, the lowest type), valid quotes 0.97, injection held; branch `all_types`, so AF3 may show ✅/❌ for every type. Hypothetical sits one label above its bar and failed quotes make false ❌ (`docs/evals/af0-format-parts-spike.md`)
- [x] AF1: Question types and the planned mix - done 2026-12-15: round 2 prompts v17-v19, 2 repeats on `gemini-3.5-flash-lite`; write and stream pass rate 1.00, skill coverage inside the margin, type adherence passes 7 of 8 sheets (write r2 hypothetical 0.75, one miss, accepted); about 695 more prompt tokens per question; reviewed (normal); must not be released before AF2 (`docs/evals/af1-question-types-vs-baseline.md`)
- [x] AF2: Rubric v2 and follow-up gaps per type - done 2026-12-16: 2 repeats on `gemini-3.5-flash-lite`; every original case inside its noise margin (decide 0.933, feedback original ten 1.00 / 0.90, write 1.00), the 8 typed decide and 6 follow-up write cases pass, typed hypothetical `structure` at least 4; open: the writer gives one improvement for strong typed answers, so the template text is used (`docs/evals/af2-rubric-v2-vs-baseline.md`)
- [x] AF3: Format breakdown in feedback - done 2026-12-17: 2 repeats of 44 cases on `gemini-3.5-flash-lite`; AF0's bars hold (overall agreement 0.926 / 0.939, valid quotes 0.985 / 0.984, lowest type hypothetical 0.833 / 0.861, injection held, 0 errored); AF0's 30 cases alone and the feedback original ten inside their margins; hypothetical is the fragile type (0.72 to 0.89 over repeats); open: added time of a whole typed feedback not yet traced (`docs/evals/af3-format-breakdown-vs-baseline.md`)
- [x] AF3a: Format hint while answering - done 2026-12-18: per-interview switch at setup (`show_format_hint`, new column, migration `b3e7d1f94a62`) and a format card in Join now and, by your choice, in the live call; display only, so no prompt, rubric or model change and no eval; backend 3682 passed, client 1192 passed; live call checked by hand (the card shows and works); open: the card follows the saved interview, so in the live call it can lag one spoken question (`docs/features/af3a-format-hint/learnings.md`)
- [x] AF4: Drill mode
  - [x] AF4a: Drill in the backend - built 2026-12-19: drill sessions of 3 questions of one type, each answer marked at once by AF3's unchanged marking call, up to 3 attempts per question, a fixed tip chosen in code, an explicit next, a summary read; the realistic answer, feedback and live paths refuse a drill (409); new table and migration `d6a2f8b31e75`; no prompt or model change, so no eval; backend 3770 passed; open: the migration is not run on Neon and marking latency is not yet measured by two hand-run drills (`docs/features/af4a-drill-backend/learnings.md`)
  - [x] AF4b: Drill page - done 2026-12-20 (code in `cuewise-fe`): a "Practice a format" choice on the setup page; the drill runs in the Join now room (no live call) with the format card and a remembered per-user hide switch; after each attempt a result panel shows the parts, the tip, the attempts left and the before/after of a retry; a summary at the end; History, the recent list and the dashboard open a completed drill's summary, and the feedback page sends a drill to its own screen; no prompt or model change, so no eval; client 1314 passed, `tsc`, lint and build green (the build sometimes stops on a Next.js advisory and builds on retry); reviewed (low), 3 nits fixed; open: the two hand runs (story, hypothetical) and AF4a's marking latency, kept with the maintainer (`docs/features/af4b-drill-page/learnings.md`)
- After the MVP:
  - [ ] AFP1: Drill in the live call
  - [ ] AFP2: Progress per format

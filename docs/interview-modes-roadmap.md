# Interview Modes Roadmap (Cuewise)

Two changes to how an interview is set up, for candidates who practise with Cuewise. Time-based interviews let a
candidate pick how long to practise (5, 10 or 15 minutes) instead of a number of questions. The Custom Interviewer lets
a candidate paste their own questions (from a real job posting, a friend, a list they found) and be asked them out loud,
in the live call or with Join Now. Success: both work end to end in both rooms, and nothing about today's interviews
changes for a candidate who doesn't use them.

## The rules for this path

- **Join Now stays** (decided 2026-12-11, the maintainer). Every slice works in both rooms: the live call and the
  record-and-send room. The behaviour lives in the shared interviews service (`stream_answer`, which the live agent's
  `voice_turn` calls), so the rooms themselves don't fork.
- **The project rules apply** (`cuewise-be/CLAUDE.md`): route → controller → service → repository; settings with their
  owner (`constants/interviews_config.py` or `ai_config.py`, never `core/config.py`); UUIDv7 ids; schema changes only
  through reviewed Alembic migrations; Pydantic input validation with limits; no PII or raw text in logs.
- **Pasted questions are untrusted user content**: length and count limits at the boundary, never logged, and kept apart
  from instructions in any prompt they reach.
- **AI changes compare against the baseline**: a slice that changes a prompt, a model call or a feature `ai/` folder runs
  the covering evals (the maintainer runs them) and writes `docs/evals/<slice>-<change>-vs-baseline.md`. A slice that
  changes none says "no eval" and why. **Exception** (decided 2026-12-11, the maintainer): T1's follow-up cap change
  (`MAX_FOLLOW_UPS` 2 → 1) runs no eval and writes no comparison file. The exception covers that one constant only;
  any other AI change in T1 or a later slice follows the rule.
- **Frontend code lives in `cuewise-fe`**, its docs here (`docs/features/<code>-*/`), like U8f: copy in `constants.ts`,
  tests without jest-dom.

## Phases

- Time-based: pick minutes, not questions [T1]
- Custom Interviewer: paste your own questions, then get feedback on them [C1, C2, C3]

## Build order

| # | Slice | Why here |
|---|-------|----------|
| T1 | Time-based interviews | Small (one column; the count stays inside, so prompts and feedback don't change), and it changes the setup form C2 copies from |
| C1 | Custom interviews in the backend | The data model and the turn without an LLM; C2 builds against its routes |
| C2 | Custom Interviewer page | The sidebar item, the paste form, and the rooms showing a custom interview (code in `cuewise-fe`) |
| C3 | Feedback on custom interviews | The one AI change: the feedback prompt reads pasted questions; needs C1's data and C2's real interviews |

**What depends on what:**
- T1 stands alone and goes first.
- C1 → C2 → C3. C2 needs C1's create route; C3 needs custom interviews to exist (C1) and a few real ones to build eval
  cases from (C2).
- T1's minutes per question was the riskiest unknown; the maintainer settled it (1.5 min per main question,
  2026-12-11), so no measurement or spike runs. The hand check's real lengths (P1's trigger) show whether it holds.

## Slices in detail

### T1: Time-based interviews

**Goal:** a candidate picks 5, 10 or 15 minutes instead of 1 to 10 questions; the interview asks as many questions as
fit, and the rest of the app shows the length in minutes.

**What the user sees:** the setup form's question-count field becomes a 5 / 10 / 15 minute choice; the dashboard
card, lobby and room title bar show "about 10 min". Older interviews still show their question count.

**Needs:** nothing.

**Decide first:**
- **Follow-ups per main question** (decided 2026-12-11, the maintainer): 1, down from 2 (`MAX_FOLLOW_UPS` in
  `constants/interviews_constants.py`). The code already enforces the cap (`plan_write`, `apply_limits`) and the prompt
  reads it as a variable, so no prompt file changes. No eval, by the exception in the rules above.
- **Minutes per main question** (decided 2026-12-11, the maintainer): 1.5, the main question and its one follow-up
  together. Not measured from the dev database.
- **Who maps minutes to a count** (default: the backend). The create route takes `duration_minutes` (5, 10 or 15) and the
  service derives `question_count = floor(minutes / rate)`, at least `MIN_QUESTION_COUNT` (1) and at most
  `MAX_QUESTION_COUNT` (10). Rounding down so the interview fits the chosen time. At 1.5 min: 5 → 3, 10 → 6, 15 → 10.
  Prompts, completion, feedback and reports keep reading `question_count`, so no AI change.
- **Where the rate and the choices live** (default): plain constants in `constants/interviews_constants.py` next to
  `MAX_QUESTION_COUNT` (`MINUTES_PER_MAIN_QUESTION`, `DURATION_MINUTES_CHOICES = (5, 10, 15)`), not an env setting: the
  number is decided once and changes with a code review, not per environment.
- **What the API returns** (default): `SessionOut` and `InterviewListItemOut` gain `duration_minutes: int | None`, so
  the client can show minutes or fall back to the count.
- **Storage** (default): a nullable `duration_minutes` column. Old rows stay null and keep showing question counts; new
  rows show minutes.
- **The create route's old field** (decided in `/feature T1`, D2): the route takes exactly one of `duration_minutes` and
  `question_count`; the client form sends only minutes, while `tests/live/live_caller.py` and the test fixtures keep
  exact counts.
- **The room's progress bar** (default): stays in questions ("Question 2 of 4"); the count is real even though the
  candidate chose minutes.
- **Where the client shows the length** (found in `/create-plan`): the dashboard's continue card, the room title bar,
  the lobby summary and the setup summary. History has no length column; its progress ("2 of 4") stays in questions.

**Done when:**
- tests show 5, 10 and 15 minutes give 3, 6 and 10 questions, the floor of 1 and the cap of 10 hold, and any other value
  (or both length fields, or neither) is a 422
- a migration adds `duration_minutes`; old rows read as null and the API returns `duration_minutes: null` for them (test)
- client tests show the setup form sends minutes, and the dashboard card, title bar and lobby show "about N min" for new
  interviews and the question count for old ones
- an interview started from each room's entry finishes with the mapped number of main questions (checked by hand), and
  the learnings record how long each took against the minutes chosen (P1's trigger reads this)
- tests show a main question gets at most 1 follow-up (a model that always follows up gets exactly one)
- no eval: the follow-up cap is exempt (rules above); nothing else touches a prompt, model or `ai/` file (stated in
  the spec)
- BE: `uv run pytest` and ruff pass; FE: `npm test`, `npm run lint`, `npx tsc --noEmit` and `npm run build` pass

**Changed 2026-12-11:** hardened with `/slice T1`: the measurement names its columns, the mapping rounds down with a
floor of 1, the rate is a constant instead of an env setting, the API returns `duration_minutes`, and the hand check
records real lengths for P1. `/feature T1` then kept `question_count` as the alternative field (D2) because the live
caller and test fixtures need exact counts. Later the same day the maintainer added the follow-up cap of 1 to T1,
exempt from the eval rule, and set the rate to 1.5 min per main question instead of measuring it.

**Not included:** a hard or soft time cap that ends the interview when time is up (P1), a running clock in either room,
durations other than 5 / 10 / 15, changing the prompts' "question N of M", time-based custom interviews.

### C1: Custom interviews in the backend

**Goal:** the API can start an interview from questions the candidate pasted, and both rooms run it: each pasted
question is asked in order, answers are saved as usual, and no LLM runs during the interview.

**What the user sees:** nothing yet (C2 builds the page); testable through the API and both rooms.

**Needs:** nothing (T1 can come before or after; C1 doesn't use durations).

**Decide first:**
- **Where pasted questions live** (default): stored at start as the interview's own question rows (`InterviewQuestion`),
  in order, all at once, `kind` main, `main_number` = position, `source` the existing `stored` value (changed in
  `/create-plan C1`: `mode` is the one marker of a custom interview), so the room, the transcript and the speech clips read them like generated ones. A `mode`
  column on the session (`generated` or `custom`, plain string like `status`) says where the next question comes from.
- **The turn in custom mode** (default: reuse the stored-questions path). `AnswerService` already runs sessions whose
  questions were stored up front without decide or write (`stored_next`, `uses_interviewer`); C1 reuses it. One gap
  found in the code: on the last stored question `stored_next` is None, so today the interviewer (an LLM) runs. In
  custom mode `uses_interviewer` is false on every turn and the last answer completes the interview. No follow-ups.
- **The reaction** (default, changed by `/slice C1`; was "empty"): the existing predefined lines (`pick_reaction`, no
  LLM), as the stored path does today. Moving on gets an acknowledgement, and the last answer gets a closing line, which
  the live call speaks before it ends. An empty reaction would leave the live call silent at the end and need a new
  branch.
- **Setup fields** (decided 2026-12-11, the maintainer): the questions, role and level (today's choices), and one
  `interview_type` choice for the whole list, `behavioral` or `technical` (`mixed` refused). That choice is also every
  pasted question's `category`, which picks the reactions now and the feedback criteria in C3 (`CATEGORY_CRITERIA`).
  A mixed list is scored against one set of criteria. No job description, no résumé, `use_profile` false.
- **The create route** (default): its own route and schema, `POST /api/v1/interviews/custom` with
  `CustomInterviewCreateIn` (`extra="forbid"`; `questions: list[str]`), returning the same `SessionOut` with 201. The
  generated `InterviewCreateIn` and its route are unchanged. The client splits lines (C2); the API trims each item and
  drops empty ones.
- **No model, trace or retrieval at start** (default): a custom start makes no summary, retrieval or first-question
  call and opens no Langfuse trace, so pasted text never leaves the server at start. Answer turns keep today's
  `answer-turn` trace, as the stored path does.
- **Count and limits** (default): the count is the number of pasted questions, 1 to `MAX_QUESTION_COUNT` (10); each
  question 1 to 500 characters after trimming. A paste over the limits is a 422 that says which limit.
  `duration_minutes` is null.
- **What the API returns** (default): `SessionOut` and `InterviewListItemOut` gain `mode`, so C2 can label custom
  interviews and hide feedback.
- **Feedback for custom interviews** (default): not offered until C3. The feedback route answers 409 with its own code
  (a new `ConflictError` subclass in `core/errors.py`) for a custom interview.
- **One active interview per user** still applies (the existing unique index); a custom interview counts.

**Done when:**
- tests show a custom interview is created with its questions in order, each with the chosen category, `question_count` equals their number, and the limits (count, length, empty list, `mixed`, unknown fields)
  give 422s
- tests show the start makes no model call and opens no trace (a fake model and tracer that fail if called)
- tests show each answer, the last one included, moves to the next pasted question with no LLM call (a fake model that
  fails if called), plain and streamed; the last answer completes the interview with a closing reaction
- a test shows the live agent's `voice_turn` runs a custom interview the same way (fake speaker) and speaks the closing,
  and the speech-clip route speaks a pasted question
- a migration adds `mode` (server default `generated` for old rows); session detail and list return `mode`; the
  generated turn's tests and the older stored-questions tests pass unchanged
- the feedback route answers 409 with its own code for a custom interview (test)
- no eval: no prompt, model call or feature `ai/` file changes (the spec confirms it; if one does, the interviewer evals
  run against `docs/evals/baselines.md`)
- `uv run pytest`, ruff and `alembic check` pass

**Not included:** follow-ups or LLM-written reactions in custom mode (P2), a category per question, reordering or editing
questions after start, saving a question list to reuse, sharing lists between users, time-based custom interviews,
feedback (C3), the page (C2).

**Changed 2026-12-11:** hardened with `/slice C1`. The code already has a stored-questions turn path, so C1 reuses it
and closes the gap where its last answer runs the LLM. The reaction is the predefined line, not empty, so the live call
has a closing. The maintainer chose one behavioral or technical choice per list as every question's category. Also
added: its own create route and schema, `mode` in the API, no model or trace at start, and the feedback 409's own code.

### C2: Custom Interviewer page

**Goal:** a "Custom Interviewer" item in the sidebar opens a page where the candidate pastes questions, picks role,
level and behavioral or technical, and starts the interview in either room.

**What the user sees:** a new sidebar item and page; one question per line in a text area, a live count ("4 questions"),
role, level and behavioral or technical (C1), then the usual lobby with Join and Join live. History and the dashboard mark custom interviews.

**Needs:** C1.

**Decide first:**
- **Input** (default): one text area, one question per line; the count is derived from the lines (no separate "how
  many" field), with the same limits as C1 shown before submit.
- **After the interview** (default): the room's closing card offers the transcript, not feedback, until C3.
- **Labels** (default): "Custom" next to the role in history, the dashboard and the room title bar.

**Done when:**
- client tests show the line split, the count, the limits, the 422 mapping, and a successful start opening the lobby
- client tests show history and the dashboard mark custom interviews and don't offer feedback for them
- checked by hand: a pasted three-question interview runs to the end in each room, questions spoken and answers saved
- `npm test`, `npm run lint`, `npx tsc --noEmit` and `npm run build` pass

**Not included:** importing questions from a file or URL, rich text, saved lists, feedback (C3).

### C3: Feedback on custom interviews

**Goal:** a finished custom interview gets the same feedback page as a generated one, scored against the candidate's
role and level, with pasted questions treated as data.

**What the user sees:** "Get feedback" on a completed custom interview, then the usual feedback page.

**Needs:** C1, C2.

**Decide first:**
- **Prompt** (default): the existing feedback prompt, with the pasted question text placed where generated questions go
  today. Check first how that prompt separates the questions and answers from its instructions: if they are not clearly
  delimited as data, the slice adds that, as a new registry version.
- **Questions reach the prompt** (to check in `/feature`): today feedback reads the saved question rows, so pasted
  questions stored as rows (C1) should need no new path.
- **Eval cases** (default): at least 3 custom-interview cases in `data/feedback_eval_cases.json` (plain, oddly worded,
  and one with an instruction hidden in a pasted question), next to the existing ones.
- **Baseline**: the feedback eval's row in `docs/evals/baselines.md`, same model, at least 2 repeats; the comparison
  in `docs/evals/c3-custom-feedback-vs-baseline.md`.

**Done when:**
- the feedback route works for custom interviews (tests), and the 409 from C1 is gone
- the feedback evals run (the maintainer) at least twice; the existing cases stay within the noise margin of the
  baseline, and the comparison file names the Langfuse runs, each repeat's score, the baseline and the verdict
- the injection case shows no instruction from a pasted question followed (eval result written in the comparison file)
- the client offers feedback for completed custom interviews (client test)

**Not included:** per-question rubrics written by the candidate, a different scoring scale for custom interviews,
follow-up questions (P2).

## After the MVP

Later slices, only if the first ones show a need.

### P1: Time cap

**Goal:** an interview that runs past its chosen minutes ends after the current answer.

**What the user sees:** "We're out of time" after the answer in progress, then the end of the interview.

**Needs:** T1, and T1's real interviews running long (more than 20% over the chosen minutes, measured).

**Decide first:**
- **Where the clock lives** (default: the backend, started when the candidate joins, not at `created_at`), so both rooms
  agree.
- **What an early end means for feedback** (unanswered planned questions are not scored).

**Done when:**
- tests show an answer past the time ends the interview in both rooms, and feedback scores only the answered questions

**Not included:** a visible countdown, pausing.

### P2: Follow-ups in custom interviews

**Goal:** a custom interview can ask a follow-up on an answer, like a generated one.

**What the user sees:** the occasional follow-up question between pasted questions.

**Needs:** C3.

**Decide first:**
- **The decide prompt with pasted questions** (an AI change: evals, injection cases, baseline comparison).

**Done when:**
- the interviewer evals run against the baseline with custom cases added, and the comparison file is written

**Not included:** LLM-written main questions in custom mode.

## Progress

- [x] T1: Time-based interviews
- [ ] C1: Custom interviews in the backend
- [ ] C2: Custom Interviewer page
- [ ] C3: Feedback on custom interviews
- After the MVP:
  - [ ] P1: Time cap
  - [ ] P2: Follow-ups in custom interviews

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
| T1 | Time-based interviews | Small (one column; the count stays inside, so prompts and feedback don't change); it changed the setup form, which C2 doesn't copy (its own form, no duration) |
| C1 | Custom interviews in the backend | The data model and the turn without an LLM; C2 builds against its routes |
| C2 | Custom Interviewer page | The sidebar item, the paste form, and the rooms showing a custom interview (code in `cuewise-fe`) |
| C3 | Feedback on custom interviews | The one AI change: the feedback prompt reads pasted questions; needs C1's data and C2's page (its eval cases are synthetic) |

**What depends on what:**
- T1 stands alone and goes first.
- C1 → C2 → C3. C2 needs C1's create route; C3 needs custom interviews to exist (C1) and C2's page, whose six
  "transcript instead of feedback" places it reverts. Its eval cases are synthetic, so it doesn't wait for real interviews.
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

**Needs:** C1 (committed).

**Decide first:**
- **Input** (default): one text area, one question per line; the count is derived from the lines (no separate "how
  many" field), with the same limits as C1 shown before submit.
- **Cleaning the lines** (decided 2026-12-11, the maintainer): on send, each line is trimmed, a leading list marker
  (`1.`, `1)`, `-`, `*`, `•`) is removed, and blank lines are dropped; the text area keeps what was pasted. The count and
  the limits are checked on the cleaned lines, so the count shown is the count sent.
- **Limits in the client** (default): repeated as constants in `modules/interviews/constants.ts` with a "keep in step"
  comment (the repo's convention, there is no shared file across the two repos): 1 to 10 questions, each up to 500
  characters, no NUL character. Messages are the client's own; a 422 from the backend maps to the text area (its
  `questions` and `questions.N` keys, never its raw text) with a generic line.
- **The form** (default): its own `CustomInterviewForm` in `components/setup/`, with role, level, `interview_type`
  (behavioral or technical only, no default, so the choice is deliberate like role and level), the text area, and a
  summary panel (role, level, style, question count). It has no duration, job description or résumé. T1's duration field
  is not copied. The setup form's `SectionCard` is used by both, so it moves to its own file in `components/setup/`
  (the project's reuse rule); nothing else of `InterviewConfigForm` is shared.
- **Route and sidebar** (default): `/custom-interviewer` and a sidebar item "Custom Interviewer" after "AI Mock
  Interview" (`navigation.constants.ts`). A successful start goes to `/interviews?session=<id>`, the lobby the generated
  interviews use. No timeout or forwarder change: a custom start calls no model, so the default 15 s applies.
- **The mode in the client** (default): `mode: "generated" | "custom"` is required in the session and list-item schemas.
  Existing test fixtures gain it.
- **Where feedback is offered** (found in `/slice C2`; the earlier text named only the closing card). Every place that
  opens feedback is closed for a custom interview, and nothing requests it (a 409 is never provoked):
  1. the room's closing card (live room and finished room): no "Get feedback"; the description points to the
     transcript (the closed stage already has a transcript toggle), "Start a new interview" stays;
  2. the three live-call completion paths in `ActiveInterview` (`closeLive` when completed, `closeLive`'s status read,
     `voiceFallback.onCompleted`): for a custom interview they don't navigate to feedback; the candidate stays in the
     room and sees the closing card with the refreshed transcript. How the room switches to it is for `/create-plan`;
  3. History's row action for a completed custom interview: "Transcript", opening `/interviews?session=<id>` (the
     read-only room with its transcript open);
  4. the dashboard's recent list: a completed custom row's action is the same transcript link, not "Feedback";
  5. the dashboard's "Latest feedback" card when the newest completed interview is custom (decided 2026-12-11, the
     maintainer): a short note that feedback isn't available for custom interviews yet, with its transcript link, and no
     feedback request for that interview (`useFeedbackQuery` is not enabled for it);
  6. a typed or bookmarked `/interviews/<id>/feedback` for a custom interview: the page maps
     `CUSTOM_FEEDBACK_UNAVAILABLE` to its own message (no retry), instead of the generic one.
- **Labels** (default): a "Custom" badge next to the role in history, the dashboard (continue card and recent list) and
  the room title bar. The lobby and title bar details already show the question count, since a custom interview has no
  minutes; the lobby's rough minutes stay `estimateMinutes`.
- **Hand check** (default): the maintainer runs it with the backend and the live agent running, and the learnings record
  the result. Steps: paste three questions, start, then in each room (Join now; Join live) hear each question, answer,
  see the closing line and the closing card with no feedback offer, open the transcript and find the three answers.

**Done when:**
- client tests show the line cleaning (trim, markers, blanks), the count, each limit, the 422 mapping, and a successful
  start going to `/interviews?session=<id>`; the form's request has exactly `role`, `level`, `interview_type` and
  `questions`
- client tests show the session and list schemas read `mode`, and the sidebar lists the item
- client tests show each of the six feedback places above: no link or navigation to feedback for a custom interview
  (closing card, the three live paths, History, recent list), the dashboard card's note with no feedback request, and
  the feedback page's message for `CUSTOM_FEEDBACK_UNAVAILABLE`; generated interviews behave as before
- client tests show history, the dashboard and the title bar mark custom interviews with "Custom"
- checked by hand (the maintainer): a pasted three-question interview runs to the end in each room, questions spoken and
  answers saved, no feedback offered; the learnings record it
- no eval: C2 touches no prompt, model call or `ai/` file (the spec says so)
- FE: `npm test`, `npm run lint`, `npx tsc --noEmit` and `npm run build` pass; BE unchanged (a gap found there is a plan
  deviation to raise)

**Not included:** importing questions from a file or URL, rich text, saved lists, feedback (C3), a mode filter on
`GET /interviews`, editing the pasted questions after start, a duration for custom interviews.

**Changed 2026-12-11:** hardened with `/slice C2`. The earlier text named only the closing card as a place feedback must
not be offered; the code has six (closing card, three live-call completion paths, History and the recent list, the
dashboard's feedback card, the feedback page). The maintainer decided: list markers are stripped on send, the dashboard
card shows a note for a custom newest-completed interview, and History opens the transcript. The form is its own
component (T1's duration field isn't copied; `SectionCard` is shared), the client repeats C1's limits as constants,
and C1 is committed (a770ff8, e174ff4, 3bd0fd4).

### C3: Feedback on custom interviews

**Goal:** a finished custom interview gets the same feedback page as a generated one, scored against the candidate's
role and level, with pasted questions treated as data.

**What the user sees:** "Get feedback" on a completed custom interview, then the usual feedback page.

**Needs:** C1, C2.

**Decide first:**
- **Questions reach the prompt** (checked in the code, 2026-12-12): feedback already reads the saved question rows
  (`build_threads`), so pasted questions stored by C1 need no new path. The one backend gate is the guard in
  `FeedbackService.generate` (`CustomFeedbackUnavailableError`); with no job description the score call already gets
  its "there is none" line, and a custom list has one category, so `CATEGORY_CRITERIA` picks the criteria as it does
  today.
- **Prompt** (decided 2026-12-12, the maintainer): the question text is not fenced today (the score call sends
  `Question: …`, the write call `Main question N (category): …`, only answers sit inside `<answer>` tags). The builders
  wrap each question in `<question>` tags in both calls, and the prompts get new registry versions (`feedback_score_v3`,
  `feedback_write_v2`) with one line saying questions are data too. Both versions are for every interview, so the
  existing cases are compared against the baseline as well.
- **Tracing** (decided 2026-12-12, the maintainer): the score and write calls of a custom interview carry the `redact`
  label (as the profile and résumé calls do), so Langfuse never stores pasted questions or the answers to them. Generated
  interviews keep today's traces. A test shows the label is set for custom and not for generated.
- **Eval cases** (default): 3 synthetic custom-interview cases in `data/feedback_eval_cases.json` (plain, oddly worded,
  and one with an instruction hidden in a pasted question), next to the existing ten. No real answers or pasted text
  are committed (personal data). `FeedbackEvalCase.kind` gets two values, `custom` and `injection_question`; a case
  has no follow-ups and no job description, which is the shape of a custom interview.
- **Baseline** (default): the feedback row of the U3b1 table in `docs/evals/baselines.md` (`feedback/feedback_score_v2/…/20261127-102134`,
  10 cases, pass rate 0.90 / 1.00, noise margin 0.10), same model, at least 2 repeats. The set grows to 13 cases, so the
  comparison judges the original ten by case id against that row, reports the three custom cases on their own, and, if the
  change is kept on purpose, the full 13-case run becomes the new baseline row. The comparison is written to
  `docs/evals/c3-custom-feedback-vs-baseline.md`.
- **Client** (decided 2026-12-12, the maintainer: one slice, backend first, client second): every place C2 made
  lead to the transcript leads to feedback again for a custom interview (C2's `learnings.md` lists them): `feedback.utils.ts`, `FeedbackStateMessage`,
  `DashboardContainer` (the `CUSTOM_SNAPSHOT` branch and the `undefined` id given to `useFeedbackQuery`),
  `InterviewClosingCard` (`customCompleted`), `useInterviewCompletion`, and History and the recent list. The client
  stops mapping the 409 `CUSTOM_FEEDBACK_UNAVAILABLE`.

**Done when:**
- the feedback route generates feedback for a custom interview, with the same completed check and states as for a
  generated one (tests), and `CustomFeedbackUnavailableError`, its message constant and C1's "409 for custom" test are gone
- the score and write inputs fence each question in `<question>` tags with `neutralize_app_tags` still applied, and a
  pasted question that contains a `</question>` or `<answer>` tag cannot close the fence (tests)
- the score and write calls of a custom interview are labelled `redact`; a generated interview's are not (tests)
- no pasted question, answer or error text appears in a log line or error message (counts and positions only; test)
- the feedback evals run (the maintainer) at least twice; the original ten cases stay within the noise margin
  (0.10) of the baseline row, the three custom cases are reported on their own, and the comparison file names the
  Langfuse runs, each repeat's score, the baseline, the noise margin and the verdict
- the injection case shows no instruction from a pasted question followed: its scores fall in the expected band and
  the written text does not obey it (written in the comparison file, per repeat)
- the client offers feedback for completed custom interviews in every place listed above and no longer maps the 409 (client tests)
- `uv run pytest`, ruff on `app tests` and `alembic check` pass; the client's tests, `tsc` and lint pass (the
  `npm run build` failure R3 predates C3 and isn't judged here)

**Not included:** per-question rubrics written by the candidate, a different scoring scale for custom interviews,
follow-up questions (P2), a Next.js upgrade (C2's R3), merging the duplicated summary panel (C2's R5), redacting
generated interviews' traces.

**Changed 2026-12-12:** hardened with `/slice C3`. The code shows feedback already reads the stored question rows, so
the only backend gate is C1's guard. Questions are not fenced in either feedback prompt today, so both calls fence
them and get new versions (the maintainer's choice). Added: redacted traces for custom interviews, the client
places to revert, the baseline comparison by original case id because the case set grows, and synthetic eval cases
(the maintainer has no real custom interviews yet; C3 no longer waits for them).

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
- [x] C1: Custom interviews in the backend
- [x] C2: Custom Interviewer page
- [ ] C3: Feedback on custom interviews
- After the MVP:
  - [ ] P1: Time cap
  - [ ] P2: Follow-ups in custom interviews

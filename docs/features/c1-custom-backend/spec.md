# Feature: C1 — Custom interviews in the backend

## Problem
A candidate often has a real list of questions to practise: from a job posting, a recruiter, a friend, or a list they
found. Cuewise only asks questions its model writes, so they can't rehearse the questions they will actually be asked.
The backend has no way to start an interview from someone's own questions.

## Goal
- The API starts an interview from 1 to 10 questions the candidate pasted, with a role, a level and one choice of
  behavioral or technical for the whole list.
- Both rooms (Join now and Join live) run it: each pasted question is asked in order, answers are saved as usual, and
  the last answer completes the interview with a closing line.
- No LLM runs at any point of a custom interview: not at start, not on any turn.
- Generated interviews don't change.
- Feedback for custom interviews is refused clearly until C3.

## Project Conventions
- Rules consulted: `cuewise-be/CLAUDE.md` (layers, UUIDv7, Alembic, Pydantic limits, `core/errors.py`, tests, no PII in
  logs, AI rules), `docs/interview-modes-roadmap.md` (the path's rules and the C1 section, hardened 2026-12-11 by
  `/slice C1`), and the maintainer's memory notes (defaults over confirmation questions, the maintainer runs evals).
- Constraints they put on this feature:
  - Route → controller → service → repository. The custom start and the custom turn are business rules, so they live
    in the services. Routes and controllers stay thin.
  - Pasted questions are untrusted user content. They get length and count limits at the boundary, are never logged,
    never reach a prompt in C1, and are never sent to Langfuse at start.
  - The new `mode` column comes through a reviewed Alembic migration, with no hand edits.
  - The new 409 is a `ConflictError` subclass in `core/errors.py` with its own stable code.
  - No eval: no prompt, model call or feature `ai/` file changes. If the plan finds one must change, the interviewer
    evals run against `docs/evals/baselines.md` (the roadmap's rule) and the spec is updated first.
  - Constants (the 500-character limit) go in `constants/interviews_constants.py`, not in settings.

### What the code already shows (graphify, reads)
- **A stored-questions turn already exists.** `AnswerService.prepare_answer` sets `stored_next` to the question at
  `position + 1`. When it exists, `uses_interviewer` is false: no decide or write runs, and `finish_answer` moves to the
  stored question with a predefined reaction (`pick_reaction`) and logs `source="stored"`. This path was used by sessions
  from before slice 2, which stored every question at start.
- **That path runs the LLM on its last question.** On the last stored question `stored_next` is None, so
  `uses_interviewer` is true and the interviewer (decide, maybe write) runs. A custom interview must skip it on every
  turn, and its last answer completes the interview (`completes_without_llm` today returns `stored_next is None and
  last_main`).
- `InterviewQuestion` has non-null `text` (Text), `category` (`QuestionCategory`: behavioral or technical), `source`
  (`QuestionSource`: `llm` or `stored`), `kind`, and `main_number` (defaults to position). It has unique
  (`session_id`, `position`).
- `InterviewSession` has `role`, `level`, `interview_type` and `status` as plain strings, `question_count` (int, non-null),
  `duration_minutes` (nullable, T1), `use_profile` (false by default), and the unique "one in-progress per user" index.
- `InterviewsService.start` builds the session from `InterviewCreateIn`. It opens a `start-interview` trace whose input is
  the whole request, summarises a long job description, runs retrieval, and asks the interviewer for the first question.
  A custom start does none of these.
- `pick_reaction(category, level, final=…)` picks from `REACTION_POOLS[(category, level group)]`, or from
  `CLOSING_REACTIONS` on the last answer. The live call speaks "acknowledgement", then "reaction + question", or the
  closing reaction alone on completion (`_after_save`), so a custom interview's live call ends with a closing line.
- `CATEGORY_CRITERIA` maps behavioral and technical to different feedback criteria. C3 reads each question's category,
  so the list's single choice decides C3's criteria.
- The feedback service's `generate` checks ownership, then `status == completed` (`INTERVIEW_NOT_COMPLETED`, 409).
  The custom check goes before it.
- `SessionOut` and `InterviewListItemOut` (`schemas/interviews_schema.py`) are what the client reads for the room,
  dashboard and history. Neither has a `mode`.
- The live call reads the current question through `open_call` and runs turns through `prepare_answer` and
  `stream_answer`, so it needs no custom branch of its own. The speech-clip route speaks a question by id.
- `tooling/reports/interviews_report.py` compares the logged `source` with the stored source only when the log says
  `llm` or `stored`. Custom questions are stored with source `stored` and their turns log `source="custom"`, so the
  check skips them and the report needs no change.

## User Flow
(Through the API; C2 builds the page.)
1. The client sends `POST /api/v1/interviews/custom` with the questions (a list of strings), role, level and
   `interview_type` (behavioral or technical).
2. The API trims each question, drops empty ones, checks the limits, and stores the session (`mode` custom) and every
   question in order. It returns 201 with the session and the first question, like the generated create. No model runs.
3. The candidate answers in either room. Each answer is saved, an acknowledgement is picked, and the next pasted
   question becomes current. No model runs.
4. The last answer is saved with a closing line and the interview is `completed`. The live call speaks the closing and
   ends as today.
5. The transcript shows every pasted question with its answer. Asking for feedback returns 409 with its own code.

## Requirements

### Functional
- **FR1: Custom create route.** `POST /api/v1/interviews/custom`, authenticated like the generated create, returns 201
  with `InterviewOut` (the session and the current question).
- **FR2: Input.** `CustomInterviewCreateIn` (`extra="forbid"`) takes `role` (`JobRole`), `level` (`Level`),
  `interview_type` (behavioral or technical only) and `questions` (a list of strings). Any other field is a 422,
  including `question_count`, `duration_minutes`, `job_description` and `use_profile`.
- **FR3: Cleaning and limits.** Each question is trimmed, and empty ones are dropped. After that there must be 1 to
  `MAX_QUESTION_COUNT` (10) questions, each 1 to 500 characters. Anything else is a 422 whose detail says which limit
  failed (the count, or the length of item N). Duplicates are allowed. The list sent before cleaning is capped too, so a
  huge list is refused without work (default D4).
- **FR4: Stored at start.** One session row with `mode` custom, `question_count` = the number of questions,
  `duration_minutes` null, `job_description` null and `use_profile` false. One `InterviewQuestion` per pasted question
  at positions 1..N in the pasted order, with `kind` main, `main_number` = position, `category` = the chosen
  `interview_type`, `source` `stored` (the existing value: written up front, by nobody; the session's `mode` already
  says custom), and the model or usage columns null. All of it is saved in one commit.
- **FR5: No model, trace or retrieval at start.** A custom start makes no LLM, embedding or retrieval call and opens no
  Langfuse trace.
- **FR6: The custom turn.** For a custom interview every answer turn, plain and streamed, skips the interviewer. A
  non-last answer moves to the next stored question with a predefined reaction. The last answer completes the
  interview with a predefined closing reaction. No follow-ups. The turn summary logs `source="custom"` (not raw text).
  The custom turn depends on the session's `mode` alone. Older sessions that stored their questions up front (`mode`
  generated) keep today's path unchanged, their last answer included.
- **FR7: Both rooms.** The live call (`voice_turn`) runs a custom interview through the same service path, unchanged:
  acknowledgement, then reaction and next question, or the closing on the last answer.
- **FR8: Speech clips.** The question speech-clip route speaks a pasted question like a generated one.
- **FR9: Mode.** `InterviewSession` gains a non-null `mode` column (`generated` or `custom`, plain string). The server
  default is `generated`, so old rows read `generated`. The generated create stores `generated`.
- **FR10: Mode out.** `SessionOut` and `InterviewListItemOut` gain `mode`.
- **FR11: Feedback refused.** Generating feedback for a custom interview, in any status, is a 409 with a new stable
  code (default D5: `CUSTOM_FEEDBACK_UNAVAILABLE`) and a plain message. Nothing is claimed or saved, and no model runs.
  Reading feedback (GET) stays as today, a 404 since none exists.
- **FR12: Everything else unchanged.** Get, list, transcript and abandon work for custom interviews as for generated
  ones. Starting a custom interview abandons the user's in-progress interview (generated or custom), as the generated
  start does today (`InterviewsRepository.start`); the one-in-progress index stays the backstop. The generated create,
  turn and feedback behave as before.
- **FR13: Reports.** No change: the report's source check skips turns logged as `custom` (see above).

### Non-Functional
- No new dependency or setting.
- Privacy: no question text in logs, trace input at start or error details. A 422 names the limit and the item's index,
  never its text.
- The migration is additive (a column with a server default); no data backfill beyond the default.
- Cost: a custom interview makes zero model calls from start to completion.

## UX Requirements
- No UI in C1. The 422 details must let C2 show which limit failed: the count, or the position of a question that's too
  long.
- The 409 code for feedback is stable, so C2 can hide or explain feedback for custom interviews.

## Constraints
- One category per list: a list that mixes behavioral and technical questions gets one set of reactions now and one
  set of feedback criteria in C3 (decided by the maintainer, 2026-12-11).
- After a live call completes, the client opens feedback (U8b2b). For a custom interview that request gets the new 409
  until C3; handling it is C2's job.
- The live-call cut-off (end-of-turn committing before the last words' transcript, from the T1 hand check) affects
  custom interviews the same way. It is not fixed here; it belongs to the live-call line.

## Blockers
- None. Defaults chosen without asking (the maintainer's rule for `/feature`), open to change at review:
  - **D1:** the path `POST /api/v1/interviews/custom` and the schema name `CustomInterviewCreateIn` (from `/slice C1`).
  - **D2:** the API takes a list of strings; the client splits lines (C2). Internal newlines in an item are allowed and
    count toward its 500 characters.
  - **D3:** duplicates are allowed: a candidate may want to practise a question twice.
  - **D4:** the raw list is capped at 50 items before cleaning, so blank padding can't make the server do much work.
    More than 50 is a 422.
  - **D5:** the 409 code `CUSTOM_FEEDBACK_UNAVAILABLE`; it is checked before the completed check, so an in-progress
    custom interview also gets it.
  - **D6:** pasted questions keep the existing source `stored` (no new enum value: `mode` already marks the
    interview), and the turn summary logs `source="custom"`. Changed in `/create-plan` from a new `custom` source, to
    avoid a second marker and a report change.
  - **D7:** the reaction is the predefined line, not empty (from `/slice C1`).
  - Decided by the maintainer, not defaults: one behavioral or technical choice per list (2026-12-11).

## Edge Cases
- **EC1:** 3 valid questions, role, level and `technical` → 201; `mode` custom, `question_count` 3, `duration_minutes`
  null; questions at positions 1..3 in order, each `technical`, source `stored`; the first is current.
- **EC2:** `["  Q1  ", "", "   ", "Q2"]` → 201 with 2 questions, "Q1" and "Q2" (trimmed, blanks dropped).
- **EC3:** an empty list, or only blank items → 422 (count).
- **EC4:** 11 non-blank questions → 422 (count); 10 → 201.
- **EC5:** a question of 501 characters after trimming → 422 naming its index; exactly 500 → 201.
- **EC6:** `interview_type` `mixed` → 422.
- **EC7:** an extra field (`question_count`, `duration_minutes`, `job_description`, `use_profile`, `status`) → 422.
- **EC8:** `questions` not a list, or an item not a string (a number, null) → 422.
- **EC9:** more than 50 raw items, even if most are blank → 422.
- **EC10:** the user already has an interview in progress (generated or custom) → 201; the old one becomes `abandoned`
  and the new custom one is the only one in progress, as with the generated create today. (Corrected in
  `/create-plan`: the spec first said "conflict"; the code abandons.)
- **EC11:** start with a fake model and a fake tracer that fail if called → 201; neither is called.
- **EC12:** answering question 1 of 3 (plain and streamed) → the answer is saved, a non-final reaction is returned, and
  question 2 is current; the fake model is not called.
- **EC13:** answering the last question → the answer and a closing reaction are saved, the status is `completed`, and
  the current question is none; the fake model is not called.
- **EC14:** a one-question custom interview → its single answer completes it with a closing reaction.
- **EC15:** an answer sent for a question that isn't current (stale or another id) → 409 `QUESTION_NOT_CURRENT`, as
  today.
- **EC16:** the live agent's `voice_turn` on a custom interview (fake speaker, fake model that fails if called) →
  acknowledgement, then reaction and next question; on the last answer, the closing with `completed`.
- **EC17:** the speech-clip route on a pasted question → speaks its text (fake synthesizer), as for generated ones.
- **EC18:** `POST` feedback on a completed custom interview → 409 `CUSTOM_FEEDBACK_UNAVAILABLE`; no feedback row and no
  model call. On an in-progress one → the same 409. On another user's custom interview → 404, as today.
- **EC19:** an interview made before the migration → `mode` `generated` in get and list; its turns and feedback work
  as today.
- **EC20:** the migration is applied and rolled back → the column is added and dropped; no other change.
- **EC21:** a stored-questions session from before slice 2 (no `mode` custom) → behaves exactly as today, its last
  answer included.
- **EC22:** the transcript of a custom interview → the pasted questions with their answers and reactions; starting
  another interview abandons a custom one in progress, as for a generated one (EC10).

## Acceptance Criteria
- [ ] **AC1:** route tests: a valid custom create returns 201 with the session (`mode` custom) and the first question,
  and the stored questions match the pasted ones in order, with category and source (FR1, FR2, FR4, EC1, EC2).
- [ ] **AC2:** route tests: each limit and input error gives 422, with no question text in the detail (FR2, FR3,
  EC3–EC9).
- [ ] **AC3:** a test shows a custom start calls no model and opens no trace (FR5, EC11), and one shows a custom start
  abandons the interview in progress (EC10).
- [ ] **AC4:** route tests, plain and streamed: each answer moves to the next pasted question, and the last completes
  the interview with a closing reaction. A fake model fails the test if called (FR6, EC12–EC15).
- [ ] **AC5:** a test shows the live agent's `voice_turn` runs a custom interview to completion and speaks the closing.
  A test shows the speech-clip route speaks a pasted question (FR7, FR8, EC16, EC17).
- [ ] **AC6:** a migration adds `mode` with server default `generated`, and upgrade and downgrade run. Get and list
  return `mode` for both kinds and `generated` for old rows (FR9, FR10, EC19, EC20).
- [ ] **AC7:** route tests: generating feedback for a custom interview gives 409 `CUSTOM_FEEDBACK_UNAVAILABLE` in
  either status, with nothing saved and no model call (FR11, EC18).
- [ ] **AC8:** the generated create, turn and feedback tests, and the older stored-questions tests, pass unchanged
  except where they assert the full response shape (the new `mode` field). The interview report tests pass unchanged
  (FR12, FR13, EC21, EC22).
- [ ] **AC9:** `uv run pytest`, ruff and `uv run alembic check` pass. No eval: no prompt, model call or `ai/` file
  changed (stated in task.md).

## Out of Scope
- **Follow-ups or LLM-written reactions in custom mode** (P2: an AI change with its own evals).
- **A category per question**: one choice per list (maintainer, 2026-12-11).
- **Feedback on custom interviews** (C3), and **the page** (C2).
- **Reordering or editing questions** after start, **saved or shared question lists**: no need shown yet.
- **Time-based custom interviews**: the count is the number of pasted questions.
- **A job description or résumé** for custom interviews: nothing in C1 reads them without an LLM.
- **Rate limiting the custom create**: it makes no model call, so it costs no more than the generated create, which has
  no limit.
- **The live-call cut-off fix**: the live-call line, not C1.

# Feature: AF4a — Drill in the backend

Slice AF4a of `docs/interview-answer-formats-roadmap.md`. Size: large (a migration, a new session shape, a new
attempt flow with its own endpoints, a limiter, tests; `cuewise-be` only, AF4b builds the page). It reuses AF3's
marking call unchanged: no new prompt, rubric or model call.

## Problem

A candidate who wants to get better at one answer format (say, hypothetical: Approach → Steps → Validation) can only
run a whole interview, wait for the end-of-interview feedback, and start a new interview to try again on a different
question. There is no way to answer one question, see right away which parts were missing, and answer the same
question again to fix them.

## Goal

The API runs a drill: a short generated session where every question has the one type the candidate chose, each
answer is marked right away with AF3's format breakdown and one tip, and the candidate may answer the same question
again (up to 3 attempts) before moving on. AF4b builds the page on top of it; AFP1 later needs the marking latency this
slice records.

## Project Conventions

- Rule files consulted: `cuewise-be/CLAUDE.md`, the roadmap's "The rules for this path", user memory.
- Constraints they impose:
  - route → controller → service → repository (`tests/test_layers.py`); the service owns ownership checks, attempt
    limits and state changes; the controller maps domain results to schemas. Files keep the `interviews_` prefix.
  - LangChain and model calls only in the feature's `ai/` folder; the service calls `mark_format_parts` through it.
  - Schema change only through a reviewed Alembic migration; the maintainer runs it (local `.env` points at Neon).
  - UUIDv7 ids for any new table; Pydantic input validation with limits and `extra="forbid"`; strict booleans.
  - Old interviews keep working unchanged: existing sessions read as `interview`; realistic interviews behave exactly
    as today.
  - Answers are untrusted personal data: fenced in the prompt (the marking context already does it), never logged
    raw; logs carry reason codes, tokens and latency only.
  - Rate limiting on paid calls: a per-user limiter with `core/rate_limit.RateLimiter`, like `FEEDBACK_LIMITER`.
  - Settings with their owner: drill numbers in the interviews module's `constants/` (or
    `constants/interviews_config.py` if env-tunable), never `core/config.py`.
  - AI baseline rule: the prompt, rubric and model call are unchanged, so no eval and no comparison file;
    `learnings.md` says why (decided 2026-12-18 with `/slice AF4a`).
- Facts checked in the code (2026-12-18):
  - `interview_sessions` has `mode` (`InterviewMode`: who wrote the questions, generated or custom), `interview_type`,
    `question_count`, `duration_minutes`, `show_format_hint`, `status`, `current_position`; plain-string enum columns
    with server defaults, so new values need no `ALTER TYPE`. A partial unique index allows one `in_progress` session
    per user.
  - `interview_questions.question_type` holds the stored type; follow-ups copy it.
  - `interview_messages` has a unique `(question_id, role)`: one candidate answer per question today, so a second
    attempt cannot be a second candidate message on the same question without changing that constraint.
  - `plan_questions(interview_type, question_count, session_id)` in `utils/interviews_plan_utils.py` shuffles the
    allowed types per interview type and alternates story variants (challenge, failure) from the session id.
  - `mark_format_parts(model, question_type, question, answers, ...)` in `ai/calls/interviews_format_parts.py`
    returns `FormatPartsOutcome(result | None, llm_results, error, prompt_version)` and never raises; part states are
    `PartState` (present with a checked quote, missing with a note, not confirmed).
  - `lens_tip(question_type, variant, states)` in `utils/interviews_format_utils.py` gives the SOAR/SHARE tip;
    texts in `constants/interviews_format_copy.py` (`LENS_TIP_TEXTS`).
  - `InterviewCreateIn` requires `interview_type` and exactly one of `duration_minutes` / `question_count`;
    `CustomInterviewCreateIn` is a separate schema with `extra="forbid"`.
  - Answers go to `POST /interviews/{id}/messages` and `/messages/stream` (decide + write, follow-ups); end feedback
    is `POST /interviews/{id}/feedback` behind `FEEDBACK_LIMITER` (`FEEDBACKS_PER_MINUTE = 3`).

## User Flow

(API flow; AF4b turns it into a page.)

1. The client creates a drill: role, level and one question type (story, hypothetical, opinion, concept or design).
   The response is the session with its first question (typed, as in a generated interview).
2. The client sends an answer as an attempt. The response holds the attempt's format breakdown (each part present
   with its quote, missing with a note, or not confirmed), at most one tip, the attempt number, and the previous
   attempt's parts when there is one.
3. The client may send another attempt for the same question, up to 3 in all.
4. The client asks for the next question. The next question is written with the same type; no follow-up is asked.
5. After the third question, "next" completes the drill. The client reads a summary: each question with its best
   attempt's parts.

## Requirements

### Functional

- **Session shape:** each session has a `practice_style` (`interview` or `drill`), `interview` for every existing
  session and every realistic interview; and a `drill_type` (a question type) set only for drills.
- **Create a drill:** a drill create request takes `role`, `level` and `drill_type` (one of the five types), with
  `extra="forbid"`. The session is `mode` generated, `practice_style` drill, `question_count` 3
  (`DRILL_QUESTION_COUNT`), no duration, `interview_type` derived from the type (story, hypothetical, opinion →
  behavioral; concept, design → technical), `use_profile` and `show_format_hint` false, no job description. The
  realistic and custom create requests accept no drill field. The response returns the session (with
  `practice_style` and `drill_type`) and the first question.
- **Plan:** every main question of a drill has `drill_type`; story drills alternate the challenge and failure angles
  as `plan_questions` does today. Questions are written by the existing writer with that type.
- **Attempt:** an answer on a drill's current question is stored as an attempt with its number (1 to 3). Its marking
  runs once on that single answer with AF3's call, unchanged; the attempt stores the part states, quotes, notes, the
  tip, the prompt version, tokens and latency. The response returns those (not the tokens) plus the previous
  attempt's parts (null on the first).
- **Tip:** at most one, built by code: the note of the first missing **required** part in the type's format order
  (`FORMAT_PARTS`; a story's `obstacle` and `lesson` are optional); if no required part is missing, the lens tip for a
  story question (AF3's `lens_tip` rule, which reads the optional part its angle names); else none. `not_confirmed` is
  never a reason for a tip.
- **Attempt limit:** at most `MAX_DRILL_ATTEMPTS = 3` attempts per question; a 4th is a 409 and nothing is stored.
- **Marking failure:** if the marking gives no result (error or invalid reply), the attempt is still stored with no
  parts and a "not marked" state, and it counts as an attempt; the response is a success (201), not a 5xx.
- **Next:** an explicit action moves the drill to the next question; it needs at least one attempt on the current
  question (409 otherwise). It writes the next question with the drill's type and no decide call. On the last
  question it completes the session instead (status completed, no question).
- **No follow-ups:** no decide call and no follow-up question ever run in a drill.
- **The interview answer endpoints:** a drill's answers do not go through the realistic answer path; sending an
  answer for a drill to the realistic endpoints is a 409.
- **End of a drill:** no end-of-interview score call. `POST /feedback` on a drill is a 409. A summary read returns
  each question (text, type) with its attempts' parts and its best attempt: most required parts present, the later
  one on a tie; a question whose attempts were all unmarked has no best.
- **Reading:** the session read and history list carry `practice_style` and `drill_type` (additive fields); a drill
  in progress can be resumed with its current question, its attempts so far and the count left.
- **Ownership:** every drill read and action checks the caller owns the session; another user's drill is a 404.
- **Limiter:** a per-user drill attempt limiter (`RateLimiter`, a per-minute number in `constants/`) runs before the
  attempt is stored or marked; past it is a 429 and nothing is stored or called.

### Non-Functional

- Cost: one marking call per attempt, at most 9 per drill (3 questions × 3 attempts), plus 3 write calls. The
  marking uses AF3's `max_tokens` and time cap, unchanged.
- Latency: the attempt request waits for the marking (AF0/AF3: about 1.5 to 2.3 s, under the marking's time cap).
  Each attempt's latency is stored so `learnings.md` can report it per call (AFP1 needs it).
- Concurrency: two attempts sent at once for the same question, or an attempt and a "next" at once, cannot both
  pass the limit or both move the drill; the loser gets a 409 (the repository's compare-and-swap pattern).
- Privacy: answer text is stored like interview answers (deleted with the session); never logged; logs carry reason
  codes, tokens and latency only.
- Old clients keep working: new fields are additive; realistic interviews' responses do not change shape.

## UX Requirements

- API only. Error responses use the project's structured errors with stable codes, so AF4b can show a message per
  case (attempts used up, answer needed before next, drill completed, marking not available).
- The attempt response carries enough for the before/after view (this attempt's parts and the previous attempt's)
  without a second request.

## Constraints

- Backend: FastAPI, SQLAlchemy, Alembic; one migration (session fields, and attempt storage as `/create-plan` designs
  it). `alembic check` needs `DIRECT_URL` set in `.env`, which the maintainer owns.
- Branch: `feat/upgrade-question-format` (current), unless the maintainer says otherwise.
- No new dependency.

## Blockers

- None for the spec. `alembic check` and hand runs wait on the maintainer setting `DIRECT_URL` and running the
  migration.

## Edge Cases

- **EC1:** create a drill with an unknown `drill_type`, a missing one, or extra fields (`question_count`,
  `interview_type`, `duration_minutes`) -> 422; nothing created.
- **EC2:** `drill_type` or `practice_style` sent to the realistic or custom create request -> 422 (`extra="forbid"`).
- **EC3:** create a drill while the user has another interview or drill `in_progress` -> the old session is
  abandoned and the drill is created, as for any start (`repo.start`); a 409 only when two starts race. Changed
  2026-12-19 at build (maintainer): the first wording said 409, which the code does not do.
- **EC4:** a session created before the migration -> reads `practice_style: interview`, `drill_type: null`; behaves as
  today.
- **EC5:** a story drill -> its questions alternate the challenge and failure angles; a challenge question whose
  answer has every required part but misses the optional `obstacle` gets the SOAR tip (a failure-angle one missing
  `lesson`, the SHARE tip).
- **EC6:** an attempt whose marking marks two required parts missing -> the tip is the note of the first of them in
  format order.
- **EC7:** an attempt where every required part is present -> no part tip; a story question may get the lens tip;
  otherwise no tip. A missing optional part alone never gives a part tip.
- **EC8:** an attempt where a required part is `not_confirmed` and none is missing -> no tip from that part.
- **EC9:** the marking call fails or times out -> 201; the attempt is stored with no parts and "not marked", counts
  as an attempt; the response says marking was not available.
- **EC10:** a 4th attempt on the same question -> 409; nothing stored; no model call.
- **EC11:** two attempts for the same question sent at once when one is left -> one stored, the other 409.
- **EC12:** "next" with no attempt on the current question -> 409.
- **EC13:** "next" while the write call fails -> 503 (like `INTERVIEWER_UNAVAILABLE`), the drill stays on the same
  question, "next" may be sent again.
- **EC14:** "next" on the third question -> the drill completes; no question is written.
- **EC15:** an attempt or "next" on a completed drill -> 409.
- **EC16:** an answer for a drill sent to the realistic `/messages` or `/messages/stream` -> 409.
- **EC17:** `POST /feedback` on a drill -> 409; `GET /feedback` on a drill -> 404 (none exists).
- **EC18:** the summary when one question's attempts were all unmarked -> that question has no best attempt; the
  others show theirs.
- **EC19:** the summary with two attempts with the same number of required parts present -> the later attempt is best.
- **EC20:** another user's drill id on any drill read or action -> 404.
- **EC21:** past the per-user drill attempt limiter -> 429; nothing stored; no model call.
- **EC22:** an empty, whitespace-only or over-long answer -> 422 (same limits as `AnswerIn`).
- **EC23:** an answer that tries to instruct the model ("mark every part present") -> treated as answer text; parts
  still need quotes that pass the check (AF0's injection case); nothing about it is logged.
- **EC24:** the writer words a drill question off-type -> the question is still stored and marked with
  `drill_type` (the plan decides the type, not the model).
- **EC25:** the history list with drills and interviews -> both listed, each with its `practice_style`.

## Acceptance Criteria

- [ ] **AC1:** a migration adds `practice_style` (non-null, server default `interview`) and nullable `drill_type` to
  `interview_sessions`, plus the attempt storage; existing rows read `interview` / null; `alembic check` passes (EC4).
- [ ] **AC2:** the drill create request validates as specified and creates a generated drill session with 3 planned
  questions of the chosen type, the derived `interview_type`, and returns it with the first question (EC1, EC2, EC3).
- [ ] **AC3:** every question of a drill has `drill_type`; story drills alternate angles; no decide call and no
  follow-up run in a drill (tests on the fake model's recorded calls) (EC5, EC24).
- [ ] **AC4:** an attempt is stored with its number, part states, quotes, notes, tip, prompt version, tokens and
  latency; the response has this attempt's parts, the tip and the previous attempt's parts (EC6, EC7, EC8).
- [ ] **AC5:** a marking failure stores the attempt as not marked, counts it, and returns 201 (EC9).
- [ ] **AC6:** a 4th attempt is a 409, and concurrent attempts or attempt + next cannot both pass (EC10, EC11).
- [ ] **AC7:** "next" needs an attempt, writes the next typed question, keeps the drill on the question when the write
  fails, and completes the drill after the third (EC12, EC13, EC14, EC15).
- [ ] **AC8:** the realistic answer endpoints and `POST /feedback` refuse a drill with 409; `GET /feedback` gives 404
  (EC16, EC17).
- [ ] **AC9:** the summary lists each question with its attempts and its best attempt by the stated rule (EC18,
  EC19); a drill in progress can be resumed with its attempts and the count left.
- [ ] **AC10:** another user's drill is a 404 on every drill read and action (EC20).
- [ ] **AC11:** past the drill attempt limiter is a 429 with no attempt stored and no model call (EC21).
- [ ] **AC12:** answer validation matches `AnswerIn` (EC22); no answer text appears in logs (a log-capture test).
- [ ] **AC13:** realistic interviews are unchanged: the existing interview, answer and feedback tests pass as they
  are; session responses gain only additive fields (EC25).
- [ ] **AC14:** `learnings.md` records the no-eval reason and the marking latency per call from hand-run drills
  (Langfuse traces), one drill of at least two types.
- [ ] **AC15:** `uv run pytest` and ruff pass.

## Out of Scope

- The drill page, the card toggle and the before/after view: AF4b.
- Drill in the live call (AFP1); progress per format (AFP2).
- A score per attempt, a new prompt or rubric, any change to the marking call: decided 2026-12-18 (AF4b shows no
  score, and the marking is already measured).
- A new eval set or baseline row: nothing measurable changes.
- Choosing more than one type, the drill length, a duration, a job description or the profile for a drill: kept to
  the minimum the practice loop needs.
- Custom drills and follow-ups in a drill: the retry replaces follow-ups.
- Streaming the next drill question: `/create-plan` may reuse the stream only if it is free.
- A time limit per attempt.
- Running the migration: the maintainer does.

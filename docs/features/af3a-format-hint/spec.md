# Feature: AF3a — Format hint while answering

Slice AF3a of `docs/interview-answer-formats-roadmap.md`. Size: medium (a migration, schema and service changes in
`cuewise-be`; a setup switch, a reusable card and its copy in `cuewise-fe`). Display-only: no prompt, rubric, model
call or `ai/` folder changes.

## Problem

Since AF1 every generated main question has a type (story, hypothetical, opinion, concept, design), and since AF3 the
feedback shows, after the interview, which parts of that type's format an answer had. While answering, the candidate
sees none of this: a candidate who wants to practise answering in the right shape has to guess the type and remember
the parts on their own, and only learns afterwards that "Validation" was missing.

## Goal

A candidate who switches the hint on before a generated interview sees, next to each question in the Join Now room and the live call,
the question's type and its format parts with one short line per part. With the hint off (the default), the interview
looks and behaves exactly as today. The card is a reusable component, so AF4b (drill page) shows the same card and copy.

## Project Conventions

- Rule files consulted: `cuewise-be/CLAUDE.md`, the roadmap's "The rules for this path", user memory.
- Constraints they impose:
  - route → controller → service → repository; the controller maps domain results to schemas, the service owns rules
    (`tests/test_layers.py`). Files keep the `interviews_` prefix.
  - Schema change only through a reviewed Alembic migration; the maintainer runs it (the local `.env` points at Neon).
  - Pydantic validation on every input, `extra="forbid"`; strict booleans, as `use_profile` already is.
  - Old interviews keep working unchanged: rows from before this slice read the flag as false; untyped questions
    (before AF1, and custom interviews) carry a null type and show no card.
  - Frontend code lives in `cuewise-fe`; this slice's docs live here.
  - The AI baseline rule does not apply (no prompt, rubric, model call or `ai/` change): no eval, and `learnings.md`
    says why; no comparison file.
  - No logging of answer or question text.
- Facts checked in the code (2026-12-18):
  - `interview_questions.question_type` exists (AF1), is copied from a main question to its follow-ups, and is null for
    questions from before AF1 and for custom interviews. `plan_questions` gives every generated main question a type.
  - `QuestionOut` (`schemas/interviews_schema.py`) has no `question_type` today; it is the shape of `current_question`
    in both `InterviewOut` and `AnswerOut`.
  - The streamed answer sends the next question's text in `question_delta` events and the full `AnswerOut` in `done`.
  - Custom interviews are created through `CustomInterviewCreateIn`, a separate schema with `extra="forbid"`.
  - `SessionOut` returns `use_profile`, the existing per-interview opt-in this flag mirrors.
  - Client: `constants.ts` holds `QUESTION_TYPES`, `FORMAT_PARTS` (a flat list) and `QUESTION_TYPE_LABELS`; the setup
    form is `components/setup/InterviewConfigForm.tsx` (it already has the `use_profile` switch); the lobby offers
    "Join now" and, where offered, "Join live".

## User Flow

1. On the setup page the candidate chooses a generated interview. Below the other options there is a switch "Show the
   format while I answer", off by default. For a custom interview the switch is not shown.
2. They switch it on and start the interview. The choice is stored with the interview and cannot be changed later.
3. In the lobby they pick "Join now". Next to the question they see a card such as
   `Hypothetical · Approach → Steps → Validation`, with one short line on what each part is.
4. A follow-up shows its main question's card. When the next question is streaming, the card is hidden; it comes back
   with the new question's type once the question is complete.
5. With the switch off, no card is shown. Feedback is the same either way.

## Requirements

### Functional

- **Stored choice:** each interview session has a `show_format_hint` boolean, false unless the candidate turned it on
  when creating a generated interview. Existing sessions read false.
- **Create:** the generated-interview create request accepts an optional strict boolean `show_format_hint`, default
  false. The custom-interview create request does not accept it (422 whatever its value); custom sessions store false.
- **Read:** the session in every response that returns one carries `show_format_hint`.
- **Question type:** every question returned as `current_question` (start, resume/read, answer, streamed `done`)
  carries `question_type`: the stored type, or null when there is none. Sent regardless of the flag; the flag only
  decides whether the client shows the card.
- **Card:** a reusable client component that takes a question type and renders the type's label, its parts in order,
  and one short candidate-facing line per part. The story card names STAR, CAR, PAR, SOAR and SHARE as variants of one
  structure.
- **Copy:** candidate-facing wording lives in the client's `constants.ts`, one entry per type. It is not the marking
  model's `FORMAT_PART_DEFINITIONS`. Each type's part list on the client matches the backend's `FORMAT_PARTS` for that
  type, in the same order, and a test checks it.
- **Where shown:** the Join Now room and the live call (changed 2026-12-18: the first draft said Join Now only), only when the session's flag is true and the current question has a type.
- **No effect on scoring:** planning, the interviewer's turns, feedback scoring and the format breakdown are the same
  with the flag on or off.

### Non-Functional

- No new model call, dependency or network request: the type rides on the responses the client already gets.
- Old clients keep working: the new fields are additive (the client's zod objects drop unknown keys).
- Privacy: no question or answer text is logged; the flag and the type are not personal data.

## UX Requirements

- The switch has a visible label and works by keyboard, like the existing `use_profile` switch; its helper text says
  the card shows in Join now and in the live call.
- The card sits next to (or under, on narrow screens) the question, never covering it or the recording controls.
- The card uses text, not colour alone, to name the type and parts; parts are read in order by a screen reader.
- The card does not animate in a way that distracts while recording; it does not appear and disappear within one
  question.

## Constraints

- Backend: FastAPI, SQLAlchemy, Alembic; one migration adding a non-null boolean with a server default of false.
- Frontend: Next.js in `cuewise-fe`, branch `feat/question-format-ui`.
- `alembic check` needs a working `DIRECT_URL` in `.env`, which the maintainer sets (currently commented out).

## Blockers

- None for the spec. `alembic check` and running the app by hand wait on the maintainer setting `DIRECT_URL`.

## Edge Cases

- **EC1:** create a generated interview without `show_format_hint` -> stored and returned as false.
- **EC2:** `show_format_hint` sent as `"true"`, `1` or `null` -> 422 (strict boolean, like `use_profile`).
- **EC3:** `show_format_hint` sent (true or false) on the custom-interview create request -> 422; nothing is created.
- **EC4:** a session created before the migration -> reads `show_format_hint: false`; its questions return
  `question_type: null`; no card.
- **EC5:** the current question is a follow-up -> its `question_type` is its main question's, so it shows the same card.
- **EC6:** the flag is true but the current question has no type -> no card, and no error or empty card.
- **EC7:** the flag is true and the candidate joins the live call -> the card shows there too, for the question the saved interview says is open. It follows the interview after each spoken turn, so it can show the previous question's card until the interviewer finishes speaking the new one. It is hidden once the call has ended.
- **EC8:** the next question is streaming (`question_delta` events) -> the card is hidden until `done` brings the new
  `current_question`, then shows that question's card.
- **EC9:** the stream fails or resets mid-question -> the card follows the question the client shows after the
  recovery (the existing reset/error handling); no stale card for a question that is no longer current.
- **EC10:** the candidate reloads the page mid-interview -> the read response carries the flag and the current
  question's type, so the card shows again.
- **EC11:** the interview completes -> `current_question` is null; no card.
- **EC12:** the client receives a `question_type` it does not know (a newer backend) -> expected: no card, no crash
  (the zod schema accepts only known types; the plan decides whether an unknown value fails parsing or falls back to
  null; it must not break the room).
- **EC13:** the same answer, scored with the flag on and with it off -> identical feedback input; the flag is not sent
  to any prompt.

## Acceptance Criteria

- [ ] **AC1:** a migration adds non-null `show_format_hint` (server default false) to `interview_sessions`; existing
  rows read false; `alembic check` passes.
- [ ] **AC2:** `POST` create of a generated interview stores `show_format_hint` (true when sent true, false when
  omitted) and every response's session returns it (EC1, EC2).
- [ ] **AC3:** the custom-interview create request refuses `show_format_hint` with a 422 (EC3).
- [ ] **AC4:** `current_question` in the start, read and answer responses (and the streamed `done` event) carries
  `question_type`: the stored type for a typed main question and its follow-up, null for an untyped question
  (EC4, EC5, EC11).
- [ ] **AC5:** the flag reaches no prompt and changes no planning or scoring: a test shows the turn and feedback
  calls get the same input with the flag on and off (EC13).
- [ ] **AC6:** the setup page shows the switch off by default for generated interviews, hides it for custom ones,
  and sends its value on create.
- [ ] **AC7:** in the Join Now room the card shows the current question's type label, its parts in order and one line
  per part, only when the flag is true and the question has a type (EC6, EC10); a follow-up shows its main
  question's card (EC5); the live call shows the same card (EC7).
- [ ] **AC8:** while a question streams, no card is shown; it appears with the `done` event's question (EC8, EC9).
- [ ] **AC9:** the card is one reusable component taking a question type, with its copy in `constants.ts`; the story
  card names STAR, CAR, PAR, SOAR and SHARE as variants of one structure.
- [ ] **AC10:** a client test checks each type's parts list matches the backend's `FORMAT_PARTS` for that type, in
  order (the list is mirrored in the test or a fixture with a note naming the backend file).
- [ ] **AC11:** one interview of each of two question types run by hand in Join Now, switch on and off, steps written
  to `learnings.md`, with the no-eval reason.
- [ ] **AC12:** BE `uv run pytest`, ruff and `alembic check` pass; FE `npm test`, `npm run lint`, `npx tsc --noEmit`
  and `npm run build` pass.

## Out of Scope

- Per-part tips or the SOAR/SHARE angle on the card: that is AF3's lens tip in feedback.
- A hint that changes with the level, hiding the type in feedback, comparing scores with and without the hint (AFP2
  may use the stored flag later).
- A global "always on" preference, or changing the switch once the interview has started.
- A card on past questions in the transcript (`TranscriptItemOut` stays as it is).
- Drill mode's own card toggle (AF4b reuses the card, keeps its own toggle).
- Running the migration: the maintainer does.

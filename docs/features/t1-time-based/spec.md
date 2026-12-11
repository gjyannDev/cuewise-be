# Feature: T1 — Time-based interviews

## Problem
A candidate setting up a practice interview picks a number of questions (1 to 10). That number says little about what
they actually have: a free 10 minutes before a meeting. They guess a count, and the interview runs shorter or longer
than the time they had.

## Goal
- The setup form offers 5, 10 or 15 minutes instead of a question count. The backend turns the minutes into a number of
  main questions at 1.5 min each (the maintainer's rate), so the interview fits the time chosen.
- New interviews show their length in minutes ("about 10 min") wherever the app shows the length today; older ones
  keep showing their question count.
- A main question gets at most one follow-up instead of two (maintainer's decision, 2026-12-11), so an interview's
  length depends less on how often the model digs in.
- Nothing else about an interview changes: prompts, the turn, completion, feedback and reports still read
  `question_count`.

## Project Conventions
- Rules consulted: `cuewise-be/CLAUDE.md` (layers, UUIDs, Alembic, Pydantic limits, tests, no PII in logs),
  `docs/interview-modes-roadmap.md` (rules for the path, the T1 section hardened 2026-12-11 by `/slice T1`), and the
  maintainer's memory notes (defaults over confirmation questions, the maintainer runs evals and hand checks).
- Constraints they put on this feature:
  - Backend: route → controller → service → repository; the mapping is a business rule, so it lives in the service.
  - The rate and the minute choices are constants in `constants/interviews_constants.py`, next to `MAX_QUESTION_COUNT`
    (decided once, changed by code review, not per environment). Nothing goes in `core/config.py`.
  - The new column comes through a reviewed Alembic migration; nothing by hand, no `create_all`.
  - Input is validated by `InterviewCreateIn` (`extra="forbid"`, `strict=True` on numbers).
  - Frontend code lives in `cuewise-fe`; copy in `src/modules/interviews/constants.ts`; tests with Vitest + Testing
    Library, no jest-dom; lint rule `react-hooks/set-state-in-effect`.
  - One AI change, exempt from the eval rule: `MAX_FOLLOW_UPS` 2 → 1 (the roadmap's rules, exception decided
    2026-12-11 by the maintainer). No eval run, no comparison file, no baseline row. The exception covers that constant
    only; nothing else in T1 touches a prompt, a model call or an `ai/` file.

### What the code already shows (graphify, reads)
- `MAX_FOLLOW_UPS = 2` (`constants/interviews_constants.py:177`). Code enforces it in `plan_write` and `apply_limits`
  (`ai/turn/interviews_turn_limits.py`); the follow-up decision prompt reads it as `{{max_follow_ups}}`, and the context
  text says "Follow-ups left for this question: N of M" and "Write follow-up N of at most M". So the prompt files and
  the registry don't change. Tests written for 2: `routes/test_follow_ups.py` (`== 2`, "exactly two per main
  question") and three status strings in `ai/context/test_context_strategies.py`.
- `InterviewSession` (`dependencies/models/interviews_model.py`) has `question_count` (int, not null) and `created_at`;
  `InterviewMessage` has `created_at` (answers and reactions only; questions are `InterviewQuestion` rows without one).
- `InterviewCreateIn` (`schemas/interviews_schema.py:83`) takes `question_count: int` (1..10, strict). The service's
  `start` builds the session with `**data.model_dump()` and an `InterviewSetup` with `data.question_count`.
- `SessionOut` and `InterviewListItemOut` return `question_count`; the list item also has `answered_count`
  ("answered 2 of 5").
- Other callers of the create route send `question_count`: `tests/live/live_caller.py` (the scripted live runs set it to
  the number of scripted answers, e.g. 10 for part B, 3 for part C), `tests/modules/interviews/conftest.py` `_start`,
  and the create and list route tests. The eval tooling never calls the route; it builds its inputs from
  `case.setup.question_count`.
- The `start-interview` trace records `data.model_dump()` as its input, so `duration_minutes` shows in Langfuse with no
  extra code.

## User Flow
1. The candidate opens the setup form. Where the question count was, they pick 5, 10 or 15 minutes (10 preselected).
2. They start the interview. The backend works out the number of main questions (at 1.5 min each: 3, 6 or 10) and starts
   as today.
3. The room shows "about 10 min" in its title bar; the progress bar still says "Question 2 of 4".
4. The interview ends after the mapped number of main questions, as any interview does; feedback works as today.
5. On the dashboard's continue card, the new interview shows "about 10 min"; interviews made before T1 still show
   their question count. History's progress column stays "2 of 4".

## Requirements

### Functional
- **FR1: Minutes in.** The create route accepts `duration_minutes`, one of 5, 10 or 15 (strict int).
- **FR2: The mapping.** The service sets `question_count = floor(duration_minutes / MINUTES_PER_MAIN_QUESTION)`, at least
  `MIN_QUESTION_COUNT` (1) and at most `MAX_QUESTION_COUNT` (10). It stores both `duration_minutes` and the derived
  `question_count`.
- **FR3: The rate.** `MINUTES_PER_MAIN_QUESTION = 1.5` (decided 2026-12-11, the maintainer): one main question and its
  one follow-up together. Not measured; the hand check's real lengths (AC7) show whether it holds.
- **FR4: One length field.** A create request carries exactly one of `duration_minutes` and `question_count` (default
  D2). Both, or neither, is a 422. `question_count` alone keeps today's behaviour and stores `duration_minutes` as null;
  the client app stops sending it, but the live caller, the test fixtures and scripts keep exact counts.
- **FR5: Storage.** `InterviewSession` gains a nullable `duration_minutes` column through an Alembic migration. Existing
  rows stay null.
- **FR6: Minutes out.** `SessionOut` and `InterviewListItemOut` gain `duration_minutes: int | None`.
- **FR7: Client setup.** The setup form replaces its question-count field with a 5 / 10 / 15 minute choice and sends
  `duration_minutes`, never `question_count`.
- **FR8: Client display.** Wherever the client shows an interview's length today, it shows "about N min" when
  `duration_minutes` is set and the question count when it is null: the dashboard's continue card, the room title bar,
  the lobby summary (its "about N min" uses `duration_minutes` instead of the client's estimate) and the setup form's
  summary. The room's progress bar and the history table's progress column ("2 of 4") stay in questions (found in
  `/create-plan`: history has no length column).
- **FR9: Nothing else moves.** Prompts, the turn, completion, feedback, reports and the eval tooling keep reading
  `question_count`, unchanged.
- **FR10: One follow-up.** `MAX_FOLLOW_UPS` becomes 1: after one follow-up on a main question, the code moves on (or
  completes after the last main question) whatever the model decides, as the cap works today. Applies to every new
  turn, in both rooms; old interviews' saved rows are not touched.

### Non-Functional
- No new dependency, route or setting.
- Privacy: nothing new is logged; `duration_minutes` is not personal data.
- The migration is additive and nullable: no backfill, no lock beyond adding a column.

## UX Requirements
- The minute choice is a single-select control with three options, labelled "5 min", "10 min" and "15 min" (default D3);
  10 is preselected (default D4). Keyboard and screen reader use as the field it replaces.
- Length copy (default D1): "about N min" for new interviews; old ones keep today's count copy. Copy in `constants.ts`.
- A 422 from the create route shows the form's existing generic error, as today.

## Constraints
- The mapping only sets how many main questions there are; follow-ups (at most one each) and answer length still
  decide the real time. The rate's median absorbs the average follow-up, not the spread.
- The rate is a judgement, not a measurement: a candidate who answers at length, with a follow-up on every main
  question, can run past the minutes chosen. P1 (time cap) covers that if the hand check shows it.

## Blockers
- None. Defaults chosen without asking (the maintainer's rule for `/feature`), open to change at review:
  - D1: the copy "about N min".
  - D2: `question_count` stays accepted as the alternative to `duration_minutes` (exactly one), so `live_caller.py`,
    the test fixtures and scripts keep exact counts. This overrules the roadmap's "a `question_count` sent by the
    client is a 422" from `/slice T1`; the roadmap is updated to match.
  - D3: option labels "5 min", "10 min", "15 min".
  - D4: 10 minutes preselected.
  - D5: rounding down with a floor of 1 (from `/slice T1`).
  - Rate 1.5 min per main question: decided by the maintainer (2026-12-11), not a default.

## Edge Cases
- **EC1:** `duration_minutes` 5, 10 or 15 → 201; `question_count` = floor(minutes / rate), between 1 and 10;
  `duration_minutes` saved and returned.
- **EC2:** a rate that would give more than 10 (for example 1.0 and 15 min) → `question_count` 10 (cap).
- **EC3:** a rate that would give 0 (for example 6.0 and 5 min) → `question_count` 1 (floor).
- **EC4:** `duration_minutes` 7, 0, -5, 20, 10.0, "10" or null → 422.
- **EC5:** both `duration_minutes` and `question_count` sent → 422.
- **EC6:** neither sent → 422.
- **EC7:** `question_count` alone (3) → 201 as today; `duration_minutes` null in the row and the response.
- **EC8:** an interview made before the migration → `duration_minutes` null in the session, list and detail responses;
  the client shows its question count.
- **EC9:** a new interview on the dashboard card, the room title bar and the lobby summary → "about 10 min"; the
  progress bar → "Question N of M" and history's progress → "N of M", with M the mapped count.
- **EC10:** 15 minutes at 1.5 → exactly 10, the cap; no rounding needed.
- **EC11:** an interview with follow-ups → the follow-ups don't change `question_count` or the progress bar's M, as today.
- **EC12:** the migration is applied and rolled back → the column is added and dropped; no other change.
- **EC13:** a model that always asks for a follow-up → exactly one follow-up per main question, the second request
  overridden as `cap_reached`.
- **EC14:** an interview in progress at deploy time whose current main question already had 2 follow-ups → the next
  answer moves on (follow-ups left is negative, which the cap treats as none left).

## Acceptance Criteria
- [ ] **AC1:** `MINUTES_PER_MAIN_QUESTION` is 1.5, and a test pins the mapping 5 → 3, 10 → 6, 15 → 10 (FR3, EC10).
- [ ] **AC2:** route tests: 5, 10 and 15 minutes create interviews with the mapped `question_count` and return
  `duration_minutes` (EC1); with the rate patched, the cap and the floor hold (EC2, EC3).
- [ ] **AC3:** route tests: the invalid minute values, both fields, and neither field each give 422 (EC4, EC5, EC6);
  `question_count` alone still creates with `duration_minutes` null (EC7).
- [ ] **AC4:** a migration adds the nullable `duration_minutes` column; upgrade and downgrade run; the list and detail
  responses return `duration_minutes: null` for a row without it (FR5, EC8, EC12).
- [ ] **AC5:** client tests: the setup form shows three minute options with 10 preselected and sends
  `duration_minutes` without `question_count` (FR7).
- [ ] **AC6:** client tests: each place that shows an interview's length shows "about N min" when `duration_minutes` is
  set and the question count when it is null; the progress bar stays "Question N of M" (FR8, EC8, EC9).
- [ ] **AC7:** checked by hand (the maintainer): one interview from Join now and one from Join live, started with
  minutes, end after the mapped number of main questions; `learnings.md` records each one's real length against the
  minutes chosen (for P1).
- [ ] **AC8:** backend: `uv run pytest` and ruff pass, with the existing turn, feedback and eval tests unchanged except
  the ones written for a cap of 2. Frontend: `npm test`, `npm run lint`, `npx tsc --noEmit` and `npm run build` pass.
  The spec states no eval, by the exception for `MAX_FOLLOW_UPS`.
- [ ] **AC9:** tests: a model that always follows up gets exactly one follow-up per main question (`cap_reached` on the
  second) and the context status strings say "of 1" (FR10, EC13, EC14).

## Out of Scope
- **A time cap** that ends the interview when the minutes run out (P1, only if real interviews run long).
- **A running clock** in either room.
- **Durations other than 5, 10 and 15**, or a custom minute value.
- **Changing the prompts' "question N of M"** or any prompt file: the follow-up cap reaches the prompt only as its
  existing variable.
- **An eval run for the follow-up cap** (the maintainer's exception, 2026-12-11).
- **Time-based custom interviews** (the C slices use the pasted count).
- **Backfilling `duration_minutes`** for old interviews: their count is what the candidate chose.
- **Removing `question_count` from the create route** (D2): the live caller and test fixtures need exact counts.

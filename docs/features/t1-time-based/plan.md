# Implementation Plan: T1 — Time-based interviews

## Overview
The setup form offers 5, 10 or 15 minutes; the backend turns the minutes into a main-question count at 1.5 min each
rate and stores both, and the client shows "about N min" for new interviews, so a candidate practises for the time they
have without anything else in an interview changing.

## Architecture & Design
Backend: `InterviewCreateIn` takes exactly one of `duration_minutes` and `question_count`; the service's `start` derives
`question_count` from the minutes through a pure helper in `interviews_utils.py` (rate and choices are constants) and
saves both; a nullable column holds the minutes; `SessionOut` and `InterviewListItemOut` return them. Everything
downstream (prompts, turn, completion, feedback, evals) keeps reading `question_count`, untouched. Frontend
(`cuewise-fe`): the form's slider becomes a segmented 5 / 10 / 15 choice, the zod schemas carry `duration_minutes`, and
one format helper picks "about N min" or "N questions" for the title bar, the dashboard card, the lobby and the setup
summary.

## Approaches Considered

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. Backend maps minutes → count, stores both (spec FR2, FR5) | One rule in one place; old rows and every reader of `question_count` untouched; needs a migration | **Yes** — settled by the spec and `/slice T1`; business rule in the service (CLAUDE.md layers) |
| B. Client maps minutes → count and sends `question_count` | No backend change, but the rate lives in the client, the API can't tell minutes from counts, and the display has nothing to read | No — spec FR1/FR6; the rule would sit outside the service |
| C. Derive the count in a schema `model_validator` | Fewer lines, but a business rule in a Pydantic schema and the rate imported into `schemas/` | No — CLAUDE.md puts business rules in services; the schema only checks "exactly one" and the allowed values |

## Spec Requirements -> Implementation
- FR2 (mapping), FR3 (rate 1.5), constants -> Step 2
- FR1, FR4 (input, exactly one) -> Step 3
- FR5 (column), FR6 (output) -> Step 4
- FR2 wired into `start` -> Step 5
- FR7 (form), FR8 (display) -> Steps 6–8
- FR9 (nothing else moves) -> Step 5 and the gates (existing turn, feedback, eval tests unchanged)
- FR10 (one follow-up) -> Step 5b
- AC7 (hand check) -> Step 9

## Implementation Steps
Checkpoint interval: after Step 5b (backend done, before the frontend repo)

1. **(Dropped.)** The dev-database measurement is gone: the maintainer set the rate to 1.5 min per main question
   (2026-12-11). Step numbers stay as they were so the review and coverage map still line up.
2. **Constants and the mapping helper.** `MINUTES_PER_MAIN_QUESTION = 1.5` and `DURATION_MINUTES_CHOICES =
   (5, 10, 15)` in `interviews_constants.py` next to `MAX_QUESTION_COUNT`; a pure `question_count_for_minutes(minutes,
   rate=MINUTES_PER_MAIN_QUESTION)` in `interviews_utils.py`: floor, at least `MIN_QUESTION_COUNT`, at most
   `MAX_QUESTION_COUNT`. — Files: `app/modules/interviews/constants/interviews_constants.py`,
   `app/modules/interviews/utils/interviews_utils.py`, new `tests/modules/interviews/utils/test_question_count_for_minutes.py`
   — Verify: `uv run pytest tests/modules/interviews/utils/test_question_count_for_minutes.py` + gates — Test: first.
   Seam (user-confirmed): `question_count_for_minutes(minutes, rate)`. Slices: the default rate gives 5→3, 10→6,
   15→10 (EC1, EC10, AC1); rate 1.0 and 15 → 10 (EC2); rate 6.0 and 5 → 1 (EC3).
3. **Create input.** `InterviewCreateIn`: `duration_minutes: int | None` (strict, must be in
   `DURATION_MINUTES_CHOICES`) and `question_count: int | None` (strict, 1..10 as today); a `model_validator` requires
   exactly one. Watch: strict mode must refuse `10.0` and `"10"` (a `Literal` alone may accept `10.0`; test it). —
   Files: `app/modules/interviews/schemas/interviews_schema.py`,
   `tests/modules/interviews/routes/test_create_interview.py` — Verify: `uv run pytest
   tests/modules/interviews/routes/test_create_interview.py` + gates — Test: first. Seam (user-confirmed): `POST
   /api/v1/interviews`. Slices: each invalid minute value 422 (EC4); both fields 422 (EC5); neither 422 (EC6); the
   existing count-validation params keep passing.
4. **Column, migration and output.** `duration_minutes: Mapped[int | None]` on `InterviewSession`; a new Alembic
   revision after head `b8f3a2c91d6e` that adds the nullable column (downgrade drops it), reviewed by hand;
   `duration_minutes: int | None` on `SessionOut` and `InterviewListItemOut`; the controller's `list_interviews` passes
   it. — Files: `app/modules/interviews/dependencies/models/interviews_model.py`, new `alembic/versions/<rev>_add_duration_minutes.py`,
   `app/modules/interviews/schemas/interviews_schema.py`, `app/modules/interviews/controllers/interviews_controller.py`,
   `tests/modules/interviews/routes/test_list_interviews.py` — Verify: `uv run alembic upgrade head`, `uv run alembic
   downgrade -1`, `uv run alembic upgrade head`; `uv run pytest tests/modules/interviews/routes` + gates — Test: after.
   Covers EC8 (a session created with `question_count` returns `duration_minutes: null` in detail and list), EC12.
5. **Wire the mapping into `start`.** When `duration_minutes` is set, `start` derives `question_count` with the helper
   and uses it for the session row and the `InterviewSetup`; when `question_count` is sent, behaviour is today's with
   `duration_minutes` null. The `start-interview` trace input already carries both. — Files:
   `app/modules/interviews/services/interviews_service.py`, `tests/modules/interviews/routes/test_create_interview.py`
   — Verify: `uv run pytest tests/modules/interviews` + gates — Test: first. Seam (user-confirmed): `POST
   /api/v1/interviews`. Slices: 5/10/15 minutes → 201 with the mapped `question_count` and `duration_minutes` in the
   response (EC1); `question_count` 3 alone → 201, `duration_minutes` null (EC7). EC11: the existing turn tests pass
   unchanged.
5b. **One follow-up per main question** (no eval: the maintainer's exception, roadmap rules). First update the tests
   written for 2 so they expect 1: `test_follow_ups.py` (a model that always follows up gets exactly one follow-up per
   main question, `cap_reached` on the second; the `== 2` assert becomes `== 1`), and the status strings in
   `test_context_strategies.py` ("of 1"; pick turn data that is valid under a cap of 1). See them fail, then set
   `MAX_FOLLOW_UPS = 1`. No prompt file or registry change (the prompt reads `{{max_follow_ups}}`). Add one test for
   EC14: a thread that already has 2 follow-ups moves on. — Files:
   `app/modules/interviews/constants/interviews_constants.py`, `tests/modules/interviews/routes/test_follow_ups.py`,
   `tests/modules/interviews/ai/context/test_context_strategies.py`, and (found while implementing, task.md
   Deviations) `tests/modules/interviews/ai/context/test_profile_context.py` (golden prompt hashes),
   `tests/modules/interviews/tooling/reports/test_interview_report.py` and
   `tests/modules/interviews/tooling/data/legacy_interview_report.txt`, new
   `tests/modules/interviews/ai/turn/test_turn_limits.py` (EC14) — Verify: `uv run pytest tests/modules/interviews`
   + gates — Test: first. Seam: the existing ones, the answer route through the `answer` fixture with the fake model, and the
   context strategies' status output. Slices: EC13, then the status strings, then EC14.
6. **FE schemas, constants and the format helper** (`cuewise-fe`). `DURATION_MINUTES_OPTIONS` (5, 10, 15 with labels
   "5 min" … ) and `duration_minutes: 10` in `DEFAULT_START_VALUES` replacing `question_count`; the start-form zod
   schema takes `duration_minutes` (one of the three) instead of `question_count`; the session and list-item schemas
   gain `duration_minutes: number | null`; `formatInterviewLength(session)` → "about N min" or `formatQuestionCount`;
   `formatLobbySummary` uses `duration_minutes` for its "about N min" when set, else `estimateMinutes`; drop
   `MIN_QUESTION_COUNT` / `MAX_QUESTION_COUNT` if nothing else uses them. `interview.utils.ts`: `FORM_FIELDS` and the
   non-profile 409 mapping move from `question_count` to `duration_minutes`. — Files: `src/modules/interviews/constants.ts`,
   `src/modules/interviews/schemas/interviews.schema.ts`, `src/modules/interviews/utils/format.utils.ts`,
   `src/modules/interviews/utils/interview.utils.ts`, and their tests in `tests/modules/interviews/{schemas,utils}/` —
   Verify: `npm test -- tests/modules/interviews/utils tests/modules/interviews/schemas` + FE gates — Test: first.
   Seam (user-confirmed): `formatInterviewLength`, `formatLobbySummary`, the start-form schema. Slices: minutes session
   → "about 10 min", null → "4 questions" (EC8, EC9); lobby summary with and without minutes; schema accepts 5/10/15
   and refuses 7 and a missing value.
7. **FE setup form.** Replace the `SliderField` with a segmented `RadioGroupField` on `duration_minutes` (the level
   field's pattern), card copy for minutes, the summary's "Length" row from the chosen minutes. — Files:
   `src/modules/interviews/components/setup/InterviewConfigForm.tsx`, `src/shared/forms/RadioGroupField.tsx` (numeric option
   values; found while implementing, task.md Deviations), new
   `tests/modules/interviews/components/setup/InterviewConfigForm.test.tsx` (new folder) — Verify: `npm test --
   tests/modules/interviews/components/setup` + FE gates — Test: after. Covers AC5: three options, 10 checked, the
   submitted request has `duration_minutes` and no `question_count`.
8. **FE display.** `InterviewTitleBar` and `ContinueInterviewCard` show `formatInterviewLength`; the progress bar,
   `aria-valuetext` and the history progress column keep `question_count`. — Files:
   `src/modules/interviews/components/room/InterviewTitleBar.tsx`,
   `src/modules/interviews/components/dashboard/ContinueInterviewCard.tsx`, new
   `tests/modules/interviews/components/room/InterviewTitleBar.test.tsx` and
   `tests/modules/interviews/components/dashboard/ContinueInterviewCard.test.tsx` (new folder) — Verify: `npm test` +
   FE gates — Test: after. Covers AC6, EC9: minutes
   session → "about 10 min" and the bar still "Question 1 of 4"; old session → "5 questions".
9. **Hand check and wrap-up.** The maintainer starts one interview from Join now and one from Join live with minutes;
   both end after the mapped count; `learnings.md` gets each real length against the minutes chosen. Then `graphify
   update .`. — Files: `docs/features/t1-time-based/learnings.md`, `task.md` — Verify: the learnings rows exist; all
   gates — Test: skip (manual, AC7).

## Affected Files & Patterns
- Files: as named per step above.
- Patterns: the `strict=True` + `extra="forbid"` style of `InterviewCreateIn`; nullable plain columns like
  `job_description`; the level field's segmented `RadioGroupField`; `formatQuestionCount` / `formatLobbySummary` in
  `format.utils.ts`; copy in `constants.ts`; tests without jest-dom (attribute and text checks).
- Not touched: `tests/live/live_caller.py`, `tests/modules/interviews/conftest.py`, the eval tooling and data (they keep
  sending `question_count`, which D2 keeps valid), history columns, `use-interview-answer.ts`, `transcript.utils.ts`.
- Risks: `**data.model_dump()` in `start` would pass `question_count=None` for a minutes request; Step 5 must set the
  derived count before building the row. Strict `int` vs `Literal` accepting `10.0` (Step 3 test). The 1.5 rate is a
  judgement: long answers with a follow-up on every main question can run past the minutes (AC7 records it for P1).
  An interview in progress at deploy
  whose thread already has 2 follow-ups gets "Follow-ups left: -1 of 1" in its decide status for one turn; the cap
  still moves on (EC14), so it is left as is.

## Testing Strategy
- Framework & command: backend `uv run pytest` (pytest); frontend `npm test` (Vitest + Testing Library + happy-dom, no
  jest-dom).
- Gate commands: backend `uv run pytest` (includes `tests/test_layers.py`), `uv run --with ruff ruff check .`; frontend
  `npm test`, `npm run lint`, `npx tsc --noEmit`, and `npm run build` at the end of Step 8.
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 2 | first | rate 1.5 and the 3/6/10 mapping pinned |
| AC2 | 2, 5 | first | helper for cap/floor, route for 5/10/15 |
| AC3 | 3, 5 | first | 422s in Step 3; `question_count` alone in Step 5 |
| AC4 | 4 | after | migration up/down/up + null in responses |
| AC5 | 6, 7 | first / after | schema in 6, form in 7 |
| AC6 | 6, 8 | first / after | helper in 6, components in 8 |
| AC7 | 9 | skip | maintainer's hand check |
| AC8 | all | gates | full suites at Step 5b (BE) and Step 8 (FE) |
| EC1 | 2, 5 | first | |
| EC2, EC3 | 2 | first | rate passed to the helper |
| EC4, EC5, EC6 | 3 | first | |
| EC7 | 5 | first | |
| EC8 | 4, 6, 8 | after / first | |
| EC9 | 6, 8 | first / after | |
| EC10 | 2 | first | 15 min → exactly 10 |
| EC11 | 5 | gates | existing turn tests unchanged |
| EC12 | 4 | after | alembic up/down/up |
| EC13 | 5b | first | always-follow-up model, `cap_reached` on the second |
| EC14 | 5b | first | a thread with 2 follow-ups already moves on |
| AC9 | 5b | first | status strings "of 1" |

- Must verify, not assume: Pydantic strict behaviour for `10.0` / `"10"`; the generated migration contains only the
  column (autogenerate can pick up unrelated drift).
- Open questions: none.
- Known baseline failures: none seen.

## Blockers & Resolutions
- Live caller and fixtures send `question_count` -> D2 keeps it valid (exactly one field).
- The FE's 409 NOT_ENOUGH_QUESTIONS mapping points at `question_count` -> moves to `duration_minutes` (the backend no
  longer raises it; harmless either way).
- FE already shows "about N min" in the lobby from its own estimate (`MINUTES_PER_QUESTION = 3`) -> uses
  `duration_minutes` when set; the estimate stays for old interviews.

## Trade-offs & Rationale
- Constants, not settings -> decided once (1.5, the maintainer), changed by review; no `.env.example` churn.
- Pure helper with the rate as a parameter -> cap and floor testable without patching module constants.
- Keep `question_count` input -> zero changes to the live caller, fixtures and ~10 route tests.

## Project Rules Applied
- `cuewise-be/CLAUDE.md` layers: the mapping in the service, the helper in `utils/`, the schema only validates.
- UUIDs, Alembic-only schema change, reviewed migration; Pydantic limits with `extra="forbid"` and strict numbers.
- No PII in logs: nothing new is logged.
- AI change exempt from the eval rule: `MAX_FOLLOW_UPS` 2 → 1 (Step 5b; the maintainer's exception, written in the
  roadmap's rules). Nothing else is an AI change.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx | create path, schemas, controller list, live caller and fixtures, FE usages of `question_count` |
| grilling | test seams confirmed (pure util + route; format util + components) |
| ponytail | constants over settings; keep `question_count` input; one FE format helper |
| sqlalchemy-alembic | nullable additive column, review autogenerate output (Step 4) |

## Ready to Implement
- Every FR, AC and EC mapped with a test mode; checkpoint after Step 5b. Spec FR8 was corrected to the real components.

## Plan Review
Reviewed: 2026-12-11 | Level: low | Plan hash: e047fe38 | HEAD: 0cd1fa8
Verdict: ready
Checked against code: 24 claims (0 graphify, 9 ctx_search, 15 ctx_read/ctx_shell): 23 ok, 1 failed, 0 unverified
Findings:
- [nit] Step 4 bundles model, migration, schemas and controller; kept, it is one column end to end
Fixed: [blocker] Step 1 timed questions from `InterviewMessage` (questions have no `created_at`); since moot, Step 1
was dropped when the maintainer set the rate to 1.5 (plan re-hashed, no new claims); [should-fix] Step 7/8 FE test
paths, now exact new files; [nit] gate line credited ruff with `test_layers.py`; [nit] 200-line cap | Left open: none

# Implementation Plan: AF4a — Drill in the backend

## Overview
A drill session in the API: 3 generated questions of one chosen type, each answer marked at once with AF3's unchanged
`mark_format_parts` plus a code-built tip, up to 3 attempts per question, an explicit "next", and a summary of best
attempts (spec: `docs/features/af4a-drill-backend/spec.md`).

## Architecture & Design
Two new columns on `interview_sessions` (`practice_style`, `drill_type`) and one new table `interview_drill_attempts`.
A new `DrillService` (create, attempt, next, read) with its own controller, dependencies and routes in the interviews
module; it calls the interviewer's existing `first_question` (write call, no decide) for every drill question and
`mark_format_parts` for every attempt. Realistic interviews keep their code paths; they only gain 409 guards against
drill sessions and two additive response fields.

## Approaches Considered

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. New `interview_drill_attempts` table, own `DrillService` and endpoints | One table and one service more; nothing that reads `interview_messages` (transcript, feedback, live) changes | **Yes**: maintainer's choice 2026-12-18; keeps "old interviews keep working unchanged" (roadmap rule) |
| B. Attempts as candidate messages, widen the `(question_id, role)` unique with an attempt number | No new table, but every reader assuming one answer per question must be checked and retested | No: wide blast radius for a drill-only need |
| C. Drill as a branch inside `AnswerService` / `/messages` | Reuses the endpoint, but mixes decide/follow-up turn logic with attempt logic in a 441-line service with a cc=40 stream | No: separation of concerns (CLAUDE.md) |

Marking: AF3's call unchanged, no new prompt (decided in `/slice AF4a`, 2026-12-18; spec settled it).

## Spec Requirements -> Implementation
- Session shape (practice_style, drill_type) -> Steps 2, 3
- Create a drill (schema, derived interview_type, fixed count, first question) -> Step 4
- Plan (one type, story angles) -> Step 1 (helper), Step 4 (use)
- Attempt (marking, stored fields, previous parts), Tip, Attempt limit, Marking failure, Limiter -> Steps 1, 5
- Next, No follow-ups, End of a drill (complete, summary, best attempt), Reading/resume -> Steps 1, 6
- Realistic endpoints refuse drills; POST feedback 409; live call 409; history carries the new fields -> Step 7
- Ownership -> Steps 4–6 (via `owned_session`)
- Non-functional (cost, latency stored, concurrency, privacy, additive fields) -> Steps 3, 5, 6, 7; learnings Step 8

## Implementation Steps
Checkpoint interval: every 3 steps.

1. **Pure helpers** — add `drill_tip(question_type, variant, states)` (the fixed `MISSING_SENTENCES` text of the first
   missing *required* part in `FORMAT_PARTS` order, else the `LENS_TIP_TEXTS` text from `lens_tip`, else None;
   `not_confirmed` never counts) and `best_attempt(question_type, attempts)` (the index of the attempt with the most
   required parts present, later on a tie, unmarked attempts (None) never best, None if all unmarked) to
   `utils/interviews_format_utils.py`; give `plan_questions` an optional `drill_type` argument so a drill plans only
   that type while story variants still alternate (default behaviour unchanged). Changed 2026-12-19 at build: the
   notes are fixed copy, so no `notes` argument; `best_attempt` needs the type to know the required parts. Constants
   `PracticeStyle` (StrEnum `interview`/`drill`), `DRILL_QUESTION_COUNT = 3`, `MAX_DRILL_ATTEMPTS = 3`,
   `DRILL_ATTEMPTS_PER_MINUTE = 6` in `constants/interviews_constants.py`; the type → interview type map beside
   `TYPE_CATEGORY` in `constants/interviews_formats.py`.
   — Files: `app/modules/interviews/utils/interviews_format_utils.py`, `app/modules/interviews/utils/interviews_plan_utils.py`,
   `app/modules/interviews/constants/interviews_constants.py`, `app/modules/interviews/constants/interviews_formats.py`,
   `tests/modules/interviews/utils/test_format_utils.py`, `tests/modules/interviews/utils/test_interviews_plan.py`
   — Verify: `uv run pytest tests/modules/interviews/utils/test_format_utils.py tests/modules/interviews/utils/test_interviews_plan.py` + gate commands
   — Test: first. Seam (user-confirmed 2026-12-18): `drill_tip`, `best_attempt`, `plan_questions`. Slices in order:
   EC6 → EC7 → EC8 → EC5 (tip) → EC19 → EC18 (best) → AC3 single-type plan with story angles.

2. **Errors** — in `app/core/errors.py`: `DrillAttemptsUsedError` (409 `DRILL_ATTEMPTS_USED`), `DrillAnswerNeededError`
   (409 `DRILL_ANSWER_NEEDED`), `DrillSessionError` (409 `DRILL_SESSION`: a realistic endpoint got a drill),
   `NotADrillError` (409 `NOT_A_DRILL`: a drill endpoint got an interview). Generic messages, no ids or text.
   — Files: `app/core/errors.py` — Verify: gate commands (used and asserted from Step 4 on) — Test: skip (declarations only)

3. **Model + migration** — `InterviewSession.practice_style` (String(16), non-null, default and server default
   `interview`, like `mode`) and `drill_type` (String(32), nullable, like `question_type`). New
   `InterviewDrillAttempt(UUIDPrimaryKeyMixin, Base)`: `session_id` and `question_id` FKs with `ondelete="CASCADE"`,
   `attempt_number`, `answer` (Text), `marked` (bool), `parts` (JSON, null when unmarked: part, state, quote, note),
   `tip` (String, null), `model`, `prompt_version`, `prompt_tokens`, `completion_tokens`, `latency_ms`, `created_at`;
   `UniqueConstraint(question_id, attempt_number)` (the race backstop) and an index on `(session_id, id)`. One
   hand-reviewed Alembic revision, `down_revision = "b3e7d1f94a62"`. Never run against Neon; the maintainer runs it.
   — Files: `app/modules/interviews/dependencies/models/interviews_model.py`, `alembic/versions/<rev>_add_drill.py`,
   `tests/modules/interviews/models/` (existing-row default test, following the AF3a `show_format_hint` test)
   — Verify: `uv run pytest tests/modules/interviews/models` + gate commands; `uv run alembic check` by the maintainer
   — Test: after (migration output checked by hand)

4. **Create a drill, end to end** — `DrillCreateIn` (`role`, `level`, `drill_type: QuestionType`, `extra="forbid"`);
   `SessionOut` gains `practice_style` and `drill_type`; `DrillService.start` builds the session (generated, drill,
   count 3, derived `interview_type`, flags false, no JD), runs retrieval as `InterviewsService.start` does (no JD, no
   profile), writes the first question with `Interviewer.first_question` and the drill plan, stores via
   `repo.start`, which abandons the user's in-progress session as for any start (the one-active index gives a 409 only
   on a race; EC3 corrected 2026-12-19, maintainer). Controller maps to a `DrillOut`; route `POST /interviews/drills` (201,
   `responses=` 409/422/503), permission `interviews_create`. New files follow the module's naming and layer rules;
   services never import each other (duplicate only the few setup lines, per `interviews_session_utils` note).
   — Files: `app/modules/interviews/schemas/interviews_schema.py`, `app/modules/interviews/services/interviews_drill_service.py`,
   `app/modules/interviews/controllers/interviews_drill_controller.py`, `app/modules/interviews/dependencies/interviews_drill_dependencies.py`,
   `app/modules/interviews/routes/interviews_route.py`, `tests/modules/interviews/routes/test_drill_create.py`
   — Verify: `uv run pytest tests/modules/interviews/routes/test_drill_create.py tests/test_layers.py` + gate commands
   — Test: first. Seam (user-confirmed): the HTTP API via the test client and the fake chat model (`tests/fakes`,
   `llm.script*` in `tests/modules/interviews/conftest.py`). Slices: AC2 happy path → EC1 → EC2 → EC3 → EC24 (type
   from the plan) → AC10 read.

5. **Attempts, end to end** — `DrillAttemptIn` (`question_id`, `answer`, same limits as `AnswerIn`); `DrillService.attempt`:
   owned session → drill and in progress → current question → fewer than 3 attempts → release the read transaction →
   trace `drill-attempt` → `mark_format_parts` on the single answer with `feedback_settings.score_max_tokens` (what AF3's
   marking uses: `FeedbackTurn.mark_max_tokens` is never passed and falls back to it) and the call's own time cap → `drill_tip` → `repo.record_attempt(attempt, expected_position)` (guarded update on the session
   row like `record_turn`, then insert; unique violation or moved position → `QuestionNotCurrentError` 409). Any
   exception from marking is caught as AF3's `_mark_one` does: stored unmarked, 201. Usage summed from `llm_results`.
   `DrillAttemptOut`: attempt number, attempts left, `marked`, parts, tip, previous attempt's parts. Limiter
   `DRILL_ATTEMPT_LIMITER` + `limit_drill_attempt` in the drill dependencies, like `limit_feedback`. Route
   `POST /interviews/{session_id}/drill/attempts` (201; 404/409/422/429), permission `interviews_answer`.
   — Files: `interviews_schema.py`, `interviews_drill_service.py`, `interviews_repository.py`, `interviews_drill_controller.py`,
   `interviews_drill_dependencies.py`, `interviews_route.py`, `tests/modules/interviews/routes/test_drill_attempts.py`
   — Verify: `uv run pytest tests/modules/interviews/routes/test_drill_attempts.py` + gate commands
   — Test: first. Seam: HTTP API (user-confirmed). Slices: AC4 first attempt → previous parts on the 2nd → EC9 → EC10
   → EC15 (completed) → EC22 → EC21 → EC20 → EC23 (fenced, log capture: no answer text, AC12) → EC11 (stale position
   at insert, following the existing `record_turn` race test pattern).

6. **Next and the drill read** — `DrillService.next`: owned drill in progress, at least one attempt on the current
   question (else `DrillAnswerNeededError`); last question → complete; else `first_question` with history (earlier
   drill questions with their latest answers, so the writer doesn't repeat) and `plan[main_number]`, stored with
   `repo.advance_drill(question, expected_position, completes)` (compare-and-swap like `record_turn`); writer failure →
   `InterviewerUnavailableError` 503, nothing moved. `DrillService.get`: session, current question, every question
   with its attempts, best attempt per question (`best_attempt`), attempts left. Routes
   `POST /interviews/{session_id}/drill/next` (200; 404/409/503, permission `interviews_answer`) and
   `GET /interviews/{session_id}/drill` (200; 404/409, permission `interviews_read_self`).
   — Files: `interviews_drill_service.py`, `interviews_repository.py`, `interviews_drill_controller.py`, `interviews_route.py`,
   `interviews_schema.py`, `tests/modules/interviews/routes/test_drill_next.py`
   — Verify: `uv run pytest tests/modules/interviews/routes/test_drill_next.py` + gate commands
   — Test: first. Seam: HTTP API (user-confirmed). Slices: EC12 → AC7 next writes a typed main (no decide in the
   fake's recorded calls, AC3) → EC13 → EC14 → AC9 summary (EC18, EC19 through the API) → resume read.

7. **Guards on realistic paths** — `AnswerService.prepare_answer` (covers `/messages` and `/messages/stream`),
   `FeedbackService` generate, and `LiveService.issue_token` raise `DrillSessionError` for a drill; drill endpoints
   raise `NotADrillError` for an interview (in Steps 4–6's service checks). `GET /feedback` needs no change (none
   exists → 404). Session reads carry `practice_style` / `drill_type` through `SessionOut`; the history list
   row is `InterviewListItemOut` (not `SessionOut`), so it gains both fields too, and for a drill its `answered_count`
   is the number of questions with at least one attempt (decided 2026-12-19; realistic rows keep today's count).
   — Files: `interviews_answer_service.py`, `interviews_feedback_service.py`, `interviews_live_service.py`,
   `interviews_schema.py`, `interviews_repository.py` (`list_for_user`'s count), `interviews_controller.py` (list mapping),
   `tests/modules/interviews/routes/test_drill_guards.py`
   — Verify: `uv run pytest tests/modules/interviews/routes/test_drill_guards.py` and the existing
   `test_answer_*.py`, `test_feedback_*.py`, `test_live_token.py`, `test_list_interviews.py` unchanged + gate commands
   — Test: first. Seam: HTTP API (user-confirmed). Slices: EC16 → EC17 → EC-L1 (live token) → EC25 → AC13 (realistic
   suites pass untouched).

8. **Docs and graph** — `docs/features/af4a-drill-backend/learnings.md`: the no-eval reason, the marking latency per
   call from hand-run drills (Langfuse `drill-attempt` traces, two types, filled after the maintainer runs them), the
   tip and best-attempt rules; roadmap Progress line when done; `graphify update .`.
   — Files: `docs/features/af4a-drill-backend/learnings.md`, `docs/interview-answer-formats-roadmap.md`
   — Verify: gate commands; `graphify update .` exits 0 — Test: skip (docs)

## Affected Files & Patterns
- `interviews_model.py`: two session columns, one model. Pattern: `mode` / `question_type` plain-string enums with server defaults.
- `interviews_repository.py`: `record_attempt`, `list_attempts`, `advance_drill`. Pattern: `record_turn`'s guarded compare-and-swap, `release()` before slow calls.
- `interviews_drill_service.py` (new): pattern `InterviewsService.start` and `AnswerService.prepare_answer` (plain values, release, then LLM).
- `interviews_drill_controller.py`, `interviews_drill_dependencies.py` (new): pattern `interviews_feedback_controller.py` and `interviews_feedback_dependencies.py` (limiter + service builder).
- `interviews_route.py`: three POSTs and one GET with explicit `status_code`, response model, `responses=`.
- `interviews_schema.py`: `DrillCreateIn`, `DrillAttemptIn`, `DrillOut`, `DrillAttemptOut`, `DrillPartOut` (reuse `FeedbackPartOut` if its fields fit), `SessionOut` fields.
- Answer, feedback, live services: one guard each.
- Risks: `interviews_route.py` grows (402 lines), acceptable; the writer's "first question" prompt is used for drill questions 2 and 3 with history; type adherence (AF1: 7/8) applies, and EC24 keeps the stored type authoritative.

## Testing Strategy
- Framework & command: pytest, `uv run pytest <path>`; full suite about two minutes, run in the background.
- Gate commands: `uv run pytest` (includes `tests/test_layers.py`), `uv run --with ruff ruff check .`. `alembic check` by the maintainer (needs `DIRECT_URL`).
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 3 | after | existing-row default test; `alembic check` by maintainer |
| AC2 | 4 | first | |
| AC3 | 1, 4, 6 | first | plan helper + fake's recorded calls (no decide) |
| AC4 | 5 | first | |
| AC5 | 5 | first | |
| AC6 | 5 | first | 4th attempt; race via EC11 |
| AC7 | 6 | first | |
| AC8 | 7 | first | |
| AC9 | 1, 6 | first | |
| AC10 | 4, 5, 6 | first | |
| AC11 | 5 | first | |
| AC12 | 5 | first | validation + log capture |
| AC13 | 7 | first | existing suites unchanged |
| AC14 | 8 | skip | maintainer's hand runs, then learnings |
| AC15 | all | gate | |
| EC1, EC2, EC3, EC24 | 4 | first | |
| EC4 | 3 | after | |
| EC5, EC6, EC7, EC8 | 1 | first | |
| EC9, EC10, EC11, EC15, EC20, EC21, EC22, EC23 | 5 | first | EC15/EC20 also in 6 |
| EC12, EC13, EC14 | 6 | first | |
| EC18, EC19 | 1, 6 | first | |
| EC16, EC17, EC25 | 7 | first | |
| EC-L1 (inferred, maintainer 2026-12-18) | 7 | first | live token for a drill → 409 `DRILL_SESSION` |

- Must verify, not assume: real marking latency per call (hand runs, Langfuse); the migration on Postgres (`alembic check`).
- Open questions: none.
- Known baseline failures: none seen.

## Blockers & Resolutions
- One answer per question in `interview_messages` -> attempts in their own table.
- Concurrent attempts / attempt + next -> unique `(question_id, attempt_number)` and the guarded session update; loser 409.
- `alembic check` and hand runs need `DIRECT_URL` -> the maintainer.

## Trade-offs & Rationale
- Reuse `first_question` for every drill question -> no decide call and no new prompt; the writer still sees history.
- Retrieval kept at drill start -> questions get the same reference notes as a generated interview with no JD.
- Limiter consumed before the attempt checks -> simpler, and a refused attempt is cheap anyway.
- A failed marking counts as an attempt -> bounded cost; rare in practice (spec EC9).
- `FeedbackPartOut` reused if it fits -> one part shape for feedback and drill, which AF4b's view can share.

## Project Rules Applied
- `cuewise-be/CLAUDE.md`: layers and naming (`tests/test_layers.py`), no service-to-service imports, UUIDv7 via `UUIDPrimaryKeyMixin`, reviewed migration never run unasked, `extra="forbid"`, structured errors, rate limiting on paid calls, no answer text in logs, no eval when no prompt/model change (learnings say why).
- Roadmap rules: old interviews unchanged; text first (drill only in Join Now: live token 409); format parts grounded (marking's quote check reused).

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx | session/message models, `record_turn`, `first_question`, `_mark_one`, `owned_session`, errors, limiter, migration head `b3e7d1f94a62` |
| graphify | interviews domain map (spec phase query reused) |
| grilling | test seams, attempt storage, live-call guard (all recommended options, 2026-12-18) |
| ponytail | no new prompt or eval (slice); one table, no new route file |
| security-review | ownership 404s, limiter 429, `extra="forbid"`, no answer text in logs, untrusted answer fenced |

## Ready to Implement
- All spec requirements mapped to steps; every AC/EC mapped (EC-L1 added, inferred and confirmed)
- Every step has a Test tag, files and a verification command; gate commands listed
- Approaches Considered filled; checkpoint every 3 steps
- Blockers resolved; trade-offs documented
- Deviation from spec: EC-L1 (live-call 409) added at the maintainer's request; nothing removed

## Plan Review
Reviewed: 2026-12-19 | Level: low | Plan hash: 6a422518 | HEAD: 8d2e8fd
Verdict: ready
Checked against code: 24 claims (6 ctx_search/ls, 18 ctx_read/grep): 21 ok, 3 failed (fixed), 0 unverified
Findings:
- [nit] Step 3: cites an AF3a `show_format_hint` model test that does not exist; the pattern is `tests/modules/interviews/models/test_question_type_column.py`
- [nit] Step 2: `Test: skip` names only the gate commands (declarations, asserted from Step 4 on)
Fixed: Step 7 history row is `InterviewListItemOut` (schema:241), fields added and a drill's `answered_count` = questions with an attempt (maintainer, 2026-12-19); Steps 5-6 route permissions named; Step 5 marking `max_tokens` = `feedback_settings.score_max_tokens` (`FeedbackTurn.mark_max_tokens` is never passed)
Left open: none

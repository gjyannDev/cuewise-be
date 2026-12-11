# Implementation Plan: C1 — Custom interviews in the backend

## Overview
A new create route stores a candidate's pasted questions as the interview's own question rows (`mode` custom). The
existing stored-questions turn runs them with no LLM, extended so the last answer completes too. Both rooms work
unchanged, and feedback answers 409 until C3.

## Architecture & Design
- **Start.** `POST /api/v1/interviews/custom` → `InterviewsController.start_custom` → `InterviewsService.start_custom`
  → the existing `InterviewsRepository.start`, which abandons any in-progress interview and saves the session and its
  rows in one commit.
- **Input and the session row.** `CustomInterviewCreateIn` cleans and bounds the input. The session row gets `mode`
  custom, and each pasted question becomes an `InterviewQuestion` (main, source custom, category = the list's type).
- **Turn.** `AnswerService.prepare_answer` copies the session's mode into `TurnContext`. `uses_interviewer` is false for
  custom, and `finish_answer` completes on the last stored question. Plain, streamed and live turns all go through
  these.
- **Feedback.** `FeedbackService.generate` refuses a custom interview with a new `ConflictError` before any claim.

## Approaches Considered

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. Store the pasted questions up front and reuse the stored-questions turn, with a `mode` flag on `TurnContext` | About 10 lines in `AnswerService`. `stream_answer` and `voice_turn` stay untouched. It relies on one existing path, which old sessions also use, so that path is tested twice | **Yes**: `/slice C1` and the spec, and the maintainer chose the flag in `/create-plan` |
| B. A separate `CustomAnswerService`, with routes or controllers picking a service by mode | Keeps the generated path untouched, but duplicates the plain and streamed flows, and the routes branch (controllers must stay thin) | No: the maintainer chose A. It duplicates `stream_answer`'s event contract |
| C. Store only the first question and write the next from a stored list on each turn | Saves nothing (the rows are needed for the transcript and clips anyway) and adds a new turn kind | No: more code than A for the same result |

## Spec Requirements -> Implementation
- FR9 (mode column), FR10 (mode out) -> Step 1
- FR1–FR5 (route, input, cleaning, rows, no model or trace), FR12 (abandon on start) -> Step 2
- FR6 (custom turn) -> Step 3
- FR7 (live), FR8 (speech clips) -> Step 4
- FR11 (feedback 409) -> Step 5
- FR13 (report check), FR12 (transcript) -> Step 6
- AC9 gates, no-eval note -> Step 7

## Implementation Steps
Checkpoint interval: none (medium plan)

1. **Mode: constants, column, migration, output.**
   - New `InterviewMode` StrEnum (`generated`, `custom`) in `interviews_constants.py` (no new `QuestionSource` value:
     pasted questions use `stored`). Next to `MAX_QUESTION_COUNT`: `CUSTOM_QUESTION_MAX_LENGTH = 500` and
     `CUSTOM_QUESTIONS_MAX_ITEMS = 50` (D4).
   - `InterviewSession.mode`: String(16), default and server default `generated`, a comment like `status`.
   - A new Alembic revision after head `c4d7e1a95b20` adds the non-null column with server default `generated`, and the
     downgrade drops it. Autogenerate it, then hand-trim it to the column only.
   - `mode: InterviewMode` on `SessionOut` and `InterviewListItemOut`. The controller's `list_interviews` passes
     `mode=InterviewMode(s.mode)`.
   - Files: `app/modules/interviews/constants/interviews_constants.py`,
     `app/modules/interviews/dependencies/models/interviews_model.py`, new `alembic/versions/<rev>_add_interview_mode.py`,
     `app/modules/interviews/schemas/interviews_schema.py`, `app/modules/interviews/controllers/interviews_controller.py`,
     `tests/modules/interviews/routes/test_get_interview.py`, `tests/modules/interviews/routes/test_list_interviews.py`.
   - Verify: `uv run alembic upgrade head`, `uv run alembic downgrade -1`, `uv run alembic upgrade head`, then
     `uv run pytest tests/modules/interviews/routes`, plus the gates.
   - Test: after. Covers EC19 (a generated interview returns `mode` `generated` in get and list) and EC20 (up, down,
     up). Tests that compare the whole response body gain `mode`.
2. **Custom create: schema, route, controller, service.**
   - Schema: `CustomInterviewCreateIn` (`extra="forbid"`) with `role`, `level`, `interview_type` restricted to behavioral
     or technical, and `questions`. Each question is a string trimmed by `StringConstraints(strip_whitespace=True,
     max_length=CUSTOM_QUESTION_MAX_LENGTH)` (strict str). The list has `Field(max_length=CUSTOM_QUESTIONS_MAX_ITEMS)`.
     An `AfterValidator` drops empty items and requires 1..`MAX_QUESTION_COUNT`, with messages that name the limit and
     never the text.
   - Route: `POST "/custom"` (201, the same permission as the generated create, `responses=` for 422). It returns
     `InterviewOut`.
   - Controller: `start_custom` → `interview_out(...)`.
   - Service: `InterviewsService.start_custom(user, data)` builds the session (`mode` custom, `question_count` =
     len(questions), `duration_minutes` and `job_description` None, `use_profile` False) and one `InterviewQuestion` per
     question (position and `main_number` i, kind main, category = `interview_type`, source `stored`). It binds the log
     context to the session id and calls `repo.start(session, rows)`. No trace, summary, retrieval or interviewer.
   - Test fixture: a `start_custom` fixture in the interviews `conftest.py`, like `start_interview`.
   - Files: `app/modules/interviews/schemas/interviews_schema.py`, `app/modules/interviews/routes/interviews_route.py`,
     `app/modules/interviews/controllers/interviews_controller.py`, `app/modules/interviews/services/interviews_service.py`,
     `tests/modules/interviews/conftest.py`, new `tests/modules/interviews/routes/test_custom_interview.py`, and
     `tests/modules/interviews/routes/test_tracing_routes.py` (EC11's trace check, using its `traces` fixture).
   - Verify: `uv run pytest tests/modules/interviews/routes/test_custom_interview.py
     tests/modules/interviews/routes/test_tracing_routes.py`, plus the gates.
   - Test: first. Seam (user-confirmed): `POST /api/v1/interviews/custom`. Slices, one behaviour each:
     - EC1: 201, the rows in order, category and source correct.
     - EC2: trimmed, blanks dropped.
     - EC3: empty, or all blank → 422.
     - EC4: 11 → 422 and 10 → 201.
     - EC5: 501 → 422, the field names the item's index, and the detail has no text; 500 → 201.
     - EC6: `mixed` → 422.
     - EC7: each extra field → 422.
     - EC8: a wrong type → 422.
     - EC9: 51 raw items → 422.
     - EC11: no `llm` fake saw a call, no trace was opened, and no session-chunk rows exist.
     - EC10: an in-progress interview becomes `abandoned`.
3. **Custom turn, keyed on `mode` alone.**
   - `TurnContext` gains `custom: bool`, set in `prepare_answer` from `session.mode`.
   - `uses_interviewer` returns false when `custom`.
   - `finish_answer` gets its own first branch for `custom`: the next stored question, or complete when there is none,
     logging `source="custom"`. The existing stored-questions branch and the interviewer branch stay as they are, so
     old pre-slice-2 sessions (`mode` generated) keep today's path, their last answer included. A custom turn never
     reaches the legacy branch; the two callers of the stored rows don't share an `if`.
   - `completes_without_llm` returns `stored_next is None` for custom, which is what the streamed turn uses to pick a
     closing reaction.
   - Files: `app/modules/interviews/services/interviews_answer_service.py`,
     `tests/modules/interviews/routes/test_custom_interview.py`.
   - Verify: `uv run pytest tests/modules/interviews/routes`, plus the gates.
   - Test: first. Seam (user-confirmed): `POST /{id}/messages` and `POST /{id}/messages/stream`. Slices, one behaviour
     each:
     - EC12: the next question with a non-final reaction, plain and streamed, with the `llm` fakes empty.
     - EC13: the last answer → `completed`, a closing reaction (from `CLOSING_REACTIONS`), and no current question.
     - EC14: a one-question interview.
     - EC15: a stale question id → 409.
     - EC21: the existing stored-questions tests (`test_answer_guards.py`, `test_answer_stream.py`,
       `test_follow_ups.py`) pass unchanged.
4. **Both rooms: live turn and speech clip.** No app change is expected; these tests prove the shared path.
   - In `test_live_turn_service.py`, a custom interview run through `LiveTurnService.voice_turn` (the `live_turns`
     fixture) to completion: the acknowledgement, then `SpeakAfterSave` with the next pasted question, and on the last
     answer the closing with `completed`. `llm` sees no calls.
   - In `test_speech.py`, the question clip route speaks a pasted question's text (the `tts` and `speak` fixtures).
   - Files: `tests/modules/interviews/services/test_live_turn_service.py`, `tests/modules/interviews/routes/test_speech.py`.
   - Verify: `uv run pytest tests/modules/interviews/services/test_live_turn_service.py
     tests/modules/interviews/routes/test_speech.py`, plus the gates.
   - Test: after (it pins existing wiring). Covers EC16 and EC17.
5. **Feedback refused for custom.**
   - `CustomFeedbackUnavailableError(ConflictError)` in `core/errors.py`, code `CUSTOM_FEEDBACK_UNAVAILABLE` (D5).
   - `FeedbackService.generate` raises it right after `owned_session`, before the completed check, so nothing is claimed
     and no model runs.
   - The POST feedback route's `responses=` names the code.
   - Files: `app/core/errors.py`, `app/modules/interviews/services/interviews_feedback_service.py`,
     `app/modules/interviews/routes/interviews_route.py`, `tests/modules/interviews/routes/test_custom_interview.py`.
   - Verify: `uv run pytest tests/modules/interviews/routes/test_custom_interview.py
     tests/modules/interviews/routes/test_feedback_endpoint.py`, plus the gates.
   - Test: first. Seam (user-confirmed): `POST /{id}/feedback`. Slices, one behaviour each:
     - EC18: completed custom → 409 with the code, no feedback row, and the `llm` score and write fakes empty.
     - In progress → the same 409.
     - Another user's → 404.
6. **Transcript.**
   - A transcript test for a finished custom interview. The report tooling needs no change: its source check skips turns
     logged as `custom`, and the existing report tests are the guard.
   - Files: `tests/modules/interviews/routes/test_custom_interview.py`.
   - Verify: `uv run pytest tests/modules/interviews/tooling tests/modules/interviews/routes/test_custom_interview.py`,
     plus the gates.
   - Test: after. Covers FR13 (report unchanged) and EC22.
7. **Wrap-up.**
   - Run the full gates and `uv run alembic check`.
   - task.md states "no eval: no prompt, model call or `ai/` file changed" (`AnswerService` is a service, not `ai/`).
   - Run `graphify update .`.
   - Files: `docs/features/c1-custom-backend/task.md`.
   - Verify: the gate commands below all pass.
   - Test: skip (gates only; AC8, AC9).

## Affected Files & Patterns
- Files: as named in each step above.
- Patterns to follow:
  - `InterviewCreateIn`'s `extra="forbid"` and `strict=True`, and its `StringConstraints` for trimmed text.
  - `SessionStatus` as a plain-string column with a server default.
  - `ProfileRequiredError` for a `ConflictError` subclass with its own code.
  - The `start_interview` fixture for `start_custom`.
  - The `traces` fixture in `test_tracing_routes.py`.
  - The `live_turns` and `started` fixtures in `test_live_turn_service.py`.
- Not touched: `ai/` folders, prompts and the registry, `stream_answer`, `LiveTurnService`, the agent, the voice
  service, the generated `start` and `InterviewCreateIn`, `QuestionSource`, the report tooling.
- How coupling is kept down:
  - **One switch, read in one place.** Only `prepare_answer` reads `session.mode`; everything after reads
    `ctx.custom`. Custom and legacy stored sessions have separate branches in `finish_answer`, so changing one can't
    change the other.
  - **One marker.** The session's `mode` is the only thing that says "custom"; question rows use the existing
    `stored` source.
  - **Feedback reads the question, not the list.** The list's type is copied into each question's `category` at start,
    and C3 reads `category` per question as generated feedback does. A later per-question choice then needs no change
    in feedback or the schema of the rows.
  - **A temporary guard.** The feedback 409 is one check at the top of `generate`, which C3 deletes.
  - **The rooms don't know about custom.** The stream, the live call and the speech clips read stored rows and turn
    results; none branches on `mode`.
- Risks:
  - `uses_interviewer` gates the plain turn, the stream and the live call at once, so a mistake there breaks all three.
    EC21's old stored tests guard the old behaviour.
  - Autogenerate can pick up unrelated drift, so the migration is trimmed by hand.
  - The custom route's path `/custom` is a static segment and doesn't collide with `/{session_id}` (only GET routes use
    that bare path).
  - Pydantic's `max_length` on the raw list must run before the item validators. Step 2's EC9 test proves the 422
    either way.

## Testing Strategy
- Framework and command: `uv run pytest` (pytest, the `client`, `llm`, `tts`, `traces` and `live_turns` fixtures).
- Gate commands, after every step: `uv run pytest` (includes `tests/test_layers.py`) and
  `uv run --with ruff ruff check .`. At Step 1 and Step 7, also `uv run alembic check`.
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 2 | first | EC1, EC2 |
| AC2 | 2 | first | EC3–EC9; detail has no question text |
| AC3 | 2 | first | EC10, EC11 |
| AC4 | 3 | first | EC12–EC15, plain and streamed |
| AC5 | 4 | after | EC16, EC17 |
| AC6 | 1 | after | EC19, EC20; custom `mode` in Step 2 |
| AC7 | 5 | first | EC18 |
| AC8 | 3, 6, all | gates / after | EC21 old stored tests; FR13 report tests unchanged; EC22 |
| AC9 | 7 | skip | gates and the no-eval note |
| EC1–EC11 | 2 | first | |
| EC12–EC15 | 3 | first | |
| EC16, EC17 | 4 | after | |
| EC18 | 5 | first | |
| EC19, EC20 | 1 | after | |
| EC21 | 3 | gates | existing stored-questions tests unchanged |
| EC22 | 6 | after | |

- Must verify, not assume:
  - The 422 detail field for an over-long item names its raw index (loc `body.questions.N`).
  - `strict` refuses a number in the list.
  - The migration contains only `mode`.
- Open questions: none.
- Known baseline failures: none (the last full run was 3211 passed and 10 skipped, at T1).

## Blockers & Resolutions
- **The spec's EC10 said "conflict"**, but `InterviewsRepository.start` abandons the in-progress interview. Spec FR12,
  EC10, EC22 and AC3 are corrected to "abandons" (a deviation from the first spec, fixed in `/create-plan`).
- **The stored path's last answer runs the LLM** → the `custom` branch in Step 3. Old stored sessions are unchanged (EC21).
- **Two markers for custom** (a new source value and `mode`) → dropped in review with the maintainer: `mode` only.
- **Pydantic echoing pasted text in 422s** → `validation_error_handler` already drops `input`, and the validator
  messages name the limit only.

## Trade-offs & Rationale
- **Cleaning in the schema, rows in the service** → input rules belong at the boundary (CLAUDE.md "Pydantic schemas on
  every input"), and building the domain rows is a business rule.
- **A mode flag instead of a second service** → the maintainer's choice; one turn path for three entry points.
- **No trace at start** → nothing to trace without a model call, and the pasted text stays on the server.
- **The limits are constants, not settings** → like `MAX_QUESTION_COUNT`: decided once and changed by review.

## Project Rules Applied
- Layers: the route and controller are thin; the rules live in the services; the repository is reused unchanged.
  `tests/test_layers.py` runs in the gates.
- Untrusted input: `extra="forbid"`, strict strings, length and count limits, no text in logs, errors or traces.
- Alembic only, with a hand-reviewed migration. UUIDv7 ids come from the mixin.
- Errors come from `core/errors.py` with a stable code.
- No eval: no prompt, model call or `ai/` file changes (the roadmap's rule; stated in task.md).

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| graphify / lean-ctx | the stored-questions path (`stored_next`, `uses_interviewer`, `finish_answer`); `repo.start` abandons; the 422 handler drops `input`; the fixtures (`llm`, `traces`, `live_turns`, `tts`); migration head `c4d7e1a95b20`; the report's source check |
| grilling | seams confirmed (the routes and `voice_turn`); the turn branch is the mode flag on `TurnContext` |
| ponytail | reuse `repo.start` and the stored turn; no new service, settings or abstraction |
| security-review | pasted text: limits, no echo in 422s, no trace at start, no logging |

## Ready to Implement
- Every spec requirement maps to a step, every AC and EC is in the coverage map, and none is uncovered.
- Gate commands are listed, and each step names its files and a verification command.
- The spec deviation (EC10 abandons) is fixed in spec.md.

## Plan Review
Reviewed: 2026-12-11 | Level: low | Plan hash: d3db0966 | HEAD: 5d7b08b
Verdict: ready
Checked against code: 24 claims (2 graphify, 16 ctx_search, 6 ctx_read/ctx_shell): 24 ok, 0 failed, 0 unverified.
The claims checked include the migration head `c4d7e1a95b20`; the existing test files and fixtures (`start_interview`,
`traces`, `live_turns`/`started`, `tts`/`speak`); `repo.start` abandoning the in-progress interview; `interview_out`;
`ProfileRequiredError`; `CLOSING_REACTIONS`; `completes_without_llm`; the 422 handler dropping `input`;
`limit_feedback` on the feedback route; and that `test_custom_interview.py` doesn't exist yet.
Findings:
- [nit] Step 3: `completes_without_llm` needs no change. On a custom interview's last question `last_main` is already
  true (`main_number == question_count`), so today's rule gives the right answer. Leave it out for a smaller diff.
- [nit] Step 4: the `started` fixture in `test_live_turn_service.py` starts a generated interview; the custom test
  needs a local variant that calls `start_custom`.
- [nit] Step 2 is the largest step (schema, route, controller, service, fixture, two test files). It is one vertical
  slice and test-first, so it is kept whole.
Fixed: none | Left open: the 3 nits (`/implement` can apply them as it goes)

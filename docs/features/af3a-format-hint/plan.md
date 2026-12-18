# Implementation Plan: AF3a — Format hint while answering

## Overview
Store a per-interview `show_format_hint` choice, send each current question's `question_type`, and show a reusable
format card next to the question in the Join Now room when the choice is on (spec: `spec.md`).

## Architecture & Design
Backend: one new session column mirrored on `use_profile` (model, migration, `InterviewCreateIn`, `SessionOut`), and
`question_type` exposed on `QuestionOut`, which already backs every `current_question` (start, read, answer, streamed
`done`). No service, prompt or `ai/` change: the session is built from `data.model_dump()`, so the field is stored
without new service code, and `question_type` is already stored and copied to follow-ups (AF1). Client: zod and type
fields, a switch in `InterviewConfigForm`, a `FormatHintCard` component with its copy in `constants.ts`, and
`ActiveInterview`'s Join Now room passing the card to `InterviewRoom` from the interview cache's `current_question`.

## Approaches Considered

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. Card driven by the interview detail cache (`current_question`), which the answer mutation already overwrites from each `AnswerOut` and the resync path refetches | No transcript change; the type rides on data the client already holds; hidden while `isStreaming` | **Yes** — smallest diff, matches spec's "no card on transcript lines", recovery comes free (EC9) |
| B. Add `question_type` to `TranscriptItemOut` and read it from the transcript's open question (the room's own source) | Touches the transcript schema, its builder and every transcript test; spec puts transcript cards out of scope | No — more surface for the same card |
| C. Card copy served by the backend (`PART_LABELS` etc. on a new endpoint) | One source of truth, but a new endpoint and a network call for static copy; spec settles copy in `constants.ts` | No — spec decided |

## Spec Requirements -> Implementation
- Stored choice, migration, old rows false -> Steps 1, 2
- Create accepts strict boolean; custom refuses it -> Step 2
- Session returns the flag -> Step 2
- `question_type` on every `current_question` -> Step 3
- No effect on prompts or scoring -> Step 4
- Client data shapes (session flag, question type, unknown type safe) -> Step 5
- Setup switch -> Step 6
- Card component and copy, parity with `FORMAT_PARTS` -> Step 7
- Card in the Join Now room only, hidden while streaming -> Step 8
- Hand run, learnings, gates -> Step 9

## Implementation Steps
Checkpoint interval: none (medium plan; one natural pause after Step 4, the backend half, is reported but not
required).

1. **Column and migration.** Add `show_format_hint: Mapped[bool]` (Boolean, `default=False`,
   `server_default=false()`) to `InterviewSession`, next to `use_profile`. New migration
   `alembic/versions/<rev>_add_show_format_hint.py`, `down_revision = "a91c4e7d2b36"` (current head), shaped like
   `667c6bd6bf94_add_interview_use_profile.py` (non-null, `server_default=sa.text('false')`, downgrade drops it).
   Do not run it. — Files: `app/modules/interviews/dependencies/models/interviews_model.py`, the new migration —
   Verify: `uv run pytest tests/modules/interviews -q -p no:logging` + gate commands; `uv run alembic check` once
   `DIRECT_URL` is set (maintainer) — Test: skip (schema wiring; behaviour tested in Step 2)

2. **Create and read the flag.** `InterviewCreateIn` gains `show_format_hint: bool = Field(default=False,
   strict=True)` with a one-line comment; `SessionOut` gains `show_format_hint: bool`. `CustomInterviewCreateIn` is
   left unchanged (its `extra="forbid"` refuses the field). Route docs (`responses=`) unchanged: 422 is already
   documented. — Files: `app/modules/interviews/schemas/interviews_schema.py`,
   `tests/modules/interviews/routes/test_create_interview.py`, `tests/modules/interviews/routes/test_custom_interview.py`,
   `tests/modules/interviews/routes/test_get_interview.py` — Verify: `uv run pytest
   tests/modules/interviews/routes/test_create_interview.py tests/modules/interviews/routes/test_custom_interview.py
   tests/modules/interviews/routes/test_get_interview.py -q -p no:logging` + gate commands — Test: first.
   Seam: the HTTP routes `POST /api/v1/interviews`, `POST` custom create, `GET /api/v1/interviews/{id}` through the
   existing `start_interview` / `start_custom` fixtures (confirmed by default: project convention, same seam as the
   `use_profile` tests). Slices, one behaviour each: omitted -> false stored and returned (EC1); true -> true stored
   and returned (AC2); `"true"`, `1`, `null` -> 422 (EC2); custom create with the field true or false -> 422 and no
   row (EC3, AC3); a session row inserted without the column reads false through `GET` (EC4, AC1).

3. **`question_type` on `QuestionOut`.** Add `question_type: QuestionType | None = None` (read from the row's
   attribute, like `category`). — Files: `app/modules/interviews/schemas/interviews_schema.py`,
   `tests/modules/interviews/routes/test_question_types.py` — Verify: `uv run pytest
   tests/modules/interviews/routes/test_question_types.py tests/modules/interviews/routes/test_answer_stream.py -q -p
   no:logging` + gate commands — Test: first. Seam: the start, `GET`, answer and streamed-answer routes (confirmed by
   default, same fixtures as AF1's `test_question_types.py`). Slices: a typed start returns the planned type (AC4); the
   answer response's next main question carries its type; a follow-up carries its main question's type (EC5); the
   streamed `done` event's `current_question` carries it; a pre-AF1 session and a custom interview return null (EC4);
   a completed interview returns `current_question: null` (EC11).

4. **The flag reaches no prompt.** No product code. One route-level test: two sessions identical but for the flag
   (plan fixed by monkeypatching `plan_questions` in every module that imports it, so the session-seeded mix cannot
   differ), run start, one answer and feedback on the `FakeChatModel`; the recorded `calls` messages are equal with
   the flag on and off. — Files: `tests/modules/interviews/routes/test_format_hint.py` (new) — Verify: `uv run pytest
   tests/modules/interviews/routes/test_format_hint.py -q -p no:logging` + gate commands — Test: first. Seam: the
   routes plus `FakeChatModel.calls` (confirmed by default; the recorder already exists in `tests/fakes/fakes_chat.py`).
   Slice: equal messages for start, answer, feedback (AC5, EC13). If the feedback part needs more fixture work than
   the existing `test_feedback_typed.py` helpers give, cover feedback with those helpers instead and say so in
   task.md.

5. **Client data shapes.** `sessionSchema` gains `show_format_hint: z.boolean()`; `questionSchema` gains
   `question_type: z.enum(QUESTION_TYPES).nullish().catch(null)` so an unknown value becomes null instead of failing
   the whole response (EC12); `startInterviewFormSchema` (the generated-interview form and request values; not
   `customInterviewFormSchema`) gains `show_format_hint` (default false); the inferred types follow. Every test
   fixture that builds a session gets the field (`tests/helpers/interviews.ts` and the tests that inline a session with
   `use_profile:`). — Files (`cuewise-fe`): `src/modules/interviews/schemas/interviews.schema.ts`,
   `src/modules/interviews/types/interviews.types.ts` (only if types are declared, not inferred),
   `tests/helpers/interviews.ts` and the inline session fixtures — Verify: `npm test --
   tests/modules/interviews/schemas/interviews.schema.test.ts` + gate commands — Test: first. Seam: the exported zod
   schemas' `parse` (confirmed by default; the existing schema test's seam). Slices: a question with a known type
   parses it; missing or null -> null; an unknown string -> null, rest of the response intact (EC12); a session
   without the flag fails parsing (the backend always sends it).

6. **Setup switch.** In `InterviewConfigForm`, a "Show the format while I answer" switch built like the `use_profile`
   one (same field component, label, helper text: shown in Join now and the live call), default off, sent on create.
   `CustomInterviewForm` gets nothing. — Files: `src/modules/interviews/components/setup/InterviewConfigForm.tsx`,
   `src/modules/interviews/constants.ts` (label and helper copy),
   `tests/modules/interviews/components/setup/InterviewConfigForm.test.tsx`,
   `tests/modules/interviews/components/setup/CustomInterviewForm.test.tsx` — Verify: `npm
   test -- tests/modules/interviews/components/setup` + gate commands — Test: after (UI). Covers: off by default; on
   -> request body has `show_format_hint: true`; untouched -> false; custom form has no switch (AC6).

7. **Card and copy.** `FORMAT_HINTS` in `constants.ts`: per `QUESTION_TYPES` entry, the parts in order, each with a
   label and one short candidate-facing line; the story entry also carries a variants line naming STAR, CAR, PAR, SOAR
   and SHARE as one structure. `FormatHintCard` takes a `QuestionType` and renders `QUESTION_TYPE_LABELS[type]`, the
   parts joined by arrows, and the per-part lines as a list (text, not colour; reading order = part order); styling
   with the existing card / muted tokens (ui-ux-pro-max). A parity test pairs each entry with a mirrored copy of the
   backend's `FORMAT_PARTS` (`app/modules/interviews/constants/interviews_formats.py`, named in the fixture's header).
   — Files: `src/modules/interviews/constants.ts`, `src/modules/interviews/components/room/FormatHintCard.tsx` (new),
   `tests/modules/interviews/components/room/FormatHintCard.test.tsx` (new),
   `tests/helpers/format-parts.backend.ts` (new; `tests/helpers/` is where shared test data lives) — Verify: `npm test --
   tests/modules/interviews/components/room/FormatHintCard.test.tsx` + gate commands — Test: after (UI) for render;
   the parity check is a plain data assertion in the same file (AC9, AC10).

8. **Card in the Join Now room.** `InterviewRoom` takes an optional `formatHint?: ReactNode` and places it beside the
   stage (under it on narrow screens) through a new optional slot on `RoomFrame`; the live call passes the same card (EC7: `LiveInterview` builds it once and hands it to `LiveCall` -> `LiveCallScreen`;
   not shown once the call ended). `ActiveInterview`'s Join Now branch passes `<FormatHintCard>` only when
   `session.show_format_hint`, `interview.current_question?.question_type` is set, and `!answer.isStreaming`; the
   finished-interview room passes nothing (EC11). — Files: `src/modules/interviews/components/room/InterviewRoom.tsx`,
   `src/modules/interviews/components/room/RoomFrame.tsx`, `src/app/(app)/interviews/_components/ActiveInterview.tsx`,
   `tests/app/(app)/interviews/_components/ActiveInterview.test.tsx`,
   `tests/modules/interviews/components/room/InterviewRoom.test.tsx`,
   `tests/modules/interviews/components/room/RoomFrame.test.tsx` (slot absent renders nothing) — Verify: `npm test -- tests/app
   tests/modules/interviews/components/room` + gate commands — Test: after (UI). Covers: flag on + typed -> card (AC7);
   flag off -> none; untyped -> none (EC6); follow-up -> its main question's card (EC5); streaming -> none, `done` ->
   the new question's card (AC8, EC8); a resync refetch -> the refetched question's card (EC9); reload -> card from
   the `GET` (EC10).

9. **Hand run and close-out.** Maintainer sets `DIRECT_URL`, runs the migration, then one interview of each of two
   question types in Join Now with the switch on and off; steps and the no-eval reason go to
   `docs/features/af3a-format-hint/learnings.md`; `alembic check`; roadmap Progress line ticked; `graphify update .`.
   — Files: `docs/features/af3a-format-hint/learnings.md` (new), `docs/interview-answer-formats-roadmap.md` — Verify:
   all gate commands in both repos + `uv run alembic check` — Test: skip (manual run; gates must pass) (AC11, AC12).

## Affected Files & Patterns
- `interviews_model.py`, new migration — mirror `use_profile` exactly (column, comment style, migration shape).
- `interviews_schema.py` — `InterviewCreateIn`, `SessionOut`, `QuestionOut`; `CustomInterviewCreateIn` untouched.
- `interviews_service.py` — unchanged: `InterviewSession(**data.model_dump() | ...)` stores the new field.
- Trace input (`data.model_dump(mode="json")`) now includes the boolean: not personal, not a prompt.
- `cuewise-fe`: `interviews.schema.ts`, `constants.ts`, `InterviewConfigForm.tsx`, new `FormatHintCard.tsx`,
  `InterviewRoom.tsx`, `RoomFrame.tsx`, `ActiveInterview.tsx`, tests and fixtures.
- Patterns: `use_profile` (flag end to end); `FeedbackFormatBreakdown.tsx` (type label from `QUESTION_TYPE_LABELS`);
  the answer mutation's `setQueryData` on success and invalidate on resync (`interviews.queries.ts`) keep the card's
  source current.
- Risks: adding a required field to `sessionSchema` breaks every client fixture that builds a session until updated
  (Step 5 does them all); `RoomFrame` is shared with Join live, so the slot must be optional and render nothing when
  absent.

## Testing Strategy
- Framework & command: BE pytest (`uv run pytest <path> -q -p no:logging`); FE vitest (`npm test -- <path>`).
- Gate commands: BE `uv run pytest -q -p no:logging`, `uv run --with ruff ruff check app tests`; FE (`cuewise-fe`)
  `npm test`, `npm run lint`, `npx tsc --noEmit`, `npm run build` (FE gates from Step 5 on). `uv run alembic check`
  at Step 9 (needs `DIRECT_URL`).
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 1, 2 | skip / first | old-row read tested in 2; `alembic check` in 9 |
| AC2 | 2 | first | |
| AC3 | 2 | first | |
| AC4 | 3 | first | start, GET, answer, streamed `done` |
| AC5 | 4 | first | `FakeChatModel.calls` equal on/off |
| AC6 | 6 | after | |
| AC7 | 8 | after | |
| AC8 | 8 | after | |
| AC9 | 7 | after | |
| AC10 | 7 | after | data assertion against mirrored fixture |
| AC11 | 9 | skip | manual run by the maintainer |
| AC12 | 9 | skip | gates |
| EC1, EC2, EC3, EC4 | 2 (EC4 also 3) | first | |
| EC5 | 3, 8 | first / after | |
| EC6, EC7, EC8, EC9, EC10 | 8 | after | EC7 by construction: Join live passes no slot |
| EC11 | 3, 8 | first / after | |
| EC12 | 5 | first | `.catch(null)` |
| EC13 | 4 | first | |

- Must verify, not assume: the hand run in Join Now (Step 9); `alembic check` against the real DB.
- Open questions: none.
- Known baseline failures: `tests/modules/profile/utils/test_profile_read_resume.py::test_a_valid_docx_gives_its_paragraphs_then_its_table` is flaky and unrelated.

## Blockers & Resolutions
- `DIRECT_URL` missing from `.env` -> maintainer sets it before Step 9; Steps 1-8 do not need it (tests use their own DB setup).
- Session-seeded plan would differ between two sessions (EC13 test) -> monkeypatch `plan_questions` for that test.
- Unknown `question_type` would fail the whole zod parse -> `.catch(null)` on that field only.

## Trade-offs & Rationale
- Card source is the interview cache, not the transcript -> no transcript change, recovery free (Approach A).
- Card hidden while streaming rather than showing the previous type -> no wrong card during a main-question switch.
- Parity via a mirrored fixture, not a cross-repo read -> repos stay independent; the fixture names its source file.
- No eval -> no prompt, rubric, model call or `ai/` change (roadmap rule); reason recorded in learnings.

## Project Rules Applied
- `cuewise-be/CLAUDE.md`: layers unchanged (schema + model only, no new service logic); Alembic migration reviewed,
  not run; strict Pydantic validation; old interviews unchanged; no text logged; `graphify update .` at the end.
- Roadmap rules: text first (changed 2026-12-18: the hint also shows in the live call), frontend code in `cuewise-fe`, no eval when nothing AI changes.
- Memory: defaults over confirmation questions (seams marked confirmed by default); the maintainer runs migrations.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx / graphify | `QuestionOut` lacks the type; `question_type` copied to follow-ups; `model_dump()` session build; migration head `a91c4e7d2b36`; client room reads the transcript, the cache holds `current_question` |
| ponytail | dropped transcript and backend-copy approaches; no service code |
| grilling | skipped by standing preference; seams set to project-convention defaults |
| ui-ux-pro-max | to use in Step 7/8 for card layout and accessibility |
| security-review | n.a.: one boolean input with strict validation, no auth or data change |

## Ready to Implement
- All spec requirements mapped; every AC/EC mapped (no uncovered IDs)
- Gate commands listed; every step names files and a verification command
- Approaches Considered filled; checkpoint interval set
- No deviations from spec

## Plan Review
Reviewed: 2026-12-18 | Level: low | Plan hash: 7b1e9be7 | HEAD: da27e53
Verdict: ready
Checked against code: 27 claims (0 graphify, 27 ctx_shell/ctx_search): 24 ok, 3 failed (fixed), 0 unverified
Findings: none open (lenses: coverage pass, step size pass, project rules pass, files and symbols 3 gaps fixed)
Fixed: Step 5 named `createInterviewSchema` (does not exist; it is `startInterviewFormSchema`) and vague "shared
fixtures" (now `tests/helpers/interviews.ts`); Step 7 put the mirrored fixture in a missing `tests/modules/interviews/fixtures/`
(moved to `tests/helpers/`); Steps 6 and 8 now name `CustomInterviewForm.test.tsx` and `RoomFrame.test.tsx`.
Left open: none. Not checked at low: step order, test tags, contracts (signatures, migration head was confirmed in /create-plan).

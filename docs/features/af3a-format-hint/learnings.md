# Learn: Format hint while answering (AF3a)

**Concepts:** a display-only choice stored on the session, one field shared by two schemas, a response field that already exists in the database, hiding UI while data is in flight, a copy list kept in step with another repo by a test. **Status:** built and tested (2026-12-18); the hand run in Join Now and `alembic check` are **pending** (they need `DIRECT_URL` and the migration run).

## 1. Why it exists
Since AF1 every generated main question has a type, and since AF3 the feedback says which parts of that type's format an answer had. While answering, the candidate sees none of it: they guess the type and the parts, and learn afterwards that "Validation" was missing. AF3a lets a candidate who wants to practise a format see it next to the question.

## 2. What it is
A switch on the setup page ("Show the format while I answer", off by default, not on the custom-interview form) is stored with the interview as `show_format_hint`. Every question the API returns now carries its `question_type`. In the Join Now room, when the switch is on and the question has a type, a small card shows `Hypothetical · Approach → Steps → Validation` with one line per part. Nothing else changes: not the questions, not the scoring, not the feedback.

```
setup switch -> POST /interviews {show_format_hint} -> session row
current_question.question_type (already stored since AF1) -> client cache -> FormatHintCard
```

## 3. When to use it
| Do this | When | Why / limit |
|---|---|---|
| Show the card | switch on, the question has a type, no question is streaming | the card is about the question on screen; a wrong card is worse than none |
| Show no card | switch off, an untyped or custom question, a finished interview, an ended call | older rows and pasted questions have no type |
| Keep the flag per interview | always | a progress view (AFP2) can later tell hinted interviews from unhinted ones |

**I'd revisit this when** a candidate wants the hint always on (a global preference, out of scope here), or when the live card is seen to lag behind the spoken question (see below).

## 4. How it works
| Option | Result |
|---|---|
| A. Card reads the cached interview's `current_question` | **chosen**: no transcript change; the answer mutation already rewrites that cache and a resync refetches it |
| B. Add the type to transcript lines and read the open question | more surface (schema, builder, tests) for the same card |
| C. Serve the card text from the backend | a new endpoint for static copy; the spec put copy in the client |

One request, walked through the code:
1. The setup form sends `show_format_hint` (`cuewise-fe/src/modules/interviews/components/setup/InterviewConfigForm.tsx:300`). `InterviewCreateIn` takes it as a strict boolean (`app/modules/interviews/schemas/interviews_schema.py:149`); the custom schema refuses it through `extra="forbid"`.
2. `InterviewsService.start` builds the session from `data.model_dump()`, so the flag is stored with no new service code (`app/modules/interviews/dependencies/models/interviews_model.py:66`; migration `alembic/versions/b3e7d1f94a62_add_show_format_hint.py`).
3. `QuestionOut` exposes `question_type` (`interviews_schema.py:228`), read from the row AF1 already filled and copied to follow-ups. Start, read, answer and the streamed `done` event all use `QuestionOut`.
4. The client parses it; an unknown type becomes null so a newer backend cannot break the room (`interviews.schema.ts:162`).
5. `LiveInterview` picks the type: switch on, not streaming, current step is a question (`ActiveInterview.tsx:368`). `RoomFrame` places the card under the stage in a box that scrolls on its own (`RoomFrame.tsx:112`).
6. The copy lives in `FORMAT_HINTS` (`constants.ts:603`); the drill page (AF4b) reuses `FormatHintCard`.

## 5. What can go wrong
| Failure | What the user sees | What the code does | Proof (test name) |
|---|---|---|---|
| Flag sent as `"true"`, `1` or null | a 422 | strict boolean | `test_a_non_boolean_show_format_hint_is_422`, `test_a_null_show_format_hint_is_422` |
| Flag sent on a custom interview | a 422, nothing created | `CustomInterviewCreateIn` forbids extra fields | `test_an_extra_field_is_422[show_format_hint...]` |
| Interview from before the migration | no card | the column's server default reads false; old questions have no type | `test_session_written_before_the_hint_column_reads_false`, `test_an_untyped_question_returns_null` |
| Next question is streaming | no card until it is complete | the card is hidden while `isStreaming` | `ActiveInterview: hides the card while the next question streams` |
| Backend sends a type the client does not know | no card, room works | `.catch(null)` on that field only | `turns a question type it does not know into null` |
| The flag leaks into a prompt | different questions or scores | it is read nowhere in `app/` except the schema and model | `test_the_interviewer_gets_the_same_messages_with_the_hint_on_and_off`, `test_the_score_and_write_calls_get_the_same_messages_with_the_hint_on_and_off` |
| The card's parts drift from the backend's | a wrong part name | a test compares the copy with a mirror of `FORMAT_PARTS` | `FormatHintCard.test.tsx: lists %s's parts in the backend's order` |

## 6. Try it yourself
1. Predict: with the switch on, which question types show an "(optional)" part? (Only story: Obstacle and Lesson.)
2. Start a mixed interview with the switch on, then call `GET /api/v1/interviews/{id}` and read `current_question.question_type`; compare with the card in Join Now.
3. Start another with the switch off; the same GET still returns the type (the API always sends it).

## 7. What surprised me
- No service change was needed: the session is built from every field of the create request, so adding the field to the schema and the model was enough.
- `script_*` helpers in the interview test fixture replace the fake model, so calls reset on each script; the flag test reads the calls after each run instead of slicing.
- The question plan is seeded by the session id, so two sessions plan different mixes; the flag test pins the seed.
- **Evals: none.** No prompt, rubric, model call or `ai/` file changed, so the baseline rule does not apply and there is no comparison file. The flag test above shows the model gets the same messages with the switch on and off.
- Measured 2026-12-18: backend `uv run pytest` 3682 passed, 10 skipped; client `npm test` 1190 passed; `npx tsc --noEmit`, `npm run lint` and `npm run build` clean; ruff clean.
- **Pending:** hand run of two question types in Join Now and in the live call with the switch on and off; `alembic check` (needs `DIRECT_URL`). In the live call, check one thing: the card changes when the interviewer finishes speaking the next question (the saved interview is reread then), so it can show the previous question's card for a moment. If that looks wrong, the fix is to hide the card while the agent speaks.

## 8. Check your understanding
1. Why does the API send `question_type` even when the switch is off?
2. Why is a follow-up's card the same as its main question's?
3. What happens in the room if the client gets `question_type: "riddle"`?
4. What would break if the flag were added to a prompt, and which test would catch it?

<details>
<summary>Reference answers (write yours first)</summary>

1. The switch decides only whether the client shows it; one response shape is simpler, and the type is not secret.
2. The follow-up row stores its main question's type (AF1), and the card reads the current question's type.
3. The field parses to null, so there is no card and the rest of the response is fine.
4. The questions or the score could change with a display choice; the two flag tests compare the recorded model messages with the flag on and off.

</details>

## 9. Go deeper / Still open
- Spec: `docs/features/af3a-format-hint/spec.md`; plan: `plan.md`; roadmap: `docs/interview-answer-formats-roadmap.md` (AF3a).
- Still to do: the hand run (two types, switch on and off, in Join Now and in the live call), `alembic check`, running the migration (the maintainer does).
- Next: AF4a (drill in the backend), then AF4b, which reuses `FormatHintCard` and `FORMAT_HINTS`.

# Learn: Drill in the backend (AF4a)

**Concepts:** reusing a marked call unchanged, a table of attempts, a guarded write that doubles as a lock, a fixed tip chosen in code (no model), refusing one session kind on paths made for another. **Status:** built and tested (2026-12-19); the marking latency, the migration on Neon and `alembic check` are **pending** (they need `DIRECT_URL`, the migration run and two hand-run drills).

## 1. Why it exists
Since AF3 feedback says which parts of a question's format an answer had, but only after a whole interview, and a candidate cannot try again. AF4a is the backend of a practice loop: pick one question type, answer one question, see at once which parts were there, and try again up to three times. The page that uses it is AF4b.

## 2. What it is
A drill is an interview session with `practice_style = drill` and a `drill_type`. It has 3 generated questions, all of that one type. Each answer is an **attempt**: it is marked at once by AF3's `mark_format_parts` (the same call and prompt, no change), stored as a row in `interview_drill_attempts`, and answered with the parts, the best fixed tip, and the previous attempt's parts. A question takes at most 3 attempts. The candidate moves on with an explicit `next`. There is no follow-up, no decide call, no score and no feedback document.

```
POST /interviews/drills            -> session (drill) + question 1 (typed, written by the interviewer)
POST /interviews/{id}/drill/attempts -> mark -> store -> {parts, tip, attempts_left}   (up to 3 per question)
POST /interviews/{id}/drill/next     -> question 2, then 3, then completed
GET  /interviews/{id}/drill          -> every shown question, its attempts, best attempt (resume and summary)
```

## 3. When to use it
| Do this | When | Why / limit |
|---|---|---|
| Use `/drills` + `/drill/*` | the candidate wants to practise one format | the realistic path stays one interview, one score |
| Use `/messages` and `/feedback` | a realistic interview | a drill refuses them with `409 DRILL_SESSION` |
| Count a retry | every stored attempt, marked or not | a marking failure still uses an attempt, so retries cannot be farmed |

**I'd revisit this when** the page shows that candidates want a score for a drill, or when marking latency (pending) is too slow for a "try again" feel; then a smaller marking model or a streamed marking result is the next question.

## 4. How it works
| Option | Result |
|---|---|
| A. A new `interview_drill_attempts` table, session columns `practice_style` and `drill_type` | **chosen**: the answer text and parts stay out of `interview_messages`, so every realistic query is untouched |
| B. Reuse `interview_messages` for attempts | every realistic reader (transcript, feedback, live) would have to learn to skip drill rows |
| C. A separate sessions table for drills | duplicates ownership, status, history and abandon rules |

One attempt, walked through the real code:
1. The route (`app/modules/interviews/routes/interviews_route.py:153`) applies the per-user limiter, 6 a minute (`DRILL_ATTEMPTS_PER_MINUTE`, `constants/interviews_constants.py:228`), then the controller calls `DrillService.attempt` (`services/interviews_drill_service.py:164`).
2. Every check runs before any model call: owned drill (404 for another user's), in progress, the current question, fewer than `MAX_DRILL_ATTEMPTS` attempts. Then `repo.release()` ends the read transaction so no connection waits during marking.
3. `_mark` (`interviews_drill_service.py:218`) calls AF3's `mark_format_parts`. Any exception is logged as `mark_failed` with only the error type, and the attempt is stored unmarked.
4. `drill_tip` (`utils/interviews_format_utils.py:34`) picks the tip in code: the fixed sentence of the first missing **required** part, else the story lens tip, else none. `not_confirmed` never gives a tip, because an unconfirmed part may be present.
5. `record_attempt` (`repositories/interviews_repository.py:350`) does a guarded write on `current_position` plus an insert. The unique `(question_id, attempt_number)` is the backstop. A rival attempt or a `next` that moved the drill on makes it return False, and the request answers 409 `QUESTION_NOT_CURRENT`.
6. `next` (`interviews_drill_service.py:239`) needs at least one attempt, writes the next typed question (the writer sees earlier questions with the candidate's latest answers), and moves with `advance_drill` (`repositories/interviews_repository.py:310`), also guarded. After the third question it completes the drill with no write.
7. `best_attempt` (`utils/interviews_format_utils.py:48`) gives the summary its best attempt: most required parts present, the later one on a tie, unmarked never best.
8. The realistic paths call `refuse_drill` (`utils/interviews_session_utils.py:60`) right after the ownership check: the answer turn (`services/interviews_answer_service.py:195`), feedback (`interviews_feedback_service.py:147`) and the live token (`interviews_live_service.py:44`).

**Why no eval.** No prompt, rubric, model or `ai/` file changed: marking is AF3's call with AF3's prompt, and the question writer is the one AF1 evaluated, called with a drill's type. The tip is a fixed sentence picked by `drill_tip`, so there is no new model output to score. The baseline rule (compare after an AI change) does not apply and there is no comparison file. The unit tests prove the model is called the right number of times and with what.

## 5. What can go wrong
| Failure | What the user sees | What the code does | Proof (test name) |
|---|---|---|---|
| A 4th attempt | 409 `DRILL_ATTEMPTS_USED` | refused before any model call, nothing stored | `test_a_fourth_attempt_is_409_and_stores_nothing_and_calls_no_model` |
| Marking fails or raises | 201, an unmarked attempt, no parts | stored and counted; only the error type is logged | `test_a_marking_failure_still_stores_the_attempt_and_counts_it`, `test_an_unexpected_error_from_marking_is_also_stored_as_not_marked` |
| Two attempts race | one wins, the other gets 409 | unique `(question_id, attempt_number)` plus the guarded write | `test_two_attempts_with_the_same_number_cannot_both_be_stored`, `test_a_rival_attempt_stored_during_marking_makes_this_one_409` |
| `next` while marking | the attempt gets 409 | the guarded write sees the moved position | `test_an_attempt_loses_when_the_drill_moved_on_meanwhile` |
| `next` with no attempt | 409 `DRILL_ANSWER_NEEDED` | nothing written, no model call | `test_next_needs_an_attempt_on_the_current_question` |
| The writer fails on `next` | 503, the drill stays | `next` can be sent again | `test_a_write_failure_keeps_the_drill_on_the_question_and_next_can_be_sent_again` |
| Too many attempts a minute | 429 with Retry-After | the limiter runs first, nothing stored | `test_past_the_limiter_is_429_with_nothing_stored_and_no_model_call` |
| An answer that instructs the model | marked as text, no leak | the answer never reaches the logs or the trace | `test_an_answer_that_tries_to_instruct_the_model_is_only_text_and_is_never_logged` |
| A drill sent to the realistic paths | 409 `DRILL_SESSION` | `refuse_drill` before any model call | `test_a_realistic_answer_to_a_drill_is_refused_before_any_model_call`, `test_a_streamed_answer_to_a_drill_is_refused_as_plain_http`, `test_feedback_for_a_completed_drill_is_refused_and_none_exists`, `test_a_live_token_for_a_drill_is_refused_and_nothing_is_dispatched` |
| An interview sent to a drill path | 409 `NOT_A_DRILL` | `_owned_drill` | `test_an_interview_is_not_a_drill`, `test_an_interview_is_not_a_drill_for_next_and_read` |
| Someone else's drill | 404, same as a missing one | ownership first | `test_another_users_drill_is_404`, `test_another_users_drill_is_404_for_next_and_read` |
| History shows a drill wrongly | a wrong "answered" count | a drill counts questions with an attempt; interviews are unchanged | `test_a_drills_answered_count_is_the_questions_with_an_attempt`, `test_an_interviews_answered_count_is_unchanged` |

## 6. Try it yourself
1. Predict: you answer question 1 twice, then call `next`, then call `GET /drill`. What are `attempts_left` and `answered_count` in the history list? (Question 1 has 1 left; history says 1.)
2. Start a `hypothetical` drill, send an answer with no validation step, and read the tip. Predict the sentence first: it is the fixed text for the first missing required part, never model text.
3. Send a 4th attempt and watch the model calls: there are none.
4. Start a realistic interview while a drill is in progress. Predict the drill's status (abandoned) and read it back.

## 7. What surprised me
- **The spec was wrong on EC3.** It said a second start returns 409. The code abandons the old session, as every start does, and 409 only happens on a lost race. The maintainer chose "abandon", so spec and plan were corrected, with tests for both paths.
- **A no-op guarded update is a lock.** `record_attempt` sets `current_position` to itself with a `WHERE current_position = expected`; the row count says whether `next` moved the drill, with no `SELECT ... FOR UPDATE`.
- **Answer text is the only secret.** The trace input is the question id, never the answer; a log-capture test makes sure no later change leaks it.
- **Marking latency: pending.** The number comes from two hand-run drills (two question types) read from the `drill-attempt` traces in Langfuse, after the maintainer sets `DIRECT_URL` and runs migration `d6a2f8b31e75`. No number is written here until then.
- **Evals: none** (see section 4).

## 8. Check your understanding
1. Why is an unmarked attempt still counted against the 3?
2. Why does the guarded write live in the repository and not in the service?
3. How does a drill avoid showing up in `/feedback`, and where would you add a new realistic path's guard?
4. What if two tabs both press "next" at once?

<details>
<summary>Reference answers (write yours first)</summary>

1. If it were free, a failing marking call would give unlimited retries, and a user could probe marking by sending answers that break it. Counting it keeps the cost per question bounded.
2. It is a database rule: "this write is valid only if the position is still X". The service decides the rule; the repository holds the SQL and returns True or False.
3. `refuse_drill` runs right after `owned_session` in the answer, feedback and live services. A new realistic path calls it the same way, after the ownership check so a stranger still gets 404.
4. Both call `advance_drill` with the same expected position. One swap wins; the other returns False and the request answers 409, with at most one extra question written (and discarded).
</details>

## 9. Go deeper / Still open
- Spec: `docs/features/af4a-drill-backend/spec.md`. Plan: `docs/features/af4a-drill-backend/plan.md`. Next slice: AF4b, the drill page in `cuewise-fe`.
- **Pending (maintainer):** set `DIRECT_URL`, run migration `d6a2f8b31e75` (and AF3a's `b3e7d1f94a62`) on Neon, run `alembic check`, and hand-run two drill types to record marking latency (AC14).
- Open: a drill has no score or feedback document by design; AFP2 (progress per format) is where drill attempts could feed a trend.

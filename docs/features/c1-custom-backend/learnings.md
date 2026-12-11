# Learn: custom interviews in the backend (C1)

Paths are relative to `cuewise-be`.

## 1. Why it exists
A candidate often has the real list of questions they will be asked: from a job posting, a recruiter or a friend. Cuewise only
asked questions its model wrote, so they could not rehearse that list. C1 lets the API start an interview from the candidate's own
questions. C2 builds the page that sends them; C3 builds the feedback.

## 2. What it is
- `POST /api/v1/interviews/custom` takes a role, a level, one `interview_type` (behavioral or technical, never `mixed`) and
  1 to 10 questions of up to 500 characters each. It stores them as the interview's own question rows.
- The session has a new `mode` column: `generated` (everything before C1) or `custom`.
- Each answer moves to the next pasted question with a predefined acknowledgement. The last answer completes the interview with a
  predefined closing line. **No model runs at any point**: not at start, not on a turn, and no Langfuse trace opens.
- Both rooms (Join now and Join live) work unchanged, because they read stored rows and turn results.
- Feedback for a custom interview is refused with a 409 `CUSTOM_FEEDBACK_UNAVAILABLE` until C3.

## 3. When to use it
When the candidate brings the questions. A generated interview is still the way to start from only a role and a level.

## 4. How it works
One request, start to finish:
1. `start_custom_interview` (`app/modules/interviews/routes/interviews_route.py:114`) only declares the path and the permission. The
   controller (`interviews_controller.py:39`) calls the service and builds the response.
2. `CustomInterviewCreateIn` (`app/modules/interviews/schemas/interviews_schema.py:129`) does all the cleaning at the boundary.
   Each item is a strict string, trimmed, at most 500 characters (so a 422 names the item's index, `body.questions.N`, never its
   text). The raw list is capped at 50 first. `_clean_questions` (`:121`) then drops blank items and checks the count. The
   validator messages name the limit only, and the project's 422 handler already drops Pydantic's `input`.
3. `InterviewsService.start_custom` (`app/modules/interviews/services/interviews_service.py:159`) builds the session (mode `custom`,
   `question_count` = the number of questions, no minutes, no job description) and one `InterviewQuestion` per question (main,
   `category` = the list's type, `source` = the existing `stored`). It reuses `InterviewsRepository.start`, which abandons the
   user's in-progress interview and saves everything in one commit. It has no model, trace, retrieval or interviewer.
4. A turn: `AnswerService.prepare_answer` reads `session.mode` once into `TurnContext.custom`
   (`interviews_answer_service.py:232`). `uses_interviewer` is false for a custom turn (`:251`), which keeps the plain turn, the
   streamed turn and the live call off the model. `finish_answer` has its own first branch for custom (`:281`): the next stored
   question, or complete when there is none, logging `source="custom"`.
5. The older stored-questions branch below it is untouched. Sessions from before the one-question-at-a-time design (mode
   `generated`, every question stored up front) still send their last question to the interviewer.
6. `FeedbackService.generate` raises `CustomFeedbackUnavailableError` (`app/core/errors.py:55`) right after the ownership check
   (`interviews_feedback_service.py:141`), before the completed check, so nothing is claimed and no model runs.

Decisions and why:
- **One category per list.** `interview_type` is copied into every question's `category`. A mixed list would get one set of
  reactions now and one set of feedback criteria in C3. C3 reads `category` per question, so a per-question choice later needs no
  change to the rows.
- **A flag on `TurnContext`, not a second service.** One turn path serves three entry points (plain, streamed, live).
- **`mode` is the only marker.** Questions keep the existing `stored` source, so the report tooling needs no change (it skips turns
  logged as `custom`).
- **`completes_without_llm` is unchanged.** On a custom interview's last question `last_main` is already true, so today's rule
  gives the right answer.

## 5. What can go wrong
- A 501-character question, an extra field, a number in the list, a `mixed` type, 11 questions or more than 50 raw items: 422, and
  no text in the detail (`test_a_long_question_names_its_index_never_its_text`, `test_an_extra_field_is_422`,
  `test_a_wrong_type_is_422`, `test_a_mixed_list_is_422`, `test_eleven_questions_are_422_and_ten_are_201`,
  `test_more_than_fifty_raw_items_are_422`).
- The last answer reaching the interviewer: the stored path used to run the model on its last question. The custom branch
  prevents it (`test_the_last_answer_completes_with_a_closing`, plain and streamed, with every fake asserted empty).
- Old stored sessions changing behaviour: the existing stored-questions tests pass unchanged.
- Feedback on a custom interview claiming a row or calling the model (`test_feedback_for_a_custom_interview_is_409_and_runs_nothing`,
  in progress and completed).
- A migration picking up unrelated drift: the autogenerated revision held only the `mode` column, and `alembic check` is clean.

## 6. Try it yourself
- Predict, then run: `POST /api/v1/interviews/custom` with `["  Q1  ", "", "Q2"]`. How many questions does the session have? (2.)
- Send the same list with a 501-character item at index 1. Which field does the 422 name? (`body.questions.1`.)
- Start a custom interview, answer everything, then `POST` its feedback. Which code comes back? (`CUSTOM_FEEDBACK_UNAVAILABLE`.)

## 7. What surprised me
- Two tests already passed before the turn change: a non-last custom answer already took the stored path. Only the last answer
  failed first, for the right reason (the decide call ran).
- The route has no `responses=` for 409 or 503 because a custom start can raise neither; the router-level 422 covers it.
- The `ruff check .` gate reports 47 errors in old Alembic revisions, none from C1; the gate that matters is `app` and `tests`.

## 8. Check your understanding
1. Why does `prepare_answer`, and nothing after it, read `session.mode`?
2. Why do the pasted questions keep `source` `stored` instead of getting a new value?
3. Why is the feedback check before the completed check?

<details><summary>Answers</summary>

1. One switch, read in one place, keeps the turn, the stream and the live call free of mode checks, and `TurnContext` carries the
   answer as plain data.
2. A second marker for the same fact would need a report change and could disagree with `mode`.
3. Otherwise an in-progress custom interview would get `INTERVIEW_NOT_COMPLETED`, which tells the client to wait for something
   that never arrives.
</details>

## 9. Go deeper / Still open
- C2 must handle the new 409: after a live call completes, the client opens feedback automatically (U8b2b).
- C3 deletes the feedback guard and adds feedback for custom interviews.
- The live-call cut-off (end-of-turn commit before the last words' transcript) affects custom interviews the same way; it belongs
  to the live-call line (U8c).
- No eval: C1 changes no prompt, model call or `ai/` file.

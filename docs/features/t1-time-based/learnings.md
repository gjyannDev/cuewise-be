# Learn: time-based interviews (T1)

Backend paths are relative to `cuewise-be`; frontend paths (`src/…`, `tests/…`) to `cuewise-fe`.

## 1. Why it exists
A candidate with a free 10 minutes had to guess a question count (1 to 10), so the interview ran shorter or longer than
the time they had. T1 lets them say how long they have and leaves the guessing to the backend.

## 2. What it is
- The setup form offers 5, 10 or 15 minutes (10 chosen). The backend turns the minutes into a number of main questions at
  1.5 min each, so 5 → 3, 10 → 6, 15 → 10, and stores both the minutes and the count.
- Each main question now gets at most **one** follow-up (`MAX_FOLLOW_UPS` 2 → 1), so the 1.5 min rate covers a question
  and its follow-up together.
- New interviews show "about N min" where the app showed a question count; interviews made before T1 keep their count.
- Prompts, the turn, completion, feedback and reports still read `question_count`; nothing downstream knows about minutes.

## 3. When to use it
Whenever a candidate starts an interview from the setup form. `question_count` is still accepted by the API (exactly one of
the two), because the live caller, the test fixtures and the eval tooling need exact counts.

## 4. How it works
1. The form (`src/modules/interviews/components/setup/InterviewConfigForm.tsx`) shows a segmented `RadioGroupField` on
   `duration_minutes`; `src/shared/forms/RadioGroupField.tsx` keeps numbers as numbers (the radio group itself only deals
   in strings). The zod schema (`startInterviewFormSchema`) accepts 5, 10 or 15 and its output carries no `question_count`.
2. `InterviewCreateIn` (`app/modules/interviews/schemas/interviews_schema.py:106`, `:112`) takes `duration_minutes` and
   `question_count`, both strict ints, checks the minutes against `DURATION_MINUTES_CHOICES`
   (`interviews_constants.py:165`) and requires exactly one of the two.
3. `InterviewsService.start` (`app/modules/interviews/services/interviews_service.py:101`) sets
   `question_count = data.question_count or question_count_for_minutes(data.duration_minutes)` and builds the session row
   and the `InterviewSetup` from it. The mapping rule lives only here, in the service layer.
4. `question_count_for_minutes` (`app/modules/interviews/utils/interviews_utils.py:416`) is `floor(minutes / rate)`, at least
   1 and at most 10. The rate (`MINUTES_PER_MAIN_QUESTION`, `interviews_constants.py:166`) is a parameter, so the cap and the
   floor are tested without patching constants.
5. The column `interview_sessions.duration_minutes` (migration `alembic/versions/c4d7e1a95b20_add_duration_minutes.py`) is
   nullable and not backfilled. `SessionOut` and `InterviewListItemOut` return it.
6. The client shows the length through `formatInterviewLength` (`src/modules/interviews/utils/format.utils.ts`): "about N
   min" when `duration_minutes` is set, the question count when it is null. The title bar and the dashboard's continue card
   use it; the lobby summary uses the chosen minutes instead of its own estimate. The progress bar and history keep
   counting questions.
7. `MAX_FOLLOW_UPS = 1` (`interviews_constants.py:180`) is read by the code that enforces the cap (`plan_write`,
   `apply_limits`) and by the prompts through `{{max_follow_ups}}`, so no prompt file changed.

## 5. What can go wrong
- Minutes that are not a choice, a float (`10.0`) or a string (`"10"`), both fields, or neither: 422 (route tests
  `test_invalid_setup_is_422_and_creates_nothing`, ids `minutes-*`).
- A minutes request building the session with `question_count=None` (`**data.model_dump()`): the service sets the derived
  count before the row (`test_minutes_are_turned_into_main_questions_and_both_are_saved`).
- A thread that already had 2 follow-ups when the deploy lands: "left" is negative and the code moves on
  (`tests/modules/interviews/ai/turn/test_turn_limits.py`).
- A model that always follows up: one follow-up per main question, the second request overridden as `cap_reached`
  (`test_a_model_that_always_follows_up_gets_exactly_one_per_main_question`).
- The cap lives in rendered prompts too: 16 golden hashes in `test_profile_context.py` moved with it. The full suite found
  them; the plan had not listed them.

## 6. Try it yourself
- Predict, then run `uv run pytest tests/modules/interviews/utils/test_question_count_for_minutes.py`: what does 12 minutes
  give at the default rate? (12 / 1.5 = 8.)
- POST `/api/v1/interviews` with `duration_minutes: 10` and again with `question_count: 6`. Predict which response has
  `duration_minutes: null`.
- Hand check (AC7, the maintainer, 2026-12-11): start an interview from Join live with minutes, answer naturally, and note
  how many main questions it asked and how long it ran (table in section 7). Done for 5 minutes only; see the gaps there.

## 7. What surprised me
- Real lengths against minutes chosen (AC7, hand check by the maintainer on 2026-12-11; partly recorded):

  | Room | Minutes chosen | Main questions | Follow-ups asked | Real length |
  |------|----------------|----------------|------------------|-------------|
  | Join live | 5 | 3 (as the maintainer reported; matches 5 → 3) | at least 1 (the log excerpt starts after the first main question) | not measured |
  | Join live | 10, 15 | the maintainer reported "and so on" (same mapping); counts not given per run | not recorded | not measured |
  | Join now | not reported | not reported | not reported | not reported |

  The one log excerpt we have (the live agent's output, 15:46 to 15:49) shows the interview closing on its own after the
  last main question's answer (`action complete`). It covers the end of the interview only, so it gives no total length.
  The mapping works end to end; the 1.5 min rate is still untested, because no run recorded its real length. The rate
  stays a judgement, and P1 (a time cap) is not yet shown to be needed or not needed.
- A long answer was cut short on the live call, and it has nothing to do with the minutes. In the log, the end-of-turn
  check committed the turn 0.42 s after the candidate stopped speaking (`trigger: vad`, probability 0.77, wait 0.3 s). The
  speech-to-text final for the last words arrived 0.18 s later. The turn had already been submitted with 291
  characters, so the last words were dropped (`discarded_speech 1`) and, because the candidate was still speaking, the
  interviewer's follow-up was cut off mid-line (`questions_interrupted 1`). Earlier pauses in the same answer were
  fine: three end-of-turn checks with probabilities of 0.002 to 0.08 each waited the full 6 s. `stt_to_submit_ms` was 1,
  which shows `LIVE_AGENT_ANSWER_SILENCE_SECONDS` was still at its default of 0, so nothing waited after LiveKit's
  decision. Not changed in T1 (see section 9).

- The 422 tests for bad minutes already passed before the schema change, because the old schema refused the unknown
  `duration_minutes` field. They only mean something once valid minutes are accepted, which a separate test proves.
- Changing one constant moved 16 golden prompt hashes, a report integrity line and a golden report file. Constants that
  reach prompts are wider than the grep for their name suggests.
- Radix's radio group only deals in strings, so a numeric form value needed a small change in the shared
  `RadioGroupField` rather than a string workaround in the schema.

## 8. Check your understanding
1. Why does the service, not the schema, turn minutes into a question count?
2. Why does an old interview show "5 questions" and a new one "about 10 min" while both progress bars say "Question N of M"?
3. Why was `MAX_FOLLOW_UPS` changed in the same feature as the minutes rate?

<details><summary>Answers</summary>

1. The mapping is a business rule; the layers keep rules in services and make the schema only check shape and allowed
   values.
2. `duration_minutes` is null for old rows, so the client falls back to the count; the progress bar counts main questions
   either way (`question_count`).
3. The 1.5 min rate assumes a main question and its follow-up together; with up to two follow-ups the same minutes would run
   long more often.
</details>

## 9. Go deeper / Still open
- The 1.5 min rate is a judgement, not a measurement. The AC7 hand check confirmed the mapping (5 minutes gave 3 main
  questions) but recorded no real length, so it neither supports nor refutes the rate. Time one 10-minute run next time;
  if interviews run long, P1 (a time cap) is the follow-up.
- AC7 is only partly done: no Join now run was reported, and only the 5-minute run has numbers. The maintainer chose to
  move on to the next slice with this gap.
- Live calls can drop the last words of a long answer when the end-of-turn commit beats the speech-to-text final (section
  7). Candidate fix, outside T1: set `LIVE_AGENT_ANSWER_SILENCE_SECONDS` to about 2 (the timer waits while the candidate is
  speaking, so the late words join the answer), then re-run a long answer and check `discarded_speech` is 0. It costs
  about 2 s of extra wait on every answer. This belongs to the live-call roadmap, not to T1.
- `MAX_FOLLOW_UPS` 1 shipped without an eval, by the maintainer's exception (roadmap rules); no baseline row was added.
- Two comments still say "2 follow-ups each" (`interviews_constants.py` token estimate, `TranscriptOut`); they remain true as
  upper bounds for older interviews.

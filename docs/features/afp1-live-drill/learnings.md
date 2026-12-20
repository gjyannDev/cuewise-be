# Learn: a drill in the live voice call (AFP1)

**Concepts:** reusing one service from a second entry point, a closed set of spoken replies chosen in code, the same event types for a different flow, state read per turn instead of kept in the agent, numbers-only timing logs. **Status:** built and tested 2026-12-20 (backend 3820 passed, client 1320 passed); the live hand runs (AC14) and AF4a's marking latency (AC13) are **pending** with the maintainer.

## 1. Why it exists
A drill (AF4a backend, AF4b page) could only be practised by recording an answer and sending it in Join now. The live voice call, which is the closest thing to a real interview, answered a drill with a 409 (`DRILL_SESSION`). A candidate who wants to practise a format out loud, hear the tip and try again had no way to do it.

## 2. What it is
The same drill, spoken. The agent asks the drill question; the candidate answers out loud; the answer is marked by AF4a's unchanged marking call; the agent says the tip the code chose ("Next time, say the order you would work in") and asks "Try again, or next question?". The candidate says "try again" or "next question". After a third try the agent moves on by itself. After the last question it says a closing line and leaves, and the screen opens the drill summary. The call screen shows the parts and the tip in AF4b's panel, without buttons, because the choice is spoken.

```
answer (long)  -> Acknowledge -> attempt (marked, stored) -> tip + "Try again, or next question?"
"try again"    -> "Okay, go ahead."          (nothing stored, no acknowledgement)
"next"         -> next question spoken        (a model call writes it; nothing is spoken meanwhile)
3rd attempt    -> tip + "...let's move on." + next question, no reply needed
```

## 3. When to use it
| Do this | When | Why / limit |
|---|---|---|
| Speak only the code-chosen tip | always in a drill | no model-written speech, so no prompt, no eval and no injection path into the voice |
| Show the breakdown on screen | always | a list of parts is poor spoken material; the screen is already there |
| Read the attempt count from the database each turn | every non-answer reply | survives a rejoin and an answer given in another tab; costs one cheap read |
| Handle "try again" and "next" without an acknowledgement | only for short phrase replies | an acknowledgement before an answer is what hides the marking time; a phrase reply has nothing slow to hide, except "next" (see 7) |

**I'd revisit this when** the measured p90 of a drill turn (speech end to tip audio) is over U8a's 5301 ms bar, or when candidates say "next" and sit in silence while the next question is written: then give "next" an acknowledgement.

## 4. How it works
Options considered:

| Approach | Verdict |
|---|---|
| A. A drill branch inside `LiveTurnService.voice_turn`, returning the same event types the agent already speaks | **Chosen.** The agent's speaking, repeat bookkeeping and leave-on-complete work unchanged; rules stay in a service (project layers) |
| B. A second turn source in the agent | duplicates acknowledgement, timing, outage and race handling |
| C. The agent calls the HTTP drill routes | needs a user token in the worker and an extra network hop per turn |

One answer, through the code:
1. The candidate speaks; `InterviewCall` gathers the text and calls `voice_turn` (`interviews_live_turn_service.py:195`: `if call.drill:` hands the text to `_drill_turn`, before the realistic repeat check, otherwise "one more time" would repeat the question instead of starting a retry).
2. `_drill_turn` (`:221`) classifies the text twice, with and without an attempt (`classify_drill_reply`, `interviews_utils.py:611`). Both readings can only differ for words the retry and repeat lists share, never for an answer, so an answer is known before any database read and is acknowledged at once.
3. `_drill_run` (`:245`): an answer goes to `_drill_attempt` (`:267`), which calls `DrillService.attempt` in a worker thread. A reply that is not an answer first reads the call's question and its attempt count (`_attempts_on`, `:305`): if the drill has moved on (another tab) the candidate hears the current question or the closing line (`_moved`, `:349`); otherwise retry gets the go-ahead line, next moves on (`_drill_next`, `:286`), a question with no attempt gets "Give this one a try first", and a repeat phrase repeats the question.
4. The turn returns the existing `SpeakAfterSave`, with the same question id and text, so the agent's repeat and rejoin logic keep working (`_same_question`, `:400`). The agent logs one `live_turn_timing` line (`interviews_agent_call.py:306`).
5. The client rereads the interview after each spoken turn; `LiveDrill` rebuilds the latest result from the stored drill (`ActiveInterview.tsx:165`) and `LiveDrillPanel` shows it above the controls (`LiveCallScreen.tsx:166`).

Where the pieces live:
- Replies and lines: `interviews_constants.py:666` (`DrillReply`), `:678` and `:689` (the phrase lists), `:699` to `:705` (the spoken lines).
- The token guard lifted: `LiveService.issue_token` (`interviews_live_service.py:40`) no longer calls `refuse_drill`; the realistic answer and feedback paths still do.
- A drill service per unit, built without retrieval (only `start` uses it): `interviews_live_turn_dependencies.py:59`.
- After a live drill, `useInterviewCompletion` opens the drill's own screen (`use-interview-completion.ts:28`) instead of the feedback page.

## 5. What can go wrong
| Failure | What the user sees | What the code does | Proof (test name) |
|---|---|---|---|
| Marking fails or times out | "I couldn't check that one. Try again, or next question?" | the attempt is stored without parts and counts toward the three | `test_an_unmarked_attempt_speaks_the_unmarked_line_and_counts` |
| The drill moved on in another tab | the agent speaks the current question | nothing is stored for the stale answer | `test_a_drill_moved_on_elsewhere_speaks_its_current_question_and_stores_nothing` |
| The drill ended in another tab | the closing line, then the agent leaves | `_moved` returns the closing line for a drill (a drill has no interviewer messages to read) | `test_a_drill_completed_elsewhere_speaks_the_closing_line` |
| An error inside the turn | the outage line; rejoining lands on the open question | the turn becomes `Outage`, stored attempts stay | `test_an_error_in_a_drill_turn_is_an_outage_and_keeps_the_stored_attempts` |
| The next question cannot be written | the outage line | the drill stays on its question; the next reply moves on (attempts used) | `test_a_failed_next_is_an_outage_and_the_drill_stays_on_its_question` |
| A reply after the three tries were used (a rejoin after a failed next) | the next question | `DrillAttemptsUsedError` becomes a move-on, nothing stored | `test_a_reply_with_no_attempts_left_moves_on_without_storing_it` |
| "Next I would check the logs" | counted as an answer | a one-word phrase counts only as the whole reply | `test_any_other_reply_is_an_answer` |
| "One more time" | a retry after an attempt, a repeat before one | the attempt count decides the order | `test_one_more_time_is_a_retry_after_an_attempt_and_a_repeat_before_one` |
| A live drill ends and the client pushes the feedback page | a 409 page | `complete()` opens the drill's own screen for a drill | `opens a finished drill's own screen, never the feedback page...` (`use-interview-completion.test.tsx`) |
| Another user's drill | 404 | `owned_session` in the token route and in `DrillService` | `test_a_strangers_live_token_request_for_a_drill_is_still_a_404` |

## 6. Try it yourself
Predict first, then run `uv run pytest tests/modules/interviews/services/test_live_turn_service.py -q -k "drill or retry or next or attempt"`.
1. In `test_a_retry_phrase_gets_the_go_ahead_line...`, change `"Let me try again"` to `"try again please I think"`. Prediction: still a retry (a listed phrase among at most 8 words). Then pad the reply to nine words. Prediction: an answer (over the word limit) and a stored attempt.
2. Remove `DRILL_RETRY_PHRASES` entry `"one more time"`. Prediction: after an attempt it becomes a repeat of the question, and `test_one_more_time_is_a_retry...` fails.
3. Hand run (AC14), with the worker running (`uv run python -m app.modules.interviews.agent.interviews_agent_main dev`, migration `d6a2f8b31e75` on the database the API uses):
   a. Start a story drill, then Join live. Answer the first question in about 20 seconds. Write down: did you hear the acknowledgement, then the tip, then "Try again, or next question?"
   b. Say "try again", answer again (the screen should show the before/after of the parts), then say "next question".
   c. Answer the second question three times without saying anything between: after the third the agent should move on by itself.
   d. Finish the third question with "next question": the agent should say the closing line, leave, and the screen should show the summary (not a feedback page).
   e. Repeat with a hypothetical drill.
   f. Read the timings: `uv run python -m app.modules.interviews.tooling.reports.interviews_live_summary logs/app.log --since <UTC time of the run> --session <session id>`. The rows to copy: speech end to acknowledgement audio, `mark_ms`, `next_ms`, speech end to question audio (for a drill answer that is the tip). Phrase replies are counted as "drill choice" and left out of the table; read them straight from the log lines.

## 7. What surprised me
- **No eval, and why:** no prompt, rubric or model call changed. The marking call is AF3's, unchanged; the spoken tip is `MISSING_SENTENCES` / `LENS_TIP_TEXTS` (fixed text). If a spoken line is ever model-written, `docs/evals/baselines.md` applies.
- A live drill's token guard test was an AF4a test that asserted the refusal; it had to be flipped, not deleted (`test_drill_guards.py`).
- The agent's realistic path has a latent assumption: a completed interview's closing line is an interviewer message. A drill has none, so `_moved` needed a drill branch.
- React Compiler lint (`react-hooks/preserve-manual-memoization`) failed `ActiveInterview` when `storedResult(...)` was called inside `LiveInterview`; computing it in `LiveDrill` (which owns the drill read) fixed it with no behaviour change.
- The "no tip" line cannot say "every part was there": the tip is also empty when only an optional part is missing, so it reads "No required part was missing."
- `drill_choice` turns have no acknowledgement on purpose. A "next" turn writes the next question (a model call) and nothing is spoken meanwhile: its length is `next_ms`.

Measurements still to take (**pending**, maintainer):
- AF4a's marking latency, p50 and p90 of the `drill-attempt` traces in Langfuse, from the two hand-run drills. Bar: p90 at or under 5301 ms (U8a Run B p90). Over the bar, AFP1 does not ship.
- Per-turn latency in the live call (speech end to tip audio, `mark_ms`, `next_ms`) from the AC14 runs.
- Whether LiveKit's end-of-turn model holds short replies ("next") for the full 6 s (U8c1 carried this: short first answers took up to 6.2 s).
- How the tip and choice lines sound through Deepgram TTS.

### Eval log (AI features only)
No eval run for this slice: no prompt, rubric, model call or `ai/` change.

## 8. Check your understanding
1. Why does `voice_turn` check `call.drill` before `is_repeat_request`?
2. Why classify twice (with and without an attempt) before reading the database?
3. How does a candidate who rejoins mid-drill keep the choice by voice?
4. What if the third attempt is stored but writing the next question fails?
5. Why is the spoken tip safe from prompt injection?

<details>
<summary>Reference answers (write yours first)</summary>

1. `is_repeat_request` matches "one more time" and "say it again", which after an attempt mean a retry. Run first, it would repeat the question instead (`interviews_live_turn_service.py:195`).
2. The two readings differ only for phrases both lists know; an answer is the same in both. So an answer is recognised, and acknowledged, before any database read, which keeps the acknowledgement fast.
3. The count of attempts is read from the database on every non-answer turn (`_attempts_on`), not kept in the agent, so a new call sees the stored attempts (`test_a_call_opened_after_an_attempt_was_stored_earlier_still_takes_next`).
4. The attempt stays stored, the turn becomes an `Outage`, and the agent speaks the outage line. On rejoin the question has three attempts, so any reply moves on (`DrillAttemptsUsedError` becomes a `next`).
5. It is fixed text chosen by code from the marked parts (`drill_tip`); the candidate's words are only fenced in the marking prompt, never spoken back.

</details>

## 9. Go deeper / Still open
- Spec, plan and task: `docs/features/afp1-live-drill/`. Roadmap: `docs/interview-answer-formats-roadmap.md` (AFP1).
- Earlier slices this builds on: `docs/features/af4a-drill-backend/learnings.md` (the marking latency is still pending there), `docs/features/af4b-drill-page/learnings.md`, `docs/features/u8c1-turn-taking-timing/learnings.md` (the end-of-turn hold on short replies).
- **Open for the maintainer:** AF4a's marking latency and migration `d6a2f8b31e75` on Neon; the two live hand runs (AC14); whether to give "next" an acknowledgement after hearing the gap.
- **Known limits:** tip lines count as "questions spoken" in `live_call_usage`; the previous answer's text is not shown in the live before/after (the transcript panel has it); the live drill is not rate limited by the route's limiter (the 3 by 3 cap and one active session bound its cost).
- Unlocks: AFP2 (progress per format) can read drill attempts the same way whether they came from Join now or the live call.

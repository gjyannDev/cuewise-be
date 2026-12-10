# Learn: counting barge-in (a candidate cutting a question short)

**Concepts:** barge-in, a per-line counter fed by the line's own result, numbers-only logs, counting where an event ends (not where it is reported). **Status:** built and unit-tested 2026-12-10. The live number is **pending** (no live run in U8c2: the headphones check is deferred, and the maintainer runs live calls).

## 1. Why it exists
- A candidate can already talk over the interviewer, and LiveKit stops the question (`LIVE_AGENT_INTERRUPTION_MIN_WORDS=1`). Nobody could say how often.
- The per-turn `live_turn_timing.interrupted` flag mixes two things: speech discarded during a turn, and a question cut short. U8a's 60 to 67% "interrupted" was yet another measure (the spike's flag, which counted speaker echo too).
- The call app relies on headphones (no echo handling of our own, decided 2026-12-09), but the lobby never said so.

## 2. What it is
- **Barge-in**: the candidate starts speaking while the interviewer's line is still playing.
- Each call now logs two integers: `questions_spoken` (question lines the agent spoke) and `questions_interrupted` (the ones the candidate cut short). The live summary adds them over the calls and prints `interrupted questions X of Y (Z%)`.
- A question line is the first question, the line after a turn (reaction plus question), and the question a repeat speaks again. The opening line, acknowledgement, lead-in ("Sure."), closing line and outage line are never counted.
- The lobby now shows "Headphones required: the interviewer can hear your speakers." under the buttons, linked to "Join live" with `aria-describedby`.

## 3. When to use it
| Do this | When | Why / limit |
|---|---|---|
| Read the interrupted share in `interviews_live_summary` | after a live run with 10+ turns | one number per call set; it is a share of question lines, not of turns |
| Compare it with `repeat restarts` | when the share looks high | a line cut short and then repeated is in both counts on purpose |
| Do not compare it with U8a's 60 to 67% | always | different measure (the spike's per-turn flag, with echo) |

**I'd revisit this when** a live run shows a share high enough to tune LiveKit's interruption options (min words, false-interruption resume), or when EC6 below shows up in a real log.

## 4. How it works
| Option | Verdict |
|---|---|
| A. Count in `_speak`, per `say` call, with a `question` flag | **chosen**: one count per line by construction; a line a repeat stopped is still counted, because its own `say` returns |
| B. Count in `_after_turn` from `_line_cut_short` and `_stop_line()`, plus an epoch marker | more state, double-count risk (the U8c1 R5 review) |
| C. Derive it from `live_turn_timing.interrupted` | no "spoken" denominator, and it mixes discards with cut-short lines |

One question walked through:
1. `InterviewCall.start` speaks the question with `question=True` (`interviews_agent_call.py:168`). Later questions come from `_after_turn` (`:353`, only when the interview is not `completed`) and a repeat's question (`:373`).
2. `_speak` (`:381`) awaits `speaker.say`. It counts only after `say` returns, so a failed line counts nothing (`:395`, `:396`).
3. A line counts as interrupted when `Played.interrupted` is set and the call is not `closed`.
4. `counts()` returns both numbers (`:226`). `call_usage_log_fields` (`interviews_agent_main.py:63`) spreads `**call.counts()` into the `live_call_usage` line. It was a closure before the review (R4) and is now a function, so `test_agent_livekit.py:368` fails if the spread is removed.
5. The summary sums them (`interviews_live_summary.py:144`) and `render` prints the share, `n/a` when no question was spoken (`:234`).

Decision on EC9 (false interruption): LiveKit Agents 1.9.1 pauses the audio on a possible interruption and only sets `interrupted` if the handle is then interrupted for real, so a resumed line is not counted. Read from `voice/agent_activity.py`; no unit test (the fake has no pause).

## 5. What can go wrong
| Failure | What the user sees | What the code does | Proof (test name) |
|---|---|---|---|
| Candidate talks over a question | the interviewer stops, speech becomes the answer | +1 spoken, +1 interrupted | `test_a_question_the_candidate_cut_short_is_one_interrupted_question_and_speech_is_still_discarded` (`test_agent_call.py:274`) |
| A repeat is said over a playing question | "Sure.", then the question again | the stopped line counts interrupted once, the repeat adds a spoken line | `:289`, and LiveKit-first variant `:304` |
| A second repeat over "Sure." | same | lead-in counted nowhere; the newer question counts once | `:316` |
| Reaction plus question cut short | the line stops | one interrupted line, not split | `:331` |
| Opening, acknowledgement, closing, lead-in cut short | nothing | neither count moves | `:343`, `:356` |
| Candidate leaves mid-question | the call ends | spoken, not interrupted (the closed state decides) | `:368` |
| The voice fails on a question | outage line, agent leaves | nothing counted | `:383` |
| A log from before U8c2 | n/a | adds 0, share prints `n/a` | `test_calls_logged_before_the_question_counts_add_zero_and_the_share_is_not_available` (`test_live_summary.py:175`) |
| Logs from before and after U8c2 | the share line says it covers only the calls that logged the counts | the percent rounds a half up (1 of 8 is 13%) | `test_the_share_rounds_a_half_up_and_says_it_covers_only_the_calls_that_logged_the_counts` (`test_live_summary.py:182`) |
| No live offer | no headphones line | not rendered | `has no headphones line without a live offer` (`InterviewLobby.test.tsx`) |

**Accepted risk, EC6 (the leave versus interrupt race).** `on_disconnect` runs from LiveKit's disconnect or close events, and closing the session also interrupts the playing speech. If the line's `say` returns before `on_disconnect` sets `closed`, a leave in the middle of a question can count as interrupted. The unit test covers the ordered case only. It is a rare over-count by at most one per call; check it when a live run happens.

**Test trap.** `FakeSpeaker.interrupted` is keyed by text, and a repeat speaks the same question text. In the "LiveKit stopped it first" test, clear it after the first line (`test_agent_call.py:304`), or the repeated question would also report interrupted.

## 6. Try it yourself
1. Prediction: a call asks 5 questions, you talk over 2 of them, and you never ask for a repeat. What do `questions_spoken`, `questions_interrupted` and `repeat_restarts` show? (Answer below.)
2. Run `uv run pytest tests/modules/interviews/agent/test_agent_call.py -q -k "question"` and change `question=True` at `interviews_agent_call.py:373` to `False`: which tests fail?
3. Run the live summary on a log: `uv run python -m app.modules.interviews.tooling.reports.interviews_live_summary logs/app.log --since <time>` and read the line under "Turn-taking".

## 7. What surprised me
- No live measurement yet: **pending** (needs a maintainer live run; the headphones check is deferred, since no noise-cancelling headset or quiet room is at hand).
- Results from this build (2026-12-10): backend `uv run pytest` 3188 passed, 10 skipped (after the review fixes; 3186 before); client `npm test` 973 passed; `npm run lint` and `npx tsc --noEmit` clean. `ruff check .` reports 47 errors, all in applied `alembic/` files (they predate U8c2); `ruff check app tests` is clean.
- Design note: a repeat makes the same question count twice in `questions_spoken` (the original and the repeated line), and a lead-in counts nowhere. That is on purpose: the share is over question lines spoken, not over distinct questions.

## 8. Check your understanding
1. Why count after `say` returns, not before?
2. Why does the closed state, not the interrupted flag, decide a leave?
3. A candidate says "repeat that" twice in a row, the second time over "Sure.". What does each count do?
4. Why is the summary's share not comparable with U8a's 60 to 67%?

<details>
<summary>Reference answers (write yours first)</summary>

1. A failed `say` raises and the outage runs; EC7 says a failed line counts nothing. Every successful line returns exactly once, so it is counted once.
2. LiveKit interrupts speech when the session closes, so the flag alone cannot tell a leave from a barge-in.
3. The first repeat stops the question if it still plays (+1 interrupted, +1 repeat restart); "Sure." counts nowhere; the second repeat stops "Sure." (+1 repeat restart, nothing counted for the lead-in), and only the newest line speaks the question (+1 spoken, 0 interrupted unless that is cut too). Test: `test_agent_call.py:316`.
4. U8a counted the spike's per-turn flag, which included speaker echo; this counts question lines the candidate cut short, with headphones required.
5. (Exercise 1) 5 spoken, 2 interrupted, 0 repeat restarts. With a repeat added over a playing question, spoken goes up by 1, interrupted by 1 and repeat restarts by 1.
</details>

## 9. Go deeper / Still open
- Spec: `docs/features/u8c2-barge-in/spec.md`, plan: `plan.md`, task: `task.md`.
- Open: the live headphones check (10 turns, noise-cancelling headset, quiet room), a roadmap carry-over; U8c1's AC8 with a real voice, still open in U8c1.
- EC6 on a real leave, to be checked with the live run.
- Next slice: U8c3 (fallback).

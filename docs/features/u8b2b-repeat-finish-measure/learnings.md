# Learn: repeating a question, ending on the feedback page, and measuring a live call (U8b2b)

Status: built and unit-tested (backend 3094 passed, 1 known flaky docx test failed and passes on its own; client 971 passed). Run live by the maintainer on 2026-12-09, **but only a short run: 2 measured turns plus 1 completed turn, not the 20 the slice asks for.** Every latency number below is from those turns and is marked as a sample, not a result. The ending on the feedback page **was checked live** (the maintainer finished an interview and was sent to its feedback page). Section 9 lists what is pending.

## 1. Why it exists

U8b2a made a live interview run by voice, but four things were missing. "Can you repeat that?" was saved as an answer and the interview moved on. The call did not end on the feedback page. Leaving mid-line threw a `DataStreamError` in the browser, and a join could ask for more than one token. And nobody knew how long a turn takes stage by stage, what a conversation minute costs, or whether the free tier is enough.

## 2. What it is

- **Repeat request.** `is_repeat_request` (`interviews_utils.py:419`; a short utterance matching a phrase list kept as data in `interviews_constants.py`) makes the voice turn yield `RepeatRequested(question_text)`. The agent says a fixed lead-in ("Sure.") and the saved question word for word. No LLM call, nothing saved, the interview stays on the same question.
- **Finish on feedback.** The agent leaves after the closing text, and after the running turn is saved. The client reads the interview when the last agent leaves and opens the feedback page when it is `completed`.
- **Measurement.** One `live_turn_timing` log line per submitted turn and one `live_call_usage` line per call, numbers and flags only. `interviews_live_summary` turns `logs/app.log` into p50 and p90 per stage and usage per conversation minute.
- **Client fixes.** Our own caption stream reader that catches the error thrown on leave, and tests that guard one token per join.
- **Two fixes found in the live run (2026-12-09):** `LIVE_AGENT_INTERRUPTION_MIN_WORDS` (section 7) and `warm_up_resamplers` (section 7).

## 3. When to use it

The repeat check runs on every gathered answer. The summary command is for any live run:

```
uv run python -m app.modules.interviews.tooling.reports.interviews_live_summary logs/app.log --since <UTC ISO time> [--session <id>]
```

## 4. How it works

1. The agent gathers speech until `answer_silence_seconds` (default 2.0 s) of quiet, then submits one answer (`InterviewCall._after_silence` in `interviews_agent_call.py`).
2. The voice turn checks the text first. A repeat request returns `RepeatRequested` before any LLM call (`interviews_live_turn_service.py`). Otherwise it decides, writes and saves, and returns the stage times (`TurnStages`: prepare, decide, write, save).
3. `InterviewCall._after_turn` speaks what the turn ended with. For a repeat it starts a new question line, so the early-speech window and answer gathering restart from it.
4. `_log_timing` writes the record. `call_usage_fields` writes the call's usage from `session.usage` when the job shuts down.
5. In the client, the reducer `reduceLiveCall` gets `onAgentLeft(agentsRemaining)` and asks `use-live-call` to read the interview (`useReadInterviewStatus`, always fresh). `ActiveInterview` pushes the feedback route when it is completed.

## 5. What can go wrong

| Risk | Covered by |
|---|---|
| A long answer that contains "repeat" is taken for a repeat request | table-driven tests of `is_repeat_request` (word limit and phrase list) |
| The agent leaves before the closing turn is saved, so the client reads `in-progress` | call-rule tests: leave after the closing, leave after the save on an outage |
| Two tokens for one join under React Strict Mode | three `StrictMode` guards in `use-live-call.test.tsx` |
| A leave mid-line throws `DataStreamError` | `readCaptionStream` tests (errors swallowed) |
| Noise or the speakers' echo pauses the interviewer | `turn_handling_for` test (`min_words`), see section 7 |

## 6. Try it yourself

1. Prediction: a repeat request saves nothing. Say "can you repeat that?" once, then open the interview: the answer count did not change.
2. Prediction: finishing the last question lands on the feedback page. Not done live yet (section 9).

## 7. What surprised me

**Measured 2026-12-09, 6 calls, 7.4 conversation minutes, 6 turns logged, 2 measured** (4 left out: 2 interrupted, 2 repeats). Milliseconds, p50 / p90, **n = 2, so these are two samples and not percentiles**:

| Stage | p50 / p90 |
|---|---|
| Speech end to STT final | 510 / 516 |
| STT final to submitted (the gathering silence) | 2018 / 2956 |
| Submitted to acknowledgement audio | 193 / 272 (TTS first byte 177 / 270) |
| Prepare | 12 / 34 |
| Decide | 885 / 1356 |
| Write | 717 / 1059 |
| Save | 73 / 248 |
| Submitted to question audio | 2068 / 2773 (TTS first byte 180 / 269) |
| Speech end to acknowledgement audio | 2727 / 3739 |
| Speech end to question audio | 4602 / 6239 |

- **Against the 1.5 s target (acknowledgement p50):** missed in this sample, at 2727 ms. The cause is in the numbers: the gathering silence is 2018 ms, which is `answer_silence_seconds=2.0` doing its job (a pause is not the end of an answer). After the silence the acknowledgement reaches the ear in 193 ms. Cutting the wait below 1.5 s means cutting that setting, which risks cutting answers mid-sentence, so it moves to U8c (the slice's own rule when the target is missed).
- **Against U8a Run B** (end to end p50 3410 / p90 5301, speech end to first question audio, 20 turns): this slice's speech end to question audio is 4602 / 6239 over 2 turns. It is higher, and the 2.0 s silence is not in Run B's number the same way, so the comparison is only rough until there are 20 turns.
- **Repeat turns** (left out of the summary by design): speech end to STT final took 4531 ms and 1569 ms, against 510 ms for answers. The first came with LiveKit's `cloud turn detector failed (eot prediction timed out); falling back to local mini model` warning (12:36:55). The second repeat request was said while the first repeat was still being spoken, and its question audio started 9686 ms after submit. Not diagnosed: two samples.
- **Echo, not noise (2026-12-09).** The first dev join showed "resumed false interrupted speech" and STT text "Speak in." / "Speaking." right after "Hello, let's begin." That is the greeting coming back through the speakers. The early-speech guard dropped it (no `live_turn_timing` line for it), but it cut the question to one word ("Can"). `LIVE_AGENT_INTERRUPTION_MIN_WORDS=1` (default) stops noise; echo of two words still interrupts. Headphones fix it. `4` is the fallback for speakers.
- **First join after a worker restart crashed on Windows** (`fft4g_cache.h`, `LSX_FFT_BR == NULL`, in LiveKit's native library). Cause is a guess: several resamplers are created at the same moment. `warm_up_resamplers` runs each conversion once at worker start. After it, the maintainer's runs of 2026-12-09 did not crash, but the first run after the change was not a clean test (one start only). Treat it as **unverified** until a few restarts pass.
- **One token per join:** the logs show one `live_token_issued` per join, including rejoins after the crash. The Dec 8 double token was not reproduced. In the finishing run two tokens (04:49:11 and 04:49:37 UTC) were two joins: the first came while the worker was stopped, so its dispatch waited and started a job as soon as the worker registered; the second job (from the second join) saw the first interviewer, waited the 20 s `predecessor_wait_seconds` and left with `live_agent_left other_interviewer`. That is the one-interviewer-per-room rule working, not a spare agent from one join.
- **Finish on feedback (AC5), checked live 2026-12-09:** the answer "Next question." made the decision `complete`. The agent said the saved closing line ("Thanks, that wraps up the interview. I appreciate your time.") and the job ended about 4 s later ("interview call ended"). The maintainer reports the page opened the feedback. The record has `completed: true`, speech end to acknowledgement audio 2694 ms and to the closing audio 3776 ms, and no write stage (the closing text is fixed, so `write_ms` is empty). One sample; the summary leaves completed turns out of its percentiles.

**Cost per conversation minute** (usage from the 6 calls, prices read 2026-12-09):

| Part | Usage per minute | Price read | Cost per minute |
|---|---|---|---|
| STT, Deepgram Nova-3 streaming | 53.6 s of audio | $0.0048 per minute, pay as you go (deepgram.com/pricing, found by web search; the page itself did not load) | about $0.0043 |
| TTS, Deepgram `aura-asteria-en` (Aura, not Aura-2) | 281.6 characters, 14.5 s of audio | $0.015 per 1,000 characters (same source) | about $0.0042 |
| LLM, Gemini flash-lite | not in the summary (see below) | not read | not computed |
| **Voice total (STT + TTS)** | | | **about $0.0085 per minute, about $0.51 per hour** |

The summary shows "LLM 0 tokens" because the session's LLM object is an unused stub; the real calls are the `llm_call` lines. Two logged turns used 1009 and 1116 prompt tokens for the decision (40 to 51 completion tokens) and 1185 and 1873 prompt tokens for the question (24 and 43 completion tokens). The summary does not add these yet.

**LiveKit Cloud free tier** (livekit.com/pricing, read 2026-12-09 with a page fetch, not `lk docs`, which the shell blocks): the Build (free) plan lists **1,000 agent session minutes included and 5 concurrent agent sessions**. The page text came back flattened, so Build's participant minutes and any overage price were not readable: **pending**. 7.4 conversation minutes used so far is 0.74% of the 1,000. Whether LiveKit counts an agent session minute as the call's wall time is **unverified**.

## 8. Check your understanding

1. Why does the repeat check run before `stream_answer`, and what would go wrong after it?
2. Why is the summary's acknowledgement p50 above 1.5 s although the acknowledgement audio plays 193 ms after submit?
3. Why are interrupted and repeat turns left out of the summary's percentiles?

<details>
<summary>Answers</summary>

1. After it the repeat is an answer: it would be saved, the write step rejects a repeated question (`InvalidReplyError("repeat")`) and the interview would move on or fail.
2. The p50 starts at the end of the candidate's speech, and 2.0 s of that is the gathering silence the agent waits for before it submits.
3. An interrupted turn's audio times describe the interruption, and a repeat has no decide, write or save stage, so both would pull the percentiles away from a normal answer turn.

</details>

## 9. Go deeper / Still open

- **Pending (needs the maintainer's run):** at least 20 uninterrupted measured turns for real p50 and p90; a leave mid-line with the browser console open (no `DataStreamError`); one more clean restart for the resampler warm-up.
- **Pending (needs a docs lookup):** LiveKit Build participant minutes and overage; how an agent session minute is counted.
- The LLM tokens per turn are not added to the summary or priced.
- Two repeat requests in a row overlap each other's speech (section 7). Not diagnosed.
- Latency tuning (the 2.0 s silence, the end-of-turn model) moves to U8c.

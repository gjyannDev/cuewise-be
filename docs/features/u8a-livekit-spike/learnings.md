# Learn: a live voice turn outside a request (U8a LiveKit spike)

**Concepts:** voice pipeline latency (STT, LLM, TTS), end of turn, hold-back, running a service call without FastAPI. **Status:** built and measured 2026-12-06 (Run A 23 measured turns, Run B 20); the U8b voice-turn design is decided (section 9); the reason for the many interrupted turns and what the ~870 ms outside our code is made of are still open.

## 1. Why it exists
U8b wants a live voice interview, and nobody knew whether Cuewise's interviewer turn (decide, then write, then checks, saved once at the end) can answer within about 1.5 s over LiveKit and Deepgram, or how a LiveKit agent can run that turn with no HTTP request. This spike answers both with numbers before U8b is designed. Target: p50 end to end (candidate stops talking to first interviewer audio) at or under 1.5 s.

## 2. What it is
A throwaway LiveKit agent in `spikes/u8a/` (deleted when U8b lands). It joins a LiveKit Cloud room, transcribes with Deepgram, answers with our own LLM chain, and speaks with Deepgram Aura. It runs in two modes:

```
candidate speaks -> Deepgram STT -> end of turn -> [LLM step] -> Aura TTS -> candidate hears
Run A: [LLM step] = one plain streamed call on our provider chain (the floor)
Run B: [LLM step] = the real AnswerService.stream_answer turn (decide + write + checks + save)
```

Every turn appends one numbers-only JSON line (stage times in ms and a few flags) to `spikes/u8a/runs/<run>.jsonl`; a summary command turns the lines into p50 and p90.

## 3. When to use it
| Do this | When | Why / limit |
|---|---|---|
| Speak only after `TurnSaved` (hold-back) | the saved text must be exactly what was heard | never speaks a draft that is later reset or not saved; costs the whole decide and write time before any audio |
| Run A as the floor | judging how much of the delay is our turn, not the voice stack | same chain as Run B, so the A to B gap is decide, checks and save only |
| Keep the spike outside `app/` | learning the LiveKit API | no layer rules, no tests; only place outside `app/ai` that imports LiveKit |

**I'd revisit this when** the write step can send its checked first sentence early (today the first `Delta` arrives within about 60 ms of the full write), or decide leaves the critical path: either shrinks the wait that U8b's instant acknowledgement has to cover, and full hold-back for the question could then be re-measured against the 1.5 s target.

## 4. How it works
| Option | Verdict |
|---|---|
| LiveKit `AgentSession` with Deepgram plugins and one overridden LLM step | chosen: least code, and the LLM step is the seam U8b also uses |
| Raw LiveKit rtc and Deepgram websockets by hand | cut: much more code, not what U8b ships |
| LiveKit's own Google LLM plugin for Run A | cut: would not match the production chain |

One turn, walked through the code:
1. LiveKit transcribes, decides the user's turn ended, and calls the agent's `llm_node` (`spikes/u8a/u8a_agent.py:112`). Empty or whitespace transcripts return at once and record nothing.
2. The agent opens a record, stamps STT final to turn start, and asks the turn source for the reply text (`FloorTurns` for Run A, `RealTurns` for Run B in `spikes/u8a/u8a_turn.py`).
3. Run B (`reply`, `u8a_turn.py:111`): `_prepare` (`:79`) runs in a worker thread because the repository is synchronous SQLAlchemy. It opens its own `SessionLocal()`, loads the test user, picks their newest in-progress interview, builds `AnswerService` by hand (what `get_answer_service` does through `Depends`), and calls `prepare_answer` (`app/modules/interviews/services/interviews_answer_service.py:177`).
4. `stream_answer` (`:332`) yields `PhaseChanged`, `Delta`, `Reset` and exactly one `TurnSaved` or `TurnFailed`. The agent only stamps times while events arrive; nothing reaches TTS yet.
5. On `TurnSaved` the agent speaks reaction plus next question in one piece (`_spoken`, `u8a_turn.py:66`), or a closing line when the answer completed the interview.
6. When LiveKit adds the assistant message (`on_item_added`, `u8a_agent.py:99`) it carries `e2e_latency` and `tts_node_ttfb`; the record is completed and written.

Decisions worth remembering: preemptive generation is turned off (`u8a_agent.py:156`) because a speculative call would run, and in Run B save, a turn from an unfinished transcript. The agent runs in threads, not processes (`:145`), so one process builds the chat model once. The session needs an LLM object even though `llm_node` is overridden, hence the small `_UnusedLLM` stub (`:79`).

## 5. What can go wrong
| Failure | What the user hears | What the code does | Proof |
|---|---|---|---|
| Turn fails (`TurnFailed`, vendor error, lookup error) | "Sorry, could you say that again?" | record marked failed with stage and code, no text | offline check with a fake service (not a repo test: the spike has no tests by decision) |
| No in-progress interview | "There is no interview in progress. Please start a new one..." | code `NO_INTERVIEW` | seen live: the interview completed and every later turn failed at `prepare` |
| Empty transcript | nothing | no turn, no record | offline check with a fake turn source |
| Candidate talks over the agent | the agent stops | record flagged `interrupted`, left out of the summary | seen live |
| Missing key | the agent will not start | message names the variable, never its value | checked by starting with empty and partial env |

## 6. Try it yourself
1. Prediction: with Run A, p50 end to end will land near 1.5 s. Run `uv run --group spike python -m spikes.u8a.u8a_agent connect --mode a --run a-try --room u8a-test`, join with `uv run --group spike python -m spikes.u8a.u8a_token u8a-test` at meet.livekit.io (Custom), say four answers with headphones, then `uv run python -m spikes.u8a.u8a_summary spikes/u8a/runs/a-try.jsonl` and compare.
2. Prediction: Run B adds about the decide time plus the full-write time on top of Run A. Start a job-description-only interview for the test user, run the same with `--mode b --run b-try`, and compare the two summaries stage by stage.

## 7. What surprised me
Measured 2026-12-06 with `uv run python -m spikes.u8a.u8a_summary spikes/u8a/runs/a-1.jsonl spikes/u8a/runs/b-1.jsonl` and a per-turn check of the same files (the app's production provider chain, local Postgres, LiveKit Cloud, Deepgram nova-3 and Aura). A "measured" turn is saved and not interrupted. Milliseconds, p50 / p90.

| Stage | Run A: floor (23 measured of 58 records) | Run B: real turn (20 measured of 66 records) |
|---|---|---|
| STT final to turn start | 49 / 273 | 10 / 80 |
| LLM first token | 622 / 821 | n/a |
| Decide | n/a | 994 / 2280 (17 turns that wrote) |
| First `Delta` after writing starts | n/a | 824 / 1043 |
| Full write | n/a | 886 / 2123 |
| Save | n/a | 65 / 74 |
| Reply start to `TurnSaved` | n/a | 1767 / 3701 |
| TTS first byte | 239 / 301 | 299 / 318 |
| **End to end** (21 and 16 turns have one) | **1711 / 2543** | **3410 / 5301** |

Both runs are above the 1.5 s target. Failed turns: 1 in Run A (`LLMServerError`), 2 in Run B (both `NO_INTERVIEW`, after an interview ended). Run B had 2 resets in 20 measured turns. AC4 held: 0 of 16 measured Run B turns with an end-to-end time had it below reply-start-to-`TurnSaved`.

- **Even the floor misses the target.** Per turn, Run A's end to end minus (STT + LLM first token + TTS first byte) has p50 872 ms and p90 1308 ms: that is the time outside our code and the TTS (the wait after the candidate stops talking, LiveKit's end-of-turn handling, audio start). I did not verify what it is made of. With the LLM's own first token at 622 ms and TTS at about 240 ms, a single plain LLM call already lands at about 1.7 s.
- **Hold-back puts first audio at about 3.4 s.** Decide (994 ms) plus full write (886 ms) plus save (65 ms) is about 1.9 s before `TurnSaved`, and the audio follows; Run B is about 1.7 s slower than the floor at p50.
- **There is no hidden preparation cost.** Reply start to `TurnSaved` minus (decide + write + save) has p50 16 ms and p90 81 ms on the 17 turns that wrote. The 1.2 s gap seen in the 5-turn smoke was noise.
- **First `Delta` is not early.** Its p50 (824 ms after writing starts) is within about 60 ms of the full write (886 ms): the checked draft arrives in a burst, so speaking from the first `Delta` would save almost nothing today.
- **Three measured Run B turns have no writing phase** (0.6 to 0.8 s reply to `TurnSaved`, save 10 to 14 ms). They are probably the turns that completed an interview; not verified.
- **"The agent can't hear me" was a wrong guess.** In a smoke run, Deepgram transcribed correctly; Run B was answering every turn with the generic failure line because the test interview had completed. The fix was a distinct spoken line (`NO_INTERVIEW`).
- **Most turns were flagged interrupted** (35 of 58 in Run A, 44 of 66 in Run B), so the table describes only the uninterrupted turns and may lean toward the easy ones. Likely echo from speakers or one answer split into several turns by end-of-turn detection; the cause was **not established** (I do not know whether headphones were used).
- **A 5-turn sample misled once**: the first 5 measured Run B turns showed reply start to `TurnSaved` at p50 3209 ms and an apparent 1.2 s of unaccounted time; at 20 turns it is 1767 ms and 16 ms. Five turns is too few for tails.
- **LiveKit's per-turn numbers moved.** In 1.9.1 the per-turn latency lives on the assistant message's `metrics` (`e2e_latency`, `tts_node_ttfb`), and `MetricsCollectedEvent` is deprecated. Preemptive generation is on by default.
- **The Agent Console refused ("permission denied" on the project)**; a fixed room plus a join token at meet.livekit.io worked.

## 8. Check your understanding
1. Why is nothing spoken before `TurnSaved`, and what does that cost?
2. When would you rather start speaking at the first `Delta` instead?
3. How does a turn get a database session without FastAPI, and why is `prepare_answer` run in a worker thread?
4. What if end to end p50 is above 1.5 s in Run B but within it in Run A?

<details>
<summary>Reference answers (write yours first)</summary>

1. The stream may still `Reset` a draft or fail before saving; speaking only the saved text means the candidate never hears something that is not in the interview. The cost is the whole decide plus write time before any audio.
2. Only if the numbers say the hold-back is what pushes p50 over the target and a safe early rule exists (for example checking the first sentence), since it must never speak text that is later retracted.
3. The agent opens its own `SessionLocal()` per turn and builds the service by hand; the repository is synchronous, so blocking calls run in a worker thread to keep the agent's event loop free for audio.
4. Then decide, write and save are the problem, not the voice stack. That is what happened: Run A p50 end to end was 1711 ms and Run B 3410 ms, and the extra ~1.7 s is decide (994 ms) plus write (886 ms) plus save, held back until `TurnSaved`. The design answer is in section 9.
</details>

## 9. Go deeper / Still open
- Spec: `docs/features/u8a-livekit-spike/spec.md`; plan: `docs/features/u8a-livekit-spike/plan.md`; progress: `task.md`.
- Roadmap: `docs/ai-engineering-upgrade-path.md`, "U8: LiveKit real-time interview (Deepgram)".
- **Decided for U8b (2026-12-06, with the maintainer): an instant acknowledgement, then the question held back until `TurnSaved`.** Why, from the numbers: the 1.5 s p50 target cannot be met by any design that waits for an LLM-written reply before the first sound. Even the floor (one plain LLM call, no decide, no checks, no save) is 1711 ms p50, made of about 870 ms outside our code, 622 ms LLM first token and about 240 ms TTS. With full hold-back, Run B is 3410 ms p50 and 5301 ms p90. The cheapest way to start audio inside the target is a short ready-made acknowledgement that needs no LLM (first audio around the fixed ~870 ms plus TTS, about 1.1 s, an estimate not yet measured), then the question once it is saved (about 1.8 s after the turn starts). The hold-back rule stays: nothing the model wrote is spoken before `TurnSaved`, so a retracted draft is never heard. Rejected for now: keeping full hold-back (3.4 s p50) and reworking the turn so write does not wait for decide (saves at most ~1 s, still above the target, and changes the turn and its evals).
- **What U8b must still settle:** which acknowledgements may be chosen before decide runs (today the reaction is picked after the action is known, and depends on it), what the candidate hears in the gap before the question, and whether to measure the new first-audio time the same way. Also the Deepgram `mip_opt_out` choice for real users.
- **Still open:**
  - why 60 to 67% of turns were flagged interrupted (echo from speakers or split utterances; not established);
  - what the ~870 ms outside our stages is made of (end-of-turn wait, audio start; not verified);
  - the three Run B turns with no writing phase (probably interview-completing turns; not verified);
  - LiveKit Cloud free-tier limits were not hit in these runs (about 124 records over both runs) and were not otherwise checked;
  - EC8 (what LiveKit does when Deepgram drops mid-turn) was not tested.
- Unlocks: U8b (production voice turn, token route, agent entry point in `app/`).

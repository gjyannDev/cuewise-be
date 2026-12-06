# Implementation Plan: U8a — LiveKit spike

## Overview
A throwaway LiveKit agent in `spikes/u8a/` measures end-to-end voice latency, decide cost and full-write (hold-back)
time over 20+ turns in two runs (plain floor vs real `stream_answer`), so U8b's voice-turn design is chosen from
numbers (spec: `docs/features/u8a-livekit-spike/spec.md`).

## Architecture & Design
One agent process (LiveKit Agents worker) joins a LiveKit Cloud room with Deepgram STT and Aura TTS plugins and
overrides only the agent's LLM step. Run A streams one plain call from the app's own chain (`build_chat_model`).
Run B builds `AnswerService` per turn outside FastAPI (own `SessionLocal()` session, `build_chat_model` /
`build_tracer` like the eval tooling), calls `prepare_answer` in a worker thread, iterates `stream_answer`, timestamps
each event and hands text to TTS only at `TurnSaved`. A per-turn recorder writes numbers-only JSON lines; a summary
command turns them into p50/p90. Nothing in `app/` or `tests/` changes.

## Approaches Considered

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. LiveKit `AgentSession` with Deepgram plugins, custom LLM step calling our chain / `stream_answer` | Smallest code; LiveKit handles VAD, end of turn, audio; LLM step is the one seam U8b will also use | **Yes**: spec FR1–FR4; reuses the production chain (no extra LLM plugin, user decision) |
| B. Raw LiveKit rtc + Deepgram websockets by hand | Full control of timing; much more code, and not what U8b will ship | No: over-built for a spike (ponytail) |
| C. LiveKit's Google LLM plugin for Run A | One more dependency; may not match the production chain | No: user chose our chain |

Settled by the spec and this plan's grilling: LiveKit Cloud; code in `spikes/u8a/`; dependency in an opt-in uv group
`spike`; Run B finds the test user's newest in-progress interview each turn; no tests for the spike.

## Spec Requirements -> Implementation
- FR1 (minimal agent), AC1 -> Steps 1, 3
- FR2 (two modes) -> Steps 3, 4
- FR3 (turn outside a request), AC3 -> Step 4
- FR4 (hold-back), AC4 -> Step 4
- FR5 (per-turn timings), AC2, AC8 -> Steps 2, 3, 4
- FR6 (summary), AC5 -> Step 5
- NFR1/NFR2 (target, 20+ turns), AC6 -> Step 6
- NFR3 (privacy), AC8 -> Steps 2, 6
- NFR4 (isolation), AC7 -> Steps 1, 6 (gate commands every step)
- NFR5 (secrets), EC6 -> Step 2

## Implementation Steps
Checkpoint interval: every 3 steps (Step 3 and Step 6 need the maintainer's live runs anyway).

1. **Dependency group and spike skeleton.** Add `livekit-agents[deepgram]` (pin to the 1.9 line) to a new
   `[dependency-groups] spike` in `pyproject.toml` and refresh `uv.lock`; create `spikes/__init__.py`,
   `spikes/u8a/__init__.py`, `spikes/u8a/README.md` (what the spike is, the LiveKit Cloud setup, the run commands),
   `spikes/u8a/.env.example` (`LIVEKIT_URL`, `LIVEKIT_API_KEY`, `LIVEKIT_API_SECRET`, `DEEPGRAM_API_KEY`,
   `U8A_TEST_USER_EMAIL`; the root `.gitignore`'s `.env` already covers `spikes/u8a/.env`) and `spikes/u8a/.gitignore`
   (`runs/`). — Files: `pyproject.toml`, `uv.lock`, `spikes/__init__.py`, `spikes/u8a/__init__.py`,
   `spikes/u8a/README.md`, `spikes/u8a/.env.example`, `spikes/u8a/.gitignore` — Verify: `uv sync --group spike`
   succeeds and `uv run --group spike python -m livekit.agents --help` (or the agents CLI) starts; then `uv sync`
   (default groups) and the gate commands give the baseline result — Test: skip (dependency and config only)

2. **Spike settings and timing recorder.** `spikes/u8a/u8a_config.py`: a pydantic-settings class reading only
   `spikes/u8a/.env`, keys as `SecretStr`; a missing variable stops the agent at start with a message naming it, never
   its value (EC6). `spikes/u8a/u8a_timings.py`: one record per turn with only numbers and flags (mode, outcome,
   error code, resets, interrupted, the FR5 stage times in ms), appended as a JSON line to
   `spikes/u8a/runs/<run-name>.jsonl`; no field can hold text (AC8). — Files: `spikes/u8a/u8a_config.py`,
   `spikes/u8a/u8a_timings.py` — Verify: start the agent (Step 3's command) with an empty `spikes/u8a/.env` and see
   the named-variable error; gate commands — Test: skip (throwaway; spec: no tests for the spike)

3. **Run A: the agent with the floor pipeline.** `spikes/u8a/u8a_agent.py`: the worker entry point (LiveKit Agents
   CLI, `dev` mode) with a `--mode a|b` switch and `--run <name>`; an `AgentSession` with Deepgram streaming STT, Aura
   TTS and LiveKit's default VAD / end-of-turn; the agent's LLM step in mode A streams one call on
   `build_chat_model(ai_settings)` through the app's streaming helper in `app/ai/llm/` with the fixed prompt in
   `spikes/u8a/u8a_floor_prompt.txt`. Timings: end of candidate speech (user-state change / end-of-utterance metric)
   → first agent audio (agent-state "speaking" / TTS first-byte metric), STT final → LLM step start, LLM first token,
   TTS first byte. Interrupted turns get the flag (EC3); empty or whitespace-only transcripts start no turn (EC5).
   — Files: `spikes/u8a/u8a_agent.py`, `spikes/u8a/u8a_floor_prompt.txt` — Verify: the maintainer runs
   `uv run --group spike python -m spikes.u8a.u8a_agent dev --mode a --run a-smoke`, joins from LiveKit's hosted test
   page, speaks 3 turns and hears answers; `spikes/u8a/runs/a-smoke.jsonl` has 3 numeric records; gate commands —
   Test: after (depends on LiveKit and Deepgram behaviour)

4. **Run B: the real turn outside a request.** `spikes/u8a/u8a_turn.py`: built once per agent: the chat model and
   tracer (`build_chat_model`, `build_tracer` as the eval tooling does). Per turn: open a `SessionLocal()` session;
   in a worker thread, load the test user (`U8A_TEST_USER_EMAIL`) through the auth/users service, find the newest
   in-progress interview through `InterviewsService.list_interviews`, build `AnswerService` over
   `InterviewsRepository` (profiles `None`: JD-only interviews; the repo-only context manager) and call
   `prepare_answer(user, session_id, AnswerIn(question_id, transcript))`; then iterate
   `stream_answer(ctx, started_at=...)`, stamping `received`, `writing` (end of decide), first `Delta`, last `Delta`,
   each `Reset`, and `TurnSaved`/`TurnFailed`; close the session at the end. Speech: nothing before `TurnSaved` (AC4);
   then the reaction text plus the next question, or a fixed closing line when the interview completed (EC4).
   `TurnFailed`, or a 404/409 from `prepare_answer` (EC7), or a vendor error (EC8) → the fixed line "Sorry, could you
   say that again?", the turn recorded as failed with its code (EC1). Resets are counted on the turn (EC2). Wire mode
   B in `u8a_agent.py` to it. — Files: `spikes/u8a/u8a_turn.py`, `spikes/u8a/u8a_agent.py` — Verify: the maintainer
   starts a JD-only interview for the test user (Swagger or the app), runs
   `uv run --group spike python -m spikes.u8a.u8a_agent dev --mode b --run b-smoke`, answers 2 questions; both turns
   appear in the DB as normal interview turns and `b-smoke.jsonl` has 2 records whose end-to-end time ≥ turn start →
   `TurnSaved`; gate commands — Test: after (live DB, LLM and LiveKit)

5. **Summary command.** `spikes/u8a/u8a_summary.py`: reads one or more `runs/*.jsonl`, prints per run: count of
   measured turns (saved, not interrupted), failed and interrupted counts, p50 and p90 per stage
   (`statistics.quantiles`), and the end-to-end p50 against 1.5 s. Checked once by hand on
   `spikes/u8a/u8a_sample_timings.jsonl` (5 records with known values). — Files: `spikes/u8a/u8a_summary.py`,
   `spikes/u8a/u8a_sample_timings.jsonl` — Verify:
   `uv run python -m spikes.u8a.u8a_summary spikes/u8a/u8a_sample_timings.jsonl` prints the hand-computed values;
   gate commands — Test: skip (user decision: sample check instead of tests)

6. **Live runs and learnings.** The maintainer runs mode A and mode B until each has 20+ measured turns
   (`--run a-1`, `--run b-1`, new interviews as they complete), then the summary. Claude writes
   `docs/features/u8a-livekit-spike/learnings.md`: the per-stage p50/p90 for both runs, decide cost and full-write time,
   the gap A→B, how `AnswerService`/`TurnContext` were built outside a request (session per turn, worker threads), the
   U8b voice-turn design decided with the maintainer (skip decide / parallel / sequence, and the hold-back rule) with
   the numbers behind it, and any LiveKit/Deepgram behaviour verified (free-tier limits, EC8). Then AC7/AC8 checks.
   — Files: `docs/features/u8a-livekit-spike/learnings.md` — Verify: `git status --short app/ tests/` is empty; no
   `.env` key added to the app's `.env.example`; the `runs/*.jsonl` keys are only the recorder's numeric fields;
   gate commands give the baseline result; `graphify update .` — Test: skip (measurement and docs)

## Affected Files & Patterns
- `pyproject.toml`, `uv.lock` — opt-in `spike` group only; default sync and the app unchanged.
- `spikes/u8a/*` — new, throwaway; deleted when U8b lands.
- `docs/features/u8a-livekit-spike/learnings.md` — new.
- Patterns reused: chat model and tracer built like `tooling/evals/interviews_evals.py:891`; `SessionLocal()` outside
  a request like `tooling/ingest/interviews_knowledge_ingest.py:74`; `AnswerService` arguments as in
  `dependencies/interviews_answer_dependencies.py:27`; event handling as in `AnswerController.stream_answer`.
- Risks: LiveKit Agents' event and metrics names in 1.9 may differ from what this plan assumes (verify in Step 3);
  the spike uses repo prompts (the app's lifespan may serve Langfuse prompts; prompt text barely changes latency);
  `build_tracer`'s environment label for the spike must be one it accepts (verify; fall back to `eval`).

## Testing Strategy
- Framework & command: `uv run pytest` (pytest; `testpaths = ["tests"]`, so `spikes/` is never collected).
- Gate commands: `uv run pytest` (baseline: 2927 passed, 10 skipped) and `uv run --with ruff ruff check .`;
  `tests/test_layers.py` runs inside pytest.
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 3 | after | maintainer's live call on the hosted test page |
| AC2 | 3, 6 | after | 20+ measured Run A turns |
| AC3 | 4, 6 | after | turns visible in the DB |
| AC4 | 4 | after | end-to-end ≥ turn start → TurnSaved on every record |
| AC5 | 5 | skip | sample file checked by hand |
| AC6 | 6 | skip | learnings written with the maintainer |
| AC7 | 1–6 | skip | gate commands + `git status app/ tests/` |
| AC8 | 2, 6 | skip | recorder has no text fields; keys checked |
| EC1 | 4 | after | fixed line, failed record |
| EC2 | 4 | after | reset count on the record |
| EC3 | 3 | after | interrupted flag, excluded by summary |
| EC4 | 4 | after | closing line; newest in-progress interview picked next turn |
| EC5 | 3 | after | no record for empty transcripts |
| EC6 | 2 | skip | checked by starting with an empty env file |
| EC7 | 4 | after | error code on the failed record |
| EC8 | 4, 6 | after | verify LiveKit's behaviour on a vendor error |

- Must verify, not assume: LiveKit Agents 1.9 event/metric names and how the custom LLM step hands text to TTS;
  LiveKit Cloud free-tier limits for 2 × 20+ turns; what LiveKit does when Deepgram drops mid-turn; that
  `livekit-agents` installs cleanly on Python 3.14 with the current lock.
- Open questions: none (every EC has an expected outcome).
- Known baseline failures: none (2927 passed, 10 skipped).

## Blockers & Resolutions
- LiveKit Cloud project and keys -> the maintainer creates them before Step 3 (README lists the steps).
- The app's `.env` rejects unknown keys -> the spike reads its own `spikes/u8a/.env`.
- Blocking DB calls inside the agent's event loop -> `prepare_answer` and user/session lookups in worker threads;
  `finish_answer` already runs in one inside `stream_answer`.

## Trade-offs & Rationale
- Speak only at `TurnSaved` -> the strictest hold-back; it can never speak a draft that is later reset or not saved.
  First-`Delta` time is still recorded to show what an earlier start would save.
- Session per turn -> mirrors one request per turn; no long-lived session across slow LLM calls.
- Run A on our chain, not a LiveKit LLM plugin -> same model as Run B, so the A→B gap is decide + checks + save only.
- uv group `spike` -> reproducible, and invisible to the app and to `uv sync`.

## Project Rules Applied
- `CLAUDE.md` Settings live with their owner -> no field in `core/config.py` or `ai_config.py`; spike settings local.
- `CLAUDE.md` LangChain/vendor SDKs only in `app/ai` and feature `ai/` -> the spike is the one exception, outside `app/`,
  until U8b (decided in the upgrade path on 2026-12-06).
- `CLAUDE.md` Don't add dependencies without saying why -> group `spike`, justified in the spec.
- `CLAUDE.md` Privacy -> numbers-only records; no transcript in logs or files.
- `CLAUDE.md` Compare AI changes against the baseline -> n.a.: no prompt, model or retrieval change.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx | `AnswerService`, `TurnContext`, `prepare_answer`, `stream_answer`, `stream_turn`, `Reset` sources, eval tooling's chat model/tracer pattern, pyproject groups |
| graphify | answer/voice/speech neighbourhood (from `/feature`) |
| grilling | session lookup, dependency home, Run A's LLM path, no spike tests |
| ponytail | raw rtc/websocket approach and an extra LLM plugin cut |

## Ready to Implement
- All spec requirements mapped to steps; every AC/EC mapped (no uncovered IDs)
- Every step has a Test tag, exact files and a verification command; gate commands listed
- Approaches considered; checkpoint every 3 steps
- Blockers resolved, trade-offs documented; no deviations from spec

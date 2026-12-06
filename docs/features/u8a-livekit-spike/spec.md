# Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)

## Problem
The maintainer wants a live voice interview (U8b), but nobody knows if Cuewise's current interviewer turn
(decide → write → checks, saved once at the end) can answer within about 1.5 s over LiveKit + Deepgram, or how a
LiveKit agent can run that turn without an HTTP request (no `Depends` wiring, no per-request DB session). Designing
U8b without those numbers would be guessing.

## Goal
A throwaway agent in `spikes/u8a/` produces measured numbers over at least 20 turns: end-to-end latency (candidate
stops talking → first interviewer audio), what the decide call costs, and the full-write (hold-back) time. It runs
real `stream_answer` turns from outside a request. From those numbers the U8b voice-turn design is chosen and
written down. Target: p50 ≤ 1.5 s end to end.

## Project Conventions
- Rules consulted: `CLAUDE.md` (repo), `docs/ai-engineering-upgrade-path.md` (U8 / U8a sections, decided 2026-12-06).
- Constraints they impose:
  - **No product code**: nothing in `app/` changes. The spike lives in `spikes/u8a/`, outside `app/`, is not covered
    by tests or `tests/test_layers.py`, is kept as a reference for U8b and deleted when U8b lands. It is the only
    place outside `app/ai` allowed to import LiveKit or LangChain, and only until then.
  - **Settings**: no field added to `core/config.py`, `ai_config.py` or any feature config. The app's lifespan stops
    startup on an unknown key in `.env`, so the spike's LiveKit/Deepgram keys must not go into the app's `.env`.
  - **New dependency** `livekit-agents[deepgram]` (1.9.1; supports Python 3.10–3.15, so 3.14 is fine) must be
    justified (what it brings, its weight) and must not become a runtime dependency of the app.
  - **Privacy**: no raw transcripts, answers or interviewer text in logs or in `learnings.md`; numbers only.
  - **Evals**: the spike changes no prompt, model or retrieval, so no eval comparison against
    `docs/evals/baselines.md` is needed.
  - The maintainer runs the live trials; Claude provides the agent, the commands and reads the results.

### What the code already shows (graphify + reads)
- `AnswerService.prepare_answer(user, session_id, AnswerIn) -> TurnContext`
  (`app/modules/interviews/services/interviews_answer_service.py:177`) does every check and read before the LLM
  calls. It needs a `User` row and an `InterviewsRepository` over a synchronous SQLAlchemy `Session`.
- `AnswerService` is built in `interviews_answer_dependencies.py:27` from `get_db`, the chat model, clock, context
  manager, tracer and profile service, all through `Depends`. `SessionLocal()` (`app/db/session.py:9`) already works
  outside a request (eval and ingest tooling use it).
- `stream_answer(ctx, started_at=...)` (`:332`) yields `PhaseChanged`, `ReactionChosen`, `Delta`, `Reset`, then exactly
  one `TurnSaved` / `TurnFailed`; it saves once (`finish_answer`, run in a worker thread) and logs a stream summary
  (first event, first token, total, resets).
- `Interviewer.stream_turn` (`app/modules/interviews/ai/turn/interviews_turn.py:101`) runs **decide strictly before
  write** (decide is blocking, in a worker thread), so decide's whole cost lands before the first audio.
- `Reset` fires only after the whole draft is parsed and checked, or on a model error mid-stream
  (`ai/calls/interviews_write_stream.py:98,151`). So "no speech before the write is accepted" means holding back the
  full reply.
- The v1 REST Deepgram adapter deliberately does not send `mip_opt_out` (`app/ai/speech/stt/stt_deepgram.py:24`).

## User Flow
(The "user" is the maintainer running the spike.)

1. The maintainer creates a LiveKit Cloud project and puts its URL/keys and the Deepgram key in the spike's own env
   file, then starts a fresh in-progress test interview (local DB, a test user, job-description-only input).
2. **Run A (floor)**: the maintainer starts the spike agent in plain-pipeline mode, joins the room from LiveKit's
   hosted test page and speaks 20+ answers. The agent answers with one plain LLM call per turn and records per-turn
   timings.
3. **Run B (real)**: the maintainer starts the agent in real-turn mode, bound to the test interview. Each final
   transcript becomes an answer to the current question; the agent iterates `stream_answer` and speaks the
   interviewer's text once `TurnSaved` arrives. When an interview completes, the agent speaks the closing text and the
   maintainer starts a new test interview until 20+ turns are recorded.
4. The maintainer runs the spike's summary command, which turns the recorded timings into p50/p90 per stage.
5. Claude reads the numbers, writes them to `docs/features/u8a-livekit-spike/learnings.md`, and, with the maintainer,
   decides U8b's voice-turn design from them.

## Requirements

### Functional
- **FR1 — Minimal agent.** A LiveKit agent with streaming Deepgram STT, an LLM and Deepgram Aura TTS that joins a
  LiveKit Cloud room and talks with a participant using LiveKit's hosted test page.
- **FR2 — Two modes.** Run A (plain pipeline: one LLM call per turn on the production provider chain, no decide, no
  checks, no save) and Run B (real turn: `stream_answer` on a test interview).
- **FR3 — Turn outside a request.** In Run B the agent builds the `AnswerService` (production chain from
  `ai_settings`, real repository, tracer, profiles) and the `TurnContext` via `prepare_answer` without FastAPI, with
  the DB session owned by the agent per turn, and blocking DB work kept off the agent's event loop.
- **FR4 — Hold-back.** In Run B nothing of the interviewer's reply is spoken before `TurnSaved`; then the saved
  interviewer text (reaction + question) is spoken.
- **FR5 — Per-turn timings.** Each turn records, in ms: STT final transcript → turn start; decide time; time to the
  first `Delta`; full-write time (writing start → last `Delta`/settle); save time; turn start → `TurnSaved`; TTS
  request → first audio byte; and end of candidate speech → first interviewer audio (end to end). Plus flags:
  mode, outcome (saved / failed), resets seen, interrupted. No text content is recorded.
- **FR6 — Summary.** A command turns the recorded timings into count, p50 and p90 per stage per run, the failure
  and interrupted counts, and each end-to-end figure against the 1.5 s target.

### Non-Functional
- **NFR1 — Target**: p50 end to end ≤ 1.5 s is the line the numbers are judged against (not a pass/fail for the
  spike itself; the spike is done when the numbers exist).
- **NFR2 — Sample size**: at least 20 measured (saved, not interrupted) turns per run.
- **NFR3 — Privacy**: no raw audio, transcripts, answers or interviewer text in logs, timing files or learnings.
  Deepgram's Model Improvement Program opt-out is **not** sent in the spike (same as v1; only the maintainer's voice
  and test interviews are carried); U8b decides it for real users.
- **NFR4 — Isolation**: the app, its tests and its startup behave exactly as before; `uv run pytest` and ruff results
  are unchanged.
- **NFR5 — Secrets**: LiveKit and Deepgram keys only from the spike's own git-ignored env file; never logged.

## UX Requirements
- n.a. for end users (no client work). For the maintainer: one command per run, one command for the summary, and a
  clear error at agent start when a key is missing.

## Constraints
- LiveKit Cloud free tier; LiveKit's hosted test page stands in for the client.
- Python 3.14 (the project's runtime); `livekit-agents[deepgram]` 1.9.1 supports it.
- Production LLM provider chain only (no model comparison).
- One input case: job-description-only interviews.
- Spike code is throwaway: no tests, no layer rules, deleted when U8b lands.

## Blockers
- LiveKit Cloud project and keys: the maintainer creates them before the first run (assumption: the free tier
  covers 2 × 20+ turns — verify).
- None of the edge cases below is `expected: unknown`.

## Edge Cases
- **EC1:** `stream_answer` ends with `TurnFailed` → the agent speaks a fixed line ("Sorry, could you say that
  again?"); the turn is recorded as failed, left out of the latency percentiles, and the failure count is reported.
- **EC2:** A `Reset` arrives during Run B → nothing was spoken (hold-back until `TurnSaved`); the reset count is
  recorded on the turn and the turn still counts if it then saves.
- **EC3:** The maintainer speaks over the agent → LiveKit's default interruption behaviour stays on; the turn is
  flagged interrupted and left out of the stats.
- **EC4:** A turn completes the interview → the agent speaks the closing text; the maintainer starts a new test
  interview and the counting continues across sessions.
- **EC5:** STT returns an empty or whitespace-only final transcript → no turn is started and nothing is recorded.
- **EC6:** A required key (LiveKit URL/key/secret, Deepgram key) is missing → the agent stops at start with a message
  naming the missing variable (never its value).
- **EC7:** Run B's interview is not in progress or the current question changed (409/404 from `prepare_answer`) → the
  agent says the fixed line from EC1, records the turn as failed with the error code, and continues.
- **EC8:** Deepgram or the LLM is unreachable mid-run (assumption — verify LiveKit's behaviour) → the turn is
  recorded as failed with its stage; the run continues once the vendor is back.

## Acceptance Criteria
- [ ] **AC1:** The agent in `spikes/u8a/` joins a LiveKit Cloud room and holds a spoken back-and-forth with the
  maintainer on LiveKit's hosted test page (Deepgram STT → LLM → Aura TTS).
- [ ] **AC2:** Run A records at least 20 measured turns with the FR5 timings (stages that don't apply left empty).
- [ ] **AC3:** Run B records at least 20 measured turns, each a real `stream_answer` turn on a test interview, built
  through `prepare_answer` outside any HTTP request, and saved (visible in the DB as normal interview turns).
- [ ] **AC4:** In Run B no interviewer audio starts before `TurnSaved` (end-to-end time ≥ turn start → `TurnSaved`
  time on every measured turn).
- [ ] **AC5:** The summary command prints count, p50 and p90 per stage per run, the failed and interrupted counts, and
  the end-to-end p50 against 1.5 s.
- [ ] **AC6:** `docs/features/u8a-livekit-spike/learnings.md` holds those numbers (no text content), how the
  `AnswerService`/`TurnContext` were built outside a request (session ownership, event-loop handling), and the decided
  U8b voice-turn design: decide skipped, run in parallel, or kept in sequence, plus the hold-back rule, each with
  the numbers behind it.
- [ ] **AC7:** Nothing under `app/` or `tests/` changes; the app's `.env` gets no new key; `uv run pytest` and ruff
  give the same results as before the spike.
- [ ] **AC8:** The timing files, logs and learnings contain no transcript, answer or interviewer text.

## Out of Scope
- Product code in `app/` (voice-turn function, agent entry point, token route): U8b.
- The Next.js client screen: the client slice, planned after U8a.
- Barge-in handling with a partial save, turn-taking tuning: U8c.
- LiveKit's fallback adapters and the old voice flow as fallback: U8b/U8c.
- Cost per minute: U8b.
- Checking the first sentence early so speech starts sooner: an idea for U8b, recorded in learnings if the numbers
  call for it.
- Model comparison, résumé and neither input cases: the production chain on JD-only interviews is enough to decide.
- Deepgram MIP opt-out: U8b decides it for real users.
- Self-hosted LiveKit: not part of the MVP.

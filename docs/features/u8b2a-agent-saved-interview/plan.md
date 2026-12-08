# Implementation Plan: U8b2a — The agent runs a saved interview

## Overview
Replace the U8a spike with the real interviewer agent. It is dispatched at every join, speaks the current question,
gathers each spoken answer across pauses, and saves every turn through `AnswerService.stream_answer`, so a live
interview is saved like a typed one.

## Architecture & Design
Three parts, each testable alone:

1. **Dispatch** (API side). The live-token service also asks LiveKit to dispatch the agent, through a new contract
   in `app/ai/realtime/`. The token drops its room-configuration dispatch.
2. **A live-turn service** (`services/`). It opens a call (who owns the room, what the current question is) and runs
   one voice turn on top of `stream_answer`. It returns plain voice events: the acknowledgement, what to say after
   `TurnSaved`, a lost race, or an outage.
3. **The agent** (`app/modules/interviews/agent/`):
   - A LiveKit-free call controller (`InterviewCall`) holds every rule: answer gathering with a silence timer,
     discarding speech during a running turn, the outage path. It talks to small ports (speak, leave, the service).
   - A thin LiveKit adapter feeds it user text and speaking events and plays its lines with `session.say`.
   - Deepgram plugins come from a factory in `app/ai/speech/`.

## Approaches Considered

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. The agent takes each finished user turn in `Agent.on_user_turn_completed`, raises `StopResponse` so LiveKit generates nothing, and passes the text to `InterviewCall`. That class gathers, runs the turn in its own task, and speaks with `session.say` (acknowledgement uninterruptible, question interruptible). | All rules live in plain Python with fakes, so the spec's ACs are unit tests. A turn in flight is our task, so a candidate speaking or leaving can't cancel a save (EC3, EC14). The acknowledgement and the question get different interruption settings. Cost: one small state machine and a silence timer of our own. | **Yes**: the spec needs the turn to survive interruptions and leaving, and the rules need unit tests (CLAUDE.md "Testing", "mock the LLM in unit tests"). |
| B. The roadmap's wording: override `llm_node` so it runs the voice turn and streams the acknowledgement then the question as one reply. | Closest to U8a. But the acknowledgement and question become one speech, so they can't have different interruption settings. An interruption ends the reply while the turn may still be saving (in U8a an interrupted turn was cut off). Testing needs a LiveKit session. | No. This deviates from the roadmap's "LLM node" wording only, not from what it requires; recorded in Trade-offs. |
| C. Use LiveKit's endpointing (`turn_handling.endpointing.min_delay` = the silence) as the answer gathering. | No timer of our own. But it is framework behaviour we can't unit-test (AC4), it interacts with the STT turn-detection mode, and U8c's tuning would happen inside LiveKit's options. | No. LiveKit's endpointing stays at its defaults and produces short turns; `InterviewCall` joins them. |

Dispatch from a sync service: the adapter's `dispatch(room)` runs the async LiveKit API call to completion inside
the request's worker thread with a short timeout.
- Why: keeps `issue_token` and its route sync, as U8b1 built them, at one call per join.
- Rejected: making the route and the service async (the DB read is sync); a separate dispatch route (an FE change,
  which the slice decision ruled out).

## Spec Requirements -> Implementation
- Dispatch at every join; no token room-config dispatch; 503 on failure -> Steps 1, 2
- Joining: owner only, owner wait, other agent leaves, opening line + current question -> Steps 4, 5, 7
- Answer gathering with a configured silence; empty submits nothing -> Steps 3, 5
- Speech during the question = start of the answer; during a running turn = discarded -> Steps 5, 7
- Voice turn on `stream_answer`: acknowledgement first (pool, not saved, no repeat), nothing before `TurnSaved` ->
  Step 4
- Turn failures (lost race re-speaks; others are the outage path) -> Steps 4, 5
- Outage (EC8): fixed line, leave, nothing saved -> Steps 5, 7
- Interview not runnable at join -> Steps 4, 7
- Candidate leaves (drop gathered speech, finish the submitted turn) -> Steps 5, 7
- Cleanup: dependency moved, spike deleted, start command -> Steps 4b, 8, 9
- Rule change for `agent/` (layers + CLAUDE.md) -> Step 4b
- Privacy: `mip_opt_out`, no text in logs -> Steps 5, 6
- Live run and LiveKit assumptions -> Step 9

## Implementation Steps
Checkpoint interval: every 3 steps (large plan).

1. **Dispatch contract and LiveKit adapter.**
   - `realtime_contract.py`: add an `AgentDispatcher` protocol with `dispatch(room) -> None` and an
     `AgentDispatchError` with a generic message (vendor text never leaves `app/ai`).
   - `realtime_livekit.py`:
     - Add `LiveKitAgentDispatcher`. It takes URL, key, secret, agent name and a client factory, so tests inject a
       fake API client. It calls `agent_dispatch.create_dispatch(CreateAgentDispatchRequest(agent_name, room))`
       with no metadata, under a timeout.
     - Remove `.with_room_config(...)` from `LiveKitTokenIssuer.issue`, and drop `agent_name` from the issuer.
   - `realtime_limits.py`: add a `DISPATCH_TIMEOUT_SECONDS` constant.
   - `realtime_factory.py`: add `build_agent_dispatcher(settings)`, which returns None unless URL, key and secret
     are set.
   - Files: `app/ai/realtime/realtime_contract.py`, `realtime_livekit.py`, `realtime_limits.py`,
     `realtime_factory.py`, `tests/ai/realtime/test_realtime_factory.py`, `tests/ai/realtime/test_realtime_livekit.py`
     (exists: extend it; it covers the issuer today).
   - Verify: `uv run pytest tests/ai/realtime -q` + gate commands.
   - Test: first. Seam: `LiveKitAgentDispatcher.dispatch(room)` with a fake API client, plus a decoded token from
     `LiveKitTokenIssuer.issue`.
   - Slices, in order: the decoded token has no room configuration; a dispatch sends the configured agent name and
     room with no metadata; a client error or timeout raises `AgentDispatchError` with no vendor text; the factory
     returns None when a key is missing.

2. **The live-token service dispatches.**
   - `LiveService.__init__` takes a `dispatcher: AgentDispatcher | None`.
   - `issue_token` dispatches after the owner and status checks and after the read is released, then signs.
   - A None dispatcher, or `AgentDispatchError`, gives `LiveVoiceUnavailableError` (503); no token is returned.
   - Logs `agent_dispatched` with no ids beyond the bound session.
   - Dependencies gain `get_agent_dispatcher` next to `get_room_token_issuer`, and `main.py` builds the dispatcher
     the same way it builds the issuer.
   - Files: `app/modules/interviews/services/interviews_live_service.py`,
     `dependencies/interviews_live_dependencies.py`, `dependencies/interviews_shared_dependencies.py`, `app/main.py`,
     `tests/modules/interviews/conftest.py` (`_Live` fake gains a fake dispatcher),
     `tests/modules/interviews/routes/test_live_token.py`.
   - Verify: `uv run pytest tests/modules/interviews/routes/test_live_token.py -q` + gate commands.
   - Test: first. Seam: `POST /api/v1/interviews/{id}/live-token` through the test client, with a fake dispatcher.
   - Slices: AC2 "dispatches once per successful request with the session's room"; EC15 "dispatch failure is 503
     `LIVE_VOICE_UNAVAILABLE`, no token, no vendor text"; "404, 409 and 429 never dispatch"; all U8b1 tests still
     pass.

3. **Settings and spoken lines as data.**
   - `constants/interviews_config.py`: add `LiveAgentSettings` (env prefix `LIVE_AGENT_`):
     - `answer_silence_seconds` = 2.0, `gt=0`. The middle of the decided 1.5 to 2.5 s range; U8c tunes it.
     - `owner_wait_seconds` = 60, `gt=0`.
     - `turn_drain_seconds`: how long a leaving agent waits for a submitted turn. Default: the LLM total budget
       plus a margin.
   - `constants/interviews_constants.py`, next to `REACTION_POOLS`:
     - `ACKNOWLEDGEMENTS`, a small neutral pool ("Okay, thanks.", "Got it.", "Thank you.", ...)
     - `LIVE_OPENING_LINE`, `LIVE_OUTAGE_LINE`, `LIVE_NO_INTERVIEW_LINE`
     - no closing line: on completion the saved reaction is already the closing (`CLOSING_REACTIONS`,
       `interviews_constants.py:540`, picked by `choose_reaction(completes=True)`), so it is spoken alone.
   - `.env.example`: a `LIVE_AGENT_*` block.
   - Register the group in `main.py`'s known-names union (`app/main.py:34`, `env_names(...)`), next to
     `FeedbackSettings`.
   - Files: `app/modules/interviews/constants/interviews_config.py`, `interviews_constants.py`, `.env.example`,
     `app/main.py`, `tests/modules/interviews/constants/test_interviews_config.py` (defaults and bounds, as for
     `FeedbackSettings`).
   - Verify: `uv run pytest tests/test_env_contract.py tests/modules/interviews/constants -q` + gate commands.
   - Test: skip (config and copy). Must still pass: the env-example and settings-group tests.

**Checkpoint 1.**

4. **The live-turn service.**
   - `AuthService.get_user(user_id) -> User | None`, through `AuthRepository.get_by_id`. Interviews reach users
     through the auth service, never its repository.
   - New `services/interviews_live_turn_service.py`, `LiveTurnService`, built with the interviews repository, the
     auth service, an `AnswerService` factory and an rng:
     - `open_call(room) -> CallOpened(owner_id, session_id, question_id, question_text) | CallRefused(reason)`.
       The room must parse as a UUID and the session must exist and be in progress. `reason` is one of `bad_room`,
       `not_found` or `not_in_progress`; the agent picks its line from it. Sync, so it runs in a worker thread.
     - `voice_turn(call, answer_text) -> AsyncGenerator[VoiceEvent]`:
       - First it yields `Acknowledge(text)`: picked from `ACKNOWLEDGEMENTS`, never the previous one, never saved.
       - Then it caps the answer (EC11), loads the user and the current question, calls `prepare_answer`, and
         iterates `stream_answer`. Deltas and Resets are consumed silently.
       - Then exactly one closing event:
         - `SpeakAfterSave(text, completed)`: the saved reaction plus the next question; on completion the
           saved reaction alone (it is the closing).
         - `QuestionMoved(text)` on `QUESTION_NOT_CURRENT`: re-reads the call and gives the current question, or
           its last reaction (the closing) if it is now completed.
         - `Outage(code)` on any other `TurnFailed` or exception.
       - The sync work runs in `anyio.to_thread`, on one `SessionLocal()` per turn, closed in `finally`.
   - Pure helper `cap_answer(text, limit)` in `utils/interviews_live_utils.py`: cut at the last word boundary within
     the limit, and report whether it truncated.
   - Builder `build_live_turn_service(db)` in `dependencies/interviews_live_turn_dependencies.py`, mirroring
     `get_answer_service` without `Depends`, so the agent never imports a repository. It needs the chat model,
     tracer, context manager and profile service, built once per worker and passed in.
   - Files: `app/modules/auth/services/auth_service.py`, `app/modules/interviews/services/interviews_live_turn_service.py`,
     `utils/interviews_live_utils.py`, `dependencies/interviews_live_turn_dependencies.py`,
     `tests/modules/interviews/services/test_live_turn_service.py`, `tests/modules/interviews/utils/test_live_utils.py`,
     new `tests/modules/auth/services/test_auth_service.py` (one test for `get_user`; the folder is new, with an
     empty `__init__.py` if the other test folders have one).
   - Verify: `uv run pytest tests/modules/interviews/services/test_live_turn_service.py tests/modules/interviews/utils -q`
     + gate commands.
   - Test: first. Seams: `LiveTurnService.open_call` and `LiveTurnService.voice_turn`, with the existing test DB
     fixtures and `FakeChatModel`; `cap_answer`.
   - Slices:
     - AC11 data part: `open_call` returns the current question text of a resumed interview.
     - EC12: completed, abandoned, missing or non-UUID room gives `CallRefused` with its reason.
     - AC7:
       - `Acknowledge` comes first, before any model call finishes.
       - A turn with a `Reset` yields no text before `SpeakAfterSave`.
       - The saved rows equal a typed turn's, and no acknowledgement row is saved.
       - Two turns in a row never pick the same acknowledgement.
     - The completing turn gives `completed=True` with the closing text.
     - EC9: a lost race gives `QuestionMoved` and saves nothing.
     - EC8: a failing `FakeChatModel` gives `Outage` and saves nothing.
     - EC11: over 2000 characters is cut at a word boundary and saved.

4b. **Rule change and dependency move (before any `agent/` or LiveKit plugin code).** Without it, Steps 5 to 7
   fail the gate: `tests/test_layers.py` reports any `livekit` import outside `app/ai` and feature `ai/` folders
   (`_VENDOR_SDKS`, line 89), and `livekit-agents` is only in the `spike` group.
   - `tests/test_layers.py`: the agent folder may import services, dependencies, schemas, constants, utils,
     `app/core`, `app/ai` contracts and factories, and `livekit.agents` / `livekit.rtc`. A repository,
     `livekit.plugins`, LangChain or another vendor SDK there is reported. `agent` joins the known module folders.
   - `CLAUDE.md`: add `agent/` to the module layout and to the vendor rule.
   - `pyproject.toml`: move `livekit-agents[deepgram]` from the `spike` group to the main dependencies; `uv lock`.
     The `spike` group stays until Step 8, because the spike still runs on it.
   - Files: `tests/test_layers.py`, `CLAUDE.md`, `pyproject.toml`, `uv.lock`.
   - Verify: `uv sync`, `uv run pytest tests/test_layers.py -q` + gate commands.
   - Test: first. Seam: the layer checker's public report functions, as the existing layer tests use them.
   - Slices: AC15 an agent file importing a repository is reported; an agent file importing `livekit.plugins` is
     reported; one importing `livekit.agents` and a service is allowed; the real tree passes.

5. **The call controller (`InterviewCall`).**
   - New `agent/interviews_agent_call.py`, with no LiveKit import. Ports, as Protocols in the same file:
     - `Speaker.say(text, interruptible) -> awaitable` (done when played or interrupted)
     - `Room.leave()`
     - the turn source (`voice_turn`)
     - a sleep or clock seam for the silence timer.
   - State: `idle | gathering | turn_running | closed | completed`.
   - Rules:
     - `start(call)` speaks the opening line, then the question (interruptible).
     - `on_user_text(text)`:
       - while `turn_running`, `completed` or `closed`, discard it and count it (EC3, EC16);
       - otherwise append it and restart the silence timer (EC1, EC2).
     - `on_user_speaking(True)` pauses the timer, and `on_user_speaking(False)` restarts it. A long answer whose
       final transcript is late is never cut.
     - When the timer fires, a blank buffer submits nothing (EC10). Otherwise it runs the turn in its own task:
       - say the acknowledgement, not interruptible, while the turn runs;
       - then say `SpeakAfterSave`, interruptible; `completed` moves to `completed`;
       - or `QuestionMoved`;
       - or on `Outage`, say the outage line, best effort, then `leave()`.
     - `on_disconnect()` drops the buffer (EC13). A running turn is awaited up to `turn_drain_seconds`, then the
       call closes (EC14).
     - `on_speech_error()` is the outage path (EC8).
   - Logs: counts, times and codes only (AC14).
   - Files: `app/modules/interviews/agent/__init__.py` (empty), `agent/interviews_agent_call.py`,
     `tests/modules/interviews/agent/test_agent_call.py`, a fake speaker and room in `tests/fakes/`.
   - Verify: `uv run pytest tests/modules/interviews/agent -q` + gate commands.
   - Test: first. Seam: the `InterviewCall` public methods (`start`, `on_user_text`, `on_user_speaking`,
     `on_disconnect`, `on_speech_error`), with fake ports and a controllable sleep.
   - Slices, one behaviour each: AC11 opening then question; EC1/AC4 two texts within the silence give one submit;
     EC10 blank submits nothing; EC2/AC5 text during the question joins the next answer and nothing is submitted
     early; EC3/AC6 text during a running turn is discarded and the turn saves once; AC7 acknowledgement not
     interruptible, question interruptible; EC9 lost race speaks the current question; EC8/AC8 outage line then
     leave, nothing saved; EC13; EC14; EC16 after completion text is ignored; AC14 the log capture has no text.

6. **Deepgram LiveKit plugins factory.**
   - New `app/ai/speech/speech_live.py`: `build_live_stt(settings)` and `build_live_tts(settings)` return Deepgram
     LiveKit plugin objects with `mip_opt_out=True`, using the speech group's key and models (no hardcoded model
     names). They return None without a key.
   - Files: `app/ai/speech/speech_live.py`, `tests/ai/speech/test_speech_live.py`.
   - Verify: `uv run pytest tests/ai/speech -q` + gate commands.
   - Test: first. Seam: the two builders; assert the opt-out flag, the model names from settings, and None without
     a key.

**Checkpoint 2.**

7. **The LiveKit adapter and the worker entry point.**
   - `agent/interviews_agent_livekit.py`:
     - an `Agent` subclass whose `on_user_turn_completed` passes the message text to `InterviewCall` and raises
       `StopResponse`
     - session event hooks: `user_state_changed` to `on_user_speaking`; `error` and `close` with a TTS or STT
       error to `on_speech_error`
     - `Speaker` via `session.say(text, allow_interruptions=...)`, awaiting the speech handle; `Room.leave` via
       `ctx.shutdown`
     - a shutdown callback that awaits the running turn
   - Pure helpers, unit-tested:
     - `room_input_options(owner_id)`: `participant_identity` is the owner, `close_on_disconnect`, so non-owner
       audio is never linked (EC4)
     - `other_interviewer_present(participants, self_identity)`: any other agent-kind participant (EC6)
   - `agent/interviews_agent_main.py`:
     - an `AgentServer` with `rtc_session(agent_name=ai_settings.realtime.agent_name)`, thread executor, chat model
       and tracer built once
     - the entrypoint:
       1. connect
       2. if another interviewer is present, shut down silently
       3. `open_call(room)` in a thread; on `CallRefused`, the no-interview line if the owner is present, then
          shut down
       4. `wait_for_participant(identity=owner)` under `owner_wait_seconds`; on timeout, shut down (EC5)
       5. `AgentSession` with the Step 6 plugins, a stub LLM, preemptive generation off and interruptions on
       6. `InterviewCall.start`
     - missing LiveKit, Deepgram or DB settings stop the start with the variable name only.
   - Files: `app/modules/interviews/agent/interviews_agent_livekit.py`, `agent/interviews_agent_main.py`,
     `tests/modules/interviews/agent/test_agent_livekit.py`.
   - Verify: `uv run pytest tests/modules/interviews/agent -q` + gate commands. The worker starts locally with
     `uv run python -m app.modules.interviews.agent.interviews_agent_main dev` and registers (manual check).
   - Test: after, since the wiring depends on LiveKit's runtime. The pure helpers are first, seams
     `room_input_options` and `other_interviewer_present`: AC3/EC4 the owner-only filter; AC10/EC6 another agent
     makes the newcomer leave. The owner-wait timeout (AC10/EC5) is tested through the entrypoint's wait helper
     with a fake `wait_for_participant`.

8. **Delete the spike.** The real worker replaces it.
   - Delete `spikes/u8a/`; drop the `spike` group from `pyproject.toml` if it is now empty; `uv lock`. Remove any
     README or doc line that tells you to run the spike, except the U8a learnings (kept as history).
   - Files: `spikes/u8a/` (deleted), `pyproject.toml`, `uv.lock`.
   - Verify: `uv sync` + gate commands; `spikes/u8a` no longer exists (AC16).
   - Test: skip (deletion). Must still pass: the full suite, the layer test included.

**Checkpoint 3.**

9. **Live run and learnings (the maintainer runs the speaking parts).**
   1. Start the API and the worker, join from the U8f screen, run a whole interview (AC1).
   2. Leave mid-interview and rejoin within a minute (AC13/EC7).
   3. Note what happened for each LiveKit assumption:
      - a re-dispatch into an open room brings a new agent
      - an old dispatch does not re-send an agent by itself
      - an interrupted question stops TTS without ending our turn task
      - shutdown waits for the drain
   4. Speak over the question, and speak during the acknowledgement.
   5. Write `docs/features/u8b2a-agent-saved-interview/learnings.md` with the worker start command (AC16) and the
      results. Tick the roadmap Progress line. Run `graphify update .`.
   - Files: `docs/features/u8b2a-agent-saved-interview/learnings.md`, `task.md`,
     `docs/ai-engineering-upgrade-path.md`.
   - Verify: full gate; the maintainer's live checklist in task.md.
   - Test: after (real LiveKit, Deepgram and voice).

## Affected Files & Patterns
- `app/ai/realtime/*`: a new dispatcher next to the issuer; same "None when unconfigured" factory pattern, same
  generic error class pattern (`RoomTokenError`).
- `app/modules/interviews/services/interviews_live_service.py`: dispatch added. `interviews_live_turn_service.py`
  is new and follows U8a's `RealTurns` (`spikes/u8a/u8a_turn.py`): own session per turn, sync work in a thread,
  event match on `stream_answer`.
- `app/modules/interviews/agent/*` is new. The controller and adapter split follows "the agent file stays a thin
  adapter" (roadmap, "The turn, without U7").
- `app/ai/speech/speech_live.py` is new. It follows `speech_factory.build_transcriber` (None without a key).
- `app/modules/auth/services/auth_service.py`: one read method.
- Patterns to reuse:
  - `owned_session`, `REACTION_POOLS` / `pick_reaction` (no-repeat picking)
  - `FakeChatModel` (`tests/fakes/fakes_chat.py`)
  - the `_Live` fake in `tests/modules/interviews/conftest.py`
  - `SettingsGroup` with `.load()` (`FeedbackSettings`)
- Risks:
  - The LiveKit 1.9.1 runtime behaviours in Step 9.
  - `asyncio.run` inside the request worker thread: it must not be called from the event loop thread. The service is
    sync and FastAPI runs it in the threadpool. A test calls the route, not the adapter, from async code.
  - Building `AnswerService` without `Depends`: the profile service and context manager dependencies may take
    `Depends` arguments; the builder calls their underlying constructors.
  - The `LIVEKIT_AGENT_NAME` default is `cuewise-interviewer`, while U8f ran with `u8a-spike`. The maintainer's
    `.env` value must match the worker.

## Testing Strategy
- Framework & command: `pytest` via `uv run pytest` (async tests as the existing suite runs them; fakes in
  `tests/fakes/`).
- Gate commands (after every step): `uv run pytest`, then `uv run --with ruff ruff check app tests`. The layer test is
  part of the suite.
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 9 | after | maintainer live run |
| AC2 | 1, 2 | first | token decode + route with fake dispatcher |
| AC3 | 7 | first | `room_input_options` owner filter; live confirm in 9 |
| AC4 | 5 | first | |
| AC5 | 5 | first | our side; the audio stop itself is LiveKit's, confirmed in 9 |
| AC6 | 5 | first | |
| AC7 | 4, 5 | first | |
| AC8 | 4, 5 | first | |
| AC9 | 4, 5 | first | |
| AC10 | 7 | first | helpers + wait helper |
| AC11 | 4, 5 | first | |
| AC12 | 4 | first | `cap_answer` + saved turn |
| AC13 | 9 | after | live rejoin |
| AC14 | 5 | first | log capture |
| AC15 | 4b | first | |
| AC16 | 3, 4b, 8, 9 | skip / first / skip / after | env test, no spike dir, start command in learnings |
| AC17 | every step | gate | |
| EC1, EC2, EC3, EC10, EC13, EC14, EC16 | 5 | first | |
| EC4, EC6 | 7 | first | + live in 9 |
| EC5 | 7 | first | wait helper |
| EC7 | 9 | after | LiveKit behaviour |
| EC8 | 4, 5, 7 | first / after | speech error wiring after |
| EC9, EC11, EC12 | 4 | first | |
| EC15 | 1, 2 | first | |
| EC17 | 4 | first | unchanged turn: covered by the existing injection tests of the text turn; one voice test asserts the answer text reaches `prepare_answer` unchanged |

- Must verify, not assume (Step 9):
  - a re-dispatch into an open room brings an agent
  - dispatches don't linger and re-send agents
  - `allow_interruptions=False` really holds the acknowledgement
  - an interrupted `session.say` does not cancel our turn task
  - `close_on_disconnect` and the shutdown callback let a submitted turn finish
  - Deepgram plugin errors arrive as `error` / `close` events.
- Verified during planning, from the installed 1.9.1 source and the LiveKit docs page:
  - `create_dispatch(CreateAgentDispatchRequest(agent_name, room, metadata, ...))` exists.
  - "The room ... is automatically created during dispatch if it doesn't already exist" (docs, agent dispatch).
  - "Agent dispatch from the token only occurs when the room is first created" (docs).
  - `Agent.on_user_turn_completed` and `StopResponse` exist.
  - `AgentSession.say(text, allow_interruptions=...)` exists.
  - `RoomInputOptions.participant_identity` and `close_on_disconnect` exist.
  - `JobContext.wait_for_participant(identity=...)`, `shutdown` and `add_shutdown_callback` exist.
  - `InterruptionOptions.discard_audio_if_uninterruptible` defaults to True.
  - The Deepgram STT and TTS plugins take `mip_opt_out`.
- Open questions: none in the spec (no `expected: unknown`).
- Known baseline failures: none seen. U8b1 reported 2961 passing; Step 1 records the real count before changes.

## Blockers & Resolutions
- Dispatch on an open room / lingering dispatch (spec assumptions):
  - the "room created on dispatch" part is verified from the docs
  - the rest is verified live in Step 9
  - the agent's "another interviewer present → leave" rule makes a lingering dispatch harmless either way
- `lk docs` blocked by the shell allowlist: worked around with the docs page and the installed SDK source.
- `prepare_answer` needs a `User` and interviews can't import the auth repository: added `AuthService.get_user`
  (Step 4).
- The agent can't import repositories but must build services: a builder in `dependencies/` (Step 4), the same place
  routes get their services from.

## Trade-offs & Rationale
- **`on_user_turn_completed` + `say` instead of `llm_node`** (roadmap wording deviation):
  - the acknowledgement must be uninterruptible and the question interruptible
  - the turn must outlive an interruption or a disconnect
  - so the turn is a task we own, not a generation LiveKit can cancel
  - the roadmap's intent (the agent only calls the voice turn; thin adapter) holds
- **Own silence timer instead of LiveKit endpointing:** unit-testable (AC4), independent of the turn-detection mode,
  and U8c tunes one setting.
- **`asyncio.run` per dispatch in the worker thread:** keeps U8b1's sync service and route; one call per join; a
  timeout bounds it.
- **`LiveTurnService` separate from `LiveService`:** different callers (route vs agent), different dependencies (the
  token issuer vs the chat model). One responsibility per file (CLAUDE.md "Separation of concerns").
- **Silence default 2.0 s, owner wait 60 s:** estimates in config. 60 s covers a slow mic check after the 15 s FE
  agent timer.

## Project Rules Applied
- `CLAUDE.md` layers: the agent is route level and reaches services only. The service owns ownership and state
  checks.
- `CLAUDE.md` vendor SDKs: Deepgram plugins only in `app/ai/speech`, the LiveKit server API only in
  `app/ai/realtime`. The `livekit.agents` exception for `agent/` is written into `CLAUDE.md` and the layer test.
- Settings live with their owner: `LiveAgentSettings` in the feature's `constants/interviews_config.py`; the agent
  name stays in `ai_settings.realtime`.
- Prompts are data: spoken lines and the acknowledgement pool are constants next to `REACTION_POOLS`.
- Privacy: `mip_opt_out=True`; logs hold counts and codes, never text; LiveKit gets UUIDs only.
- Testing: the LLM, speech and room are faked; real calls only in Step 9.
- Evals: none. No prompt, model, retrieval or text-turn change (roadmap, U8b2 Baseline).
- Dependencies: `livekit-agents[deepgram]` 1.9.x moves to main. It was justified in U8a (Python 3.14 supported) and
  is already locked.
- No commits.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx / graphify | affected files (`realtime_*`, `interviews_live_*`, `get_answer_service`, `AuthRepository.get_by_id`, `REACTION_POOLS`, `FeedbackSettings`, `tests/test_layers.py` `_VENDOR_SDKS`) |
| reading-livekit-docs | `lk docs` blocked; fell back to the docs page (agent dispatch) and the installed 1.9.1 source; facts listed under Testing Strategy |
| grilling | skipped by the maintainer's standing preference (defaults over questions, 2026-12-07); test seams are defaults and `/review-plan` may change them |
| ponytail | rejected a separate dispatch route and an async rewrite of the token service; chose framework defaults for endpointing |
| security-review / llm-security | owner-only participant filter, no metadata trust, no text in logs, the answer is untrusted and goes through `AnswerIn` and the existing turn |

## Ready to Implement
- All spec requirements are mapped to steps; every AC and EC is mapped; there are no uncovered IDs.
- Every step has a Test tag, exact files and a verify command. Gate commands are listed. Checkpoint: every 3 steps.
- Deviations: `llm_node` replaced by `on_user_turn_completed` + `say` (roadmap wording, not spec). The test seams
  are defaults, not confirmed in a grilling round.

## Plan Review
Reviewed: 2026-12-07 | Level: low | Plan hash: 490a1684 | HEAD: 7a30f27
Verdict: ready
Checked against code: 24 claims (1 graphify, 17 ctx_search/grep, 6 ctx_read): 22 ok, 2 failed (fixed), 0 unverified
Findings: none open.
Fixed:
- [blocker] Step order: Steps 5 to 7 add `agent/` and `livekit` imports, but the layer rule and the dependency move were in Step 8, so the gate failed at Step 7 (`tests/test_layers.py` `_VENDOR_SDKS`; `livekit-agents` only in the `spike` group). Moved to a new Step 4b; Step 8 is now only the spike deletion.
- [should-fix] Step 3: the verify used `-k env_example`, which matches no comparison test. Now `tests/test_env_contract.py`, with the real registration point `app/main.py:34` (`env_names(...)`) and a settings test file.
- [should-fix] Step 3/4: a `LIVE_CLOSING_LINE` would be spoken after the saved closing reaction (`CLOSING_REACTIONS`, `choose_reaction(completes=True)`). Now the saved reaction alone is spoken on completion.
- [nit] Step 1: `tests/ai/realtime/test_realtime_livekit.py` exists, so it is extended, not created.
- [nit] Step 4: the auth test path is named (`tests/modules/auth/services/` is a new folder).
Left open: Step 4 is large (6 files); kept, because its parts share one test fixture set. Test seams are defaults (not grilled), by the maintainer's preference.

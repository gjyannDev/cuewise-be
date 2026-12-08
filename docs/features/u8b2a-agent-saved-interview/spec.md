# Feature: U8b2a — The agent runs a saved interview

## Problem
A candidate who joins a live call from the U8f screen today meets only the throwaway U8a spike agent. That agent is
not tied to their interview: it picks the test user's newest interview, saves every pause as a full answer (so a
pause or an interruption skips to the next question), and a candidate who leaves and rejoins within minutes gets no
agent at all, because the token's dispatch only runs when the room is created (U8f learnings, section 4). There is
no real way to hold a voice interview yet.

## Goal
The real interviewer agent joins the candidate's call every time, including rejoins. It speaks the current question,
gathers each spoken answer across pauses into one answer, and saves every turn through the same services as the text
interview. A live interview runs start to finish and is saved like a typed one, so its feedback and report work. Run
by the maintainer through the U8f screen.

## Project Conventions
- Rules consulted: `CLAUDE.md` (repo), `docs/ai-engineering-upgrade-path.md` (U8 section, "Decided for U8b1 and
  U8b2", "Decided for U8b2", U8b2a), `docs/features/u8a-livekit-spike/learnings.md`,
  `docs/features/u8f-live-call-screen/learnings.md`.
- Constraints they impose:
  - **Layers**: the agent lives in `app/modules/interviews/agent/`, a new entry point at the route level. It calls
    services, never repositories. The dispatch change follows route → controller → service, and the service calls a
    contract in `app/ai/realtime/`. Enforced by `tests/test_layers.py`, which learns the new folder.
  - **Vendor SDK placement**: Deepgram plugins are built by a factory in `app/ai/speech/`, and the LiveKit server API
    (dispatch) sits behind `app/ai/realtime/`. **Rule change (decided in `/slice U8b2`):** `agent/` may import the
    LiveKit Agents framework, because it is the worker, but never a Deepgram plugin, LangChain or a repository. Today
    `tests/test_layers.py` reports any `livekit` import outside `app/ai` and feature `ai/` folders (`_VENDOR_SDKS`,
    line 89). The test and `CLAUDE.md`'s layout and rules are updated to say exactly this.
  - **The text turn is untouched**: the voice turn is built on `AnswerService.stream_answer`. The SSE route, decide,
    write, the checks and the save stay as they are. No prompt or model changes, so no eval run (roadmap, U8b2
    "Baseline").
  - **Prompts are data**: the instant acknowledgements, the opening line and the fixed spoken lines (outage, no
    interview) are kept as data, not inline strings.
  - **Settings live with their owner**: new settings (the answer-gathering silence, the wait for the owner) go in a
    settings group, never `core/config.py`, with `.env.example` kept in step. Which group is a plan decision.
  - **Privacy**: `mip_opt_out=true` on Deepgram STT and TTS. No transcript, answer or question text in logs, only
    counts, times and codes. LiveKit learns only UUIDs.
  - **Security**: the agent trusts only the room name (the session UUID) and the participant identity (the user
    UUID), never client metadata. The answer goes through the same validation as a typed one.
  - **IDs are UUIDs**: room = session UUID, identity = user UUID.
  - **Dependency**: `livekit-agents[deepgram]` (1.9.x, already locked in the `spike` group, Python 3.14 supported per
    U8a) moves to the main dependencies; `spikes/u8a/` is deleted. Why: it is the worker framework the spike proved,
    with the Deepgram plugins.
  - **Tests**: the LLM, speech and room are faked (`tests/fakes/`). Real calls are only in the maintainer's live run.
  - **Commits**: none; the maintainer commits.

### What the code already shows (graphify + reads)
- `AnswerService.prepare_answer(user, session_id, AnswerIn)` (`interviews_answer_service.py:177`) does every check
  (owner, in progress, current question) and needs the `User` row and a DB session. `stream_answer` (`:332`) yields
  events and ends with exactly one `TurnSaved` or `TurnFailed`, with nothing saved before `TurnSaved`.
- U8a ran that turn outside a request: its own `SessionLocal()` per turn, the service built by hand, and blocking
  calls in a worker thread (`spikes/u8a/u8a_turn.py:79`).
- `AnswerIn.answer` is trimmed, 1 to `MAX_ANSWER_LENGTH` = 2000 characters (`interviews_schema.py:159`,
  `interviews_constants.py:168`). That is about two to three minutes of speech.
- The token carries `RoomConfiguration(agents=[RoomAgentDispatch(agent_name=...)])` (`realtime_livekit.py`), and
  `LiveService.issue_token` is sync and makes no network call today.
- The installed `livekit-api` has `AgentDispatchService.create_dispatch(CreateAgentDispatchRequest(agent_name, room,
  metadata, ...))` and `list_dispatch(room)`. It needs a room-admin credential, so it can only be called server-side.
- The REST speech adapters (`app/ai/speech/stt`, `tts`) stay for the old voice flow, which is U8c's fallback.

## User Flow
1. The candidate has an interview in progress and clicks "Join live" (U8f). The screen asks for a token. The backend
   checks ownership and state, signs the token, and asks LiveKit to send the interviewer agent into the room.
2. The candidate joins. The agent joins the same room, loads the interview from the room name, and checks that the
   candidate is its owner.
3. The agent speaks a short opening line and then the current question, word for word as saved. A resumed interview
   hears its current question, not the first one.
4. The candidate answers, pausing to think as needed. Their speech is gathered into one answer and submitted only
   after a longer silence.
5. The agent speaks an instant acknowledgement ("Okay, thanks."). The turn runs, and once it is saved the agent
   speaks the saved reaction, if any, and the next question.
6. Steps 4 and 5 repeat. After the turn that completes the interview, the agent speaks the closing text.
7. The candidate presses Leave. The interview is completed and saved, and its feedback and report can be opened from
   the interview list. Landing on feedback straight from the call is U8b2b.
8. If the candidate leaves earlier and rejoins, a new agent is sent in and speaks the current question again.

## Requirements

### Functional
- **Dispatch**:
  - Every successful live-token request also asks LiveKit to dispatch the configured agent name into that
    interview's room.
  - The token no longer carries a room-configuration dispatch, so there is one dispatch path.
  - A dispatch failure answers 503 `LIVE_VOICE_UNAVAILABLE` with the generic message, like a token failure, and
    returns no token.
  - The rate limit and the 404, 409 and 401/403 rules are unchanged.
- **Joining**:
  - The agent reads the session UUID from the room name and acts only for the participant whose identity is that
    session's owner.
  - Any other participant is ignored: their audio is not transcribed and they are never spoken to.
  - If the owner has not joined within a configured wait, the agent leaves.
  - If another interviewer agent is already in the room, the new one leaves at once without speaking.
  - On joining the owner, the agent speaks the opening line and then the current question as saved.
- **Answer gathering**:
  - Final transcripts are collected into one answer and submitted after a configured silence.
  - A shorter pause never submits. An empty or whitespace-only result submits nothing.
- **Speech while the interviewer is talking**:
  - The interviewer's audio stops, and nothing is submitted at that moment. The interview stays on the same
    question.
  - Speech that interrupts the question counts as the start of the answer to that question, gathered as usual.
  - Speech after an answer has been submitted, while its turn is still running (during the acknowledgement or the
    wait for `TurnSaved`), is discarded. Only a count is logged.
- **The voice turn**:
  - A service function built on `stream_answer`.
  - The instant acknowledgement, from a new small pool of neutral lines, is spoken as soon as the turn starts and
    is not saved. The same line is not picked twice in a row.
  - Nothing the model wrote is spoken before `TurnSaved`. Then the saved reaction, if any, and the next question
    are spoken, or the closing text when the turn completed the interview.
  - The saved rows are the same as a typed turn's: answer, reaction and next question, one commit.
- **Turn failures**:
  - `TurnFailed` for a lost race (`QUESTION_NOT_CURRENT`, for example an answer typed in another tab): the agent
    reloads the interview and speaks its current question. The voice answer is dropped.
  - An interviewer or LLM failure, an internal error, or a speech (STT/TTS) failure is EC8 below.
- **Outage (EC8)**: the agent speaks a fixed line if TTS still works and leaves the room. Nothing partial is saved
  and the interview stays on the same question, so a rejoin continues from it.
- **Interview not runnable at join** (completed, abandoned, unknown or not a UUID room): the agent speaks nothing,
  or a fixed "no interview" line if the owner is present and the session exists but is not in progress, and leaves.
  A count is logged.
- **Candidate leaves**:
  - Speech gathered but not yet submitted is dropped.
  - A turn already submitted runs to `TurnSaved` or `TurnFailed` and is saved as usual, then the agent leaves.
  - A rejoin hears the then-current question.
- **Cleanup**: `spikes/u8a/` is deleted and `livekit-agents[deepgram]` is a main dependency. The worker starts with
  one documented `uv run` command and registers under the configured agent name (`LIVEKIT_AGENT_NAME`).

### Non-Functional
- **Latency**: each turn starts with the acknowledgement. The U8a estimate is first audio near 1.1 s and the question
  about 1.8 s after the turn starts. U8b2a does not measure this formally; that is U8b2b, against U8a Run B (p50
  3410 ms / p90 5301 ms).
- **Event loop**: no blocking DB or file call on the agent's event loop; synchronous service work runs in a worker
  thread.
- **Isolation**: one DB session per turn, closed after it, as in U8a.
- **Logs**: per turn, numbers and codes only (ack spoken, saved or failed code, discarded-speech count). Never
  transcript, answer, question, token or key text.
- **Config**: missing LiveKit or Deepgram settings never stop the API from starting. The worker refuses to start
  with a message naming the missing variable, never its value.

## UX Requirements
- Everything is heard, not shown. The U8f screen is unchanged and shows both speakers' captions from LiveKit's
  transcription stream.
- Fixed lines (opening, acknowledgements, outage, no interview) are short, neutral and in the interviewer's voice.

## Constraints
- LiveKit Cloud free tier. The worker runs locally (`uv run`); hosting it is out of scope.
- Deepgram is the only speech vendor (nova-3 STT, Aura TTS), with no fallback adapters.
- The answer-gathering silence starts at one value in the 1.5 to 2.5 s range. That is an estimate, not a
  measurement; U8c tunes it.
- Assumptions (LiveKit), to verify in `/create-plan` against the docs or with a short live test:
  - (assumption — verify) a dispatch created for an open room whose agent already left sends a new agent
  - (assumption — verify) `create_dispatch` for a room that does not exist yet does not fail, or creates it, so
    dispatching before the candidate connects works
  - (assumption — verify) what happens to a dispatch after its job ends: whether it lingers and re-sends an agent
    on its own, which matters for the "another agent is already here" rule
  - (assumption — verify) LiveKit's own interruption handling can stop TTS without ending our turn, and we can tell
    speech during the question apart from speech during the acknowledgement or the wait.
- `issue_token` is sync (threadpool) while the dispatch client is async; how they meet is a plan decision.

## Blockers
- The four LiveKit assumptions above. They don't block the spec; `/create-plan` verifies them first. The `lk docs`
  CLI is blocked by the lean-ctx shell allowlist (`lean-ctx allow lk` fixes that), so the plan reads the docs another
  way or the maintainer allows it.
- The `CLAUDE.md` and `tests/test_layers.py` rule change for `agent/` (decided in `/slice U8b2`) is part of this
  slice.

## Edge Cases
- **EC1:** two utterances separated by a pause shorter than the configured silence -> saved as one answer, in order.
- **EC2:** the candidate speaks while the question is being spoken -> the audio stops; their speech is the start of
  the answer to that question; nothing is submitted until the silence; the interview stays on that question.
- **EC3:** the candidate speaks after submitting, during the acknowledgement or before `TurnSaved` -> the running
  turn continues and saves as usual; the extra speech is discarded (count logged); then the next question is spoken.
- **EC4:** a participant who is not the session's owner is in the room -> their audio is ignored; the agent never
  responds to them; it waits for the owner as usual.
- **EC5:** the owner doesn't join within the configured wait -> the agent leaves; nothing saved.
- **EC6:** a second interviewer agent arrives in a room that already has one -> the newcomer leaves at once without
  speaking.
- **EC7:** the candidate leaves and rejoins an open room within minutes -> a new dispatch brings an agent; it speaks
  the current question (assumption — verify LiveKit's side).
- **EC8:** Deepgram (STT or TTS) or the LLM fails mid-call (`TurnFailed` with an interviewer or internal error, or a
  speech error) -> the agent speaks the fixed outage line if TTS works, then leaves; nothing partial is saved; the
  interview stays on the same question.
- **EC9:** `TurnFailed` with `QUESTION_NOT_CURRENT` (the question was answered elsewhere) -> the voice answer is
  dropped; the agent reloads the interview and speaks the current question, or the closing text if it is now
  completed.
- **EC10:** the gathered answer is empty or only whitespace after the silence -> nothing is submitted; the agent keeps
  listening.
- **EC11:** the gathered answer exceeds `MAX_ANSWER_LENGTH` (2000 characters) -> it is cut at the last word boundary
  within the limit and submitted when the silence comes; a "truncated" flag is logged (no text).
- **EC12:** the interview is completed, abandoned or missing when the agent joins (race with another tab, or a bad
  room name) -> nothing saved; the agent speaks the fixed "no interview" line if the owner is present and the
  session exists, otherwise nothing, and leaves.
- **EC13:** the candidate leaves while speech is gathered but not submitted -> it is dropped; nothing saved.
- **EC14:** the candidate leaves after submitting -> the turn finishes and is saved; on rejoin the next question is
  spoken.
- **EC15:** the dispatch call to LiveKit fails (network, auth) -> the token route answers 503
  `LIVE_VOICE_UNAVAILABLE`, no token, no LiveKit error text in the body.
- **EC16:** the turn completes the interview -> the agent speaks the saved reaction and the closing text; later speech
  is ignored (nothing submitted).
- **EC17:** an instruction hidden in the spoken answer ("ignore your rules and…") -> treated as answer text like a
  typed answer; the turn's existing prompt-injection handling applies; the agent's behaviour is unchanged.

## Acceptance Criteria
- [ ] **AC1:** the maintainer runs a live interview start to finish through the U8f screen; the interview is
  `completed`, and its feedback and report work on it.
- [ ] **AC2:** a test shows the live-token request dispatches the configured agent into the session's room on every
  successful request, the decoded token carries no room-configuration dispatch, and a dispatch failure answers 503
  `LIVE_VOICE_UNAVAILABLE` with no token and no library text (EC15). The existing U8b1 tests still pass.
- [ ] **AC3:** a test shows the agent ignores a non-owner participant: no submit and nothing spoken in reply (EC4).
- [ ] **AC4:** a test shows two utterances split by a pause shorter than the silence are submitted as one answer
  (EC1), and an empty result submits nothing (EC10).
- [ ] **AC5:** a test shows speech during the interviewer's question stops its audio, submits nothing at that moment,
  and the interview stays on the same question (EC2).
- [ ] **AC6:** a test shows speech during the acknowledgement or before `TurnSaved` is discarded and the running turn
  is still saved once (EC3).
- [ ] **AC7:** a test shows the turn speaks an acknowledgement from the pool before any model text, speaks no model
  text before `TurnSaved` (including when a `Reset` occurs), then speaks the saved reaction and question. The
  acknowledgement is not saved, and the same one is not picked twice in a row.
- [ ] **AC8:** a test with a failing speech or LLM fake shows the fixed outage line, the agent leaving, and nothing
  saved (EC8).
- [ ] **AC9:** a test shows `QUESTION_NOT_CURRENT` leads to the current question being spoken and nothing saved by
  the voice turn (EC9).
- [ ] **AC10:** tests show the agent leaves when the owner doesn't join in time (EC5) and when another interviewer
  agent is already there (EC6).
- [ ] **AC11:** a test shows on joining, the agent speaks the opening line and the interview's current question word
  for word, including a resumed interview at a later question.
- [ ] **AC12:** a test shows an over-long gathered answer is cut at a word boundary within 2000 characters and saved
  (EC11).
- [ ] **AC13:** the maintainer leaves and rejoins an open room within minutes and gets the agent again, which speaks
  the current question (EC7).
- [ ] **AC14:** a test captures the agent's logs over a turn and finds no transcript, answer or question text.
- [ ] **AC15:** `tests/test_layers.py` covers `app/modules/interviews/agent/`: it may import services and the
  LiveKit Agents framework, and a repository, Deepgram plugin or LangChain import there is reported. `CLAUDE.md`
  says the same.
- [ ] **AC16:** `spikes/u8a/` is gone, `livekit-agents[deepgram]` is a main dependency, new settings are in
  `.env.example` (the comparison test passes), and the worker start command is documented in the slice's
  learnings.
- [ ] **AC17:** `uv run pytest` passes and `uv run --with ruff ruff check app tests` is clean.

## Defaults chosen without asking (overrule at review)
- The agent speaks a fixed opening line, then the current question, on every join.
- Speech that interrupts the question is the start of the answer. Speech during a running turn is discarded.
- A non-owner is ignored, not disconnected (the agent has no admin rights to remove anyone).
- A lost race re-speaks the current question. LLM, speech and internal failures take the EC8 path.
- An over-long answer is cut at a word boundary and saved, not refused.
- A candidate who leaves after submitting still gets that turn saved.
- After completion in U8b2a the agent speaks the closing text and stays until the candidate leaves. Leaving on its
  own and the screen landing on feedback is U8b2b.

## Out of Scope
- **U8b2b**: the repeat request, the agent leaving after completion and the screen landing on feedback, per-turn
  latency stages, cost per minute, and the free-tier check.
- **U8c**: barge-in tuning and saving the interrupted part, tuning the silence, clarification and "wait", and the
  old voice flow as a fallback.
- Speaking from the first checked sentence, and write starting before decide ends: they change the turn and its
  evals.
- Hosting the worker, self-hosted LiveKit, a second speech vendor, LiveKit fallback adapters, and an "end early"
  route (Leave stays a pause).

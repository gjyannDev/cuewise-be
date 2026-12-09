# Feature: U8b2b — Repeat, finish on feedback, measure

## Problem
U8b2a made the live interviewer run and save a whole interview by voice, and its live run left four gaps:
- **The call never reaches feedback.** After the last turn the interview is `completed` and every turn is saved, but the
  agent says the closing text and stays, and the call screen is never told the interview is over. The typed flow learns
  the end from the stream's last event; the live call has no such signal (U8b2a learnings, section 9).
- **"Can you repeat that?" is saved as an answer** and the interview moves on, because the turn has no repeat action.
- **Two client faults:** leaving while the agent speaks shows `DataStreamError: Room disconnected in the middle of
  receiving data` in the Next.js dev overlay, and one join was seen asking for a token twice (15:01:33 in U8b2a retest
  4), which dispatches a spare agent that waits 20 s and leaves (U8b2a review finding R1).
- **Latency and cost are unknown for the real flow.** Decide calls of 5 to 9 s and writes up to 8 s were seen live, but
  nothing is measured per stage, and the cost per minute and the LiveKit free-tier limits are not known.

## Goal
Finishing a live interview lands the candidate on that interview's feedback page. A short repeat request makes the agent
speak the current question again word for word, with nothing saved. Leaving the call raises no client error, and one
join asks for one token. The voice turn's latency is measured per stage over at least 20 uninterrupted turns against U8a
Run B, and the cost per conversation minute and the LiveKit Cloud free-tier limits are written down.

## Project Conventions
- Rules consulted: `CLAUDE.md` (repo), `docs/ai-engineering-upgrade-path.md` ("Decided for U8b2", "Decided for U8b2b",
  U8b2b), `docs/features/u8b2a-agent-saved-interview/learnings.md` (sections 7 and 9),
  `docs/features/u8a-livekit-spike/learnings.md` (Run B), `docs/features/u8f-live-call-screen/` (the call screen).
- Constraints they impose:
  - **Layers**: the agent (`app/modules/interviews/agent/`) calls services only; the repeat check belongs to the voice
    turn in `LiveTurnService`, not to the LiveKit adapter. `tests/test_layers.py` keeps `agent/` free of repositories,
    Deepgram plugins and LangChain.
  - **The database is the only source of truth for the end** (decided in `/slice U8b2`): no new event channel, no end
    route. The client learns the end by seeing the agent leave and reading the interview (`GET /interviews/{id}`).
  - **Prompts are data**: the repeat phrases and the repeat lead-in line are data in
    `app/modules/interviews/constants/`, English only, like the other spoken lines.
  - **Privacy**: logs and timing records hold numbers, counts and codes only, never what was said. The worker runs at
    INFO for measurement runs, because LiveKit's DEBUG logs print transcripts (`lk.pii.*`).
  - **The text turn is untouched**: no prompt, model, retrieval or text-turn change, so no eval run (roadmap, U8b2
    "Baseline"). If one becomes needed, the interviewer evals run against `docs/evals/baselines.md`.
  - **Client (`cuewise-fe`)**: LiveKit imports stay confined to `LiveCall.tsx` and `use-live-room.ts` (ESLint rule);
    the call's rules stay in the pure reducer `reduceLiveCall` (`live.utils.ts`) with injected collaborators, tested
    without LiveKit.
  - **Tests**: speech, LLM and room are faked (`tests/fakes/`). Latency, cost and the end-to-feedback check are the
    maintainer's live run; Claude does not launch real-model runs.
  - **Dependencies**: none new.
  - **Commits**: none; the maintainer commits.

### What the code already shows (graphify + reads)
- `InterviewCall._after_turn` (`interviews_agent_call.py`) sets `_State.completed` and speaks the closing text, then
  does nothing more: the agent stays until the candidate leaves.
- After a saved turn the call's `question_text` is set to the spoken text, which is the reaction **plus** the next
  question (`_after_save` in `interviews_live_turn_service.py`). A word-for-word repeat must use the question alone.
- `voice_turn` yields `Acknowledge` first, then exactly one closing event. A repeat yields neither: no "Got it." before
  the repeated question.
- `_outage` speaks the fixed line and calls `_leave` at once, even while a turn task is still saving; `on_disconnect`
  already waits up to `turn_drain_seconds` for a running turn. U8b2a learnings, section 9: "the outage path leaves the
  room before a running turn is saved".
- Client: `reduceLiveCall` has no "agent left" event. `use-live-room.ts` listens for `ParticipantConnected` (agents
  only) and `Disconnected`, not for a participant leaving. `agentJoined` fires for any agent, including a predecessor
  still in the room at a rejoin.
- Client: the typed flow ends on `InterviewClosingCard` with `feedbackStartRoute(session.id)`; that route is where
  "the feedback page" sends the candidate here too.
- Client: `LiveCall.tsx` joins in a mount effect, and `useLiveCall`'s layout-effect cleanup dispatches `leave`; the
  reducer ignores events from an older attempt. Why a second token request happened once is not established. Seen
  0.3 s after the previous agent left the room.
- LiveKit Agents 1.9.1 keeps per-turn latency on the assistant message's `metrics` (`e2e_latency`, `tts_node_ttfb`);
  `MetricsCollectedEvent` is deprecated (U8a learnings, section 7).

## User Flow
1. The candidate is in a live call and answers the last question. The agent says "Got it." (the acknowledgement), the
   turn is saved, and the interview is `completed`.
2. The agent speaks the saved closing text, waits for it to finish, and leaves the room.
3. The call screen sees the interviewer leave, reads the interview, finds it `completed`, and opens that interview's
   feedback page.
4. Earlier in the call, the candidate says "Sorry, can you repeat that?". The agent speaks the current question again,
   word for word after "Sure.", and keeps listening for the answer. Nothing is saved.
5. If the candidate presses Leave at any point, the call closes with no error. If the interview is already `completed`
   (they left during the closing text), they land on its feedback page; otherwise they are back on the interview page
   with the interview still in progress.
6. After the run, the maintainer runs a summary command over the per-turn timing records and writes the latency, cost
   and free-tier numbers into the slice's learnings.

## Requirements

### Functional
- **R1 End of the interview (agent):** when a turn completes the interview, the agent speaks the closing text, waits
  until it has finished playing (or was interrupted), then leaves the room. This also holds when the completion came
  through `QuestionMoved` (the interview was finished elsewhere).
- **R2 Leave only after the save:** on every path where the agent leaves on its own (completion, outage), a turn that is
  still running is given up to `turn_drain_seconds` to finish saving before the agent leaves, as on the candidate's
  leave. The outage line is still spoken first when speech works.
- **R3 End of the interview (client):** when the last agent in the room leaves while the call is in progress, the call
  screen reads the interview:
  - `completed` → opens that interview's feedback page (`feedbackStartRoute`, which starts generating on arrival)
  - still in progress → waits for an agent with the existing agent timer (an agent may still be on its way, e.g. at a
    quick rejoin); an agent that joins resumes the call, and none ends the call with the existing "no agent" message
    and Rejoin
  - the read fails → the call ends with the existing call-ended message and Rejoin.
- **R4 Leave on a completed interview:** when the candidate presses Leave and the interview turns out to be `completed`,
  they land on its feedback page instead of the lobby.
- **R5 Repeat request:** before `stream_answer`, the voice turn checks the gathered text. After lowercasing and stripping
  punctuation, text of at most 8 words that contains a phrase from the repeat list yields a new `RepeatRequested` event
  with the current question's text. The agent speaks the fixed lead-in "Sure." and that question word for word.
  No acknowledgement, no LLM call, nothing saved, the interview stays on the same question, and only a count is logged.
  - "The current question" is the question alone, as saved, never the reaction spoken before it; after a follow-up it is
    the follow-up.
  - The repeated question is a new question line for the call's rules: the early-speech window and answer gathering
    start again from it.
  - Text longer than 8 words, or short text with no listed phrase, is an answer and goes to decide as today.
  - "Contains" rather than "equals" is chosen on purpose: a false repeat costs one repeated question, while a missed one
    saves "can you repeat that?" as an answer and moves the interview on.
- **R6 No client error on disconnect:** a room disconnect while the agent streams a line (the candidate's Leave, the
  agent leaving, a dropped connection) raises no uncaught error and shows no Next.js error overlay; the captions simply
  stop.
- **R7 One token per join:** each join (first join, retry, Rejoin) makes exactly one live-token request, including under
  React's development Strict Mode. The cause of the second request seen live is found in the plan; the requirement is
  the outcome.
- **R8 Timing records:** the worker writes one record per turn with numbers only: stage timestamps and durations in ms,
  and flags (interrupted, repeat, outage, completed). Stages, from the candidate's side:
  end of speech → STT final → answer submitted (end of the gathering silence) → acknowledgement first audio, and
  submitted → decide → write → save (`TurnSaved`) → question first audio.
- **R9 Summary:** a command turns the timing records into p50 and p90 per stage, counting the turns it measured and the
  ones it left out (interrupted, repeats, outages, turns without an acknowledgement), in the shape of U8a's summary so
  the two compare stage by stage.
- **R10 Measurement write-up** (maintainer's live run, written in the learnings):
  - over at least 20 uninterrupted turns: p50 and p90 of acknowledgement audio and question audio, measured from
    submission, and also from the end of speech (what the candidate feels, which includes the gathering silence), each
    next to U8a Run B (end to end p50 3410 ms / p90 5301 ms), with the stage breakdown
  - target: acknowledgement p50 ≤ 1.5 s from submission. Missed → the number and its cause are written down and tuning
    moves to U8c; it does not block the slice
  - cost per conversation minute across STT, LLM, TTS and LiveKit, as usage counts times each vendor's list price,
    with the date the prices were read
  - the LiveKit Cloud free-tier limits, read from the LiveKit docs.

### Non-Functional
- The repeated question starts playing within about 1 s of the answer being submitted (no LLM, no DB write).
  (Estimate, checked in the live run, not a test.)
- The feedback page opens within about 10 s of the closing text ending (the job takes 2 to 5 s to leave, U8b2a
  learnings). (Estimate, checked live.)
- Timing records and logs never contain what the candidate or the agent said.
- No new setting unless the plan needs one; if it does, it goes in `LiveAgentSettings` with `.env.example` in step.

## UX Requirements
- No new screen. The end of the call reuses the existing feedback page, and the waiting, no-agent and call-ended states
  reuse U8f's existing messages and Rejoin.
- While the client reads the interview after the agent leaves, the call screen keeps its current look (no flash of an
  error).
- The repeat lead-in is "Sure." (decided in grilling).

## Constraints
- LiveKit Agents 1.9.1 (Python) and `livekit-client` / `@livekit/components-react` as installed; answers about their APIs
  come from the installed source or the LiveKit docs, not memory.
- Live measurement needs headphones (echo, U8b2a learnings) and the same setup as Run B: the same LLM model and a
  job-description-only interview.
- Code spans two repos: `cuewise-be` (agent, voice turn, timing, summary) and `cuewise-fe` (end of call, the two fixes).
  The docs stay in `cuewise-be/docs/features/u8b2b-repeat-finish-measure/`.

## Blockers
- None blocking the spec. Assumptions to verify in the plan:
  - (assumption — verify) `livekit-client` reports a remote agent leaving (`RoomEvent.ParticipantDisconnected` with
    `isAgent`), including when the agent's job ends rather than calling disconnect.
  - (assumption — verify) the `DataStreamError` comes from LiveKit's text-stream reader inside `useTranscriptions`, so
    the fix may need more than a catch in our own code.
  - (assumption — verify) the second token request comes from the join effect running twice (Strict Mode) or from the
    rejoin path; the plan finds the cause before fixing it.
  - (assumption — verify) where LiveKit 1.9.1 exposes the stage times we need (the message `metrics`, our own clock, or
    both).

## Edge Cases
- **EC1:** the candidate says "Can you repeat the question?" (short, a listed phrase) → the agent speaks the lead-in and
  the current question word for word; no acknowledgement, no LLM call, nothing saved, the interview stays on the same
  question, a repeat count is logged.
- **EC2:** a repeat right after a follow-up → the follow-up is repeated, not the main question.
- **EC3:** a repeat right after the agent spoke "reaction + next question" → only the question is repeated, without the
  reaction.
- **EC4:** "I would repeat the same approach because it scaled well for us" (more than 8 words) → an answer; goes to
  decide as today.
- **EC5:** "No." or "Yes, I did." (short, no listed phrase) → an answer, as today.
- **EC6:** "Sorry, could you say that again please?" (short, contains a listed phrase among other words) → a repeat.
- **EC7:** the candidate asks for a repeat several times in a row → each one repeats the question; no limit; nothing is
  ever saved.
- **EC8:** a repeat phrase said within the early-speech window after a question line starts → dropped like any early
  speech (no repeat, no answer).
- **EC9:** the candidate starts answering during the repeated question → gathered as the answer, the same as speech
  during the original question.
- **EC10:** a turn completes the interview → closing text spoken to the end, then the agent leaves; the client reads
  `completed` and opens the feedback page.
- **EC11:** the candidate speaks over the closing text → the closing may be cut short, the agent still leaves, and the
  candidate still lands on feedback.
- **EC12:** the candidate presses Leave during the closing text → the call closes with no error and they land on the
  feedback page (the interview is `completed`).
- **EC13:** the candidate presses Leave mid-interview → as today: the call closes, the interview stays in progress, back
  on the interview page.
- **EC14:** an outage (speech or LLM) while a turn is saving → the outage line is spoken, the agent waits up to
  `turn_drain_seconds` for the save, then leaves. The client reads the interview: `completed` → feedback; in progress →
  waits for an agent, then the "no agent" message with Rejoin.
- **EC15:** at a quick rejoin, the previous agent leaves while the new one is in the room → nothing changes for the
  candidate: the call goes on.
- **EC16:** at a quick rejoin, the previous agent leaves before the new one has joined → the client reads an in-progress
  interview and waits for an agent with the existing timer; the new agent arrives and the call goes on.
- **EC17:** reading the interview fails after the agent left → the call ends with the call-ended message and Rejoin;
  a Rejoin on a completed interview gets the existing 409 path (resync).
- **EC18:** the agent leaves while the client is reconnecting → after reconnecting with no agent in the room, the client
  reads the interview and follows R3.
- **EC19:** the room disconnects while a caption line is streaming (Leave, the agent leaving, a network drop) → no
  uncaught `DataStreamError`, no dev overlay; the captions stop.
- **EC20:** one Join (also under Strict Mode in development) → exactly one live-token request; a double click on Rejoin
  → one request.
- **EC21:** a turn that was interrupted, repeated, failed, or had no acknowledgement audio → its record is kept but left
  out of p50/p90, and the summary says how many were left out and why.
- **EC22:** fewer than 20 uninterrupted turns in the live run → the summary shows the count; more interviews are run
  until 20 are reached before the numbers go into the learnings.

## Acceptance Criteria
- [ ] **AC1:** a test shows the agent, after the turn that completes the interview (through `SpeakAfterSave` or
  `QuestionMoved`), speaks the closing text, waits for it to end, and then leaves the room once (EC10, EC11).
- [ ] **AC2:** a test shows the agent, on the outage path with a turn still saving, speaks the outage line and leaves
  only after that turn finished, or after `turn_drain_seconds` if it never does (EC14).
- [ ] **AC3:** client reducer tests show: the last agent leaving with the interview `completed` opens the feedback page;
  in progress → back to waiting for an agent with the agent timer, and an agent joining resumes the call; a failed read
  → the call-ended message with Rejoin (EC10, EC14, EC16, EC17).
- [ ] **AC4:** a client test shows an agent leaving while another agent is still in the room changes nothing (EC15).
- [ ] **AC5:** a client test shows Leave on an interview that is `completed` lands on the feedback page, and Leave on
  one in progress returns to the interview page as today (EC12, EC13).
- [ ] **AC6:** tests show a short listed phrase yields `RepeatRequested` with the current question alone: no
  `Acknowledge`, no LLM call (the fake records none), nothing saved, the interview on the same question, and a repeat
  count in the logs with no text (EC1, EC3, EC6, EC7).
- [ ] **AC7:** a test shows a repeat after a follow-up repeats the follow-up (EC2).
- [ ] **AC8:** tests show text over 8 words containing "repeat", and short text with no listed phrase, go to decide as
  answers (EC4, EC5).
- [ ] **AC9:** tests show the repeated question restarts the early-speech window and answer gathering: early speech is
  dropped, later speech is gathered as the answer (EC8, EC9).
- [ ] **AC10:** a client test shows a disconnect while a caption stream is open raises no uncaught error (EC19).
- [ ] **AC11:** a client test shows one join, also when the join effect runs twice as in Strict Mode, makes exactly one
  token request (EC20); in the live run's worker log no spare agent leaves with `live_agent_left other_interviewer` on
  a normal join.
- [ ] **AC12:** a test shows each turn writes one timing record with the R8 stages and flags and no text field; a test
  of the summary command over fixture records gives p50/p90 per stage and the measured and left-out counts (EC21).
- [ ] **AC13:** live (maintainer): finishing a live interview lands on that interview's feedback page, and the feedback
  loads.
- [ ] **AC14:** live (maintainer): the learnings hold, over at least 20 uninterrupted turns, p50 and p90 of
  acknowledgement and question audio from submission and from end of speech, the stage breakdown, the comparison with
  U8a Run B, and the verdict on the 1.5 s acknowledgement target (with its cause if missed) (EC22).
- [ ] **AC15:** the learnings hold the cost per conversation minute (STT, LLM, TTS, LiveKit) with the prices and the
  date they were read, and the LiveKit Cloud free-tier limits.
- [ ] **AC16:** `uv run pytest` and `uv run --with ruff ruff check app tests` pass in `cuewise-be` (including
  `tests/test_layers.py`); the `cuewise-fe` tests, lint, `tsc` and build pass.

## Out of Scope
- Tuning a missed latency target, the answer-gathering silence, barge-in, echo handling and turn-taking: U8c, so this
  slice measures before anything is tuned.
- Rewording a repeated question, clarification requests ("what do you mean by...?") and "give me a moment": U8c; only a
  plain repeat is here.
- A new end-of-interview event channel, data message, RPC or end route: the database decides (U8b2 decision).
- An "end the interview early" route: Leave stays a pause.
- The Deepgram and Gemini free tiers: only LiveKit Cloud's limits are checked (roadmap).
- Speaking from the first checked sentence, starting write before decide ends, LiveKit's fallback adapters, the old
  voice flow as the fallback (U8c), hosting the worker anywhere but a local `uv run`.
- Repeat phrases in other languages: the interview is English only.
- Any prompt, model, retrieval or text-turn change (no eval run).

## Decided in grilling (2026-12-08, the maintainer)
Written as defaults by `/feature U8b2b`, then grilled and confirmed the same day.
- **Repeat matching (R5, EC7):** at most 8 words that **contain** a listed phrase, not an exact match: a false repeat
  costs one repeated question, a missed one saves the request as an answer and moves the interview on. No limit on
  repeats in a row and no special line for a third one; no acknowledgement before a repeat.
- **Repeat lead-in (R5):** "Sure.", then the question word for word. Kept as data next to the other spoken lines.
- **Where completion lands (R3, R4):** straight to the feedback page (`feedbackStartRoute`), not the closing card; Leave
  on a completed interview goes there too. `feedbackStartRoute` carries `?start=1`, so the page starts generating
  feedback on arrival (one-shot, removed once read), exactly what the typed flow's "Get feedback" button does one click
  later.
- **Agent leaves an in-progress interview (R3, EC14, EC16):** the client goes back to waiting for an agent with the
  existing 15 s agent timer, not "call ended" at once, so a quick rejoin and an outage share one path. A false "call
  ended" is worse than a slow one; shortening the wait is a one-constant change if the live run finds it slow.
- **Latency target origin (R10):** acknowledgement p50 ≤ 1.5 s measured from submission. The end-of-speech figure,
  which includes the 2.0 s gathering silence, is reported next to it but not targeted; the silence is U8c's to tune.

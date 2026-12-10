# Feature: U8c2 — Barge-in

## Problem
In a live interview the candidate can already speak over the interviewer. LiveKit stops the question
(`LIVE_AGENT_INTERRUPTION_MIN_WORDS=1`), and that speech becomes the start of the next answer. But nobody can see how often it
happens. The worker log has a per-turn `interrupted` flag that mixes two things: speech discarded during a turn, and a
question cut short. U8a's 60 to 67% "interrupted" came from yet another measure, the spike's per-turn flag, which
included echo from speakers. So there is no number that answers "how often do candidates cut a question short?". The call
screen also doesn't tell the candidate that headphones are required, although the app relies on them: there is no echo
handling of our own (decided 2026-12-09).

## Goal
- Each call's usage line records how many question lines were spoken and how many the candidate cut short. The live
  summary prints the interrupted share over the calls it reads. Numbers only, no text, no database change.
- The live call entry tells the candidate, before joining, that headphones are required.

## Project Conventions
- Rules consulted: `cuewise-be/CLAUDE.md` (layers, logging without PII, tests, the AI guidelines),
  `docs/ai-engineering-upgrade-path.md` (U8c rules, the U8c2 section hardened 2026-12-10 by `/slice U8c2`), and the
  maintainer's memory notes (numbers only in learnings, the maintainer runs live calls).
- Constraints they put on this feature:
  - The agent folder (`app/modules/interviews/agent/`) stays a thin adapter. It may import `livekit.agents`, services,
    schemas, constants and utils, and never a repository, LangChain or a vendor SDK. The count lives in the call
    (`InterviewCall`), which already owns `counts()`.
  - Logs carry counts only, never what was said (privacy rule; the U8b2b/U8c1 usage line is numbers-only).
  - The report under `tooling/reports/` reads the log. A feature never imports another feature's `tooling/`.
  - Unit tests use the existing fakes (fake speaker, fake turns), with no real LiveKit or Deepgram call. Live runs are
    opt-in and done by the maintainer.
  - Not an AI change (no prompt, model or retrieval change), so no eval run or baseline comparison is needed.
  - Client code is in `cuewise-fe` (Next.js); its docs live here, as for U8f.

### What the code already shows (graphify, reads)
- `Played.interrupted` is returned by `SessionSpeaker.say` (`agent/interviews_agent_livekit.py`) from LiveKit's
  `SpeechHandle.interrupted`.
- `InterviewCall._speak` sets `_line_cut_short` when the line of the current question epoch was interrupted. Question
  lines are spoken in `start()` (the first question, after the opening line) and in `_after_turn`: `SpeakAfterSave` /
  `QuestionMoved` (the reaction plus the question, or the closing line when `completed`), and `RepeatRequested` (the lead-in
  `LIVE_REPEAT_LEAD_IN`, then the question again).
- `InterviewCall.counts()` already feeds `live_call_usage` with `wait_phrases`, `repeat_restarts` and `discarded_speech`.
  `TurnTakingCounts` in `tooling/reports/interviews_live_summary.py` sums them, and a call logged before a field existed adds 0.
- `repeat_restarts` counts a question line a repeat stopped or found already cut short (U8c1 review R5).
- The per-turn `live_turn_timing.interrupted` stays as it is: it decides which turns the latency table leaves out.
- `cuewise-fe`: there is no headphones copy yet. "Join live" is rendered in
  `src/modules/interviews/components/room/InterviewLobby.tsx` (only when `live` is offered), with its label in
  `src/modules/interviews/constants.ts` (`LIVE_JOIN_LABEL`). Its test is
  `tests/modules/interviews/components/room/InterviewLobby.test.tsx`.

## User Flow
1. In the interview lobby, next to "Join live", the candidate reads that headphones are required for the live call.
2. They join. The interviewer asks a question. The candidate starts talking before it ends, and the interviewer stops
   (LiveKit). Their speech is gathered as the answer, as today.
3. When the call ends, the worker's `live_call_usage` line holds `questions_spoken` and `questions_interrupted`.
4. The maintainer runs the live summary and reads "interrupted questions X of Y (Z%)" next to the U8c1 counts.

## Requirements

### Functional
- **FR1: Questions spoken.** Each question line the agent starts speaking adds 1 to `questions_spoken`. A question line is:
  the first question after the opening line, the line spoken after a turn (`SpeakAfterSave`: the reaction plus the next
  question; `QuestionMoved`: the current question after a lost race), and the question a repeat speaks again. These are not question lines
  and are never counted: the opening line, the acknowledgement, the repeat lead-in ("Sure."), the closing line of a
  completed interview, and the outage line.
- **FR2: Questions interrupted.** A question line counts in `questions_interrupted` once when it ended cut short by the
  candidate: LiveKit reports it interrupted, or a repeat request stopped it while it played. A line counts once, however
  many times it is reported or stopped.
- **FR3: Overlap with repeat restarts.** `repeat_restarts` is unchanged. A line cut short and then repeated adds 1 to
  each count, on purpose. The summary's line says that the two can overlap.
- **FR4: The usage line.** `live_call_usage` gets the two new fields through `InterviewCall.counts()`, next to the U8c1
  counts. No new log event.
- **FR5: The live summary.** `TurnTakingCounts` sums the two fields over the calls read. The turn-taking block prints
  "interrupted questions X of Y (Z%)", or "n/a" when Y is 0. A call logged before the fields existed adds 0 to both.
- **FR6: The headphones line (`cuewise-fe`).** Wherever "Join live" is offered in the lobby, a short line next to it says
  headphones are required for the live call, because the interviewer can hear the speakers. It is hidden when "Join live"
  is not offered. The copy is a constant next to `LIVE_JOIN_LABEL`.

### Non-Functional
- The counts add no I/O and no awaits to the speech path: they are in-memory increments.
- Privacy: only integers reach the log. No question or answer text, no transcript.

## UX Requirements
- The headphones line is plain text, always visible (not a tooltip), and linked to the button with
  `aria-describedby` so screen readers read it with "Join live".
- Its style matches the lobby's other helper text. No new component and no icon required.
- No barge-in indicator in the call screen (out of scope).

## Constraints
- LiveKit Agents 1.9.1, as installed. What counts as "interrupted" is what `SpeechHandle.interrupted` reports.
- The live summary must still read U8b2b and U8c1 logs without these fields.
- The live headphones check is deferred (2026-12-10). This feature ships without a live number.

## Blockers
- None. The defaults below were chosen without asking (the maintainer's rule for `/feature`) and are open to change at
  review:
  - D1: a question stopped by a repeat request counts as interrupted (EC3).
  - D2: a line ended by the call ending (the candidate leaves, an outage) is spoken but not interrupted (EC6).
  - D3: the headphones copy is "Headphones required: the interviewer can hear your speakers." (FR6).
  - D4: the closing line of a completed interview is not a question line (FR1).

## Edge Cases
- **EC1:** the candidate speaks over a question and LiveKit stops it -> `questions_spoken` +1, `questions_interrupted` +1;
  the speech is gathered as today.
- **EC2:** speech over a question inside the early-speech window: LiveKit stops the line, and the speech is discarded as
  today -> the line still counts as interrupted (+1), and `discarded_speech` +1 as today.
- **EC3:** a repeat request said over a question that is still playing: the agent stops it, or LiveKit already did ->
  `questions_interrupted` +1 for that line (once, even when both happened), `repeat_restarts` +1 as today, and the
  question spoken again adds 1 to `questions_spoken`.
- **EC4:** a second repeat said over the lead-in "Sure." -> the lead-in is not counted. The question then spoken (by the
  newer line) counts once in `questions_spoken`.
- **EC5:** the reaction plus question line of a turn is cut short during the reaction part -> one interrupted question
  line (the line is counted whole, not split into reaction and question).
- **EC6:** the candidate leaves, or an outage ends the call, while a question plays -> spoken +1, not interrupted.
  (Assumption, verify: LiveKit may report a line cut by the session closing as interrupted. The call's closed state
  decides, not the flag.)
- **EC7:** the speaker fails on a question line (`say` raises) -> nothing counted for it; the outage path runs as today.
- **EC8:** the closing line of a completed interview is cut short -> neither count changes; the agent leaves as today.
- **EC9:** LiveKit resumes a line after a false interruption -> it is not interrupted unless the handle ends interrupted.
  (Assumption, verify in `voice/` of the installed SDK.)
- **EC10:** a log from before U8c2 (no `questions_spoken` / `questions_interrupted`) -> adds 0, and the share prints "n/a"
  when no call has the fields.
- **EC11:** "Join live" not offered (no live call for this interview) -> no headphones line.

## Acceptance Criteria
- [ ] **AC1:** unit tests with the fake speaker: a question reported interrupted raises `questions_interrupted` by 1 and
  `questions_spoken` by 1 (EC1, EC2). One uninterrupted question raises only `questions_spoken`.
- [ ] **AC2:** unit tests: a repeat over a playing question counts that line once in `questions_interrupted`, whether the
  agent stopped it, LiveKit did, or both. `repeat_restarts` still rises as in U8c1, and the repeated question adds 1 to
  `questions_spoken` (EC3, EC4).
- [ ] **AC3:** unit tests: the opening line, the acknowledgement, the lead-in, the closing line and the outage line
  never change either count, even when they are interrupted (FR1, EC8). A line cut by the call ending or a failed `say`
  is not counted as interrupted (EC6, EC7).
- [ ] **AC4:** `live_call_usage` carries `questions_spoken` and `questions_interrupted` as integers (test on
  `counts()` and on the usage line's fields).
- [ ] **AC5:** live summary tests: the two fields are summed over the calls, the turn-taking block prints "interrupted
  questions X of Y (Z%)", and old lines add 0 with the share "n/a" when Y is 0 (EC10).
- [ ] **AC6:** client test (`cuewise-fe`, `InterviewLobby.test.tsx`): with `live` offered, the headphones line is shown
  and is the button's accessible description. Without `live` it is absent (EC11).
- [ ] **AC7:** the full backend suite and ruff pass. The client's tests, lint and type check pass.

## Out of Scope
- **The live headphones check** (10 turns, noise-cancelling headset, quiet room): deferred on 2026-12-10, because no such
  headset or room is available and U8f's check without them was inconclusive. It stays a carry-over in the roadmap.
- **U8c1's AC8 with a real voice**: left open in U8c1 (decided 2026-12-10).
- **Echo handling or speaker support**: headphones are required.
- **Tuning LiveKit's interruption options** (min words, false-interruption resume): no evidence yet that they need it.
- **Saving interrupted text, or any database change**: the question is saved before it is spoken, so nothing is lost.
- **A barge-in indicator in the call screen**, and changes to the per-turn `interrupted` flag or the latency table.
- **The fallback to the old voice flow**: U8c3.

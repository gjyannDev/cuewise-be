# Feature: AFP1 Drill in the live call

## Problem
A candidate who practises an answer format (AF4a backend, AF4b page) can only do it by recording and sending answers in
Join now. The live voice call, which is closer to a real interview, refuses a drill (the live token answers 409
`DRILL_SESSION`). A candidate who wants to practise a format out loud, with a retry, has no way to do it.

## Goal
A drill runs end to end in the live call: the agent asks each drill question, says AF4a's fixed tip after each answer,
lets the candidate retry or move on by voice, and ends on the drill summary. The call screen shows the breakdown, as
in AF4b. A drill turn's spoken tip arrives within the bar set by the roadmap (see Blockers).

## Project Conventions
- Rule files consulted: `cuewise-be/CLAUDE.md`, `docs/interview-answer-formats-roadmap.md` (rules section and the
  hardened AFP1 slice, 2026-12-20), memory (defaults over confirmation questions, user runs evals, interview metrics).
- Constraints those rules impose on this feature:
  - Layers: route → controller → service → repository. The agent (`app/modules/interviews/agent/`) may import
    `livekit.agents`/`livekit.rtc`, services, dependency builders, schemas, constants and utils; never a repository, a
    Deepgram plugin, LangChain or another vendor SDK.
  - Spoken lines and phrase lists are fixed text in `constants/` (data, not inline strings); no model-written speech.
  - Answers are untrusted personal data: never logged raw; the timing log carries numbers, flags and codes only.
  - No eval: no prompt, rubric, model or `ai/` change (the marking call is AF4a's, unchanged). If any spoken line were
    model-written, the baseline rule would apply.
  - Client code lives in `cuewise-fe`; this spec and its learnings live here.
  - Never run migrations; none is expected (no new column).

## Existing code this builds on (checked 2026-12-20)
- `LiveService.issue_token` calls `refuse_drill` (`services/interviews_live_service.py:47`); the realistic answer and
  feedback paths call it too (`interviews_answer_service.py:205`, `interviews_feedback_service.py:149`).
- `LiveTurnService.open_call` has no drill check; `voice_turn` runs the realistic path, which reaches `prepare_answer`
  and its `refuse_drill`, so a drill today would end in an outage line.
- `DrillService.attempt` returns `AttemptResult` (type, attempt number, attempts left, `marked`, parts, tip, previous
  parts); `DrillService.next` returns `DrillState` (`current_question` None once completed); 3 attempts max, 3
  questions, `next` needs one attempt first.
- The agent's `InterviewCall` speaks an instant acknowledgement, then the turn's closing event (`SpeakAfterSave`,
  `QuestionMoved`, `RepeatRequested`, `Outage`), and logs `live_turn_timing` per turn (stage times in ms).
- `LIVE_REPEAT_PHRASES` and `LIVE_REPEAT_MAX_WORDS = 8` in `constants/interviews_constants.py:613`.
- Client: `LiveCall.tsx` takes the session and closes to the lobby or feedback; AF4b's `DrillResultPanel`,
  `DrillSummary` and `FormatHintCard` exist in `cuewise-fe/src/modules/interviews/components/room/`.

## User Flow
1. The candidate starts a drill (AF4b setup) and reaches the drill lobby, which now offers the live call beside Join now.
2. They join the live call. The agent opens and speaks the drill's current question.
3. They answer out loud. The agent says its instant acknowledgement, the answer is marked (AF4a), and the agent speaks
   the tip, then asks "Try again, or next question?". The call screen shows the parts, the tip and the attempts left.
4. They say "try again" (or start a longer answer): the agent listens for a new attempt. On a retry the screen shows
   each part's change (before/after).
5. They say "next": the agent speaks the next question. After a third attempt the agent moves on by itself.
6. After the last question the agent says a fixed closing line and leaves; the screen opens the drill summary.

## Requirements

### Functional
- **F1 Entry:** the drill lobby offers the live call; the live token is issued for an in-progress drill the user owns.
  Realistic answer and feedback paths keep refusing drills (409 `DRILL_SESSION`).
- **F2 Drill turn:** in a drill call, a submitted answer is stored as a drill attempt through `DrillService.attempt`
  (same marking, same storage, same 3-attempt cap as AF4a); the realistic decide/write path is never run.
- **F3 What is spoken:** after a marked attempt, AF4a's tip as stored, then the choice line. No tip (all parts present,
  no lens tip) → a fixed "every part was there" line, then the choice line. An unmarked attempt → a fixed "I couldn't
  check that one" line, then the choice line (it still counts toward the 3). The breakdown is never spoken.
- **F4 Retry or next by voice:** while the current question has at least one attempt, a reply of at most
  `LIVE_REPEAT_MAX_WORDS` words is checked against, in order: a new retry phrase list (→ a fixed "go ahead" line, then
  listening for the attempt), a new next phrase list (→ `DrillService.next`, then the next question spoken), then
  `LIVE_REPEAT_PHRASES` (→ the question repeated). Any other reply is a new attempt.
- **F5 Auto move:** after the third attempt, the agent speaks the tip and a fixed "let's move on" line, then calls
  `next` and speaks the next question (or completes).
- **F6 End:** `next` past the last question completes the drill; the agent speaks a fixed closing line and leaves; the
  client opens the drill summary (never the feedback page).
- **F7 Call screen:** during a drill call the screen shows the current question's format card (AF3a/AF4b, same toggle),
  the result of the latest attempt (parts, tip, attempts left) and, on a retry, the before/after of parts, read from
  `GET /{id}/drill` after each turn.
- **F8 Fixed text:** every new spoken line and both phrase lists live in `constants/`.

### Non-Functional
- **Latency:** each drill turn logs its stages (ms only): speech end to acknowledgement audio, the marking time, and
  speech end to tip audio. The instant acknowledgement plays before marking finishes.
- **Cost:** no new model call; a drill is still capped at 9 marking calls and one active session per user. The route's
  drill limiter does not apply to the agent (it calls the service); the live token's own limit and the call caps do.
- **Privacy:** no answer text, tip text or transcript in logs; the live call screen gets no answer text from the drill
  API.
- **Resilience:** a failed or timed-out marking never loses the attempt (stored unmarked, AF4a) and never drops the
  call; an exception in a drill turn takes the existing outage path.

## UX Requirements
- The live call button in the drill lobby follows the realistic lobby's states (mic check, joining, refusals).
- The result panel and summary are AF4b's components, reused; captions and the transcript panel work as in a realistic
  call. The previous answer's text is not shown in the live before/after (default: the transcript panel already holds
  what was said; the drill API never returns answer text).
- A refused join (e.g. the drill completed in another tab) shows the existing refusal message.

## Constraints
- Python and LiveKit Agents versions as in the project; no new dependency.
- The agent never imports a repository; it reaches drills through `DrillService`.
- Hand runs need AF4a's migration `d6a2f8b31e75` on Neon (maintainer) and a running worker on LiveKit Cloud or `dev`.

## Blockers
- **AF4a's marking latency is not yet measured** (open with the maintainer, 2026-12-20): p50 and p90 of the
  `drill-attempt` Langfuse traces from two hand-run drills. The bar is **p90 at or under 5301 ms** (U8a Run B p90). If
  the p90 is over the bar, stop before `/create-plan` and go back to the maintainer.
- AF4a's migration `d6a2f8b31e75` is not yet run on Neon (maintainer); needed for hand runs, not for tests.

## Edge Cases
- **EC1:** a "next" phrase as the first reply to a question (no attempt yet) -> not a move: a fixed "give it one try
  first" line, still listening for the answer (default; `next` before an attempt is AF4a's 409).
- **EC2:** a retry phrase with no attempt yet -> treated as a request to start: the "go ahead" line, still listening
  (default).
- **EC3:** "one more time" / "say it again" after an attempt -> retry wins (retry list is checked first); before any
  attempt -> the question is repeated (`LIVE_REPEAT_PHRASES`).
- **EC4:** "repeat the question" after an attempt -> the question is repeated, no attempt stored.
- **EC5:** a long reply after the choice line -> stored as a new attempt (counts toward the 3).
- **EC6:** a retry phrase after the third attempt -> cannot happen in flow (the agent already moved on); if a reply
  reaches the attempt path with no attempts left, the agent moves on without storing (default; never a crash).
- **EC7:** marking fails or times out -> attempt stored unmarked, the "couldn't check" line, the choice line; counts
  toward the 3.
- **EC8:** the same drill answered in Join now in another tab while the call runs (question no longer current) -> the
  agent speaks the drill's current question (as `QuestionMoved`), nothing stored for the stale answer; if completed,
  the closing line and leave.
- **EC9:** the candidate leaves and rejoins mid-drill -> the agent opens on the current question and speaks it; replies
  follow F4 (an attempt already stored still allows retry/next phrases).
- **EC10:** live token for a completed drill -> refused as for a completed interview (existing `not_in_progress`).
- **EC11:** live token for another user's drill -> 404, as today.
- **EC12:** an exception in the drill turn or TTS failure -> the existing outage line; the stored attempts stay.
- **EC13:** a realistic interview's live call -> unchanged behavior (regression).
- **EC14:** the candidate speaks over the tip or the choice line -> handled like speech over a question today (the line
  stops, the speech is the next reply, checked by F4).

## Acceptance Criteria
- [ ] **AC1:** the live token route issues a token for the owner's in-progress drill (test); realistic answer and
  feedback on a drill still answer 409 `DRILL_SESSION` (test).
- [ ] **AC2:** a drill voice turn stores a drill attempt through `DrillService` and never runs the realistic
  decide/write path (test with fakes).
- [ ] **AC3:** after a marked attempt the agent speaks the stored tip, then the choice line; with no tip, the fixed
  "every part" line, then the choice line (test).
- [ ] **AC4:** an unmarked attempt speaks the fixed "couldn't check" line and the choice line, and counts toward the 3
  (test).
- [ ] **AC5:** after an attempt, a short retry phrase leads to the "go ahead" line and the next answer is a new attempt;
  a short next phrase calls `next` and speaks the next question (tests).
- [ ] **AC6:** retry phrases take precedence over `LIVE_REPEAT_PHRASES`; "repeat the question" repeats without storing
  (tests for EC3, EC4).
- [ ] **AC7:** a reply longer than `LIVE_REPEAT_MAX_WORDS` after the choice line is stored as an attempt (test).
- [ ] **AC8:** after the third attempt the agent speaks the tip and the move-on line and moves to the next question
  without a reply (test).
- [ ] **AC9:** after the last question the drill is completed, the closing line is spoken and the agent leaves (test);
  the client opens the drill summary, not feedback (client test).
- [ ] **AC10:** every edge case EC1–EC14 has a test with its expected outcome (backend or client as it fits).
- [ ] **AC11:** the drill lobby shows the live call option; the call screen shows the format card, the latest result
  and the before/after after each turn (client tests).
- [ ] **AC12:** each drill turn logs `live_turn_timing` with the marking stage and speech end to tip audio in ms, and
  no text (test on the log fields).
- [ ] **AC13:** AF4a's marking latency (p50, p90) is written to AF4a's learnings and the p90 is at or under 5301 ms.
- [ ] **AC14:** a story drill and a hypothetical drill run by hand in the live call end to end; per-turn latency
  (speech end to tip audio, marking stage) written to `docs/features/afp1-live-drill/learnings.md`.
- [ ] **AC15:** `uv run pytest`, ruff, `npm test`, `npm run lint`, `npx tsc --noEmit` and `npm run build` pass; the
  learnings say why there is no eval.

## Out of Scope
- A different voice or agent per format (roadmap: not included).
- Speaking the breakdown or the missing part names (decided 2026-12-20: tip only).
- Follow-ups in a drill, a new prompt, rubric or model call (no eval needed).
- A setup field for live or text, and any migration (entry is from the drill lobby).
- Changing the drill limiter, the 3x3 caps or the drill length.
- Fixing U8c1's end-of-turn hold for short replies (recorded in learnings only).
- The previous answer's text in the live before/after (the transcript panel has it).
- Running migrations (the maintainer does).

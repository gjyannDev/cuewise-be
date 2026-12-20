# Implementation Plan: AFP1 Drill in the live call

## Overview
Let a drill run in the live voice call: the live token stops refusing drills, the live turn service sends a drill
call's answers to `DrillService` (attempt, next) instead of the realistic decide/write path, the agent speaks fixed
lines (tip, choice, go ahead, move on, closing), and the call screen shows AF4b's result panel and ends on the drill
summary.

## Architecture & Design
The branch lives in `LiveTurnService`: `CallOpened` carries `drill: bool` (from `practice_style`), and `voice_turn`
hands a drill call's text to a private drill turn that classifies the reply (retry / next / repeat / answer, with
precedence depending on whether the current question has an attempt) and returns the **existing** `VoiceEvent` types
(`Acknowledge`, `SpeakAfterSave`, `QuestionMoved`, `RepeatRequested`, `Outage`). The agent (`InterviewCall`) already
speaks those, keeps the call's question for repeats and leaves on `completed`, so it changes only in its timing log.
`LiveUnit` gains a `DrillService` built by the agent's builder (no request, no retrieval: drills only use it in
`start`). The client reuses AF4b's `storedResult` and `DrillResultPanel` (read-only in the call) and the drill query,
which already refreshes when the live call invalidates `interviewKeys.detail(id)`.

## Approaches Considered

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. Branch inside `LiveTurnService.voice_turn` on `CallOpened.drill`, return the existing event types | Agent untouched except logging; one place holds live drill rules; reuses `_moved`, `Outage`, the timing path. `voice_turn` grows a second path. | **Yes**: shortest diff, agent stays free of business rules (CLAUDE.md layers: rules belong in services), ponytail |
| B. A separate `DrillTurnSource` and a per-call source choice in the agent | Cleaner split of files, but duplicates acknowledgement, timing, outage and race handling, and puts a choice in the agent entry point | No: more code, same behavior |
| C. The agent calls the HTTP drill endpoints | Reuses the route limiter, but needs a user token in the worker and an extra network hop per turn | No: the agent already calls services in-process (U8b2a pattern) |

## Spec Requirements -> Implementation
- F1 Entry (token) -> Step 2; (lobby) -> Step 7
- F2 Drill turn through `DrillService` -> Steps 3, 4
- F3 What is spoken -> Steps 1 (lines), 4
- F4 Retry / next / repeat by voice -> Steps 1 (classifier), 5
- F5 Auto move after 3 -> Step 5
- F6 End (closing, leave; client summary) -> Steps 5, 7
- F7 Call screen panel -> Step 7
- F8 Fixed text in `constants/` -> Step 1
- Non-functional latency log -> Steps 4, 6; cost (no limiter, 9-call cap) -> Step 3 note; privacy -> Steps 4, 6;
  resilience -> Steps 4, 5

## Implementation Steps
Checkpoint interval: every 3 steps (large plan, backend then client).

1. **Fixed lines and the reply classifier** — add to `constants/interviews_constants.py`: `DRILL_RETRY_PHRASES`
   (e.g. "try again", "let me try again", "again", "retry", "one more time", "say it again", "another go"),
   `DRILL_NEXT_PHRASES` ("next", "next question", "move on", "skip", "go on"), and lines `DRILL_CHOICE_LINE`
   ("Try again, or next question?"), `DRILL_GO_AHEAD_LINE`, `DRILL_ALL_PARTS_LINE`, `DRILL_UNMARKED_LINE`,
   `DRILL_MOVE_ON_LINE`, `DRILL_TRY_FIRST_LINE`, `DRILL_CLOSING_LINE`. Add a public pure function in
   `utils/interviews_utils.py` (beside `is_repeat_request`, reusing `_plain_words` and `LIVE_REPEAT_MAX_WORDS`) that
   classifies a reply as retry, next, repeat or answer given whether the question has an attempt: with an attempt the
   order is retry, next, repeat; without one it is repeat, retry, next; over the word limit it is always answer.
   `is_repeat_request` stays as is for realistic calls.
   Files: `app/modules/interviews/constants/interviews_constants.py`, `app/modules/interviews/utils/interviews_utils.py`,
   `tests/modules/interviews/utils/test_live_repeat.py` (where the `is_repeat_request` tests live).
   Verify: `uv run pytest tests/modules/interviews/utils -q` + gate commands. Test: first.
   Seam (default, not asked: maintainer prefers defaults; `/review-plan` may overrule): the classifier's public
   signature. Slices: retry after attempt; next after attempt; "one more time" after attempt is retry (EC3);
   "one more time" before attempt is repeat (EC3); "repeat the question" after attempt is repeat (EC4); retry before
   attempt is retry (EC2); next before attempt is next (EC1, the service decides the line); a long reply is answer (EC5).

2. **Live token for drills** — remove `refuse_drill(session)` from `LiveService.issue_token`; keep it in
   `prepare_answer` and the feedback service. Flip AF4a's guard test
   `test_a_live_token_for_a_drill_is_refused_and_nothing_is_dispatched` (`test_drill_guards.py:101`) to expect a token
   and a dispatch; keep the stranger's 404 test (`:111`).
   Files: `app/modules/interviews/services/interviews_live_service.py`,
   `tests/modules/interviews/routes/test_drill_guards.py`, `tests/modules/interviews/routes/test_live_token.py`.
   Verify: `uv run pytest tests/modules/interviews/routes/test_drill_guards.py tests/modules/interviews/routes/test_live_token.py -q` + gate commands. Test: first.
   Seam (default): `POST /api/v1/interviews/{id}/live-token`. Slices: owner's in-progress drill gets a token (AC1);
   completed drill is refused `SESSION_NOT_IN_PROGRESS` (EC10); another user's drill is 404 (EC11); realistic answer
   and POST feedback on a drill still 409 `DRILL_SESSION` (AC1, existing tests kept green).

3. **Wiring: a drill service per unit and the drill flag on the call** — `LiveUnit` gets `drills: DrillService`;
   `build_live_turn_service` builds it per unit like `get_drill_service` does, without retrieval (only `start` uses
   it), with `ai_settings.llm.max_tokens`, `llm_budget_seconds`, the shared context and tracer,
   `mark_max_tokens=feedback_settings.score_max_tokens`, clock `time.monotonic`. `CallOpened` gets `drill: bool`
   (default False) set in `open_call` from `session.practice_style`. No limiter in this path (spec: the 9-call cap and
   one active session bound cost). Update the test helper that builds `LiveUnit`.
   Files: `app/modules/interviews/services/interviews_live_turn_service.py`,
   `app/modules/interviews/dependencies/interviews_live_turn_dependencies.py`,
   `tests/modules/interviews/services/test_live_turn_service.py`.
   Verify: `uv run pytest tests/modules/interviews/services/test_live_turn_service.py tests/test_layers.py -q` + gate
   commands. Test: skip (wiring; `open_call` drill flag is asserted in Step 4's first slice, the existing live turn
   tests must stay green).

4. **Drill attempts in the live turn** — in `LiveTurnService`, `voice_turn` sends a drill call's text to a private
   drill turn **before** its `is_repeat_request` check (today the first line of `voice_turn`; left in place it would
   turn "one more time" after an attempt into a repeat and break AC6/EC3). For a reply classified as answer: yield
   `Acknowledge` (as today), truncate like today, run
   `DrillService.attempt` in a worker thread with the owner and `DrillAttemptIn(question_id, answer)`, then return
   `SpeakAfterSave` with text = (stored tip, else `DRILL_ALL_PARTS_LINE` when marked, else `DRILL_UNMARKED_LINE`) +
   `DRILL_CHOICE_LINE`, `completed=False`, the same `question_id` and `question_text` (so a repeat speaks the
   question). `TurnStages` gets `mark_ms` (attempt call time) and `next_ms` (Step 5). `QuestionNotCurrentError` goes
   to `_moved`, made drill-aware: a completed drill returns `QuestionMoved(DRILL_CLOSING_LINE, completed=True)`
   (today it reads interviewer messages, which a drill has none of). Other errors become `Outage(code)`.
   Files: `app/modules/interviews/services/interviews_live_turn_service.py`,
   `tests/modules/interviews/services/test_live_turn_service.py` (real DB fixture, fake chat model from `tests/fakes/`).
   Verify: `uv run pytest tests/modules/interviews/services/test_live_turn_service.py -q` + gate commands. Test: first.
   Seam (default): `LiveTurnService.open_call` / `voice_turn` events. Slices: `open_call` on a drill sets `drill`
   and the current question (EC9); an answer stores an attempt and never runs decide/write (AC2); marked with a tip
   speaks tip + choice (AC3); marked with no tip speaks the all-parts line + choice (AC3); a failed marking stores
   unmarked and speaks the unmarked line + choice and counts toward 3 (AC4, EC7); a stale question (other tab moved
   it) speaks the current question, nothing stored (EC8); a completed-elsewhere drill speaks the closing line,
   completed (EC8); an exception gives `Outage`, stored attempts kept (EC12); a realistic call is unchanged (EC13,
   existing tests).

5. **Retry, next, auto move and the end** — the drill turn first reads whether the current question has an attempt
   (`DrillService.get` on the owner, current question's attempts), then classifies with Step 1's function. Retry ->
   `SpeakAfterSave(DRILL_GO_AHEAD_LINE)` on the same question, no acknowledgement. Next with an attempt -> run
   `DrillService.next`; the next question's text, or on completion `DRILL_CLOSING_LINE` with `completed=True`. Next
   without an attempt -> `DRILL_TRY_FIRST_LINE`, same question. Repeat -> `RepeatRequested`. After an attempt with
   `attempts_left == 0` -> tip line + `DRILL_MOVE_ON_LINE` + next question (or closing) in one `SpeakAfterSave`.
   `DrillAttemptsUsedError` (EC6) -> run `next` and speak the next question, nothing stored.
   `InterviewerUnavailableError` from `next` -> `Outage("INTERVIEWER_UNAVAILABLE")` (the drill stays on its question;
   a later reply recovers via EC6). Phrase replies set a flag on `SpeakAfterSave` (e.g. `drill_choice=True`) for the
   timing log.
   Files: `app/modules/interviews/services/interviews_live_turn_service.py`,
   `tests/modules/interviews/services/test_live_turn_service.py`.
   Verify: `uv run pytest tests/modules/interviews/services/test_live_turn_service.py -q` + gate commands. Test: first.
   Seam (default): `voice_turn` events. Slices: retry after attempt -> go-ahead line, next answer is attempt 2 (AC5);
   next after attempt -> next question spoken (AC5); "one more time" after attempt is a retry, "repeat the question"
   repeats without storing (AC6, EC3, EC4); a long reply after the choice is an attempt (AC7, EC5); third attempt
   moves on by itself (AC8); next on the last question -> closing line, completed, drill completed in DB (AC9); next
   before an attempt -> try-first line (EC1); retry before attempt -> go-ahead line (EC2); a reply with no attempts
   left moves on without storing (EC6); a failed next -> `Outage`, drill unmoved.

6. **Agent timing log** — `InterviewCall._log_timing` adds `mark_ms` and `next_ms` from `TurnStages`, and logs
   `kind="drill_choice"` (no `ack_missing`) for phrase replies; `speech_end_to_question_audio_ms` is speech end to
   the first line after the turn, which for a drill answer is the tip. No text in the log. No other agent change:
   completion already leaves after the closing line; speech over a line already counts as the next reply (EC14).
   Files: `app/modules/interviews/agent/interviews_agent_call.py`, `tests/modules/interviews/agent/test_agent_call.py`
   (the `Rig` with a fake `TurnSource`).
   Verify: `uv run pytest tests/modules/interviews/agent -q` + gate commands. Test: first.
   Seam (default): the `live_turn_timing` log record from `InterviewCall` driven by a fake `TurnSource`. Slices: a
   drill answer turn logs `mark_ms` and the tip audio time with no text (AC12); a phrase reply logs
   `kind="drill_choice"`; a completed drill turn leaves the room after the closing line (AC9, existing pattern).

7. **Client: live call for drills** (in `cuewise-fe`) — `ActiveInterview.tsx`: the drill lobby passes `live` (today
   `undefined` for a drill); for a drill, call completion (`closeLive` with `completed`, the Leave status read, and
   the voice fallback's `onCompleted`) refreshes the interview so `InterviewsContainer` shows `DrillSummary`, instead
   of `useInterviewCompletion`'s push to feedback. Pass a read-only drill panel into `LiveCall` -> `LiveCallScreen`
   (new optional prop beside `formatHint`, hidden while closing): `DrillResultPanel` with the result from
   `storedResult(drill read, current question id)`, no Try again / Next buttons (a `readOnly` or absent-actions prop),
   and a short hint line in `constants.ts` ("Say 'try again' or 'next'"). The drill query refreshes with the
   interview after each spoken turn (key under `detail(id)`). No previous answer text in the call (spec UX).
   Files: `cuewise-fe/src/app/(app)/interviews/_components/ActiveInterview.tsx`, `.../_components/LiveCall.tsx`,
   `cuewise-fe/src/modules/interviews/components/live/LiveCallScreen.tsx`,
   `cuewise-fe/src/modules/interviews/components/room/DrillResultPanel.tsx`,
   `cuewise-fe/src/modules/interviews/constants.ts`, tests
   `cuewise-fe/tests/app/(app)/interviews/_components/ActiveInterview.test.tsx`,
   `cuewise-fe/tests/modules/interviews/components/live/LiveCallScreen.test.tsx`, the `DrillResultPanel` test.
   Verify (in `cuewise-fe`): `npm test -- ActiveInterview LiveCallScreen DrillResultPanel` + client gate commands.
   Test: after (UI). Cases: drill lobby shows "Join live" (AC11); the call screen shows the format card and the
   latest result with before/after, no buttons (AC11); a completed live drill shows the summary, never pushes
   feedback (AC9); a Leave after the drill completed shows the summary; a refused join shows the existing message
   (EC10).

8. **Docs, graph and hand-run notes** — `docs/features/afp1-live-drill/learnings.md`: how it works with `file:line`,
   why no eval (no prompt, rubric or model change; spoken lines are fixed text; the tip is `MISSING_SENTENCES` /
   `LENS_TIP_TEXTS`), the timing fields to read, the hand-run steps for AC14 (story and hypothetical, live call, read
   `live_turn_timing` and the `drill-attempt` traces), and the U8c1 short-reply hold as a known limit. Run
   `graphify update .` in both repos.
   Files: `docs/features/afp1-live-drill/learnings.md`. Verify: all gate commands in both repos. Test: skip (docs;
   the full suites from Steps 1-7 must pass).

## Affected Files & Patterns
- `app/modules/interviews/constants/interviews_constants.py` — phrase lists and fixed lines beside `LIVE_REPEAT_*`.
- `app/modules/interviews/utils/interviews_utils.py` — the classifier beside `is_repeat_request` (reuse `_plain_words`).
- `app/modules/interviews/services/interviews_live_service.py:47` — drop `refuse_drill` from `issue_token`.
- `app/modules/interviews/services/interviews_live_turn_service.py` — `LiveUnit.drills`, `CallOpened.drill`,
  `TurnStages.mark_ms/next_ms`, the drill turn, drill-aware `_moved`.
- `app/modules/interviews/dependencies/interviews_live_turn_dependencies.py` — build `DrillService` per unit (follow
  `get_drill_service` in `interviews_drill_dependencies.py`).
- `app/modules/interviews/agent/interviews_agent_call.py` — timing log fields only.
- `cuewise-fe`: `ActiveInterview.tsx`, `LiveCall.tsx`, `LiveCallScreen.tsx`, `DrillResultPanel.tsx`, `constants.ts`.
- Patterns: `voice_turn`'s worker-thread unit (`anyio.to_thread.run_sync`), `_moved` for lost races, `storedResult`
  for a result rebuilt from the drill read, `formatHint` prop threading for the panel.
- Risks: `DrillService.next` makes a write call (seconds); the spoken next question waits on it, with the
  acknowledgement already said only for answers, so a "next" phrase has a silent gap (record its `next_ms`). The
  `questions_spoken` count in `live_call_usage` will also count tip lines (they go through the question speak path);
  accepted, noted in learnings.

## Testing Strategy
- Framework & command: backend `uv run pytest` (pytest, real Postgres fixture as in `test_live_turn_service.py`, fake
  chat model from `tests/fakes/`); client `npm test` (Vitest + Testing Library) in `cuewise-fe`.
- Gate commands: backend `uv run pytest` and `uv run --with ruff ruff check .` (includes `tests/test_layers.py`);
  client steps add `npm test`, `npm run lint`, `npx tsc --noEmit`; `npm run build` once at Step 8.
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 2 | first | token for drill; answer/feedback 409 kept |
| AC2 | 4 | first | |
| AC3 | 4 | first | tip and all-parts line |
| AC4 | 4 | first | |
| AC5 | 5 | first | |
| AC6 | 1, 5 | first | precedence |
| AC7 | 1, 5 | first | |
| AC8 | 5 | first | |
| AC9 | 5, 6, 7 | first / after | backend completion and leave; client summary |
| AC10 | 1, 4, 5, 6, 7 | first / after | every EC below |
| AC11 | 7 | after | |
| AC12 | 4, 6 | first | |
| AC13 | — | manual | deferred: maintainer measures AF4a latency (Blocker) |
| AC14 | 8 | manual | deferred: maintainer hand runs; steps written in learnings |
| AC15 | 8 | gates | |
| EC1 | 1, 5 | first | |
| EC2 | 1, 5 | first | |
| EC3 | 1, 5 | first | |
| EC4 | 1, 5 | first | |
| EC5 | 1, 5 | first | |
| EC6 | 5 | first | |
| EC7 | 4 | first | |
| EC8 | 4 | first | |
| EC9 | 4 | first | `open_call` on a drill; phrase handling reads attempts per turn |
| EC10 | 2, 7 | first / after | |
| EC11 | 2 | first | |
| EC12 | 4 | first | |
| EC13 | 4 | first | existing realistic live tests stay green |
| EC14 | 6 | existing | existing agent barge-in tests; confirm in hand run |

- Must verify, not assume: real marking latency (AC13, Langfuse); the tip and choice lines sound natural through
  Deepgram TTS; how long a "next" turn's silence is (`next_ms`); that LiveKit's end-of-turn model doesn't hold short
  "next"/"again" replies for the full 6 s (U8c1 carry-over).
- Open questions: none (every EC has an outcome in spec.md).
- Known baseline failures: one known flaky docx test (U8b2a learnings).

## Blockers & Resolutions
- AF4a marking latency unmeasured -> AC13 deferred to the maintainer; the plan can be built, but AFP1 is not done
  (and should not ship) until p90 is at or under 5301 ms.
- Migration `d6a2f8b31e75` not on Neon -> needed only for hand runs; tests use the local test DB.
- `_moved` reads interviewer messages, which drills lack -> made drill-aware in Step 4.
- `useInterviewCompletion` always pushes feedback -> drill completion refreshes the interview instead (Step 7).

## Trade-offs & Rationale
- Reuse `SpeakAfterSave` for drill lines instead of new event types -> the agent's speaking, repeat bookkeeping and
  leave-on-complete work unchanged; only a log flag is added.
- Read the attempt count per turn instead of keeping state in the agent -> survives rejoin (EC9) and other-tab
  changes (EC8) for one cheap DB read.
- No rate limiter in the live path -> the drill's 3x3 cap and one active session bound the paid calls (spec).
- Phrase lists are short and literal like `LIVE_REPEAT_PHRASES`, no model classification -> deterministic, free,
  testable; a missed phrase costs one extra attempt (counted), a false one costs a "go ahead".

## Project Rules Applied
- `cuewise-be/CLAUDE.md` layers: the agent imports only services and builders; `DrillService` is built in
  `dependencies/`, never a repository in the agent (`tests/test_layers.py`).
- Prompts are data / fixed text: every spoken line and phrase list is in `constants/`.
- Privacy: timing logs carry ms, flags and codes; no answer, tip or transcript text.
- AI baseline rule: no prompt, rubric, model or `ai/` change -> no eval; learnings say why.
- Never commit or run migrations; none needed.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx | `LiveTurnService`, `InterviewCall._after_turn` / `_log_timing`, `DrillService.attempt/next`, `drill_tip` (fixed text), live builder, client `ActiveInterview` / `LiveCall` / `storedResult` / query keys |
| graphify | one query on the live agent and drill guard (noisy; code search used instead) |
| ponytail | approach A over a separate turn source or HTTP calls; no new event types, no limiter |
| grilling | not run as questions: defaults written per the maintainer's standing preference; seams marked default |
| security-review | ownership stays in `DrillService` (`owned_session`); token route keeps owner check and status check |

## Ready to Implement
- All spec requirements mapped to steps; every AC/EC mapped (AC13, AC14 deferred to the maintainer with reason)
- Every step has a Test tag, exact files and a verify command; gate commands listed
- Approaches considered; checkpoint interval every 3 steps
- Blockers listed with resolutions; trade-offs documented
- Deviation from spec: none. Seams for `Test: first` steps are defaults, not confirmed by the maintainer

## Plan Review
Reviewed: 2026-12-20 | Level: low | Plan hash: fc01e0c4 | HEAD: 1cf0294
Verdict: ready
Checked against code: 16 claims (0 graphify, 9 ctx_search/shell, 7 ctx_read): 15 ok, 0 failed, 1 unverified
(`InterviewerUnavailableError` carries a `.code` for `Outage`)
Findings:
- [nit] Step 7 is wide (5 source files, 3 test files); one UI flow, kept as one `after` step
- [nit] `Test: first` seams are defaults, not confirmed (maintainer preference); `/implement` may proceed on them
Fixed: Step 4 drill branch placed before `is_repeat_request` (else AC6/EC3 break; `interviews_live_turn_service.py`
`voice_turn`); Step 2 names `test_drill_guards.py:101`, which asserts the refusal and must flip; Step 1 test file is
`test_live_repeat.py` | Left open: AC13 latency and AC14 hand runs (maintainer)

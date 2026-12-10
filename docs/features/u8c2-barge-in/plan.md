# Implementation Plan: U8c2 — Barge-in

## Overview
Count, per live call, the question lines spoken and the ones the candidate cut short, and print the interrupted share in
the live summary. Add a "headphones required" line next to "Join live" in the `cuewise-fe` lobby.

## Architecture & Design
`InterviewCall._speak` already gets one `Played` per line it speaks. It learns whether the line is a question line, and
after a successful `say` it adds to two in-memory counts: always to `questions_spoken`, and to `questions_interrupted`
when the line came back interrupted and the call is not closed. `counts()` returns both. `log_usage` already spreads
`**call.counts()` into `live_call_usage`, so the log needs no change. The live summary sums the two fields in
`TurnTakingCounts` and prints the share. The client adds one constant and one paragraph in `InterviewLobby`.

## Approaches Considered

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. Count inside `_speak` per line, from the `Played` the line itself returns, with a `question` flag passed by the three call sites | One count per `say` call, so "once per line" holds by construction. It also covers a repeat's stop: the stopped line's own `_speak` returns `interrupted` even though the epoch has moved on. Smallest diff, no new state beyond two ints. | **Yes**: shortest correct diff (ponytail ladder: reuse `Played` and `counts()`), with no marker sets to keep in step |
| B. Count in `_after_turn`'s repeat branch from `_line_cut_short` and `_stop_line()`, plus in `_speak` for LiveKit barge-in, with an epoch marker against double counting | Mirrors how `repeat_restarts` is counted, but needs a "counted epoch" marker and can't tell a stopped lead-in ("Sure.") from a stopped question without more state | No: more state, and it is the double-count risk R5 warned about |
| C. Derive the share in the summary from the per-turn `live_turn_timing.interrupted` flag | No worker change | No: the flag mixes discarded speech with interrupted lines (spec, Problem) and has no "spoken" denominator |

## Spec Requirements -> Implementation
- FR1 (questions spoken: the first question, `SpeakAfterSave` / `QuestionMoved` when not completed, the repeat's question; never opening, acknowledgement, lead-in, closing, outage) -> Step 1
- FR2 (interrupted once: LiveKit barge-in or a repeat's stop) -> Step 1
- FR3 (`repeat_restarts` unchanged, overlap noted) -> Step 1 (unchanged code, test), Step 2 (summary wording)
- FR4 (`live_call_usage` fields through `counts()`) -> Step 1 (`log_usage` already spreads `counts()`)
- FR5 (summary sums and prints "interrupted questions X of Y (Z%)", "n/a" at 0, old lines add 0) -> Step 2
- FR6 (headphones line next to "Join live", constant beside `LIVE_JOIN_LABEL`) -> Step 3
- Non-functional (no I/O on the speech path, integers only) -> Step 1
- UX (plain visible text, `aria-describedby`, the lobby's helper-text style) -> Step 3

## Implementation Steps
Checkpoint interval: none

1. **Count question lines in the call.**
   - Change `InterviewCall._speak` to take a keyword `question: bool = False`. After `say` returns (not when it raises), a
     question line adds 1 to `questions_spoken`. If `played.interrupted` is set and the call's state is not `closed`, it
     also adds 1 to `questions_interrupted`. Count the line it spoke, whatever the current epoch is, so a line a repeat
     stopped is still counted. Leave the `_line_cut_short` logic as it is.
   - Pass `question=True` at three sites: the question in `start()`; the `SpeakAfterSave` / `QuestionMoved` line only when
     `completed` is false; and the question a repeat speaks after the lead-in. The opening line, acknowledgement, lead-in
     and closing line keep the default. The outage line goes through `speaker.say` directly and is untouched.
   - Add both counts to `counts()` and to its docstring (numbers only).
   - Update the existing exact-dict test at `test_agent_call.py` (around line 207) to include the two keys.
   - Files: `app/modules/interviews/agent/interviews_agent_call.py`, `tests/modules/interviews/agent/test_agent_call.py`.
   - Verify: `uv run pytest tests/modules/interviews/agent -q` + gate commands.
   - Test: first.
   - Seam (user-confirmed 2026-12-10): `InterviewCall`, driven through `start()`, `on_user_text`, `on_user_speaking`,
     `on_disconnect` and `FakeTurns` / `FakeSpeaker` (`interrupted`, `hold`, `stop`, `fail_on`), observed through `counts()`.
   - Red -> green slices, one behaviour each:
     - 1a, AC1: one question played to the end -> spoken 1, interrupted 0
     - 1b, AC1/EC1/EC2: a question reported interrupted -> spoken 1, interrupted 1, and speech in the early window still
       counts as `discarded_speech` as today
     - 1c, AC2/EC3: a repeat over a held (playing) question -> that line counts interrupted once (agent stop), the
       repeated question adds 1 spoken, and `repeat_restarts` is 1. Also: the line was already reported interrupted
       before the repeat -> still counted once. In this variant, clear `speaker.interrupted` after the first line.
       `FakeSpeaker` keys it by text, and the repeat speaks the same question text: left set, it would report the
       repeated question interrupted too (the R5 test at `test_agent_call.py:218` keeps it set for the whole test).
     - 1d, AC2/EC4: a second repeat over the lead-in -> the lead-in is not counted, and the newer line's question counts once
     - 1e, EC5: a `SpeakAfterSave` reaction-plus-question line interrupted -> one interrupted line
     - 1f, AC3/EC8: the opening line, acknowledgement, lead-in and closing line of a completed interview, each
       interrupted -> neither count moves
     - 1g, AC3/EC6: the candidate leaves (`on_disconnect`) while a held question plays, then the line ends interrupted
       -> spoken 1, interrupted 0
     - 1h, AC3/EC7: `say` raises on a question (`fail_on`) -> neither count moves, and the outage path runs as today
     - 1i, AC4: `counts()` holds `questions_spoken` and `questions_interrupted` as ints, next to the U8c1 keys

2. **Show the share in the live summary.**
   - Add `questions_spoken: int = 0` and `questions_interrupted: int = 0` at the end of `TurnTakingCounts`. Defaults keep
     the existing positional constructions valid.
   - `_counts` sums them with the existing `total()`, so a missing field adds 0.
   - `render` adds "interrupted questions X of Y (Z%)" to the turn-taking block, with Z rounded to a whole percent, or
     "interrupted questions n/a" when Y is 0. The block notes that an interrupted question that was then repeated is
     also in repeat restarts.
   - Update the module and class docstrings to list the two fields.
   - Files: `app/modules/interviews/tooling/reports/interviews_live_summary.py`,
     `tests/modules/interviews/tooling/reports/test_live_summary.py`.
   - Verify: `uv run pytest tests/modules/interviews/tooling/reports/test_live_summary.py -q` + gate commands.
   - Test: first.
   - Seam (user-confirmed 2026-12-10): `summarize_live(events)` and `render(summary)`, fed `LogEvent`s the way the existing
     tests build them.
   - Red -> green slices:
     - 2a, AC5: two calls' usage lines with the fields -> summed
     - 2b, AC5: render prints "interrupted questions 3 of 10 (30%)"
     - 2c, AC5/EC10: U8c1-era usage lines without the fields -> adds 0, and render prints "n/a"

3. **The headphones line in the lobby (`cuewise-fe`).**
   - Add `LIVE_HEADPHONES_NOTE` next to `LIVE_JOIN_LABEL` in `constants.ts`, with the copy "Headphones required: the
     interviewer can hear your speakers." (spec D3).
   - In `InterviewLobby`, when `live` is set, render a muted `text-sm` paragraph under the button row (the same style as
     the tip and the refusal line). Give it an id from React's `useId`, and point "Join live" at it with
     `aria-describedby`. Without `live`, render neither.
   - Files (in `cuewise-fe`): `src/modules/interviews/constants.ts`,
     `src/modules/interviews/components/room/InterviewLobby.tsx`,
     `tests/modules/interviews/components/room/InterviewLobby.test.tsx` (in the "Join live (U8f)" describe).
   - Verify (in `cuewise-fe`): `npm test -- tests/modules/interviews/components/room/InterviewLobby.test.tsx` + the FE gate
     commands.
   - Test: after (UI). The seam is `InterviewLobby`, rendered with and without `live` (user-confirmed 2026-12-10).
   - The test asserts the text is shown with `live`, absent without it (AC6, EC11), and that the button's
     `aria-describedby` equals the paragraph's id. The project has no jest-dom, so it compares attributes instead of
     using `toHaveAccessibleDescription`.

4. **Wrap up.**
   - Run the full gates on both repos and `graphify update .`.
   - Write `task.md` (steps, results, deviations) and `learnings.md`:
     - what "interrupted" means here and why it is not U8a's measure
     - the counting choice (A) and the EC6 race
     - LiveKit's false-interruption pause (EC9)
   - No live run: the headphones check is deferred.
   - Files: `docs/features/u8c2-barge-in/task.md`, `docs/features/u8c2-barge-in/learnings.md`, `graphify-out/`.
   - Verify: gate commands on both repos.
   - Test: skip (docs). It still runs the full suites (AC7).

## Affected Files & Patterns
- `app/modules/interviews/agent/interviews_agent_call.py`: the `question` flag on `_speak`, the two counters, `counts()`.
- `app/modules/interviews/agent/interviews_agent_main.py`: **no change**. `log_usage` already writes `**call.counts()`.
- `app/modules/interviews/tooling/reports/interviews_live_summary.py`: two `TurnTakingCounts` fields with defaults (the
  `turn_detector_fallbacks` / `discarded_speech` pattern from U8c1), `_counts`, `render`.
- `cuewise-fe`: `constants.ts` (copy lives in constants, per its CLAUDE.md), `InterviewLobby.tsx` (inline JSX, no new
  component, per its "earn its file" rule).
- Patterns to follow:
  - the U8c1 count tests in `test_agent_call.py` (`test_the_call_counts_...`, `test_a_repeat_over_a_question_barge_in_...`)
  - the old-log-adds-0 test in `test_live_summary.py`
  - the lobby's "Join live (U8f)" describe
- Risks:
  - **EC6 race.** `on_disconnect` is spawned from LiveKit's `participant_disconnected` / session close events, while the
    session's close also interrupts the playing speech. If the line's `say` resumes before `on_disconnect` sets
    `closed`, a leave mid-question can be counted as interrupted. This is accepted as a rare over-count, and the unit test
    covers the ordered case. Recorded in learnings, and checked when the deferred live run happens.
  - The existing exact-dict assertion on `counts()` must be updated, not loosened.

## Testing Strategy
- Framework & commands:
  - backend: pytest, `uv run pytest`
  - client: Vitest with `@testing-library/react` and happy-dom, `npm test` in `cuewise-fe`
- Gate commands:
  - backend, after every step: `uv run pytest` (includes `tests/test_layers.py`) and `uv run --with ruff ruff check .`
  - client, after step 3: `npm test`, `npm run lint` and `npx tsc --noEmit` in `cuewise-fe`
  - at the end: `graphify update .`
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 1 (1a, 1b) | first | |
| AC2 | 1 (1c, 1d) | first | `repeat_restarts` asserted alongside |
| AC3 | 1 (1f, 1g, 1h) | first | |
| AC4 | 1 (1i) | first | the usage line spreads `counts()` unchanged |
| AC5 | 2 (2a–2c) | first | |
| AC6 | 3 | after | attribute check, no jest-dom |
| AC7 | 4 | skip | full suites, ruff, FE lint and typecheck |
| EC1 | 1b | first | |
| EC2 | 1b | first | `discarded_speech` unchanged |
| EC3 | 1c | first | both orders: agent stop, and LiveKit first |
| EC4 | 1d | first | |
| EC5 | 1e | first | |
| EC6 | 1g | first | ordered case only; the real race is a known risk |
| EC7 | 1h | first | |
| EC8 | 1f | first | |
| EC9 | — | — | settled from the SDK source (below), no unit test: the fake has no pause |
| EC10 | 2c | first | |
| EC11 | 3 | after | |

- Must verify, not assume:
  - **EC9 is verified from source.** In LiveKit Agents 1.9.1, `voice/agent_activity.py` `_interrupt_by_audio_activity`
    pauses the audio when `false_interruption_timeout` is enabled. It does not call `SpeechHandle.interrupt`, so
    `interrupted` (`_interrupt_fut.done()`) stays false unless a final transcript or a replying turn interrupts the
    paused handle. A resumed line is therefore not counted, with no code needed.
  - EC6 on a real leave: deferred with the live check.
- Open questions: none (D1–D4 in the spec are the defaults).
- Known baseline failures: one flaky docx test in the full suite, which passes alone (handoff, U8c1).

## Blockers & Resolutions
- The live headphones check is deferred -> out of scope (roadmap, Changed 2026-12-10), and no live run is planned.
- Telling a stopped lead-in from a stopped question -> approach A counts per `say` call with an explicit `question` flag.
- Old logs -> defaulted fields and `total()` already return 0.

## Trade-offs & Rationale
- Count after `say` returns, not before -> EC7 says a failed line counts nothing, and every successful line returns
  exactly once.
- The closed state decides EC6, not the flag -> LiveKit interrupts speech on close, and a leave is not a barge-in.
- No change to `live_turn_timing.interrupted` -> the latency table's left-out rule stays comparable with U8b2b and U8c1.

## Project Rules Applied
- `cuewise-be/CLAUDE.md`:
  - the agent folder stays an adapter, and the counts live in `InterviewCall` next to the U8c1 counts
  - logs carry numbers only, never what was said
  - tests use the fakes in `tests/fakes/`
  - not an AI change, so no eval run
  - `graphify update .` at the end
  - no commits
- `cuewise-fe/CLAUDE.md`:
  - copy goes in `constants.ts`
  - no new component file
  - `aria-*` where Radix doesn't cover it
  - tests mirror `src/` under `tests/`
  - typecheck, lint and tests after changes
  - no commits

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx | `_speak`, `counts()`, `log_usage` spreading `counts()`, `FakeSpeaker`'s `hold`/`stop`/`interrupted`, `TurnTakingCounts` defaults, the lobby's JSX and test names |
| graphify | barge-in / `live_call_usage` neighbourhood: the summary, the turn-detector counter and the R5 restart tests |
| ponytail | approach A, with two ints and one flag instead of epoch markers |
| grilling | the test seams and the headphones line's placement (both recommended options chosen) |
| reading-livekit-docs (source) | EC9 from the installed `voice/agent_activity.py` and `speech_handle.py` |
| ui-ux-pro-max | not invoked: one line of helper copy in an existing style |
| security-review | not needed: no new input, route or data; integers only in logs |

## Ready to Implement
- All spec requirements are mapped to steps.
- Every step has a Test tag, and every AC/EC is mapped (EC9 settled from source with its reason).
- Gate commands are listed for both repos.
- Every step names exact files and a verification command.
- Approaches Considered is filled, and the checkpoint interval is none.
- The EC6 race is recorded as an accepted risk.
- No deviations from the spec.

## Plan Review
Reviewed: 2026-12-10 | Level: low | Plan hash: c6d386a5 | HEAD: d188adf
Verdict: ready
Checked against code: 16 claims (1 graphify, 7 ctx_search, 8 ctx_read/ctx_shell): 16 ok, 0 failed, 0 unverified
- Checked: `_speak`, `start`, `counts`, `on_disconnect`, `on_user_speaking` in `interviews_agent_call.py`; `SpeakAfterSave` / `QuestionMoved.completed`; `log_usage` spreads `**call.counts()` (`interviews_agent_main.py:128`); `FakeSpeaker` `hold` / `stop` / `interrupted` / `fail_on`; `TurnTakingCounts` defaults, `_counts`, `total()` and `render`; `test_live_summary.py`, including its old-log test at :128; `test_agent_call.py`'s exact-dict asserts at :207 and :213.
- Also checked in `cuewise-fe`: `LIVE_JOIN_LABEL`, `InterviewLobby.tsx`, the "Join live (U8f)" describe, no jest-dom set up; and the LiveKit 1.9.1 source for EC9.
Findings:
- [nit] Step 1: FR1 says "starts speaking", but the plan counts after `say` returns (EC7 needs that). A playing line is in `counts()` only once it ends.
- [nit] Step 3: `cuewise-fe` is on `feat/live-call-interview-workflow-ui`. Confirm the branch before editing (the maintainer decides).
Fixed: [should-fix] 1c: `FakeSpeaker.interrupted` is keyed by text, so the "LiveKit first" variant must clear it after the first line | Left open: the two nits (not selected)

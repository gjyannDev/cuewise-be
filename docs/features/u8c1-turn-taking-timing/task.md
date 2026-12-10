# Implementation: U8c1 — Turn-taking and timing

## Status
Code steps 1–7 done, gate green. Live run done 2026-12-09: AC7, AC9, EC1, EC2 pass; AC8 measured as a scripted best case (p50 692 ms) and only 3 short turns by voice; the 10-turn real-voice AC8 is open (Tests Pending). Ready for `/review-feature low`.
Health Check: all present
Review Health Check: all present (code-review, security-review, llm-security, simplify, verification-before-completion); level: normal
Plan review: ready (level low, two nits handled in Steps 4 and 5). The plan hash now reads `df2dbc96` against the recorded `27475780`, most likely a trailing-whitespace difference in how the hash was computed; HEAD is unchanged (`927a4f2`) and no planned file changed since the review.
Branch: `feat/livekit-realtime-interview-phase-4` (kept, per the maintainer).

## Completed Steps
- [x] 1. Settings and end-of-turn waits
- [x] 2. Wait phrases as data and a matcher
- [x] 3. Answer gathering with the hold
- [x] 4. A repeat restarts the question, never queues
- [x] 5. Per-call counts and the timeout counter
- [x] 6. Live summary prints the counts
- [x] 7. Live run and learnings (done 2026-12-09 except AC8 with a real voice over 10 turns; see Tests Pending)

## Current Step
### 7. Live run (maintainer)
Before the run: set `LIVE_AGENT_ANSWER_SILENCE_SECONDS=0` in `.env` (it says 2.0 today). Run the worker at INFO, headphones, U8b2b setup; the plan's Step 7 lists the hands-on test (a), the 10 measured turns (b) and the R3 diagnosis (c). Paste log lines without transcript text; Claude then fills learnings.md section 7, ticks this file and the U8c1 Progress line in `docs/ai-engineering-upgrade-path.md`, and runs `graphify update .`.

Scripted caller for (a) and (c), added at the maintainer's request: `tests/live/live_caller.py` (a dev tool, not collected by pytest). Run `CALLER_EMAIL=... CALLER_PASSWORD=... uv run python -m tests.live.live_caller a` (10 answers + EC1 + EC2, two interviews of 6) or `... c` (idle 30 s, one repeat, a double repeat). Needs the API and the worker running and `DEEPGRAM_API_KEY`. It prints seconds and pass/fail only, no speech text. (b) stays with a human voice. Not yet run against the live stack.

## Changes Made
None committed (the maintainer commits). Suggested commit message:
`feat(interviews): U8c1 the words decide when an answer ends (LiveKit end-of-turn 0.3 / 6.0 s, silence default 0), wait phrases hold up to 15 s, a repeat restarts the question instead of queueing, per-call counts of wait phrases, repeat restarts and end-of-turn timeouts in live_call_usage and the live summary`

## Test Results
- Full suite (`uv run pytest`, 2026-12-09): 3146 passed, 10 skipped. Includes `tests/test_layers.py` and `tests/test_env_contract.py`.
- `uv run --with ruff ruff check app tests`: all checks passed.
- Type checker: not run (Pyright not installed).

## Tests Pending
- AC8 with a real voice, 10 full-sentence answers (open; the maintainer moved on to the next slice on 2026-12-09). Done instead: the scripted best case (9 measured turns, speech end to acknowledgement audio p50 692 / p90 797 ms against U8b2b's 2727 ms; one outage turn left out) and 3 short turns by voice (6207, 1140, 2888 ms, not a valid sample). Done live 2026-12-09: AC7 (0 of 10 early), EC1, EC2 (as expected), AC9 (R3 delay did not reproduce; double repeat = one restart; `repeat_restarts` 0 vs 3 `live_repeat` events unexplained).

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 1 | endpointing carries the two delays, fixed mode | spec | AC1 | pass |
| T2 | 1 | preemptive off and `min_words` unchanged | spec | AC1 | pass |
| T3 | 1 | defaults 0 / 0.3 / 6.0 / 15; min > max refused; silence may be 0 | spec | AC1 | pass |
| T4 | 1 | `.env.example` and the env contract match | spec | AC11 | pass |
| T5 | 2 | phrase at the end removed, rest kept | spec | AC3 | pass |
| T6 | 2 | middle, whole words, case and punctuation, one-word rule, phrase alone | spec | EC3, EC5, EC6 | pass |
| T7 | 3 | silence 0 submits with no sleep | spec | AC2 | pass |
| T8 | 3 | hold 15 s, speech joins the answer, hold restarts | spec | AC3, EC4 | pass |
| T9 | 3 | phrase with nothing gathered / over the question | spec | AC4, EC3, EC7 | pass |
| T10 | 3 | leaving during the hold; repeat then phrase | spec | EC8, EC14 | pass |
| T11 | 3 | speech resumes before its text; no text after speech stops | inferred | plan-derived safety net | pass |
| T12 | 4 | repeat over a playing question stops it, once | spec | AC5 | pass |
| T13 | 4 | two quick repeats; second repeat over the lead-in | spec | AC5, EC9 | pass |
| T14 | 4 | lead-in cut short, question still spoken | spec | AC6, EC12 | pass |
| T15 | 4 | repeat during a running turn is discarded, stops nothing | spec | EC11 | pass |
| T16 | 4 | `SessionSpeaker.stop`: playing, nothing playing, non-interruptible | spec | AC5 | pass |
| T17 | 5 | call counts after a phrase, a restart and a discard | spec | AC10 | pass |
| T18 | 5 | timeout counter: both warnings, others ignored, real logger, no text, detach | spec | AC10, EC13 | pass |
| T19 | 6 | summary sums two calls; old line adds 0; none when no calls; render text | spec | AC10 | pass |

## Open Questions
- none

## Baseline Failures
- one flaky docx test in the full run (passes alone); did not fail in the final run.

## Known Issues
- The safety-net wait (6.0 s) equals LiveKit's longest wait, so a continuation delivered right at the full wait could lose a race and be discarded. This only applies with `LIVE_AGENT_ANSWER_SILENCE_SECONDS` above 0: at the default 0 the gathered text is submitted as it arrives and the safety net is never reached (review R8).
- A pytest run started during Step 4's red phase hung (a held fake line, no `stop()` yet). Killing it was denied, so it may still be running as a stray `python` process; it is harmless but can be closed by hand.

- 2026-12-09 first scripted run of (a) and (c) (local 19:04–19:10, `live_caller`): 9 of 10 answers cut early, EC2 answered 1.0 s after the pause (expected about 6 s), `wait_phrases` 0 in all three calls. The log shows every answer turn submitted 0.4 to 0.5 s after speech ended (`speech_end_to_stt_ms` 390–540, `stt_to_submit_ms` 1–2), `turn_detector_timeouts` 0, `.env` as intended (0 / 0.3 / 6.0 / 15). Cause not yet known: either the synthetic clips (STT adds a full stop to a half sentence: submitted chars exceed the fragment by 1–2; the 0.3 s gap between clips equals the 0.3 s minimum delay) or the end-of-turn model is not delaying in the worker. Then the maintainer did part (a) by hand with a real voice and reported it works (the count of early submits was not given): so the early cuts above come from the synthetic clips, not the agent; the scripted (a) result is not valid evidence for AC7 and the hand run is. (c): first repeat 1.1 s after the request (U8b2b saw about 11 s); the double repeat gave one restart by audio, but `repeat_restarts` is 0 although 3 `live_repeat` events were logged (unexplained).

## Deviations from Plan
- 2026-12-09: the measured turns in AC8 / FR7 / plan Step 7 go from 20 to 10 -> spec.md, plan.md and the roadmap updated; `MIN_MEASURED_TURNS` in `interviews_live_summary.py` is now 10 (the "fewer than N measured turns" warning follows it; the tests use the constant) -> Approved by: the maintainer (asked in chat). The p50 / p90 over 10 turns are coarse; the learnings say so.
- 2026-12-09: parts (a) and (c) of Step 7 may be run by a scripted caller (synthetic Deepgram speech into the real room) instead of by hand -> `tests/live/live_caller.py` + `tests/live/test_live_caller.py` (13 tests, pass) -> Approved by: the maintainer (asked in chat). Limits: clean TTS has no hesitation, no real browser mic path or echo, and Deepgram may add a full stop after a half sentence, which the end-of-turn model reads. A few hands-on answers with a real voice stay advisable. (c)'s cause (a new Deepgram TTS connection) is read from the worker log; the script prints the clock time to look at.
- Safety-net wait defaults to the silence in the test `Rig` (`longest_wait=SILENCE`), so the older gathering tests keep their timing; new tests pass explicit values. Test setup only, no plan change.
- `FakeSpeaker.stop` re-arms a held line after stopping it, so a repeated line with the same text blocks again. Test double only.
- 2026-12-09 review fixes (R1–R9, R12, chosen by the maintainer): the timeout counter became `TurnDetectorFailures` / `count_turn_detector_failures` with two counts, so `live_call_usage` gains `turn_detector_fallbacks` next to `turn_detector_timeouts`, and the summary prints it and `discarded_speech` (AC10 asked for the timeout count; the fallback is split out so one timeout is not counted twice). New constant `LIVE_FILLER_WORDS`. A repeat restart now also counts a question line already cut short by barge-in. No plan step changes.

## Debug Log
No `/debug` invocation needed.

## Review
Written by `/review-feature`. Re-runs append new IDs and keep existing statuses.

Review 2026-12-09, level normal. Scope: the uncommitted U8c1 working tree against HEAD (`927a4f2`); the branch's earlier slices are committed and were reviewed on their own. `docs/langchain-walkthrough.md` (untracked) is not part of U8c1 and was not reviewed.

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | should-fix | code-review, checked in code | app/modules/interviews/agent/interviews_agent_livekit.py:159 | The end-of-turn timeout counter is a handler on the process-wide `livekit.agents` logger, and the worker runs jobs as threads (`JobExecutorType.THREAD`, `interviews_agent_main.py:155`). Two calls in one worker each count the other's warnings, so `turn_detector_timeouts` and the summary total are inflated. Fix: remember the creating thread and count only records whose `record.thread` matches. | fixed |
| R2 | should-fix | review (LiveKit source) | app/modules/interviews/agent/interviews_agent_livekit.py:165 | One cloud timeout is counted twice. LiveKit logs "eot prediction timed out, committing without a prediction" (`voice/audio_recognition.py:1774`), then `cancel_inference(timed_out=True)` falls back to the local model and logs "cloud turn detector failed (...); falling back to local mini model" (`inference/eot/base.py:483`, local fallback is on by default). The test feeds the two warnings as separate events. Fix: count the timeout and the fallback separately, or count only the first marker plus a fallback that was not caused by a timeout. | fixed |
| R3 | should-fix | code-review, checked in LiveKit source | app/modules/interviews/agent/interviews_agent_livekit.py:223 | The 15 s hold can last about 30 s. `on_user_state` treats every state other than "speaking" as "stopped speaking", including LiveKit's "away", which fires `user_away_timeout` (15 s by default, not set in `interviews_agent_main.py`) after user and agent go quiet. That lands just before the hold ends and restarts it. Fix: pass only changes to or from "speaking" to `on_user_speaking`. | fixed |
| R4 | should-fix | code-review | app/modules/interviews/utils/interviews_utils.py:437 | A filler word before a wait phrase becomes the answer: "Hmm, give me a second" keeps "Hmm", which starts the 15 s hold, and "Hmm" is submitted if the candidate thinks longer. This gets around EC3 (a phrase with nothing gathered submits nothing). Fix: treat kept text made only of filler words as empty. | fixed |
| R5 | should-fix | review (live data), PLAUSIBLE | app/modules/interviews/agent/interviews_agent_call.py:352 | `repeat_restarts` almost never goes up live. A repeat request said over the question already triggers LiveKit's barge-in (`interruption.min_words` 1), which stops the line before the repeat turn reaches `stop()`, so `stop()` finds nothing playing and returns False. This matches the live run (3 `live_repeat` events, 0 restarts) and is the likely answer to the learnings' unexplained gap. The behaviour (no second copy) holds; the count does not measure what AC10 means. Fix: count a restart when the question line the repeat replaced was cut short (`Played.interrupted`) or was stopped by `stop()`, then update the learnings. | fixed |
| R6 | nit | code-review | app/modules/interviews/utils/interviews_utils.py:437 | "Oh wait", "Um, wait" and "Wait, wait" are not wait phrases (the one-word rule needs "wait" alone), so with silence 0 they are submitted at once as the answer. Fix with R4 (filler words before a one-word phrase), or add the two-word forms to `LIVE_WAIT_PHRASES`. | fixed |
| R7 | nit | code-review | app/modules/interviews/agent/interviews_agent_call.py:352 | `await self._speaker.stop()` is not wrapped like `_speak`; an error other than `RuntimeError` from `interrupt()` crashes the turn and ends the call on the outage path instead of repeating. Fix: treat `stop()` as best effort (catch, log a warning, go on to the lead-in). | fixed |
| R8 | nit | code-review, simplify (report-only), review | app/modules/interviews/agent/interviews_agent_call.py:208 | The `_longest_wait` safety net is unreachable with the default silence 0: the buffer is only non-empty while a hold runs. With silence above 0 it makes speech without a transcript wait 6 s instead of the silence. So the Known Issue (6.0 s race) only applies when the silence is raised. Fix: drop the branch, or reword the comments and the Known Issue to say so. | fixed |
| R9 | nit | code-review | app/modules/interviews/tooling/reports/interviews_live_summary.py:213 | `discarded_speech` is written to `live_call_usage` but the summary ignores it, though it is the count that shows speech lost after an early end of turn. Fix: add it to `TurnTakingCounts` and the rendered line. | fixed |
| R10 | nit | code-review | app/modules/interviews/constants/interviews_config.py:34 | With silence 0, a continuation after a sentence that sounds finished (a 0.5 s pause after "I'd add an index.") arrives during the running turn and is discarded: words lost, not only time. This is the accepted limitation EC1 (spec, decided 2026-12-09), counted in `discarded_speech`. | won't fix |
| R11 | should-fix | traceability | docs/features/u8c1-turn-taking-timing/learnings.md:67 | AC8 asks for 10 measured turns; there are 9 scripted (synthetic, best case) and 3 short turns by voice. The real-voice 10-turn measurement is recorded as open, not met. | open |
| R12 | nit | traceability | docs/features/u8c1-turn-taking-timing/learnings.md:68 | AC9 asks the learnings to name the R3 cause. The 11 s delay did not reproduce, so no cause is named; the learnings give that as the reason no fix is needed. Acceptable, but say it in those words. | fixed |

Check results:

| Check | Result |
|-------|--------|
| `uv run pytest` (full suite) | 3161 passed, 10 skipped |
| After the fixes: `uv run pytest` | 3172 passed, 10 skipped, 1 failed: the known flaky docx test (Baseline Failures), which passes alone; no profile code changed |
| After the fixes: ruff | all checks passed |
| `uv run --with ruff ruff check app tests` | all checks passed |
| `tests/test_layers.py`, `tests/test_env_contract.py` | pass (in the full suite) |
| Type checker | not run: Pyright / mypy not installed |
| Static security scan | not run: no scanner installed |
| Dependency audit | not run: no audit tool installed; no dependency changed |
| Migration round-trip | not run: no migration in this slice |
| code-review | run on `app/` (uncommitted diff) |
| security-review | applied as a checklist on the U8c1 diff (the skill reviews the whole branch against main, which holds slices already reviewed): transcripts are untrusted input but only matched as words (linear regex), no new route, no auth change, logs hold counts only, the scripted caller reads credentials from the environment. No finding. |
| llm-security | not run: no LLM call or prompt changed |
| simplify | report-only, inline: R8 |
| Project rules | no violation (agent/ imports utils and constants only; settings in the feature config; `.env.example` in step; no transcript text in logs) |

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| all | lean-ctx, graphify | reads, search, shell; `graphify update .` at the end |
| 1–6 | ponytail, tdd/test | smallest code, red then green per slice |
| all | caveman (lite) | chat style |
| — | code-review, simplify, security-review | not run here; `/review-feature low` is next |

## Links
- Spec: docs/features/u8c1-turn-taking-timing/spec.md
- Plan: docs/features/u8c1-turn-taking-timing/plan.md
- Learnings: docs/features/u8c1-turn-taking-timing/learnings.md

---

## Validation Checklist (before PR)
- [ ] All plan.md steps complete (Step 7 is the maintainer's live run)
- [x] Full test suite + build green (not just per-step tests)
- [x] Gate commands green on every step (or `gate: none found` recorded)
- [x] Every `/debug` invocation logged in Debug Log; no step left `blocked`
- [ ] Every spec.md acceptance criterion met by actual code and covered by a passing spec test (or verification noted) — AC1–AC6, AC10, AC11 by tests; AC7, AC8, AC9 wait for the live run
- [x] Open Questions resolved or explicitly surfaced to the user
- [x] No skipped, deleted, or loosened tests; baseline failures listed separately
- [x] task.md fully updated
- [x] learnings.md written (project template); pending measurements marked and matching Tests Pending
- [x] Commits documented (none; the maintainer commits)
- [x] No open blockers
- [x] Code follows project .claude/rules (or N/A)
- [x] No unresolved plan deviations

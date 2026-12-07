# Implementation: U8f — Live call screen

## Status
Stopped after `/review-feature low`: code done (Steps 1-5), live run done except EC10/EC11 live, a real mic unplug (EC16) and AC14; review findings R1, R4, R5, R6 fixed, R2 and R3 open with the maintainer. Ready for the maintainer to commit.
Health Check: all present
Plan review: ready (2026-12-07, hash f2d33719)
Code repo: `cuewise-fe` (branch `main`, per maintainer: use current branch, no new branch). Docs repo: `cuewise-be`.
Gate commands (in cuewise-fe): `npm test`, `npm run lint`, `npm run build`.

## Completed Steps
- [x] 1. Forwarder header passthrough (3 tests; gates green)
- [x] 2. Token service, schema, mutation, error mapping (service 2 tests, error mapping 8 cases; gates green; `tsc` clean)
- [x] 3. Call reducer (`reduceLiveCall`, 22 cases; gates green)
- [x] 4. LiveKit adapter and call hook (`use-live-call` 12 tests; `use-live-room` is Test: after, covered by Step 6; ESLint import rule checked on 3 files)
- [x] 5. Lobby button and call screen (lobby 6 new cases, `LiveCallScreen` 11 cases; gates green)
- [ ] 6. Hands-on live run, learnings, gates, graph (maintainer's run: checklist below, results **pending**)

## Current Step
### 6. Hands-on live run (maintainer)
- `learnings.md` is written with every live check marked **pending**.
- Checklist: `uv run --group spike python -m spikes.u8a.u8a_agent dev --mode a --run u8f-1` and `LIVEKIT_AGENT_NAME=u8a-spike` in `cuewise-be/.env`; then AC12 (join, 3+ turns, Leave), EC9 (second tab), EC12 (token older than 10 min), EC13 a/b/c (other room, call past 10 min, rejoin brings the agent back), EC16 (unplug mic), AC14 (10 turns headphones, 10 on speakers, `spikes.u8a.u8a_summary`).
- Skills consulted: lean-ctx, ponytail, reading-livekit-docs (fell back to installed type definitions: no docs server and `lk` not allowed in the shell)

## Changes Made
- (none committed; maintainer commits)
- Step 1: `src/app/api/[...path]/route.ts` copies `Retry-After` and `Cache-Control` on JSON/text responses.
- Step 2: `livekit-client` ^2.26.2 and `@livekit/components-react` ^2.9.26 installed; `liveTokenResponseSchema`, `liveService.token`, `useLiveTokenMutation`, `getLiveTokenErrorResult`, `interviewKeys.liveToken`, live constants; test helper `axiosErrorWith` takes optional headers.
- Bundle (`.next/static`): 2159 KB before, 2779 KB after; one lazy LiveKit chunk, 661 KB raw / 175 KB gzip, in the interviews page's loadable manifest only.
- Note: `next build` shows a Next.js security-advisory warning (known vulnerability in the installed Next version) and fails the first run of each session, passes on retry. Maintainer decides on the upgrade.

## Test Results
Baseline before Step 1 (cuewise-fe `npm test`): 48 files, 869 tests passing.
After Step 5: 52 files, 934 tests passing; `npm run lint` clean; `tsc --noEmit` clean; `npm run build` passes (first run per session stops on the Next.js security notice, the retry passes).

After the live run's bug fix: 52 files, 935 tests passing (one new test in `tests/hooks/media/use-audio-recorder.test.tsx`); lint and `tsc` clean.

## Tests Pending
- Live run, confirmed by Claude through the browser (2026-12-07): AC12 join + agent + Leave, AC11, AC16 (`Cache-Control: private, no-store` seen live), AC10 (localStorage, JS-visible cookies, IndexedDB, URL), EC9, EC13 a. See `learnings.md` section 7.
- Also confirmed since: EC12 (401 for a 16-minute-old token), EC13 b (call up 36 minutes), EC13 c (agent returns only in a fresh room; quick rejoin into the open room gets none, so U8b2 must dispatch the agent explicitly).
- Maintainer's run, reported 2026-12-07: AC12 spoken turns pass (5-8 minute call, status, bars, captions and the "…" marker all fine). EC16 not verified (mic can't be unplugged; disabling it in the OS leaves the call running silently). AC14 inconclusive (no noise-cancelling headphones, noisy room, both setups the same; one mixed run: 5 of 12 turns interrupted).
- Still pending: AC10 `sessionStorage` (optional).

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|

## Open Questions
- EC13 c (rejoin brings the agent back): settled 2026-12-07, only in a fresh room (see learnings.md). U8b2 must dispatch the agent explicitly; carry this into its plan.

## Baseline Failures
- none (869/869 pass)

## Known Issues
- A microphone that is cut off without its track ending (disabled or muted in the OS) leaves the call running with no message; only a real unplug is expected to show "mic-lost", and that has no live proof. Not an AC of this slice; decide in U8c.

## Deviations from Plan
- Two LiveKit-importing files (adapter hook + container) instead of one container, already noted in plan.
- Step 3: a token refusal returns to `idle` with `refusal` set (the lobby shows the message; "Join now" stays usable, per spec User Flow 3), not an `ended` reason. The `ended` reasons are no-agent, other-tab, dropped, mic-lost. Join, retry, rejoin and "Use this tab" are one `join` event, so each one checks the mic and fetches a new token. Same intent as the plan; no plan.md change needed.

## Debug Log
- 2026-12-07, Step 6 live run, "first Join live click after a page load does nothing" (found in the browser, not by a test): H1 the click didn't reach the handler (disproved: the lobby's button node was replaced, so the call screen opened and closed); H2 `useAudioRecorder.check` refuses a second check while one is waiting for the microphone (`statusRef !== "idle"` returns false), and React StrictMode runs the join effect twice in dev (confirmed) -> **fixed**: concurrent `check()` calls share one in-flight promise (regression test: "a second check while one is still waiting for the microphone shares it").

## Review
Written by `/review-feature` (level: low, 2026-12-07). Scope: the `cuewise-fe` working tree against `main` (15 modified, 12 new paths, graphify output excluded) plus this feature's docs.

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | should-fix | project rules (FE CLAUDE.md: "Queries own cache updates") | `src/app/(app)/interviews/_components/LiveCall.tsx:51-61` | The container calls `useQueryClient().invalidateQueries` itself. It is the only place in `src/` outside `queries/` that does, and the rules say queries own `invalidateQueries`. Move it into a query hook (for example `useRefetchInterview(id)` in `interviews.queries.ts`) and pass that hook's function as `refetch` | fixed: `useRefetchInterview(id)` added to `interviews.queries.ts`; `LiveCall.tsx` no longer imports `useQueryClient` |
| R2 | should-fix | manual diff review | whole diff (`route.test.ts` about 300 lines, `use-audio-recorder.ts` 49 lines for 13 real, `InterviewLobby.tsx`, `eslint.config.mjs`, `tests/helpers/axios.ts`, the new files) | Something reflowed whole files to 80 columns (the repo is written at 120; there is no formatter in `package.json` and no prettier installed), so the diff carries a lot of unrelated churn: for example a one-line `import` or `new Response(...)` split over four lines in lines this slice never touched. Real changes are hard to see in review and in `git blame`. Probably an editor "format on save"; not confirmed | open: maintainer handles it (set the editor's print width to 120 or accept the churn); I can't tell the cause and have no formatter to undo it |
| R3 | should-fix | traceability | spec EC10, EC11, EC16 | The live run covered EC9, EC12, EC13 and the happy path, but not EC10 (network drop shows "Reconnecting…" and recovers), EC11 (SDK gives up -> "The call dropped.") or a real mic unplug (EC16). The spec's Blockers section says EC10/EC11 are verified in the live run. They have reducer unit tests only. Disabling the mic in the OS left the call running with no message (see Known Issues) | open: needs a network toggle (DevTools offline) and a real unplug; maintainer |
| R4 | should-fix | project rules (tests mirror `src/`) | `src/modules/interviews/hooks/use-seconds-until.ts` | No test file, while the sibling timer hook has one (`use-room-clock.test.tsx`). The 429 countdown is only tested through the lobby's `waitSeconds` prop, not the hook that computes it (rounding, ticking down, stopping at 0, `null`) | fixed: `tests/modules/interviews/hooks/use-seconds-until.test.tsx` (5 cases) |
| R5 | nit | project rules (copy in `constants.ts`; "earn its file") | `src/modules/interviews/components/live/LiveCaptions.tsx:8-13` | Hardcodes "Captions", "You", "Interviewer" and "…" in the component, while the spec says copy lives in `constants.ts`. It is also a 18-line stateless component used by one file (`LiveCallScreen`), which the "earn its file" rule says to keep inline | fixed: copy moved to `constants.ts` (`LIVE_CAPTIONS_LABEL`, `LIVE_CAPTION_SPEAKERS`), the list is inlined in `LiveCallScreen.tsx`, `LiveCaptions.tsx` deleted; its existing tests (through `LiveCallScreen`) still pass |
| R6 | nit | manual diff review | `src/modules/interviews/utils/live.utils.ts:24-26` | A huge `Retry-After` (a bad header or a misconfigured backend) disables "Join live" for as long as it says, with no upper bound | fixed: capped at `LIVE_TOKEN_MAX_RETRY_SECONDS` (600 s) in `live.utils.ts`; test "429 with a huge Retry-After -> capped" (red first, then green) |
| R7 | info | traceability | spec AC14 | Inconclusive in the live run (no noise-cancelling headset, noisy room, both setups behaved the same). Not a code finding; carried to U8c | won't fix here |

Everything else holds. Traceability: every AC and EC is named by at least one test file in `cuewise-fe/tests`, except the live-only checks (AC12 spoken part, AC14, EC16 unplug, EC10/EC11 live), which are the rows above and in `learnings.md`. No finding about the token: it appears only in the `connect` effect, never in state, storage, cookies, the URL or logs (live-checked: no JWT-shaped value in `localStorage`, JS-visible cookies, IndexedDB or the URL).

| Check | Result |
|-------|--------|
| `npm run lint` | pass (re-run on the final tree) |
| `npx tsc --noEmit` | pass |
| `npm test` | after the review fixes: 53 files, 941 tests pass (935 before; +5 `use-seconds-until`, +1 capped `Retry-After`) |
| `npm run build` | passes after the review fixes (first run stops on the Next.js upgrade notice, the retry compiles) |
| `graphify update .` | run in both repos after the fixes |
| `code-review` (low) | **inconclusive**: the forked reviewer finished in about 20 s and returned no report (no findings and no error). It was started from `cuewise-be`, and lean-ctx there cannot read `cuewise-fe` (outside its root), so it may not have seen the diff. Replaced by the manual read of `use-live-call.ts`, `use-live-room.ts`, `live.utils.ts`, `LiveCall.tsx` and the `ActiveInterview` hunks: no correctness bug found; stale LiveKit callbacks are dropped by the attempt check, and the mic-track listener is stale-safe the same way |
| `security-review` | manual pass only (the skill reviews the current repo, `cuewise-be`, whose diff is docs). Covered: token handling, the forwarder passing only `Retry-After` and `Cache-Control`, zod parsing of the token response, generic error copy. No finding |
| `llm-security` | not run: no prompt or LLM-call code changed |
| `simplify` | not run: low level |
| Audit / migration | not run: low level (no migration in this slice) |

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|

## Links
- Spec: docs/features/u8f-live-call-screen/spec.md
- Plan: docs/features/u8f-live-call-screen/plan.md

---

## Validation Checklist (before PR)
- [ ] All plan.md steps complete
- [ ] Full test suite + build green (not just per-step tests)
- [ ] Gate commands green on every step
- [ ] Every `/debug` invocation logged; no step left `blocked`
- [ ] Every spec.md acceptance criterion met and covered (or verification noted)
- [ ] Open Questions resolved or surfaced
- [ ] No skipped, deleted, or loosened tests
- [ ] task.md fully updated
- [ ] learnings.md written; pending items match Tests Pending
- [ ] No open blockers
- [ ] Code follows project rules
- [ ] No unresolved plan deviations

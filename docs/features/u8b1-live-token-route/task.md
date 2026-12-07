# Implementation: U8b1 — Live token route

## Status
Ready for review (Step 5 of 5 done; `/review-feature` is next)
Health Check: all present (review level: low)

## Completed Steps
- [x] 1. Settings and dependency (`livekit-api>=2.0.1,<3`, `RealtimeSettings`, `.env.example`, env contract lists)
- [x] 2. LiveKit token issuer (`app/ai/realtime/`) — Test: first, 12 tests
- [x] 3. Wiring: `LiveVoiceUnavailableError`, lifespan, `get_room_token_issuer`, `livekit` in the layer vendor list
- [x] 4. The route through the layers — Test: first, 12 route tests
- [x] 5. Gates, learnings, graph

## Test Results
`uv run pytest`: 2961 passed, 10 skipped (baseline 2927 / 10; +34). `uv run --with ruff ruff check app tests`: clean.

## Tests Pending
- EC9, EC10, EC11 (LiveKit enforcing the grant), connected call outliving the TTL, EC13: verified in U8f's live run (see learnings.md section 9).

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 2 | identity = UUID, no name/metadata | spec | AC2 | pass |
| T2 | 2 | grant joins only the given room | spec | AC2, EC11 | pass |
| T3 | 2 | mic-only publish, data off | spec | AC2 | pass |
| T4 | 2 | no create/list/admin/record | spec | AC2 | pass |
| T5 | 2 | room config dispatches agent | spec | AC3 | pass |
| T6 | 2 | expiry = TTL, `expires_at` <= exp | spec | AC2, AC11 | pass |
| T7 | 2 | signing failure -> RoomTokenError, no text/secret in logs | spec | AC8, AC12, EC12 | pass |
| T8 | 2 | factory None when url/key/secret missing or blank; issuer otherwise | spec | EC7 | pass |
| T9 | 4 | owner 200, four fields, Cache-Control, issuer called | spec | AC1, AC11 | pass |
| T10 | 4 | foreign = missing 404 | spec | EC1, EC2, AC4 | pass |
| T11 | 4 | malformed id 422 | spec | EC3 | pass |
| T12 | 4 | completed/abandoned 409 | spec | EC4, AC4 | pass |
| T13 | 4 | 401 and 403 | spec | EC5, EC6, AC5 | pass |
| T14 | 4 | not configured 503, other routes fine | spec | EC7, AC6 | pass |
| T15 | 4 | issuer failure generic 503 | spec | EC12, AC12 | pass |
| T16 | 4 | 429 after 10, other user fine; charged before lookup | spec | EC8, AC7 | pass |
| T17 | 4 | logs hold no token | spec | AC8 | pass |

## Open Questions
- None blocking. EC13 is `expected: unknown` (LiveKit side), verified in U8f.

## Baseline Failures
- none

## Deviations from Plan
- Cache-Control is set in `LiveController.issue_token` (takes the `Response`), not in the route: keeps the route declaration-only (project layer rule). Same effect as plan.
- Step 2 tests were written together before the code (one red run), not one slice at a time; all seven behaviors sit behind the single `issue()` seam.
- `/security-review` was run by `/review-feature` (no finding); the own check below was done at implement time (auth + permission + ownership + limiter + generic errors + no-store + no token/secret in logs, all tested).

## Review
Written by `/review-feature` (level: low, 2026-12-07).

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | nit | project rules (YAGNI) | app/ai/ai_config.py:181 | `RealtimeSettings.enabled` is never read: `build_room_token_issuer` repeats the three-way None check itself, so the property is dead code and the rule lives in two places. Use `live.enabled` in the factory (after which the three `is None` checks still narrow the types, so keep them or drop the property). | fixed (property deleted) |
| R2 | nit | traceability | docs/features/u8b1-live-token-route/spec.md:26,80 | The spec says the rate limit is configurable and comes from env through a settings group. The built route uses a code constant (`LIVE_TOKENS_PER_MINUTE = 10` in `realtime_limits.py`), as decided in the plan and the roadmap (same as the speech routes). Behaviour matches the plan; the spec text is stale. Fix the spec wording, not the code. | fixed |

Check results:
- `uv run --with ruff ruff check app tests` -> pass
- full `uv run pytest` -> not re-run: low level; the step 5 run (2961 passed, 10 skipped) covers the final diff apart from one extra assertion in `tests/ai/realtime/test_realtime_livekit.py`, whose folder was re-run (12 passed)
- type checker, dependency audit, migration round-trip -> not run: low level (no migration in this slice)
- `code-review` (low) -> no findings returned
- `security-review` -> no finding at confidence 8 or above (see below)
- `llm-security` -> not run: low level, no prompt or LLM call code changed
- `simplify` -> not run: low level

Security notes (no finding, recorded for the reader): access needs a valid Bearer token and the `interviews:answer` permission; ownership is checked in the service with one 404 for missing and not yours; only an `in_progress` interview gets a token; the token joins one room named by the session UUID and publishes the microphone only, with data publishing off; the secret and the token are never logged (tested). A token issued just before an interview is completed or abandoned stays valid for up to 10 minutes. That is inherent to a signed join token and is bounded by the TTL, so it is a design note, not a finding.

Traceability: AC1-AC12 each have a passing test (AC9 through `test_env_contract.py`, AC10 through the gate run). EC1-EC8, EC11 (our side) and EC12 have tests. EC9, EC10, EC13 and LiveKit's enforcement of EC11 depend on LiveKit's server and are recorded as pending for U8f's live run; that is the plan's decision, not a gap.

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| all | ponytail, caveman | style and minimal code |
| 2, 4 | test/tdd rules | `Test: first` steps |
| setup | find-skills | installed `building-livekit-agents`, `reading-livekit-docs` (official `livekit/agent-skills`, for U8b2/U8f) |

## Commit message suggestion
`feat(interviews): U8b1 live token route: LiveKit room token adapter in app/ai/realtime, rate-limited POST /interviews/{id}/live-token, settings, tests and learnings`

## Links
- Spec: docs/features/u8b1-live-token-route/spec.md
- Plan: docs/features/u8b1-live-token-route/plan.md
- Learnings: docs/features/u8b1-live-token-route/learnings.md

---

## Validation Checklist (before PR)
- [x] All plan.md steps complete
- [x] Full test suite + ruff green
- [x] Gate commands green on every step
- [x] No `/debug` invocation, no step blocked
- [x] Every AC covered by a passing test (AC9 by `test_env_contract.py`, AC10 by the gate run)
- [x] Open Questions resolved or surfaced
- [x] No skipped, deleted or loosened tests
- [x] task.md and learnings.md written
- [ ] Commits (the maintainer commits)
- [x] No open blockers
- [x] No unresolved plan deviations

# Implementation Plan: U8b1 — Live token route

## Overview
An authenticated, rate-limited `POST /api/v1/interviews/{session_id}/live-token` that gives the owner of an
in-progress interview a short-lived LiveKit token for that interview's room only (microphone only, agent dispatched),
so U8f can join and U8b2's agent can be brought in.

## Architecture & Design
The LiveKit token code is a small vendor adapter in a new `app/ai/realtime/` package, shaped like the Deepgram speech
code: a contract (`RoomTokenIssuer` + `RoomAccess`), a LiveKit implementation, a factory that returns `None` when
LiveKit isn't configured, and the limiter constant. It is built once in the app lifespan and handed to a new
`LiveService` in the interviews module through a shared dependency. The service checks ownership and state and calls
the issuer; the controller maps `RoomAccess` to `LiveTokenOut`; the route only declares. Settings are
`ai_settings.realtime` (`LIVEKIT_*`).

## Approaches Considered

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. `app/ai/realtime/` adapter + `ai_settings.realtime`, feature service calls it | Mirrors `app/ai/speech/` exactly (contract, factory, limits, lifespan, `None` = 503); U8b2's agent reuses the same settings; vendor SDK stays in `app/ai` | **Yes** — maintainer's choice (2026-12-07); CLAUDE.md "Settings live with their owner" (a new vendor goes in `ai_config.py`) and the vendor-SDK placement rule |
| B. Token code in `app/modules/interviews/ai/live/`, settings in `constants/interviews_config.py` | Feature-local, but LiveKit isn't interview-specific and U8b2's Deepgram plugins live in `app/ai` anyway: two homes for one vendor | No |
| C. Hand-built JWT with the installed PyJWT | No new main dependency, but the grant format (room config, sources) is ours to get right | No — spec settled `livekit-api` |

## Spec Requirements -> Implementation
- Settings (URL, key, secret, TTL, agent name), `.env.example`, `livekit-api` as a main dependency -> Step 1
- Token: identity, one room, mic-only publish, audio subscribe, no admin/create/list/record/data, TTL, agent dispatch -> Step 2
- Not configured -> 503, app still starts; vendor SDK confined to `app/ai` -> Step 3
- Route, ownership, in-progress only, rate limit, response shape, `responses=`, no token in logs -> Step 4
- Gates and graph -> Step 5

## Implementation Steps
Checkpoint interval: none

1. **Settings and dependency.** Add `livekit-api` (>=2.0.1,<3) to the main dependencies with `uv add` (it is already
   locked through the `spike` group's `livekit-agents`; this makes it a runtime dependency). Add `RealtimeSettings`
   (`env_prefix="LIVEKIT_"`: `url`, `api_key` and `api_secret` as `BlankIsUnset[SecretStr]`, `agent_name` default
   `cuewise-interviewer`, `token_ttl_minutes` default 10, `gt=0`; an `enabled` property true only when url, key and
   secret are all set) and `AiSettings.realtime`. Add a LiveKit section to `.env.example`, grouped like the settings,
   with blank values; the hint that `LIVEKIT_AGENT_NAME=u8a-spike` brings the spike agent in for U8f goes on a line
   starting with `#` (the env test reads every other `NAME=` line as a variable). Add the five `LIVEKIT_*` names to
   `INPUT` and `EXPECTED` in `tests/test_env_contract.py`: its `test_the_groups_read_no_variable_outside_the_contract`
   requires every variable a group reads to be listed there, so without it the gate fails.
   — Files: `pyproject.toml`, `uv.lock`, `app/ai/ai_config.py`, `.env.example`, `tests/test_env_contract.py`
   — Verify: `uv run pytest tests/test_env_contract.py tests/test_env_startup.py` + gate commands
   — Test: skip (config only; AC9 is covered by the env-contract test once its lists name the new variables)

2. **LiveKit token issuer.** New `app/ai/realtime/` with an empty `__init__.py`:
   - `realtime_contract.py`: `RoomAccess` (frozen: `url`, `token`, `room`, `expires_at`) and the `RoomTokenIssuer`
     protocol with `issue(room, identity) -> RoomAccess`.
   - `realtime_livekit.py`: `LiveKitTokenIssuer(url, api_key, api_secret, agent_name, ttl)`. `issue` builds an
     `AccessToken` with identity only (no name, metadata or attributes), `VideoGrants` with `room_join` for that room,
     `can_publish` with sources limited to the microphone, `can_subscribe`, `can_publish_data=False` (its default is
     True), no create/list/admin/record, the TTL set explicitly (its default is 6 hours), and a `RoomConfiguration`
     dispatching `agent_name`. `expires_at` is computed **before** signing, as now + TTL truncated to whole seconds
     (UTC), so it is never later than the token's real `exp` (livekit-api stamps `exp` from its own clock). Any error
     raised while building or signing the token (for example `ValueError` from `to_jwt`) is raised again as a
     realtime-unavailable error from `app/ai/realtime/`, so no vendor exception leaves `app/ai` (CLAUDE.md: vendor
     errors are mapped before they leave `app/ai`); the feature maps it to the 503.
   - `realtime_factory.py`: `build_room_token_issuer(settings) -> LiveKitTokenIssuer | None` (`None` unless enabled).
   - `realtime_limits.py`: `LIVE_TOKENS_PER_MINUTE = 10` and `LIVE_TOKEN_LIMITER`, like `speech_limits.py`.
   — Files: the five above; tests `tests/ai/realtime/__init__.py`, `tests/ai/realtime/test_realtime_livekit.py`,
   `tests/ai/realtime/test_realtime_factory.py`
   — Verify: `uv run pytest tests/ai/realtime` + gate commands
   — Test: first. **Seam (user-confirmed 2026-12-07): `LiveKitTokenIssuer.issue(room, identity)`**, its token decoded
   with the test secret through livekit-api's `TokenVerifier`. Slices, one behaviour each: identity is the given UUID
   and there is no name or metadata -> grant joins only the given room (EC11) -> publish sources are the microphone
   only and data publishing is off -> no create/list/admin/record rights -> the room config dispatches the agent name
   (AC3) -> expiry is TTL after issue within a few seconds, and `expires_at` is not later than the decoded `exp` (AC2,
   AC11) -> a signing failure (a fake that makes token building raise) comes out as the realtime-unavailable error
   with none of the library's text (EC12) -> the factory returns `None` when any of url/key/secret is missing and an
   issuer when all are set.

3. **Wiring: error, lifespan, dependency, layer rule.** Add `LiveVoiceUnavailableError` (503,
   `LIVE_VOICE_UNAVAILABLE`, generic message) to `core/errors.py`. Build the issuer in the `main.py` lifespan
   (`app.state.room_token_issuer`) next to the speech adapters, and add `get_room_token_issuer` to
   `app/ai/ai_dependencies.py` (`None` when unset or the lifespan didn't run, like `get_synthesizer`). In
   `tests/test_layers.py`, add `livekit` to the vendor-SDK list so any import outside `app/ai` (and a feature's `ai/`)
   fails the layer test; add one synthetic case for it.
   — Files: `app/core/errors.py`, `app/main.py`, `app/ai/ai_dependencies.py`, `tests/test_layers.py`
   — Verify: `uv run pytest tests/test_layers.py tests/test_env_startup.py` + gate commands
   — Test: skip (wiring; the new layer case and the existing startup tests prove it; the 503 behaviour is tested in
   Step 4)

4. **The route through the layers.** Move the private `_per_user_limit` from `interviews_voice_dependencies.py` to
   `interviews_shared_dependencies.py` as `per_user_limit` (voice keeps using it, DRY). New:
   - `services/interviews_live_service.py`: `LiveService(repo, issuer | None).issue_token(user, session_id) ->
     RoomAccess`. Order: issuer `None` -> `LiveVoiceUnavailableError`; `owned_session` (one 404 for missing and not
     yours); status not `in_progress` -> `SessionNotInProgressError`; release the read; `issuer.issue(room=session
     UUID, identity=user UUID)`, turning the realtime-unavailable error into `LiveVoiceUnavailableError` (EC12).
     Binds the session to the log context and logs `live_token_issued` with no token.
   - `controllers/interviews_live_controller.py`: `RoomAccess` -> `LiveTokenOut`.
   - `dependencies/interviews_live_dependencies.py`: `get_live_token_limiter`, `limit_live_tokens` (via
     `per_user_limit`, permission `interviews_answer`), `get_live_service`, `LiveControllerDep`.
   - `schemas/interviews_schema.py`: `LiveTokenOut` (`url`, `token`, `room`, `expires_at`).
   - `routes/interviews_route.py`: `POST /{session_id}/live-token`, `200`, `response_model=LiveTokenOut`,
     `dependencies=[Depends(limit_live_tokens)]`, `responses=` 401, 403, 404, 409, 429, 503; the sync controller call
     runs in the threadpool like `transcribe_answer`; the response sets `Cache-Control: private, no-store`, like the
     speech clips in `VoiceController.speak` (the body is a credential).
   — Files: the six above; test `tests/modules/interviews/routes/test_live_token.py`
   — Verify: `uv run pytest tests/modules/interviews/routes/test_live_token.py tests/modules/interviews/routes/test_transcribe.py tests/modules/interviews/routes/test_speech.py` + gate commands
   — Test: first. **Seam (user-confirmed 2026-12-07): `POST /api/v1/interviews/{session_id}/live-token`** through the
   test client (Bearer auth, as every route test does), a fake `RoomTokenIssuer` and a fresh limiter as dependency
   overrides. Slices: owner + in progress -> 200 with the four fields, `room` = session UUID,
   `Cache-Control: private, no-store`, and the fake was called with (session UUID, user UUID) (AC1, AC11) -> another
   user's interview -> 404, same body as a missing one (EC1, EC2) -> malformed id -> 422 (EC3) -> completed
   and abandoned -> 409 `SESSION_NOT_IN_PROGRESS` (EC4) -> no login -> 401, no permission -> 403 (EC5, EC6, AC5) ->
   issuer `None` -> 503 `LIVE_VOICE_UNAVAILABLE` (EC7, AC6) -> the fake raising the realtime-unavailable error -> 503
   with the generic message (EC12, AC12) -> limit N: request N+1 -> 429 with `Retry-After`, another user still 200,
   and the limiter is charged before the interview lookup (the login itself already reads the user) (EC8, AC7) ->
   logs captured during a 200 contain neither the token nor the secret (AC8; follow `test_log_context.py`). No body
   ever carries a token on an error (AC4).

5. **Gates, learnings and graph.** Run the full gates. Write `docs/features/u8b1-live-token-route/learnings.md`
   (what was built, why the token is shaped this way, the LiveKit facts checked: `can_publish_data` defaults to True,
   the default TTL is 6 hours, dispatch rides in the token's room config, `exp` comes from the library's clock; and
   what U8f must verify: EC9, EC10, EC11 on LiveKit's side, EC13). Then `graphify update .`.
   — Files: `docs/features/u8b1-live-token-route/learnings.md` (graph output aside)
   — Verify: gate commands + `graphify update .`
   — Test: skip (AC10 is the gate run itself)

## Affected Files & Patterns
- `app/ai/ai_config.py`, `.env.example`, `pyproject.toml`, `uv.lock` — the realtime settings group and the dependency.
- `app/ai/realtime/*` (new) — the vendor adapter; prefix `realtime_` per the `app/ai` naming rule.
- `app/core/errors.py`, `app/main.py`, `app/ai/ai_dependencies.py` — 503 error, lifespan build, shared getter.
- `app/modules/interviews/{services,controllers,dependencies,schemas,routes}/…` — the route through the layers.
- `tests/test_layers.py` — `livekit` joins the vendor-SDK rule.
- Patterns to follow: `speech_factory.build_synthesizer` (`None` = off), `speech_limits.py` (limiter constants),
  `ai_dependencies.get_synthesizer` (state getter), `interviews_voice_dependencies` (per-user limit, tests swap the
  limiter), `VoiceService.prepare_transcription` (`owned_session` + in-progress check + `repo.release()`),
  `transcribe_answer` (threadpool call from the route).
- Risks: U8b2's agent in `app/modules/interviews/agent/` will need a layer-test exception for `livekit` (U8b2's job).
  `uv run pytest` drops the `spike` group, but `livekit-api` stays as a main dependency. The spike's own `.env`
  is separate from the app's, so the new `LIVEKIT_*` names don't clash with the app's unknown-key check.

## Testing Strategy
- Framework & command: pytest, `uv run pytest <path>`; route tests use the existing FastAPI test client fixtures and
  dependency overrides in `tests/modules/interviews/conftest.py`.
- Gate commands: `uv run pytest` and `uv run --with ruff ruff check app tests` (layer rules run inside pytest via
  `tests/test_layers.py`).
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 4 | first | |
| AC2 | 2 | first | expiry within a tolerance (livekit-api reads the real clock) |
| AC3 | 2 | first | decoded room config |
| AC4 | 4 | first | 404/404/409, no token in body |
| AC5 | 4 | first | existing auth dependency |
| AC6 | 3, 4 | skip, first | wiring in 3, behaviour in 4 |
| AC7 | 4 | first | fresh limiter override |
| AC8 | 4 | first | log capture |
| AC9 | 1 | skip | `test_env_contract.py`, with the new names added to its lists |
| AC10 | 5 | skip | gate run |
| AC11 | 2, 4 | first | `expires_at` vs decoded `exp` in 2; `Cache-Control` in 4 |
| AC12 | 2, 4 | first | mapping in the issuer (2), 503 through the route (4) |
| EC1, EC2 | 4 | first | one 404 |
| EC3 | 4 | first | FastAPI 422 |
| EC4 | 4 | first | completed and abandoned |
| EC5, EC6 | 4 | first | |
| EC7 | 3, 4 | skip, first | |
| EC8 | 4 | first | limiter before DB read |
| EC9 | — | deferred | LiveKit's duplicate-identity behaviour; verify in U8f's hands-on run |
| EC10 | — | deferred | LiveKit refusing an expired token; verify in U8f's hands-on run (our side: AC2's expiry) |
| EC11 | 2 | first | our side: the grant names one room; LiveKit enforcing it is verified in U8f |
| EC12 | 2, 4 | first | vendor error mapped to 503 |
| EC13 | — | deferred | `expected: unknown`, LiveKit server behaviour; verify in U8f's hands-on run |

- Must verify, not assume: EC9, EC10 and LiveKit enforcing EC11's grant (U8f live run); that a connected call outlives
  the token's join expiry (U8f); whether the token's agent dispatch runs again when a candidate rejoins a room that
  still exists after the agent left or crashed (EC13, U8f; if not, U8b2 needs another way to dispatch the agent).
- Open questions: EC13 (`expected: unknown` on LiveKit's side; does not block this slice).
- Known baseline failures: none seen (U8a ended at 2927 passed, 10 skipped).

## Blockers & Resolutions
- `livekit-api` weight and Python 3.14 -> pure Python over `livekit-protocol` (protobuf) and `aiohttp`; 2.0.1 is
  already installed and imported under this venv's Python 3.14 by the U8a spike.
- Grant field names -> confirmed in the installed `livekit/api/access_token.py`: `VideoGrants` (`room_join`, `room`,
  `can_publish_sources`, `can_publish_data` default True, `room_create/list/admin/record`), `with_room_config`,
  `DEFAULT_TTL` 6 h.
- Agent dispatch in the token -> `RoomConfiguration` with an agent dispatch entry, through `with_room_config`.

## Trade-offs & Rationale
- Rate limit as a code constant, not env -> every other limit in the app is (`speech_limits.py`); the spec's
  "configurable" is met by one constant (maintainer, 2026-12-07).
- Issuer `None` checked before the DB read -> a 503 costs nothing and reveals nothing about the interview.
- A contract plus a fake in route tests -> route tests stay independent of LiveKit; the real token is tested once, at
  the issuer seam.
- Moving `_per_user_limit` to the shared dependencies -> one implementation for three limited routes (DRY).
- **Plan review, 2026-12-07 (all eight applied):** env-contract lists added to Step 1 (the gate would fail without
  them); EC13 rejoin dispatch added to must-verify; signing errors mapped to 503 inside `app/ai` (EC12, AC12);
  `expires_at` computed before signing so it is never late (AC11); "before the interview lookup" wording; spec says
  Bearer at the backend, cookie only at the web app; `Cache-Control: private, no-store` on the response (AC11);
  `learnings.md` written in Step 5.

## Project Rules Applied
- `CLAUDE.md` layers (route → controller → service → repository; services raise `core/errors.py` errors and return
  domain objects; controllers map to `*Out`).
- `CLAUDE.md` "Settings live with their owner" and secrets as `SecretStr`, `.env.example` in step.
- `CLAUDE.md` vendor SDKs only in `app/ai` (now enforced for `livekit` too).
- `CLAUDE.md` security: default-deny auth dependency, ownership in the service, rate limiting, no tokens or secrets in
  logs, generic client errors. UUID ids for room and identity.
- `CLAUDE.md` dependencies: `livekit-api` justified in spec.md.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| graphify | interviews routes, rate limiter, ownership and voice patterns (in spec.md) |
| lean-ctx | `speech_factory`, `speech_limits`, `ai_dependencies`, `ai_config`, `interviews_voice_dependencies`, `tests/test_layers.py`, installed `livekit-api` grants |
| grilling | placement (A), limit as constant, test seams (route + issuer) — answered 2026-12-07 |
| ponytail | kept to one adapter package and one new service; no token store, no revocation, no env limit |
| security-review | auth surface folded in: default deny, one 404, limiter before DB, data publishing off, no PII to LiveKit, no token in logs |

## Ready to Implement
- All spec requirements mapped to steps; every AC/EC mapped (EC9, EC10, EC13 deferred to U8f with reason)
- Every step has a Test tag, exact files and a verification command; gate commands listed
- Approaches considered; checkpoint interval set (none)
- Blockers resolved; trade-offs documented; no deviations from spec

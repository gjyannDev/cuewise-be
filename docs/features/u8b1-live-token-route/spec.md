# Feature: U8b1 — Live token route

## Problem
A signed-in candidate who wants a live voice interview needs a way into the LiveKit room for their own interview, and
only theirs. Today nothing issues that access: the U8a spike joined rooms with tokens made by hand. The call screen
(U8f) and the live agent (U8b2) both need a real, authenticated way in.

## Goal
The call screen asks the backend for a ticket for one interview and gets a short-lived LiveKit token that can join
only that interview's room, with the microphone only, and that brings the interviewer agent into the room. Every
other user, interview or state is refused with the project's structured errors. The response shape is fixed here, so
U8f builds against it.

## Project Conventions
- Rules consulted: `CLAUDE.md` (repo), `docs/ai-engineering-upgrade-path.md` (U8 section, "Decided for U8b1 and
  U8b2", 2026-12-07).
- Constraints they impose:
  - **Layers**: route → controller → service → repository, in the `interviews` module. The route only declares
    (path, status code, deps, `response_model`, `responses=`); the controller maps the result to the response schema;
    the ownership and state checks live in the service; DB reads stay in the repository. Enforced by
    `tests/test_layers.py`.
  - **Vendor SDK placement**: routes, controllers, services and repositories never import a vendor SDK. The LiveKit
    token building sits behind a small function or class the service calls, in a place the layer rules allow
    (settled in `/create-plan`).
  - **Settings live with their owner**: the LiveKit URL, API key and secret (`SecretStr`), the token lifetime and the
    agent name come from env through a settings group, never `core/config.py`; `.env.example` is
    kept in step (a test compares its names with the groups). The rate limit is a code constant in the adapter's
    limits file, like the speech limits (plan decision). Which group owns the settings is a plan decision.
  - **IDs are UUIDs**: the room name is the interview session's UUID, the participant identity is the user's UUID,
    both as strings.
  - **Security**: default-deny via the auth dependency (`require_permissions(Permission.interviews_answer)`, like the
    other answer routes); ownership checked in the service; rate limiting on this sensitive endpoint; generic
    messages to the client, details in logs with the request ID; never log the token or the secret.
  - **Privacy**: LiveKit learns only the user's UUID: no name, email or metadata.
  - **Dependency**: `livekit-api` (LiveKit's server SDK, 2.0.1, already in `uv.lock` through the `spike` group's
    `livekit-agents`) becomes a main dependency. Why: it builds the access token and its grants correctly, instead of
    a hand-built JWT. Its weight and Python 3.14 support are confirmed in `/create-plan`.
  - **Evals**: no prompt, model or retrieval changes, so no eval comparison is needed.
  - **Commits**: none; the maintainer commits.

### What the code already shows (graphify + reads)
- `owned_session(repo, user, session_id)` gives one 404 for a missing or someone else's interview; both
  `prepare_answer` (`interviews_answer_service.py:182`) and `prepare_transcription` (`interviews_voice_service.py:68`)
  use it, followed by `SessionNotInProgressError` (409) when the status is not `in_progress`.
- Per-user rate limiting: `RateLimiter` (`app/core/rate_limit.py`, in memory, per process) applied through a route
  dependency that charges the signed-in user and raises `RateLimitedError` (429 with `Retry-After`), as in
  `interviews_voice_dependencies.py` (`limit_transcriptions`, `limit_speech`). Tests swap in a fresh limiter.
- A vendor that isn't configured gives 503 on its routes while the app still starts (the voice routes when Deepgram
  has no key).
- The API is mounted under `/api/v1` (`app/main.py:80`); the interviews router owns `/interviews/{session_id}/...`.
- The U8a spike agent registers as `u8a-spike` (`spikes/u8a/u8a_agent.py:37`), so a token that dispatches the
  configured agent name can bring the spike agent in while U8b2 is not built.

## User Flow
1. The candidate has an interview in progress and opens the live call screen (U8f).
2. The screen calls `POST /api/v1/interviews/{session_id}/live-token` through the web app's server-side forwarder,
   which turns the httpOnly session cookie into the `Authorization: Bearer` header the backend reads (the backend
   itself only sees the Bearer token).
3. The backend checks the user, the interview's owner and its state, and returns `200` with
   `{url, token, room, expires_at}`.
4. The screen joins `room` at `url` with `token`. LiveKit sends the configured interviewer agent into the room.
5. On a reload or a second tab, the screen asks again and gets a new token; LiveKit keeps only the newest connection
   of that user.

## Requirements

### Functional
- `POST /api/v1/interviews/{session_id}/live-token`, status `200` (nothing is stored), `response_model` with exactly:
  - `url`: the LiveKit server URL clients connect to
  - `token`: the LiveKit access token (a string)
  - `room`: the room name, equal to the interview session's UUID
  - `expires_at`: when the token stops being valid for joining (UTC, ISO 8601)
- The token:
  - identity = the user's UUID; no name, no metadata
  - may join only the room named after this interview's session UUID
  - may publish the microphone only and subscribe to audio; no room create, list or admin rights, no recording, no
    camera or screen share, no data messages
  - is valid for joining for 10 minutes by default (configurable)
  - asks LiveKit to dispatch the interviewer agent by its configured name into the room when the candidate joins
- Only the owner of an interview **in progress** gets a token.
- Rate limited per user: 10 requests per minute (a code constant, not an env setting); past it, 429 with `Retry-After`.
- The route documents 401/403, 404, 409, 429 and 503 in `responses=`.
- The `200` response carries `Cache-Control: private, no-store`, like the speech clips, because its body is a
  credential (added after the plan review, 2026-12-07).
- `expires_at` is never later than the token's real expiry (it may be up to a second earlier).

### Non-Functional
- **Security**: the token and the LiveKit secret never appear in logs, errors or traces. The secret is a `SecretStr`.
  A refused request reveals nothing about other users' interviews (one 404 for "missing" and "not yours").
- **Performance**: the route makes one DB read and no network call to LiveKit (the token is signed locally).
- **Config**: missing LiveKit settings never stop the app from starting.

## UX Requirements
- Error bodies use the project's structured errors with stable codes, so U8f can show a clear message for each:
  not found, not in progress, too many requests (with `Retry-After`), live voice unavailable.

## Constraints
- LiveKit Cloud (free tier), as decided for U8 (2026-12-06).
- In-memory rate limiting is per process: fine for one app instance (same as the speech routes).
- The token lifetime only governs **joining**; a call that is already connected continues past it
  (assumption — verify against LiveKit's docs in `/create-plan`).
- The agent dispatch carried in the token most likely runs only when the join **creates** the room. If the agent
  left or crashed while the room stayed open, a rejoin with a fresh token may not bring it back (assumption — verify
  in U8f's hands-on run; if true, U8b2 needs another way to dispatch the agent).

## Blockers
- None. To verify in `/create-plan`: `livekit-api` 2.0.1's weight and Python 3.14 support; how the agent dispatch is
  carried in the token (room configuration); the exact grant fields for "microphone only, audio subscribe, no data".
- EC13 (`expected: unknown`) depends on LiveKit's server behaviour, not on this slice: it is verified in U8f's hands-on
  run and does not block U8b1.

## Edge Cases
- **EC1:** the interview belongs to another user -> 404, the same response as a missing interview; no token.
- **EC2:** the session ID is unknown -> 404; no token.
- **EC3:** the session ID is not a valid UUID -> 422 (FastAPI validation); no token.
- **EC4:** the interview is completed or abandoned -> 409 `SESSION_NOT_IN_PROGRESS`; no token.
- **EC5:** the request has no valid login (missing or expired Bearer token) -> 401; no token.
- **EC6:** the user lacks the answer permission -> 403; no token.
- **EC7:** LiveKit URL, key or secret is not configured -> 503 with a structured "live voice unavailable" error; the
  app still starts and every other route works.
- **EC8:** the user makes more than the allowed requests in a minute -> 429 with `Retry-After`; the check runs before
  the DB read.
- **EC9:** the same user asks twice for the same interview (two tabs, a reload) -> both get a token; when both join,
  LiveKit disconnects the older connection because the identity is the same (assumption — verify).
- **EC10:** a token is presented after its 10 minutes -> LiveKit refuses the join (assumption — verify); the screen asks
  for a new one.
- **EC11:** someone uses a valid token to join a different room name -> LiveKit refuses it, because the grant names only
  one room (assumption — verify by decoding the grant in a test).
- **EC12:** building the token fails inside the LiveKit library (for example a malformed key or secret) -> 503
  `LIVE_VOICE_UNAVAILABLE` with the generic message; the library's error text never reaches the client.
- **EC13:** the agent left or crashed but the room is still open, and the candidate rejoins with a fresh token ->
  expected: unknown on LiveKit's side (see Constraints); our side issues the token as usual. Verified in U8f.

## Acceptance Criteria
- [ ] **AC1:** the owner of an in-progress interview gets `200` with `url`, `token`, `room` and `expires_at`, and
  `room` equals the session UUID.
- [ ] **AC2:** decoding the returned token (with the test secret) shows: identity = the user's UUID, no name or
  metadata, a grant to join only that room, publish limited to the microphone, subscribe allowed, no admin, create,
  list, record or data rights, and an expiry 10 minutes after issue (by a fixed test clock or within a tolerance).
- [ ] **AC3:** the decoded token asks for the configured agent name to be dispatched into the room.
- [ ] **AC4:** EC1, EC2 and EC4 return 404, 404 and 409 with the project's structured errors, and no token in the
  body.
- [ ] **AC5:** EC5 and EC6 return 401 and 403 (the existing auth dependency).
- [ ] **AC6:** with LiveKit settings missing, the app starts and the route returns 503 with a structured error (EC7).
- [ ] **AC7:** with a limiter of N per minute, request N+1 from the same user returns 429 with `Retry-After`, and
  another user is not affected (EC8).
- [ ] **AC8:** a test captures the logs of a successful call and finds neither the token nor the secret in them.
- [ ] **AC9:** the new settings are in `.env.example`, and the existing test comparing `.env.example` with the settings
  groups passes.
- [ ] **AC10:** `uv run pytest` passes (layer test included) and `uv run --with ruff ruff check app tests` is clean.
- [ ] **AC11:** a successful response has `Cache-Control: private, no-store`, and `expires_at` is not later than the
  token's decoded expiry (and within a few seconds of it).
- [ ] **AC12:** a token-building failure returns 503 `LIVE_VOICE_UNAVAILABLE` with no library error text (EC12).

## Out of Scope
- The agent worker, any audio, the voice turn and saving turns (U8b2): this slice only lets a user in.
- The call screen (U8f).
- Revoking tokens, kicking participants or tracking which calls are live: LiveKit's duplicate-identity rule is enough
  for now (EC9).
- A shared rate-limit store across app instances: the current in-memory limiter is per process, like the speech routes.
- Self-hosted LiveKit, video, more than one candidate per room.

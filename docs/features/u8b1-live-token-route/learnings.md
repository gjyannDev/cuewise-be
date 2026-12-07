# Learn: a ticket into one LiveKit room (U8b1 live token route)

## 1. Why it exists
A live voice interview happens in a LiveKit room. The browser may join a room only with a token that the backend signs
for it. In U8a the spike joined rooms with hand-made tokens. This slice is the real, authenticated way in: the call
screen (U8f) and the agent (U8b2) both build on it. No audio, no agent and no turn happens here.

## 2. What it is
- `POST /api/v1/interviews/{session_id}/live-token` returns `{url, token, room, expires_at}` (`LiveTokenOut`).
- The token is a JWT, signed locally with the LiveKit API key and secret. There is no network call to LiveKit.
- It is a **grant**: LiveKit reads the grant and decides what the holder may do. We never talk to LiveKit about it.
- `room` = the interview session UUID. `identity` = the user UUID. No name, email or metadata reaches LiveKit.

## 3. When to use it
- The candidate opens the live call screen for an interview that is `in_progress`. Reload or second tab: ask again.
- Not for a finished interview (409), someone else's interview (404) or when LiveKit is not configured (503).

## 4. How it works
- **Where the code sits.** The LiveKit SDK stays in `app/ai/realtime/` (the layer rules allow it only there).
  `realtime_contract.py` is what features see (`RoomAccess`, `RoomTokenIssuer`, `RoomTokenError`);
  `realtime_livekit.py:25` signs; `realtime_factory.py` returns `None` when URL, key or secret is missing;
  `realtime_limits.py` holds the 10-per-minute limiter. Same shape as `app/ai/speech/`.
- **One request, walked.** The route (`interviews_route.py:313`) charges the limiter first (`limit_live_tokens`, then
  the login/permission check inside it), then calls the controller in the threadpool. `LiveService.issue_token`
  (`interviews_live_service.py:32`): issuer `None` -> 503; `owned_session` (one 404 for missing or not yours);
  status not `in_progress` -> 409; `repo.release()` ends the DB read; `issuer.issue(room, identity)`; a
  `RoomTokenError` becomes the generic 503. The controller sets `Cache-Control: private, no-store` (the body is a
  credential) and maps to `LiveTokenOut`.
- **The grant** (`realtime_livekit.py:31-43`): join one room, publish only `microphone`, subscribe, `can_publish_data=False`,
  no create/list/admin/record, TTL set explicitly, and a room config that asks LiveKit to dispatch the agent by name.
- **LiveKit facts checked in the installed `livekit-api` 2.0.1** (not from memory): `VideoGrants.can_publish_data`
  defaults to `True` and `DEFAULT_TTL` is 6 hours, so both are set explicitly. Agent dispatch rides in the token's
  `roomConfig` (`RoomConfiguration(agents=[RoomAgentDispatch(...)])`). `exp` is stamped from the library's own clock,
  slightly after ours, so `expires_at` is computed **before** signing and cut to whole seconds: it is never later than
  the real `exp`.
- **Settings**: `RealtimeSettings` (`ai_config.py:168`, `LIVEKIT_*`). Blank URL, key or secret = off, and the app still
  starts (`main.py:59`, getter `ai_dependencies.py:39`).
- **Why the token TTL is only "join"**: a call already connected continues past it (to verify in U8f).

## 5. What can go wrong
- Someone else's interview: same 404 as a missing one (`test_a_foreign_and_a_missing_interview_are_the_same_404`).
- Finished interview: 409 `SESSION_NOT_IN_PROGRESS` (`test_an_interview_not_in_progress_is_409_without_a_token`).
- No LiveKit settings: 503 `LIVE_VOICE_UNAVAILABLE`, other routes keep working
  (`test_live_voice_not_configured_is_503_and_other_routes_work`).
- The library fails while signing: generic 503, no library text (`test_a_signing_failure_is_the_realtime_error_without_the_library_text`,
  `test_a_token_building_failure_is_a_generic_503`).
- Too many requests: 429 with `Retry-After`; charged before the DB read (`test_the_limiter_is_charged_before_the_interview_is_looked_up`).
- Token or secret in logs: none (`test_the_logs_of_a_successful_call_hold_neither_the_token_nor_the_secret`).
- A token for the wrong room or with extra rights: the grant tests decode the real token
  (`tests/ai/realtime/test_realtime_livekit.py`).

## 6. Try it yourself
1. Set `LIVEKIT_URL`, `LIVEKIT_API_KEY`, `LIVEKIT_API_SECRET` in `.env` (never paste them anywhere). Start the app,
   start an interview, `POST .../live-token` with your Bearer token. **Predict**: `room` equals the session id.
2. Decode the returned `token` at the JWT level (header and payload only). **Predict**: `video.canPublishData` is
   `false`, `canPublishSources` is `["microphone"]`, `roomConfig.agents[0].agentName` is your `LIVEKIT_AGENT_NAME`.
3. Send 11 requests in a minute. **Predict**: the 11th is 429.

## 7. What surprised me
- Two library defaults were more generous than the spec: data publishing on, 6 hour token life. Neither is safe to
  inherit.
- `expires_at` cannot be read back from the library; we compute it first and accept up to 1 second early.
- Measurements: `uv run pytest` = **2961 passed, 10 skipped** (2026-12-07; baseline at the end of U8a was 2927 passed,
  10 skipped; +34 tests). `uv run --with ruff ruff check app tests` clean.
- No eval comparison: no prompt, model or retrieval change.

## 8. Check your understanding
1. Why is `expires_at` computed before signing, not after?
2. Why does the limiter run before the interview lookup?
3. What would a token with `can_publish_data=True` let a candidate do that we do not want?

<details><summary>Answers</summary>

1. The library stamps `exp` from its own clock reading, which is later than ours; computing first and truncating keeps `expires_at <= exp`.
2. A user hammering with random ids would otherwise cost one DB read per request; this way the cost is bounded first.
3. Send arbitrary data messages into the room; the agent should only hear audio.

</details>

## 9. Go deeper / Still open
- **Pending, verified in U8f's live run** (our side is tested; LiveKit's side is not): EC9 a second token for the same
  identity disconnects the first; EC10 LiveKit refuses a join with an expired token; EC11 LiveKit refuses the token in
  another room; a connected call outlives the token's 10 minutes.
- **EC13 (`expected: unknown`)**: if the agent leaves or crashes while the room stays open, a rejoin with a fresh token
  may not dispatch it again. If so, U8b2 needs another way to dispatch the agent.
- For the U8a spike agent to answer in U8f, set `LIVEKIT_AGENT_NAME=u8a-spike`.
- In-memory rate limiting is per process (same as the speech routes).

# U8a spike: LiveKit voice latency

Throwaway. Measures end-to-end voice latency (candidate stops talking -> first interviewer audio), decide cost and
full-write (hold-back) time over 20+ turns. Spec and plan: `docs/features/u8a-livekit-spike/`. Deleted when U8b lands.

It is the only code outside `app/ai` that imports LiveKit or LangChain. Nothing in `app/` or `tests/` changes.

## Setup (once)
1. Create a LiveKit Cloud project (https://cloud.livekit.io), copy its URL, API key and secret.
2. Create a Deepgram API key.
3. `cp spikes/u8a/.env.example spikes/u8a/.env` and fill it in. `U8A_TEST_USER_EMAIL` is a local test user.
4. `uv sync --group spike`

## Runs
- Run A (plain pipeline, one LLM call per turn): `uv run --group spike python -m spikes.u8a.u8a_agent dev --mode a --run a-1`
- Run B (real `stream_answer` turn): start a job-description-only interview for the test user first, then
  `uv run --group spike python -m spikes.u8a.u8a_agent dev --mode b --run b-1`
- Join the room with LiveKit Cloud's **Agent Console**: dashboard -> your project -> Agents -> Agent Console
  (`https://cloud.livekit.io/projects/<project-id>/agents/console`), set the agent name to `u8a-spike`, allow the
  microphone and speak. Keep the agent process running while you talk.
- If the Console refuses ("permission denied"), skip dispatch: start the agent in a fixed room with
  `uv run --group spike python -m spikes.u8a.u8a_agent connect --mode a --run a-1 --room u8a-test`, then get a join
  token with `uv run --group spike python -m spikes.u8a.u8a_token u8a-test` and join the room at
  https://meet.livekit.io ("Custom": paste the URL and token).
- Records land in `spikes/u8a/runs/<run>.jsonl` (numbers only, git-ignored).

## Summary
`uv run python -m spikes.u8a.u8a_summary spikes/u8a/runs/a-1.jsonl spikes/u8a/runs/b-1.jsonl`

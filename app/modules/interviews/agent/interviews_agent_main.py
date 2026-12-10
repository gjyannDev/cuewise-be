"""The live interviewer worker: joins a candidate's LiveKit room and runs their saved interview by voice (U8b2a).

Start it next to the API, from the repo root:

    uv run python -m app.modules.interviews.agent.interviews_agent_main dev

It registers under `LIVEKIT_AGENT_NAME`, which must match the name in `.env` the API dispatches with. The API asks
LiveKit to send it into the room on every live-token request (see `LiveService`); this process does not poll.

Each join: connect, leave at once if another interviewer is in the room, read the interview from the room name, wait for
its owner, then speak the opening line and the current question. A closed room, an unknown one, or a missing owner ends
the job without saving anything.
"""

import asyncio
import sys
import time
from typing import Any

from livekit.agents import (
    Agent,
    AgentServer,
    AgentSession,
    JobContext,
    JobExecutorType,
    cli,
)

from app.ai.ai_config import AiSettings, ai_settings
from app.ai.llm.llm_factory import build_chat_model
from app.ai.prompts.prompts_registry import prompt_registry
from app.ai.prompts.prompts_store import build_prompt_store
from app.ai.speech.speech_live import build_live_stt, build_live_tts
from app.ai.tracing.tracing_tracer import build_tracer
from app.core.config import settings
from app.core.logging import bind_log_context, get_logger, setup_logging

from ..ai.context.interviews_context import build_context_manager
from ..constants.interviews_config import LiveAgentSettings, live_agent_settings
from ..constants.interviews_constants import LIVE_NO_INTERVIEW_LINE
from ..dependencies.interviews_live_turn_dependencies import build_live_turn_service
from ..services.interviews_live_turn_service import CallRefused, LiveTurnService
from .interviews_agent_call import InterviewCall
from .interviews_agent_livekit import (
    InterviewerAgent,
    JobRoom,
    SessionSpeaker,
    TurnDetectorFailures,
    attach_events,
    call_usage_fields,
    count_turn_detector_failures,
    room_options_for,
    turn_handling_for,
    unused_llm,
    wait_for_owner,
    wait_until_no_other_interviewer,
    warm_up_resamplers,
)

logger = get_logger("app.live_agent")


def call_usage_log_fields(
    usage_fields: dict[str, Any], call: InterviewCall, timeouts: TurnDetectorFailures
) -> dict[str, Any]:
    """The fields of the call's one `live_call_usage` line: numbers and model names only, never what was said."""
    return {
        **usage_fields,
        **call.counts(),
        "turn_detector_timeouts": timeouts.timeouts,
        "turn_detector_fallbacks": timeouts.fallbacks,
    }


def missing_settings(ai: AiSettings) -> list[str]:
    """The environment variables the worker can't run without, by name (never a value)."""
    live, speech = ai.realtime, ai.speech
    names = {
        "LIVEKIT_URL": live.url,
        "LIVEKIT_API_KEY": live.api_key,
        "LIVEKIT_API_SECRET": live.api_secret,
        "DEEPGRAM_API_KEY": speech.api_key,
    }
    return [name for name, value in names.items() if value is None]


async def run_call(ctx: JobContext, turns: LiveTurnService, agent_settings: LiveAgentSettings) -> None:
    """One job: one room, one interview."""
    await ctx.connect()
    alone = await wait_until_no_other_interviewer(
        lambda: ctx.room.remote_participants.values(), agent_settings.predecessor_wait_seconds
    )
    if not alone:
        logger.info("live_agent_left", reason="other_interviewer")
        ctx.shutdown("another interviewer is already in the room")
        return
    opened = await asyncio.to_thread(turns.open_call, ctx.room.name)
    if isinstance(opened, CallRefused):
        logger.info("live_agent_refused", reason=opened.reason)
        if opened.owner_id is None:
            ctx.shutdown("no such interview")
            return
        owner_id = opened.owner_id
    else:
        owner_id = opened.owner_id
        bind_log_context(session=str(opened.session_id))
    if not await wait_for_owner(ctx.wait_for_participant, owner_id, agent_settings.owner_wait_seconds):
        logger.info("live_agent_left", reason="owner_did_not_join")
        ctx.shutdown("the owner did not join")
        return

    stt, tts = build_live_stt(ai_settings), build_live_tts(ai_settings)
    assert stt and tts  # DEEPGRAM_API_KEY is checked by `missing_settings` before the worker starts
    session = AgentSession(
        stt=stt,
        tts=tts,
        llm=unused_llm(),
        turn_handling=turn_handling_for(agent_settings),
    )
    call = InterviewCall(
        turns=turns,
        speaker=SessionSpeaker(session),
        room=JobRoom(ctx),
        answer_silence_seconds=agent_settings.answer_silence_seconds,
        turn_drain_seconds=agent_settings.turn_drain_seconds,
        early_speech_seconds=agent_settings.early_speech_seconds,
        wait_hold_seconds=agent_settings.wait_hold_seconds,
        longest_wait_seconds=agent_settings.end_of_turn_max_delay_seconds,
    )
    attach_events(session, ctx.room, owner_id, call)
    timeouts = count_turn_detector_failures()
    ctx.add_shutdown_callback(call.on_disconnect)
    joined_at = time.time()

    async def log_usage() -> None:
        # A shutdown callback: LiveKit closes the session first, so the usage is complete.
        timeouts.detach()
        try:
            logger.info(
                "live_call_usage",
                **call_usage_log_fields(call_usage_fields(session.usage, time.time() - joined_at), call, timeouts),
            )
        except Exception:
            logger.warning("live_call_usage_failed", exc_info=True)

    ctx.add_shutdown_callback(log_usage)
    await session.start(
        agent=InterviewerAgent(call) if not isinstance(opened, CallRefused) else Agent(instructions=""),
        room=ctx.room,
        room_options=room_options_for(owner_id),
    )
    if isinstance(opened, CallRefused):
        await session.say(LIVE_NO_INTERVIEW_LINE, allow_interruptions=False)
        ctx.shutdown("the interview is not open")
        return
    await call.start(opened)


def build_server(turns: LiveTurnService, agent_settings: LiveAgentSettings) -> AgentServer:
    live = ai_settings.realtime
    assert live.url and live.api_key and live.api_secret  # checked by `missing_settings` before this runs
    server = AgentServer(
        ws_url=live.url,
        api_key=live.api_key.get_secret_value(),
        api_secret=live.api_secret.get_secret_value(),
        # Threads, not processes: one process builds the chat model once and every call shares it.
        job_executor_type=JobExecutorType.THREAD,
        # A leaving agent waits up to turn_drain_seconds for a submitted turn to be saved; the process waits longer.
        shutdown_process_timeout=agent_settings.turn_drain_seconds + 5,
    )

    @server.rtc_session(agent_name=live.agent_name)
    async def entrypoint(ctx: JobContext) -> None:
        await run_call(ctx, turns, agent_settings)

    return server


def main() -> None:
    setup_logging(settings.debug)
    if missing := missing_settings(ai_settings):
        sys.exit(f"The live agent can't start: set {', '.join(missing)} in .env")
    tracer = build_tracer(ai_settings, environment=settings.app_env)
    prompt_store = build_prompt_store(ai_settings, tracer, prompt_registry())
    turns = build_live_turn_service(
        chat_model=build_chat_model(ai_settings, tracer=tracer),
        tracer=tracer,
        context=build_context_manager(store=prompt_store),
        prompt_store=prompt_store,
    )
    prompt_store.start()
    warm_up_resamplers()
    try:
        cli.run_app(build_server(turns, live_agent_settings))
    finally:
        prompt_store.stop()
        tracer.close()


if __name__ == "__main__":
    main()

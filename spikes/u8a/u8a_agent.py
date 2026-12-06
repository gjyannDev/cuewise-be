"""U8a spike agent: LiveKit voice pipeline (Deepgram STT -> our LLM step -> Deepgram Aura TTS) with per-turn timings.

Run: `uv run --group spike python -m spikes.u8a.u8a_agent dev --mode a --run a-1` (see README.md). `--mode` and
`--run` are ours; everything else is LiveKit's own CLI (`dev`, `start`, `--help`).
"""

import argparse
import sys
import time
from collections.abc import AsyncGenerator, AsyncIterable, AsyncIterator
from contextlib import aclosing
from pathlib import Path
from typing import Protocol

from langchain_core.prompts import ChatPromptTemplate
from livekit import agents
from livekit.agents import (
    Agent,
    AgentServer,
    AgentSession,
    ConversationItemAddedEvent,
    JobContext,
    JobExecutorType,
    ModelSettings,
    UserInputTranscribedEvent,
    llm,
)
from livekit.plugins import deepgram

from app.ai.ai_config import ai_settings
from app.ai.llm.llm_contract import LLMError, LLMResult
from app.ai.llm.llm_factory import build_chat_model
from app.ai.llm.llm_stream import stream_chat
from spikes.u8a.u8a_config import FIXED_LINE, U8aSettings, load_settings
from spikes.u8a.u8a_timings import TimingRecorder, TurnRecord

AGENT_NAME = "u8a-spike"  # LiveKit Cloud's Agent Console dispatches to an agent by name
_FLOOR_PROMPT = Path(__file__).with_name("u8a_floor_prompt.txt")


class TurnSource(Protocol):
    """What the agent's LLM step asks for: the reply text of one turn, filling the record's stage times."""

    def reply(self, answer: str, record: TurnRecord) -> AsyncIterator[str]: ...


class FloorTurns:
    """Run A: one plain streamed call on the app's own provider chain; no decide, no checks, no save."""

    def __init__(self) -> None:
        self._model = build_chat_model(ai_settings)
        self._prompt = ChatPromptTemplate.from_messages(
            [("system", _FLOOR_PROMPT.read_text(encoding="utf-8")), ("human", "{answer}")]
        )

    async def reply(self, answer: str, record: TurnRecord) -> AsyncGenerator[str]:
        started = time.perf_counter()
        stream = stream_chat(
            self._model,
            self._prompt,
            {"answer": answer},
            max_tokens=ai_settings.llm.max_tokens,
            budget_seconds=ai_settings.llm.total_budget_seconds,
            labels={"task": "u8a_floor"},
        )
        try:
            async with aclosing(stream) as items:
                async for item in items:
                    if isinstance(item, LLMResult) or not item:
                        continue
                    if record.llm_first_token_ms is None:
                        record.llm_first_token_ms = (time.perf_counter() - started) * 1000
                    yield item
        except LLMError as exc:
            record.outcome, record.error_code, record.failed_stage = "failed", type(exc).__name__, "llm"
            yield FIXED_LINE


class _UnusedLLM(llm.LLM):
    """The session wants an LLM object; `SpikeAgent.llm_node` replaces every call to it."""

    def chat(self, **_: object) -> llm.LLMStream:
        raise NotImplementedError("SpikeAgent.llm_node answers every turn")


class SpikeAgent(Agent):
    def __init__(self, mode: str, turns: TurnSource, recorder: TimingRecorder) -> None:
        super().__init__(instructions="")
        self._mode = mode
        self._turns = turns
        self._recorder = recorder
        self._pending: TurnRecord | None = None
        self._last_final_at: float | None = None

    def on_transcribed(self, ev: UserInputTranscribedEvent) -> None:
        if ev.is_final:
            self._last_final_at = ev.created_at

    def on_item_added(self, ev: ConversationItemAddedEvent) -> None:
        item = ev.item
        if item.type != "message" or item.role != "assistant" or self._pending is None:
            return
        record, self._pending = self._pending, None
        record.interrupted = item.interrupted
        metrics = item.metrics
        if "e2e_latency" in metrics:
            record.end_to_end_ms = metrics["e2e_latency"] * 1000
        if "tts_node_ttfb" in metrics:
            record.tts_first_byte_ms = metrics["tts_node_ttfb"] * 1000
        self._recorder.write(record)

    async def llm_node(
        self, chat_ctx: llm.ChatContext, tools: list[llm.Tool], model_settings: ModelSettings
    ) -> AsyncIterable[str]:
        answer = next((m.text_content for m in reversed(chat_ctx.messages()) if m.role == "user"), None)
        if not answer or not answer.strip():  # EC5: nothing to answer, nothing recorded
            return
        if self._pending is not None:  # the last turn never got its assistant message: it was cut off
            self._pending.interrupted = True
            self._recorder.write(self._pending)
        record = self._pending = TurnRecord(mode=self._mode)  # type: ignore[arg-type]
        if self._last_final_at is not None:
            record.stt_final_to_turn_ms = (time.time() - self._last_final_at) * 1000
        async for chunk in self._turns.reply(answer, record):
            yield chunk


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--mode", choices=["a", "b"])
    parser.add_argument("--run")
    args, rest = parser.parse_known_args()
    sys.argv = [sys.argv[0], *rest]  # the rest is LiveKit's own CLI
    if not {"-h", "--help"} & set(rest) and (args.mode is None or args.run is None):
        parser.error("--mode a|b and --run <name> are required")
    return args


def _build_server(settings: U8aSettings, mode: str, turns: TurnSource, recorder: TimingRecorder) -> AgentServer:
    # Threads, not processes: one process builds the chat model once and shares the recorder.
    server = AgentServer(
        ws_url=settings.livekit_url,
        api_key=settings.livekit_api_key.get_secret_value(),
        api_secret=settings.livekit_api_secret.get_secret_value(),
        job_executor_type=JobExecutorType.THREAD,
    )

    @server.rtc_session(agent_name=AGENT_NAME)
    async def entrypoint(ctx: JobContext) -> None:
        key = settings.deepgram_api_key.get_secret_value()
        session = AgentSession(
            stt=deepgram.STT(api_key=key),
            tts=deepgram.TTS(api_key=key),
            llm=_UnusedLLM(),
            # A speculative LLM call would run (and, in Run B, save) a turn from an unfinished transcript.
            turn_handling={"preemptive_generation": {"enabled": False}},
        )
        agent = SpikeAgent(mode, turns, recorder)
        session.on("user_input_transcribed", agent.on_transcribed)
        session.on("conversation_item_added", agent.on_item_added)
        await session.start(agent=agent, room=ctx.room)

    return server


def main() -> None:
    args = _parse_args()
    settings = load_settings()
    if args.mode == "b":
        # Lazy: Run A needs neither the DB nor the interview code
        from spikes.u8a.u8a_turn import RealTurns

        turns: TurnSource = RealTurns(settings.u8a_test_user_email)
    else:
        turns = FloorTurns()
    agents.cli.run_app(_build_server(settings, args.mode, turns, TimingRecorder(args.run)))


if __name__ == "__main__":
    main()

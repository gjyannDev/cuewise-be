"""Opt-in drift test (U4 AC11): every routed prompt version in Langfuse has the same text as its repo file. A real
Langfuse call, so it never runs by default: it needs the Langfuse keys AND the opt-in flag (a developer's `.env` usually
has the keys, and the default `uv run pytest` must stay offline).

Run it after the seed (`python -m app.ai.prompts.prompts_sync --seed`):
    LLM_LIVE_TEST=1 uv run pytest tests/live/test_prompt_drift_live.py -q -s
(PowerShell:  $env:LLM_LIVE_TEST = "1"; uv run pytest tests/live/test_prompt_drift_live.py -q -s)
It runs the same comparison as `python -m app.ai.prompts.prompts_sync --check`, and fails naming each drifted route and
version (never any text).
"""

import os

import pytest

from app.ai.ai_config import ai_settings
from app.ai.prompts.prompts_registry import prompt_registry
from app.ai.prompts.prompts_sync import SdkRemote, check
from app.ai.tracing.tracing_tracer import build_tracer
from app.core.config import settings

pytestmark = pytest.mark.skipif(
    os.getenv("LLM_LIVE_TEST") != "1" or not ai_settings.langfuse.enabled,
    reason="real Langfuse call: set LLM_LIVE_TEST=1 and both LANGFUSE_* keys",
)


def test_every_routed_version_in_langfuse_matches_its_repo_file():
    tracer = build_tracer(ai_settings, environment=settings.app_env)
    assert tracer.enabled, "Langfuse tracing did not start; check the LANGFUSE_* settings"

    drift = check(prompt_registry(), SdkRemote(tracer.sdk_client))
    tracer.close()

    assert drift == [], "Langfuse differs from the repo (run `python -m app.ai.prompts.prompts_sync --seed` or fix the text):\n" + "\n".join(drift)

"""The app lifespan builds the prompt store and the context manager that uses it, starts the background refresh, and
stops it on shutdown (U4 Step 10; AC7, AC16, EC1)."""

import time
from contextlib import nullcontext
from types import SimpleNamespace

from fastapi.testclient import TestClient

from app import main
from app.ai.ai_config import ai_settings
from app.ai.prompts.prompts_context import ContextManager
from app.ai.prompts.prompts_registry import prompt_registry
from app.ai.prompts.prompts_store import PromptStore
from app.ai.tracing.tracing_tracer import Tracer
from app.modules.interviews.ai.context.interviews_context import CONTEXT_MANAGER
from app.modules.interviews.dependencies.interviews_shared_dependencies import (
    get_context_manager,
)
from tests.ai.prompts.test_prompt_store import LangfusePrompt
from tests.ai.tracing.test_tracing import FakeClient


def test_the_lifespan_builds_the_store_and_a_context_manager_that_uses_it():
    with TestClient(main.app) as http:
        assert http.get("/health").status_code == 200

        assert isinstance(main.app.state.prompt_store, PromptStore)
        assert isinstance(main.app.state.context_manager, ContextManager)
        assert get_context_manager(SimpleNamespace(app=main.app)) is main.app.state.context_manager  # type: ignore[arg-type]


def test_without_a_lifespan_the_context_manager_is_the_repo_one():
    assert get_context_manager(SimpleNamespace(app=SimpleNamespace(state=SimpleNamespace()))) is CONTEXT_MANAGER  # type: ignore[arg-type]


def test_repo_mode_never_asks_langfuse_for_a_prompt(monkeypatch):  # AC16, EC15
    client = FakeClient()
    tracer = Tracer(client, propagate=lambda **_: nullcontext())
    monkeypatch.setattr(main, "build_tracer", lambda _settings, environment: tracer)
    monkeypatch.setattr(ai_settings.prompts, "source", "repo")

    with TestClient(main.app):
        pass

    assert client.prompt_calls == []


def test_a_served_label_is_picked_up_in_the_background_and_the_refresh_stops_on_shutdown(monkeypatch):  # EC1
    registry = prompt_registry()
    client = FakeClient()
    client.prompts["interviews/feedback_write"] = LangfusePrompt(
        "interviews/feedback_write", 7, registry.text("feedback_write_v1")
    )
    tracer = Tracer(client, propagate=lambda **_: nullcontext())
    monkeypatch.setattr(main, "build_tracer", lambda _settings, environment: tracer)
    monkeypatch.setattr(ai_settings.prompts, "source", "production")

    with TestClient(main.app) as http:
        assert http.get("/health").status_code == 200  # startup did not wait for Langfuse
        store: PromptStore = main.app.state.prompt_store
        deadline = time.monotonic() + 3
        while store.resolve("interviews/feedback_write").source != "langfuse" and time.monotonic() < deadline:
            time.sleep(0.01)

        resolved = store.resolve("interviews/feedback_write")
        assert (resolved.source, resolved.version) == ("langfuse", "feedback_write_v1")
        assert {call["label"] for call in client.prompt_calls} == {"production"}
        thread = store._thread
        assert thread is not None and thread.is_alive()

    assert not thread.is_alive()

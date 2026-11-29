"""The prompt store: which text a route sends, from Langfuse when it matches a registry version, else from the repo (U4)."""

import threading
from dataclasses import dataclass

import pytest

from app.ai.prompts.prompts_registry import load_registry
from app.ai.prompts.prompts_store import PromptSource, PromptStore
from app.ai.tracing.tracing_tracer import Tracer
from tests.ai.prompts.test_prompt_registry import _write
from tests.ai.tracing.test_tracing import FakeClient


@dataclass
class LangfusePrompt:
    """What `get_prompt` returns for a text prompt: its text and version."""

    name: str
    version: int
    prompt: str


FILES = {
    "writer_v1": ("Old writer for {{role}} at {{level}}.", "t/writer/plain", "archived"),
    "writer_v2": ("Writer v2 for {{role}} at {{level}}.", "t/writer/plain", "live"),
    "writer_v3": ("Writer v3 for {{role}} at {{level}}.", "t/writer/plain", "live"),
    "writer_notes_v1": ("Notes for {{role}} at {{level}}.", "t/writer/notes", "live"),
    "score_v1": ("Score {{answer_count}}.", "t/score", "live"),
    "baseline_v1": ("Baseline {{n}}.", "t/baseline", "experiment"),
}
ROUTES = {
    "t/writer": {"plain": "writer_v2", "notes": "writer_notes_v1"},
    "t/score": "score_v1",
    "t/baseline": "baseline_v1",
}


@pytest.fixture
def registry(tmp_path):
    _write(tmp_path, FILES, ROUTES, experiment_routes=["t/baseline"])
    return load_registry(tmp_path)


@pytest.fixture
def client():
    return FakeClient()


def served(client, name, version_file, registry, version=3) -> LangfusePrompt:
    prompt = LangfusePrompt(name, version, registry.text(version_file))
    client.prompts[name] = prompt
    return prompt


def store(registry, client, source: PromptSource = "production") -> PromptStore:
    return PromptStore(registry, Tracer(client), source=source, ttl_seconds=60, timeout_seconds=2)


def warnings(app_logs) -> list[str]:
    return [repr(r.__dict__) for r in app_logs.records if r.levelname == "WARNING"]


def test_repo_mode_makes_no_langfuse_call_and_sends_the_repo_version(registry, client):  # EC15, AC16
    served(client, "t/score", "score_v1", registry)
    prompts = store(registry, client, source="repo")

    prompts.refresh()
    resolved = prompts.resolve("t/score")

    assert client.prompt_calls == []
    assert (resolved.version, resolved.source, resolved.link) == ("score_v1", "repo", None)
    assert resolved.text == registry.text("score_v1")


def test_a_matching_langfuse_text_is_served_with_its_link(registry, client):  # AC8
    langfuse = served(client, "t/score", "score_v1", registry)
    prompts = store(registry, client)

    prompts.refresh()
    resolved = prompts.resolve("t/score")

    assert (resolved.version, resolved.source, resolved.link) == ("score_v1", "langfuse", langfuse)
    assert client.prompt_calls[0]["label"] == "production"
    # Our own last-good is the cache: the SDK is told never to serve its copy, so a moved label shows within one refresh.
    assert client.prompt_calls[0]["cache_ttl_seconds"] == 0 and client.prompt_calls[0]["fetch_timeout_seconds"] == 2


def test_staging_mode_fetches_the_staging_label(registry, client):  # AC16
    served(client, "t/score", "score_v1", registry)

    store(registry, client, source="staging").refresh()

    assert {call["label"] for call in client.prompt_calls} == {"staging"}


def test_a_variant_route_is_fetched_by_its_folder_name(registry, client):
    served(client, "t/writer/notes", "writer_notes_v1", registry)
    prompts = store(registry, client)

    prompts.refresh()

    assert prompts.resolve("t/writer", "notes").source == "langfuse"
    assert "t/writer/notes" in {call["name"] for call in client.prompt_calls}
    assert prompts.resolve("t/writer", "plain").source == "repo"  # nothing served for plain


def test_a_version_no_longer_routed_is_served_when_langfuse_labels_it(registry, client):
    # The repo route already says v2; Langfuse's production still points at v3 of the same route.
    served(client, "t/writer/plain", "writer_v3", registry)
    prompts = store(registry, client)

    prompts.refresh()

    assert prompts.resolve("t/writer", "plain").version == "writer_v3"


def test_an_unknown_text_keeps_the_last_good_text_and_warns_by_name_only(registry, client, app_logs):  # EC4
    good = served(client, "t/score", "score_v1", registry, version=1)
    prompts = store(registry, client)
    prompts.refresh()
    client.prompts["t/score"] = LangfusePrompt("t/score", 2, "SECRET edited in the Langfuse UI")

    prompts.refresh()

    resolved = prompts.resolve("t/score")
    assert (resolved.version, resolved.link) == ("score_v1", good)
    [warning] = [w for w in warnings(app_logs) if "t/score" in w]
    assert "production" in warning and "SECRET" not in warning


def test_an_unknown_text_with_nothing_cached_falls_back_to_the_repo_version(registry, client):  # EC4
    client.prompts["t/score"] = LangfusePrompt("t/score", 2, "edited text")
    prompts = store(registry, client)

    prompts.refresh()

    assert prompts.resolve("t/score").source == "repo"


def test_a_text_that_matches_another_routes_version_is_rejected(registry, client, app_logs):
    client.prompts["t/score"] = LangfusePrompt("t/score", 4, registry.text("writer_v2"))
    prompts = store(registry, client)

    prompts.refresh()

    assert prompts.resolve("t/score").source == "repo"
    assert any("t/score" in w for w in warnings(app_logs))


def test_an_archived_version_is_not_served_even_when_langfuse_has_its_text(registry, client):
    client.prompts["t/writer/plain"] = LangfusePrompt("t/writer/plain", 1, registry.text("writer_v1"))
    prompts = store(registry, client)

    prompts.refresh()

    assert prompts.resolve("t/writer", "plain").version == "writer_v2"


def test_a_failed_refresh_keeps_the_last_good_text(registry, client, app_logs):  # EC2
    served(client, "t/score", "score_v1", registry)
    prompts = store(registry, client)
    prompts.refresh()

    client.fail = True
    prompts.refresh()

    assert prompts.resolve("t/score").source == "langfuse"
    assert any("t/score" in w for w in warnings(app_logs))


def test_a_failed_refresh_with_nothing_cached_gives_the_repo_version(registry, client):  # EC1, EC2
    client.fail = True
    prompts = store(registry, client)

    prompts.refresh()

    assert prompts.resolve("t/score").source == "repo"


def test_a_missing_label_falls_back_and_the_warning_names_route_and_label(registry, client, app_logs):  # EC16
    prompts = store(registry, client, source="staging")

    prompts.refresh()

    assert prompts.resolve("t/score").source == "repo"
    [warning] = [w for w in warnings(app_logs) if "'t/score'" in w]
    assert "staging" in warning


def test_tracing_off_uses_the_repo_with_no_fetch_and_no_warning(registry, app_logs):  # EC3
    prompts = PromptStore(registry, Tracer(None), source="production", ttl_seconds=60, timeout_seconds=2)

    prompts.refresh()
    prompts.start()

    assert prompts.resolve("t/score").source == "repo"
    assert warnings(app_logs) == []


def test_the_experiment_route_is_never_fetched(registry, client):
    served(client, "t/baseline", "baseline_v1", registry)
    prompts = store(registry, client)

    prompts.refresh()

    assert "t/baseline" not in {call["name"] for call in client.prompt_calls}
    assert prompts.resolve("t/baseline").source == "repo"


def test_resolve_never_calls_the_client(registry, client):
    served(client, "t/score", "score_v1", registry)
    prompts = store(registry, client)

    prompts.resolve("t/score")
    prompts.resolve("t/writer", "plain")

    assert client.prompt_calls == []


def test_one_warning_per_failing_route_per_refresh(registry, client, app_logs):
    client.fail = True
    prompts = store(registry, client)

    prompts.refresh()

    for route in ("'t/score'", "'t/writer/plain'", "'t/writer/notes'"):
        assert len([w for w in warnings(app_logs) if route in w]) == 1


def test_no_prompt_or_user_text_reaches_the_logs(registry, client, app_logs):
    client.prompts["t/score"] = LangfusePrompt("t/score", 2, "PROMPT-BODY-SECRET")
    client.prompts["t/writer/plain"] = LangfusePrompt("t/writer/plain", 2, registry.text("writer_v1") + "x")
    prompts = store(registry, client)

    prompts.refresh()

    assert "SECRET" not in repr([r.__dict__ for r in app_logs.records])
    assert registry.text("writer_v1") not in repr([r.__dict__ for r in app_logs.records])


def test_the_dependency_returns_the_apps_store_or_a_repo_only_one():
    from types import SimpleNamespace

    from app.ai.ai_dependencies import get_prompt_store

    built = object()
    app_with = SimpleNamespace(state=SimpleNamespace(prompt_store=built))
    app_without = SimpleNamespace(state=SimpleNamespace())

    assert get_prompt_store(SimpleNamespace(app=app_with)) is built  # pyright: ignore[reportArgumentType]
    fallback = get_prompt_store(SimpleNamespace(app=app_without))  # pyright: ignore[reportArgumentType]
    assert fallback.resolve("interviews/feedback_write").source == "repo"


def test_a_pinned_version_is_its_repo_text_even_when_archived_or_not_routed(registry, client):  # EC13
    served(client, "t/score", "score_v1", registry)
    prompts = store(registry, client)
    prompts.refresh()

    pinned = prompts.pinned("writer_v1")

    assert (pinned.version, pinned.source, pinned.link) == ("writer_v1", "repo", None)
    assert pinned.text == registry.text("writer_v1")


def test_the_repo_only_store_is_shared_and_never_calls_langfuse():
    from app.ai.prompts.prompts_store import repo_prompt_store

    assert repo_prompt_store() is repo_prompt_store()
    assert repo_prompt_store().resolve("interviews/feedback_write").source == "repo"


class BlockingClient(FakeClient):
    """A Langfuse that hangs until released: what an unreachable server looks like to the refresh thread."""

    def __init__(self):
        super().__init__()
        self.release = threading.Event()
        self.entered = threading.Event()

    def get_prompt(self, name, **kwargs):
        self.entered.set()
        self.release.wait(5)
        raise RuntimeError("langfuse down")


def test_start_returns_at_once_even_when_langfuse_hangs(registry):  # EC1
    client = BlockingClient()
    prompts = store(registry, client)

    prompts.start()
    try:
        assert client.entered.wait(2)  # the refresh is running in the background...
        assert prompts.resolve("t/score").source == "repo"  # ...and a request is not waiting on it
    finally:
        client.release.set()
        prompts.stop()

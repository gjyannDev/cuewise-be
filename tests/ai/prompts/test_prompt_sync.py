"""The prompt sync script (U4 Step 12): push registry versions to Langfuse as `staging`, promote one to `production` only
on request, seed today's routes, and check for drift without writing. Against a fake Langfuse SDK client."""

from types import SimpleNamespace

import pytest

from app.ai.prompts.prompts_registry import load_registry
from app.ai.prompts.prompts_sync import main
from app.ai.tracing.tracing_tracer import Tracer
from tests.ai.prompts.test_prompt_registry import _write

FILES = {
    "writer_v1": ("Old writer for {{role}}.", "t/writer/plain", "archived"),
    "writer_v2": ("Writer v2 for {{role}}.", "t/writer/plain", "live"),
    "writer_v3": ("Writer v3 for {{role}}.", "t/writer/plain", "live"),
    "writer_notes_v1": ("Notes for {{role}}.", "t/writer/notes", "live"),
    "baseline_v1": ("Baseline {{role}}.", "t/baseline", "experiment"),
}
ROUTES = {"t/writer": {"plain": "writer_v2", "notes": "writer_notes_v1"}, "t/baseline": "baseline_v1"}


class FakeSdk:
    """The slice of the Langfuse SDK the sync uses. A label lives on one version of a prompt, like the real thing."""

    def __init__(self):
        self.prompts: dict[str, list[dict]] = {}
        self.writes: list[str] = []
        self.api = SimpleNamespace(prompts=SimpleNamespace(list=self._list))

    def _list(self, *, name=None, **_):
        rows = [SimpleNamespace(name=n, versions=[v["version"] for v in vs]) for n, vs in self.prompts.items() if name in (None, n)]
        return SimpleNamespace(data=rows)

    def get_prompt(self, name, *, version=None, label=None, type="text", **_):
        for v in self.prompts[name]:
            if v["version"] == version:
                return SimpleNamespace(name=name, **v)
        raise KeyError(f"{name} v{version}")

    def create_prompt(self, *, name, prompt, labels=(), type="text", config=None, **_):
        self.writes.append(f"create {name} {sorted(labels)}")
        versions = self.prompts.setdefault(name, [])
        self._take(name, labels)
        versions.append({"version": len(versions) + 1, "prompt": prompt, "labels": list(labels), "config": config or {}})

    def update_prompt(self, *, name, version, new_labels=()):
        self.writes.append(f"label {name} v{version} {sorted(new_labels)}")
        self._take(name, new_labels)
        next(v for v in self.prompts[name] if v["version"] == version)["labels"] += list(new_labels)

    def _take(self, name, labels):
        for v in self.prompts[name]:
            v["labels"] = [label for label in v["labels"] if label not in labels]

    def label_of(self, name: str, label: str) -> str | None:
        """The registry version that carries `label` on this prompt."""
        for v in self.prompts.get(name, []):
            if label in v["labels"]:
                return v["config"]["registry_version"]
        return None


@pytest.fixture
def registry(tmp_path):
    _write(tmp_path, FILES, ROUTES, experiment_routes=["t/baseline"])
    return load_registry(tmp_path)


@pytest.fixture
def sdk():
    return FakeSdk()


def run(registry, sdk, *argv) -> tuple[int, str]:
    lines: list[str] = []
    code = main(list(argv), tracer=Tracer(sdk), registry=registry, out=lines.append)
    return code, "\n".join(lines)


def test_the_default_run_pushes_every_missing_servable_version_as_staging_only(registry, sdk):  # AC10, EC11
    code, out = run(registry, sdk)

    assert code == 0
    assert sdk.label_of("t/writer/plain", "staging") == "writer_v3"  # the last pushed moves staging
    assert [v["config"]["registry_version"] for v in sdk.prompts["t/writer/plain"]] == ["writer_v2", "writer_v3"]
    assert "t/writer/notes" in sdk.prompts and "t/baseline" in sdk.prompts
    assert "writer_v1" not in repr(sdk.prompts)  # archived: repo only
    assert sdk.label_of("t/writer/plain", "production") is None  # EC11
    assert all("production" not in w for w in sdk.writes)
    assert "pushed" in out


def test_a_pushed_version_carries_the_files_text_and_its_hash(registry, sdk):
    run(registry, sdk)

    version = sdk.prompts["t/writer/notes"][0]
    assert version["prompt"] == registry.text("writer_notes_v1")
    assert version["config"] == {"registry_version": "writer_notes_v1", "sha256": registry.entry("writer_notes_v1").sha256}


def test_a_second_run_pushes_nothing(registry, sdk):
    run(registry, sdk)
    sdk.writes.clear()

    code, out = run(registry, sdk)

    assert code == 0 and sdk.writes == [] and "nothing to push" in out


def test_promote_moves_production_to_the_named_pushed_version(registry, sdk):  # AC10
    run(registry, sdk)

    code, out = run(registry, sdk, "--promote", "writer_v3")

    assert code == 0 and sdk.label_of("t/writer/plain", "production") == "writer_v3"
    assert "writer_v3" in out


def test_promote_refuses_a_version_that_was_never_pushed(registry, sdk):
    code, out = run(registry, sdk, "--promote", "writer_v2")

    assert code == 2 and "push" in out and sdk.writes == []


@pytest.mark.parametrize("version", ["writer_v1", "baseline_v1", "nope_v9"])
def test_promote_refuses_archived_experiment_and_unknown_versions(registry, sdk, version):
    run(registry, sdk)
    sdk.writes.clear()

    code, out = run(registry, sdk, "--promote", version)

    assert code == 2 and version in out and sdk.writes == []


def test_seed_pushes_and_promotes_the_routed_live_versions(registry, sdk):
    code, _ = run(registry, sdk, "--seed")

    assert code == 0
    assert sdk.label_of("t/writer/plain", "production") == "writer_v2"  # the routed one, not the newest live
    assert sdk.label_of("t/writer/notes", "production") == "writer_notes_v1"
    assert sdk.label_of("t/baseline", "production") is None  # an experiment route is staging only
    assert sdk.label_of("t/baseline", "staging") == "baseline_v1"
    assert sdk.label_of("t/writer/plain", "staging") == "writer_v2"  # staging serves the same text after a seed


def test_check_reports_nothing_after_a_seed_and_writes_nothing(registry, sdk):
    run(registry, sdk, "--seed")
    sdk.writes.clear()

    code, out = run(registry, sdk, "--check")

    assert code == 0 and sdk.writes == [] and "no drift" in out


def test_check_exits_non_zero_on_edited_text_naming_route_and_version_and_writes_nothing(registry, sdk):  # EC12
    run(registry, sdk, "--seed")
    sdk.prompts["t/writer/plain"][0]["prompt"] = "Edited in the Langfuse UI for {{role}}."
    sdk.writes.clear()

    code, out = run(registry, sdk, "--check")

    assert code == 1 and sdk.writes == []
    assert "t/writer/plain" in out and "writer_v2" in out and "Edited in the Langfuse UI" not in out


def test_check_reports_a_routed_version_that_was_never_pushed(registry, sdk):
    code, out = run(registry, sdk, "--check")

    assert code == 1 and "writer_v2" in out and "not in Langfuse" in out


def test_the_script_refuses_to_run_with_tracing_off(registry):
    lines: list[str] = []

    code = main([], tracer=Tracer(None), registry=registry, out=lines.append)

    assert code == 2 and "LANGFUSE" in "\n".join(lines)


def test_conflicting_flags_are_refused(registry, sdk):
    code, _ = run(registry, sdk, "--check", "--seed")

    assert code == 2 and sdk.writes == []


@pytest.mark.parametrize("flags", [(), ("--check",), ("--seed",), ("--promote", "writer_v2")])
def test_a_langfuse_failure_exits_2_naming_only_the_error_type(registry, sdk, flags):
    # Exit 1 means drift for `--check`; an outage must not look like it, and must not print the SDK's message.
    def fail(**_):
        raise ConnectionError("https://secret-host.example/?key=sk-lf-hidden")

    sdk.api.prompts.list = fail

    code, out = run(registry, sdk, *flags)

    assert code == 2 and "ConnectionError" in out and "secret-host" not in out and "sk-lf" not in out
    assert sdk.writes == []

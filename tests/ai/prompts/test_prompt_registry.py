"""The JSON prompt registry: typed lookup and the guards that keep files, hashes, variables and routes in step (U4)."""

import hashlib
import json

import pytest

from app.ai.prompts.prompts_registry import PROMPTS_DIR, Status, load_registry


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _entry(text: str, route: str, status: str = "live", variables: list[str] | None = None, file: str = "") -> dict:
    return {
        "file": file,
        "sha256": _sha(text),
        "date": "2026-11-28",
        "note": "why it exists",
        "variables": variables if variables is not None else sorted(
            {part.split("}}")[0] for part in text.split("{{")[1:]}
        ),
        "status": status,
        "route": route,
    }


def _write(
    folder, files: dict[str, tuple[str, str, str]], routes: dict, overrides: dict | None = None, **extra
) -> None:
    """Write `<name>.md` files and a registry describing them; `overrides` patches single entries."""
    versions = {}
    for name, (text, route, status) in files.items():
        (folder / f"{name}.md").write_text(text, encoding="utf-8", newline="")
        versions[name] = _entry(text.replace("\r\n", "\n"), route, status, file=f"{name}.md")
    for name, patch in (overrides or {}).items():
        versions[name].update(patch)
    (folder / "prompt_registry.json").write_text(json.dumps({"versions": versions, "routes": routes, **extra}))


@pytest.fixture
def ok(tmp_path):
    _write(
        tmp_path,
        {
            "writer_v1": ("You write for {{role}} at {{level}}. Reply {\"a\": 1}", "t/writer/plain", "archived"),
            "writer_v2": ("Write for {{role}} at {{level}}.", "t/writer/plain", "live"),
            "writer_notes_v1": ("Notes for {{role}} at {{level}}.", "t/writer/notes", "live"),
            "score_v1": ("Score {{answer_count}}.", "t/score", "live"),
            "baseline_v1": ("Old {{n}}.", "t/baseline", "experiment"),
        },
        {
            "t/writer": {"plain": "writer_v2", "notes": "writer_notes_v1"},
            "t/score": "score_v1",
            "t/baseline": "baseline_v1",
        },
        experiment_routes=["t/baseline"],
    )
    return tmp_path


def test_a_consistent_registry_has_no_problems_and_typed_entries(ok):
    registry = load_registry(ok)

    assert registry.validate() == []
    entry = registry.entry("writer_v2")
    assert entry.status is Status.live
    assert entry.variables == ("level", "role")
    assert entry.route == "t/writer/plain"
    assert registry.text("writer_v2") == "Write for {{role}} at {{level}}."


def test_a_declared_variable_the_file_lacks_and_an_undeclared_one_are_named(ok):  # EC6
    _rewrite(ok, "score_v1", variables=["answer_count", "tone"])
    _write_file(ok, "score_v1", "Score {{answer_count}} for {{role}}.", rehash=True)

    problems = load_registry(ok).validate()

    assert "score_v1: declares {{tone}} but score_v1.md lacks it" in problems
    assert "score_v1: score_v1.md uses {{role}} but it is not declared" in problems


def test_a_file_edited_in_place_fails_its_hash(ok):  # EC7
    _write_file(ok, "score_v1", "Score {{answer_count}}, kindly.")

    assert load_registry(ok).validate() == ["score_v1: score_v1.md does not match its sha256 (edited in place?)"]


def test_a_missing_file_and_an_unlisted_file_are_named(ok):
    (ok / "score_v1.md").unlink()
    (ok / "stray_v1.md").write_text("hi", encoding="utf-8")

    problems = load_registry(ok).validate()

    assert "score_v1: score_v1.md is missing" in problems
    assert "stray_v1.md has no registry entry" in problems


def test_a_route_to_an_archived_or_unknown_version_is_named(ok):  # EC9
    _rewrite_routes(ok, {"t/writer": {"plain": "writer_v1", "notes": "gone_v1"}, "t/score": "score_v1", "t/baseline": "baseline_v1"})

    problems = load_registry(ok).validate()

    assert "t/writer/plain routes to writer_v1, which is archived" in problems
    assert "t/writer/notes routes to gone_v1, which is not in the registry" in problems


def test_an_experiment_is_only_routable_on_an_experiment_route(ok):
    _rewrite(ok, "baseline_v1", route="t/score", variables=["n"])
    _rewrite_routes(ok, {"t/writer": {"plain": "writer_v2", "notes": "writer_notes_v1"}, "t/score": "baseline_v1", "t/baseline": "baseline_v1"})

    problems = load_registry(ok).validate()

    assert "t/score routes to baseline_v1, which is experiment" in problems


def test_a_routed_version_whose_route_field_names_another_route_is_named(ok):
    _rewrite_routes(ok, {"t/writer": {"plain": "writer_v2", "notes": "writer_v2"}, "t/score": "score_v1", "t/baseline": "baseline_v1"})

    assert "t/writer/notes routes to writer_v2, whose route is t/writer/plain" in load_registry(ok).validate()


def test_a_route_field_naming_no_route_is_named(ok):
    _rewrite(ok, "writer_v1", route="t/nowhere")

    assert "writer_v1: route t/nowhere is not in routes" in load_registry(ok).validate()


def test_servable_versions_of_one_route_must_declare_the_same_variables(ok):
    _write(
        ok,
        {
            "score_v1": ("Score {{answer_count}}.", "t/score", "live"),
            "score_v2": ("Score {{answer_count}} as {{tone}}.", "t/score", "experiment"),
            "score_v0": ("Score.", "t/score", "archived"),
        },
        {"t/score": "score_v1"},
    )
    for stale in ("writer_v1", "writer_v2", "writer_notes_v1", "baseline_v1"):
        (ok / f"{stale}.md").unlink()

    # Archived versions are never served, so an older contract there is fine.
    assert load_registry(ok).validate() == ["t/score: versions declare different variables (score_v1, score_v2)"]


def test_route_looks_up_by_path_and_variant_and_names_the_langfuse_prompt(ok):
    registry = load_registry(ok)

    assert registry.route("t/writer", "notes") == "writer_notes_v1"
    assert registry.route("t/score") == "score_v1"
    assert registry.langfuse_name("t/writer", "notes") == "t/writer/notes"
    assert registry.langfuse_name("t/score") == "t/score"
    assert registry.routes() == [("t/writer", "plain"), ("t/writer", "notes"), ("t/score", None), ("t/baseline", None)]
    assert registry.is_experiment_route("t/baseline") and not registry.is_experiment_route("t/score")
    with pytest.raises(KeyError):
        registry.route("t/writer", "profile")


def test_a_crlf_checkout_hashes_and_reads_like_lf(tmp_path):
    _write(tmp_path, {"a_v1": ("line one\r\nline {{x}}\r\n", "t/a", "live")}, {"t/a": "a_v1"})

    registry = load_registry(tmp_path)

    assert registry.validate() == []
    assert registry.text("a_v1") == "line one\nline {{x}}\n"


def test_the_real_registry_is_consistent():  # AC1, AC5
    registry = load_registry(PROMPTS_DIR)

    assert registry.validate() == []
    assert (
        len(list(PROMPTS_DIR.glob("*.md"))) == 43
    )  # C3 added feedback_score_v3 and feedback_write_v2; U5d added interviewer_v11, v12, v13 and their JSON twins; AF0 added format_parts_v1; AF1 added interviewer_v14-v19 and their JSON twins; AF2 added feedback_score_v4 and follow_up_decision_v2


# --- helpers that patch the fixture's files ---


def _rewrite(folder, name: str, **patch) -> None:
    data = json.loads((folder / "prompt_registry.json").read_text())
    data["versions"][name].update(patch)
    (folder / "prompt_registry.json").write_text(json.dumps(data))


def _rewrite_routes(folder, routes: dict) -> None:
    data = json.loads((folder / "prompt_registry.json").read_text())
    data["routes"] = routes
    (folder / "prompt_registry.json").write_text(json.dumps(data))


def _write_file(folder, name: str, text: str, rehash: bool = False) -> None:
    (folder / f"{name}.md").write_text(text, encoding="utf-8")
    if rehash:
        _rewrite(folder, name, sha256=_sha(text))

"""Server startup refuses an unknown or misspelled key in `.env`, naming it (spec AC6; EC1, EC2, EC3, EC4)."""

from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app import main
from app.ai.prompts.prompts_sync import main as prompt_sync_main
from app.ai.tracing.tracing_tracer import Tracer


@pytest.fixture
def in_temp_dir(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """The lifespan reads `.env` from the current directory; CI has none, so each test builds its own."""
    monkeypatch.chdir(tmp_path)
    return tmp_path


def _write_env(directory: Path, text: str) -> None:
    (directory / ".env").write_text(text, encoding="utf-8")


@pytest.mark.parametrize("key", ["OPENROUTER_API_KEY", "LLM_MODEL", "LLM_BASE_URL", "LLM_MAX_TOKNES"])
def test_an_unknown_or_misspelled_key_stops_startup_naming_it(in_temp_dir: Path, key: str) -> None:  # EC1, EC2
    _write_env(in_temp_dir, f"LLM_MAX_TOKENS=800\n{key}=hunter2-secret\n")

    with pytest.raises(ValueError) as error, TestClient(main.app):
        pass

    assert key in str(error.value)
    assert "hunter2-secret" not in str(error.value)


def test_a_lowercase_spelling_of_a_known_name_passes(in_temp_dir: Path) -> None:  # EC2
    _write_env(in_temp_dir, "llm_max_tokens=800\nDatabase_Url=postgresql+psycopg://x:y@h:1/d\n")

    with TestClient(main.app) as http:
        assert http.get("/health").status_code == 200


def test_without_an_env_file_the_check_is_skipped(in_temp_dir: Path) -> None:  # EC3
    assert not (in_temp_dir / ".env").exists()

    with TestClient(main.app) as http:
        assert http.get("/health").status_code == 200


def test_the_dev_clis_do_not_run_the_check(in_temp_dir: Path) -> None:  # EC4
    _write_env(in_temp_dir, "LLM_MAX_TOKNES=1\n")
    lines: list[str] = []

    # A disabled tracer makes prompt sync stop on its own (exit 2) with no network call; the misspelled key never matters.
    assert prompt_sync_main(["--check"], tracer=Tracer(None), out=lines.append) == 2
    assert not any("LLM_MAX_TOKNES" in line for line in lines)

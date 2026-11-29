from pathlib import Path

import pytest
from pydantic import AliasChoices, BaseModel, Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

from app.core.settings_base import (
    BlankIsUnset,
    SettingsGroup,
    check_env_file,
    env_names,
    load_subgroups,
)


class _Holder(BaseModel):
    key: BlankIsUnset[SecretStr]
    budget: BlankIsUnset[int]


@pytest.mark.parametrize("blank", ["", "   ", "\t"])
def test_a_blank_value_means_not_set(blank: str) -> None:
    holder = _Holder(key=blank, budget=blank)

    assert holder.key is None
    assert holder.budget is None


def test_a_real_value_is_kept_and_still_validated() -> None:
    holder = _Holder(key="secret", budget="7")

    assert holder.key is not None
    assert holder.key.get_secret_value() == "secret"
    assert holder.budget == 7
    with pytest.raises(ValueError):
        _Holder(key="secret", budget="not a number")


class _Prefixed(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="LLM_")

    max_tokens: int = 1
    timeout_seconds: float = 1


class _Aliased(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="SPEECH_")

    budget: int = Field(default=1, validation_alias="TRANSCRIPTION_TOTAL_BUDGET_SECONDS")
    retries: int = 1


def test_env_names_come_from_the_prefix_plus_the_field_name() -> None:
    assert env_names(_Prefixed) == {"LLM_MAX_TOKENS", "LLM_TIMEOUT_SECONDS"}


def test_an_alias_replaces_the_prefix_for_its_field_only() -> None:
    assert env_names(_Aliased) == {"TRANSCRIPTION_TOTAL_BUDGET_SECONDS", "SPEECH_RETRIES"}


def test_env_names_accepts_an_instance_as_well_as_a_class() -> None:
    assert env_names(_Prefixed()) == env_names(_Prefixed)


class _Outer(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="OUTER_")

    own: int = 1
    inner: _Prefixed = Field(default_factory=_Prefixed)


class _Aggregate(BaseModel):
    outer: _Outer = Field(default_factory=_Outer)
    aliased: _Aliased = Field(default_factory=_Aliased)


def test_env_names_walks_into_a_group_held_by_a_group() -> None:
    assert env_names(_Outer) == {"OUTER_OWN", "LLM_MAX_TOKENS", "LLM_TIMEOUT_SECONDS"}


def test_env_names_walks_through_a_plain_aggregate_of_groups() -> None:
    assert env_names(_Aggregate()) == {
        "OUTER_OWN",
        "LLM_MAX_TOKENS",
        "LLM_TIMEOUT_SECONDS",
        "TRANSCRIPTION_TOTAL_BUDGET_SECONDS",
        "SPEECH_RETRIES",
    }


KNOWN = {"LLM_MAX_TOKENS", "DATABASE_URL"}


def _env_file(tmp_path: Path, text: str) -> Path:
    path = tmp_path / ".env"
    path.write_text(text, encoding="utf-8")
    return path


def test_known_names_pass_in_any_case(tmp_path: Path) -> None:
    path = _env_file(tmp_path, "LLM_MAX_TOKENS=1\ndatabase_url=x\n# a comment\n\nLlm_Max_Tokens=2\n")

    check_env_file(KNOWN, path)


def test_a_missing_file_skips_the_check(tmp_path: Path) -> None:
    check_env_file(KNOWN, tmp_path / ".env")


def test_every_unknown_key_is_named_but_never_its_value(tmp_path: Path) -> None:
    path = _env_file(tmp_path, "LLM_MAX_TOKNES=hunter2\nOPENROUTER_API_KEY=sk-secret\nLLM_MAX_TOKENS=1\n")

    with pytest.raises(ValueError) as error:
        check_env_file(KNOWN, path)

    message = str(error.value)
    assert "LLM_MAX_TOKNES" in message
    assert "OPENROUTER_API_KEY" in message
    assert "LLM_MAX_TOKENS=" not in message
    assert "hunter2" not in message
    assert "sk-secret" not in message


class _Group(SettingsGroup):
    model_config = SettingsConfigDict(env_prefix="GRP_")

    count: int = Field(default=1, gt=0)
    key: BlankIsUnset[SecretStr] = None


def test_a_group_ignores_keys_it_does_not_own(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    path = _env_file(tmp_path, "OTHER_GROUP_THING=1\nGRP_COUNT=3\n")
    monkeypatch.setenv("UNRELATED", "x")

    assert _Group.load(env_file=path).count == 3


def test_load_without_an_env_file_reads_only_the_environment(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    path = _env_file(tmp_path, "GRP_COUNT=3\n")
    monkeypatch.setenv("GRP_COUNT", "5")

    assert _Group.load(env_file=path).count == 5  # the OS environment wins over .env (EC7)
    monkeypatch.delenv("GRP_COUNT")
    assert _Group.load(env_file=None).count == 1


def test_a_blank_key_in_the_environment_means_not_set(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GRP_KEY", "  ")

    assert _Group.load(env_file=None).key is None


def test_a_validation_error_never_shows_the_input_value(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GRP_COUNT", "-99999")

    with pytest.raises(ValueError) as error:
        _Group.load(env_file=None)

    assert "-99999" not in str(error.value)


def test_a_group_is_mutable() -> None:
    group = _Group.load(env_file=None)
    group.count = 9

    assert group.count == 9


class _Child(SettingsGroup):
    model_config = SettingsConfigDict(env_prefix="CHILD_")

    size: int = 1


class _Parent(SettingsGroup):
    model_config = SettingsConfigDict(env_prefix="PARENT_")

    child: _Child = Field(default_factory=_Child)


def test_load_passes_the_env_file_down_to_sub_groups(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    path = _env_file(tmp_path, "CHILD_SIZE=4\n")

    assert _Parent.load(env_file=path).child.size == 4
    assert _Parent.load(env_file=None).child.size == 1  # not even a sub-group reads the file


def test_load_subgroups_builds_every_group_field_of_a_plain_model(tmp_path: Path) -> None:
    class Aggregate(BaseModel):
        parent: _Parent
        label: str = "x"

    path = _env_file(tmp_path, "CHILD_SIZE=6\n")

    assert set(load_subgroups(Aggregate, path)) == {"parent"}
    assert load_subgroups(Aggregate, path)["parent"].child.size == 6


def test_a_line_without_an_equals_sign_is_counted_never_printed(tmp_path: Path) -> None:  # R1: a pasted secret on its own line
    path = _env_file(tmp_path, "LLM_MAX_TOKENS=1\nsk-live-abc123SECRETTOKEN\nexport ALSO_BARE\n")

    with pytest.raises(ValueError) as error:
        check_env_file(KNOWN, path)

    message = str(error.value)
    assert "2 line(s) without" in message
    assert "sk-live" not in message and "SECRETTOKEN" not in message and "ALSO_BARE" not in message


def test_unknown_keys_and_malformed_lines_are_both_reported(tmp_path: Path) -> None:
    path = _env_file(tmp_path, "LLM_MAX_TOKNES=1\nbare-token\n")

    with pytest.raises(ValueError) as error:
        check_env_file(KNOWN, path)

    message = str(error.value)
    assert "LLM_MAX_TOKNES" in message and "1 line(s) without" in message and "bare-token" not in message


class _Choices(SettingsGroup):
    name: str = Field(default="x", validation_alias=AliasChoices("FIRST_NAME", "SECOND_NAME"))


def test_an_alias_that_is_not_a_plain_string_fails_loudly() -> None:  # R3: the startup check would reject a valid key
    with pytest.raises(TypeError) as error:
        env_names(_Choices)

    assert "_Choices.name" in str(error.value)

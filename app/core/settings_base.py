from collections.abc import Iterable
from pathlib import Path
from typing import Annotated, Any, Self

from dotenv import dotenv_values
from pydantic import BaseModel, BeforeValidator
from pydantic_settings import BaseSettings, SettingsConfigDict


def _blank_to_none(value: object) -> object:
    return None if isinstance(value, str) and not value.strip() else value


# `.env.example` ships optional keys blank; a blank value means "not configured", not "an empty key".
type BlankIsUnset[T] = Annotated[T | None, BeforeValidator(_blank_to_none)]


class SettingsGroup(BaseSettings):
    """Base of every settings group. Several groups share one `.env`, so each ignores the keys it does not own (the
    server's startup check, `check_env_file`, catches misspellings). Validation errors would otherwise echo every
    input value, API keys included. Mutable on purpose: tests patch groups. A field with a `validation_alias` is built
    by that variable name; its field name is ignored (`populate_by_name` stays off, or the environment would also be
    read under the unprefixed field name)."""

    model_config = SettingsConfigDict(
        env_file=".env", extra="ignore", hide_input_in_errors=True
    )

    @classmethod
    def load(cls, env_file: str | Path | None = ".env") -> Self:
        """Build the group from the environment and `env_file`; `None` reads the environment only (tests)."""
        return cls(_env_file=env_file, **load_subgroups(cls, env_file))  # pyright: ignore[reportCallIssue]


def load_subgroups(
    model: type[BaseModel], env_file: str | Path | None
) -> dict[str, Any]:
    """Every field of `model` that is a settings group, loaded from `env_file`, so a group holding groups reads one
    source for all of them (a sub-group built by its default factory would read `.env` on its own). Typed as `Any`
    because each value belongs to the field of the same name, which the type checker can't follow through `**`."""
    return {
        name: info.annotation.load(env_file)
        for name, info in model.model_fields.items()
        if isinstance(info.annotation, type)
        and issubclass(info.annotation, SettingsGroup)
    }


def env_names(group: BaseModel | type[BaseModel]) -> set[str]:
    """The environment variable names a settings group reads: the field's alias, or the prefix plus the field name.
    A field that is itself a group (a model class) contributes that group's names instead of its own."""
    cls = group if isinstance(group, type) else type(group)
    prefix = cls.model_config.get("env_prefix", "")
    names: set[str] = set()
    for name, info in cls.model_fields.items():
        if isinstance(info.annotation, type) and issubclass(info.annotation, BaseModel):
            names |= env_names(info.annotation)
        elif info.validation_alias is None:
            names.add(f"{prefix}{name}".upper())
        elif isinstance(info.validation_alias, str):
            names.add(info.validation_alias.upper())
        else:
            raise TypeError(
                f"{cls.__name__}.{name}: only a plain string validation_alias is supported"
            )
    return names


def check_env_file(known: Iterable[str], env_file: str | Path = ".env") -> None:
    """Fail naming every key of the `.env` file that no settings group reads (a misspelling would otherwise be
    ignored silently). Names match case-insensitively, as pydantic-settings does; a missing file is skipped.
    Only keys are named, never values. A line without `=` (a value pasted alone, maybe a secret) is counted, not named."""
    known_upper = {name.upper() for name in known}
    entries = dotenv_values(env_file)
    unknown = sorted(
        key
        for key, value in entries.items()
        if value is not None and key.upper() not in known_upper
    )
    bare = sum(value is None for value in entries.values())
    problems = []
    if unknown:
        problems.append(
            f"unknown key(s): {', '.join(unknown)}. Fix the spelling or remove them"
        )
    if bare:
        problems.append(
            f"{bare} line(s) without '=' (not shown): add the variable name or remove the line"
        )
    if problems:
        raise ValueError(f"Bad .env file {env_file}: {'; '.join(problems)}.")

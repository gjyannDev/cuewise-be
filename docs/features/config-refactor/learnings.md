# Learn: Settings in groups, owned by the code that uses them

**Concepts:** pydantic-settings groups that share one `.env`, aliases for names that must not change, a startup check for stray keys, parallel-then-delete migration. **Status:** built and measured 2026-11-29 (no real-model run needed, see section 7).

## 1. Why it exists
`app/core/config.py` was one flat `Settings` class of about 55 fields: auth, LLM vendors, interview feedback, embeddings, speech, Langfuse and prompts. It carried 3 `removed_*` fields and a validator branch that only existed to reject old `.env` keys, a validator that repeated 10 field names, `getattr(self, f"llm_{name}_{field}")` lookups that hid which fields exist, and a `speech` property that rebuilt a model on every read. `core/` is meant to be shared by every feature, yet it held settings that belong to `app/ai/`, and each new vendor (ElevenLabs is next) would have added more fields to that one file.

After the change: `core/config.py` has 8 fields; the AI settings are in `app/ai/ai_config.py`; the 5 feedback settings are in the interviews module. All 43 variable names are unchanged, so no `.env` or hosting change is needed.

## 2. What it is
A settings **group** is a small `BaseSettings` class (`SettingsGroup`, `app/core/settings_base.py:18`) that reads its own variables from the environment and the shared `.env`, and ignores every other key. `AiSettings` (`app/ai/ai_config.py:168`) is a plain model that holds the AI groups, and one instance, `ai_settings`, is built at import (`ai_config.py:182`).

```
settings.debug                       core: app, database, auth
ai_settings.llm.max_tokens           LLM_MAX_TOKENS
ai_settings.llm.google.api_key       LLM_GOOGLE_API_KEY   (a vendor is a typed attribute, not a dict entry)
ai_settings.speech.tts.timeout_seconds   SPEECH_TIMEOUT_SECONDS   (an alias: the name has no group prefix)
feedback_settings.score_max_tokens   FEEDBACK_SCORE_MAX_TOKENS
```

Inside a group the field drops the group prefix; the prefix lives in `env_prefix`, so the variable name is the same as before.

## 3. When to use it
| Do this | When | Why / limit |
|---|---|---|
| Put a setting in the group of the code that reads it | Every new setting | One obvious home; `core` never changes for a vendor |
| Use an `env_prefix` | Variables share a prefix (`LLM_`, `EMBEDDING_`) | Shortest; the name stays predictable |
| Use a per-field alias | Names do not match a prefix (`TRANSCRIPTION_*`, `SPEECH_*`, `DEEPGRAM_*`) | Keeps the old name; a constructor call by field name is then silently ignored (see section 5) |
| Do not use `__` nesting | Never here | It would rename every variable and break every `.env` |

**I'd revisit this when** a second feature needs its own settings with 10+ fields (a generic "settings registry" might pay off) or when `.env` is replaced by a secrets manager.

## 4. How it works
| Option | Result |
|---|---|
| A. One class per group, `AiSettings` composes them with default factories | **Chosen.** Names untouched, groups mutable, spike-checked |
| B. Nested models with `env_nested_delimiter` | Rejected: renames every variable |
| C. One flat class built from mixins | Rejected: `core` would import `app.ai` (`tests/test_layers.py` forbids it) |

A request walked through the code (a startup, then one LLM call):
1. `main.py:40` calls `check_env_file(known_env_names())`; `known_env_names()` (`main.py:30`) is `env_names(Settings) | env_names(AiSettings) | env_names(FeedbackSettings)`. `env_names` (`settings_base.py:44`) reads each field's alias, or `env_prefix + field name`, and walks into sub-groups. `check_env_file` (`settings_base.py:62`) lists the keys of `.env` with `dotenv_values` and raises naming every unknown one, never a value. A line without `=` (a secret pasted alone parses as a key) is only counted, never printed.
2. `build_chat_model(ai_settings)` (`app/ai/llm/llm_factory.py:9`) walks `settings.llm.provider_configs` (`ai_config.py:87`), and each builder reads `settings.llm.timeout_seconds` and `settings.llm.chat_params(name)` (`llm_factory.py:32`, `:35`).
3. `LlmSettings._providers_are_complete` (`ai_config.py:67`) already refused an empty, unknown, duplicated or incomplete provider list when `ai_settings` was built, with the same messages as before.

`SettingsGroup.load(env_file)` (`settings_base.py:28`) passes the file down to sub-groups through `load_subgroups` (`settings_base.py:33`); `env_file=None` reads only the environment, which keeps tests away from a developer's real `.env`.

**Adding a vendor** (AC14, checked by inspection 2026-11-29): a settings class and an attribute on `LlmSettings`, its name in `LLM_VENDORS` (`ai_config.py:19`), and a builder in `_CHAT_MODELS` (`llm_factory.py:40`). `app/core/config.py` is not touched. `test_every_listed_vendor_is_a_typed_attribute_with_a_key_and_a_model` guards the tuple.

## 5. What can go wrong
| Failure | What the user sees | What the code does | Proof (test name) |
|---|---|---|---|
| A variable is renamed or dropped | Setting silently falls back to its default | The contract test names it | `test_every_variable_is_still_read_into_the_same_value`, `test_the_contract_names_a_variable_that_no_group_reads_or_reads_wrongly` |
| A secret pasted alone on a line of `.env` | Startup stops with a count (`1 line(s) without '='`), not the text | `check_env_file` counts lines whose value is `None` | `test_a_line_without_an_equals_sign_is_counted_never_printed` |
| Misspelled or stale key in `.env` (`LLM_MAX_TOKNES`, `OPENROUTER_API_KEY`) | Server refuses to start, naming the key | `check_env_file` in the lifespan | `test_an_unknown_or_misspelled_key_stops_startup_naming_it` |
| Lowercase known name (`llm_max_tokens`) | Works | Names compare case-insensitively | `test_a_lowercase_spelling_of_a_known_name_passes` |
| No `.env` (hosting uses OS variables) | Starts as before | Check skipped | `test_without_an_env_file_the_check_is_skipped` |
| A dev CLI run with a bad `.env` key | Runs with the default | The CLIs never call the check | `test_the_dev_clis_do_not_run_the_check` |
| A variable named like a group (`LLM_GOOGLE`) holds junk | Ignored | Sub-groups are built by `load`, not decoded as JSON | `test_a_variable_named_like_a_group_is_not_read_as_json` |
| Invalid LLM environment | Import fails with the old message | `ai_settings` loads at import | `test_an_invalid_llm_environment_fails_the_import_with_the_same_message` |
| Core imported with no LLM variable | Works (it used to fail) | `core` no longer holds LLM settings | `test_core_imports_without_any_llm_variable_set` |
| A key in a validation error | Never shown | `hide_input_in_errors`, `SecretStr` | `test_a_validation_error_never_shows_the_input_value`, `test_api_key_never_shows_in_repr_or_errors` |
| `.env` and the OS both set a value | The OS wins | pydantic-settings precedence | `test_the_os_environment_wins_over_the_env_file` |
| `TtsSettings(timeout_seconds=1)` | **Silently ignored** | Aliased fields read only their alias; `extra="ignore"` hides it (documented on `SettingsGroup`) | `test_an_aliased_group_is_built_by_its_variable_name_and_a_field_name_is_ignored` pins it; tests patch the attribute instead |
| A group uses `AliasChoices` | `env_names` raises `TypeError` naming the field | Only plain string aliases are supported, so the startup check never rejects a valid key | `test_an_alias_that_is_not_a_plain_string_fails_loudly` |
| `.env.example` drifts from the groups | A new variable is undocumented | Both directions compared | `test_env_example_lists_exactly_the_variables_the_groups_read` |

## 6. Try it yourself
1. **Predict, then run.** Add `LLM_MAX_TOKNES=1` to a copy of `.env` and start the server. Prediction: it stops with a message naming `LLM_MAX_TOKNES` and never the value `1`. Then run `uv run python -m app.modules.interviews.tooling.evals.interviews_evals --task decide --help` with the same file; prediction: it prints help, no check.
2. **Mutate a group.** In a Python shell: `from app.ai.ai_config import ai_settings; ai_settings.llm.max_retries = 0`. Prediction: the next `complete_chat` reads 0 retries (EC12). Why do the tests rely on that?
3. **Break the contract.** Rename `SPEECH_TIMEOUT_SECONDS` to `SPEECH_TIMEOUTS` in `TtsSettings`' alias and run `uv run pytest tests/test_env_contract.py -q`. Prediction: two failures, one naming `SPEECH_TIMEOUT_SECONDS: not read`. Undo it.
4. **Add a pretend vendor.** Sketch the three edits for `cloudflare` (class, attribute, tuple entry, builder). Which line in `tests/ai/test_ai_config.py` would tell you that you forgot the tuple?

## 7. What surprised me
All numbers are from this branch (`feat/restructure-ai-module`), 2026-11-29, `uv run pytest -q` and `uv run --with ruff ruff check .`.

| Measure | Before | After |
|---|---|---|
| Fields in `core/config.py` | about 55 | 8 |
| Tests collected | 2695 | 2751 (+17 shared helpers, +65 AI settings and group loading, +11 feedback, +3 env contract, +8 startup check and `.env.example`, +4 review fixes, -52 net in `tests/core/test_config.py`: 50 copied or split cases and 6 legacy-key cases removed, 4 core tests added) |
| Failures | 1 (known flake) | 0 to 1 (same flake) |
| ruff errors | 47 | 47 |
| `app.openapi()` | 17 paths | identical |
| `.env.example` variables | 43 | 43 |

- **A constraint on an optional value broke quietly at import.** `Field(ge=-1)` on `BlankIsUnset[int]` applied the bound to the `None` branch ("Unable to apply constraint 'ge'"). The bound has to sit inside the alias: `BlankIsUnset[Annotated[int, Field(ge=-1)]]`.
- **A settings class nested in a settings class worked.** The plan's named fallback (vendors as groups of `AiSettings`) was not needed. A variable named like the nested field is never decoded because `load` builds the sub-group itself.
- **The plan contradicted itself on `build_tracer`.** It asked for one positional argument and for the caller to pass the environment label. The label wins: `build_tracer(ai_settings, environment=...)`, and three lifespan test doubles take `(_settings, environment)`. Recorded in `task.md` and fixed in `plan.md`.
- **Many files in the working tree are CRLF.** A script that matched `\n` silently skipped them; the fix was an EOL-aware replace helper.
- **The developer's real `.env` passes the new check** (36 keys, none unknown), checked by key name only.
- **The known flake** (`test_a_valid_docx_gives_its_paragraphs_then_its_table`) failed in the baseline run and in both full runs of Step 10, and passed alone, in every subset and under 12 hash seeds. It touches no settings. Suspect object identity in the docx table reader; not investigated here.
- **Eval:** none run, by design. No prompt, model, retrieval or LLM logic changed, so there is nothing to compare with `docs/evals/baselines.md`.

## 8. Check your understanding
1. **Why** can the unknown-key check not live in `app/core` or `app/ai`?
2. **When** would you pick an alias over an `env_prefix`?
3. **How** does `load(env_file=None)` keep a test away from a real `.env`, including for sub-groups?
4. **What if** `extra="ignore"` were `extra="forbid"` on every group?
5. **Why** is the vendor an attribute (`llm.google`) rather than a dict entry?

<details>
<summary>Reference answers (write yours first)</summary>

1. It must see core, AI and interviews settings together. `app/core` may not import `app.ai`, and `app/ai` may not import `app.modules` (`tests/test_layers.py`), so only `main.py` can.
2. When the names do not share a prefix (`TRANSCRIPTION_*`, `SPEECH_*` and `DEEPGRAM_*` all feed the speech group), or when one field must keep a name that breaks the pattern.
3. `load_subgroups` calls `load(env_file)` on each sub-group, so one source is read for all of them; a default factory would have read `.env` on its own.
4. Every group would reject the other groups' keys in the shared `.env`, and the server would not start.
5. Dotted `monkeypatch` targets (`ai_settings.llm.google.api_key`) and the type checker keep working, and the fields of a vendor are visible in one class.

</details>

## 9. Go deeper / Still open
- Spec: `docs/features/config-refactor/spec.md`; plan: `docs/features/config-refactor/plan.md`; progress and every assertion edit: `docs/features/config-refactor/task.md`.
- Unlocks: ElevenLabs text-to-speech adds its keys to `SpeechSettings` (and a `TTS_PROVIDER` choice) with no change to `core`.
- Open follow-ups from `docs/features/ai-module-restructure/task.md`: F1 one AI bundle at startup (before ElevenLabs), F3 shared TTS contract suite, F4 agents layout, F5 split `interviews_context.py`, F6 port the `FakeProvider` tests. F2 is this feature.
- Not done: the flake above.
- Found in review (level low, 2026-11-29): the startup error would have printed a secret pasted alone on a line of `.env`; fixed with a test (R1 in `task.md`).

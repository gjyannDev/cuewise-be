# Feature: Settings refactor (grouped, owned by their users)

## Problem
`app/core/config.py` is one flat `Settings` class of about 55 fields for unrelated concerns: auth, LLM providers, interview feedback, embeddings, Deepgram speech, Langfuse and prompts. It is hard to find a setting, and the file carries clutter:
- 3 `removed_*` fields and a validator branch that exist only to reject old `.env` keys;
- a validator that repeats a list of 10 field names, and `getattr(self, f"llm_{name}_{field}")` lookups that hide which fields exist;
- a `speech` property that rebuilds a model on every read;
- long rationale comments between the fields.

`app/core/` is meant to be shared by every feature, but it holds LLM, embedding and speech settings, which belong to `app/ai/`. Every new AI vendor (ElevenLabs next, a second LLM later) adds more fields to that one file.

## Goal
Settings are grouped by concern, and each group lives with the code that uses it, so adding a vendor touches one place. Measured by:
- `app/core/config.py` holds only app, database and auth settings.
- `app/ai/ai_config.py` holds the AI settings in groups.
- The interviews module holds its own feedback settings.
- Every environment variable keeps its name, type and default: no `.env` or hosting change is needed.
- `uv run pytest` and `uv run --with ruff ruff check .` show no new failure against the baseline recorded before the change.

## Project Conventions
- Rule files consulted: `CLAUDE.md` (project root; there is no `.claude/rules/`), `docs/features/ai-module-restructure/` (its follow-up F2 asks for AI settings to move to `app/ai/ai_config.py`), `tests/test_layers.py`, `tests/core/test_config.py`. Orientation through graphify and the code.
- Constraints those rules impose:
  - **Git:** never commit, push, stage, amend or reset. Files move with plain `mv`.
  - **Import directions (enforced by `tests/test_layers.py`):** `app/core` never imports `app.ai` or `app.modules`; `app/ai` never imports `app.modules`. This is why the AI settings cannot stay in `core` and why a check that must see core, `app/ai` and interviews together can only live in `app/main.py`.
  - **File naming:** inside `app/ai/` a file is prefixed with its folder name (`ai_config.py`, like `ai_dependencies.py`); inside the interviews module the prefix is `interviews_`.
  - **Security:** secrets only from env through pydantic-settings; never hardcoded; `SecretStr` for keys; validation errors never echo input values (`hide_input_in_errors`); `.env.example` is provided and kept in step; never log keys.
  - **Tests:** mirror the code layout under `tests/`; run `uv run pytest` and report real results; no real-model calls.
  - **Definition of done:** tests and lint, `graphify update .`, a summary; no commit.
- This feature **changes** these `CLAUDE.md` lines: the "Secrets/config" rule that names `core/config.py`, and the architecture tree (adds `app/ai/ai_config.py` and the interviews settings file). It reverses the earlier decision (layered-modules and ai-module-restructure specs) that "AI settings stay in `app/core/config.py`".
- Decided with the user (this conversation):
  - Groups live by owner: `core` keeps app, database and auth; `app/ai/ai_config.py` holds one `ai_settings` made of groups (`llm`, `embeddings`, `speech` with `stt` and `tts`, `prompts`, `langfuse`); the interviews module owns its 5 `FEEDBACK_*` settings.
  - Inside a group, field names drop the group prefix (`ai_settings.llm.max_tokens`); the env var names stay as they are (`LLM_MAX_TOKENS`).
  - The AI factories keep taking one settings argument, now the `AiSettings` aggregate, so the embedder can read the shared Google key from the LLM group.
  - The 3 `removed_*` legacy fields and `_REMOVED_LLM_SETTINGS` are dropped.
  - A misspelled or unknown key in `.env` still stops startup, checked once at server startup (in `app/main.py`); the dev CLIs are not checked.
  - `.env.example` is regrouped to mirror the groups; explanatory comments stay there and are trimmed from the Python code.
  - One env-name contract test proves no variable name changed.
  - Done before ElevenLabs, as its own feature. ElevenLabs then adds its keys to the speech group.
- Assumed (not asked; say so if wrong):
  - Core `settings` keeps its flat names (`settings.debug`, `settings.jwt_*`, `settings.database_url`, `settings.app_env`, `settings.access_token_expire_minutes`).
  - The groups stay mutable, because tests patch them (for example `llm_max_retries`, `llm_total_budget_seconds`, `prompt_source`).
  - Settings still validate at import time, with the same error messages for the `LLM_PROVIDERS` rules.
  - The vendor spec and a reusable "blank means unset" type are plan-level choices; they must not change behaviour.
  - No eval run is needed: no prompt, model, retrieval or LLM logic changes. The skip is recorded in `learnings.md`, as in the last refactor.

## User Flow
The "user" is the developer working in the repo.

1. Opens `.env.example` and finds the variables in groups: app, auth, llm, embeddings, speech, langfuse, prompts, feedback.
2. Opens `app/core/config.py` and sees only app, database and auth settings.
3. Opens `app/ai/ai_config.py` and sees `ai_settings` with one group per capability; to add a second LLM vendor, edits the vendor list, its key and model fields and its chat parameters in this one file, plus the chat-model builder in `app/ai/llm/llm_factory.py`.
4. Reads a setting in code as `settings.debug` (core), `ai_settings.llm.max_tokens` (AI) or the interviews feedback settings object (feedback).
5. Mistypes a variable in `.env` (for example `LLM_MAX_TOKNES`) and starts the server: startup stops and names the key.
6. Runs a dev CLI (evals, ingest, prompt sync): it runs, without the unknown-key check.

## Requirements

### Functional
- **Core settings.** `app/core/config.py` keeps `database_url`, `debug`, `app_env`, the JWT fields and `access_token_expire_minutes`, under the same names, types, defaults and validation as today. It imports nothing from `app.ai` or `app.modules`.
- **AI settings.** `app/ai/ai_config.py` exposes one `ai_settings` (an `AiSettings`) with these groups, each reading the same environment variables as today:
  - `llm`: providers list, the per-vendor key and model blocks, the vendor chat parameters, timeout, retries, total budget, max tokens;
  - `embeddings`: model, dimensions, base URL, timeout, retries; it uses the Google key from the `llm` group, with no second secret;
  - `speech`: the shared key and base URL, plus `stt` and `tts` with their own model, timeout, retries, total budget (and `encoding` for `tts`);
  - `prompts`: source, cache TTL, fetch timeout;
  - `langfuse`: public key, secret key, base URL, and the existing "enabled when both keys are set" rule.
- **Interviews feedback settings.** The 5 `FEEDBACK_*` settings (total budget, stale margin, score max tokens, write max tokens, score temperature) are owned by the interviews module, with the same defaults and bounds.
- **Environment names.** Every variable name that `.env.example` lists today is still read, with the same type, default and bounds. Names that do not match a group's prefix (`TRANSCRIPTION_*`, `SPEECH_*`, `ACCESS_TOKEN_EXPIRE_MINUTES`) keep working through explicit aliases.
- **Validation rules kept.** The `LLM_PROVIDERS` rules stay with the same messages: at least one provider, known names only, no duplicates, and each listed provider needs its key and model. Blank optional values mean "not set".
- **Legacy keys.** The `removed_*` fields, `_REMOVED_LLM_SETTINGS` and their validator branch are gone.
- **Unknown-key check.** At server startup, one check lists the keys of the `.env` file and fails, naming the key, if one is not a known variable of any group (core, AI or interviews). It matches names case-insensitively, as pydantic-settings does, and skips the check when no `.env` file exists.
- **Callers.** Every reader of a moved setting uses the new path: the AI factories take `AiSettings`; `app/main.py`, the interviews services, dependencies and tooling, the profile module and the tests use the new names.
- **`.env.example`.** Regrouped in the order app, auth, llm, embeddings, speech, langfuse, prompts, feedback, with every variable name kept and the explanatory comments kept there.
- **Docs.** `CLAUDE.md` is updated as listed under Project Conventions.

### Non-Functional
- **Behaviour:** identical responses, log lines, error codes and defaults. The only intended differences are EC1, EC4 and EC9.
- **Security and privacy:** keys stay `SecretStr`, never appear in validation errors, repr or logs; the unknown-key error names the key, never its value.
- **Scalability:** adding a vendor, or a setting group for a new feature, needs a new class in the owning package and no edit in `app/core/config.py`.
- **Performance:** no change; settings are built once at import.
- **Dependencies:** none added (the check uses what `pydantic-settings` already brings).

## UX Requirements
N/A: no user-facing change. Developer ergonomics: a setting has one obvious home, and the startup error for a bad `.env` key names the key.

## Constraints
- Scale of the change, measured before it: about 55 fields in one class; 51 files import `app.core.config` (31 of them tests); `app/` reads about 35 distinct attributes; tests patch settings in at least 8 places.
- `tests/conftest.py` sets the environment variables before any app import (`DATABASE_URL`, `JWT_SECRET_KEY`, `LLM_*`, `DEEPGRAM_API_KEY`); this must keep working.
- `alembic/env.py` reads `settings.database_url`; it must keep working.
- Today a misspelled or unknown key in `.env` stops startup (pydantic-settings `extra_forbidden`, checked on 2026-11-29); this is what the unknown-key check preserves.
- Several settings classes may share one `.env` only if each ignores the keys it does not own (assumption — verify in the plan).

## Blockers
None blocking the spec. Left to the plan:
- The exact file and name for the interviews feedback settings, within the module's layer and naming rules.
- How several settings classes read one `.env` and how the startup check collects every known name (assumption — verify that pydantic-settings supports the alias and `extra="ignore"` combination this needs).

## Edge Cases
- **EC1:** An old `OPENROUTER_API_KEY`, `LLM_MODEL` or `LLM_BASE_URL` left in the `.env` file -> server startup fails, naming the key as unknown; the same names set only in the OS environment are ignored.
- **EC2:** A misspelled key in `.env` (`LLM_MAX_TOKNES`) -> server startup fails, naming it; a lowercase spelling of a known name (`llm_max_tokens`) is accepted.
- **EC3:** No `.env` file (hosting uses OS variables) -> the unknown-key check is skipped and startup is unchanged.
- **EC4:** A dev CLI (evals, ingest, prompt sync, report) run with a misspelled `.env` key -> it runs and uses the default; the CLIs are not checked.
- **EC5:** `LLM_PROVIDERS` empty, with an unknown name, with a duplicate, or a listed provider without its key or model -> the same startup error messages as today.
- **EC6:** A blank value for an optional key (`LLM_GOOGLE_API_KEY`, `LLM_GOOGLE_THINKING_BUDGET`, `DEEPGRAM_API_KEY`, `LANGFUSE_*`) -> treated as not set, as today.
- **EC7:** A value in both the OS environment and `.env` -> the OS environment wins, as today.
- **EC8:** `LLM_GOOGLE_API_KEY` unset (blank) -> the embedder is `None` with the same warning, and reference notes fall back to role and level, as today.
- **EC9:** Code that imports only `core` (tokens, logging, errors) with no LLM variables set -> imports fine; today the whole `Settings` validates on import.
- **EC10:** `app.ai.ai_config` imported with an invalid LLM environment -> it fails at import with the same message as today.
- **EC11:** `DEEPGRAM_API_KEY` blank -> speech-to-text and text-to-speech are off, with the same two warnings, as today.
- **EC12:** A test sets a group field at run time (for example `ai_settings.llm.max_retries = 0`) -> code reading it afterwards sees the new value.
- **EC13:** A secret in a failing validation -> the error never shows the value (`hide_input_in_errors` stays on every group; keys stay `SecretStr`).
- **EC14:** A variable renamed or dropped by mistake -> the env-name contract test fails and names it.
- **EC15:** A group imports `app.modules` or `core` imports `app.ai` -> `tests/test_layers.py` fails and names the file.

## Acceptance Criteria
- [ ] **AC1:** `app/core/config.py` defines only `database_url`, `debug`, `app_env`, the five JWT-related fields and their validation; no LLM, embedding, speech, prompt, Langfuse or feedback field remains, and it imports nothing from `app.ai` or `app.modules`.
- [ ] **AC2:** `app/ai/ai_config.py` exposes one `ai_settings` with the groups `llm`, `embeddings`, `speech` (with `stt` and `tts`), `prompts` and `langfuse`; field names inside a group carry no group prefix.
- [ ] **AC3:** The 5 `FEEDBACK_*` settings are defined in the interviews module, and no file under `app/ai/` names an interview concept for them.
- [ ] **AC4:** A contract test builds the settings from a full set of every variable name that `.env.example` listed before this change and checks each value through its new path; it fails if a name is not read (EC14).
- [ ] **AC5:** A search of `app/` and `tests/` for `removed_openrouter_api_key`, `removed_llm_model`, `removed_llm_base_url` and `_REMOVED_LLM_SETTINGS` finds nothing.
- [ ] **AC6:** A test proves the server startup check: an unknown key and a misspelled key in a temporary `.env` fail startup naming the key (EC1, EC2), a lowercase known name passes, and no `.env` file skips the check (EC3).
- [ ] **AC7:** The `LLM_PROVIDERS` validation tests in `tests/core/test_config.py` (moved or kept) pass with the same expected messages (EC5), and the blank-as-unset behaviour is covered (EC6).
- [ ] **AC8:** `tests/test_layers.py` passes on the real tree and still reports `app/core` importing `app.ai` and `app/ai` importing `app.modules` (EC15).
- [ ] **AC9:** No `monkeypatch`, import or comment in `app/` or `tests/` refers to a moved setting by its old flat path (`settings.llm_*`, `settings.feedback_*`, `settings.embedding_*`, `settings.deepgram_*`, `settings.transcription_*`, `settings.speech_*`, `settings.langfuse_*`, `settings.prompt_*`), and `app.core.config` no longer exports the moved classes (`ProviderConfig`, `SpeechSettings`, ...).
- [ ] **AC10:** `uv run pytest` shows no new failure against the baseline recorded before the change, collects the same tests plus only the new ones for AC4, AC6 and the config groups, and no existing test is deleted except the six legacy-key cases (`test_removed_llm_settings_refuse_to_start_and_point_to_the_new_ones` and `test_blank_removed_settings_are_tolerated`, three parametrisations each), which test behaviour this feature removes on purpose and are replaced by the AC6 tests; assertion edits are limited to renamed setting paths and are listed in `task.md`.
- [ ] **AC11:** `uv run --with ruff ruff check .` reports no new error against the baseline, and the OpenAPI document (`app.openapi()`) is identical before and after.
- [ ] **AC12:** `.env.example` lists the same variable names as before, grouped in the order app, auth, llm, embeddings, speech, langfuse, prompts, feedback.
- [ ] **AC13:** `CLAUDE.md` is updated as listed under Project Conventions, and `graphify update .` has been run.
- [ ] **AC14:** A second LLM vendor can be listed by editing the vendor definition (name, key and model fields, chat parameters) in `app/ai/ai_config.py` and the chat-model builder in `app/ai/llm/llm_factory.py` only; no field is added to `app/core/config.py` (checked by inspection and recorded in `learnings.md`).

## Out of Scope
- ElevenLabs, a TTS provider choice setting (`TTS_PROVIDER`) and the shared TTS contract suite: the next feature builds on the new speech group.
- Renaming environment variables, for example nested names with `__`: it would break every `.env` and hosting config.
- Changing any default, bound or timeout value, or any prompt, model or retry behaviour.
- Reloading settings at run time, or a secrets manager.
- Grouping the core settings further (an `auth` group): core stays small and flat.
- An eval run: no prompt, model or retrieval change (the skip is recorded in `learnings.md`).

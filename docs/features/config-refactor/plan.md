# Implementation Plan: Settings refactor (grouped, owned by their users)

## Overview
Split the flat `Settings` in `app/core/config.py` into groups that live with their owners (core, `app/ai`, interviews), keeping every environment variable name, and add one startup check for unknown `.env` keys (spec: `docs/features/config-refactor/spec.md`).

## Architecture & Design
- `app/core/settings_base.py` (new, shared): the base class every group extends (reads `.env`, ignores keys it does not own, hides input in errors), the reusable blank-means-unset type, `env_names` (the variable names a group reads, from its aliases or prefix, walking into nested groups) and `check_env_file`.
- `app/core/config.py`: only `database_url`, `debug`, `app_env` and the five JWT fields, under their current names.
- `app/ai/ai_config.py` (new): `AiSettings` (a plain model) holds the groups `llm`, `embeddings`, `speech` (with `stt` and `tts`), `prompts`, `langfuse`; one instance, `ai_settings`. Each vendor is a typed attribute of the llm group (`ai_settings.llm.google`, a small class with key, model and chat parameters), never a dict entry, so dotted `monkeypatch` targets and Pyright keep working. A second vendor is one class plus one attribute in this file, plus its chat-model builder.
- `app/modules/interviews/constants/interviews_config.py` (new): `FeedbackSettings` and its instance, with the 5 `FEEDBACK_*` settings.
- `app/main.py` composes all three (the only place allowed to see them together): at startup it calls `check_env_file` with every known name.
- Migration is parallel-then-delete, **one settings group at a time**: the new groups are built and tested first; then each migration step moves every reader, factory caller and test patch of one group together, across `app/` and `tests/`; the old fields go last. Moving by group rather than by folder is what keeps each step green: a test that patches an old field while the code already reads the new one would silently test nothing.

## Approaches Considered
The spec settled the shape (groups by owner, aggregate for AI, prefix dropped, env names unchanged). Open design choices, decided here:

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. Each group is its own settings class with a prefix or explicit aliases; `AiSettings` composes them with default factories; vendors as typed attributes of the llm group | Env names untouched; groups mutable; spike confirmed composition, aliases, `extra="ignore"`, blank-as-unset and OS-env precedence | **Yes**: meets every AC; leanest that scales (ponytail: plain pydantic-settings) |
| B. One class per owner with nested models and `env_nested_delimiter` | Idiomatic, but renames every variable and breaks `.env` and hosting | No: out of scope in the spec |
| C. Keep one flat `Settings` built from mixin classes | No call-site changes | No: `core` would import `app.ai`, which `test_layers.py` forbids |
| Vendor shape: typed attributes vs a dict registry vs `getattr(f"llm_{name}_{field}")` | A dict breaks dotted patch targets and typing; string lookups hide fields | Typed attributes, listed in one tuple for validation |
| Sequencing: by folder vs by settings group | By folder leaves factory callers and test patches pointing at the old fields for a step | By group |

## Spec Requirements -> Implementation
- Baseline and env-name truth table (AC4, AC10, AC11) -> Step 1
- Shared helpers: blank-as-unset, `env_names`, `check_env_file` (EC1-EC3, EC6, EC13, EC14) -> Step 2
- AI groups, vendors, validation rules (AC2, AC7, AC14, EC4-EC8, EC10-EC13) -> Step 3
- Interviews feedback settings (AC3) -> Step 4
- Env-name contract test (AC4, EC14) -> Step 5
- Callers, group by group (AC9, EC8, EC11) -> Steps 6-9
- Core slimmed, legacy fields removed (AC1, AC5, EC9, EC15) -> Step 10
- Startup check and `.env.example` (AC6, AC12, EC1-EC4) -> Step 11
- Docs, final checks, learnings (AC10, AC11, AC13, AC14) -> Step 12

## Implementation Steps
Checkpoint interval: every 3 steps (after Steps 3, 6 and 9; Step 12 is the end).

Rules for every step: plain `mv` for files that move, never `git mv`, nothing staged. After each step run the gate commands. File names follow the naming rule (`ai_config.py` in `app/ai/`, `interviews_` in the module). New test files keep unique basenames (`tests/` has no `__init__.py`). Every migration step (6-9) ends with a search, for its group, for the old flat attribute names **and** the old dotted string patch targets in `app/` and `tests/`; it must be empty.

1. **Baseline and truth table.** Files: none in the repo (session scratchpad only). Save the `uv run pytest -q` summary and collected count, the ruff error count, `app.openapi()` as sorted JSON, and an env-name truth table: set every variable listed in `.env.example` to a valid non-default sample, build the current `Settings`, and record each variable's resulting value. Samples must pass today's validation: `LLM_PROVIDERS=google`, `PROMPT_SOURCE` and `DEEPGRAM_TTS_ENCODING` from their allowed values, a `JWT_SECRET_KEY` of at least 32 characters, numbers within their bounds, `LLM_GOOGLE_THINKING_BUDGET` set to a number. Verify: the three outputs and the table exist; the table's name count equals the number of variables in `.env.example`. Test: skip (measurement only).

2. **Shared helpers** (test first, seam 1: the public `env_names` and `check_env_file`). Files: `app/core/settings_base.py`, `tests/core/test_settings_base.py`. Slices, one behaviour each: (a) a blank value becomes "not set" (EC6); (b) `env_names` reports the variable a field reads, from its alias or from prefix plus field name; (c) `env_names` walks into nested groups (a group holding sub-groups reports their names too); (d) `check_env_file` accepts known names in any case (EC2), skips a missing file (EC3), and raises naming every unknown key but never a value (EC1, EC2, EC13). Verify: `uv run pytest tests/core/test_settings_base.py tests/test_layers.py -q` + gate commands. Test: first.

3. **AI settings** (test first, seam 2: building `AiSettings` from environment variables and reading values or the `ValidationError`). Files: `app/ai/ai_config.py`, `tests/ai/test_ai_config.py`. The llm, langfuse, speech, embedding and prompt cases of `tests/core/test_config.py` are **copied** here, adapted to the new paths, assertions otherwise unchanged; the originals stay until Step 10 and still pass against the old fields. Slices: (a) **first, the shape spike for real:** the llm group holding the `google` vendor group builds from `LLM_GOOGLE_*` variables, and no variable named `LLM_GOOGLE` (or any group name) is read as JSON; if a settings class nested in a settings class misbehaves, the vendor becomes a group of `AiSettings` composed the same way as the other groups, and the provider validation moves to `AiSettings`; (b) llm defaults, limits and the `LLM_PROVIDERS` rules with their current messages (EC5); (c) vendors: provider configs, chat parameters, missing-variable names, and the tuple that lists the vendors (AC14); (d) langfuse on only with both keys; (e) prompts source and timings; (f) embeddings take the key from the llm group, none means off (EC8); (g) speech with real `stt` and `tts` groups, key blank means off (EC11); (h) the OS environment wins over `.env` (EC7), groups are mutable (EC12), keys never show in repr or errors (EC13), an invalid LLM environment fails at import with the same message (EC10), an unknown key in `.env` does not fail the import (EC4); (i) `env_names(ai_settings)` includes every `LLM_GOOGLE_*`, `TRANSCRIPTION_*` and `SPEECH_*` name. `SpeechEncoding` and `ProviderConfig` are defined here (the old ones in core stay until Step 10). Every group and `AiSettings` load through a `load` classmethod that accepts `env_file=None`, so tests stay isolated from a real `.env`. Verify: `uv run pytest tests/ai/test_ai_config.py tests/test_layers.py -q` + gate commands. Test: first.

4. **Interviews feedback settings** (test first, seam 3: building `FeedbackSettings`). Files: `app/modules/interviews/constants/interviews_config.py`, `tests/modules/interviews/constants/test_interviews_config.py`. Slices: defaults and bounds of the 5 settings (same values as today); a bound violation refuses to start. Verify: `uv run pytest tests/modules/interviews/constants tests/test_layers.py -q` + gate commands. Test: first.

5. **Env-name contract test.** Files: `tests/test_env_contract.py`. The Step 1 truth table is embedded; the test sets every name, builds core, AI and feedback settings, flattens their values back to variable names (a test-only helper using `env_names`) and compares each to the table. It also fails if a table name is not read by any group. Verify: `uv run pytest tests/test_env_contract.py -q` + gate commands. Test: after (needs Steps 3 and 4).

6. **Migrate the llm group** (readers, factory callers, patches together). Files: `app/ai/llm/llm_chat.py`, `llm_stream.py`, `llm_factory.py` (`build_chat_model` takes `AiSettings`); every caller of `build_chat_model`: `app/main.py`, `app/modules/interviews/tooling/evals/interviews_evals.py`, `interviews_rag_evals.py`, `app/modules/profile/tooling/profile_evals.py`; readers of `llm_max_tokens` and `llm_total_budget_seconds`: `app/modules/interviews/dependencies/interviews_answer_dependencies.py`, `interviews_start_dependencies.py`, the other evals in `tooling/evals/`, `app/modules/profile/dependencies/profile_dependencies.py`, `app/scripts/interview_report.py`; every test that builds, reads or patches an `llm_*` setting (`tests/ai/conftest.py`, `tests/ai/llm/*`, `tests/ai/resilience/test_retry_budget.py`, `tests/modules/**`, `tests/live/test_chat_stream_live.py`; for example the `monkeypatch.setattr(settings, "llm_max_retries", 0)` calls become patches on `ai_settings.llm`). Verify: `uv run pytest -q` + gate commands; the llm search is empty. Test: skip (wiring; behaviour is covered by the existing tests). **Checkpoint.**

7. **Migrate the embeddings and speech groups.** Files: `app/ai/embeddings/embeddings_factory.py` (`build_embedder` takes `AiSettings` and reads `ai_settings.llm.google.api_key`), its callers `app/main.py`, `app/modules/interviews/tooling/ingest/interviews_knowledge_ingest.py`, `tooling/evals/interviews_rag_evals.py`; `app/ai/speech/speech_factory.py` (`build_transcriber`, `build_synthesizer` take `AiSettings`), `app/ai/speech/tts/tts_deepgram.py` (`SpeechEncoding` from `ai_config`), `app/main.py`; tests `tests/ai/embeddings/*`, `tests/ai/speech/*`, `tests/ai/resilience/test_retry_budget.py`, `tests/modules/interviews/tooling/ingest/test_knowledge_ingest_cli.py` (its dotted target becomes `app.ai.ai_config.ai_settings.llm.google.api_key`), `tests/live/test_deepgram_aura_live.py`. Verify: `uv run pytest -q` + gate commands; the embedding and speech searches are empty. Test: skip (wiring; existing embedder and speech builder tests cover EC8 and EC11).

8. **Migrate the prompts and langfuse groups.** Files: `app/ai/prompts/prompts_store.py`, `prompts_sync.py`, `app/ai/tracing/tracing_tracer.py` (`build_tracer(ai_settings, environment=...)`: the environment label comes from core `app_env`, passed by the caller as a keyword; the three lifespan tests that replace it take `lambda _settings, environment: ...`; `run_rag_task` drops its unused `settings` argument), `app/main.py`; tests `tests/ai/tracing/*`, `tests/ai/prompts/*`, `tests/test_prompt_store_lifespan.py`, `tests/test_tracing_lifespan.py`, `tests/test_startup_prompts.py`, `tests/modules/**` that patch `prompt_source`, `tests/live/test_prompt_drift_live.py`. Verify: `uv run pytest -q` + gate commands; the prompt and langfuse searches are empty. Test: skip (wiring).

9. **Migrate the feedback settings.** Files: `app/modules/interviews/dependencies/interviews_feedback_dependencies.py`, `app/modules/interviews/tooling/evals/interviews_feedback_evals.py`, and the tests that read or patch `feedback_*`. Verify: `uv run pytest -q` + gate commands; the feedback search is empty. Test: skip (wiring). **Checkpoint.**

10. **Slim core and drop legacy.** Files: `app/core/config.py`, `tests/core/test_config.py`, `tests/ai/llm/test_chat_factory.py` (imports). Remove every moved field, the `removed_*` fields, `_REMOVED_LLM_SETTINGS`, `ProviderConfig`, `SpeechEncoding`, the speech classes and the `speech`, `llm_*`, `langfuse_enabled`, `transcription_configured`, `embedding_configured` helpers; delete the old copies of the cases copied in Step 3 and the six legacy-key cases (listed in `task.md`). Add tests: core holds only the eight allowed fields (AC1); importing a core module with no LLM variables set works, in a clean subprocess (EC9). Verify: `uv run pytest -q` + gate commands; searches for the removed names and old flat paths in `app/` and `tests/` are empty (AC5, AC9). Test: after.

11. **Startup check and `.env.example`.** Files: `app/main.py` (the lifespan calls `check_env_file` with the names of core, `ai_settings` and feedback, before building anything; it resolves `.env` the same way the groups do, relative to the current directory), `.env.example` (regrouped: app, auth, llm, embeddings, speech, langfuse, prompts, feedback; every name kept), `tests/test_env_startup.py` (lifespan test with a temporary `.env`: the test changes to a temporary directory with `monkeypatch.chdir`, because CI has no `.env` and would otherwise only exercise the skip), `tests/test_env_contract.py` (add: every variable in `.env.example` is a known name, and every known name is in it). Verify: `uv run pytest tests/test_env_startup.py tests/test_env_contract.py -q` + gate commands. Test: after (lifespan behaviour).

12. **Docs and final checks.** Files: `CLAUDE.md` (the Secrets/config rule and the architecture tree), `docs/features/config-refactor/learnings.md`. Run: full suite, ruff, `app.openapi()` against the Step 1 snapshot, the searches for AC5 and AC9, `graphify update .`; list in `task.md` every assertion edited for a renamed path (AC10); check the collected count = baseline + new tests − the six legacy cases; inspect AC14 (one vendor class plus one attribute). Verify: each command above matches the baseline. Test: skip (verification).

## Affected Files & Patterns
- **New:** `app/core/settings_base.py`, `app/ai/ai_config.py`, `app/modules/interviews/constants/interviews_config.py`, and tests `tests/core/test_settings_base.py`, `tests/ai/test_ai_config.py`, `tests/modules/interviews/constants/test_interviews_config.py`, `tests/test_env_contract.py`, `tests/test_env_startup.py`.
- **Changed:** `app/core/config.py`, `app/main.py`, `.env.example`, `CLAUDE.md`; about 21 `app/` files that read moved settings (listed in Steps 6-9); about 30 test files that import or patch settings. `alembic/env.py` is untouched (it reads `database_url`).
- **Patterns to follow:** the synthetic-source style in `tests/test_layers.py`; the monkeypatch-env fixtures already in `tests/core/test_config.py`; `ai_dependencies.py` for module-level singletons in `app/ai`.
- **Risks:**
  - A settings class nested in a settings class may read a variable named after the field (for example `LLM_GOOGLE`) as JSON; Step 3 slice (a) checks it first and names the fallback.
  - Tests build `Settings(_env_file=None, llm_...=...)` with constructor values (`tests/ai/llm/test_chat_contract.py`); they become group constructors or `load(env_file=None)`.
  - `tests/conftest.py` sets the environment before any app import; `ai_settings` loads at first import of `app/ai/ai_config.py`, which is after that, and a blank `LLM_GOOGLE_THINKING_BUDGET` must still mean unset.
  - `app/ai` may import `core`, never the reverse; `tracing_tracer` gets `app_env` from its caller.
  - Dotted string patch targets are not caught by import errors; each migration step searches for them.
  - Pyright suppressions on `Settings()` calls must move with the code.

## Testing Strategy
- Framework and command: pytest, `uv run pytest -q` (`pythonpath = ["."]`, `testpaths = ["tests"]`).
- Gate commands, run after every step: `uv run pytest -q` (includes `tests/test_layers.py`), `uv run --with ruff ruff check .`, and the step's own search for old names and string targets, which must be empty.
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 10 | after | core fields test plus search |
| AC2 | 3 | first | seam 2 |
| AC3 | 4, 9 | first, skip | seam 3; search for interview names in `app/ai` |
| AC4 | 1, 5 | after | truth table from the old code, then the contract test |
| AC5 | 10 | after | search |
| AC6 | 2, 11 | first, after | function in Step 2, lifespan in Step 11 |
| AC7 | 3 | first | copied cases, same messages |
| AC8 | 2-11 | skip | `tests/test_layers.py` in every gate run |
| AC9 | 6-10 | skip | searches, including dotted string targets |
| AC10 | 1, every step, 12 | skip | baseline comparison; count check; assertion edits in `task.md` |
| AC11 | 1, 12 | skip | ruff count, OpenAPI JSON diff |
| AC12 | 11 | after | `.env.example` names equal known names |
| AC13 | 12 | skip | `graphify update .`, `CLAUDE.md` search |
| AC14 | 3, 12 | first, skip | vendor tuple test, then inspection recorded in `learnings.md` |
| EC1, EC2, EC3 | 2, 11 | first, after | function, then lifespan in a temporary directory |
| EC4 | 3, 11 | first, after | import ignores an unknown key; no check outside the lifespan |
| EC5 | 3 | first | same messages |
| EC6 | 2, 3 | first | blank type; langfuse and deepgram blanks |
| EC7 | 3 | first | OS environment wins |
| EC8 | 3, 7 | first, skip | settings; existing embedder tests |
| EC9 | 10 | after | clean subprocess |
| EC10 | 3 | first | import-time failure message |
| EC11 | 3, 7 | first, skip | settings; existing speech builder tests |
| EC12 | 3 | first | mutable groups |
| EC13 | 2, 3 | first | no values in errors or repr |
| EC14 | 2, 5 | first, after | nested `env_names`; contract test names a missing variable |
| EC15 | 10 | skip | `tests/test_layers.py` |

- Must verify, not assume: a settings class nested in a settings class (Step 3 slice a); that `ai_settings` loads after `tests/conftest.py` sets the environment; that the OpenAPI document is unchanged. The plain composition, aliases, `extra="ignore"`, blank-as-unset and OS-env precedence were checked by a spike on 2026-11-29.
- Open questions: none; every EC has an outcome in the spec.
- Known baseline failures: none at the end of the last refactor (2685 passed, 10 skipped). One earlier unexplained flake, `test_profile_read_resume.py::test_a_valid_docx_gives_its_paragraphs_then_its_table`, failed once and never again; re-record the baseline in Step 1.

## Blockers & Resolutions
- Spec AC10 said no test is deleted, but AC5 removes the legacy keys -> AC10 now excepts the six legacy-key cases (spec edited; Step 10 lists them in `task.md`).
- Migrating by folder would leave factory callers and test patches on the old fields for a step (plan review, 2026-11-29) -> migration goes group by group (Steps 6-9).
- Tests need isolation from a real `.env` (`_env_file=None` today) -> every group and `AiSettings` load through a path that accepts `env_file=None`.
- The unknown-key check must see core, `app/ai` and interviews together -> it lives in `app/main.py`, as the spec said.
- Seam 1 is `env_names` and `check_env_file`; `env_values` is only needed by the contract test, so it lives in that test (no app code added for tests).
- A stale legacy key in `.env` now fails as an unknown key (EC1), and in the OS environment is ignored -> documented in `learnings.md` and the `.env.example` header.

## Trade-offs & Rationale
- Several small settings classes instead of one: each reads `.env`, a few milliseconds at startup; in return a vendor or feature adds one class and `core` never changes.
- Mutable groups: tests patch them (about 12 places), so freezing is not an option; app code does not change settings at run time.
- No `__` nesting and no shims: env names are a public contract; old attribute paths stop existing (project rule: no shims).
- Typed vendor attributes instead of a dict registry: one more attribute per vendor, in exchange for patchable paths and type checking.
- Copy-then-delete for the moved config tests: the old fields stay tested until they are removed, and the test count stays easy to check.

## Project Rules Applied
- `CLAUDE.md` Git rules: no commit, stage, amend or reset.
- Layer rules in `tests/test_layers.py`: `core` never imports `app.ai` or `app.modules`; `app/ai` never imports `app.modules`.
- File naming: `ai_config.py` (folder prefix) and `interviews_config.py` (module prefix); the new core helper file has no prefix, as the other core files.
- Security: secrets stay `SecretStr`, `hide_input_in_errors` on every group, the unknown-key error never shows a value, `.env.example` kept in step, nothing hardcoded.
- Definition of done: tests and lint after each step, `graphify update .`, a summary, no commit.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx | call sites of every moved setting in `app/` and `tests/`, factory callers in tooling, dotted string patch targets, test layout |
| graphify | importers of `Settings` and the config module (spec-phase query reused) |
| grilling | feedback file location, seam confirmation, checkpoint interval |
| ponytail | plain pydantic-settings, no nested delimiter, typed vendors, `env_values` kept in the test |
| tdd | seams for the three test-first steps |

## Ready to Implement
- All spec requirements are mapped to steps; AC1-AC14 and EC1-EC15 each have a step and a test mode (no uncovered IDs).
- Every step has a Test tag, exact files and a verification command; the gate commands are listed.
- Approaches Considered is filled; the checkpoint interval is set (every 3 steps).
- Seams for Steps 2, 3 and 4 are user-confirmed.
- One spec deviation (AC10 wording) was fixed in the spec; the plan review of 2026-11-29 is applied (group-by-group migration, typed vendors, nested `env_names`, `build_tracer` signature, copy-then-delete tests, valid truth-table samples, temporary-directory startup test).

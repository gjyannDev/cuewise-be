# Implementation: Settings refactor (grouped, owned by their users)

## Status
Ready for PR (all 12 steps done; run /review-feature low next)
Health Check: all present (review level: low)

## Completed Steps
- [x] 1. Baseline and truth table
- [x] 2. Shared helpers
- [x] 3. AI settings (checkpoint after)
- [x] 4. Interviews feedback settings
- [x] 5. Env-name contract test
- [x] 6. Migrate the llm group (checkpoint after)
- [x] 7. Migrate the embeddings and speech groups
- [x] 8. Migrate the prompts and langfuse groups
- [x] 9. Migrate the feedback settings (checkpoint after)
- [x] 10. Slim core and drop legacy
- [x] 11. Startup check and `.env.example`
- [x] 12. Docs and final checks

## Current Step
None: all 12 steps are done.

## Final results (2026-11-29)
- `uv run pytest -q`: 2737 passed, 10 skipped (2747 collected); after the review fixes (R1-R4) 2741 passed, 10 skipped (2751 collected). Baseline: 2684 passed + 1 flake + 10 skipped (2695 collected). The flake passed in this run.
- `uv run --with ruff ruff check .`: 47 errors, the same 47 as the baseline (27 UP007, 10 I001, 9 UP035, 1 F401).
- `app.openapi()`: identical to the Step 1 snapshot (17 paths).
- pyright: 0 errors on every file this feature touched; `pyright app` reports 10 errors in 3 files nobody touched here (`profile_schema.py` x8, `interviews_feedback.py`, `interviews_report.py`); no pyright baseline was recorded, they are not in this diff.
- Collected count: 2695 + 17 + 65 + 11 + 3 + 8 - 52 = 2747. The 52 are the net of `tests/core/test_config.py` (66 -> 14).
- `graphify update .` run: 8038 nodes, 22755 edges.
- AC14 inspected: a second vendor = a settings class, an attribute on `LlmSettings`, its name in `LLM_VENDORS` (all in `ai_config.py`) and a builder in `llm_factory._CHAT_MODELS`; `core/config.py` untouched.

## Acceptance criteria trace
| AC | Where it is met |
|----|-----------------|
| AC1 | `test_core_holds_only_app_database_and_auth_settings`; `tests/test_layers.py` |
| AC2 | `tests/ai/test_ai_config.py` (groups, no prefixes) |
| AC3 | `tests/modules/interviews/constants/test_interviews_config.py`; search: no `feedback` in `app/ai` outside task names |
| AC4 | `tests/test_env_contract.py::test_every_variable_is_still_read_into_the_same_value` |
| AC5 | search of `app/` and `tests/` empty (Step 10) |
| AC6 | `tests/test_env_startup.py` |
| AC7 | `tests/ai/test_ai_config.py` (same messages, blank = unset) |
| AC8 | `tests/test_layers.py` passes in every gate run |
| AC9 | searches empty in Steps 6-10 (the two `settings.speech` hits read `AiSettings.speech`) |
| AC10 | counts above; removed tests and assertion edits listed in this file |
| AC11 | ruff 47 = baseline; OpenAPI identical |
| AC12 | `test_env_example_lists_exactly_the_variables_the_groups_read` |
| AC13 | `CLAUDE.md` updated (tree, Settings rule, Secrets/config); `docs/ai-engineering-upgrade-path.md` pointer; `graphify update .` run |
| AC14 | inspection above, recorded in `learnings.md` |

## Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module)
- `uv run pytest -q`: 2684 passed, 1 failed, 10 skipped (2695 collected, 82 s).
- The one failure is the known flake `tests/modules/profile/utils/test_profile_read_resume.py::test_a_valid_docx_gives_its_paragraphs_then_its_table`: it passes alone (42 passed in that file). Recorded under Baseline Failures.
- `uv run --with ruff ruff check .`: 47 errors (27 UP007, 10 I001, 9 UP035, 1 F401), all pre-existing.
- `app.openapi()`: 17 paths, saved as sorted JSON in the session scratchpad (`run/openapi_before.json`).
- Env-name truth table: 43 variables (`.env.example` lists 45 lines with `=`; two are the commented `LLM_CLOUDFLARE_*` example lines). Saved as `run/env_truth_table.json`; Step 5 embeds it in `tests/test_env_contract.py`, so it outlives the scratchpad.
- Working tree at start: the previous feature (ai-module-restructure) is already committed (HEAD 75f4ebd). Only `docs/features/ai-module-restructure/task.md` (F2 tick), `graphify-out/cache/last_query_stamp` and `docs/features/config-refactor/` were changed or untracked.

## Changes Made
- Step 2: new `app/core/settings_base.py` (`BlankIsUnset`, `SettingsGroup` with `load(env_file=...)`, `env_names`, `check_env_file`) and `tests/core/test_settings_base.py` (17 tests). Suggested commit: `feat(config): add shared settings helpers (blank-as-unset, env_names, check_env_file)`.
- Step 3: new `app/ai/ai_config.py` (`AiSettings` with groups `llm` (+ typed vendor `google`), `embeddings`, `speech` (+ `stt`, `tts`), `prompts`, `langfuse`; `ProviderConfig`, `SpeechEncoding`, `LLM_VENDORS`; singleton `ai_settings`), `tests/ai/test_ai_config.py` (63 tests), 2 more tests and `load_subgroups` in `app/core/settings_base.py`. Suggested commit: `feat(config): add grouped AI settings in app/ai/ai_config.py (not wired in yet)`.
- Step 4: new `app/modules/interviews/constants/interviews_config.py` (`FeedbackSettings`, instance `feedback_settings`) and `tests/modules/interviews/constants/test_interviews_config.py` (11 tests).
- Step 5: new `tests/test_env_contract.py` (3 tests; the Step 1 truth table is embedded as `EXPECTED`, with the sample inputs as `INPUT`).
- Post-Step-3 fix: Pyright rejected `cls(**load_subgroups(...))`; `load_subgroups` now returns `dict[str, Any]` and the `_env_file` call carries the same `# pyright: ignore[reportCallIssue]` the old `Settings()` had. `pyright` on the new files: 0 errors.
- Step 6: `build_chat_model(AiSettings)` (`app/ai/llm/llm_factory.py`); readers moved to `ai_settings.llm.*` in `llm_chat.py`, `llm_stream.py`, the interviews answer/start dependencies, the profile dependencies, `scripts/interview_report.py`, `main.py` and the interviews/profile eval tools; 19 test files patched or rebuilt. Suggested commit: `refactor(config): read the llm settings from ai_settings.llm`.
- Step 7: `build_embedder`, `build_transcriber`, `build_synthesizer` take `AiSettings` (the embedder reads `settings.llm.google.api_key`); `tts_deepgram.py` imports `SpeechEncoding` from `ai_config`; `main.py`, the ingest CLI and the RAG eval use `ai_settings`. Suggested commit: `refactor(config): read the embeddings and speech settings from ai_settings`.
- Step 8: `build_tracer(AiSettings, *, environment)` (the caller passes core `APP_ENV`, or `"eval"`), `build_prompt_store(AiSettings, ...)`, `prompts_sync`, `main.py`, the eval tools. `run_rag_task` lost its now-unused `settings` argument. Suggested commit: `refactor(config): read the prompts and langfuse settings from ai_settings`.
- Step 9: `interviews_feedback_dependencies.py` reads `feedback_settings`; `interviews_feedback_evals.py` takes a typed `FeedbackSettings` (fields without the `feedback_` prefix); the eval entry passes `feedback_settings` and no longer imports core `settings`. No test read or patched `feedback_*`. Suggested commit: `refactor(config): read the feedback settings from the interviews module`.
- Step 10: `app/core/config.py` is now eight fields on `SettingsGroup` (so it ignores keys it does not own; the startup check in Step 11 replaces the old `extra_forbidden`); `settings = Settings.load()`. `tests/core/test_config.py` rewritten (14 tests). Suggested commit: `refactor(config): slim core settings to app, database and auth; drop the legacy-key fields`.
- Step 11: `main.py` (`known_env_names()` and `check_env_file(...)` first thing in the lifespan), `.env.example` regrouped with a header (feedback block moved to the end; every name and comment kept), `tests/test_env_startup.py` (7 tests, each in a temporary directory), `.env.example` check added to `tests/test_env_contract.py`. The developer's real `.env` was checked by key name only: no unknown key. Suggested commit: `feat(config): stop startup on an unknown key in .env; regroup .env.example`.
- Step 12: `CLAUDE.md` (tree, new "Settings live with their owner" rule, Secrets/config), `docs/ai-engineering-upgrade-path.md` (one pointer), `docs/features/config-refactor/learnings.md`. Suggested commit: `docs(config): document the settings groups; add learnings for the config refactor`.
- Suggested commit order: (1) Steps 2-5 new files; (2) Steps 6-9 migration; (3) Steps 10-11 slim core, startup check, `.env.example`; (4) docs and the feature folder.
- The user commits manually.

## Test Results
- Step 2 gate: `uv run pytest -q` 2702 passed, 10 skipped (baseline 2684 passed + 1 flake + 10 skipped; +17 new tests, flake passed); ruff 47 errors = baseline.
- Step 11 gate: 2737 passed, 10 skipped (2747 collected = 2739 + 8 new); ruff 47; pyright 0 errors on `main.py` and `app/core`.
- Step 10 gate: 2728 passed, 1 failed (the known flake), 10 skipped; 2739 collected = 2791 before - 52 removed (50 copied or split cases + 6 legacy-key cases) ; ruff 47; pyright 0 errors on `app/core`; AC5 and AC9 searches empty (the two `settings.speech` hits in `speech_factory.py` read `AiSettings.speech`, the new path).
- Step 9 gate: 2781 passed, 10 skipped; ruff 47; pyright 0 errors on the three touched files; feedback search empty (only task-name constants match).
- Step 8 gate: 2781 passed, 10 skipped; ruff 47; pyright 0 errors on `app/ai` and `main.py`; prompts and langfuse searches empty (the remaining `prompt_source` hits are trace label keys).
- Step 7 gate: 2781 passed, 10 skipped; ruff 47; pyright 0 errors on `app/ai` and `main.py`; embeddings and speech searches empty.
- Step 6 gate: 2781 passed, 10 skipped (count unchanged); ruff 47 = baseline; llm search empty except the Step 7 embeddings items.
- Step 4 gate: 2778 passed, 10 skipped; ruff 47. Step 5 gate: 2781 passed, 10 skipped; ruff 47.
- Step 3 gate: 2767 passed, 10 skipped (+65 new tests: 63 in `tests/ai/test_ai_config.py`, 2 in `tests/core/test_settings_base.py`); ruff 47 errors = baseline (new files clean).

## Tests Pending
- None. No real-model eval is owed (no prompt, model, retrieval or LLM logic changed; recorded in `learnings.md`).

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 2 | blank / whitespace value becomes None, real value kept and still validated | spec | EC6 | pass |
| T2 | 2 | `env_names` from prefix, alias replaces prefix, class or instance | spec | EC14 | pass |
| T3 | 2 | `env_names` walks nested groups and a plain aggregate | spec | EC14 | pass |
| T4 | 2 | `check_env_file`: known names in any case pass, missing file skipped, unknown keys named without values | spec | EC1, EC2, EC3, EC13 | pass |
| T5 | 2 | group ignores unowned keys, OS env wins over `.env`, `env_file=None`, blank env key unset, error hides input, mutable | spec | EC4, EC6, EC7, EC12, EC13 | pass |
| T6 | 3 | nested vendor group builds from `LLM_GOOGLE_*`; a variable named like a group (`LLM_GOOGLE`, `STT`, `TTS`) is never read as JSON | spec | AC2, shape check | pass |
| T7 | 3 | llm defaults, limits, `LLM_PROVIDERS` rules with the same messages, blank = unset, key never in repr/errors | spec | AC7, EC5, EC6, EC13 | pass |
| T8 | 3 | vendors: typed attributes in `LLM_VENDORS`, `provider_configs`, `chat_params`, missing-variable names | spec | AC14 | pass |
| T9 | 3 | langfuse on only with both keys; prompts source and timings; embeddings defaults, no own key, dimensions = vector column; speech stt/tts names, defaults, bounds, blank key | spec | AC2, AC7, EC6, EC8, EC11 | pass |
| T10 | 3 | OS env beats `.env`; unknown `.env` key does not fail load; groups mutable; import loads and fails with the same message; `env_names(AiSettings)` covers all variable names | spec | EC4, EC7, EC10, EC12, EC14 | pass |
| T11 | 3 | group built from constructor values (used by `test_chat_contract.py` in Step 6) | code-derived | plan risk | pass |
| T13 | 4 | five feedback settings: defaults, variable names, `.env` read, bounds refuse to start, bounds themselves allowed | spec | AC3 | pass |
| T14 | 5 | every one of the 43 variables is read into the same value through core, AI and feedback groups; the contract names a missing or wrong variable; known names = contract names | spec | AC4, EC14 | pass |
| T15 | 10 | core holds exactly the eight fields; core imports with no LLM variable and without `app.ai`; `app_env` defaults to development | spec | AC1, EC9 | pass |
| T16 | 11 | unknown or misspelled key stops startup naming it, never the value; lowercase known name passes; no `.env` skips; dev CLI ignores a bad key | spec | AC6, EC1-EC4 | pass |
| T18 | review | bare `.env` line counted not printed; unknown keys and bare lines both reported; non-string alias fails loudly; aliased group built by variable name | inferred | review R1, R3, R4 | pass |
| T17 | 11 | `.env.example` lists exactly the 43 pre-refactor names and exactly what the groups read | spec | AC12 | pass |
| T12 | 2 | `load` passes the env file to sub-groups; `load_subgroups` on a plain model | code-derived | Step 3 need | pass |

## Open Questions
- None.

## Baseline Failures
- `tests/modules/profile/utils/test_profile_read_resume.py::test_a_valid_docx_gives_its_paragraphs_then_its_table`: flaky under the full run, passes alone (not caused by this feature).
- ruff: 47 pre-existing errors (10 in `alembic/`).

## Legacy-key test cases removed in Step 10 (AC10)
- `test_removed_llm_settings_refuse_to_start_and_point_to_the_new_ones` (3 parametrisations)
- `test_blank_removed_settings_are_tolerated` (3 parametrisations)

## Tests removed or moved in Step 10 (AC10)
The six legacy-key cases listed above are gone on purpose (replaced by the AC6 tests in Step 11). 50 more cases of the old `tests/core/test_config.py` were deleted because Step 3 had copied them (66 old tests - 10 kept - 6 legacy = 50) to `tests/ai/test_ai_config.py` (same assertions, new paths); `test_embedding_retries_default_to_one_and_are_listed_in_env_example` was split (defaults: `test_embedding_defaults`; env-example half: `test_env_example_lists_the_embedding_retries`), `test_langfuse_off_and_env_defaults_when_unset` was split (langfuse off: `test_langfuse_is_off_when_unset_and_blank_keys_count_as_unset`; `app_env` default: `test_app_env_defaults_to_development` in core). The `.env.example` checks, the JWT cases and the reasoning-cap check stay in `tests/core/test_config.py`, only with a shared `_example_keys()` helper. New: `test_core_holds_only_app_database_and_auth_settings` (AC1), `test_core_imports_without_any_llm_variable_set` (EC9), `test_app_env_defaults_to_development`, `test_env_example_lists_the_embedding_retries`.

## Assertion edits for renamed setting paths (AC10)
Step 6 (llm group). Only paths changed; no expected value changed.
- `settings.llm_max_retries` / `llm_total_budget_seconds` / `llm_timeout_seconds` / `llm_max_tokens` -> `ai_settings.llm.max_retries` ... in: `tests/ai/llm/test_chat_stream.py`, `tests/ai/resilience/test_retry_budget.py`, `tests/live/test_chat_stream_live.py`, `tests/modules/interviews/ai/calls/{test_decide,test_feedback_turn,test_summary,test_write}.py`, `tests/modules/interviews/ai/turn/test_stream_turn.py`, `tests/modules/interviews/routes/{test_feedback_endpoint,test_job_description_summary,test_start_llm,test_turn_budget,test_turn_unavailable}.py`, `tests/modules/interviews/tooling/evals/{test_evals,test_summary_evals}.py`, `tests/modules/profile/ai/test_profile_extract.py`, `tests/modules/profile/conftest.py`.
- `monkeypatch.setattr(settings, "llm_max_retries", 0)` / `("llm_total_budget_seconds", ...)` -> `monkeypatch.setattr(ai_settings.llm, "max_retries", 0)` etc. in the same files.
- `tests/ai/llm/test_chat_factory.py`: fixture builds `AiSettings.load(env_file=None)`; `Settings.llm_provider_configs` patch -> `LlmSettings.provider_configs`; `settings.llm_chat_params("google")` -> `settings.llm.chat_params("google")`; imports `ProviderConfig` from `app.ai.ai_config`.
- `tests/ai/llm/test_chat_contract.py`: `Settings(_env_file=None, llm_providers=..., llm_google_api_key=..., llm_google_model=...)` -> `AiSettings(llm=LlmSettings(providers=[...], google=GoogleSettings(api_key=..., model=...)))`.
- `tests/modules/interviews/tooling/evals/test_retrieval_eval.py`: the fake `settings` namespace no longer carries `llm_provider_configs` (the eval reads the model name from `ai_settings`, which is `gemini-test` under `tests/conftest.py`, the value the namespace held).
Step 8 (prompts and langfuse).
- `tests/ai/tracing/test_tracing.py`: `_settings` builds `AiSettings.load(env_file=None)`; the two `build_tracer(...)` calls without an environment now pass `environment="development"` (the new required keyword; the value is what the old default `APP_ENV` gave).
- `tests/test_prompt_store_lifespan.py`, `tests/test_tracing_lifespan.py`, `tests/test_startup_prompts.py`: the `build_tracer` replacement lambdas take `(_settings, environment)`; `monkeypatch.setattr(settings, "prompt_source", ...)` -> `monkeypatch.setattr(ai_settings.prompts, "source", ...)`.
- `tests/live/test_prompt_drift_live.py`: `settings.langfuse_enabled` -> `ai_settings.langfuse.enabled`; `build_tracer(ai_settings, environment=settings.app_env)`.
- `tests/modules/interviews/tooling/evals/test_retrieval_eval.py`: `run_rag_task(args, None, quiet(lf))` (the unused settings argument is gone; the fake namespace is removed).

Step 7 (embeddings and speech). Paths only.
- `tests/ai/conftest.py`: `settings_with` builds `AiSettings.load(env_file=None)`.
- `tests/ai/embeddings/test_embeddings_factory.py`: the no-key case sets `no_key.llm.google.api_key = None` instead of `model_copy(update={"llm_google_api_key": None})`.
- `tests/ai/resilience/test_retry_budget.py`: `settings.embedding_timeout_seconds` / `embedding_max_retries` -> `ai_settings.embeddings.*`; `settings.speech.stt` / `.tts` -> `ai_settings.speech.*`.
- `tests/ai/speech/test_deepgram.py`: `SpeechEncoding` imported from `app.ai.ai_config`.
- `tests/live/test_deepgram_aura_live.py`: `settings.speech.*` -> `ai_settings.speech.*`.
- `tests/modules/interviews/tooling/ingest/test_knowledge_ingest_cli.py`: patch target `app.core.config.settings.llm_google_api_key` -> `app.ai.ai_config.ai_settings.llm.google.api_key`.
- `tests/modules/interviews/tooling/evals/test_retrieval_eval.py`: the fake `settings` namespace no longer carries `embedding_configured` (nothing reads it).
Step 6 docstrings: `app/ai/resilience/resilience_retry.py` and `tests/ai/resilience/test_retry_budget.py` name `LLM_MAX_RETRIES` instead of `llm_max_retries`.

## Known Issues
- The baseline flake `test_a_valid_docx_gives_its_paragraphs_then_its_table` failed in both full runs of Step 10 (and in the baseline run); it passes alone, in every subset tried and under 12 hash seeds, and touches no settings code. Not investigated: outside this feature. Suspect: it depends on object identity or memory reuse in the docx table reader.
- Plan note: `tests/ai/conftest.py` (`settings_with`) did not change in Step 6: it is only used by the embeddings and speech factory tests, which still take the old `Settings` until Step 7; Step 7 moves it. The eval tools keep their core `settings` argument for the tracer, embedder and feedback until Steps 7-9 remove those uses.
- Speech groups (`SttSettings`, `TtsSettings`, `SpeechSettings`) read variables through per-field aliases, so a constructor call by field name (`TtsSettings(timeout_seconds=1)`) is silently ignored (`extra="ignore"`). `populate_by_name` is off on purpose: with it pydantic-settings would also read unprefixed names (`MODEL`, `TIMEOUT_SECONDS`). Tests patch the attribute on the instance instead. Revisit in Step 7 if a test needs to construct them.

## Deviations from Plan
- Step 8: plan.md said `build_tracer(ai_settings, environment=...)` keeps "one positional argument" so the three lifespan tests' `lambda _settings: ...` keep working, but also said the caller passes the environment label. Both cannot hold: `main.py` now calls `build_tracer(ai_settings, environment=settings.app_env)`, and the three lambdas take `(_settings, environment)`. Behaviour is unchanged (the label is still `APP_ENV`). plan.md Step 8 updated to match. Approved by: user's "continue" at the Step 6 checkpoint; flagged here for review.

## Debug Log
One entry per `/debug` invocation (written by debug).

## Review
Written by `/review-feature`. Re-runs append new IDs and keep existing statuses.

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | should-fix | security-review (manual, secrets in the diff) | app/core/settings_base.py:56 | `check_env_file` names every key `dotenv_values` returns that no group reads. A line in `.env` that holds only a value and no `=` (for example a pasted API key on its own line) is returned as a key with value `None`, so the startup error prints it: running `check_env_file` on a file with the line `sk-live-abc123SECRETTOKEN` produced `Unknown key(s) in ...: FOO, sk-live-abc123SECRETTOKEN`. That breaks the rule that the error names keys, never values, and the text lands in the terminal and the logs. Fix: for keys whose value is `None` do not print the text; report a count of malformed lines instead, and add a test for it. | fixed (Fixed 2026-11-29: `check_env_file` counts lines without `=` and never prints them; the message is now `Bad .env file <path>: unknown key(s): ...; N line(s) without '=' (not shown)...`. Tests: `test_a_line_without_an_equals_sign_is_counted_never_printed`, `test_unknown_keys_and_malformed_lines_are_both_reported`.) |
| R2 | nit | code-review (self-read) | app/ai/ai_config.py:175 | `AiSettings.load` types `env_file` as `str \| None`, but `SettingsGroup.load` and the tests pass a `Path`. Runtime is fine; a type checker run over `tests/` would flag it. Fix: `str \| Path \| None`. | fixed (Fixed 2026-11-29: `AiSettings.load(env_file: str \| Path \| None)`.) |
| R3 | nit | code-review (self-read) | app/core/settings_base.py:42 | `env_names` only understands a string alias. A group that later uses `AliasChoices` (or a `validation_alias` object) would be reported with a wrong name (prefix plus field name), and the startup check would then reject a valid key. No group does this today. Fix: handle `AliasChoices` or fail loudly on a non-string alias. | fixed (Fixed 2026-11-29: `env_names` raises `TypeError` for an alias that is not a plain string; test `test_an_alias_that_is_not_a_plain_string_fails_loudly`.) |
| R4 | nit | traceability (self-read) | app/ai/ai_config.py:113 | Speech groups read through per-field aliases, so `TtsSettings(timeout_seconds=1)` is silently ignored (`extra="ignore"`). Known and recorded under Known Issues; no test guards it, so a test that builds those groups by field name would pass while testing nothing. Fix: a small test that builds each aliased group by alias and by field name, or document the rule in the class docstring. | fixed (Fixed 2026-11-29: the trap is documented on `SettingsGroup` and pinned by `test_an_aliased_group_is_built_by_its_variable_name_and_a_field_name_is_ignored`.) |

Check results (level: low; after the R1-R4 fixes the gate commands were re-run: 2741 passed, 10 skipped; ruff 47; pyright 0 errors on the changed files):
- `uv run --with ruff ruff check .` -> pass (47 errors, the same 47 as the baseline)
- full test suite -> not run: low level; the Final results in this file record a green full run on the final code (2737 passed, 10 skipped); only docs changed after it
- type checker (pyright) -> run during Step 12, not re-run: 0 errors on every file this feature touched; `pyright app` shows 10 errors in 3 untouched files (`profile_schema.py`, `interviews_feedback.py`, `interviews_report.py`)
- dependency audit, migration round-trip, static security scan -> not run: low level (no dependency or migration change in this diff; `python-dotenv` is already declared in pyproject.toml)
- code-review (level low) -> no runtime-correctness finding in the uncommitted `app/` diff; its stale-name grep was blocked, but the same searches ran in Steps 6-10 and were empty
- security-review -> run by hand on the settings and `.env` handling (secrets are in the diff): one finding (R1); `SecretStr`, `hide_input_in_errors` and the JWT secret length rule are unchanged
- llm-security -> checked by hand: no prompt file changed, and the LLM call code changed only in where it reads its settings; no finding
- simplify -> not run: low level
- project rules (CLAUDE.md) -> pass: layer and import directions (`tests/test_layers.py` green), file naming, secrets from env, `.env.example` kept in step, no commit or stage
- traceability -> every AC and EC has a passing test or a recorded verification (see the AC trace above)

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| 1 | lean-ctx | read config.py and .env.example |
| 2 | tdd, test, ponytail | red-green slices (a)-(e); `AliasChoices` aliases not handled in `env_names` on purpose (none planned) |
| 6 | ponytail, lean-ctx | group-by-group migration; CRLF-safe scripted edits (many test files are CRLF in the working tree) |
| 4 | tdd, test | seam 3 (user-confirmed in plan) |
| 5 | test | contract test, after-mode |
| 3 | tdd, test, ponytail | red-green slices (a)-(i); shape check passed, so no fallback to a flat `AiSettings` was needed |

## Links
- Spec: docs/features/config-refactor/spec.md
- Plan: docs/features/config-refactor/plan.md

---

## Validation Checklist (before PR)
- [x] All plan.md steps complete
- [x] Full test suite + build green (not just per-step tests)
- [x] Gate commands green on every step (or `gate: none found` recorded)
- [x] Every `/debug` invocation logged in Debug Log; no step left `blocked`
- [x] Every spec.md acceptance criterion met by actual code and covered by a passing spec test (or verification noted)
- [x] Open Questions resolved or explicitly surfaced to the user
- [x] No skipped, deleted, or loosened tests; baseline failures listed separately
- [x] task.md fully updated
- [x] learnings.md written; pending measurements marked and matching Tests Pending
- [x] Commits documented
- [x] No open blockers
- [x] Code follows project CLAUDE.md
- [x] No unresolved plan deviations

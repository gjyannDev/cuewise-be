# Implementation Plan: AI module restructure (`app/ai/` by capability)

## Overview
Move `app/core/ai/` and `app/core/speech/` into a top-level `app/ai/` organised by capability, move the test fakes to `tests/fakes/`, and organise `interviews/ai/` by job. Pure refactor, no behaviour change (spec: `docs/features/ai-module-restructure/spec.md`).

## Architecture & Design
`app/ai/` becomes a sibling of `app/core/` and `app/modules/`, with these subfolders: `llm/`, `prompts/`, `tracing/`, `embeddings/`, `speech/{stt,tts}/` and `resilience/`, plus `ai_dependencies.py`. Dependencies run one way: `app/ai` may import `app.core` (config, logging, errors) and never `app.modules`, and `app/core` never imports `app.ai`. `tests/test_layers.py` enforces both. Feature modules keep calling the AI package from their `ai/`, `services/`, `dependencies/` and `tooling/` folders as today; only the import paths change.

## Approaches Considered
The spec settled the approach: a top-level `app/ai/`, subfolders by capability, the `<folder>_` prefix and four phases. The open choice was how to sequence phase 0.

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. Phase 0 renames `core/ai` to `ai/` **and** `core/speech` to `ai/speech/` (both unchanged inside) | The new "core never imports app.ai" rule holds on the real tree from phase 0, so the layer test is fully on from the start | **Yes**: every phase ends green with every rule on (spec EC11) |
| B. Phase 0 renames only `core/ai`; speech moves in phase 1 | Until phase 1, `core/speech/gateway.py` imports `app.ai`, so the new core rule must be switched off or excused for one phase | No: a temporary exception in the layer test is the kind of thing that gets forgotten |
| C. One pass for all moves | Fewest import rewrites (each file is touched once) | No: the user chose phased delivery (spec); a failure is harder to pin down |

## Spec Requirements -> Implementation
- Baseline (AC9, AC10, AC13) -> Step 1
- `app/core/ai` and `app/core/speech` become `app/ai`, and tests become `tests/ai` (AC1, AC8) -> Step 2, finished by Steps 5–8
- Layer rules (AC7, EC7–EC9) -> Step 3
- `CLAUDE.md` updated (AC12) -> Step 4
- Speech capability, Deepgram split, speech factory (AC3, AC4, EC4, EC10) -> Step 5
- `llm/` and `resilience/` (AC1, AC4, EC3) -> Step 6
- `prompts/` and `tracing/`; prompt sync CLI path (AC1, AC11, EC1) -> Step 7
- `embeddings/`, `ai_dependencies.py`, `factory.py` removed, fakes to `tests/fakes/` (AC1, AC4, AC5, EC5, EC6) -> Step 8
- Shared eval helpers to `app/ai/evals/` and the cross-feature tooling rule (AC14, AC15, EC15) -> Step 9
- `interviews/ai/` subfolders and mirrored tests (AC6) -> Step 10
- `interviews/tooling/` subfolders, eval and ingest command paths, report script (AC16, EC14, EC16) -> Step 11
- Final checks: prefix rule, no old paths, OpenAPI, CLIs, lint, graphify, learnings (AC2, AC8, AC10–AC13, EC2, EC12, EC13) -> Step 12

## Implementation Steps
Checkpoint interval: at the end of each phase (after Steps 4, 5, 9, 12).

Rules for every move step:
- Move files with plain `mv`. Never `git mv`, never stage.
- Every new folder gets an empty `__init__.py`. No folder is created without a file.
- Rewrite absolute imports (`app.core.ai...`), relative imports (`from .x`, `from ..ai.x`), string targets in `monkeypatch.setattr("app....")`, test-to-test imports (`tests.core.ai.test_retry`), and docstrings or comments that name the old path.
- After each step, search `app/`, `tests/` and `CLAUDE.md` for the old module paths of that step. Nothing may remain.
- Test files keep their file names, so pytest's basename uniqueness holds (`tests/` has no `__init__.py`; the default import mode needs unique basenames). The new file names in Steps 5 and 8 are checked for uniqueness when created.

**Phase 0: rename, rules, docs**

1. **Record the baseline.** Save these to the scratchpad, not the repo:
   - the `uv run pytest -q` summary, with the failing test IDs and the collected count;
   - the `uv run --with ruff ruff check .` error count;
   - `app.openapi()` as sorted JSON, written by a one-off `uv run python -c` that imports `app.main`.
   - Files: none in the repo. Verify: the three outputs exist and the failing IDs are listed in task.md. Test: skip (measurement only).

2. **Rename the packages.**
   - Move:
     - `app/core/ai/` to `app/ai/`, with every file name unchanged;
     - `app/core/speech/` to `app/ai/speech/`, with every file name unchanged;
     - `tests/core/ai/` to `tests/ai/`;
     - `tests/core/speech/` to `tests/ai/speech/`.
   - Rewrite `app.core.ai` to `app.ai` and `app.core.speech` to `app.ai.speech` everywhere: 39 app files, 81 test files, 8 speech importers.
   - Fix the path arithmetic in `PROMPTS_DIR`. The file is now one level higher: `parents[2]` would point at the repo root, so make it `parents[1]`, which still points at `app/prompts`.
   - Update the `python -m app.core.ai.prompt_sync` lines in that module's docstring and in `tests/live/test_prompt_drift_live.py`.
   - Update the two `core/ai/...` comments in `app/core/config.py`.
   - Update the two string targets: `app.core.ai.factory.GoogleEmbedder` in `test_factory.py`, and `app.core.ai.factory.build_embedder` in `tests/modules/interviews/tooling/test_retrieval_eval.py`.
   - Files: everything above, plus `app/main.py`. Verify: gate commands. The search for `app.core.ai`, `app.core.speech`, `core/ai` and `core/speech` in `app/` and `tests/` is empty, and `uv run python -m app.ai.prompt_sync --help` runs. Test: skip (pure move, covered by the full suite).

3. **Layer rules for `app/ai`.** Work in `tests/test_layers.py` in red-to-green slices, one rule at a time.
   - **3a.** `_may_import_llm_libraries` allows `app/ai/**` at any depth and `app/modules/<feature>/ai/**` at any depth. Drop the `app/core/ai` case.
   - **3b.** `check_core` reports a file under `app/core/` that imports `app.ai...`.
   - **3c.** A new check reports a file under `app/ai/` that imports `app.modules...`.
   - **3d.** The controller rule names `app.ai` instead of `app.core.ai`.
   - Update the existing synthetic cases that use `app/core/ai/...` paths, and the real-tree test for the new check.
   - Files: `tests/test_layers.py`. Verify: `uv run pytest tests/test_layers.py -q`, then the gate commands. Test: first.
   - Seam (user-confirmed): the public check functions `check_layers`, `check_sdks`, `check_core` and the new app/ai check. Each is called with a `{path: source}` dict, one synthetic failing case per rule, plus a real-tree pass.

4. **Update `CLAUDE.md`.**
   - The architecture tree gets `ai/` with its planned subfolders, and `core/` loses `ai`.
   - File naming: inside `app/ai/` the prefix is the immediate folder name; feature modules keep the feature prefix in every subfolder.
   - LangChain is allowed in `app/ai/` and the feature `ai/` folders.
   - The eval trigger list names `app/ai/`.
   - Test fakes live in `tests/fakes/`.
   - The import directions: `app/ai` imports `app.core` only, and `app/core` never imports `app.ai`.
   - Files: `CLAUDE.md`. Verify: the search for `core/ai` and `core.ai` in `CLAUDE.md` is empty, and the gate commands pass. Test: skip (docs). **Checkpoint.**

**Phase 1: speech**

5. **Speech capability.**
   - Inside `app/ai/speech/`:
     - `audio.py`, `limits.py` and `gateway.py` become `speech_audio.py`, `speech_limits.py` and `speech_gateway.py`;
     - `app/ai/transcriber.py` becomes `speech/stt/stt_contract.py`;
     - `app/ai/synthesizer.py` becomes `speech/tts/tts_contract.py`.
   - Split `app/ai/deepgram.py` with every name unchanged:
     - `_DeepgramAdapter` goes to `speech/speech_deepgram.py`;
     - `DeepgramTranscriber` and `_parse` go to `speech/stt/stt_deepgram.py`;
     - `DeepgramSynthesizer` and the encoding/media-type map go to `speech/tts/tts_deepgram.py`.
   - Move `build_transcriber` and `build_synthesizer`, with the `app.stt` and `app.tts` loggers, out of `app/ai/factory.py` into `speech/speech_factory.py`.
   - Tests: `test_deepgram.py`, `test_speech_contracts.py`, `test_audio.py` and `test_gateway.py` go to `tests/ai/speech/`. The two Deepgram-key builder tests in `test_factory.py` go to a new `tests/ai/speech/test_speech_factory.py`, with assertions unchanged.
   - Files: the above, `app/main.py`, the voice dependencies, routes and services in `interviews/`, and `app/ai/dependencies.py`. Verify: `uv run pytest tests/ai/speech -q`, then the gate commands. Search: no `app.ai.deepgram`, `app.ai.transcriber`, `app.ai.synthesizer`, `app.ai.speech.audio`, `.gateway` or `.limits`. Test: skip (move only; EC4 and EC10 are covered by the existing Deepgram, gateway and builder tests). **Checkpoint.**

**Phase 2: the rest of `app/ai/`**

6. **LLM and resilience.**
   - Rename into `llm/`:
     - `provider.py` to `llm/llm_contract.py`;
     - `chat.py` to `llm/llm_chat.py`;
     - `chat_stream.py` to `llm/llm_stream.py`;
     - `chat_chain.py` to `llm/llm_chain.py`;
     - `chat_errors.py` to `llm/llm_errors.py`;
     - `json_reply.py` to `llm/llm_json_reply.py`.
   - Move `build_chat_model`, `_google_chat_model` and `_CHAT_MODELS` from `factory.py` to `llm/llm_factory.py`. Keep the Gemini SDK import inside `_google_chat_model` (EC3).
   - Rename `retry.py` to `resilience/resilience_retry.py`.
   - Tests:
     - `test_chat.py`, `test_chat_chain.py`, `test_chat_contract.py`, `test_chat_errors.py`, `test_chat_factory.py`, `test_chat_stream.py` and `test_langchain_behaviour.py` go to `tests/ai/llm/`;
     - `test_retry.py` and `test_retry_budget.py` go to `tests/ai/resilience/`.
   - Files: the above and every importer. `provider` alone has 66 imports, so this is the largest rewrite. Verify: `uv run pytest tests/ai/llm tests/ai/resilience -q`, then the gate commands. The search for the old module names is empty, and a search confirms `langchain_google_genai` is imported only inside `_google_chat_model` in `llm/llm_factory.py` and in `llm/llm_errors.py`. Test: skip (move only).

7. **Prompts and tracing.**
   - Rename into `prompts/`:
     - `prompt_registry.py` to `prompts/prompts_registry.py`;
     - `prompt_store.py` to `prompts/prompts_store.py`;
     - `prompt_sync.py` to `prompts/prompts_sync.py`;
     - `prompts.py` to `prompts/prompts_template.py`;
     - `context.py` to `prompts/prompts_context.py`.
   - `PROMPTS_DIR` goes back to `parents[2]`, which still points at `app/prompts`.
   - Update the CLI path to `python -m app.ai.prompts.prompts_sync` in the docstring and the live drift test.
   - Rename into `tracing/`: `tracing.py` to `tracing/tracing_tracer.py`, and `chat_tracing.py` to `tracing/tracing_chat.py`.
   - Tests:
     - `test_context.py`, `test_prompt_registry.py`, `test_prompt_store.py`, `test_prompt_sync.py` and `test_prompts.py` go to `tests/ai/prompts/`;
     - `test_tracing.py` and `test_chat_tracing.py` go to `tests/ai/tracing/`.
   - Files: the above and every importer. `tracing` has 49 imports, `context` 28 and `prompt_registry` 25. Verify: `uv run pytest tests/ai/prompts tests/ai/tracing -q`, then the gate commands. `uv run python -m app.ai.prompts.prompts_sync --help` runs, the old `python -m app.ai.prompt_sync` fails with "No module named" (EC1), and the offline prompt checks (`tests/test_startup_prompts.py`, the interviews prompt tests) pass. Test: skip (move only).

8. **Embeddings, dependencies, fakes and the end of `factory.py`.**
   - Rename into `embeddings/`: `embedder.py` to `embeddings/embeddings_contract.py`, and `google_embedder.py` to `embeddings/embeddings_google.py`.
   - Move `build_embedder` and the `app.rag` logger to `embeddings/embeddings_factory.py`, then delete `factory.py`. It is empty by now.
   - Rename `dependencies.py` to `app/ai/ai_dependencies.py`.
   - Fakes:
     - `chat_fake.py` goes to `tests/fakes/fakes_chat.py`;
     - `fake.py` goes to `tests/fakes/fakes_clients.py`;
     - `tests/provider_fakes.py` goes to `tests/fakes/fakes_provider.py`;
     - `tests/provider_chat.py` goes to `tests/fakes/fakes_provider_chat.py` (18 importers).
   - Split what remains of `test_factory.py`:
     - the embedder builder tests go to `tests/ai/embeddings/test_embeddings_factory.py`;
     - the fake-double tests go to `tests/fakes/test_fakes.py`.
   - `test_google_embedder.py` goes to `tests/ai/embeddings/`.
   - Update the string targets: `GoogleEmbedder` now resolves in `app.ai.embeddings.embeddings_factory`, and so does `build_embedder` (the tooling imports it lazily at call time).
   - Files: the above, `app/main.py`, the interviews and profile `dependencies/`, `tooling/` and services. Verify: `uv run pytest tests/ai tests/fakes -q`, then the gate commands. The route tests that override `get_chat_model` and the other AI dependencies pass (EC6), and the "no Google key" embedder test passes (EC5). No file under `app/` defines `Fake*`, `fake_reply` or `fake_chunks` (AC5). Test: skip (move only; the test split moves test functions without changing assertions).

9. **Shared eval helpers and the tooling rule.** Two red-to-green slices first, in `tests/test_layers.py`:
   - **9a.** A synthetic case: a file under `app/modules/profile/` importing `app.modules.interviews.tooling...` is reported (EC15). Add the rule to `_violation`: target folder `tooling` of a different feature, the same shape as the cross-feature repository rule. Red at first.
   - **9b.** The real-tree test. It stays red until the move below, which makes it green.
   - Then move `app/modules/interviews/tooling/interviews_eval_runs.py` to `app/ai/evals/evals_runs.py`, with every name unchanged. Rewrite its importers: the four interviews eval modules, `profile/tooling/profile_evals.py` (drop its "lifting them to core is a later refactor" comment), `tests/modules/interviews/tooling/test_eval_runs.py` (moved to `tests/ai/evals/`) and `test_retrieval_eval.py`.
   - Files: `tests/test_layers.py`, `app/ai/evals/__init__.py`, `app/ai/evals/evals_runs.py`, the importers above. Verify: `uv run pytest tests/test_layers.py tests/ai/evals tests/modules/profile/tooling -q`, then the gate commands. The search for `interviews_eval_runs` is empty, and so is the search for `app.modules.interviews` under `app/modules/profile/` (AC14). Test: first.
   - Seam (user-confirmed in planning: the `check_*` functions with a `{path: source}` dict): `check_layers`. **Checkpoint.**

**Phase 3: `interviews/ai/` and `interviews/tooling/`**

10. **Interviews `ai/` subfolders.** File names stay unchanged.
   - Moves:
     - `context/`: `interviews_context.py`;
     - `turn/`: `interviews_turn.py`, `_turn_types`, `_turn_rows`, `_turn_limits`, `_turn_log`, `_reply_attempts`;
     - `calls/`: `interviews_decide.py`, `_write`, `_write_stream`, `_summary`, `_feedback`, `_feedback_turn`;
     - `reply/`: `interviews_reply.py`, `_model_schemas`;
     - `retrieval/`: `interviews_retrieve.py`, `_split`.
   - Relative imports gain a level: `from ..ai.x` becomes `from ..<sub>.x` or `from ...<folder>`. `from ..constants` becomes `from ...constants`.
   - `tests/modules/interviews/ai/` mirrors these subfolders. Each test file goes under the subfolder of the module it mainly imports.
   - Files: the 17 modules above, their importers in `services/`, `dependencies/`, `tooling/` and `utils/`, and the 24 test files. Verify: `uv run pytest tests/modules/interviews -q`, then the gate commands. `interviews/ai/` holds only `__init__.py` and the five subfolders (AC6). Test: skip (move only).

11. **Interviews `tooling/` subfolders.** File names stay unchanged.
   - Moves:
     - `evals/`: `interviews_evals.py`, `_feedback_evals`, `_rag_evals`, `_summary_evals`, `_profile_eval_metrics`;
     - `reports/`: `interviews_report.py`, `_report_render`, `_log`;
     - `ingest/`: `interviews_knowledge_ingest.py`.
   - Rewrite the importers: `app/scripts/interview_report.py`, the interviews tests, and the relative imports (one level deeper). Resources keep loading through `MODULE_DIR` in `interviews_constants.py`, which is not touched.
   - `tests/modules/interviews/tooling/` mirrors these subfolders; each test goes under the subfolder of the module it mainly imports. Its `data/` folder stays at the `tooling/` test root, and the tests that read it keep their paths (check every `Path(__file__)` in those tests).
   - Update the commands in `docs/evaluation-guide.md` and `docs/ai-engineering-upgrade-path.md`: `...tooling.evals.interviews_evals` and `...tooling.ingest.interviews_knowledge_ingest` (AC16). The user runs the evals, so `learnings.md` (Step 12) lists the old and new command side by side.
   - Files: the 9 modules above, `app/scripts/interview_report.py`, the 14 tooling test files, the two docs. Verify: `uv run pytest tests/modules/interviews/tooling tests -k "report or log or ingest or eval" -q`, then the gate commands. `--help` runs for both CLIs at the new path, the old `python -m app.modules.interviews.tooling.interviews_evals` fails with "No module named" (EC14), and the `interview_report` script tests pass (EC16). Test: skip (move only).

12. **Final checks and records.**
    - The prefix check lists every file under an `app/ai/` subfolder whose name does not start with `<folder>_`. The result must be empty (AC2).
    - The search for `app.core.ai`, `app.core.speech`, `core/ai` and `core/speech` in `app/`, `tests/` and `CLAUDE.md` is empty (AC8, EC2).
    - The `app.openapi()` JSON matches the Step 1 snapshot (AC10).
    - `--help` runs for `app.ai.prompts.prompts_sync` and for every module in `interviews/tooling/` and `profile/tooling/` that has a `__main__` (AC11).
    - pytest and ruff match the baseline: same failures, collected count = baseline + the new layer cases + 0 (AC9, AC13).
    - `git status` shows no change under `docs/features/` other than this feature's own folder (AC12). The only other docs changed are `docs/evaluation-guide.md` and `docs/ai-engineering-upgrade-path.md` (AC16).
    - No empty folders (EC13).
    - Run `graphify update .` (EC12).
    - Write `docs/features/ai-module-restructure/learnings.md`: what moved, the `PROMPTS_DIR` depth trap, the `monkeypatch` string-target trap, the old and new eval and ingest commands, and why no eval run was needed (spec).
    - Files: `learnings.md`. Verify: each command above. Test: skip (verification). **Checkpoint.**

## Affected Files & Patterns
- **App files:**
  - `app/ai/**` (all moved);
  - `app/main.py` (lifespan imports);
  - `app/core/config.py` (two comments);
  - `app/modules/interviews/{ai,services,dependencies,routes,tooling,utils}/*`;
  - `app/modules/profile/{ai,services,dependencies,tooling}/*`;
  - `app/modules/interviews/tooling/**` (grouped in Step 11) and `app/scripts/interview_report.py`.
- **Docs:** `CLAUDE.md`, `docs/evaluation-guide.md` and `docs/ai-engineering-upgrade-path.md` (command paths), plus this feature's `learnings.md` and `task.md`.
- **Tests:**
  - `tests/ai/**` and `tests/fakes/**` (moved and split);
  - `tests/modules/**` (imports and two string targets);
  - `tests/test_layers.py` (rules);
  - `tests/live/test_prompt_drift_live.py` (CLI path);
  - the root `tests/*.py` helpers that import AI modules (`conftest.py`, `prompt_render.py`, `test_*_lifespan.py`, `test_startup_prompts.py`).
- **Patterns to follow:** the layered-modules refactor (`docs/features/layered-modules/`), which used the same plain-`mv` discipline, no shims, a recorded baseline and an OpenAPI snapshot. The existing synthetic-source style in `test_layers.py`.
- **Risks:**
  - **`PROMPTS_DIR`** uses `Path(__file__).parents[N]`. The depth changes in Step 2 and again in Step 7. Getting it wrong breaks every prompt load, and the startup prompt tests catch it.
  - **String targets in `monkeypatch.setattr`** are not caught by import errors. They silently patch nothing, or raise on a missing attribute, so search for them explicitly.
  - **Basename collisions in pytest** (no `__init__.py`): keep test file names, and check the new ones (`test_speech_factory.py`, `test_embeddings_factory.py`, `test_fakes.py`).
  - **Lazy imports inside functions** (the Gemini SDK, `build_embedder` in tooling) don't fail at import time. The step searches cover them.
  - **Logger names** are fixed strings (`app.llm`, `app.stt`, `app.tts`, `app.rag`). Moving the code keeps them, so log parsing is unaffected.

## Testing Strategy
- Framework and command: pytest, `uv run pytest -q` (`pythonpath = ["."]`, `testpaths = ["tests"]`).
- Gate commands, run after every step:
  - `uv run pytest -q`, which includes `tests/test_layers.py`;
  - `uv run --with ruff ruff check .`;
  - the step's own search for old module paths, which must be empty.

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 2, 5–9, 12 | skip | folder layout checked by listing at Step 12 |
| AC2 | 12 | skip | prefix check over `app/ai/*/` |
| AC3 | 5 | skip | search: no file defines both Deepgram classes |
| AC4 | 5, 6, 8 | skip | `factory.py` absent; lifespan tests pass |
| AC5 | 8 | skip | no `Fake*` under `app/` |
| AC6 | 10 | skip | listing of `interviews/ai/` |
| AC7 | 3 | first | seam: `check_*` functions, user-confirmed |
| AC8 | each move step, 12 | skip | search for old paths |
| AC9 | every step, 12 | skip | compare with the Step 1 baseline |
| AC10 | 1, 12 | skip | OpenAPI JSON diff |
| AC11 | 7, 12 | after | run each CLI with `--help` |
| AC12 | 4, 12 | skip | `git status` on `docs/features/` |
| AC13 | 12 | skip | ruff vs baseline, `graphify update .` |
| AC14 | 9 | skip | search for `interviews_eval_runs` and for profile -> interviews imports |
| AC15 | 9 | first | seam: `check_layers`, user-confirmed |
| AC16 | 11 | after | listing of `tooling/`; both CLIs with `--help`; docs search |
| EC1 | 7 | after | old command fails, new one runs |
| EC2 | 12 | skip | search |
| EC3 | 6 | skip | search: the SDK import stays inside the builder |
| EC4 | 5 | skip | existing "no Deepgram key" builder tests |
| EC5 | 8 | skip | existing "no Google key" embedder test |
| EC6 | 8 | skip | existing route tests with dependency overrides |
| EC7 | 3 | first | synthetic case |
| EC8 | 3 | first | synthetic case |
| EC9 | 3 | first | synthetic cases at depth under `app/ai/` and feature `ai/` |
| EC10 | 5 | skip | existing Deepgram and gateway tests |
| EC11 | every step | skip | gate commands |
| EC12 | 12 | skip | `graphify update .` |
| EC13 | 12 | skip | find empty directories |
| EC14 | 11 | after | old eval command fails, new one runs |
| EC15 | 9 | first | synthetic case |
| EC16 | 11 | skip | existing `interview_report` script tests |

- **Must verify, not assume:**
  - `PROMPTS_DIR` resolves to `app/prompts` after Steps 2 and 7;
  - each `monkeypatch` string target resolves;
  - no duplicate test basenames.
- **Open questions:** none. Every EC in the spec has an expected outcome.
- **Known baseline failures:** recorded in Step 1. None are known before the run.

## Blockers & Resolutions
- The test file placement of the 24 interviews `ai` tests (a spec blocker) -> placement by the module each test mainly imports (Step 9).
- The file names inside `tests/fakes/` (a spec blocker) -> `fakes_chat.py`, `fakes_clients.py`, `fakes_provider.py`, `fakes_provider_chat.py` (user-decided).
- `test_factory.py` spans three capabilities -> split into `tests/ai/speech/test_speech_factory.py`, `tests/ai/embeddings/test_embeddings_factory.py` and `tests/fakes/test_fakes.py` (user-decided).
- The core rule would fail during phase 0 if speech stayed in core -> speech moves in Step 2 (Approach A).

## Trade-offs & Rationale
- **Rename first, restructure later** (Step 2 before Steps 5–8): most files' imports get rewritten twice. Each step is mechanical and independently green, which is what the user asked for.
- **`tests/provider_fakes.py` and `provider_chat.py` move to `tests/fakes/`**: this goes beyond the spec, which named only `chat_fake.py` and `fake.py`. The user chose it during planning so all doubles live in one place. Their scripting API is unchanged.
- **Eval helpers to `app/ai/evals/` and tooling subfolders** (added after the first plan, with the spec updated): this removes the only cross-feature tooling import and gives agent evals a home. The cost is a new eval command path the user must switch to; `learnings.md` lists old and new side by side.
- **The tooling rule lands with the move (Step 9), not in Step 3**: on the real tree it can only pass once `profile` stops importing interviews tooling.
- **Factory split** (spec AC4): each capability owns its builder, so ElevenLabs touches `speech_factory.py` only.
- **No eval run** (spec): there are no prompt, model or logic changes. `learnings.md` records the reason.

## Project Rules Applied
- `CLAUDE.md` Git rules: plain `mv`, nothing staged or committed.
- `CLAUDE.md` file naming, applied per the spec: the folder prefix in `app/ai/`, the feature prefix in feature modules.
- `CLAUDE.md` layer rules and LangChain confinement: kept, and moved to the new paths in `test_layers.py`.
- `CLAUDE.md` Definition of Done: tests and lint after every step, `graphify update .` at the end, no commit.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx | importer counts, `PROMPTS_DIR` depth, `monkeypatch` string targets, lazy imports, `test_factory.py` contents, basename uniqueness |
| graphify | importer map for `core/ai` (run in /feature; reused) |
| grilling | seam for Step 3, `tests/fakes` names, moving the old provider doubles, `test_factory.py` split |

## Ready to Implement
- Every spec requirement is mapped to a step; AC1–AC16 and EC1–EC16 are covered (no uncovered IDs).
- Every step has a Test tag, exact files and a verification command; the gate commands are listed.
- Approaches Considered is filled; checkpoints are set at the end of each phase.
- One deviation from the spec, the old provider doubles moving to `tests/fakes/`, was approved by the user.

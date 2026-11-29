# Feature: AI module restructure (`app/ai/` by capability)

## Problem
All AI code sits in two flat folders where the job of a file is only a filename prefix, and speech is split across two places:
- `app/core/ai/` holds 23 files (2,910 lines) for seven unrelated jobs side by side: the chat model layer (`chat*`, `provider`, `factory`), retries, prompts (`prompt_*`, `prompts`, `context`), tracing, embeddings, speech clients (`deepgram`, `transcriber`, `synthesizer`) and test fakes.
- The speech gateway and audio checks live in a second folder, `app/core/speech/`, which imports `app.core.ai` (`gateway.py` -> `provider`, `synthesizer`, `transcriber`). Core depends on its own AI subfolder.
- `deepgram.py` holds both speech-to-text and text-to-speech; `factory.py` builds chat models, speech clients and the embedder.
- `app/modules/interviews/ai/` holds 17 flat files (2,963 lines): context strategies, the turn machinery, the LLM calls, reply parsing and retrieval.

The offline tooling has the same shape problem, plus one cross-feature dependency:
- `profile/tooling/profile_evals.py` imports `interviews/tooling/interviews_eval_runs.py`, the experiment helpers every eval shares (git commit, run metadata and names, pacing, `run_cases` over Langfuse). That code isn't interview-specific: one feature's tooling depends on another feature's tooling, and `test_layers.py` doesn't check `tooling/`.
- `interviews/tooling/` holds 10 flat files (5,125 lines): evals, reports and log parsing, and the knowledge ingest CLI.

The next AI work (an ElevenLabs text-to-speech vendor, then custom agents) has no obvious home: each would add one more flat file and one more branch in `factory.py`. The code is hard to follow today and will get worse.

## Goal
A top-level `app/ai/` package organised by capability, and `interviews/ai/` organised by job, with **no behaviour change**. Measured by:
- `app/core/ai/` and `app/core/speech/` no longer exist; every file they held is in `app/ai/` (or `tests/fakes/` for the fakes), in the layout under Functional.
- `interviews/ai/` has no `.py` file at its root other than `__init__.py`.
- The shared eval helpers live in `app/ai/evals/`. No feature imports another feature's `tooling/`, and `interviews/tooling/` has no `.py` file at its root other than `__init__.py`.
- After every delivery phase, `uv run pytest` and `uv run --with ruff ruff check .` show no new failure against the baseline recorded before phase 0, with no test assertion edited.
- The OpenAPI document is identical before and after.
- Adding a second text-to-speech vendor needs a new file in `app/ai/speech/tts/` plus its wiring, and no change in `llm/`, `prompts/`, `tracing/` or `embeddings/`.

## Project Conventions
- Rule files consulted: `CLAUDE.md` (project root; there is no `.claude/rules/`), `tests/test_layers.py`, `docs/features/layered-modules/spec.md` (the last refactor of this kind, for style and precedent). Orientation through graphify, lean-ctx and the code.
- This feature **changes** these `CLAUDE.md` rules, which are updated in phase 0, together with the code:
  - "Architecture" tree: adds top-level `app/ai/` with its subfolders and drops `ai` from the `core/` comment; `core/` stays for config, errors, logging, middleware, security and tokens.
  - "File naming": inside `app/ai/` every file is prefixed with its **immediate folder** name (`app/ai/llm/llm_chat.py`, `app/ai/speech/tts/tts_deepgram.py`). Feature modules keep the **feature** prefix in every subfolder (`interviews/ai/turn/interviews_turn.py`).
  - "Provider abstraction (LangChain)": LangChain and vendor SDKs may be imported only in `app/ai/` and the feature `ai/` folders (was `app/core/ai/`).
  - "Compare AI changes against the baseline": the trigger list names `app/ai/` (was `core/ai/`).
  - Test fakes live in `tests/fakes/`.
- Constraints from `CLAUDE.md` that stay in force:
  - Git: never commit, push, stage, amend or reset. Files move with plain `mv`, not `git mv`.
  - Layer rules (route -> controller -> service -> repository) are unchanged: services keep calling the feature's `ai/` functions; controllers still never import the AI package.
  - Layer folders have an empty `__init__.py` (no re-exports); no folder without a file.
  - No Alembic change.
  - Tooling: lean-ctx for exploration and edits, `graphify update .` at the end, real test and lint results reported.
- Decided with the user (this conversation):
  - Top-level `app/ai/`, not subfolders inside `app/core/ai/`.
  - The `<folder>_` filename prefix is kept inside the new subfolders.
  - `deepgram.py` is split into separate STT and TTS files, with no behaviour change.
  - The fakes (`chat_fake.py`, `fake.py`) move to `tests/fakes/`: no `app/` file imports them; only tests do.
  - `interviews/ai/` is restructured in this feature, as the last phase, by moving files only. `interviews_context.py` (580 lines) moves whole; splitting it is a later refactor.
  - Tests mirror the new subfolders.
  - Delivery in phases, green after each (see User Flow).
  - Import rules both ways: `app/ai` never imports `app.modules`, and `app/core` never imports `app.ai`.
  - No shims: old import paths and the old `python -m app.core.ai.prompt_sync` command stop existing.
  - AI settings stay in `app/core/config.py`; `app/ai` only reads them.
  - No eval run: a pure move with no prompt, model or logic change. The covering evidence is the unit tests, `test_layers.py`, the identical OpenAPI document and the offline prompt checks. The skip is recorded in this feature's `learnings.md`.
  - Historical docs under `docs/features/*` keep their old paths; only living docs are updated.
  - Added after the plan (this conversation): the shared eval helpers move to `app/ai/evals/`, a layer rule forbids one feature importing another's `tooling/`, and `interviews/tooling/` is grouped into `evals/`, `reports/` and `ingest/`.
  - Follow-ups noted in `task.md` (not this feature): one AI bundle at startup, AI settings to `app/ai`, a shared TTS contract suite, the agents layout, splitting `interviews_context.py`, and porting the old `FakeProvider` tests.
- Assumptions made explicit (say so if wrong):
  - Logger names are fixed strings (`app.llm`, `app.stt`, `app.tts`, `app.rag`), not module paths, so log lines and the usage reports do not change.
  - Prompt files, the prompt registry data and Langfuse prompt names are unaffected; only the Python modules that read them move.

## User Flow
The "user" is the developer working in the repo.

1. Opens `app/ai/` and sees one folder per capability: `llm/`, `prompts/`, `tracing/`, `embeddings/`, `speech/` (with `stt/` and `tts/`), `resilience/`.
2. Follows a chat call: a feature's `ai/` function -> `app/ai/llm/llm_chat.py` -> `llm_chain.py` -> the LangChain model built in `llm_factory.py`; errors leave through `llm_errors.py`; retries come from `resilience/`.
3. Adds a text-to-speech vendor by adding a file next to `tts/tts_deepgram.py` that implements the contract in `tts/tts_contract.py`.
4. Opens `interviews/ai/` and finds the context strategies in `context/`, the turn machinery in `turn/`, each LLM call in `calls/`, reply parsing in `reply/` and retrieval in `retrieval/`.
5. If a change imports a feature module from `app/ai`, imports `app.ai` from `app/core`, or imports LangChain outside the allowed folders, `tests/test_layers.py` fails and names the file and the import.
6. Runs the prompt sync CLI as `uv run python -m app.ai.prompts.prompts_sync [--seed|--promote <v>|--check]`.

Delivery phases, each ending green (tests and lint) with results reported:
- **Phase 0:** rename `app/core/ai/` to `app/ai/` and `tests/core/ai/` to `tests/ai/`, with no restructure. Update `test_layers.py` and `CLAUDE.md`, and the `prompt_sync` command paths in its docstring and the live drift test.
- **Phase 1:** speech. Merge `app/core/speech/` and the speech clients into `app/ai/speech/`, and split Deepgram into STT and TTS.
- **Phase 2:** the rest of `app/ai/` (`llm/`, `prompts/`, `tracing/`, `embeddings/`, `resilience/`), plus fakes to `tests/fakes/`.
- **Phase 2 (end):** the shared eval helpers move to `app/ai/evals/`, with the cross-feature tooling rule.
- **Phase 3:** `interviews/ai/` subfolders, then `interviews/tooling/` subfolders.

7. Runs the evals as `uv run python -m app.modules.interviews.tooling.evals.interviews_evals --task <task>`. `docs/evaluation-guide.md` gives the new commands.

## Requirements

### Functional

**Target layout of `app/ai/`** (the file names are targets; the plan may adjust a name, keeping the prefix rule)

| Today | Target |
|---|---|
| `core/ai/provider.py` | `ai/llm/llm_contract.py` |
| `core/ai/chat.py` | `ai/llm/llm_chat.py` |
| `core/ai/chat_stream.py` | `ai/llm/llm_stream.py` |
| `core/ai/chat_chain.py` | `ai/llm/llm_chain.py` |
| `core/ai/chat_errors.py` | `ai/llm/llm_errors.py` |
| `core/ai/json_reply.py` | `ai/llm/llm_json_reply.py` |
| `core/ai/factory.py` | split by what it builds: `build_chat_model` -> `ai/llm/llm_factory.py`; `build_transcriber`, `build_synthesizer` -> `ai/speech/speech_factory.py`; `build_embedder` -> `ai/embeddings/embeddings_factory.py` |
| `core/ai/retry.py` | `ai/resilience/resilience_retry.py` |
| `core/ai/prompt_registry.py`, `prompt_store.py`, `prompt_sync.py` | `ai/prompts/prompts_registry.py`, `prompts_store.py`, `prompts_sync.py` |
| `core/ai/prompts.py` | `ai/prompts/prompts_template.py` |
| `core/ai/context.py` | `ai/prompts/prompts_context.py` |
| `core/ai/tracing.py` | `ai/tracing/tracing_tracer.py` |
| `core/ai/chat_tracing.py` | `ai/tracing/tracing_chat.py` |
| `core/ai/embedder.py` | `ai/embeddings/embeddings_contract.py` |
| `core/ai/google_embedder.py` | `ai/embeddings/embeddings_google.py` |
| `core/ai/transcriber.py` | `ai/speech/stt/stt_contract.py` |
| `core/ai/synthesizer.py` | `ai/speech/tts/tts_contract.py` |
| `core/ai/deepgram.py` | `DeepgramTranscriber` -> `ai/speech/stt/stt_deepgram.py`; `DeepgramSynthesizer` -> `ai/speech/tts/tts_deepgram.py`; the shared `_DeepgramAdapter` -> `ai/speech/speech_deepgram.py` |
| `core/speech/audio.py`, `limits.py`, `gateway.py` | `ai/speech/speech_audio.py`, `speech_limits.py`, `speech_gateway.py` |
| `core/ai/dependencies.py` | `ai/ai_dependencies.py` |
| `core/ai/chat_fake.py`, `core/ai/fake.py` | `tests/fakes/` |

**Target layout of `interviews/ai/`** (files keep their names; only the folder changes)

| Subfolder | Files |
|---|---|
| `context/` | `interviews_context.py` |
| `turn/` | `interviews_turn.py`, `interviews_turn_types.py`, `interviews_turn_rows.py`, `interviews_turn_limits.py`, `interviews_turn_log.py`, `interviews_reply_attempts.py` |
| `calls/` | `interviews_decide.py`, `interviews_write.py`, `interviews_write_stream.py`, `interviews_summary.py`, `interviews_feedback.py`, `interviews_feedback_turn.py` |
| `reply/` | `interviews_reply.py`, `interviews_model_schemas.py` |
| `retrieval/` | `interviews_retrieve.py`, `interviews_split.py` |

`profile/ai/` (2 files) is unchanged.

**Shared eval helpers**
- `interviews/tooling/interviews_eval_runs.py` moves whole to `app/ai/evals/evals_runs.py` (`Score`, `git_commit`, `run_metadata`, `run_name`, `run_stamp`, `pacer`, `notes_fingerprint`, `run_description`, `run_cases`, `final_line`), with names and behaviour unchanged. It is offline dev tooling: no runtime code imports it.
- The interviews evals and `profile/tooling/profile_evals.py` import it from there.

**Target layout of `interviews/tooling/`** (files keep their names; only the folder changes)

| Subfolder | Files |
|---|---|
| `evals/` | `interviews_evals.py` (the CLI), `interviews_feedback_evals.py`, `interviews_rag_evals.py`, `interviews_summary_evals.py`, `interviews_profile_eval_metrics.py` |
| `reports/` | `interviews_report.py`, `interviews_report_render.py`, `interviews_log.py` |
| `ingest/` | `interviews_knowledge_ingest.py` (the CLI) |

`profile/tooling/` (3 files) is unchanged. Resource files keep loading through `MODULE_DIR` in `interviews_constants.py`, which the move doesn't touch.

**Layer check (`tests/test_layers.py`)**
- LangChain and vendor SDK imports are allowed only under `app/ai/**` and `app/modules/<feature>/ai/**` (any depth).
- New: a file under `app/ai/` that imports `app.modules...` is reported.
- New: a file under `app/core/` that imports `app.ai...` is reported.
- The controller rule names `app.ai` (was `app.core.ai`): a controller importing it is reported.
- New: a file in one feature that imports another feature's `tooling/` is reported.
- Each new rule has a synthetic-source case proving it fails, and the real tree passes.

**Moves that must keep working**
- `app/main.py` lifespan builds the tracer, prompt store, chat chain, transcriber, synthesizer, embedder and context manager from their new modules, and puts them on `app.state` under the same names.
- FastAPI dependency overrides in tests target the same functions at their new path (`get_chat_model`, `get_tracer`, `get_prompt_store`, `get_transcriber`, `get_synthesizer`).
- `python -m app.ai.prompts.prompts_sync` runs with `--help` and `--check`.
- The offline tooling (`interviews/tooling/**`, `profile/tooling/*`) imports from the new paths and runs with `--help`.
- `app/scripts/interview_report.py` imports the report and log modules from `tooling/reports/` and gives the same output.
- Tests that import from other test files (`tests.core.ai.test_retry.Clock`, `tests.core.ai.test_tracing.FakeClient`, ...) import from the moved test file.

**Documentation**
- `CLAUDE.md` updated as listed under Project Conventions.
- Module docstrings and comments that name an old path (`core/ai/factory.py`, `core/ai/deepgram.py`, ...) name the new one, including the two comments in `app/core/config.py`.
- Living docs that give a runnable command with an old path are updated: the `prompt_sync` command, and the eval and ingest commands in `docs/evaluation-guide.md` and `docs/ai-engineering-upgrade-path.md`. `docs/features/*` of earlier features are not edited.

**Tests**
- `tests/core/ai/` and `tests/core/speech/` become `tests/ai/`, mirroring `app/ai/` subfolders.
- `tests/modules/interviews/ai/` mirrors the new `interviews/ai/` subfolders.
- `tests/modules/interviews/tooling/` mirrors the new `tooling/` subfolders; `test_eval_runs.py` moves to `tests/ai/evals/`.
- Only imports, wiring and file locations change; no assertion changes and no test is deleted.

### Non-Functional
- **Behaviour**: identical responses, status codes, SSE events, error codes, log events and fields, Langfuse generations and labels, retry behaviour and database writes.
- **Security and privacy**: redaction labels, never-traced speech and embeddings, and the LangChain confinement rule keep the same effect; the layer test keeps enforcing it.
- **Performance**: no change; the Gemini SDK still loads lazily, only when Gemini is configured.
- **Dependencies**: none added.

## UX Requirements
N/A: no user-facing change. Developer ergonomics: the prefix rule keeps open tabs and tracebacks unambiguous (`stt_deepgram.py` vs `tts_deepgram.py`, never two `deepgram.py`).

## Constraints
- Scope of the import rewrite, measured before the change: 39 `app/` files and 81 `tests/` files import `app.core.ai`; 8 files import `app.core.speech`; 22 test files live in `tests/core/ai/` and `tests/core/speech/`.
- Most-imported modules today: `provider` (66 imports), `tracing` (49), `context` (28), `prompt_registry` (25), `chat` (25), `chat_fake` (23).
- `tests/` has no `__init__.py`; test helpers are imported as namespace modules (`tests.fake_langfuse`), and `tests/fakes/` must import the same way.
- The prompt sync command path is hard-coded in `prompt_sync.py`'s docstring and `tests/live/test_prompt_drift_live.py`.

## Blockers
None blocking the spec. Left to the plan:
- The exact file names inside `tests/fakes/` (`chat_fake.py` and `fake.py` hold chat, speech and embedder fakes).
- The file-by-file placement of the 24 `tests/modules/interviews/ai/` test files into subfolders.

## Edge Cases
- **EC1:** Old command `python -m app.core.ai.prompt_sync` -> fails with "No module named"; `python -m app.ai.prompts.prompts_sync --help` runs.
- **EC2:** Old import `from app.core.ai.provider import LLMError` anywhere in `app/` or `tests/` -> none remain (a search for `app.core.ai` and `app.core.speech` in `.py` files finds nothing).
- **EC3:** Gemini is not configured -> `langchain_google_genai` is still not imported at startup (the lazy import in the chat builder is kept).
- **EC4:** `DEEPGRAM_API_KEY` is empty -> transcriber and synthesizer are `None`, the same two warnings are logged, and the interview works as text, as today.
- **EC5:** Google key is empty -> embedder is `None` and the same warning is logged; reference notes fall back to role and level.
- **EC6:** A test overrides `get_chat_model` (or another AI dependency) -> the override applies, because the test imports the function from `app.ai.ai_dependencies`.
- **EC7:** A file in `app/ai/` imports `app.modules.interviews...` -> the layer test fails naming that file.
- **EC8:** A file in `app/core/` imports `app.ai...` -> the layer test fails naming that file.
- **EC9:** A service, route or repository imports LangChain or a vendor SDK -> the layer test fails, as today; a file at any depth under `app/ai/` or a feature `ai/` may import it.
- **EC10:** The split Deepgram STT and TTS clients retry, time out and map errors -> exactly as before; the existing Deepgram and speech-gateway tests pass unchanged apart from imports.
- **EC11:** Only some phases are done -> `uv run pytest` is green at the end of every phase.
- **EC12:** `graphify-out/` is stale after the move -> `graphify update .` is run at the end.
- **EC13:** A subfolder would hold no file -> it is not created (no empty `agents/`, no empty `testing/`).
- **EC14:** Old command `python -m app.modules.interviews.tooling.interviews_evals` -> fails with "No module named"; `python -m app.modules.interviews.tooling.evals.interviews_evals --help` runs, and so does `...tooling.ingest.interviews_knowledge_ingest --help`.
- **EC15:** A file in `profile/` imports `app.modules.interviews.tooling...` (or any feature imports another feature's `tooling/`) -> the layer test fails naming that file.
- **EC16:** `app.scripts.interview_report` runs on a sample log -> same output as before; its existing tests pass.

## Acceptance Criteria
- [ ] **AC1:** `app/core/ai/` and `app/core/speech/` do not exist; `app/ai/` has `llm/`, `prompts/`, `tracing/`, `embeddings/`, `speech/stt/`, `speech/tts/`, `resilience/`, `evals/` and `ai_dependencies.py`, each folder with an empty `__init__.py`, and every file follows the mapping table (or a plan-adjusted name with the same prefix rule).
- [ ] **AC2:** Every file inside an `app/ai/` subfolder starts with that subfolder's name and an underscore.
- [ ] **AC3:** `DeepgramTranscriber` is in `speech/stt/`, `DeepgramSynthesizer` in `speech/tts/`, and no single file defines both.
- [ ] **AC4:** `factory.py` is gone; chat, speech and embedder builders each live in their capability folder, and `app/main.py` builds the same objects onto the same `app.state` names.
- [ ] **AC5:** `chat_fake.py` and `fake.py` content lives in `tests/fakes/`; no file under `app/` defines a fake model or client.
- [ ] **AC6:** `interviews/ai/` contains only `__init__.py` and the subfolders `context/`, `turn/`, `calls/`, `reply/`, `retrieval/`, holding the files listed in the table with unchanged file names.
- [ ] **AC7:** `tests/test_layers.py` reports: LangChain outside `app/ai/**` and feature `ai/**`; `app/ai` importing `app.modules`; `app/core` importing `app.ai`; a controller importing `app.ai`. Each rule has a passing synthetic failing case, and the real tree passes.
- [ ] **AC8:** A search of `app/`, `tests/` and `CLAUDE.md` finds no `app.core.ai`, `app.core.speech`, `core/ai` or `core/speech` reference.
- [ ] **AC9:** `uv run pytest` shows no new failure against the baseline recorded before phase 0, collects the same tests plus only the new layer-test cases, and the `tests/` diff shows only moves, imports and wiring.
- [ ] **AC10:** `app.openapi()` captured before phase 0 and after phase 3 is identical as JSON.
- [ ] **AC11:** `uv run python -m app.ai.prompts.prompts_sync --help` and `--help` for each `interviews/tooling` and `profile/tooling` CLI run without error.
- [ ] **AC12:** `CLAUDE.md` is updated as listed under Project Conventions; no file under `docs/features/` other than this feature's own is modified.
- [ ] **AC13:** `uv run --with ruff ruff check .` reports no new error against the baseline, and `graphify update .` has been run.
- [ ] **AC14:** `app/ai/evals/evals_runs.py` holds the shared eval helpers. `interviews_eval_runs.py` no longer exists, and no file in `profile/` imports `app.modules.interviews`.
- [ ] **AC15:** `tests/test_layers.py` reports a feature importing another feature's `tooling/`, with a passing synthetic failing case, and the real tree passes.
- [ ] **AC16:** `interviews/tooling/` contains only `__init__.py` and the subfolders `evals/`, `reports/`, `ingest/`, holding the files listed in the table with unchanged file names. The commands in `docs/evaluation-guide.md` and `docs/ai-engineering-upgrade-path.md` use the new paths.

## Out of Scope
- **ElevenLabs client and a `TTS_PROVIDER` setting**: the next feature. This one only gives it a home.
- **`app/ai/agents/`**: created with the first agent, not before (YAGNI; no empty folders).
- **Splitting `interviews_context.py`** into one file per strategy: a real refactor, kept separate from a pure move.
- **`profile/ai/`**: only 2 files, no structure problem.
- **Moving AI settings out of `core/config.py`**: a separate decision.
- **Rewriting historical `docs/features/*`**: they record what was true when written.
- **Evals**: no prompt, model or logic changes, so there is nothing to compare against the baseline.

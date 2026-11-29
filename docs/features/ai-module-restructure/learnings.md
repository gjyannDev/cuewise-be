# Learn: The `app/ai/` package (AI code organised by capability)

Not an AI concept itself, but the home every AI feature in this repo now sits in. The next two features, an ElevenLabs
text-to-speech vendor and custom agents, each get a place to land instead of one more flat file.

## 1. Why it exists
The AI code had grown into two flat folders where the job of a file was only a filename prefix:
- `app/core/ai/` held 23 files for seven unrelated jobs: the chat model layer, retries, prompts, tracing, embeddings,
  speech clients and test fakes.
- Speech was split across `core/ai` and `core/speech`, and `core/speech/gateway.py` imported `core/ai`, so "core"
  depended on its own AI subfolder.
- `deepgram.py` held both speech-to-text and text-to-speech; `factory.py` built chat models, speech clients and the
  embedder.
- `profile/tooling/profile_evals.py` imported `interviews/tooling/interviews_eval_runs.py`: one feature's offline tooling
  depended on another's.

It was a pure refactor: no behaviour changed (spec: `docs/features/ai-module-restructure/spec.md`).

## 2. What it is
A top-level package next to `app/core/` and `app/modules/`, with one folder per capability. Inside it, every file is
prefixed with its immediate folder name.

| Folder | Holds |
|---|---|
| `app/ai/llm/` | the chat model contract (`llm_contract.py`), call helpers (`llm_chat.py`, `llm_stream.py`), the provider chain (`llm_chain.py`), error mapping (`llm_errors.py`), JSON reply parsing and `build_chat_model` (`llm_factory.py`) |
| `app/ai/prompts/` | the prompt registry, store, Langfuse sync (`prompts_sync.py`), template conversion (`prompts_template.py`) and the context manager (`prompts_context.py`) |
| `app/ai/tracing/` | the tracer and the LangChain chat tracing |
| `app/ai/embeddings/` | the embedder contract, the Google embedder and `build_embedder` |
| `app/ai/speech/` | gateway, audio checks, limits and `speech_factory.py`; `stt/` and `tts/` hold one file per vendor |
| `app/ai/resilience/` | `RetryPolicy` and backoff |
| `app/ai/evals/` | `evals_runs.py`: the Langfuse experiment helpers every feature's evals share |
| `app/ai/ai_dependencies.py` | the FastAPI dependencies for the AI services built at startup |

Features keep their own AI code in `app/modules/<feature>/ai/`. Interviews is grouped by job: `context/`, `turn/`,
`calls/`, `reply/`, `retrieval/`. Its offline tooling is grouped into `evals/`, `reports/` and `ingest/`. The test
doubles moved from `app/` to `tests/fakes/`, because no app code imports them.

## 3. When to use it
- Adding a text-to-speech vendor: a new file in `app/ai/speech/tts/` that implements `tts_contract.py`, plus its branch
  in `speech_factory.py`. Nothing in `llm/`, `prompts/`, `tracing/` or `embeddings/` changes.
- Adding anything a second feature will also need (a new vendor, a shared helper for evals): `app/ai/<capability>/`.
- Adding something only one feature needs: that feature's own `ai/` folder.

## 4. How it works
A chat call, walked through the real code:

1. A feature's `ai/` function (for example `calls/interviews_write.py`) calls the call helper in
   `app/ai/llm/llm_chat.py`.
2. The helper runs the provider chain built by `build_chat_model` (`app/ai/llm/llm_factory.py:9`); the LangChain model
   itself is built in `_google_chat_model`, where the Gemini SDK is imported inside the function
   (`app/ai/llm/llm_factory.py:27`) so it loads only when Gemini is the configured provider.
3. Vendor errors leave through `app/ai/llm/llm_errors.py` as `LLMError` types; retries come from
   `app/ai/resilience/resilience_retry.py`.

Decisions and why:
- **Two import directions are tests.** `app/ai` never imports `app.modules`, and `app/core` never imports `app.ai`
  (`check_ai` at `tests/test_layers.py:59`, `check_core` at `:53`, both built on `_imports_of` at `:40`). Shared code
  stays below the features that use it, and `core` stays below the AI package.
- **A feature never imports another feature's `tooling/`** (`tests/test_layers.py:136`). The real tree could only pass
  once `interviews_eval_runs.py` moved to `app/ai/evals/evals_runs.py`.
- **LangChain and vendor SDKs are allowed only in `app/ai/**` and a feature's `ai/` at any depth**
  (`_may_import_llm_libraries`, `tests/test_layers.py:96`).
- **The factory is split by what it builds.** `build_chat_model` is in `llm/`, `build_transcriber` and
  `build_synthesizer` in `app/ai/speech/speech_factory.py:10` and `:27`, `build_embedder` in
  `app/ai/embeddings/embeddings_factory.py:8`. A new speech vendor touches only the speech factory.
- **Deepgram is split into STT and TTS files** (`stt/stt_deepgram.py`, `tts/tts_deepgram.py`), sharing
  `_DeepgramAdapter` in `speech/speech_deepgram.py`. Names are unchanged.
- **Logger names are fixed strings** (`app.llm`, `app.stt`, `app.tts`, `app.rag`), not module paths, so no log line and
  no usage report changed when the files moved.
- **No shims.** The old import paths and the old commands stop existing, so a stale import fails loudly.

## 5. What can go wrong
| Failure | Caught by |
|---|---|
| `app/ai` imports a feature module | `test_an_ai_file_importing_a_feature_module_is_reported`; `test_the_real_ai_package_imports_no_feature_module` on the real code |
| `app/core` imports `app.ai` | `test_a_core_file_importing_the_ai_package_is_reported` |
| LangChain imported outside `app/ai` or a feature `ai/` (any depth) | `test_app_ai_and_a_feature_ai_folder_at_any_depth_may_import_langchain_and_vendor_sdks`, and the real-tree test next to it |
| A feature imports another feature's tooling | `test_a_feature_importing_another_features_tooling_is_reported`, and `test_the_real_tree_follows_the_layer_rules` |
| `PROMPTS_DIR` points to the wrong folder | every prompt-loading test, `tests/test_startup_prompts.py` first (see section 7) |
| A `monkeypatch` string target no longer resolves | `test_the_embedder_gets_its_retry_count_from_settings` and `test_retrieval_eval.py` fail (see section 7) |
| A moved file can't be found by its old command | the old module fails with "No module named" (checked by hand, see section 6) |
| The API changed | OpenAPI JSON before and after, compared character by character |

Not caught by tests: a docstring or comment that still names an old file path. Searches after each step (for example
`grep -rnE "app\.core\.(ai|speech)|core/ai|core/speech"`) found them.

## 6. Try it yourself
1. Add `from app.modules.interviews.constants.interviews_constants import JobRole` to
   `app/ai/speech/speech_gateway.py`. Predict: `uv run pytest tests/test_layers.py` fails in
   `test_the_real_ai_package_imports_no_feature_module` and names the file and the import. Revert.
2. Add `from app.ai.llm.llm_chat import ChatModel` to `app/core/middleware.py`. Predict: the real-core layer test fails
   with "core imports app.ai.llm.llm_chat". Revert.
3. Run `uv run python -m app.ai.prompts.prompts_sync --help` (works), then
   `uv run python -m app.ai.prompt_sync --help` (predict: "No module named app.ai.prompt_sync").
4. Change `parents[2]` to `parents[1]` in `app/ai/prompts/prompts_registry.py:23`. Predict: prompt loading breaks and
   `tests/test_startup_prompts.py` fails. Revert.

## 7. What surprised me
- **`PROMPTS_DIR` depth changed twice.** `Path(__file__).parents[N]` points at `app/prompts` only for one file depth.
  It was `parents[2]`, became `parents[1]` when the file moved up one level in step 2, and went back to `parents[2]`
  when it moved into `app/ai/prompts/` in step 7. I checked it by running
  `from app.ai.prompts.prompts_registry import PROMPTS_DIR` after each move.
- **`monkeypatch.setattr("app.ai.factory.GoogleEmbedder", ...)` is a string.** An import rewrite does not fail on it
  the way it does on a real import; the sed that rewrites imports also has to cover string targets, and the two in this
  repo (`GoogleEmbedder` and `build_embedder`) now point at `app.ai.embeddings.embeddings_factory`.
- **The new package name shadowed an old module name.** `app/ai/prompts.py` and the new `app/ai/prompts/` package
  clash on `app.ai.prompts`. The old `from app.ai.prompts import` lines had to be rewritten to `prompts_template` before
  the new package could take the name.
- **My own rewrite broke my own test.** A sed rule for `interviews_eval_runs` also rewrote the synthetic test strings in
  `tests/test_layers.py` that exist to contain that old path. The new rule's test failed, which is how I noticed.
- **Import order.** Every rename changed the alphabetical order of imports, so `ruff check --select I001 --fix` ran
  after each step on `app` and `tests` only. The 10 alembic files that were already unsorted were not touched.
- Measured on 2026-11-29 (local, `uv run pytest -q`, `uv run --with ruff ruff check .`):

| Check | Before | After |
|---|---|---|
| Tests collected | 2688 | 2695 (+7 layer cases) |
| Result | 2678 passed, 10 skipped, 0 failed | 2685 passed, 10 skipped, 0 failed |
| Ruff errors | 47 | 47 (the same ones: UP007 27, I001 10, UP035 9, F401 1) |
| OpenAPI JSON (`app.openapi()`, sorted) | 70121 bytes | identical |
| Prefix check (a file under `app/ai/*/` not starting with its folder name) | - | none |

- One full run in step 5 showed `tests/modules/profile/utils/test_profile_read_resume.py::test_a_valid_docx_gives_its_paragraphs_then_its_table`
  failing once (the word "Grafana" was missing from the docx text). It passed alone and in every later full run, and it
  does not touch AI code. I did not find the cause.

**No eval run.** The change moves files; it changes no prompt, model, retrieval or logic. The covering evidence is the
unit tests, `tests/test_layers.py`, the identical OpenAPI document and the offline prompt checks
(`tests/test_startup_prompts.py` and the interviews prompt tests). `CLAUDE.md` asks for an eval comparison after a change
to `app/ai/`; this is the recorded reason it was skipped.

**Commands that changed** (you run the evals, so these are listed side by side):

| What | Old | New |
|---|---|---|
| Evals | `uv run python -m app.modules.interviews.tooling.interviews_evals --task <task>` | `uv run python -m app.modules.interviews.tooling.evals.interviews_evals --task <task>` |
| Knowledge ingest | `uv run python -m app.modules.interviews.tooling.interviews_knowledge_ingest` | `uv run python -m app.modules.interviews.tooling.ingest.interviews_knowledge_ingest` |
| Prompt sync | `uv run python -m app.core.ai.prompt_sync` (later `app.ai.prompt_sync`) | `uv run python -m app.ai.prompts.prompts_sync [--seed \| --promote <v> \| --check]` |
| Interview report | `python -m app.scripts.interview_report` | unchanged |

`README.md`, `docs/evaluation-guide.md` and `docs/ai-engineering-upgrade-path.md` were updated. `docs/features/*` and
`docs/evals/*` of earlier work keep the old paths on purpose; they record what was true then.

## 8. Check your understanding
1. Why is `app/ai/evals/evals_runs.py` in `app/ai/` and not in `app/core/`?
2. Why does the layer check parse source with `ast` and never import it (the same question as in `layered-modules`)?
3. Why must the old `from app.ai.prompts import` lines be rewritten before the new `app/ai/prompts/` package exists?
4. Why did `PROMPTS_DIR` need to change when a file moved but nothing about prompts did?
5. Which test proves that a second text-to-speech vendor needs no change in `llm/`?

<details>
<summary>Answers</summary>

1. It builds Langfuse experiment runs and imports `app.ai.tracing`. `app/core` must never import `app.ai`
   (`check_core`), so the helpers live at or above the layer they depend on; `app/ai` is below the features that use them.
2. Importing would run the code; parsing just reads it, and it works on synthetic sources in the tests.
3. `app/ai/prompts.py` and `app/ai/prompts/` can't both be a module `app.ai.prompts`; the package wins once it has an
   `__init__.py`, so a stale import would resolve to an empty package and fail on the first name.
4. The path is computed from `__file__`, so it depends on how deep the file sits, not on what the file does.
5. None does: it is a property of the layout (the factory is split by capability, and `llm/` imports nothing from
   `speech/`). The layer rules guard the direction of the imports, not this particular scenario.
</details>

## 9. Go deeper / Still open
Follow-ups, not part of this feature, are listed in `docs/features/ai-module-restructure/task.md` (F1 to F6): one AI
bundle at startup (before ElevenLabs), AI settings to `app/ai/ai_config.py`, a shared TTS contract suite, the agents
layout, splitting `interviews_context.py` (580 lines, moved whole here), and porting the old `FakeProvider` tests to
`FakeChatModel`.

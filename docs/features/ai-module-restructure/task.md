# Implementation: AI module restructure

## Status
Done. Steps 1-12 complete, ready for PR (run `/review-feature low` next). Not committed.
Health Check: all present (caveman, ponytail, tdd/test, debug available). Review (/review-feature) health: all present; level: low.
Baseline (2026-11-29, before any move): pytest 2678 passed, 10 skipped, 0 failed, 2688 collected. ruff 47 errors (UP007 27, I001 10, UP035 9, F401 1), all pre-existing. OpenAPI snapshot in the session scratchpad (`openapi_baseline.json`, 70121 bytes). Baseline failures: none.
Checkpoint interval: at the end of each phase (after Steps 4, 5, 9, 12).

## Steps
**Phase 0: rename, rules, docs**
- [x] 1. Record the baseline (pytest, ruff, OpenAPI)
- [x] 2. Rename `app/core/ai` + `app/core/speech` to `app/ai`, tests to `tests/ai`
- [x] 3. Layer rules for `app/ai` (test first)
- [x] 4. Update `CLAUDE.md`

**Phase 1: speech**
- [x] 5. Speech capability (stt/, tts/, Deepgram split, speech factory)

**Phase 2: the rest of `app/ai/`**
- [x] 6. LLM and resilience
- [x] 7. Prompts and tracing
- [x] 8. Embeddings, dependencies, fakes, `factory.py` removed
- [x] 9. Shared eval helpers to `app/ai/evals/` + cross-feature tooling rule (test first)

**Phase 3: interviews**
- [x] 10. `interviews/ai/` subfolders
- [x] 11. `interviews/tooling/` subfolders + eval/ingest command paths
- [x] 12. Final checks, `learnings.md`, `graphify update .`

## Current Step
Finished. All 12 steps done; open follow-ups F1-F6 below are not part of this feature.

## Changes Made
- Step 2: moved `app/core/ai` to `app/ai`, `app/core/speech` to `app/ai/speech`, `tests/core/ai` to `tests/ai`, `tests/core/speech` to `tests/ai/speech` (plain `mv`). Rewrote 130 files with sed (`app.core.ai`, `app.core.speech`, `tests.core.*`, `core/ai`, `core/speech`). `PROMPTS_DIR` now `parents[1]` (resolves to `app/prompts`). `ruff --select I001 --fix` on 6 files whose import order changed with the rename (ruff back to the baseline 47). Gate: the 4 failing tests were all in `test_layers.py`, fixed by Step 3. `python -m app.ai.prompt_sync --help` runs.
- Step 3 (test first, red then green): `tests/test_layers.py` has `check_ai` (app/ai never imports app.modules), `check_core` also reports `app.ai` imports, `_may_import_llm_libraries` allows `app/ai/**`; both share `_imports_of`. Controller rule already names `app.ai`. 6 new cases. Gate: 73 passed in `test_layers.py`.
- Step 4: `CLAUDE.md` updated (tree with `ai/` and `tests/ai`, `tests/fakes`; file naming per folder; import directions; LangChain confinement; eval trigger list; fakes location). Search for `core/ai` in it is empty.
- Phase 0 gate: pytest 2684 passed, 10 skipped (baseline 2678 + 6 new layer cases); ruff 47 (baseline 47).
- Suggested commit message: `refactor(ai): move core/ai and core/speech to app/ai, add layer rules and update CLAUDE.md`
- Step 5: speech capability. `app/ai/speech/` now has `speech_audio.py`, `speech_limits.py`, `speech_gateway.py`, `speech_factory.py` (`build_transcriber`, `build_synthesizer`, moved out of `factory.py`), `speech_deepgram.py` (`_DeepgramAdapter`), `stt/stt_contract.py`, `stt/stt_deepgram.py` (`DeepgramTranscriber`, `_parse`, `LISTEN_PATH`), `tts/tts_contract.py`, `tts/tts_deepgram.py` (`DeepgramSynthesizer`, `SPEAK_CONTENT_TYPES`, `SPEAK_PATH`). `deepgram.py`, `transcriber.py`, `synthesizer.py` are gone. The new files import `app.ai.provider` and `app.ai.retry` absolutely, so Steps 6 and 7 rewrite them with the same sed as every other importer. Tests: `test_deepgram.py`, `test_speech_contracts.py` moved to `tests/ai/speech/`; the 4 builder tests from `test_factory.py` moved unchanged to `tests/ai/speech/test_speech_factory.py` (with its own copy of the `settings_with` and `anyio_backend` fixtures, the file-local style the repo already uses). Gate: pytest 2684 passed, 10 skipped; ruff 47. Search for the old speech module paths is empty. Note: one full run showed `test_profile_read_resume.py::test_a_valid_docx_gives_its_paragraphs_then_its_table` failing ("Grafana" missing from the docx text); it passed alone and in the next two full runs, and does not touch speech. Unexplained flake, to watch.
- Step 6: `app/ai/llm/` has `llm_contract.py` (was `provider.py`), `llm_chat.py`, `llm_stream.py`, `llm_chain.py`, `llm_errors.py`, `llm_json_reply.py`, `llm_factory.py` (`build_chat_model`, `_google_chat_model`, `_CHAT_MODELS`; the Gemini SDK import stays inside `_google_chat_model`, plus `llm_errors.py`). `app/ai/resilience/resilience_retry.py` (was `retry.py`). `factory.py` keeps only `build_embedder` until Step 8. Importers rewritten by sed (about 100 files); relative imports of moved modules became absolute. Tests: `tests/ai/llm/` (7 files) and `tests/ai/resilience/` (2 files); test-to-test imports (`tests.ai.test_retry` etc.) rewritten. `ruff --select I001 --fix` on app and tests (import order only). Gate: pytest 2684 passed, 10 skipped; ruff 47; the search for the old module names is empty.
- Step 7: `app/ai/prompts/` has `prompts_registry.py`, `prompts_store.py`, `prompts_sync.py`, `prompts_template.py` (was `prompts.py`), `prompts_context.py` (was `context.py`); `app/ai/tracing/` has `tracing_tracer.py`, `tracing_chat.py`. `PROMPTS_DIR` is `parents[2]` again and resolves to `app/prompts`. The old `prompts.py` import (`from app.ai.prompts import`) was rewritten to `prompts_template` before the new package could shadow it. Tests: `tests/ai/prompts/` (5 files), `tests/ai/tracing/` (2 files); test-to-test imports rewritten. Verified (EC1): `python -m app.ai.prompts.prompts_sync --help` runs; `python -m app.ai.prompt_sync` fails with "No module named". Gate: pytest 2684 passed, 10 skipped; ruff 47.
- Step 8: `app/ai/embeddings/` has `embeddings_contract.py` (was `embedder.py`), `embeddings_google.py`, `embeddings_factory.py` (`build_embedder`, `app.rag` logger); `factory.py` is gone. `dependencies.py` is now `app/ai/ai_dependencies.py`. Fakes moved to `tests/fakes/`: `fakes_chat.py` (was `app/ai/chat_fake.py`), `fakes_clients.py` (was `app/ai/fake.py`), `fakes_provider.py`, `fakes_provider_chat.py` (the two old `tests/provider_*.py` doubles, approved deviation); `tests/fakes/` has no `__init__.py`, like the rest of `tests/`. `test_factory.py` split into `tests/ai/embeddings/test_embeddings_factory.py` (3 builder tests; the `GoogleEmbedder` monkeypatch string now targets `app.ai.embeddings.embeddings_factory.GoogleEmbedder`) and `tests/fakes/test_fakes.py` (the fake-double tests); the unused `GOOGLE` dict in the old file was not carried over. `test_google_embedder.py` moved to `tests/ai/embeddings/`. No `Fake*` class or `fake_reply` under `app/` (AC5). Gate: pytest 2684 passed, 10 skipped; ruff 47.
- Step 9 (test first): `tests/test_layers.py` `_violation` reports a feature importing another feature's `tooling/` (red: synthetic case failed; then the real-tree test went red because `profile_evals.py` imported interviews tooling). Then `interviews_eval_runs.py` moved whole to `app/ai/evals/evals_runs.py` (with `app/ai/evals/__init__.py`), names unchanged. Importers rewritten: the four interviews eval modules, `profile_evals.py` (its "lifting them to core is a later refactor" comment dropped), `test_retrieval_eval.py`, and `docs/evaluation-guide.md` (one path mention). `test_eval_runs.py` moved to `tests/ai/evals/`. A careless sed also rewrote my own synthetic test strings; restored. Checks: no `interviews_eval_runs` left in `app/`, `tests/` or the two docs; no `app.modules.interviews` under `app/modules/profile/` (AC14). Gate: pytest 2685 passed, 10 skipped (baseline + 7 new layer cases); ruff 47.
- Step 10: `interviews/ai/` has only `__init__.py` and `context/`, `turn/`, `calls/`, `reply/`, `retrieval/` (AC6), file names unchanged. A one-off script (kept in the session scratchpad, not the repo) first turned every relative import in the 17 files into an absolute one, then rewrote every `app.modules.interviews.ai.interviews_*` path (59 files), relative `..ai.interviews_*` imports from other folders, and the `ai/interviews_*.py` path comments; plain `mv` did the moves. Tests: `tests/modules/interviews/ai/` mirrors the subfolders (context 8, turn 2, calls 7, reply 4, retrieval 2); placement is by topic where the import counts tied. Gate: pytest 2685 passed, 10 skipped; ruff 47.
- Step 11: `interviews/tooling/` has `evals/` (5 files), `reports/` (3), `ingest/` (1), nothing else at the root but `__init__.py`. Same script approach. `app/scripts/interview_report.py`, the tests, `docs/evaluation-guide.md`, `docs/ai-engineering-upgrade-path.md` and `README.md` (runnable commands with the old path, found by a repo search) now use the new paths. `tests/modules/interviews/tooling/` mirrors the subfolders; its `data/` stays at the root, and `test_interview_report_formats.py` reads it with `Path(__file__).parents[1]`. Verified: `--help` runs for `...tooling.evals.interviews_evals`, `...tooling.ingest.interviews_knowledge_ingest`, `app.ai.prompts.prompts_sync` and `profile_evals`; the old `...tooling.interviews_evals` fails with "No module named" (EC14). `docs/evals/*` and `docs/features/*` of earlier work keep the old paths on purpose. Gate: pytest 2685 passed, 10 skipped; ruff 47.
- Step 12: final checks. Prefix check over `app/ai/*/` and `app/ai/speech/*/`: empty (AC2). Search for `app.core.ai`, `app.core.speech`, `core/ai`, `core/speech` in `app/`, `tests/`, `CLAUDE.md`, `README.md`, `docs/evaluation-guide.md`: empty (AC8); `docs/ai-engineering-upgrade-path.md` still names old paths in its history prose, left on purpose. `app.openapi()` JSON identical to the Step 1 snapshot (AC10). `--help` runs for `app.ai.prompts.prompts_sync`, `...tooling.evals.interviews_evals`, `...tooling.ingest.interviews_knowledge_ingest`, `profile_evals` and `app.scripts.interview_report` (AC11). No empty folders (EC13). `git status`: changes under `docs/` are this feature's folder, `docs/evaluation-guide.md` and `docs/ai-engineering-upgrade-path.md`, plus `README.md` and `CLAUDE.md`; nothing else under `docs/features/` (AC12, AC16). `graphify update .`: 7857 nodes, 22264 edges. `learnings.md` written. Final gate: pytest 2685 passed, 10 skipped, 2695 collected (baseline 2678 passed, 2688 collected, plus 7 new layer cases); ruff 47 (baseline 47). Known flake: one earlier full run failed `test_profile_read_resume.py` docx test once; never again.
- Suggested commit messages (user commits): `refactor(ai): move core/ai and core/speech to app/ai by capability` (Steps 2-9) and `refactor(interviews): group ai/ and tooling/ into subfolders` (Steps 10-11), then `docs(ai): add restructure learnings`.

## Follow-ups (do next, in this order)
Not part of this feature. Claude reminds the user about these when this feature is done and when the next AI feature starts. Tick each one when its own feature is specced.

- [ ] **F1. One AI bundle at startup** (small feature; do it before ElevenLabs).
  - Today `app/main.py` builds six AI objects and stores each on its own `app.state` attribute (tracer, prompt store, chat chain, context manager, transcriber, synthesizer).
  - Proposal: `build_ai(settings)` in `app/ai/` returns one `AIServices` object, stored as `app.state.ai`; `ai_dependencies.py` reads from it.
  - Payoff: a new TTS vendor or an agent is wired in one place in `app/ai/`, not across `main.py`, the dependencies and the lifespan tests.
- [x] **F2. AI settings to `app/ai/ai_config.py`** (specced as its own feature, `docs/features/config-refactor/spec.md`, to run before ElevenLabs; no longer part of the ElevenLabs feature).
  - `app/core/config.py` is 257 lines and holds `ProviderConfig` and the speech settings classes.
  - Move them in the same feature that adds `TTS_PROVIDER` and the ElevenLabs keys, rather than as a refactor on their own.
- [ ] **F3. One shared contract test for every TTS vendor** (inside the ElevenLabs feature).
  - Run `tests/ai/speech/test_speech_contracts.py` against every implementation (Fake, Deepgram, ElevenLabs), so a new vendor proves it behaves the same on errors, timeouts and content types.
- [ ] **F4. Agents layout** (decide when the first agent is specced; YAGNI until then).
  - Engine in `app/ai/agents/`: the loop, the tool registry, a step and time budget, and tracing for each step.
  - Definitions in the feature: `app/modules/<feature>/ai/agents/`.
  - Personas such as "Jiji" are data (prompt route, parameters, voice in the prompt registry), not code.
  - Move `Deadline` from `interviews/ai/turn/interviews_turn_limits.py` to `app/ai/resilience/` when the agent needs a turn budget.
  - Decide whether LangGraph is needed. It is a new dependency, so say why first.
- [ ] **F5. Split `interviews_context.py`** (580 lines) into one file per strategy in `interviews/ai/context/`. A real refactor, kept apart from this pure move.
- [ ] **F6. Port the old `FakeProvider` tests** (`tests/fakes/fakes_provider.py`, `fakes_provider_chat.py`) to `FakeChatModel`, so there is one LLM test double instead of two.

## Review
Level: low (2026-11-29). Scope: working tree against `main` (a pure move and rename; most changed files appear as untracked in `git status`).

### Findings
| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | should-fix | traceability (outside the repo) | Published artifacts, not repo files | Published guides gave commands that now fail with "No module named". Fixed on 2026-11-29: "Langfuse Eval Flows" (3 commands, now version 7), "Cuewise Evaluation Guide" (10 commands, version 3), "Cuewise Backend Field Guide" (folder tree, AI factories, lifespan, DI tree, AI-layer table, test seams and glossary now follow `app/ai/` and the LangChain provider chain, version 2) and "LangChain Field Guide" (file map and about 20 path mentions, new version). Left on purpose: "Cuewise Upgrade Path" (4 lines), which mirrors `docs/ai-engineering-upgrade-path.md`, whose history prose was left on purpose. Not re-derived: parts of the Backend Field Guide outside the sections above (its line numbers may have drifted; the footer says so). | fixed |
| R2 | nit | project rules (DRY) | `tests/ai/conftest.py` (new), `tests/ai/speech/test_speech_factory.py`, `tests/ai/embeddings/test_embeddings_factory.py` | Corrected on review: two identical copies of `settings_with` and `LLM_DEFAULTS` (the third, in `tests/ai/llm/test_chat_factory.py`, is a different fixture). Moved into `tests/ai/conftest.py`. Gate after the fix: `tests/ai` 467 passed; full suite 2685 passed, 10 skipped; ruff 47. | fixed |
| R3 | nit | code-review (own check), pre-existing | `app/ai/llm/llm_errors.py:11` | `langchain_google_genai` is imported at module top level, so importing `app.main` loads the SDK even when Gemini is not configured (checked: `'langchain_google_genai' in sys.modules` is True). The same import is at line 11 of `core/ai/chat_errors.py` on `main`, so this change did not introduce it. Spec EC3 describes the lazy import in `_google_chat_model` as if it were the only one; that sentence is not accurate. | won't fix |
| R4 | nit | own check | `graphify-out/cache/ast/` | `graphify update .` left 244 untracked cache files, and `graphify-out/cache/last_query_stamp` is modified. `graphify-out/cache/ast` is not git-ignored. Whether to commit them is your call; the last graph commit (`9ec73ee`) did commit `graphify-out`. | open |

### Check results
| Check | Result |
|-------|--------|
| Lint: `uv run --with ruff ruff check .` | 47 errors, equal to the baseline (UP007 27, I001 10, UP035 9, F401 1) |
| Full test suite | not run: low level. task.md Step 12 records 2685 passed, 10 skipped on the final code; only docs changed after it |
| Layer rules (`tests/test_layers.py`) | passed in that full run (80 cases incl. the 7 new) |
| `code-review` (low) | ran; no runtime-correctness finding in the modified hunks. **Coverage gap:** it said it did not read the moved files (they are untracked, so the diff does not show them). Their content is covered by the passing suite and the import checks, not by a line-by-line review |
| `security-review` | not run: the diff does not touch auth, permissions, user data or secrets |
| `llm-security` | not run: no prompt file or LLM call logic changed; files moved and imports changed only |
| `simplify` | not run: low level |
| Type checker, dependency audit, migration round-trip | not run: low level (no migration or dependency change in this diff) |
| Feature-prefix check (`interviews/ai/*/`, `interviews/tooling/*/`) | passed: every file starts with `interviews_` |
| Empty folders / non-empty `__init__.py` in moved folders | none |
| Runtime code importing `app.ai.evals` | none (tooling only) |

### Project rules
Layer direction, LangChain confinement, file naming, empty `__init__.py`, no new dependency, no secret or model name added, git rules (nothing staged or committed): all hold. One rule applies that was not followed on purpose: `CLAUDE.md` asks for an eval comparison after a change to `app/ai/`. The spec decided to skip it (pure move); `learnings.md` records the reason.

### Traceability
Every AC1-AC16 and EC1-EC16 has evidence in task.md (steps 2-12) or a passing test: AC7, AC15 and EC7-EC9, EC15 by `tests/test_layers.py`; EC4, EC5, EC6, EC10, EC16 by the existing Deepgram, builder, route and report tests; AC1-AC6, AC8, AC10-AC14, AC16 and EC1-EC3, EC12-EC14 by the recorded searches, listings, `--help` runs and the OpenAPI comparison. Gaps: none. Two notes: AC9 ("no assertion edited") held for moved tests; in `tests/test_layers.py` the existing synthetic inputs were changed on purpose (plan Step 3), and the unused `GOOGLE` dict was not carried into the split test files. EC3 holds as the code was (see R3).

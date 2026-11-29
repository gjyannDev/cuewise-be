# Implementation: U4 Prompt Registry

## Status
Ready for PR (Steps 1-15 done; final gates 2026-11-28: 2674 passed, 10 skipped; ruff clean on `app` and `tests`; `graphify update .` run; nothing staged). Next: `/review-feature low`.
Health Check: all present
Checkpoint interval: every 3 steps (the next one falls on the last step, so the finalize report replaces it)

## Completed Steps
- [x] 1. Registry data + lookup + validator
- [x] 2. Text -> template
- [x] 3. Settings
- [x] 4. Tracer prompt fetch + trace link
- [x] 5. Prompt store
- [x] 6. Context carries the template
- [x] 7. Interviewer strategies + write/stream
- [x] 8. Decide, summary, feedback
- [x] 9. Profile extract
- [x] 10. Startup check + contract
- [x] 11. Evals tooling
- [x] 12. Sync script
- [x] 13. Opt-in drift test
- [x] 14. Cleanup + guards
- [ ] 15. User-run checks

## Current Step
### 15. User-run checks (waiting on the user)
- Skills consulted this step: none (Claude gives the commands and never runs them)

## Changes Made
- Step 13: `tests/live/test_prompt_drift_live.py` runs `prompt_sync.check` against real Langfuse; skipped unless `LLM_LIVE_TEST=1` and both Langfuse keys are set. Suggested commit: `test(prompts): add the opt-in Langfuse drift test`
- Step 14: deleted `interviews_prompt_registry.py`, `fixed_prompt`, the old `load_prompt`, `render_template`, the `render_*_prompt` wrappers, `build_interviewer_messages`, `PROMPTS_DIR` and every `*_PROMPT_VERSION` alias; `Data` moved to `interviews_constants.py`; `StrategyOutput.prompt` / `BuiltContext.prompt` are required; ~24 test files read versions from the registry (`tests/prompt_render.py` renders a system text through the real template); the old catalog test was replaced by the registry tests of Step 1; `learnings.md` written. Suggested commit: `refactor(prompts): remove the old registry, aliases and string renderers`
- Step 10: `check_prompts(registry=None)` in `interviews_prompt_utils.py` runs `registry.validate()` and, per route, checks the names the call code supplies (`*_values`) equal the routed version's declared variables; `app/main.py` lifespan builds the `PromptStore` (`build_prompt_store`), starts its background refresh, builds the app's context manager on it (`app.state.prompt_store`, `app.state.context_manager`) and stops the refresh on shutdown; `get_context_manager(request)` returns the app's, else the repo-only default. Suggested commit: `feat(prompts): check the prompt contract at startup and serve prompts through the store`
- Step 11: the four eval tooling files send `built.prompt` + `built.inputs` and read versions from `prompt_registry()`; `--prompt` accepts any registry version (archived included) and pins its repo file. Suggested commit: `refactor(evals): read prompt versions from the registry and send the built template`
- Step 12: `app/core/ai/prompt_sync.py` (`--seed`, `--promote <version>`, `--check`; default pushes missing servable versions as `staging`); `Tracer.sdk_client` property; `Tracer.get_prompt` passes whole seconds to the SDK and the store passes `cache_ttl_seconds=0`. Suggested commit: `feat(ai): add the prompt sync script for Langfuse`
- Step 7: interviewer strategies (`FullHistory`, `WindowLedger`, `WithInterviewData`) resolve their route through a `PromptStore` per build (`version=None`) or pin a repo version (`version=...`); `build_context_manager(prompts, store=)`; `interviewer_values` / `interviewer_v2_values` / `interviewer_input_messages` in `interviews_utils.py` (the old `render_*` and `build_interviewer_messages` stay as wrappers); `write` and `stream_draft` send `built.prompt` + `built.inputs` with `prompt_link`; trace labels gain `prompt_source`. `PromptStore.pinned()` and cached `repo_prompt_store()` added; `prompt_template` is cached. Suggested commit: `feat(interviews): build interviewer prompts from templates through the prompt store`
- Step 8: `FollowUpDecision`, `JobDescriptionSummary`, `FeedbackScore`, `FeedbackWrite` do the same; `decision_values`, `summary_values`, `feedback_score_values`, `feedback_write_values`; decide, summary and feedback calls pass the template, inputs, link and `prompt_source`. Suggested commit: `feat(interviews): build decide, summary and feedback prompts from templates`
- Step 9: `extract_profile(..., store=)` resolves `profile/profile_extract`, `Extraction.prompt_version` carries the resolved version, `ProfileService` stores it and takes the app's store (`get_prompt_store` dependency); `PROFILE_PROMPT_VERSION` removed from `profile_constants.py` (evals and three test files read the route from the registry). Suggested commit: `feat(profile): send the extraction prompt through the prompt store`
- Step 4: `Tracer.get_prompt` (fail-open, text prompt by name+label) and `start_generation(prompt_link=)`; `ChatTrace`, `complete_chat`, `complete_structured` and `stream_chat` take `prompt_link`. Suggested commit: `feat(ai): fetch Langfuse prompts and link generations to them`
- Step 5: `app/core/ai/prompt_store.py` (`PromptStore.resolve` memory-only, `refresh`, daemon-thread `start`/`stop`, route-scoped hash match, archived versions never served, experiment route never fetched); `get_prompt_store` in `dependencies.py`. Suggested commit: `feat(ai): add the prompt store with background Langfuse refresh`
- Step 6: `StrategyOutput`/`BuiltContext` gain `prompt`, `inputs`, `source`, `link` (defaults keep unmigrated strategies working); `prompts.py` gains `langchain_message` and `render_messages`; `fixed_prompt` reuses `langchain_message`; `chat_tracing._chat_messages` became public `chat_messages`. Suggested commit: `feat(ai): let a built context carry its prompt template`
- Step 2: `app/core/ai/prompts.py` gained `prompt_template(text)` (exact `{{name}}` -> f-string conversion, `messages` placeholder). Suggested commit: `feat(ai): build LangChain prompt templates from prompt text`
- Step 3: `prompt_source`, `prompt_cache_ttl_seconds`, `prompt_fetch_timeout_seconds` in `Settings` and `.env.example`. Suggested commit: `feat(config): add prompt source and cache settings`
- Step 1: 18 prompt files moved to `app/prompts/` (plain move); `prompt_registry.json` generated (18 versions, 8 routes, `experiment_routes: [interviews/full_history]`); `app/core/ai/prompt_registry.py` (Status, load_registry, validate, route lookup); old `PROMPTS_DIR` in interviews constants and profile extract now point at `app/prompts/`; old catalog test renamed to `test_interviews_prompt_catalog.py` (basename clash) and filtered to non-profile files.
- Suggested commit (Step 1): `feat(prompts): move prompts to app/prompts with a JSON registry and validator`

## Test Results
- Step 1: `uv run pytest` 2599 passed, 9 skipped; `ruff check app tests` clean.
- Step 2: 2613 passed, 9 skipped; ruff clean (after fixing import order and a loop-variable lint in my own test).
- Step 3: 2624 passed, 9 skipped; ruff clean.
- Step 4: 2635 passed, 9 skipped; ruff clean.
- Step 5: 2654 passed, 9 skipped; ruff clean.
- Step 6: 2658 passed, 9 skipped; ruff clean (`ruff --fix` removed unused imports in `chat.py` and sorted imports in `test_context.py`).
- Step 7: 2669 passed, 9 skipped; ruff clean.
- Step 8: 2670+ passed; ruff clean (see Step 9 line for the full run).
- Step 9: 2673 passed, 9 skipped; ruff clean.
- Step 10: 2680 passed, 9 skipped; ruff clean (one transient ruff error, a stray `3` line in `prompt_registry.py` that I did not write, was gone by the next run).
- Step 11: 2680 passed, 9 skipped; ruff clean.
- Step 12: 2694 passed, 9 skipped; ruff clean.
- Step 13: skips offline (1 skipped); ruff clean.
- Step 14: 2674 passed, 10 skipped; ruff clean (fewer tests than Step 12: the old loader, renderer and catalog tests went with the code they tested; the drift test adds the 10th skip). `graphify update .` run.

## Tests Pending
- None. Done in Step 15 (2026-11-28): seed (`--seed` pushed and promoted all 12 routes as Langfuse v1), AC12, AC11 and AC13 (below).
- Not run, by choice: the profile eval and the retrieval eval (neither changed behavior; see the comparison file).

## Step 15 results
- **AC11 pass.** `LLM_LIVE_TEST=1 uv run pytest tests/live/test_prompt_drift_live.py -q -s`: 1 passed in 5.58 s, so every routed version in Langfuse matches its repo file (12 `backoff` DeprecationWarnings from the Langfuse SDK's dependency, not ours).
- **AC12 pass.** One interview with `PROMPT_SOURCE=production` (read back from Langfuse with the project keys, metadata only, environment `development`, 20:04-20:06):

| Generation | Langfuse prompt link | Registry version (metadata) | `prompt_source` |
|---|---|---|---|
| `interviewer_turn` | `interviews/interviewer_turn/notes` v1 | `interviewer_v7_json` | `langfuse` |
| `follow_up_decision` | `interviews/follow_up_decision` v1 | `follow_up_decision_v1` | `langfuse` |
| `interviewer_stream` | `interviews/interviewer_stream/notes` v1 | `interviewer_v7` | `langfuse` |

The interview had reference notes, so the `notes` variant routes were used, which also shows the variant routing works end to end.

- **AC13 pass.** The user ran the six evals on 2026-11-28 (`gemini-3.5-flash-lite`, `--repeat 2`, note "U4 prompt registry"); I read the runs from Langfuse. Every score is inside its baseline's noise margin: write 1.00 / 1.00, stream 1.00 / 1.00, decide 0.933 / 0.933, feedback 0.90 / 0.90 (baseline 0.90 / 1.00, margin 0.10), summary 0.83 / 1.00 (baseline 0.67 / 0.83), generation A 0.800 / 0.775, C 0.575 / 0.700, D 0.592 / 0.575. Five generation items errored; the traces show all five were `LLMRateLimitError` 429 (provider limit). Run names, scores, margins and verdicts: `docs/evals/u4-prompt-registry-vs-baseline.md`. No `baselines.md` row changes.

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 1 | consistent registry has no problems, typed entries | spec | AC1 | pass |
| T2 | 1 | declared vs file variables disagree | spec | EC6 | pass |
| T3 | 1 | edited file fails sha256 | spec | EC7 | pass |
| T4 | 1 | missing and unlisted file | spec | AC5 | pass |
| T5 | 1 | route to archived or unknown version | spec | EC9 | pass |
| T6 | 1 | experiment only on experiment route; route-field mismatch; unknown route field; differing variables per route | spec | AC5 | pass |
| T7 | 1 | route lookup by path/variant, langfuse name | inferred | plan Step 1 | pass |
| T8 | 1 | CRLF file hashes and reads like LF | code-derived | plan Step 1 | pass |
| T9 | 1 | real registry is consistent, 18 files | spec | AC1, AC5 | pass |
| T10 | 2 | template inputs = placeholders + messages; partials leave only messages | spec | AC3 | pass |
| T11 | 2 | literal JSON braces kept | code-derived | plan Step 2 | pass |
| T12 | 2 | values with `{{x}}`, `{x}`, `&<'"` sent literally | spec | EC8, AC9 | pass |
| T13 | 2 | missing variable raises KeyError naming it before any model call | spec | EC5 | pass |
| T14 | 2 | history order via placeholder; empty history adds nothing | spec | EC14 | pass |
| T15 | 2 | all 18 registry files render identically to the old renderer | spec | AC6 | pass |
| T17 | 4 | generation gets `prompt=` link; none for repo | spec | AC8, EC10 | pass |
| T18 | 4 | `get_prompt` asks text prompt by name+label; failure/missing label/off -> None, no text logged | spec | AC7, EC3, EC16 | pass |
| T19 | 4 | link reaches generation through complete_chat, complete_structured, stream_chat | spec | AC8 | pass |
| T20 | 5 | repo mode no fetch; match -> link; staging label; variant folder name; unrouted live version served | spec | AC8, AC16, EC15 | pass |
| T21 | 5 | unknown text / other route's text / archived text keep last good else repo, warning by name only | spec | EC4 | pass |
| T22 | 5 | failed refresh keeps last good; nothing cached -> repo; missing label warns with route+label | spec | EC1, EC2, EC16 | pass |
| T23 | 5 | tracing off: no fetch, no warning; experiment route never fetched; resolve never calls client | spec | EC3, AC7 | pass |
| T24 | 5 | one warning per route per refresh; no prompt text in logs; start returns while Langfuse hangs | spec | AC14, EC1 | pass |
| T25 | 6 | defaults for unmigrated strategies; template/inputs/source/link pass through; messages = template render; trimming unchanged | spec | AC3, AC6 | pass |
| T26 | 7 | existing fingerprint, context and write tests pass with no assertion edited (payloads byte-identical) | spec | AC6 | pass |
| T27 | 7 | store-served text is the system message and carries link/source; default store = repo, no link; pinned version never asks the store; each task/variant asks its own route; labels carry `prompt_source`; a write links its generation | spec | AC2, AC3, AC8, EC10, EC13 | pass |
| T28 | 7 | a brace/`{{role}}` inside an answer stays literal in the sent message | spec | EC8, AC9 | pass |
| T29 | 8 | decide, summary, feedback score/write each ask their own route and carry the link | spec | AC2, AC8 | pass |
| T30 | 9 | profile prompt is the routed registry version; store-served text reaches the model and links the generation; repo-served has no link; `Extraction.prompt_version` | spec | AC2, AC8, EC10 | pass |
| T31 | 10 | shipped prompts pass; edited routed file, missing file, archived route, declared-but-unsupplied and supplied-but-undeclared variables are each named; all problems in one error | spec | AC3, AC4, AC5, EC5-EC7, EC9 | pass |
| T32 | 10 | lifespan builds the store and the app's context manager; repo mode never asks Langfuse; a served label is picked up in the background and the refresh thread stops on shutdown | spec | AC7, AC16, EC1, EC15 | pass |
| T33 | 11 | existing tooling tests pass (`--prompt` with archived versions pins the repo file) | spec | EC13 | pass |
| T34 | 12 | default push is staging only and idempotent; text and hash in config; promote moves production and refuses never-pushed, archived, experiment, unknown; seed promotes routed versions; check is read-only, exits 1 on drift or missing, names no text; tracing off and conflicting flags refused | spec | AC10, EC11, EC12 | pass |
| T35 | 13 | drift test skips without `LLM_LIVE_TEST=1` and Langfuse keys | spec | AC11 | pass (skipped offline; fails on drift when run) |
| T36 | 14 | no `*_PROMPT_VERSION`, `fixed_prompt`, `render_*`, `load_prompt`, `PROMPTS_DIR` (app consts) or old registry left; layers test passes; context requires a template | spec | AC1, AC2, AC14 | pass |
| T16 | 3 | defaults repo/60/2; three sources accepted; invalid refused; timings > 0; listed in .env.example | spec | AC16, EC17 | pass |

## Open Questions
- none

## Baseline Failures
- flaky `tests/modules/profile/utils/test_profile_read_resume.py`; pre-existing pyright errors; 47 ruff errors in `alembic/` (outside gate)

## Known Issues
- none

## Deviations from Plan
- Step 1: registry JSON gained a top-level `experiment_routes` list (needed so `validate()` allows the experiment `full_history` route; the plan said "except the experiment full_history" without naming where that is stored). No spec change.
- Step 5: archived versions are never served from Langfuse (match is live/experiment of the same route); the experiment route is never fetched. Both follow the spec's "live or experiment" intent; no spec text changed.
- Step 7/8: generation metadata gains `prompt_source` (spec: "adds where the text came from"). `tests/modules/interviews/ai/test_summary.py` asserted the exact metadata dict, so it now includes `"prompt_source": "repo"`. This is the only assertion edited in Steps 7-9.
- Step 8: `tests/modules/interviews/routes/test_turn_budget.py::test_usage_of_both_calls_...` asserted `budget_left_ms=30000` on the real clock (needs <0.5 ms elapsed), which flaked with the template render. It now requests the existing `clock` fixture (fake clock); the assertion is unchanged and exact.
- Step 12: the plan said the SDK cache TTL equals the refresh interval. The SDK's `cache_ttl_seconds=0` bypasses its cache (checked in the 5.1.0 source) and the store already keeps the last good text, so the store passes 0: a moved label shows within one refresh instead of up to two. Also, `get_prompt` takes whole seconds, so `Tracer.get_prompt` rounds up. No spec change.
- Step 12: `--promote` accepts only a live version (the plan did not say; an archived or experiment version must never become `production`). `--seed` also labels each routed live version `staging`, so `PROMPT_SOURCE=staging` serves the same text right after a seed.
- Step 13: the drift test needs `LLM_LIVE_TEST=1` as well as the Langfuse keys (the spec said keys only). A developer's `.env` has the keys, so keys-only would hit the network on every default `uv run pytest`, against "the default stays offline".
- Step 14: `build_interviewer_messages` was removed too (only tests still used it; `interviewer_input_messages` is its non-system half). The tests that used the old helpers changed call shape and check the same text, as AC6 allows; their three renderer unit tests (one pass, JSON braces, missing value) moved to `tests/core/ai/test_prompts.py` against `prompt_template`. A test helper `tests/prompt_render.py` renders a system text through the real template.
- Step 14, process slip: a `git rm --cached` in one shell command staged the deletion of `interviews_prompt_registry.py`. I unstaged that one file (`git restore --staged`), the working tree was untouched, and `git diff --cached` is empty. Nothing else was ever staged.

## Debug Log
- none

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| 1 | tdd / test | red -> green at the `load_registry` / `validate` / `route` seam |

## Review
Health Check: all present (level: low, 2026-11-29). Scope: U4's uncommitted work against `HEAD` (47 `app` files, 34 new files, tests and docs), not the whole branch against `main`, which also holds the earlier slices (657 files).

Coverage note: the `code-review` skill ran at level `low` but read only the first ~260 lines of a diff against `main` (`chat.py`, `chat_chain.py`, U3 code) and found nothing; it did not look at U4. So I reviewed U4's code by hand: `prompt_registry.py`, `prompt_store.py`, `prompt_sync.py`, `prompts.py`, `interviews_context.py` (`WindowLedger`, `_resolve`, `_templated`), `main.py`, `tracing.py` (`get_prompt`, `start_generation`), the `chat` / `chat_stream` / `chat_tracing` / `context` diffs and `profile_extract.py` / `profile_service.py`. **Not read line by line:** the four tooling eval files, the other context strategies (`WithInterviewData` and the decide, summary and feedback strategies), the 24 test files migrated by script (the full suite passes on them), and `prompt_registry.json` itself (checked by `validate()` and the guard tests).

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | should-fix | code-review (manual) | `app/core/ai/prompt_sync.py:185-200` | `main()` catches only `SyncError`. A Langfuse outage, a bad key or a network error raises out of the SDK and the script exits with Python's default code 1. `--check` also uses exit 1 to mean "drift", so a script or CI step that trusts "1 = drift" would read an outage as drift. It also prints a traceback instead of a one-line message. Fix: catch the SDK errors, print one line naming the action and the error type (no text), exit 2. | fixed (2026-11-29: `main()` now catches any other exception, prints `Langfuse request failed (<ErrorType>)`, exits 2; new test `test_a_langfuse_failure_exits_2_naming_only_the_error_type`, 4 cases, checks no host or key in the output) |
| R2 | nit | code-review (manual) | `app/main.py:37`, `:53` | The refresh thread is started before `build_chat_model` and the other builders, but `try/finally` begins after them, so a failure while building them leaves the thread running (it is a daemon, so the process still exits). Also `prompt_store.stop()` joins for up to `timeout + 1` s inside the async `finally`, which blocks the event loop for that long at shutdown only. Fix: start the store just before `try`, and call `stop()` through `asyncio.to_thread`. | fixed (2026-11-29: `main.py` starts the store right before `try` and stops it with `await asyncio.to_thread(prompt_store.stop)`) |
| R3 | nit | simplify (manual) | `app/core/ai/prompts.py:19-21` | Three blank lines before `langchain_message` (left from removed code). `ruff check` passes; `ruff format` would collapse them. | fixed (2026-11-29: now two blank lines) |

No blocker. Checked and found sound: Langfuse text is accepted only on a sha256 match with a non-archived version of the same route, **and what the model then receives is the repo file's text, not Langfuse's** (`prompt_store.py:92`, `ResolvedPrompt(match.name, self._registry.text(match.name), ...)`), so an edited Langfuse prompt cannot reach the model at all; user values are inserted literally; no log line or sync output carries prompt text; the sync's output and the store's warnings name routes, labels and versions only.

Project-rules checklist (CLAUDE.md): layers and LangChain/vendor confinement hold (`tests/test_layers.py` passes); prompts are versioned files; new settings are in `Settings` and `.env.example`; LLM output validation unchanged; no personal data in logs or in the profile trace (still `redact`); evals run and compared (`docs/evals/u4-prompt-registry-vs-baseline.md`); no commit or stage. No violation.

llm-security (prompt files and LLM call code changed, so run at `low`; applied by hand): LLM01 injection (literal values, hash-gated remote text, tested by `test_values_are_inserted_literally_never_rendered_or_escaped` and `test_user_text_in_an_answer_is_never_read_as_a_template`); LLM02 disclosure (no text in logs, résumé generations stay redacted, the prompt link carries only name and version); LLM07 prompt leakage (the prompts hold no secrets; they now also sit in Langfuse, which already stores traces); LLM10 consumption (12 background fetches per 60 s with a 2 s timeout each). No finding.
`security-review`: not run as a separate pass (`low`: the diff changes no auth, permission or secret handling; the Langfuse keys are read through the existing tracer and never printed). Checked by hand in the sync script and the store.

Traceability: AC1-AC12, AC14 and AC16 map to passing tests T1-T36 or recorded live checks (AC11 drift test, AC12 trace link, both 2026-11-28); AC13 to the eval comparison; AC15 to the final gate (2674 passed, 10 skipped; ruff clean on `app` and `tests`). EC1-EC17 map to T-cases (EC1-EC3, EC16 to T22-T24; EC4 to T21; EC5 to T13; EC6, EC7, EC9 to T2, T3, T5, T31; EC8 to T12, T28; EC10 to T17, T27, T30; EC11, EC12 to T34; EC13 to T27, T33; EC14 to T14; EC15 to T20, T32; EC17 to T16). No gap. The spec's own `[ ]` checkboxes are still unticked; the proof lives here.

Check results:
| Check | Result |
|-------|--------|
| Gate after fixes (2026-11-29) | `uv run pytest`: 2678 passed, 10 skipped (4 new cases for R1); `ruff check app tests`: pass; nothing staged |
| Gate: `uv run pytest` (before fixes) | not re-run at review start: `low` level and the full suite was recorded green (2674 passed, 10 skipped); it was run in full after the fixes instead |
| Gate: `uv run --with ruff ruff check app tests` | pass (run during this review, 2026-11-29; the review made no edits) |
| Type checker (pyright, run on request 2026-11-29) | 123 errors before, 98 after. All 25 on lines or files U4 added or changed are fixed (e.g. `SimpleNamespace` passed as `context` in `test_write.py` and `test_decide.py` now carries `# pyright: ignore[reportArgumentType]`; `FakeStore` is a `PromptStore` subclass; `_write` and `source` got their real types; `prompt_sync` guards `__doc__`). The other 98 are on lines U4 did not change (`test_evals.py`, `test_feedback_evals.py`, `profile_schema.py`, `test_job_url_utils.py` and similar): the baseline's "pre-existing pyright errors", left alone. Pytest 2678 passed, 10 skipped; ruff clean |
| Static security scan, dependency audit | not run: low level |
| Migration round-trip | not applicable: no migration in this diff |
| `code-review` | ran at `low` but off-scope (see the coverage note); U4 reviewed by hand |
| `security-review` | not run: low level, and no auth/permission/secret change |
| `llm-security` | applied by hand (above) |
| `simplify` | not run: low level (R3 came from reading) |

## Links
- Spec: docs/features/u4-prompt-registry/spec.md
- Plan: docs/features/u4-prompt-registry/plan.md

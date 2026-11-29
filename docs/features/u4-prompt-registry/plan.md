# Implementation Plan: U4 Prompt Registry

## Overview
Move every prompt into `app/prompts/`, described by one `prompt_registry.json`. Build each LLM call from a real LangChain prompt template: the system text from the routed version, the history through `MessagesPlaceholder`, and per-interview values as partial variables. Serve the text from Langfuse Prompt Management (`PROMPT_SOURCE`), with the repo as fallback, and link each Langfuse-served generation to its prompt. The bytes the model receives stay the same.

## Architecture & Design
`app/core/ai/` gains four parts:
- **registry lookup:** reads and validates the JSON;
- **text → template conversion:** exact and deterministic;
- **prompt store:** resolves a route to `ResolvedPrompt` (registry version, text, source `repo`/`langfuse`, opaque Langfuse link).
  - `resolve()` never does network I/O. It reads an in-memory last-good per route, else the route's repo version.
  - A background thread refreshes every route from Langfuse each TTL, so the async stream path (`stream_write` calls `context.build` on the event loop) never blocks;
- **sync script:** push, promote, check.

The Langfuse client stays inside `Tracer`. It gains a fail-open `get_prompt`, and `start_generation` accepts the prompt link. Strategies keep building the non-system messages. Each strategy turns its resolved prompt into a template and returns it in `BuiltContext` with its inputs and link. Each feature `ai/` call passes them to `complete_chat` / `complete_structured` / the stream helper instead of `fixed_prompt`.

## Approaches Considered

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. Own exact `{{name}}` → f-string conversion (escape every brace, then turn escaped placeholders back into `{name}`), `ChatPromptTemplate` f-string format | Deterministic; values are inserted literally (str.format never re-scans values); no HTML escaping. Probe: byte-identical to today's `render_template` on all 18 files | **Yes**: the payload doesn't change (spec AC6) and there are no heuristics |
| B. LangChain `template_format="mustache"` | Reads `{{name}}` natively, but **HTML-escapes values**. The probe showed `&` → `&amp;` and `<` → `&lt;`, which would change every payload with such characters | No: breaks AC6 and EC8 |
| C. Langfuse `get_langchain_prompt()` conversion | Also byte-identical today, but it guesses JSON braces by looking at the next character, and it's a private helper for repo text | No: a heuristic; we need the same conversion for repo and Langfuse text |

Prompt storage in Langfuse:
- **Chosen:** a *text* prompt, the system message only. The non-system messages are built from user data at call time and can't live in Langfuse, and a text prompt hashes exactly like the file.
- **Rejected:** a chat prompt with placeholders, which would split one file across messages and hash differently.

## Spec Requirements -> Implementation
- Registry file, central folder, entries, routes → Step 1
- Typed lookup replaces the Python registry and the aliases → Steps 1, 6, 7, 8, 11
- Real templates, `MessagesPlaceholder`, partials; contract check → Steps 2, 6, 7, 8, 9
- Guards (hash, files, variables, routes) and startup refusal → Steps 1, 10
- `PROMPT_SOURCE` and cache settings → Step 3
- Langfuse serving, hash-gated, last good else route, warnings → Steps 4, 5
- Trace link and `prompt_source` metadata → Step 4
- Sync script and opt-in drift test → Steps 12, 13
- Evals read repo, `--prompt` any version → Step 11
- Unchanged payloads, privacy, layers → Steps 6–11 (existing tests), 14
- Real trace link and eval comparison (user-run) → Step 15

## Implementation Steps
Checkpoint interval: every 3 steps.

All Verify lines add the gate commands: `uv run pytest` and `uv run --with ruff ruff check app tests`.

1. **Registry data + lookup + validator.**
   - Files:
     - move the 17 files from `app/modules/interviews/prompts/` and `app/modules/profile/prompts/profile_extract_v1.md` into `app/prompts/` with a plain file move (never `git mv`, which stages);
     - new `app/prompts/prompt_registry.json`, generated once by a scratchpad script;
     - new `app/core/ai/prompt_registry.py`;
     - new `tests/core/ai/test_prompt_registry.py`.
   - Keep the gates green: point the interviews `PROMPTS_DIR` (`interviews_constants.py`) and the profile `PROMPTS_DIR` (`profile_extract.py`) at `app/prompts/` in this step, so the old loaders keep working until Steps 7–9.
   - JSON content:
     - version entries: `file`, `sha256`, `date` (first commit date of the file), `note` (from today's `why`), `variables` (sorted placeholders), `status`, `route` (the route path it belongs to, archived versions included; e.g. v6 → `interviews/interviewer_stream`);
     - `routes` keyed by the Langfuse path, a string or a `{plain, notes, profile}` map: `interviews/interviewer_turn`, `interviews/interviewer_stream`, `interviews/full_history`, `interviews/follow_up_decision`, `interviews/job_description_summary`, `interviews/feedback_score`, `interviews/feedback_write`, `profile/profile_extract`.
   - Lookup: `Status` enum moves here.
     - `load_registry(folder)` returns a typed registry.
     - `entry(name)`, `route(path, variant=None)` and `langfuse_name(path, variant)`.
     - `text(name)` returns the file read as UTF-8 with LF line endings.
     - `validate()` returns every problem:
       - a missing file, or an unlisted `.md`;
       - a hash mismatch;
       - declared vs placeholder variables;
       - a route to a missing or non-live version (except the experiment `full_history`);
       - a routed version whose `route` field names another route;
       - versions of one route declaring different variables (a route's reply format and inputs are fixed in code, so every version Langfuse may serve for it must fit them).
   - Hash: sha256 of the LF-normalised UTF-8 text, so a CRLF checkout (`core.autocrlf=true` here) hashes the same as LF.
   - Verify: `uv run pytest tests/core/ai/test_prompt_registry.py`.
   - Test: first. Seam (user-confirmed): `load_registry(tmp folder)` / `validate()` / `route()`.
   - Slices: ok registry → EC6 extra/missing variable → EC7 hash → missing/unlisted file → EC9 route to archived/missing → route-field mismatch → differing variables within a route → `route` lookup by variant → CRLF file hashes like LF.
2. **Text → template.**
   - Files: `app/core/ai/prompts.py`, `tests/core/ai/test_prompts.py`.
   - `prompt_template(text)` returns a `ChatPromptTemplate`: the system message from the converted text plus `MessagesPlaceholder("messages")`. It uses Approach A's exact conversion.
   - The registry's `text()` becomes the way to read a prompt. The old `load_prompt(prompts_dir, version)` stays until Step 14, because callers still use it in Steps 7–9.
   - Verify: `uv run pytest tests/core/ai/test_prompts.py`.
   - Test: first. Seam (user-confirmed): `prompt_template(text)` → `.input_variables`, `.partial(...)`, `.invoke(...)`.
   - Slices: declared variables plus `messages` → JSON braces kept → EC8 (values with `{{x}}`, `{x}`, `&<'"` sent literally) → EC5 missing variable raises before any model call → EC14 empty `messages` adds nothing → the rendered text equals today's `render_template` output for every registry file.
3. **Settings.**
   - Files: `app/core/config.py`, `.env.example`, `tests/core/test_config.py`.
   - `prompt_source: Literal["repo","staging","production"] = "repo"`, `prompt_cache_ttl_seconds = 60` (the refresh interval) and `prompt_fetch_timeout_seconds = 2`, listed in `.env.example`.
   - Verify: `uv run pytest tests/core/test_config.py`.
   - Test: first. Seam: `Settings(...)`. Slices: default `repo` → EC17 invalid value refused → listed in `.env.example`.
4. **Tracer prompt fetch + trace link.**
   - Files:
     - `app/core/ai/tracing.py`: fail-open `get_prompt(name, label, cache_ttl, timeout)` returning the client prompt or None; `start_generation(..., prompt_link=None)` passes `prompt=` to `start_observation`.
     - `app/core/ai/chat_tracing.py`: `ChatTrace` carries the link.
     - `app/core/ai/chat.py` and `app/core/ai/chat_stream.py`: `complete_chat`, `complete_structured` and the stream helper take `prompt_link=None`.
     - Tests: `tests/core/ai/test_tracing.py`, `test_chat_tracing.py`, `test_chat.py`.
   - Verify: `uv run pytest tests/core/ai`.
   - Test: first. Seam (user-confirmed): the recording fake Langfuse client sees `start_observation(prompt=<link>)`.
   - Slices: link passed → no link for repo (EC10) → a `get_prompt` failure returns None and logs no text.
5. **Prompt store.**
   - Files: new `app/core/ai/prompt_store.py`, `app/core/ai/dependencies.py` (`get_prompt_store()`, built from settings and the tracer), new `tests/core/ai/test_prompt_store.py`.
   - `resolve(path, variant=None)` returns `ResolvedPrompt(version, text, source, link)`. It never does network I/O:
     - it reads the route's last good;
     - else the route's repo version (source `repo`, no link).
   - `refresh()` fetches each route's label once (`staging` / `production` mode only):
     - The text's hash matches a registry entry **of the same route** → it becomes that route's last good, source `langfuse`, with the link. This includes a version no longer routed: a promoted v8 while the repo route already says v9.
     - No same-route match → last good is unchanged, plus a warning (EC4).
     - The fetch fails or returns None → last good is unchanged, plus a warning (EC2, EC16).
   - `start()` runs `refresh()` in a daemon thread, at once and then every `prompt_cache_ttl_seconds`. Startup never waits (EC1).
     - It does nothing in `repo` mode (EC15) or with tracing off (EC3).
     - The SDK cache TTL is set to the same value.
   - Warnings fire at most once per route per refresh, and name only the route, label and Langfuse version.
   - Verify: `uv run pytest tests/core/ai/test_prompt_store.py`.
   - Test: first. Seam (user-confirmed): `PromptStore(registry, tracer-with-fake-client, source)`, with `.refresh()` then `.resolve(...)`. Tests call `refresh()` directly, with no thread.
   - Slices:
     1. EC15: repo mode makes no fetch.
     2. Same-route hash match → link.
     3. EC4: unknown text keeps the route's last good (else repo).
     4. A hash match from another route is rejected.
     5. EC2: a failed refresh keeps last good.
     6. A failed refresh with nothing cached gives repo.
     7. EC16: missing label.
     8. EC3: tracing off.
     9. `resolve` never calls the client.
     10. One warning per route per refresh.
     11. No prompt or user text in any log record.
6. **Context carries the template.**
   - Files: `app/core/ai/context.py`, `tests/core/ai/test_context.py`.
   - `StrategyOutput` / `BuiltContext` gain `prompt` (the partial template), `inputs` (`{"messages": [...]}`), `source` and `link`.
     - All four default to `None`, `{}`, `"repo"` and `None`, so strategies not yet migrated (Steps 7–9) still build and the gates stay green.
     - Step 14 makes `prompt` required once every strategy fills it.
   - `messages` stays: the rendered payload, used for the token estimate, the trace and the fingerprint tests. It is produced by invoking the template, so the estimate is of exactly what is sent.
   - Verify: `uv run pytest tests/core/ai/test_context.py`.
   - Test: first. Seam: `ContextManager.build(task, inputs)` with a stub strategy. Slices: `messages` equal the template render → the trimming loop is unchanged.
7. **Interviewer strategies + write/stream.**
   - Files:
     - `app/modules/interviews/ai/interviews_context.py`: `FullHistory`, `WindowLedger`, `WithInterviewData`, `build_context_manager(store=...)`, `write_trace_labels` adds `prompt_source`.
     - `app/modules/interviews/utils/interviews_utils.py`: add `interviewer_values(...)` / `interviewer_v2_values(...)` dicts. `render_interviewer_prompt` / `render_interviewer_v2_prompt`, `render_template` and `load_prompt` **stay** as thin wrappers until Step 14.
     - `app/modules/interviews/ai/interviews_write.py` and `interviews_write_stream.py`: pass `built.prompt`, `built.inputs` and `prompt_link`.
     - `app/modules/interviews/constants/interviews_constants.py` and `interviews_prompt_registry.py`: unchanged in this step.
       - `PROMPTS_DIR`, the `*_PROMPT_VERSION` aliases and `Data` stay until Step 14, because about 30 test files import them.
       - Moving `Data` now would create a circular import: `interviews_constants.py` imports the registry at line 5.
   - Strategies resolve `interviews/interviewer_turn|interviewer_stream|full_history` by `Data` per build, not at `__init__`. The call is non-blocking (Step 5).
   - The `version` argument defaults to `None`, meaning "resolve through the store". An explicit value pins that repo version, for evals and tests.
   - `build_context_manager` stops passing routed versions (today `INTERVIEWER_JSON[Data.plain]`, ...); otherwise everything stays pinned and the store is never asked.
   - The old `render_*` and `load_prompt` stay as thin wrappers (values + template render) until Step 14, so the 11 tests calling them keep their assertions.
   - Verify: `uv run pytest tests/modules/interviews/ai tests/modules/interviews/routes`. Existing assertions stay unedited; only imports and names change.
   - Test: after. It is a refactor; the existing fingerprint, context, write and stream tests prove byte-identical payloads (AC6).
8. **Decide, summary, feedback.**
   - Files:
     - `interviews_context.py`: `FollowUpDecision`, `JobDescriptionSummary`, `FeedbackScore`, `FeedbackWrite`.
     - `interviews_utils.py`: add the matching `*_values` dicts; the `render_*` functions stay as wrappers until Step 14.
     - `interviews_decide.py`, `interviews_summary.py`, `interviews_feedback_turn.py`: pass the template, inputs and link.
   - Verify: `uv run pytest tests/modules/interviews`.
   - Test: after. Same reason as Step 7.
9. **Profile extract.**
   - Files:
     - `app/modules/profile/ai/profile_extract.py`: resolve `profile/profile_extract`, template with `messages`, pass the link. The trace label `prompt_version` (today `PROFILE_PROMPT_VERSION`, line ~93) and the returned result carry the **resolved** version.
     - `app/modules/profile/services/profile_service.py`: stores the version the `ai/` result returns, instead of importing `PROFILE_PROMPT_VERSION` (line ~149).
     - `app/modules/profile/constants/profile_constants.py`: drop `PROFILE_PROMPT_VERSION`; drop the `PROMPTS_DIR` in `profile_extract.py`.
   - Verify: `uv run pytest tests/modules/profile`.
   - Test: after. Existing profile tests are the regression check.
10. **Startup check + contract.**
    - Files: `app/modules/interviews/utils/interviews_prompt_utils.py`, `app/main.py`, `tests/modules/interviews/utils/test_prompt_check.py` (new or adapted).
    - `check_prompts()` runs the registry `validate()`. For each route it then checks that the supplied variable names equal the routed version's declared `variables`: the matching `*_values` keys plus `messages`, and the profile prompt's.
    - The lifespan builds the store and calls `start()` (Step 5's background refresh), so startup never waits.
    - Verify: `uv run pytest tests/modules/interviews/utils`.
    - Test: first. Seam: `check_prompts(registry)`. Slices: ok → EC7 refuses on hash → EC9 refuses on a bad route → AC3/AC4 refuses when the supplied names ≠ declared.
11. **Evals tooling.**
    - Files: `app/modules/interviews/tooling/interviews_evals.py`, `interviews_rag_evals.py`, `interviews_feedback_evals.py`, `interviews_summary_evals.py`.
    - Versions come from the lookup. The context uses a repo-mode store, so evals always read repo files. `--prompt` accepts any registry entry, archived included. `fixed_prompt` is replaced by `built.prompt`.
    - Verify: `uv run pytest tests/modules/interviews/tooling`.
    - Test: skip. Wiring only; the existing tooling tests (`test_evals.py`, `test_generation_arms.py`, ...) must pass. EC13 is covered by an existing `--prompt` archived-version test, or by one added there.
12. **Sync script.**
    - Files: new `app/core/ai/prompt_sync.py` (`python -m app.core.ai.prompt_sync [--seed] [--promote <version>] [--check]`), new `tests/core/ai/test_prompt_sync.py`.
    - Default run:
      - for each routed version that Langfuse lacks, find it by the Langfuse `config.registry_version`;
      - create it under the route's Langfuse name as a text prompt, with config `{registry_version, sha256}`;
      - label it `staging` if its status is experiment or it is new.
    - `--promote` moves `production` to that version.
    - `--seed` pushes and promotes today's live versions.
    - `--check` compares text hashes, prints route and version per drift, exits 1, and writes nothing.
    - It uses the Tracer's client through a small public method and refuses to run with tracing off.
    - Verify: `uv run pytest tests/core/ai/test_prompt_sync.py`.
    - Test: first. Seam (user-confirmed): sync functions with a fake client. Slices: push as staging → EC11 no promote without the flag → promote → EC12 check drift exits 1 with no writes → seed.
13. **Opt-in drift test.**
    - Files: new `tests/live/test_prompt_drift_live.py`, skipped unless the Langfuse keys are set (same pattern as the other live tests). It runs the `--check` logic.
    - Verify: `uv run pytest tests/live/test_prompt_drift_live.py` (skips offline).
    - Test: after. It needs real Langfuse; the user runs it after the seed.
14. **Cleanup + guards.**
    - Files:
      - delete `app/modules/interviews/constants/interviews_prompt_registry.py`, `fixed_prompt` in `chat.py`, and the empty old prompt folders;
      - move `Data` into `interviews_constants.py` and remove `PROMPTS_DIR` and the `*_PROMPT_VERSION` aliases, pointing every importer (app and tests) at the `core/ai` lookup;
      - delete the old `load_prompt(prompts_dir, version)`, `render_template` and the `render_*_prompt` wrappers, and move the 11 test files that call them to `prompt_template` / `*_values`. This is the one place assertions may change shape; each must still check the same text;
      - make `BuiltContext.prompt` required;
      - move or replace `tests/modules/interviews/constants/test_prompt_registry.py` with Step 1's tests;
      - update the docstrings that name the old registry;
      - check `tests/test_layers.py` still passes;
      - extend the privacy assertion (no prompt or user text in logs) to the store warnings if Step 5 didn't cover it;
      - `docs/features/u4-prompt-registry/learnings.md`.
    - Verify: `uv run pytest` + ruff + `graphify update .`.
    - Test: skip. Removal only; the gates and the layer test decide.
15. **User-run checks.** Claude gives the commands and never runs them.
    - Runs:
      - the user adds `PROMPT_SOURCE` and the two cache settings to `.env`;
      - runs `--seed`;
      - sets `PROMPT_SOURCE=production` locally and runs one interview, then Claude reads the trace and confirms the prompt name and version (AC12);
      - runs the drift test;
      - runs the evals: write, stream, decide, feedback, summary and generation, `--repeat 2`.
    - Files: `docs/evals/u4-prompt-registry-vs-baseline.md`, a link from learnings.
    - Verify: the Langfuse runs compared with `docs/evals/baselines.md` within the noise margin.
    - Test: after. Real external behaviour.

## Affected Files & Patterns
- `app/core/ai/` gains `prompt_registry.py`, `prompt_store.py` and `prompt_sync.py`. `prompts.py`, `tracing.py`, `chat_tracing.py`, `chat.py`, `chat_stream.py`, `context.py` and `dependencies.py` change.
- `app/prompts/` holds the 18 `.md` files and `prompt_registry.json`, with no Python.
- Interviews: `ai/interviews_context.py`, `interviews_write.py`, `interviews_write_stream.py`, `interviews_decide.py`, `interviews_summary.py`, `interviews_feedback_turn.py`, `utils/interviews_utils.py`, `utils/interviews_prompt_utils.py`, `constants/interviews_constants.py` and four tooling files. `constants/interviews_prompt_registry.py` is deleted.
- Profile: `ai/profile_extract.py` and its constants.
- `app/main.py` and `app/core/config.py` change, plus `.env.example`.
- Tests: about 30 test files import the old names (`*_PROMPT_VERSION`, `render_*_prompt`, `fixed_prompt`, `INTERVIEWER_JSON`, prompt paths). Mostly only imports and names change. The exception is AC6: in Step 14, the 11 tests that call `render_*` / `load_prompt` change their call shape, but they still check the same text.
- Patterns to follow:
  - Tracer fail-open `_safe` / `langfuse_failed` warnings;
  - the `RecordingClient` fake from `test_tracing_routes.py`;
  - live-test skip pattern in `tests/live/`;
  - the `.env.example` sync tests in `tests/core/test_config.py`;
  - `get_tracer()` caching in `core/ai/dependencies.py`.
- Risks:
  - **Payload drift:** a value function differs from the old renderer. The existing fingerprint tests and Step 2's 18-file equality slice catch it.
  - **Blocking fetch:** `get_prompt` is sync, and `stream_write` builds context on the event loop. This is resolved by keeping all fetches in the store's background refresh thread; `resolve()` is memory-only.
  - **Label move to an incompatible version:** the hash match is scoped to the route, and `validate()` keeps one variable set per route.
  - **Several Langfuse versions with the same hash:** fine, the hash maps to one registry entry.
  - **Large diff:** the checkpoints every 3 steps let the user review it in parts.

## Testing Strategy
- Framework & command: pytest, `uv run pytest <path>`. The live test runs only with Langfuse keys.
- Gate commands (after every step): `uv run pytest`, `uv run --with ruff ruff check app tests`. `tests/test_layers.py` is part of pytest. `graphify update .` runs at the end (Step 14).
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 1, 14 | first / skip | files moved, old registry gone |
| AC2 | 1, 7–11, 14 | first / after | no alias remains (grep in Step 14) |
| AC3 | 2, 10 | first | template input variables = declared |
| AC4 | 2, 10 | first | missing at render; declared ≠ supplied |
| AC5 | 1, 10 | first | guard test + startup refusal |
| AC6 | 2, 7–9, 14 | first / after | 18-file equality; existing fingerprint tests unedited through Step 13. In Step 14, the 11 tests calling `render_*` / `load_prompt` change their call shape but check the same text |
| AC7 | 5 | first | failing or absent client |
| AC8 | 4, 5 | first | fake client: link; unknown text → last good (else repo) + warning |
| AC9 | 2 | first | EC8 |
| AC10 | 12 | first | fake client |
| AC11 | 13 | after | skipped offline |
| AC12 | 15 | after | real trace, user-run |
| AC13 | 15 | after | user-run evals, comparison doc |
| AC14 | 5, 14 | first / skip | no text in logs; layer test |
| AC15 | all | gates | |
| AC16 | 3, 5 | first | setting + repo/staging/production behaviour |
| EC1 | 5, 10 | first | background refresh never blocks startup; repo used |
| EC2 | 5 | first | last good, else route repo version |
| EC3 | 5 | first | tracing off |
| EC4 | 5 | first | unknown hash |
| EC5 | 2 | first | |
| EC6 | 1 | first | |
| EC7 | 1, 10 | first | |
| EC8 | 2 | first | |
| EC9 | 1, 10 | first | |
| EC10 | 4, 5 | first | |
| EC11 | 12 | first | |
| EC12 | 12 | first | |
| EC13 | 11 | skip / existing | existing or added tooling test |
| EC14 | 2 | first | |
| EC15 | 5 | first | |
| EC16 | 5 | first | |
| EC17 | 3 | first | |

- Must verify, not assume:
  - Langfuse 5.1.0 behaviour (checked against the SDK during Steps 4, 5 and 12, and for real in Step 15):
    - `get_prompt` with a label that doesn't exist raises;
    - an expired cache serves stale while it refreshes;
    - `update_prompt(new_labels=...)` moves a label;
    - `/` names show as folders;
    - `start_observation(prompt=)` shows the link in the UI.
- Verified in planning:
  - mustache HTML-escapes values (rejected);
  - the exact conversion is byte-identical on all 18 files;
  - `get_prompt`, `create_prompt` and `start_observation(prompt=...)` exist in 5.1.0;
  - files check out CRLF here.
- Open questions: none.
- Known baseline failures:
  - flaky `tests/modules/profile/utils/test_profile_read_resume.py` (passes alone);
  - pre-existing pyright errors in `interviews_feedback.py`, `interviews_report.py` and `profile_schema.py`;
  - 47 ruff errors in `alembic/` (outside the gate).

## Blockers & Resolutions
- Template format → Approach A (mustache escapes values).
- CRLF checkouts → hash over LF-normalised text, which is what the model already receives.
- Fallback after a code deploy that routes to an unpromoted version → last good Langfuse version first, else the route's repo version (user decision).
- Langfuse names → folders, `interviews/<task>[/<variant>]` and `profile/profile_extract` (user decision).
- Sync needs to find a registry version in Langfuse → the version's `config.registry_version`, written at push.

## Trade-offs & Rationale
- **Text prompt in Langfuse (system only):** the hash equals the file's, and user data never goes to Langfuse Prompt Management.
- **Resolve per build, from memory; refresh in the background:** label moves take effect within one TTL without a restart, and no request ever waits on Langfuse.
- **Route-scoped hash matching:** a route's reply format (JSON vs streamed text, notes, profile) is fixed in code, so only that route's versions can be served for it.
- **`messages` kept in `BuiltContext`:** the token estimate, the trace input and the fingerprint tests need the rendered payload. Rendering from the template guarantees it's what is sent.
- **Our own `last_good` per route:** EC2 shouldn't depend on SDK cache internals.
- **Strategies keep a `version` override:** evals and tests pin an exact repo version, and production routing goes through the store.

## Project Rules Applied
- `CLAUDE.md` layers: LangChain and Langfuse stay in `core/ai` and feature `ai/`. `utils/` gets only plain value dicts (no LangChain), and `tests/test_layers.py` stays green.
- "Prompts are data": text in `.md` files, metadata in JSON, no prompt text in code.
- Prompt-injection safety: user text only ever as message content or variable values, inserted literally. Langfuse text is trusted only on a hash match.
- Privacy: warnings name the route, label and version only.
- Config: the new settings are in `Settings` and `.env.example`. No new dependency.
- Evals: the user runs them, and Claude compares and writes the doc (memory `user-runs-evals-themselves`).
- Git: plain file moves, no staging or commits.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx | call sites (`fixed_prompt`, `render_*`, registry imports), `ContextManager` flow, Tracer/ChatTrace link point, ~30 affected test files |
| graphify | spec phase: prompt loading and tracing relationships (reused) |
| grilling | fallback version, Langfuse naming, seams (all user-confirmed) |
| langfuse (SDK probe) | 5.1.0 `get_prompt` / `create_prompt` / `start_observation(prompt=)` signatures |
| llm-security | template injection (no templates from user text, literal values, hash-gated remote text) |
| ponytail | text prompt over chat prompt, no new dependency, reuse Tracer client and fake clients |

## Ready to Implement
- All spec requirements mapped to steps
- Every step has a Test tag; every AC/EC mapped (no uncovered IDs)
- Gate commands listed
- Every step names exact files and a verification command
- Approaches Considered filled; checkpoint every 3 steps
- Blockers resolved; trade-offs documented
- Deviations from spec, all user-approved in the plan review:
  - fetching happens in a background refresh, not per call (the spec text was updated);
  - the hash match is scoped to the route;
  - AC6 allows call-shape changes in the 11 tests that call the old renderers, in Step 14 only.
- EC2's "last fetched" includes a registered version that is no longer routed, consistent with the user's fallback decision.
- Plan review (8 findings) applied: non-blocking resolve, route-scoped hashes, gate-safe step order, profile service version, `version=None` routing, warning rate, defaults, AC6 wording.

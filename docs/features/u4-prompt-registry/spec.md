# Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)

## Problem
Today every LLM call fills its prompt with our own `{{name}}` string filler (`render_template` in `interviews_utils.py`). The history is spliced in as hand-built messages, and the finished messages are wrapped in `fixed_prompt`, a `ChatPromptTemplate` with no variables. LangChain never sees a real template. Nothing declares a prompt's inputs or checks them before the call.

Prompt files sit in two feature folders (`interviews/prompts/`, `profile/prompts/`) behind a Python registry (`interviews/constants/interviews_prompt_registry.py`) that only covers interviews. Nothing proves a shipped prompt was not edited in place. Langfuse cannot show which prompt version produced a generation; the version name is only a metadata string. Every prompt change needs a code deploy.

The developer is the one who feels this: they cannot see a prompt's contract, and they cannot trace a reply back to the prompt version in Langfuse. They also cannot try or roll back a prompt without shipping code.

## Goal
Every prompt is a real LangChain prompt template with declared, checked variables. One central `prompt_registry.json` describes every prompt in the app. Langfuse serves the prompts, with the repo files as fallback, and links each generation to its prompt. What the model receives does not change. Measured by:
- every LLM call (interviews and profile) is built from a LangChain prompt template whose variables match the registry's declared `variables`;
- the message history goes in through `MessagesPlaceholder`, and per-interview values through partial variables, not through string building;
- `app/prompts/prompt_registry.json` has an entry (file, sha256, date, note, variables, status) for every prompt file, and a `routes` section for every task;
- a trace in Langfuse shows the prompt name and version for a call that Langfuse served;
- the app starts and answers with Langfuse unreachable;
- the interviewer evals match `docs/evals/baselines.md` (U0) after the migration.

## Project Conventions
- Rule files consulted:
  - `CLAUDE.md` (project root; there is no `.claude/rules/`);
  - `docs/ai-engineering-upgrade-path.md` § U4;
  - `docs/features/prompt-registry/spec.md` (the Python registry this replaces);
  - graphify query on prompt loading and tracing, plus lean-ctx reads.
- Constraints those rules impose:
  - LangChain and the Langfuse client may only be imported in `app/core/ai/` and feature `ai/` folders. Services, controllers, routes, repositories and `utils/` never do (`tests/test_layers.py`).
  - "Prompts are data, not inline strings": prompt text stays in the `.md` files. The JSON registry holds metadata and routing, never prompt text.
  - Never edit a shipped prompt in place: a new text is a new version and a new file.
  - Prompt-injection safety: user text (answers, job descriptions, resumes, notes) only ever enters as a template **variable value**, never as template text. Templates are never built from user text. No Jinja.
  - Privacy: no raw interview text, prompt text or vendor text in logs or error messages (`test_turn_unavailable.py` asserts this today).
  - Any new setting goes in `Settings` and `.env.example`; a test keeps them in sync, and the user adds it to their `.env`.
  - No new dependency. `langchain-core` 1.8.5 and `langfuse` 5.1.0 are already installed.
  - AI change: after the migration, the user runs the covering evals and Claude compares them with the baseline in `docs/evals/u4-<change>-vs-baseline.md`. Claude never launches real-model runs.
  - Git: never commit, push or stage. Gates are `uv run pytest` and `uv run --with ruff ruff check app tests`, then `graphify update .`.
- Decided with the user (this conversation):
  - Registry name `prompt_registry`: the file is `app/prompts/prompt_registry.json`, and every `.md` prompt (interviews and profile) moves to `app/prompts/`. The loader, the typed lookup and the Langfuse prompt client live in `app/core/ai/`.
  - Prompts stay **whole files, as-is**. There is no block or set composition, unlike the user's sample registry.
  - Each version entry has `file`, `sha256`, `date`, `note`, `variables`, `status` (`live` / `experiment` / `archived`) and `route` (the route it belongs to, archived versions included). `routes` maps each task (and, for the interviewer, each data variant plain / notes / profile) to a version.
  - LangChain dynamic template features in scope: `MessagesPlaceholder` and partial variables. Few-shot is out.
  - The old Python registry `interviews_prompt_registry.py` and the `*_PROMPT_VERSION` aliases are **removed**; callers use a typed lookup over the JSON. This reverses the earlier spec's "aliases stay permanently" and "no file is moved".
  - Langfuse at runtime, repo seeds. The repo files are reviewed in git, and a sync script pushes them to Langfuse. At runtime the app sends Langfuse's `production` text, but only when that text matches a registry entry.
  - Prompt source per environment: a `PROMPT_SOURCE` setting (`repo` | `staging` | `production`, default `repo`).
    - `repo` (local development, and the `.env.example` default) sends the routed versions straight from `app/prompts/`: no Langfuse fetch and no prompt link, so local runs use the working tree.
    - `staging` / `production` fetch that Langfuse label, with the repo as fallback. Production's env sets `production`.
    - It is separate from `APP_ENV`, so the Langfuse path can be tested locally.
  - Langfuse naming: **one Langfuse prompt per route**, in folders: `interviews/<task>[/<variant>]` (e.g. `interviews/interviewer_stream/notes`) and `profile/profile_extract`. Its Langfuse versions are the registry versions synced to that route over time.
  - Labels: `live` → `production`, `experiment` → `staging`, `archived` → not pushed (repo only).
  - Guarding `production`: the sync script pushes new versions with `staging` only. It moves `production` only with an explicit promote flag naming the version, after the user has run its evals by hand. The U4 seed promotes today's live versions, which are the U0 baseline.
  - Drift check: an opt-in test (skipped without Langfuse keys) plus a sync `--check` mode. Both fail when a routed version's Langfuse text differs from its repo file. The default `uv run pytest` stays offline.
  - DB rows (`InterviewQuestion.prompt_version`), logs and trace metadata keep recording the **registry version name** (e.g. `interviewer_v7`). No migration.
  - Evals send the repo file of the named or routed version, so a run measures exactly one registry version.
  - The profile extract prompt is in the registry and served from Langfuse like the interviews prompts.

## User Flow
The "user" is the developer.

1. Opens `app/prompts/prompt_registry.json`. For any task (and data variant) they read which version is routed, and for each version its file, date, note, declared variables and status.
2. Adds a prompt version: writes a new `.md` file next to the others and adds its registry entry (with sha256 and variables). The guard tests tell them if the hash, the variables or the route disagree. With `PROMPT_SOURCE=repo` (the local default), pointing the route at it makes the local app send it at once, with no sync.
3. Runs the sync script. The new version lands in Langfuse under its route's prompt with the `staging` label.
4. Runs the covering evals by hand with `--prompt <version>`. If the scores hold, runs the sync script's promote flag for that version, and Langfuse moves `production` to it. Interviews send the new text after the cache refreshes, with no code deploy.
5. Opens a trace in Langfuse and sees the generation linked to the prompt name and version that produced it.
6. To roll back, moves `production` back to the earlier version, again with the promote flag.

## Requirements

### Functional
- **Registry**
  - `app/prompts/prompt_registry.json` lists every prompt file (17 interviews + 1 profile today) with `file`, `sha256`, `date`, `note` (taken from today's `why` lines), `variables`, `status` and `route`.
  - It also has a `routes` section covering every route that exists today:
    - `interviewer_turn` and `interviewer_stream`, each with plain / notes / profile;
    - `full_history` (experiment);
    - `follow_up_decision`, `job_description_summary`, `feedback_score` and `feedback_write`;
    - `profile_extract`.
  - `app/core/ai/` gives a typed lookup over the JSON (version entry by name, routed version by task and data variant). It replaces `interviews_prompt_registry.py`, `INTERVIEWER_ROUTES`, `SINGLE_ROUTES` and the `*_PROMPT_VERSION` aliases, and every caller (feature `ai/`, startup check, evals, tests) uses it.
- **Templates**
  - Every LLM call builds its prompt as a LangChain prompt template made from the version's text. Declared variables are filled by the call, per-interview values are bound as partial variables, and the history goes in through `MessagesPlaceholder`.
  - `fixed_prompt` and the hand-built `render_*_prompt` string filling are no longer how calls build prompts.
  - The template's input variables (after partials) must equal the registry's declared `variables`. A missing or extra variable is caught before the call.
- **Guards**
  - Offline tests fail when:
    - a registry entry's file is missing, or a file has no entry;
    - a file's sha256 differs from its entry;
    - a file's placeholders differ from its declared `variables`;
    - a route points to a version that is missing or not `live` (except the `experiment` full-history route);
    - a routed version's `route` field names another route;
    - versions of one route declare different variables (every version Langfuse may serve for a route must fit the route's fixed inputs and reply format);
    - a template variable is missing at render time.
  - The startup check refuses to start, naming the version, when a routed file is missing, its hash differs, or a placeholder has no value.
- **Prompt source:** `PROMPT_SOURCE` decides where routed text comes from.
  - `repo`: the routed version's repo file, with no Langfuse prompt call.
  - `staging` / `production`: that Langfuse label, as below.
  - The startup check and the hash guards run in every mode.
- **Langfuse serving** (`PROMPT_SOURCE` is `staging` or `production`)
  - Langfuse is read by a background refresh every cache TTL, and a call never waits on it: it reads the route's last refreshed text from memory.
  - The Langfuse text is used only when it matches a registry entry **of the same route** (by hash). Otherwise the route keeps its last good text, and a warning names the Langfuse prompt and version, never the text. The warning is logged at most once per route per refresh.
  - When a refresh fails, the route keeps the last text fetched for it, else the repo file of its routed version. Startup never waits on Langfuse.
- **Trace link**
  - When Langfuse served the text, the Langfuse generation is linked to that prompt name and version.
  - Every call's metadata still names the registry version and adds where the text came from (`langfuse` / `repo`).
- **Sync script** (a tooling module, run by hand)
  - Pushes each routed version that Langfuse lacks to its route's prompt, labelled `staging`.
  - With a promote flag naming a version, moves `production` to it.
  - With `--check`, reports drift and exits non-zero on any difference, changing nothing.
  - The U4 seed pushes today's live versions and promotes them.
- **Drift test**: an opt-in test (skipped when Langfuse keys are absent) fails when a routed version's Langfuse text differs from its repo file.
- **Evals** keep `--prompt <version>` and send the repo file of that version (archived ones included), resolved through the new lookup.

### Non-Functional
- **Unchanged payloads:** the messages each task sends (roles, order, text) are byte-identical to before, for every route. The existing fingerprint and context tests pass without editing an assertion, apart from imports and names. The one exception is the call-shape change allowed by AC6 for tests of the removed helpers.
- **No added latency:** a cached prompt costs no network call. A Langfuse fetch has a timeout and never blocks the event loop. A fetch failure never fails a request.
- **Langfuse tracing off** (keys absent): prompts come from the repo, with no link and no warnings spam, and the app behaves as today.
- **Security**
  - User-supplied values are inserted literally: a `{{x}}` or `{x}` inside an answer, job description, resume or note is sent as typed, never rendered.
  - Langfuse text is untrusted until its hash matches a registry entry.
- **Privacy:** no prompt text, user text or Langfuse text in logs or errors.
- **Config:** new settings (`PROMPT_SOURCE`, and e.g. a prompt cache TTL) live in `Settings` and `.env.example`; nothing is hardcoded.
  - An invalid `PROMPT_SOURCE` value is refused at startup by the settings class.

## UX Requirements
- No end-user change. The API, responses and streaming are as today.
- A missing template variable at call time is a code bug. It fails before the model call, the client gets the generic 500, and the log names the prompt and variable without any values.
- Developer messages (guard tests, startup check, sync `--check`) name the version or route and the exact problem (missing file, hash mismatch, extra or missing variable).

## Constraints
- `langchain-core` 1.8.5 only; the `langchain` package (agents, `@dynamic_prompt` middleware) is not installed and not added.
- Our prompts contain literal JSON braces. The template format must read `{{name}}` placeholders, leave single braces alone, and not HTML-escape values.
  - Verified in planning: LangChain's mustache format HTML-escapes values, so it is rejected.
  - The plan's exact `{{name}}` → f-string conversion is byte-identical on all 18 files.
- Langfuse SDK 5.1.0 has `get_prompt` (label, cache TTL, fetch timeout), `create_prompt` / `update_prompt`, and `start_observation(prompt=...)` to link a generation (verified in planning). How the link and the folders show in the Langfuse UI is verified in the user-run step.
- Only one real model vendor (google); the evals run on it.

## Blockers
- None open. The template format, the trace link and the text round-trip were settled in `/create-plan` (see Constraints and `plan.md`).
- The user must add any new setting to their `.env`, and run the seed sync and the evals.

## Edge Cases
- **EC1:** Langfuse is unreachable when the app starts → the app starts and answers using the repo files.
- **EC2:** Langfuse becomes unreachable mid-run, or a cached prompt expires and the refetch fails → the call uses the last text fetched for that route. If none was ever fetched, it uses the repo file of the route's routed version. A warning is logged and the interview continues.
- **EC3:** Langfuse keys are absent (tracing off) → prompts come from the repo, with no prompt link, no error and no per-call warning.
- **EC4:** Langfuse `production` points to a version whose text matches no registry entry of that route (e.g. edited in the Langfuse UI, or a version from another route) → the app keeps sending the route's last good text (else the repo file of its routed version) and logs a warning with the Langfuse name and version, never the text.
- **EC5:** The call reaches render with a declared variable missing (or a Langfuse version needs one the code doesn't pass) → it fails before the model call, nothing is sent, the client gets the generic 500, and the log names the prompt and the variable only.
- **EC6:** A template has a variable that the registry does not declare, or declares one the file lacks → an offline guard test fails naming the version and the variable.
- **EC7:** A shipped `.md` no longer matches its sha256 → a guard test fails and the startup check refuses to start, naming the file.
- **EC8:** A user value contains `{{role}}`, `{x}` or other brace text → it is sent literally and nothing is substituted into it.
- **EC9:** A route points to an archived or missing version → a guard test fails and the startup check refuses to start.
- **EC10:** A call used the repo file because Langfuse was down → its generation has no prompt link, and the metadata names the registry version with `prompt_source: repo`.
- **EC11:** The sync script runs without the promote flag → new versions get `staging` only, and `production` does not move.
- **EC12:** `sync --check` finds a routed version whose Langfuse text differs from the repo → it reports the route and version, exits non-zero and changes nothing.
- **EC13:** An eval runs with `--prompt` on an archived version → it sends that version's repo file (archived versions are never in Langfuse).
- **EC14:** The interview history is empty (first question) → the `MessagesPlaceholder` adds no messages, and the payload equals today's first-turn payload.
- **EC15:** `PROMPT_SOURCE=repo` with Langfuse keys set (local dev with tracing on) → prompts come from the repo files and no Langfuse prompt call is made. Traces are still recorded, with no prompt link and `prompt_source: repo`.
- **EC16:** `PROMPT_SOURCE=staging` and the route's prompt has no `staging` label in Langfuse → the call uses the route's last good text, else the repo file of its routed version, and a warning names the route and label.
- **EC17:** `PROMPT_SOURCE` has a value other than `repo` / `staging` / `production` → the app refuses to start with a settings error.

## Acceptance Criteria
- [ ] **AC1:** `app/prompts/prompt_registry.json` exists, every `.md` prompt (interviews and profile) is in `app/prompts/`, and each has an entry with file, sha256, date, note, variables, status and route. The old prompt folders and `interviews_prompt_registry.py` are gone.
- [ ] **AC2:** The `routes` section covers every route listed in Requirements, and every feature, the startup check and the evals read versions through the `core/ai` lookup. No `*_PROMPT_VERSION` alias remains.
- [ ] **AC3:** Every LLM call builds a LangChain prompt template from its version's text, with history via `MessagesPlaceholder` and per-interview values via partial variables. A test shows a call's template input variables equal the registry's declared `variables`.
- [ ] **AC4:** A test fails when a template variable is missing at render time (EC5) and when a declared variable and the file disagree (EC6).
- [ ] **AC5:** A guard test fails on a hash mismatch, a missing file, an unlisted file, or a route to a non-live version, and the startup check refuses to start for each case on a routed version (EC7, EC9).
- [ ] **AC6:** For every route, the messages sent are byte-identical to before the change. The existing fingerprint and context tests pass without editing an assertion, and EC14 holds. The only exception: tests that call the removed `render_*` / `load_prompt` helpers may change their call shape in the cleanup step, but they must check the same text.
- [ ] **AC7:** With Langfuse unreachable or keys absent, the app starts and answers from the repo files (EC1, EC2, EC3), shown by tests with a failing or absent Langfuse client.
- [ ] **AC8:** When Langfuse serves a matching version, the call sends that text and the generation is linked to the prompt name and version. When the text matches no entry of that route, the route's last good text (else its repo file) is sent with a warning (EC4, EC10). Both are shown by offline tests with a fake Langfuse client.
- [ ] **AC9:** A user value containing brace text is sent literally (EC8).
- [ ] **AC10:** The sync script pushes routed versions as `staging`, moves `production` only with the promote flag, and `--check` exits non-zero on drift without changing anything (EC11, EC12). This is shown offline with a fake client.
- [ ] **AC11:** An opt-in drift test exists, is skipped without Langfuse keys, and fails on drift.
- [ ] **AC12:** After the user runs the seed sync, a real trace in Langfuse shows the prompt name and version on its generation.
- [ ] **AC13:** After the migration, the user's runs of the evals (write, stream, decide, feedback, summary, generation; at least 2 repeats) are within the noise margin of `docs/evals/baselines.md`, written up in `docs/evals/u4-prompt-registry-vs-baseline.md`.
- [ ] **AC16:** `PROMPT_SOURCE` exists in `Settings` and `.env.example`, with default `repo`.
  - With `repo`, no Langfuse prompt call is made and the repo files are sent (EC15).
  - With `staging` / `production`, that label is fetched. When the label is missing, the route's last good text is used, else the repo (EC16).
  - An invalid value refuses to start (EC17).
  - Shown by offline tests.
- [ ] **AC14:** No prompt, user or Langfuse text appears in logs or error messages, and `tests/test_layers.py` passes (Langfuse and LangChain imports stay in `core/ai` and feature `ai/`).
- [ ] **AC15:** `uv run pytest` and `uv run --with ruff ruff check app tests` pass.

## Out of Scope
- Few-shot examples (`FewShotChatMessagePromptTemplate`): U4 allows them only where an eval shows they help, so they are a later change.
- Block or set composition of prompts: the user wants whole files with a registry.
- Changing any prompt's text: this would break the U0 comparison. New versions come after U4.
- The `langchain` agents package and `@dynamic_prompt` middleware: new dependency, and there is no agent loop.
- The regression gate that decides promotion automatically: that is U7. Until then, promotion is by hand after evals.
- Storing the Langfuse version on DB rows: the registry name is enough, and no migration is needed.
- Porting the 22 interviews test files to `FakeChatModel`: a known later cleanup.

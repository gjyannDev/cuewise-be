# Cuewise BE — Project Instructions

## About the Project
- This repo is the **API / backend for Cuewise**, an **AI interview coach**.
- It is a **learning project**: the goal is to learn the fundamentals of **AI engineering** (LLM integration, prompting, RAG/embeddings, evaluation, etc.) by building something real.
- When implementing AI features, favor clarity and explaining the *why* (trade-offs, concepts) over clever shortcuts; keep AI logic modular and swappable (e.g. provider/model behind an abstraction, prompts kept separate from code).

FastAPI backend (Python, `uv`, SQLAlchemy + Alembic). Code lives in `app/`.

## Git Rules (STRICT)
- **NEVER commit, push, or open PRs** unless the user explicitly asks in that message.
- Don't stage files, amend, rebase, or reset either. Leave all changes in the working tree for the user to review.

## Tooling
- **Always use lean-ctx** for project work:
  - `ctx_compose` to orient first; `ctx_read` (not native Read) for exploration; `ctx_search` instead of Grep; `ctx_glob` instead of Glob; `ctx_tree` instead of ls/find; `ctx_shell` for commands.
  - Edits: `ctx_read(mode="anchored")` → `ctx_patch`. Native `Read` only for the edit gate.
- **Always use graphify**:
  - Before answering codebase questions, if `graphify-out/graph.json` exists run `graphify query "<question>"` (also `graphify path "<A>" "<B>"`, `graphify explain "<concept>"`).
  - Use `graphify-out/wiki/index.md` for broad navigation; read `GRAPH_REPORT.md` only for architecture reviews.
  - **After finishing a task that changes code, run `graphify update .`** to keep the graph current.

## Architecture: Modular, Feature-Driven
Request flow: **route → controller → service → repository**. Each layer lives in its own folder inside the feature module.

```
app/
  core/        # cross-cutting: config (app, database, auth settings only), settings_base (shared base of every settings group),
               #   errors, exception_handlers, logging, middleware, security (passwords), tokens (JWT)
  ai/          # shared AI package, one folder per capability; imports app/core only, never app/modules
    llm/         #   chat model contract, factory, chain, streaming, errors, JSON reply parsing
    prompts/     #   prompt registry, store, Langfuse sync, templates, context manager
    tracing/     #   tracer and chat tracing
    embeddings/  #   embedder contract, Google embedder, factory
    speech/      #   gateway, audio checks, factory; stt/ and tts/ hold one file per vendor
    resilience/  #   retries and backoff
    evals/       #   offline eval helpers shared by every feature's tooling
    ai_config.py #   the AI settings in groups (llm with its vendors, embeddings, speech with stt/tts, prompts, langfuse): one `ai_settings`
    ai_dependencies.py
  db/          # engine/session, base models
  modules/
    <feature>/                                   # e.g. auth/, users/, interviews/
      routes/<feature>_route.py                  # HTTP declaration only: path, status code, deps, response_model, responses=.
      controllers/<feature>_controller.py        # thin: request -> service call, domain result -> response schema,
                                                 #   HTTP-shaped bits (200 vs 201, SSE frames). No repository, no LLM, no DB session.
      services/<feature>_service.py              # business rules, ownership checks, state changes, LLM orchestration, repo calls.
                                                 #   Raises core/errors.py errors. Returns domain objects, never *Out schemas.
      repositories/<feature>_repository.py       # all DB access. No business rules.
      schemas/<feature>_schema.py                # Pydantic request/response models (never expose ORM models)
      utils/<feature>_utils.py                   # feature-local pure helpers
      (models/ dependencies/ constants/ as needed; interviews also has ai/, tooling/, data/, prompts/, templates/, agent/;
       a feature's own settings live in constants/<feature>_config.py, e.g. interviews' feedback settings)
  main.py      # app factory, middleware, router registration
tests/modules/<feature>/   # mirrors the layer folders of app/modules/<feature>
tests/ai/                  # mirrors the subfolders of app/ai
tests/fakes/               # test doubles (fake chat model, fake clients); no app/ file imports them
```

Rules:
- **File naming:** every file in a feature module is prefixed with the module folder name and an underscore, also inside the layer folders (`auth/services/auth_service.py`, `users/routes/users_route.py`), so open tabs and tracebacks are unambiguous. Use `_`, never `.` (`auth.controller.py` is not importable in Python). Inside a feature module's subfolders the **feature** name stays the prefix (`interviews/ai/turn/interviews_turn.py`). Inside `app/ai/` the prefix is the **immediate folder** name (`app/ai/llm/llm_chat.py`, `app/ai/speech/tts/tts_deepgram.py`).
- Every feature module **always** has `routes/`, `controllers/`, `services/`, `repositories/`, `schemas/` and `utils/`. Layer folders have an empty `__init__.py` (no re-exports); folders with no file are not created.
- Layers only call downward: route → controller → service → repository. Never skip a layer or import upward. Enforced by `tests/test_layers.py`.
- Shared, feature-agnostic helpers go in `app/core/`, not duplicated across modules. Shared AI code goes in `app/ai/`.
- **Settings live with their owner.** `core/config.py` holds only app, database and auth. AI settings (a new vendor, model or limit) go in `app/ai/ai_config.py`; a feature's own settings go in its `constants/<feature>_config.py`. Each group extends `SettingsGroup` (`core/settings_base.py`), keeps the environment variable names unchanged, and is read as `ai_settings.llm.max_tokens` or `feedback_settings.score_max_tokens`. Never add a field for a vendor or a feature to `core/config.py`. `main.py` is the only place that sees all groups; its lifespan stops startup on an unknown key in `.env`.
- Import directions (enforced by `tests/test_layers.py`): `app/ai` imports `app/core` and never `app/modules`; `app/core` never imports `app/ai`; a feature never imports another feature's `tooling/`.
- Features don't import each other's repositories; go through the other feature's service.

## Code Principles
- **DRY**: extract repeated logic into `<feature>_utils.py` / `core/`; reuse existing code before writing new.
- **Separation of concerns**: one responsibility per file/function; HTTP, business logic, and persistence stay apart.
- Match surrounding style, naming, and comment density. No speculative abstractions (YAGNI).
- Type-hint everything; use `async` consistently (don't mix blocking I/O into async routes).
- **IDs: every table's primary key (and every foreign key to it) is a UUID, never an auto-increment integer.** Use time-ordered UUIDv7 (`uuid.uuid7()` from the stdlib, Python 3.14+) generated in the app, never by the DB: every model inherits `UUIDPrimaryKeyMixin` from `app/db/mixins.py` instead of declaring its own `id`. Reasons: IDs in URLs/tokens can't be guessed or enumerated, and they stay unique across tables and environments. Routes, schemas and JWT `sub` carry the UUID as a string; never expose or accept integer IDs.

## Security
- **Auth**: JWT (short-lived access tokens, validate `exp`, `iss`, `aud`, signature algorithm explicitly). Protect routes via `Depends(...)` auth dependencies; default-deny.
- **Passwords**: hash with Argon2/bcrypt only (via `core/security.py`); never log or return hashes/secrets.
- **Secrets/config**: only from env via `pydantic-settings` (`core/config.py` for app/database/auth, `ai/ai_config.py` for AI, the feature's `constants/<feature>_config.py` for its own); keys are `SecretStr`; never hardcode; never commit `.env`. Provide `.env.example`, grouped like the settings and kept in step (a test compares its names with the groups).
- **Input validation**: Pydantic schemas on every input; constrain lengths, formats, enums; `extra="forbid"` where appropriate.
- **SQL**: SQLAlchemy ORM/parameterized queries only; never build SQL via string formatting.
- **Responses**: use `response_model` to whitelist fields; never leak internals, stack traces, or ORM objects.
- **Errors**: raise the project's structured errors (`core/errors.py`); generic messages to clients, details to logs with request ID.
- **CORS**: explicit origin allowlist; no `*` with credentials.
- **Rate limiting** on auth/sensitive endpoints; enforce authorization (ownership checks) in services, not just authentication.
- Add security headers, HTTPS-only in prod, and keep dependencies updated/audited.
- Don't log PII, tokens, or passwords.

## FastAPI Best Practices & Standards
- Explicit `status_code` and `response_model` on every route; document errors via `responses=`.
- Keep routes and controllers thin; no business logic or DB calls in either.
- DB: one session per request via dependency; transactions managed in service/repository boundary; schema changes only through **Alembic migrations** (never edit DB by hand, never rely on `create_all`).
- Version the API (`/api/v1`). Use plural nouns, proper HTTP verbs/status codes; paginate list endpoints.

## Testing
- `pytest` under `tests/`, mirroring `app/modules`. Cover happy path, validation errors, auth/authz failures.
- Run tests after changes (`uv run pytest`) and report real results.

## Common Commands
- Lint/format: `uv run --with ruff ruff check .` (ruff is not a project dependency; don't reformat the whole repo)
- Migrations: `uv run alembic revision --autogenerate -m "<msg>"` then `uv run alembic upgrade head` (always review the generated migration)

## AI Engineering Guidelines
- **Provider abstraction (LangChain)**: the project is migrating from the hand-built `LLMProvider` to LangChain (`docs/ai-engineering-upgrade-path.md`, U3). LangChain's `BaseChatModel` / `Embeddings` are the model abstraction, built from config by the factories in `app/ai/` (never hardcoded model names). LangChain may only be imported in `app/ai/` and the feature `ai/` folders (any depth); routes, controllers, services and repositories never import LangChain or a vendor SDK; services call the feature's `ai/` functions. A feature's `agent/` folder (the LiveKit worker, an entry point at route level) may import `livekit.agents` and `livekit.rtc`, and services, dependencies/ builders, schemas, constants and utils; it never imports a repository, a Deepgram plugin (`livekit.plugins`, built by a factory in `app/ai/speech/`), LangChain or another vendor SDK. Vendor exceptions are mapped to the `LLMError` types in `app/ai/llm/` before they leave it. Don't use LangChain vector stores (`PGVector` / `PGVectorStore`) for the DB; SQL stays in repositories, and LangChain retrievers in a feature's `ai/` folder get the repository's search functions from the service instead of importing the repository. Until U3 is done, tasks not yet migrated still use `LLMProvider`; don't mix both in one task.
- **Prompts are data, not inline strings**: keep them in dedicated, versioned files/modules; no prompt text scattered through business logic.
- **Structured outputs**: validate all LLM output with Pydantic schemas; handle malformed/empty responses with retries and a safe fallback.
- **Cost & reliability**: set timeouts, retries with backoff, max tokens, and log token usage/latency per call. Never block the event loop; use async clients.
- **Prompt-injection safety**: treat user text (answers, resumes, job descriptions) as untrusted; separate instructions from user content, never let it alter system behavior, and never put secrets in prompts.
- **Privacy**: interview answers/resumes are personal data; don't log raw content, and minimize what is sent to providers.
- **Evaluation**: add a small eval set (sample inputs + expected qualities) for each AI feature so prompt/model changes can be compared, not guessed.
- **Compare AI changes against the baseline**: after changing a prompt, model/provider config, `app/ai/`, a feature `ai/` folder, retrieval or ingestion, run the eval task(s) that cover it (same model, at least 2 repeats) and compare the run with `docs/evals/baselines.md` through Langfuse. A difference within the noise margin is no change; a drop beyond it is a regression to fix before moving on. When a change that moves a score is kept on purpose, record its run as the new baseline row. Write each comparison to its own file, `docs/evals/<slice>-<change>-vs-baseline.md` (e.g. `u2-tenacity-vs-baseline.md`): per eval, the Langfuse run names (not the raw data), the score of each repeat, the baseline, the noise margin and the verdict; the feature's `learnings.md` links to it. Skip this for non-AI changes.
- **Tests**: mock the LLM in unit tests (deterministic; the doubles live in `tests/fakes/`); keep real-model calls in separate, opt-in tests.
- **RAG** (when added): keep ingestion, chunking, embedding, retrieval, and generation as separate, individually testable steps.
- **Teach as you build**: when adding an AI concept, briefly explain what it is and why it was chosen over alternatives.

## Workflow / Definition of Done
1. Orient with graphify + `ctx_compose` before changing anything.
2. Implement within the route → controller → service → repository layers (schema/utils included).
3. Add/update tests and run them; run lint. For AI changes, also run the covering evals and compare with the baseline (see Evaluation above).
4. Run `graphify update .`.
5. Summarize what changed and what's left. **Do not commit or push.**

## Don'ts
- Don't hardcode secrets, API keys, or model names/URLs; use config.
- Don't add dependencies without saying why (prefer stdlib / already-installed first).
- Don't edit applied Alembic migrations; add a new one.
- Don't swallow exceptions or return raw exception text to clients.
- Don't over-engineer: ship the minimum that works, then iterate.

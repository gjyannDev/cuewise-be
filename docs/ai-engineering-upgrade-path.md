# AI Engineering Upgrade Path (Cuewise)

The first path (`docs/ai-engineering-learning-path.md`) built the fundamentals by hand: the `LLMProvider` interface, prompts as files, structured output with fallback, SSE streaming, context management, pgvector RAG, Langfuse tracing and evals. This path upgrades that foundation with the tools and frameworks teams use in production, so you learn what each one gives you **and** what it costs, because you already built the version without it.

## The rules for this path

- **Frameworks stay in the AI layers.** LangChain replaces the hand-built `LLMProvider` (U3) and becomes the model abstraction, but it lives only in `app/core/ai/` and the feature `ai/` folders. Routes, controllers, services and repositories stay framework-free: services call the feature's `ai/` functions, as they do today. Speech stays behind `SpeechSynthesizer` / `Transcriber` until U8 moves the real-time path to LiveKit.
- **No upgrade without a number.** Each slice records a baseline before the change and the same measurement after it (eval score, recall@k, latency p50/p95, cost per interview). "It feels better" doesn't count.
- **One owner per concern.** Retries, logging and tracing each have exactly one layer responsible for them. When a slice is done, the new library has replaced the old code. During a migration both may exist, but never inside the same task.
- **Each new dependency is justified in its slice**: what it replaces, what it adds, and its weight. Check that it supports Python 3.14 before adding it.
- **The project rules still apply**: route → controller → service → repository, prompts as data, user text as untrusted data, no PII in logs, mocked LLMs in unit tests and real-model runs opt-in.

## Build order

| # | Slice | Why here |
|---|-------|----------|
| U0 | Baselines | Every later slice compares against these numbers |
| U1 | structlog | Every later slice logs through it |
| U2 | tenacity | Replaces the custom retry code before new vendors arrive |
| U3 | Migrate to LangChain + fallback chain | The base that U4 and U8 build on; also delivers the old Slice 10. Runs as four sub-slices: |
| U3a | ↳ Foundation + first chains | Model factory, error mapping, deadline, callbacks, fake model; JD summary and profile extraction |
| U3b1 | ↳ Interview calls | Write, write-stream (async), decide, feedback; the eval tooling moves with each task |
| U3b2 | ↳ Retrieval | Embeddings, the retriever, the splitter if chunks stay identical |
| U3c | ↳ Fallback chain + remove the old layer | `.with_fallbacks()`, question bank removed, old LLM layer deleted |
| U4 | Prompt templates + Langfuse Prompt Management | Uses LangChain templates; prompts linked to traces |
| U5 | Improve the current RAG (targeted) | Ship the MVP on the current retrieval: test what production really queries, fill the eval gaps, check that notes help (scope changed 2026-12-02). Runs as three sub-slices (U5c moved after the MVP), in this order: |
| U5a | ↳ Measure | Notes vs no notes, the retrieval eval gaps, cases from messy real postings; the new retrieval baseline row |
| U5n | ↳ Make the notes help | Done 2026-12-04: notes off with a job description and/or a résumé, on with neither, from the maintainer's blind ranking |
| U5d | ↳ Focus the questions | Added 2026-12-04 after U5n, trimmed for the MVP on 2026-12-06: notes made ready to judge with, and a topic order per input case. Notes judging answers moved to the post-MVP slice PM1 |
| U8 | LiveKit real-time interview (Deepgram) | The biggest change; needs U3c (U7 was dropped on 2026-12-06). Runs as four sub-slices, U8b in two parts (U8f added and U8b split on 2026-12-07): |
| U8a | ↳ Spike | A minimal agent measures latency, what decide adds and where a retracted draft could follow speech; no product code |
| U8b | ↳ A live interview | Split on 2026-12-07 into a small token route and the agent work, so U8f can be built between them: |
| U8b1 | ↳↳ Live token route | Authenticated route that returns a short-lived LiveKit token for the user's own session room; U8f builds against it |
| U8b2 | ↳↳ A live interview end to end | Split on 2026-12-07 into U8b2a and U8b2b: |
| U8b2a | ↳↳↳ The agent runs a saved interview | Agent worker with explicit dispatch, voice turn with the instant acknowledgement, answer gathering, saved turns, EC8, spike removed |
| U8b2b | ↳↳↳ Repeat, finish on feedback, measure | Repeat request, the call ending on the feedback page, per-turn latency stages, cost per minute, free-tier limits, two `cuewise-fe` call fixes |
| U8f | ↳ Live call screen | The Next.js screen where the candidate joins the call (code in `cuewise-fe`); built after U8b1 and before U8b2, which can't run live without it |
| U8c | ↳ Real-time behaviour | Split on 2026-12-09 into three parts: |
| U8c1 | ↳↳ Turn-taking and timing | No cut-off thinking pauses, "wait" phrases, the repeat path (R3), acknowledgement latency measured again |
| U8c2 | ↳↳ Barge-in | Interrupted questions counted, headphones required; the headphones check deferred (2026-12-10) |
| U8c3 | ↳↳ Fallback | The call screen offers the old voice flow when the live call can't start or ends on an outage |

**What depends on what:**
- U0 comes before everything: every slice compares against it.
- U1 and U2 are small and standalone; you can swap them.
- U4 and U8 need U3 (U4: LangChain templates and models; U8: the fallback chain in U3c). U7 (LangGraph) was dropped on 2026-12-06.
- Inside U8, in order: U8a (spike, no product code) → U8b1 (token route) → U8f (the live call screen in `cuewise-fe`) → U8b2a (the agent runs a saved interview) → U8b2b (repeat, finish on feedback, measure) → U8c1 (turn-taking and timing) → U8c2 (barge-in) → U8c3 (fallback); U8c was split on 2026-12-09. U8f was added and U8b split on 2026-12-07. **Changed 2026-12-06:** U7 is dropped, since the maintainer will not learn LangGraph in this project and the service already has a streamable turn, and ElevenLabs is out of this project (Deepgram only).
- Inside U3: U3a → U3b1 → U3b2 → U3c, in that order (U3b2 only needs U3a, but running it after U3b1 keeps each eval comparison to one cause). U4 can start after U3b1 (every prompt is a template); U8 waits for U3c (fallbacks in place, old layer gone).
- **Numbering changed on 2026-12-02.** Advanced RAG (hybrid search, reranking, query rewriting) was removed: the MVP ships on the current retrieval, improved by U5. The later slices moved up, so the old U7 (evaluators) is now U6, the old U8 (LangGraph) is now U7 and the old U9 (LiveKit) is now U8. Older feature docs (u3a, u3b2, u4) and eval notes still use the old numbers. U7's `search_notes` tool would have reused the current retriever (U7 was dropped on 2026-12-06). U5c and U6 moved after the MVP on 2026-12-06.
- **U5 is mostly eval and content work, plus a few small eval-gated code changes.** Its eval cases and notes can be drafted while you do U1 to U4.
- Inside U5, in order: U5a (measure) → U5n (make the notes help; needs U5a, whose blind ranking is its baseline) → U5d (focus the questions; needs U5n's decision and U5a's eval tooling) (U5c, eval-gated changes, moved after the MVP on 2026-12-06). **Changed 2026-12-06 (later):** to keep the MVP small, U5d's third step (one note per question for the follow-up decision and the feedback) moved to the post-MVP slice PM1, which now decides whether vector retrieval and new notes are worth it. **Changed 2026-12-06:** U5b (see and keep honest) is no longer a slice of its own. Its note checks became U5d's first step, since judging answers needs every note's Strong and Weak text; its report shares, test-log fix and "add notes" step moved into U5c (now after the MVP).
- U6 (evaluators) and U5c (eval-gated changes) moved after the MVP on 2026-12-06; see "After the MVP". U6 only needs U0, so it can start as soon as the maintainer's blind ranking becomes the bottleneck.

## Slices in detail

### U0: Baselines

**Goal:** Know where you stand before changing anything.

**Get the environment ready first:**
- Postgres with pgvector running (`docker compose up -d`: pgvector 0.8.7 on Postgres 18, host port 5433), `uv run alembic upgrade head`, the corpus ingested (`uv run python -m app.modules.interviews.tooling.ingest.interviews_knowledge_ingest`), and the `postgres`-marked tests passing with `TEST_POSTGRES_URL` set to a throwaway database.
- A model API key and Langfuse configured, so eval runs are traced and stored as experiments.
- The open first-path work either finished or written down as known gaps: the 8a corpus review, the interview-room backend review, and the unticked slices in the first path's Progress list.

**What you build:**
- Eval runs for the live prompts (`uv run python -m app.modules.interviews.tooling.evals.interviews_evals ...`), each with `--repeat 3` and the same `--model`:
  - `--task write`: interviewer_v4 (the JSON writer)
  - `--task stream`: interviewer_v5, with time to first token
  - `--task decide`: follow_up_decision_v1
  - `--task feedback`: feedback_score_v2 / feedback_write_v1
  - `--task retrieval`, then `--task generation --arms A,B,C,D,E` (arm A runs v5, B and C run v7, D and E run v8)
  - profile extraction: `uv run python -m app.modules.profile.tooling.profile_evals --repeat 3`
- **Routes with no eval of their own** today: the JSON notes and profile writers (v7_json, v8_json) and the job-description summary (v2). Try them through `--prompt` (the ablation flag); whatever can't run goes into the baselines as a known gap, so U3 knows it can't prove those unchanged.
- At least 3 live interviews, then `uv run python -m app.scripts.interview_report --last 3` for p50/p95 turn latency, time to first token and cost, and `uv run python -m app.scripts.usage_report` for tokens per question position.
- **Capture the live-interview numbers before U1.** `interview_report` reads `logs/app.log` in today's text format, so these numbers have to exist before U1 switches the log to JSON.
- **Claude writes the baselines from Langfuse.** Langfuse already stores every eval run with its scores, latency and cost, so you don't copy numbers by hand. Once the runs are done, ask Claude (using the langfuse skill and the keys in `.env`) to fill `docs/evals/baselines.md`. The file holds only what Langfuse can't give you:
  - which run is the official baseline for each eval: eval, Langfuse run name, score, noise margin (the spread across the 3 repeats), notes
  - the live-interview numbers from `interview_report` and `usage_report`, which come from your own log, not Langfuse
  - the cost of one full eval run, so you know what each later re-check costs (U3 alone re-runs the evals after each migration step)
- **Why keep a file at all:** Langfuse plans keep data for a limited time, and this path runs for months. Later slices ask Claude to compare a new run against the row in `baselines.md`, and that row still exists after Langfuse has deleted the original run.

**You learn:**
- that a refactor is only "safe" when the same evals give the same numbers afterwards
- how noisy your evals are between repeats (the margin a later change has to beat)

**Done when:**
- every later slice can point to a baseline row it compares against

### U1: structlog

**Goal:** Real structured logs instead of `event key=value` strings parsed back by `split_fields`.

**What the user sees:** Nothing. You get searchable JSON logs and a cleaner console.

**What you build:**
- **structlog configured in `app/core/logging.py`**: JSON lines to `logs/app.log`, the pretty console renderer in dev. The standard library's `logging` is routed through structlog, so existing `logger.info(...)` calls keep working during the move.
- **Context binding**: `request_id` (replaces `request_id_ctx` and `RequestIdFilter`), and `session` / `user` bound once per request or turn, not passed to every call. Built as one dict per request that the middleware creates, because FastAPI runs sync dependencies and endpoints in worker threads, each with a copy of the context; outside a request it falls back to `structlog.contextvars`.
- **A redaction processor**: masks keys such as `answer`, `resume`, `job_description`, `token`, `password`, `authorization` before any renderer runs. The "no PII in logs" rule becomes code. It matches key names only: a secret inside free text (a library's own message, an exception message) is not scanned.
- **Gradual conversion**: one module at a time to `log.info("llm_call", tokens=..., latency_ms=...)`; delete `split_fields` once nothing uses it.
- **Keep the interview report working**: `interviews_log.py` (behind `app.scripts.interview_report`) parses today's text log with `split_fields`. Teach it to read the JSON lines, and the old text lines in `logs/app.log.1` too, before the format changes.

**You learn:**
- processors as a pipeline (enrich → redact → render)
- why structured logs matter for aggregates (cost per interview, error rates) and not just for reading
- contextvars across `async` code and SSE generators

**Not included:** shipping logs to a hosted service.

**Done when:**
- a test logs an event with a PII key and the output doesn't contain the value
- every line in `logs/app.log` is valid JSON with `request_id`
- the console stays readable in dev
- `interview_report` gives the same numbers for an interview logged before the change and one logged after it

### U2: tenacity

**Goal:** Replace hand-written retry code with a standard library while keeping your rules: backoff with jitter, `Retry-After`, the turn's `Deadline`, and no retry after the first streamed chunk.

**What you build:**
- **Network retries**: `app/core/ai/retry.py` had three hand-written callers: `openai_compatible.py` (`complete` and `stream`, with `retry_delay`, no SDK), `google_embedder.py` (`embed`, its own loop) and `deepgram.py` (`run_with_retries`). All move to one `RetryPolicy` class on tenacity, which each adapter builds in its constructor: `retry_if_exception` for the retryable errors only (`LLMTimeoutError`, `LLMRateLimitError`, `LLMServerError`), `wait_random_exponential` (full jitter) raised to `LLMError.retry_after`, and a sync `call` plus an async `acall`. The policy holds configuration only; every call builds its own tenacity object (adapters serve concurrent requests).
- **A deadline stop**: `stop_after_attempt(n)` combined with a short stop on the adapter's own clock, so a retry never starts when the turn's budget can't fit the coming wait.
- **`before_sleep` logging** through structlog: `retry_wait` before each wait and `retry_giveup` with a reason (`max_attempts`, `deadline`, `not_retryable`), never the payload.
- **Reply retries, kept separate**: the 4 reply loops (decide, write, write stream, feedback turn) re-ask the model after malformed output. Decided: not tenacity (content retries have no backoff, no HTTP errors and are bounded by the turn's time), but one shared attempt iterator, `app/modules/interviews/ai/interviews_reply_attempts.py`, for the loop header; each loop keeps its own body.
- **Know what happens next**: in U3, LLM transport retries move to LangChain's `.with_retry()` (built on tenacity) and the SDKs' own `max_retries`. Tenacity stays for Deepgram (the REST speech flow) and possibly the reply loops. The U2 policy is what U3 copies, so it isn't wasted work.

**You learn:**
- transport retries vs. content retries (a 503 vs. invalid JSON)
- retry budgets: how 3 attempts at each of 3 layers become 27 calls
- why streams can only be retried before the first chunk

**Done when:**
- the existing `test_retry.py`, `test_openai_compatible*.py` and `test_deepgram.py` tests pass against the tenacity version (behavior unchanged)
- a test with a deadline that's almost over shows no new attempt starting
- the custom retry code is deleted

### U3: Migrate to LangChain + provider fallback chain

**Goal:** Replace the hand-built LLM layer (`LLMProvider`, `openai_compatible.py`, `json_reply.py`, `TracingProvider`, `FakeProvider`) with LangChain, one AI task at a time, without changing behavior. LangChain's `BaseChatModel` becomes the provider abstraction, and `.with_fallbacks()` delivers the fallback chain planned as Slice 10.

**What the user sees:** Nothing at first (the evals prove that). After the fallback chain: fewer errors when a provider has an outage.

**Where LangChain may live:** `app/core/ai/` (model factory, error mapping, deadline wrapper, callbacks) and the feature `ai/` folders (`interviews/ai/`, `profile/ai/`: chains, structured output). Routes, controllers, services and repositories never import LangChain; services keep calling the feature's `ai/` functions.

**Scope today:** 33 app files use `LLMProvider` / `LLMResult` / `ChatMessage`, 22 use the `LLMError` types, 20 test files depend on them, and `app/core/ai/` is about 2,000 lines.

**What maps to what:**

| Today | LangChain |
|---|---|
| `LLMProvider`, `openai_compatible.py`, `factory.build_provider` | `init_chat_model` / `ChatGoogleGenerativeAI`; the factory returns a `BaseChatModel` built from config |
| `ChatMessage`, `LLMResult` (usage, finish reason) | `SystemMessage` / `HumanMessage`, `AIMessage.usage_metadata` and `response_metadata` |
| `.md` prompts + `load_prompt` | `ChatPromptTemplate` built from the same `.md` files (U4 moves them to Langfuse) |
| `json_reply.py` + Pydantic checks | `.with_structured_output(Model)` (the attempt loop and safe fallback stay) |
| `TracingProvider` | Langfuse `CallbackHandler`; `Tracer` stays for scores, datasets, experiments and steps |
| `retry.py` / tenacity (U2) | `.with_retry()` for model calls, or keep tenacity; one owner, written down |
| Provider fallback (Slice 10) | `.with_fallbacks([...])` |
| `FakeProvider` | `GenericFakeChatModel` / `FakeListChatModel` |
| `Embedder` / `GoogleEmbedder` | LangChain `Embeddings` (`GoogleGenerativeAIEmbeddings`) |

**How LangChain covers the harder parts** (and the small piece of each that stays yours):
- **Errors: handled inside the chain.** `.with_retry(retry_if_exception_type=..., wait_exponential_jitter=True, stop_after_attempt=n)` (built on tenacity, so U2 carries over) and `.with_fallbacks(exceptions_to_handle=...)` deal with transient vendor errors, and the model's own `timeout` / `max_retries` cover the request itself. **Stays yours:** a thin `to_llm_error()` at the edge of `core/ai/` for errors that escape every retry and fallback, because SSE `error` events, HTTP 503s, retrieval degrade reasons and logs need one vendor-neutral category. Expect the five `LLMError` classes to shrink to the ones callers actually branch on.
- **The turn `Deadline`: model timeouts (U7's graph state was dropped on 2026-12-06).** U3 uses the per-model `timeout` plus `asyncio.timeout(deadline.remaining())` around each call, since LangChain has no "rest of this turn's budget". The deadline stays in these helpers; U8a's spike measures whether the voice turn needs to skip decide when time runs short.
- **`reasoning_effort`: declarative config instead of code.** LangChain doesn't unify it (`ChatOpenAI(reasoning_effort=...)`, the thinking settings on `ChatGoogleGenerativeAI`, ...). Build the model with `init_chat_model(..., configurable_fields=(...))` and set it per call with `.with_config(configurable={...})`; a small vendor → parameter table in config replaces the mapping code. (Alternative: Gemini through `ChatOpenAI` on Google's OpenAI-compatible endpoint, where `reasoning_effort` works as today, at the cost of skipping the native Gemini integration.)
- **Streaming rules: mostly built in.** On a stream, `.with_fallbacks()` only moves to the next model if the error comes before the first chunk; after that it raises. `.with_retry()` doesn't retry streams, and the SDK's `max_retries` retries the request before any token arrives. So "no retry or fallback after the first chunk" comes from LangChain, and the done-when tests prove it instead of trusting it. **Stays yours:** the "reset" on a rejected draft, because that's an interview rule (your check of the text), not plumbing.
- **Knowledge base: LangChain retrievers over your own tables.** LangChain is strong at *composing* retrieval (fusion, multi-query, reranking), weak at *owning* your schema. So the tables stay Alembic-made with UUIDv7 keys, and SQL stays in `KnowledgeRepository`. On top of it, `interviews/ai/` defines LangChain `BaseRetriever`s that return `Document`s; the service hands them the repository's search functions, so `ai/` never imports the repository. Not used: LangChain vector stores (`PGVector` / `PGVectorStore`); they bring their own engine and connections next to your session and transactions, and your role/level filters already fit the repository.
- **Ingestion: LangChain splitters where they fit.** `Document` and `MarkdownHeaderTextSplitter` can replace the section splitter in `interviews_knowledge_utils.py`. **Stays yours:** the note header (roles, levels, source), hash-based change detection and the corpus checks.
- **Speech: LiveKit, not LangChain.** LangChain has no STT/TTS pipeline. In U8, LiveKit Agents' Deepgram STT and TTS plugins take over the real-time path (no fallback adapters: Deepgram is the only speech vendor, dropped 2026-12-07), and a thin LLM node calls the interview service's voice turn (U7 was dropped). Until then, the current speech code stays; after U8 it's only needed for the pause-and-continue fallback flow.

**Split into four sub-slices.** U3 is too big for one spec, so it runs as U3a, U3b1, U3b2 and U3c, each with its own `/feature` → `/create-plan` → `/implement` → `/review-feature` cycle and its own `docs/features/<sub-slice>/` folder. Old and new layers live side by side until U3c, but never inside the same task (rule: one owner per concern). Each migration step is checked against the U0 evals before the next one starts.

**U3a: Foundation + first chains** (steps 1-3; needs U0, U2)
1. **Foundation**: dependencies (check Python 3.14 support), the chat model factory from config, `to_llm_error()`, the deadline wrapper, the Langfuse callback, the fake chat model and a contract test that every model the factory builds passes. Settle who owns LLM retries (`.with_retry()` or tenacity) and how `reasoning_effort` reaches Gemini, and confirm import paths and the streaming retry/fallback behavior in a spike (see "Check first").
2. **Job-description summary**: the simplest task (plain text), the first real chain `prompt | model`.
3. **Profile extraction**: the first `.with_structured_output`.

Done when: the JD summary and profile extraction run on LangChain and match U0 (the JD summary needs its own eval first, see `docs/evals/baselines.md`); a fake model's vendor rate-limit error arrives as your vendor-neutral rate-limit error; an almost-spent deadline cuts the call off; the U2 retry rules hold for the migrated tasks.

**U3b1: Interview calls** (steps 4-6; needs U3a)

Before step 4 (found in the U3b pre-check, 2026-11-27):
- A short `astream` spike: the whole-stream timeout through gRPC (the old layer bounded each read, gRPC takes one deadline for the call), usage and finish reason on the last chunk, how `after_output` gets set, and a real `DeadlineExceeded` (never observed yet).
- A stream-capable fake chat model (scripted chunks, an error before and after the first chunk). `FakeChatModel` only has `_generate`. The shared `llm` fixture in `tests/modules/interviews/conftest.py` (about 35 test files) moves onto it.
- An eval for the first-question JSON writers (`interviewer_v7_json`, `v8_json`), which have no baseline.
- A plan for `Interviewer`, which takes one `LLMProvider` for decide and write: the two layers may not mix inside one task, so the plan says how write, decide and write-stream move without a half-migrated turn.

4. **Write and write-stream**: `complete_chat` for write. `astream()` through an async helper built on `RetryPolicy.acall` (it already exists), which sets `after_output`; SSE events unchanged. The reset on a rejected draft stays yours.
5. **Decide**: `complete_structured` with a model-facing schema whose fields are all required (U3a: a schema with defaults sends no `required` list and the profile scores collapsed while the validity score stayed green), inside the existing attempt loop. `tests/core/ai/test_retry_budget.py` scripts an httpx transport against the old layer, so it is ported to the fake chat model with the same worst-case number.
6. **Feedback**: scoring with structured output (required fields) and writing. The reply parsers (`parse_score_reply`, `parse_write_reply`) stay as a second check, since they hold interview rules (quotes, lengths, template fallback).

With every step, the eval tooling (`interviews_evals.py`, `interviews_feedback_evals.py`) moves to the chat model with its task; until then it still measures the old layer. Run 3 repeats against `baselines.md` (it has 2, taken on a dirty tree, and decide and feedback are coarse: one decide case is 0.07).

Done when: write, write-stream, decide and feedback match U0 within the noise margin; SSE events are unchanged; a stream failing after its first chunk is never retried; the worst-case call budget (`tests/core/ai/test_retry_budget.py`) still holds on the LangChain path.

Result (implemented 2026-11-27, `docs/features/u3b1-interview-calls/`): all four calls run on the chat model, and `get_llm_provider` and the app's `LLMProvider` are gone from the app's wiring (the old classes stay for U3c to delete). Evals against the U3b1 baselines: write and generation no change; decide better (0.933 x 3 vs 0.800 / 0.867, the new decide baseline row); write-stream no change in quality and ~300-600 ms faster to the first token (native Gemini streaming); feedback no change, with Gemini taking the nested score schema. Comparison files: `docs/evals/u3b1-*-vs-baseline.md`. Reviewed (`/review-feature`) and committed.

**U3b2: Retrieval** (step 7; needs U3a, best after U3b1)

7. **Embeddings and retrieval**: spike first. Compare `GoogleGenerativeAIEmbeddings` vectors (`gemini-embedding-001`, 768 dimensions, `RETRIEVAL_QUERY` / `RETRIEVAL_DOCUMENT`, both set per call) with the stored ones. If they match, use it, with its errors mapped (it wraps them as `GoogleGenerativeAIError`, the Google error is `__cause__`) and retries owned by `RetryPolicy`. If not, a thin `Embeddings` adapter over `GoogleEmbedder`, with no re-embedding. Then the vector `BaseRetriever` over `KnowledgeRepository`; the time cap, degrade reasons, similarity floor and ranking merge stay in `RetrievalService`. `MarkdownHeaderTextSplitter` only if it reproduces today's chunks and hashes; it lives in `langchain-text-splitters`, which isn't installed, so it needs a dependency justification, and any chunk difference means re-embedding everything.

Done when: retrieval evals match U0 (recall@5, MRR); stored vectors and the model name are unchanged; the embedder call-count test in `test_retry_budget.py` is ported and still holds.

Result (implemented 2026-11-27, `docs/features/u3b2-retrieval/`): `GoogleGenerativeAIEmbeddings` was not used: it sends no per-call timeout (its `request_options` is never passed) and its Google client retries 503s on its own for up to 60 s, so the time cap and retry budget couldn't hold. Instead `GoogleEmbedder` became a LangChain `Embeddings` itself (same request code, so no spike and no port of the call-count test were needed; it still holds). The vector search runs through a `BaseRetriever` bound to the already-computed vector (`interviews_retrieve.py`), keeping one batched embed call. `MarkdownHeaderTextSplitter` reproduced all 75 chunks and hashes and was adopted (`langchain-text-splitters`, approved), for section text only: it drops empty sections and merges repeated headings, so the ingestion checks keep their own heading scan. Retrieval eval: no change (26 of 26 cases with the same notes, order and scores; recall@5 1.00, MRR 0.909), `docs/evals/u3b2-embeddings-vs-baseline.md`. Reviewed (`/review-feature low`, 2026-11-27): two should-fix findings on the splitter fixed (indented lines and heading-format mismatches are now refused); two nits left open (see the feature's `task.md`).

**U3c: Fallback chain + remove the old layer** (steps 8-9; needs U3b1 and U3b2)

8. **Fallback chain**: reuse the existing `LLM_PROVIDERS` list in `app/ai/ai_config.py` (already ordered, primary first) and its `LLM_<VENDOR>_*` blocks. Build the models in that order with `.with_fallbacks()`; switches happen only before the first streamed chunk, and the trace records which provider answered. **Then remove the question bank**, but only after the spec decides two things. First, what the candidate sees when every provider fails (most likely a clear, retryable error). Second, what replaces today's "`LLM_PROVIDERS` empty = LLM off, bank only" mode for local development and tests (most likely the fake chat model).
9. **Delete the old layer**: `LLMProvider`, `openai_compatible.py`, `json_reply.py`, `TracingProvider`, `FakeProvider`, once nothing imports them. Update `tests/test_layers.py` so only `core/ai` and feature `ai/` folders may import `langchain*`.

Done when: the first provider timing out makes the second answer and the log says which; a stream failing after its first chunk doesn't switch providers; the layer test fails on a LangChain import outside the AI folders; you can say "provider B scores N/M at X times the cost of A".

Result (built 2026-11-28, `docs/features/u3c-fallback-chain/`; write, stream, decide and feedback evals unchanged, `docs/evals/u3c-chain-vs-baseline.md`): the chain is an explicit loop over a `ChatChain` in the call helpers, not `.with_fallbacks()` (that skips the per-attempt timeout, token cap, error mapping, one Langfuse generation and the retry policy the helpers own). Only timeouts, 429s and 5xx switch provider; a bad key raises at once; an invalid reply stays in the attempt loop; a stream switches only before its first chunk; the turn deadline bounds the whole chain; the answering provider is in the result, the trace metadata and the `llm_call` log. `LLM_PROVIDERS` is required (no LLM-off mode), the question bank is gone, and a turn that cannot write (a failed decide included) ends in one retryable 503 `INTERVIEWER_UNAVAILABLE` with nothing saved. Old `bank` rows became `stored` by migration. The old layer is deleted (`LLMProvider`, `OpenAICompatibleProvider`, `TracingProvider`, `build_provider`, the `openai` dependency); `json_reply.py` stays in `core/ai` (the profile feature uses it), and `FakeProvider` moved to `tests/provider_fakes.py` until its 22 test files are ported to `FakeChatModel`. `tests/test_layers.py` now bans `langchain*` and vendor SDKs outside `core/ai` and feature `ai/` folders, and bans `utils/` importing `ai/`. No second real vendor was added, so "provider B scores N/M at X times the cost of A" waits for a later slice.

**You learn:**
- what LangChain's abstraction gives you and what it hides, compared with the layer you built
- Runnables and LCEL: composing `prompt | model | parser`, `.with_retry()`, `.with_fallbacks()`, callbacks
- the strangler pattern: migrating a live system one piece at a time behind evals
- the same prompt behaving differently across vendors

**Not included:** LangChain agents (U7, LangGraph, was dropped), LangChain vector stores, circuit breakers, routing by difficulty.

**Check first:** LangChain moves fast (in 1.x several retrievers and chains moved to `langchain-classic`). Confirm import paths and the streaming fallback/retry behavior above in the U3a step 1 spike, with tests.

**Done when (all of U3, after U3c):**
- every migrated task matches its U0 eval numbers within the noise margin
- a test where a fake model raises a vendor rate-limit error shows it arriving as your vendor-neutral rate-limit error
- a test with an almost-spent deadline shows the call cut off at the deadline
- a test where the first provider times out shows the second answering, and the log says which
- a stream that fails after its first chunk doesn't switch providers
- the layer test fails if a service, controller, route or repository imports LangChain
- you can say "provider B scores N/M at X times the cost of A"

### U4: Prompt templates + Langfuse Prompt Management

**Goal:** Prompts with checked variables, explicit message roles and versions you can see in every trace.

**What you build:**
- **Template contracts**: U3 already builds `ChatPromptTemplate`s from the `.md` files; now each one declares its input variables and a test fails on a missing or extra one. System message from the template, user content only ever as a **variable**.
- **Few-shot examples** as data (`FewShotChatMessagePromptTemplate`) where an eval shows they help.
- **Langfuse Prompt Management**: prompts stored with versions and labels (`production`, `staging`), fetched with a cache and a local-file fallback when Langfuse is down. Each generation is linked to the prompt version that produced it.
- **Migration**: the current `.md` files become the seed versions; `interviews_prompt_registry.py` points to Langfuse names and labels, and its `live` / `archived` statuses map to Langfuse labels.
- **One source of truth**: decide in the spec whether the repo files or Langfuse own the text. Recommended: the repo files are the source (reviewed in git); a sync script pushes them to Langfuse, the app reads Langfuse with the files as fallback, and a test fails if the two differ.
- **Guard the `production` label**: changing it changes what every interview sends, with no deploy. Until U6's regression gate exists (U6 is after the MVP), promote a version only after running its evals by hand and reading the result; after U6, the gate decides.

**You learn:**
- templates as contracts (inputs validated before the call)
- prompt deployment without a code deploy, and why that needs evals as a gate
- template injection: never build the template itself from user text; avoid Jinja on anything user-controlled

**Done when:**
- a test fails when a template variable is missing
- a trace in Langfuse shows the prompt name and version
- the app still starts and answers with Langfuse unreachable (local fallback)
- the interviewer evals match U0 after the migration

### U5: Improve the current RAG (targeted)

**Scope changed on 2026-12-02.** The MVP ships on the retrieval it has today: the SQL role and level filter, vector ranking, the 0.55 floor and the fail-soft fallbacks. Advanced RAG (hybrid search, reranking, query rewriting) is not part of this path. U5 is now mostly eval and content work, with a few small code changes that must each earn their place with a number.

**Goal:** Know that retrieval works on the queries production really sends, and that the notes make interviews better. Fix the gaps that evidence shows, and no others.

**Why not just double the corpus:** the eligible pool is 10 to 15 chunks per interview and top-k is 6, so retrieval returns 40% to 60% of the pool and recall@5 of 1.00 proves little. A bigger corpus would mainly serve advanced retrieval techniques this path doesn't include. The unknowns that matter for the MVP are different: do notes beat no notes, what do real queries look like, and where is the eval blind.

**What the user sees:** Interviews that are at least as well grounded as today, with evidence that the notes help.

**Split into sub-slices.** U5 mixes several kinds of work: measuring (eval data, no app code), deciding where the notes help (prompt and retrieval-count changes judged by a blind ranking), giving the notes a new job (judging answers, measured by the decide and feedback evals) and watching and tuning retrieval (each change judged by a number). They run as U5a, U5n and U5d, in that order (U5c moved after the MVP on 2026-12-06), each with its own `/feature` → `/create-plan` → `/implement` → `/review-feature` cycle and its own `docs/features/<sub-slice>/` folder, so every eval comparison has one cause. U5n was added on 2026-12-03, when U5a's blind ranking found the notes did not help; U5d was added on 2026-12-04, when U5n turned the notes off for every interview with a job description or a résumé; U5b was folded into U5d and U5c on 2026-12-06.

**U5a: Measure** (steps 1-3; needs U0, U3b2)
1. **A notes-vs-no-notes check.** Fill in a blind ranking sheet (`--task generation`, arm A against a notes arm, then `--task ranking`). The skill-coverage scores are noisy (0.18 to 0.28 between repeats of the same code) and can't answer this. If the notes don't win, fix the note content or how the prompt uses them before anything else in this slice.
2. **Fill the retrieval eval gaps** in `retrieval_eval_cases.json` (today 26 cases, only 23 of 75 chunks ever labelled, 22 cases with a single expected chunk):
   - intern cases (none today)
   - senior cases for frontend, fullstack, data and designer
   - mid cases for mobile and qa
   - hard negatives: similar topic, wrong role, wrong level
   - cases with more than one expected chunk
3. **Test the real query path.** Production embeds the LLM-written job-description summary (or the raw job description when there is no summary), but the cases are hand-written, clean texts. Add cases built from messy real postings (benefits, boilerplate) and from their summaries.

Run the retrieval eval on the new set and keep its threshold sweep output: U5c (after the MVP) reads it.

Done when (U5a):
- the notes-vs-no-notes result is recorded in the slice's learnings, with the decision it led to (settle first whether the notes arm is today's six-note prompt or something new)
- the eval covers every role at junior, mid and senior, plus intern, hard negatives and cases from messy postings and their summaries
- recall@k and MRR on the new set are recorded as the new retrieval baseline row in `docs/evals/baselines.md`, with the corpus fingerprint, and the threshold sweep is written down

**U5n: Make the notes help** (step 4; needs U5a)

U5a's blind ranking (2026-12-03, `docs/features/u5a-measure/learnings.md`) put the no-notes arm A first in 6 of 8 setups and the production notes arm C first in 1. Without notes, the model built questions from the job description and named its details. With notes, the questions drifted to the notes' general topics and lost the posting's specifics. The notes helped only where the job was broad (C won the senior DevOps setup by covering all four duties). They cost about 610 prompt tokens and 350 ms per call.

4. **Change how the interviewer prompt uses the notes, one change per run.** Ideas to try, each judged on its own:
   - the job description leads: the notes are framed as a check on level and coverage, not as topics to ask about
   - fewer notes: pass only the top few, or only notes above a higher similarity
   - no notes when the job description is long and specific; notes only when it is missing or vague (the near-empty and behavioural setups)
   - fix the note content itself if the drift comes from how the notes are written
   
   First, the maintainer ranks a **fresh** blind sheet themselves, so the starting verdict is a person's, not only Claude's. The U5a sheet can't be reused: its ranking output already shows each setup's arm order, so its labels are no longer blind. Run `--task generation --repeat 2` again with another `--seed` (real calls), rank the new `blind_ranking.md` without opening the key, then `--task ranking`.

Done when (U5n):
- a change is kept only if its blind ranking puts the notes arm first in strictly more setups than arm A (the U5a rule), with the rule metrics (skill coverage, valid replies, prompt tokens) reported next to it and at least 2 repeats
- every change tried has its result in the slice's learnings, and "none kept" is a valid end: then the decision is written down (turn the notes off for setups with a job description, or keep them for the cases where they won)
- a kept change gets a new generation baseline row in `docs/evals/baselines.md`

**U5n result (2026-12-04, `docs/features/u5n-notes-help/learnings.md`).** The maintainer ranked a fresh blind sheet of
19 setups grouped by input case (A, no notes, vs P, notes on). With a job description A won 5–2, and with a résumé only
A won 2–1, while with neither P won 3–2 (JD + résumé tied 1–1). The maintainer decided: **notes off whenever the
interview has a job description and/or a résumé, on (6) with neither**, because those inputs are there to focus the
interview and the notes pulled it away. Shipped as `RETRIEVAL_TOP_K_BY_INPUT` (jd 0, jd_resume 0, resume 0, neither 6);
those interviews skip retrieval entirely (`retrieval_skipped:notes_off`). The change runs (JD-leads prompts, 3 notes,
no notes with a JD) were skipped, since none could change the decision. New generation baseline rows: the U5n rows in
`docs/evals/baselines.md`. What this means for U5c (after the MVP): production notes now come only from filter mode (neither has no
query), so the filter-mode item below matters most, and vector-mode changes only pay off if notes return (PM1, after the MVP).

**U5d: Focus the questions** (steps 5-6; needs U5n; added 2026-12-04, trimmed for the MVP on 2026-12-06)

U5n showed that, when writing questions, the notes compete with the job description and the résumé, which are there to
focus the interview. U5d makes the question topics follow the candidate's inputs more deliberately, and gets the notes
ready to serve as rubrics later. The principle for every input case: what the candidate gave decides what to ask; the
notes only suggest topics with neither input (unchanged from U5n). Giving the notes to the parts that judge answers was
step 7; it moved to the post-MVP slice PM1 (see "After the MVP"), because it needs a migration, a background lookup and
new eval sets, too much for the MVP. Until PM1, notes stay as U5n shipped them. Spec and plan:
`docs/features/u5d-focus-and-judge/`.

5. **Notes ready to judge with** (plain code and docs, from the former U5b; no eval needed):
   - warn at ingest when a section has no Strong answer, no Weak answer, or more than one of either (looks like two
     ideas): judging an answer later needs both
   - fix the stale commands in `docs/features/knowledge-base-rag/note-guide.md` (the ingest module moved to
     `tooling.ingest`, and `parse_note` now takes the splitter)
6. **A topic order per input case** (an interviewer prompt change, judged by a blind ranking against U5n's rows):
   - JD + résumé: skills both name first (verify the claim at the job's level), then skills the JD needs that the résumé
     doesn't show (probe the gap), then standout résumé experience relevant to the role
   - JD only: the JD's must-haves, one per question, then its nice-to-haves, then the role's core competencies
   - résumé only: skills used in real roles or projects (verify depth), then listed skills with no project behind them,
     then the role's core competencies the résumé doesn't show
   - neither: unchanged (role and level; the notes suggest topics)

Done when (U5d), all met on 2026-12-06:
- ingest warns about sections that can't serve as a rubric, and the note guide's commands run as written
- the topic order is kept only if the blind ranking puts it first in strictly more setups than U5n's shipped behaviour,
  per input case; the result has its comparison file and, for each kept case, a baseline row

Result (`docs/features/u5d-focus-and-judge/`; comparison `docs/evals/u5d-topic-order-vs-baseline.md`):
- Part 1 done: ingest warns about sections without a Strong or a Weak answer (30 of 75 shipped sections do; fixing them is PM1 note work).
- Part 2: arms S (U5n as shipped) and O (topic order) on 14 setups, 2 repeats, blind ranking by the maintainer. JD only: S 5, O 3, so v11 is not kept. JD + résumé and résumé only share v12 and were decided together: O 3, S 2, not behind in either, so v12 ships (`PROFILE_TOKEN_ALLOWANCE` went to 1,300 for v12's longer prompt). The résumé verdict is thin and a larger setup set would settle it.

**Feedback grounded in the notes** (once a candidate follow-up slice outside U5) was part of U5d's step 7 and is now in PM1.

**You learn:**
- that an eval has to measure the path production takes, and what a too-easy eval hides
- how to tell whether retrieval helps generation, not just whether it ranks well
- data quality, coverage analysis and the trade-offs of synthetic data
- reading production behaviour from outcome codes and score distributions

**Not included:** hybrid search, reranking and query rewriting, and growing the corpus for its own sake.

**Done when:** U5a, U5n and U5d are each done (their lists above). U5c moved after the MVP on 2026-12-06.

### U7: LangGraph turn graph + tool use (dropped on 2026-12-06)

Dropped for this project: the maintainer will not learn LangGraph here, and U8 doesn't need it. The service already has a streamable turn (`InterviewsAnswerService.stream_answer` yields typed events and saves once at the end), so the LiveKit agent calls a voice turn in the service instead of a graph. Lost with it: the deadline routing inside a graph, tool use (`search_notes`, `get_rubric`) and the tools-vs-pipeline comparison. Pick U7 up again only if one of those is wanted.

### U8: LiveKit real-time interview (Deepgram)

**Goal:** A real conversation instead of record → upload → wait → listen. The candidate speaks, the interviewer answers within about a second, and either side can interrupt.

**What the user sees:** A live voice interview that feels like a call.

**Split into sub-slices (added on 2026-12-06).** U8 is the biggest change, so it runs as U8a, U8b1, U8f, U8b2 and U8c, in that order, each with its own `/feature` → `/create-plan` → `/implement` → `/review-feature` cycle and its own `docs/features/<sub-slice>/` folder. U8f (the live call screen, added 2026-12-07) has its code in `cuewise-fe` and its docs here. U8a is a spike with no product code: its numbers decide the design of the others. U8 needs U3c only; U7 (LangGraph) was dropped.

**Decide in the spec first:**
- **LiveKit Cloud or self-hosted** LiveKit server (Cloud is simpler to start; self-hosting is more DevOps to learn), with its URL and keys from config.
- **Where the agent lives**: decided 2026-12-07, `app/modules/interviews/agent/` (see "Decided for U8b1 and U8b2").
- **The client side**: the Next.js app needs the LiveKit client SDK, a room UI and microphone handling. That's its own frontend plan, and U8b2 can't run live without it. It is the sub-slice U8f (added 2026-12-07).
- **Privacy**: live audio now streams to Deepgram for the whole call, and the interviewer's text goes to Deepgram for speech. Decided 2026-12-07: `mip_opt_out=true` (see "Decided for U8b1 and U8b2").
- **Speech vendor**: Deepgram only, for both STT and TTS (Aura). ElevenLabs is out of this project; the maintainer will explore it elsewhere.

**The turn, without U7.** `InterviewsAnswerService.stream_answer` already yields typed events (`PhaseChanged`, `ActionKnown`, `ReactionChosen`, `Delta`, `Reset`, `Settled`) and ends with exactly one `TurnSaved` or `TurnFailed`, with one save at the end. The agent calls a voice turn built on it, in the service; the agent file stays a thin adapter. Voice needs three things the text path doesn't have:
- **No speech before the write is accepted.** A rejected draft is retracted with `Reset` in the text UI; audio already played can't be retracted.
- **A partial save on barge-in.** Today a cancelled stream saves nothing; on the voice path an interrupted interviewer turn is saved as partial. **Changed 2026-12-09 (`/slice U8c`):** the voice turn saves the question before speaking it, so nothing unsaved is left to keep; U8c2 counts interrupted questions instead, and the rule stays.
- **A turn context outside an HTTP request**: the agent has no request, so no `Depends` wiring and no per-request database session. The `TurnContext` is built by `AnswerService.prepare_answer(user, session_id, AnswerIn)`, which needs the `User` row and a database session (`SessionLocal()` works outside a request, as the eval and ingest tools show; the session is synchronous).

**U8a: Spike** (no product code; needs U3c)
- **A minimal LiveKit agent** with streaming Deepgram STT, your LLM and Deepgram Aura TTS, measuring end-to-end latency before touching the real pipeline.
- **Can the agent call the turn?** Iterate `stream_answer` from the agent, and find out how it builds the `AnswerService` and its `TurnContext` outside a request (who owns the database session, and keeping its blocking calls off the agent's event loop).
- **What decide costs.** Measure what the decide call adds before the first audio, and how long the text must be held back so that a `Reset` can never follow speech. Today `Reset` fires only after the whole draft is parsed and checked (or on a model error mid-stream), so the hold-back is the full write time: measure that. Checking the first sentence early so speech can start sooner is an idea for U8b, not a spike step. Decide from the numbers whether the voice turn skips decide or runs it in parallel.

Decided for U8a (2026-12-06):
- **LiveKit Cloud** (free tier; URL and keys from config), for the spike and U8b. Self-hosting is not part of the MVP.
- **Spike code in `spikes/u8a/`**, outside `app/`: not tested, not layer-checked, kept as a reference for U8b and deleted when U8b lands. It is the only place outside `app/ai` allowed to import LiveKit or LangChain, and only until then.
- **Latency target: p50 ≤ 1.5 s** from the end of the candidate's speech to the first interviewer audio.
- **New dependency:** `livekit-agents[deepgram]` (1.9.1 supports Python 3.10 to 3.15, so 3.14 is fine); the spec says what it brings in and its weight.
- **Still to check in the spec:** what Deepgram keeps from live audio and from text sent for speech (privacy); no raw transcripts in logs.

Done when (U8a):
- over at least 20 turns, written to `docs/features/u8a-livekit-spike/learnings.md`: p50 and p90 for end-to-end latency, the decide cost and the full-write (hold-back) time, each against the 1.5 s target
- the agent has run one real `stream_answer` turn with an `AnswerService` built outside a request, and the learnings say how
- the voice-turn design for U8b (skip decide, or run it in parallel, and the hold-back rule) is decided from those numbers and written in the learnings

Not included (U8a): product code in `app/`, the client screen, the token route, saving turns from the agent, barge-in and turn-taking tuning, LiveKit's fallback adapters, cost per minute (U8b).

**Changed 2026-12-07 (`/slice U8b`):** U8b is split into U8b1 (the token route, small, so U8f builds against the real route) and U8b2 (the agent and the voice turn). Order: U8b1 → U8f → U8b2 → U8c. LiveKit's fallback adapters are dropped: with Deepgram as the only speech vendor they have nothing to fall back to.

**Decided for U8b1 and U8b2 (2026-12-07, with the maintainer):**
- **Room and identity**: the room name is the interview session's UUID and the token identity is the user's UUID. The agent loads the session from the room name and answers only if the joined participant is that session's owner; it never trusts metadata the client sends.
- **Token minting**: `livekit-api` (LiveKit's server SDK, already a dependency of `livekit-agents`), not a hand-built JWT.
- **Where the agent lives**: `app/modules/interviews/agent/`, a new entry point at the route level: it calls services, never repositories, and builds its own database session per turn as U8a did. The Deepgram LiveKit plugins are built by a factory in `app/ai/speech/`, so the vendor SDK stays in `app/ai`. `tests/test_layers.py` learns the new folder. Started with one `uv run` command. When it lands, `spikes/u8a/` is deleted and `livekit-agents[deepgram]` moves from the `spike` group to the main dependencies.
- **The instant acknowledgement**: a short neutral line from a new small pool (for example "Okay, thanks."), spoken as soon as the turn starts and **not saved**. It is needed because the saved reaction (`choose_reaction`) is picked only for a next question or a completion, and a follow-up gets none, which is known only after decide. The saved turn stays the same as the text path: the usual reaction, if any, and the question are spoken after `TurnSaved`.
- **Outage (EC8)**: if Deepgram or the LLM drops mid-call, the agent speaks a fixed line if it can and leaves the room. Nothing partial is saved and the interview stays on the same question. The old voice flow as the fallback stays in U8c.
- **Privacy**: `mip_opt_out=true` on Deepgram STT and TTS, so live interview audio and text are not kept for Deepgram's model training. The spec checks what it costs. No raw transcripts in logs.

**U8b1: Live token route** (needs U8a)
- **Token issuing in FastAPI**: an authenticated, rate-limited route (route → controller → service) that checks session ownership and returns `{url, token, room, expires_at}`: a short-lived LiveKit access token that can join only that session's room. The exact path and fields are fixed in the spec (`docs/features/u8b1-live-token-route/spec.md`); U8f builds against them.
- **Config**: LiveKit URL, key and secret from config (`SecretStr`), with `.env.example` kept in step.

Done when (U8b1):
- a test shows the owner gets a token whose grant names only their session's room, with identity = their user id and a short expiry
- tests show another user's session, an unknown session and a missing login are each refused, with the project's structured errors
- the response shape is written in the spec, so U8f can build against it

Not included (U8b1): the agent, any audio, the client screen (U8f).

**U8b2: A live interview end to end** (needs U8b1, and U8f for the live run; runs as U8b2a then U8b2b)

**Goal:** the candidate joins from the U8f screen, a real interviewer agent runs the whole interview by voice through the same services as the text turn, every turn is saved, and the end of the call lands on that interview's feedback.

**Decided for U8b2 (2026-12-07, `/slice U8b2`; the maintainer's defaults, open to change at spec review):**
- **Dispatch**: explicit only. The live-token service dispatches the agent into the room at each join, through a new method on the realtime contract (`app/ai/realtime/`, LiveKit API client in `realtime_livekit.py`; `LiveService` calls it). A failed dispatch answers 503 like a failed token. The token's own `RoomAgentDispatch` in its room configuration is removed, so a first join never starts two agents. The worker leaves at once if another interviewer agent is already in the room, and leaves if the owner has not joined within a short wait. To check in the spec (only the installed SDK source was read, not the docs): what happens to a dispatch after its job ends, and whether `create_dispatch` creates a missing room. `issue_token` is sync in the threadpool and the dispatch client is async: the spec says how they meet.
- **How the worker reaches the services**: direct calls in the same codebase (as U8a did), no HTTP. One synchronous database session per turn from `SessionLocal()`, its blocking calls off the agent's event loop (`anyio.to_thread`). Started with one `uv run` command; where it is hosted after the MVP is not part of U8b2.
- **Vendor imports in `agent/`**: the agent folder may import the LiveKit Agents framework (it is the worker), never a Deepgram plugin, LangChain or a repository; the plugins come from the `app/ai/speech/` factory. `tests/test_layers.py` encodes exactly that.
- **End of the interview**: when `TurnSaved` shows the session completed, the agent speaks the closing text, waits for it to finish playing, and leaves the room. The client, seeing the agent leave without the candidate pressing Leave, reads the interview (`GET /interviews/{id}`): completed → that interview's feedback; still in progress → U8f's "call ended, rejoin" message. The database is the only source of truth: no new event channel, no end route. A small change in `cuewise-fe` (`LiveCall.tsx`, `ActiveInterview.tsx`); whether U8f's screen already notices the agent leaving is checked in the plan.
- **Leave**: stays a pause, as in the text flow; the interview stays in progress and can be resumed. No "end the interview early" route.
- **Answer-gathering silence**: one fixed starting value in config, in the 1.5 to 2.5 s range (an estimate, not measured); U8c tunes it in hands-on tests.
- **Screen during the acknowledgement**: no new client work; U8f's captions and status line already show both speakers.
- **Tests**: the agent and the voice turn are unit-tested with fakes (speech, LLM, room participants). The live run, the latency numbers and the cost are the maintainer's, since a browser driven by Claude cannot speak.

**Split into U8b2a and U8b2b (2026-12-07, the maintainer):** the slice grew too big for one cycle. U8b2a makes the agent run and save a whole interview; U8b2b adds the repeat request, ends the call on the feedback page, and measures. The decisions above hold for both. Each has its own `docs/features/<sub-slice>/` folder.

**U8b2a: The agent runs a saved interview** (needs U8b1, and U8f for the live run)
- **A voice-turn function in the service**, built on `stream_answer`: no speech of model-written text before the write is accepted (`TurnSaved`), every other rule unchanged. **U8a decided (2026-12-06):** decide stays in sequence; the turn starts with the instant acknowledgement above (first audio near 1.1 s, an estimate), then the saved reaction and question are spoken (about 1.8 s after the turn starts). The SSE route keeps its current turn.
- **An agent worker** in `app/modules/interviews/agent/` that joins the interview's room, checks the participant against the session owner, and whose LLM node only calls the voice turn. **U8f found (2026-12-07):** the token's agent dispatch only applies when the room is created, so a candidate who leaves and rejoins within minutes gets no agent; the worker is dispatched explicitly (decided above: at every join, by the live-token service). Explicit dispatch is here, not in U8b2b, because every rejoin during development needs it.
- **Speech through LiveKit plugins**: Deepgram STT and TTS as LiveKit plugins, with `mip_opt_out`. These replace the REST speech adapters on the real-time path.
- **Answer gathering**: what the candidate says is collected into one answer and submitted only after a longer silence (end of answer), not at every pause. Speech while the interviewer is talking stops its voice and keeps listening; it never submits an answer or moves the interview on. Found in the U8a Run B hands-on test (2026-12-07): every utterance was saved as a full answer, so a pause or an interruption skipped to the next question. Here, not in U8b2b, because without it the live run skips questions.
- **Persistence**: transcripts and turns saved through the same services as today, so feedback and reports keep working.
- **Outage (EC8)** as decided above, and the cleanup: `spikes/u8a/` deleted, `livekit-agents[deepgram]` in the main dependencies.

Done when (U8b2a):
- a live interview runs start to finish through the U8f screen and is saved like a normal one: its feedback and the interview report work on it (opened by hand; landing there from the call is U8b2b)
- a test with a failing speech or LLM fake shows the fixed line, the agent leaving, and nothing saved (EC8)
- the agent refuses a participant who is not the session's owner (test)
- a test shows two utterances split by a short pause are saved as one answer
- a test shows speech during the interviewer's turn stops the audio and saves no answer (the interview stays on the same question)
- a candidate who leaves and rejoins an open room within minutes gets the agent again, checked live; a test shows the token service dispatches at every join and answers 503 when the dispatch fails, and the token no longer carries a room-configuration dispatch
- a test shows the worker leaves a room that already has an interviewer agent
- `tests/test_layers.py` covers `app/modules/interviews/agent/` (services only, no repositories, no Deepgram plugin or LangChain import); `spikes/u8a/` is deleted and `livekit-agents[deepgram]` is in the main dependencies

Not included (U8b2a): the repeat request, the call ending on the feedback page (the agent still speaks the closing text after the last turn), per-turn latency stages, cost per minute and the free-tier check (all U8b2b), and everything in U8b2's list below.

**U8b2b: Repeat, finish on feedback, measure** (needs U8b2a)

**Goal:** a finished live interview lands the candidate on its feedback page, "can you repeat that?" repeats the question instead of being saved as an answer, leaving the call raises no client error and starts no spare agent, and the voice turn's latency and cost are measured against U8a Run B.

**Decided for U8b2b (2026-12-08, `/slice U8b2b`; the maintainer's defaults, open to change at spec review):**
- **The agent leaves only after the running turn is saved**, on every path that leaves the room on its own (completion and the EC8 outage), like the drain on Leave. Reason: the client now reads the interview when the agent leaves, so the save must land first; today the outage path leaves before a running turn is saved (U8b2a learnings, section 9).
- **Candidate leaves during the closing text**: an ordinary Leave. The interview is already `completed`, and the interview page offers feedback (U8f rule); no extra work.
- **Repeat phrases and the lead-in line** are data in `app/modules/interviews/constants/`, English only. A repeat said inside the early-speech window is dropped like any other speech there (U8b2a rule wins).
- **Latency method**: the same stages and the same setup as U8a Run B (same LLM model, a job-description-only interview, headphones), so the numbers compare. The worker writes one timing record per turn with numbers only (stage timestamps and durations, no transcript); a small summary step gives p50 and p90. The worker runs at INFO, because LiveKit's DEBUG logs print transcripts (`lk.pii.*`).
- **Cost per minute**: usage counts (STT audio seconds, TTS characters, LLM tokens, LiveKit agent and connection minutes) times each vendor's list price, with the date the prices were read. Free tier: LiveKit Cloud's plan limits only, read from the LiveKit docs.
- **Client fixes in `cuewise-fe`** (added 2026-12-08, the maintainer): the transcription reader catches the `DataStreamError` thrown when the room disconnects mid-line, and the call screen asks for one token per join, so no spare agent is dispatched (U8b2a review finding R1). Both sit in the files this slice already changes, and the spare agent would distort the cost numbers.

- **Repeat request** (decided 2026-12-07, with the maintainer): today "can you repeat that?" would be saved as an answer and the interview would move on, because the turn has no repeat action and the write step rejects a repeated question (`InvalidReplyError("repeat")`). The voice-turn function checks the gathered text before `stream_answer`: a short utterance (about 8 words or fewer, after lowercasing and stripping punctuation) that matches a phrase list kept as data yields a new `RepeatRequested(question_text)` event. The agent speaks the current question again **word for word** as saved (a follow-up repeats the follow-up), with at most a fixed lead-in line. No LLM call, nothing saved, the interview stays on the same question; only a count is logged, never the text. A longer utterance goes to decide as an answer, even if it contains "repeat".
- **End of the interview** as decided above: the agent leaves after the closing text; the `cuewise-fe` call screen reads the interview and opens its feedback, or shows the rejoin message.
- **Observability**: per-turn latency broken down (end-of-turn wait → STT final → decide → write → save → first audio byte), which also answers what U8a's ~870 ms outside our stages is made of; plus cost per minute across STT, LLM and TTS.
- **Baseline**: U8a Run B (end to end p50 3410 ms / p90 5301 ms, full hold-back) in `docs/features/u8a-livekit-spike/learnings.md`. No eval run: the prompts and the text turn don't change. If they do, run the interviewer evals against `docs/evals/baselines.md`.

Done when (U8b2b):
- finishing a live interview lands the candidate on that interview's feedback (moved here from U8f on 2026-12-07)
- a test shows the agent leaves after the turn that completes the interview (closing text spoken first), and a client test shows an agent that leaves on its own leads to the feedback page when the interview is completed and to the rejoin message when it is not
- tests show a short repeat phrase makes the agent speak the current question word for word, with no LLM call and nothing saved; the same after a follow-up (it repeats the follow-up); and a long answer that contains "repeat" goes to decide as a normal answer
- over at least 20 uninterrupted turns, written to the slice's learnings: p50 and p90 of first audio (the acknowledgement) and of question audio, each against U8a Run B, with the stage breakdown. Target: acknowledgement p50 ≤ 1.5 s. If it is missed, the number and its cause are written down and tuning moves to U8c; it does not block the slice
- cost per conversation minute (STT, LLM, TTS) is written in the learnings
- the LiveKit Cloud free-tier limits are checked and written in the learnings
- a test shows the agent, on the outage path during a turn, leaves only after that turn's save finished
- client tests show leaving while the agent speaks raises no `DataStreamError`, and one join makes exactly one token request; the live run's worker log shows no spare agent (`live_agent_left other_interviewer`) on a normal join

Not included (U8b2b): tuning a missed latency target (U8c), a new end-of-interview event channel or an end route (the database decides), the Deepgram and Gemini free tiers, logging any transcript text, and the U8c items in the list below.

Not included (U8b2, both parts): barge-in and turn-taking tuning (U8c), the old voice flow as the fallback (U8c), LiveKit's fallback adapters, speaking from the first checked sentence, letting write start before decide ends, self-hosting LiveKit, a second speech vendor, rewording a repeated question, clarification requests ("what do you mean by...?"; after the MVP since 2026-12-09) and "wait, give me a moment" (U8c1; a plain repeat request is in U8b2b since 2026-12-07), an "end the interview early" route, hosting the worker anywhere but a local `uv run` command, the U8f leftovers (mic unplug, headphones check in a quiet room: U8c).

**Changed 2026-12-08 (`/slice U8b2b`):** added U8b2b's goal, its "Decided for U8b2b" list (leave after the save, Leave during the closing text, repeat phrases as data, latency and cost method), the two `cuewise-fe` fixes from the U8b2a live run, Done-when items for them and the outage ordering, and its own Not included.

**Changed 2026-12-07 (`/slice U8b2`):** added the goal and the "Decided for U8b2" list (dispatch, how the worker reaches services, imports in `agent/`, end of the interview, Leave, silence default, tests), and Done-when items for dispatch, completion, a second agent and the layer test. Then split into U8b2a and U8b2b (same day).

**U8f: Live call screen** (needs U8b1; added 2026-12-07)
- **Where it lives**: the code is in `cuewise-fe` (Next.js, `src/modules/interviews/`); the slice docs stay in `cuewise-be/docs/features/u8f-*/` like every other slice, so the tracker can read them.
- **Joining**: a "Join live" button in the interview lobby (`InterviewLobby`), next to Join, on a session the setup form already created (the token route needs one in progress). It asks the U8b1 token route for a short-lived LiveKit token through the existing httpOnly-cookie auth (the BFF forwarder turns the cookie into the Bearer header), then joins that room. The token is never stored in `localStorage` or any other browser storage.
- **Microphone**: permission asked on join, with the browser's echo cancellation on.
- **What the candidate sees**: the interviewer's state (listening, thinking, speaking) with a simple audio visualizer, live captions from LiveKit's transcription stream (the saved turns still come from the backend), and a "Leave" button.
- **Errors**: microphone denied or missing, token refused (not found, not in progress, too many requests, live voice unavailable), the room dropping and "joined from another tab" each show a clear message with a way to try again.
- **Before U8b2**: the token comes from the real U8b1 route; until U8b2's agent exists, develop against the U8a spike agent in Run A (no interview needed) joined to the same room.
- **Helps an open U8a question**: a short hands-on check with and without headphones, to learn whether the interrupted-turn flags (60 to 67% of spike turns) came from speaker echo.

**Decided for U8f (2026-12-07, `/slice U8f`, with the maintainer):**
- **Entry**: the lobby, a second button next to Join. The text and voice flows stay untouched; no switch inside the room.
- **Libraries**: `livekit-client` and `@livekit/components-react` (agent state, captions and the visualizer ready-made, so the frontend stays thin). The LiveKit imports are confined to one container, which hands plain props (state, caption lines, level) to presentational components, as `ActiveInterview` does for the recorder. Justified in the spec: what it replaces (hand-written agent-state, captions and visualizer code), its weight, and the React 19.3 / Next 16 support (components-react 2.9.26 lists react >=18 and livekit-client ^2.20.1; livekit-client is 2.26.2 on 2026-12-07).
- **Token handling**: a new token for every join and every retry, fetched through the usual service → query path as a mutation (never cached or persisted). The 10-minute life only governs joining, so a dropped call that must fully reconnect asks again.
- **Leave**: disconnects the call and returns to the interview page, the same way "End interview" works today (client-side end, the session stays in progress). Feedback is offered only once the interview is `completed` (the feedback route answers 409 before that). The "leave and land on feedback" check moves to U8b2, the slice that completes interviews.
- **Page lifecycle**: with `cacheComponents` a page left behind is hidden, not unmounted, so the call is disconnected and its state reset in a layout-effect cleanup.
- **Dev agent**: since U8b2a the real worker is the dev agent: `uv run python -m app.modules.interviews.agent.interviews_agent_main dev`. It registers under `LIVEKIT_AGENT_NAME` in the app's `.env` (the API dispatches by that name, so they match by construction). The U8a spike agent this line used to describe was deleted in U8b2a.
- **Tests**: the call's rules are a pure reducer with injected collaborators (a fake LiveKit port), like the interview room's, with unit tests for the state changes and the error mapping. The live run is hands-on.
- **Carry-over from U8b1** (`docs/features/u8b1-live-token-route/learnings.md`, section 9), verified in this slice's live run because only LiveKit's server can answer: a second token for the same identity disconnects the first (EC9); a join with an expired token is refused (EC10); a token cannot join another room (EC11); a connected call outlives the token's 10 minutes; whether the agent is dispatched again when a candidate rejoins an open room (EC13).

Done when (U8f):
- from the lobby, a user can join a live call on an in-progress interview, talk with the spike agent, leave, and be back on the interview page with the call disconnected and the interview still in progress
- microphone denied or missing, token refused, room dropped and "joined from another tab" each show a clear message and a way to try again, instead of a blank or stuck screen
- the token comes through the cookie-authenticated route and is never written to browser storage (a test checks the storage calls)
- unit tests cover the call reducer and the error mapping; `npm test`, `npm run lint` and `npm run build` pass in `cuewise-fe`
- the learnings record, for each carry-over item above, what LiveKit did (pass or fail, with the observed behaviour); the EC13 result says whether U8b2 needs another way to dispatch the agent
- the headphones check: 10 turns with headphones and 10 on speakers with the spike agent's recorder, and the share of turns flagged interrupted for each written next to U8a's 60 to 67%

Not included (U8f): barge-in UI and the old voice flow as fallback (U8c), landing on feedback after a call (U8b2), saving captions or transcripts from the client, video, mobile, a second speech vendor.

**Changed 2026-12-07 (`/slice U8f`):** the entry moved from "the interview page" to the lobby's second button; "Leave opens the feedback" became "Leave returns to the interview page", because feedback needs a completed interview and nothing completes one from a call until U8b2 (that check moved to U8b2's Done when); the libraries are settled; U8b1's LiveKit-side checks (EC9, EC10, EC11, EC13, token life vs a connected call) were added as carry-over; the headphones check got a threshold (10 turns each). U8b1's Progress line was ticked (it was done 2026-12-07).

**U8c: Real-time behaviour** (needs U8b2; runs as U8c1, U8c2 and U8c3, in that order)

**Goal:** the live interview behaves like a real call: a candidate who pauses to think is not cut off, the acknowledgement comes as soon as the answer has really ended, speaking over the interviewer stops it, and when the live call can't run the candidate continues the same interview in the old voice flow.

**Changed 2026-12-09 (`/slice U8c`, with the maintainer):** split into U8c1 (turn-taking and timing), U8c2 (barge-in) and U8c3 (fallback), each with its own `docs/features/<sub-slice>/` folder. Found in the code: barge-in already stops the interviewer (U8b2a: `Played.interrupted`, speech over the question becomes the start of the next answer), and the question is saved at `TurnSaved` **before** it is spoken, so there is no unsaved interviewer text to keep. "Saves the partial text" became a count of interrupted questions (no migration), and the "a cancelled turn saves nothing" rule does not change. The app is used **with headphones**: no echo handling of our own and no speaker half of the headphones check. Clarification requests ("what do you mean by...?") moved after the MVP (they need an LLM to tell them from an answer); repeat phrasings the list misses are added to the phrase list from real calls, no LLM classifier. R1 of U8b2b (20 measured turns, a leave mid-line with the console open) and the Windows resampler crash stay with U8b2b.

**Decided for U8c (2026-12-09; the maintainer's answers, plus defaults open to change at spec review):**
- **No cut-offs win over the 1.5 s target.** U8c1 tunes for zero cut-off thinking pauses in the hands-on test. The 1.5 s acknowledgement target is then measured from the moment the agent decides the answer has ended (submit to acknowledgement audio, 193 ms in U8b2b), and the speech-end number is written next to it; it does not block the slice.
- **A repeat request said while the question is still playing is ignored** (dropped and counted, never queued). **Changed 2026-12-09 (`/feature U8c1`):** speaking over the question already stops it, so ignoring would leave half a question; instead the question restarts from the start, once, and never queues.
- **Headphones are required**: the call screen says so before joining (`cuewise-fe`), and `LIVE_AGENT_INTERRUPTION_MIN_WORDS` stays a noise guard, not an echo fix.
- **Barge-in record**: a count of interrupted questions per call in the worker log and the live summary (the interrupted share), never text and no database change.
- **"Wait" and "give me a moment"** (default): a short phrase list kept as data in `app/modules/interviews/constants/`, like the repeat phrases; matching speech is not part of the answer and gives the candidate a longer wait before the answer is submitted. No LLM call.
- **A mic that goes silent without its track ending** (default): not handled in the MVP. The agent keeps listening, and the candidate can Leave and rejoin. U8f's "nothing noticed" is the accepted behaviour.
- **Fallback trigger** (default): client-side only, no health-check route. When the live call can't start or ends on an outage (live voice unavailable 503, the agent not arriving within U8f's 15 s, the EC8 leave on an interview still in progress), the call screen offers the existing voice flow on the same interview.
- **Look up before building**: LiveKit's end-of-turn and endpointing options in the installed SDK (1.9.1, `voice/turn.py`), not from memory; the spec says whether the agent's own silence timer stays or LiveKit's end-of-turn decides.

**U8c1: Turn-taking and timing** (needs U8b2)
- **End of an answer**: tune U8b2's answer gathering (`LIVE_AGENT_ANSWER_SILENCE_SECONDS`, today 2.0 s, and LiveKit's end-of-turn model) so a thinking pause is not the end of an answer; the "wait" phrases above.
- **Repeat path (U8b2b review finding R3)**: find why the first repeat's lead-in played about 11 s after submit (a new Deepgram TTS WebSocket opened just before it: likely a reconnect after an idle socket) and why a second request queued its own lead-in and question (9686 ms). Then the rule above: a repeat while the question plays restarts it once, never queued. Also, today the question is spoken after a lead-in that was cut short (`_after_turn` checks only that the lead-in was not `None`); kept on purpose (`/feature U8c1`: the candidate asked for the question).
- **Turn detector timeouts**: LiveKit's cloud end-of-turn model timed out once (`eot prediction timed out`, fallback to the local model). Counted in the live summary; nothing more unless it repeats.
- **Measured**: the same method as U8b2b (`interviews_live_summary`), before and after the change.

Done when (U8c1):
- in a hands-on test with headphones, 10 answers (5 with a 3 to 5 s pause mid-sentence, 5 that say a wait phrase after a full sentence and then pause 3 to 5 s): none is submitted early (the count written in the learnings). A silent pause after a finished sentence, with no wait phrase, ends the answer (decided 2026-12-09: LiveKit's end-of-turn model decides from the words, without the old 2.0 s on top)
- over at least 10 measured turns after the change (reduced from 20 on 2026-12-09): p50 and p90 of submit to acknowledgement audio and of speech end to acknowledgement audio, each next to U8b2b's numbers (U8b2b's 20-turn run, R1, if it exists; no "before" run, decided 2026-12-09)
- tests show a "wait" phrase doesn't become part of the answer and delays the submit, and a repeat request while the question plays restarts it once with nothing queued
- the R3 cause is written in the learnings, with the fix or the reason none is needed
- the live summary counts turn-detector timeouts

**U8c2: Barge-in** (needs U8c1)
- **Interrupted questions counted**: the worker logs, per call, how many questions the candidate cut short; the live summary shows the interrupted share. Numbers only.
- **Headphones**: the call screen in `cuewise-fe` says headphones are required before joining.
- **The headphones check** carried from U8f: deferred (see Changed below).

Decided for U8c2 (2026-12-10; defaults from `/slice U8c2`, open to change at spec review):
- **What counts.** A question line is what the agent speaks after a turn (the reaction plus the question) and the question a repeat speaks again. A line counts as interrupted once, when LiveKit reports it interrupted (`Played.interrupted`, the line `_line_cut_short` already tracks). The acknowledgement, the repeat lead-in ("Sure.") and the closing line don't count. A line LiveKit resumed after a false interruption is not interrupted.
- **The share** = interrupted question lines / question lines spoken, both new per-call counts in `live_call_usage` (`questions_spoken`, `questions_interrupted`), summed in the live summary next to U8c1's counts. Reuse `InterviewCall.counts()` and `TurnTakingCounts`; no new log line.
- **No double count with `repeat_restarts`** (U8c1 review R5): `questions_interrupted` counts a cut-short line once, whether or not a repeat follows. `repeat_restarts` stays its own count, and the two overlap on purpose. The summary says so.
- **Not U8a's measure.** U8a's 60 to 67% is the spike recorder's per-turn flag (any agent line talked over, including echo and split answers). The closest number today is the live summary's per-turn `interrupted` left-out count. The question share is a new measure and is never written as "better or worse than U8a".
- **Speaking over the question stops it** is LiveKit's job (`LIVE_AGENT_INTERRUPTION_MIN_WORDS=1`, U8b2b). The unit test shows that an interrupted line raises the count, with a fake speaker. No LiveKit interruption option is tuned.
- **The headphones line** is one line of copy on the live call entry (the lobby's "Join live"), built in `cuewise-fe` with its docs here, like U8f. It is not split into its own slice.

Done when (U8c2):
- tests show a question line reported interrupted raises `questions_interrupted` once (also when a repeat follows), that the acknowledgement and the lead-in don't count, and that every question line spoken raises `questions_spoken`; the live summary prints the interrupted share, and an old log without the fields adds 0
- a client test shows the headphones line on the live call entry

Not included (U8c2): the headphones check and any live run (deferred; see Changed below), U8c1's AC8 with a real voice (left open in U8c1), echo handling or speaker support, tuning LiveKit's interruption options (min words, false-interruption resume), saving interrupted text or any database change, a barge-in indicator in the call screen, the fallback to the old voice flow (U8c3).

**Changed 2026-12-10 (`/slice U8c2`, with the maintainer):** the headphones check moved out of U8c2's Done when. No noise-cancelling headset or quiet room is available, and U8f's check without them came out inconclusive. It stays open as a carry-over for a later live run: 10 natural turns with a noise-cancelling headset in a quiet room, the question share and the per-turn interrupted share written in the learnings, U8a's 60 to 67% named as a different measure. U8c1's AC8 is not folded into it. "A test shows speaking over the question stops it" became a count test: the stopping is LiveKit's.

**U8c3: Fallback** (needs U8c2)
- **The old voice flow as the fallback**: when the live call can't start or ends on an outage (the triggers above), the call screen offers to continue the same interview in the existing record-and-send voice flow, which stays untouched.

Decided for U8c3 (2026-12-11; defaults from `/slice U8c3`, open to change at spec review):
- **How each trigger looks to the client today** (read from the code): a 503, no response or a timeout on the token route already returns to the lobby with `LIVE_TOKEN_MESSAGES.unavailable` ("You can still join with Join now", U8f). The agent not arriving ends the call as `no-agent` after 15 s. The EC8 leave also ends as `no-agent`: the agent speaks `LIVE_OUTAGE_LINE` and leaves, the client reads the interview (still in progress) and waits the same 15 s for an agent. No new signal from the agent: the database decides, as in U8b2b, so the offer comes about 15 s after the outage line.
- **The offer**: the `no-agent` ended screen gets a third button, "Continue with voice answers", next to Retry and Leave. It closes the call and opens the old room directly (the lobby's Join), without passing through the lobby. The 503 path keeps U8f's lobby message, unchanged. Copy in `cuewise-fe`'s `constants.ts`.
- **Only `no-agent` offers it.** `dropped` (the candidate's network or the room; Rejoin first), `mic-lost` (the old flow needs the microphone too) and `other-tab` (the candidate's own choice) keep their screens as they are.
- **Fresh turns first**: after a live call only the interview detail is re-read (`useReadInterviewStatus`); the messages query the old room starts from is not, so it would open on a stale question. The fallback refreshes the interview and its messages before the room opens; a refresh that fails leaves the candidate in the lobby with the usual transcript error.
- **No backend change**: `LIVE_OUTAGE_LINE` ("Please rejoin in a moment and we'll pick up from this question") stays; Retry is still offered next to the fallback. Docs live in `docs/features/u8c3-*/` here, the code in `cuewise-fe`, like U8f.
- **No number**: nothing in the AI path changes, so there is no eval or baseline row.

Done when (U8c3):
- client tests show each trigger (503, the agent not arriving, the EC8 leave on an interview in progress) offers the old voice flow, and a normal Leave or a completed interview does not; `dropped`, `mic-lost` and `other-tab` don't offer it
- a client test shows the fallback refreshes the interview and its messages before the old room opens, so it opens on the open question
- checked by hand: an interview started live continues in the old voice flow on the same question, and its feedback works

Not included (U8c3): a signal from the agent that shortens the 15 s wait after an outage, a health-check route, switching back from the old flow to a live call in the same visit, a text-only fallback, changing the outage line, an automatic switch without the candidate choosing it, any backend change.

**Changed 2026-12-11 (`/slice U8c3`):** added the "Decided for U8c3" list, its own Not included, and two Done-when items. Found in the code: the EC8 leave reaches the client only as `no-agent` after the 15 s timer, the 503 path already points to Join now, and the old room's messages are not refreshed after a live call.

**You learn:**
- real-time voice architecture: WebRTC, rooms, agent workers
- streaming end to end and latency budgets
- turn detection and interruption handling
- cost per conversation minute across STT, LLM and TTS

**Not included:** phone calls (SIP), video, multiple candidates in a room, a second speech vendor (ElevenLabs). Not included (U8c, decided 2026-12-09): clarification requests ("what do you mean by...?", after the MVP), an LLM classifier for repeat or wait phrasings, echo handling or speaker support, saving the heard part of a question or an interrupted flag in the database, a health-check route for the fallback, handling a mic that goes silent without its track ending, U8b2b's R1 run and the Windows resampler crash (both stay with U8b2b).

**Done when:** U8a, U8b (U8b1 and U8b2), U8f and U8c are each done (their lists above).

## After the MVP

Slices that were specced or planned, then moved past the MVP to keep it small. They start once the MVP ships, in this
order, and each keeps the same rules (eval against a baseline, a comparison file, a baseline row for each kept change).

### PM1: Notes judge the answers (moved out of U5d on 2026-12-06)

**Why:** each note is written as a rubric (what to probe, a strong and a weak answer, a follow-up), but the two calls
that judge answers, the follow-up decision and the feedback scoring, never see a note. U5n took the notes out of
question writing for interviews with a job description and/or a résumé; PM1 tests whether they help in a different job:
judging. The note is found after the question is written, so it can't change what gets asked.

**Design already settled** (during U5d's planning, 2026-12-06; the step-by-step outline is kept in
`docs/features/u5d-focus-and-judge/plan.md`, section "Moved to PM1"):
- one note per main question, for all four input cases; follow-ups use their main question's note
- the note is found by meaning: embed only the main question's text, take the closest note for the role and level above
  a similarity floor (vector retrieval comes back). For neither interviews, search all eligible notes, not only the 6
  the question writer got
- the lookup runs as a background task after the response (start, answer, or the stream's last frame) with its own DB
  session, filling every main question of the session that has no note yet; nothing the candidate sees waits
- the note and its outcome (`ok`, `no_match`, `degraded:<reason>`) are saved on the question row (a migration); an answer
  that arrives before the lookup finishes is judged without a note and logged `not_ready`
- the decide and feedback calls get the note in its own tagged block (new prompt versions `follow_up_decision_v2`,
  `feedback_score_v3`), each behind its own switch; without a note they behave exactly as today
- only the question text goes to the embedder; logs and reports carry note keys, scores and outcomes, never text

**How it's judged:**
- the current decide (0.933, margin 0.067) and feedback (0.90-1.00, margin 0.10) evals are at their ceiling and can't
  show a gain, so PM1 adds note-sensitive sets: about 12 decide cases and about 8 feedback cases, each with a
  hand-picked note so the eval tests only "does a note help judging"; the old sets run with notes to check for drops
- a separate lookup check: about 20 labelled main questions, top-1 accuracy per similarity floor
- each call (decide, feedback) is kept on its own, only if its eval improves beyond the noise margin with no drop
  elsewhere, **and** the lookup finds an acceptable note first in at least 70% of labelled questions

**Stop rule:** if notes help neither call, the decision is written down: keep the notes only for interviews with
neither input (as U5n shipped), or remove the knowledge base.

**Follow-ups that depend on PM1** (moved from U5c; only if PM1 keeps the notes or brings vector retrieval back):
- a cap of chunks per note file in vector mode, only if the eval shows the top 6 clustering in one file
- move the 0.55 floor, only if the lookup check's floor sweep (or the U5a sweep on the new eval set) says so
- add notes only where a real interview had no good match. Keep the source mix: 7 of 21 notes are non-drafted, exactly
  the one-third floor, so every 2 new drafted notes need 1 new `posting` or `user` note, and LLM-drafted notes get a
  review checklist (facts checked, level-appropriate, no copied text); the new corpus fingerprint gets its own baseline
  row
- sharper per-level criteria in the notes (junior: names the tool; senior: explains the trade-off), using U5a's gap
  list of role and level pairs with few or no notes
- query rewriting for multi-skill postings, only if notes return to question writing for job-description interviews

**Done when:** each call's keep/drop decision (or the stop rule) is written down with its comparison file, and the
follow-ups above are either done, or recorded as not needed.

### U5c: Eval-gated changes (moved out of U5 on 2026-12-06)

Cut from the MVP: since U5n, notes reach a prompt only in interviews with neither a job description nor a résumé, so tuning retrieval has a small payoff for the MVP. It needs U5a and U5d (both done) and, for its vector-mode and notes items, PM1's outcome. Its test-log fix is a small bug and can be done as a chore at any time. It starts after PM1, together with the evaluation work in U6.

8. **See what production does** (plain code, from the former U5b; do it first, it shows which change below is worth trying):
   - retrieval mode and outcome shares (vector, filter, degraded, skipped, `notes_off`) and the score distribution in the interview report
   - stop tests writing fake-embedding retrieval lines into the real `logs/app.log`
   - optional: notes and chunks per role and level in the ingest output
9. **Small changes, one per eval run.** Compare each against the latest baseline (U5n's, or U5d's if it kept a change), keep one only if the numbers say so, and write down the result either way. A change that alters which notes reach the prompt is also judged by a blind ranking, not only by recall. Ending with none kept is a valid result. Since U5n, production notes come only from filter mode (interviews with neither input), so the first two items matter now; the others moved with PM1 (see "After the MVP"), since they only pay off if it brings vector retrieval back or shows the notes are worth growing:
   - filter mode takes one chunk per note file first (round-robin), then fills the rest, instead of a plain seeded shuffle (interviews without a job description get recall@5 of 0.506 today)
   - pass each main question only the notes not yet used, instead of all six every time (judge by distinct competencies and prompt tokens)

Done when (U5c):
- the interview report shows how often interviews ran in each mode, with the score distribution, and tests no longer write into the real log
- every change that was tried has its result written down, and the ones that didn't help are not kept
- a change that stays is compared with the latest baseline (same model, at least 2 repeats) and recorded as a new baseline row

### U6: Langfuse evaluators (moved after the MVP on 2026-12-06)

Skipped for the MVP: the maintainer's blind ranking stays the judge, and the `production` prompt label stays guarded by hand (promote a version only after running its evals and reading the result). U6 only needs U0, so it can start as soon as the manual ranking becomes the bottleneck, for example when a judge is needed to compare prompt or model changes.

**Goal:** Automated quality scores you can trust, offline on datasets and online on live traces.

**What you build:**
- **LLM-as-judge evaluators** for the interviewer and feedback (relevance, level fit, follow-up quality, rubric adherence), with the judge prompt as data and structured scores validated with Pydantic.
- **Calibration**: grade a sample by hand (Langfuse annotation queues), compare with the judge, and only rely on the judge once agreement is measured and acceptable.
- **Offline**: judge evaluators added to the existing `run_experiment` datasets, so a prompt or model change shows a score diff.
- **Online**: evaluators scoring a sample of live traces. Decide what is sent to the judge model (sampling, redaction), since interview answers are personal data.
- **A regression gate**: a script that fails when a run scores below the baseline by more than the noise margin.

**You learn:**
- judge bias (position, length, self-preference) and how calibration exposes it
- offline vs. online evaluation
- evaluation as a deploy gate

**Done when:**
- you can state the judge's agreement with your grades as a number
- a deliberately worse prompt fails the regression gate
- live traces in Langfuse carry judge scores, without raw answers going anywhere they shouldn't

## How to make it stick

Same habit as the first path: each slice gets `docs/features/<slice>/` with `spec.md`, `plan.md`, `task.md` and `learnings.md`, and its learnings record the before/after numbers, not just what was built.

## Progress

- [x] U0: Baselines - done (ticked 2026-12-08: baselines in `docs/evals/baselines.md`, used by every later eval comparison)
- [x] U1: structlog - done (ticked 2026-12-08: built and reviewed; later slices build on it)
- [x] U2: tenacity - done (ticked 2026-12-08: built and reviewed; later slices build on it)
- [ ] U3: Migrate to LangChain + provider fallback chain
  - [x] U3a: Foundation + first chains (JD summary, profile extraction)
  - [x] U3b1: Interview calls (write/stream, decide, feedback) - implemented 2026-11-27, reviewed
  - [x] U3b2: Retrieval (embeddings, retriever, splitter) - implemented 2026-11-27, reviewed (low)
  - [x] U3c: Fallback chain + remove the old layer - implemented 2026-11-28, evals unchanged (`docs/evals/u3c-chain-vs-baseline.md`), review pending
- [x] U4: Prompt templates + Langfuse Prompt Management - done (ticked 2026-12-08: built and reviewed; later slices build on it)
- [x] U5: Improve the current RAG (targeted; scope changed 2026-12-02) - done 2026-12-06 (U5a, U5n and U5d; U5c moved after the MVP)
  - [x] U5a: Measure (notes vs no notes, eval gaps, real query path, new baseline row) - implemented 2026-12-03, notes verdict "not shown" (follow-up U5n before U5c), new retrieval baseline in `docs/evals/baselines.md`, review pending
  - [x] U5n: Make the notes help (prompt use of the notes, judged by a blind ranking; added 2026-12-03) - implemented 2026-12-04: the maintainer's blind ranking decided notes off with a job description and/or a résumé, on with neither (`RETRIEVAL_TOP_K_BY_INPUT`); change runs skipped; U5n baseline rows in `docs/evals/baselines.md`; reviewed (low)
  - [x] U5d: Focus the questions (notes ready to judge with; topic order per input case; added 2026-12-04, trimmed for the MVP on 2026-12-06: notes judging answers moved to PM1) - done 2026-12-06: ingest rubric warnings and note guide fixed; the maintainer's blind ranking kept the topic order (v12) for interviews with a résumé (thin: 3 against 2), kept v5 for job-description-only (v11 lost 3 to 5), neither unchanged; `docs/evals/u5d-topic-order-vs-baseline.md`, `docs/features/u5d-focus-and-judge/learnings.md`. **Next: U8a**
  - U5b (see and keep honest) was folded into U5d and U5c on 2026-12-06; it is no longer a separate slice
- U7: LangGraph turn graph + tool use - dropped on 2026-12-06 (not learning LangGraph in this project; U8 calls a voice turn in the service)
- [ ] U8: LiveKit real-time interview (Deepgram only; ElevenLabs is out of this project)
  - [x] U8a: Spike (latency, what decide adds, can the agent call `stream_answer`; no product code) - done 2026-12-06: Run A (floor) end to end p50 1711 ms / p90 2543 ms over 23 measured turns, Run B (real turn, full hold-back) p50 3410 ms / p90 5301 ms over 20; the agent runs `stream_answer` outside a request; U8b design decided: instant acknowledgement, then the question held back until `TurnSaved`; `docs/features/u8a-livekit-spike/learnings.md`.
  - [x] U8b: A live interview (split on 2026-12-07 into U8b1 and U8b2; U8f is built between them) - done 2026-12-09 (ticked 2026-12-09: U8b1 and U8b2 done)
    - [x] U8b1: Live token route (short-lived LiveKit token for the user's own session room) - done 2026-12-07: `POST /api/v1/interviews/{id}/live-token` returns `{url, token, room, expires_at}`; adapter in `app/ai/realtime/`, `ai_settings.realtime` (`LIVEKIT_*`), 10 requests per minute; 2961 tests pass; reviewed (low); LiveKit-side checks (EC9, EC10, EC11, EC13) were checked in U8f's live run (EC9 and EC13 pass: a second tab disconnects the first, a token holds one room and a call outlives the 10 minutes); `docs/features/u8b1-live-token-route/learnings.md`.
    - [x] U8b2: A live interview end to end (split on 2026-12-07 into U8b2a and U8b2b) - done 2026-12-09 with U8b2b (ticked 2026-12-09; U8b2b's 20-turn run is still pending)
      - [x] U8b2a: The agent runs a saved interview (agent worker with explicit dispatch, voice turn with the instant acknowledgement, answer gathering, saved turns, EC8, spike removed) - done 2026-12-08: the real worker (`interviews_agent_main dev`) runs a whole interview by voice and saves every turn; 3041 tests pass (one known flaky docx test), ruff clean; live run on LiveKit Cloud: a whole interview ended `completed`, leave and rejoin (even after 1.5 s) gets a new agent on the current question, a turn submitted before leaving is saved first. Fixed during the live run: the job outliving the session, speech from before the question counted as an answer, the rejoin meeting the old agent, and an answer submitted after the candidate left. **For U8b2b:** the call screen never reaches feedback after the last turn; decide calls of 5 to 9 s seen. **For U8c:** echo without headphones (transcribed as the candidate, can cut the question short), and speaking over the agent does not stop it. **For `cuewise-fe`:** `DataStreamError` on leaving mid-line, and a second token request per join. `docs/features/u8b2a-agent-saved-interview/learnings.md`. Reviewed (`/review-feature low`, one nit fixed). **Next: U8b2b**
      - [x] U8b2b: Repeat, finish on feedback, measure (repeat request, the call ending on the feedback page, latency stages, cost per minute, free-tier limits, the `DataStreamError` and double-token fixes in `cuewise-fe`) - done 2026-12-09: built and unit-tested; the live run was short (2 measured turns, 6 calls, 7.4 min: ack p50 2727 ms, voice cost about $0.0085 per minute, LiveKit Build 1,000 agent minutes); finish on the feedback page confirmed live; still pending: 20 measured turns, LiveKit Build overage
  - [x] U8f: Live call screen (the Next.js call screen in `cuewise-fe`; added 2026-12-07; needs U8b1, and U8b2 needs it) - done 2026-12-07: "Join live" in the lobby opens a lazy-loaded call (mic check, a new token per join, 15 s agent timer, visualizer, captions, Leave, other-tab and reconnect messages); 53 test files / 941 tests, lint, `tsc` and build pass; reviewed (low), R2 (whole-file reflow to 80 columns) and R3 left with the maintainer; live run on LiveKit Cloud with the spike agent: AC11, AC12 (a 5-8 minute call, 36 minutes connected), EC9, EC12, EC13 a and b pass. **For U8b2:** a quick rejoin into a room that is still open gets no agent (the token's dispatch only applies when the room is created), so U8b2 must dispatch the agent explicitly. **Still open:** a real mic unplug (EC16; a mic cut off at the system level is not noticed by the screen), the headphones check (AC14, inconclusive in a noisy room, move to U8c in a quiet room with a noise-cancelling headset), AC10 `sessionStorage` (unread), and the Next.js security upgrade; `docs/features/u8f-live-call-screen/learnings.md`. **Next: U8b2a**
  - [ ] U8c: Real-time behaviour (split on 2026-12-09 into U8c1, U8c2 and U8c3)
    - [x] U8c1: Turn-taking and timing (no cut-off thinking pauses, "wait" phrases, the repeat path R3, acknowledgement latency measured again) - done 2026-12-09: LiveKit's end-of-turn model decides (0.3 s minimum, 6.0 s maximum), wait phrases hold up to 15 s, a repeat restarts the question, per-call counts in `live_call_usage`; live run by voice: 0 of 10 answers cut early, EC1 and EC2 as expected, R3's 11 s delay did not reproduce; speech end to acknowledgement audio p50 692 ms / p90 797 ms in a scripted best case (U8b2b 2727 ms), but 10 normal answers by voice are not measured, and 3 short ones took 6207, 1140 and 2888 ms (a short first answer held for the full 6 s); `docs/features/u8c1-turn-taking-timing/learnings.md`
    - [x] U8c2: Barge-in (interrupted questions counted, headphones required; the headphones check deferred on 2026-12-10) - done 2026-12-10: each call's `live_call_usage` line holds `questions_spoken` and `questions_interrupted`, the live summary prints "interrupted questions X of Y (Z%)", and the lobby says headphones are required next to "Join live" (`aria-describedby`); 3188 backend tests and 973 client tests pass, lint and `tsc` clean; reviewed (normal): 6 nits, R4 to R6 fixed, R1 to R3 left as specified (EC3, EC5, EC6/EC7); no live run, so the interrupted share is **not measured yet** and the EC6 leave-versus-interrupt race is unchecked; still open: the live headphones check (10 turns, noise-cancelling headset, quiet room) and U8c1's AC8 with a real voice; `docs/features/u8c2-barge-in/learnings.md`
    - [ ] U8c3: Fallback (the call screen offers the old voice flow when the live call can't start or ends on an outage)
- After the MVP:
  - [ ] PM1: Notes judge the answers (one note per main question for the follow-up decision and feedback; moved out of U5d on 2026-12-06), with its follow-ups (vector-mode tuning, new notes, sharper per-level criteria)
  - [ ] U5c: Eval-gated changes (retrieval outcome shares and the test-log fix first; round-robin filter mode and unused notes only if the shares justify them; moved out of U5 on 2026-12-06)
  - [ ] U6: Langfuse evaluators (LLM-as-judge, online evals, regression gate; moved after the MVP on 2026-12-06)

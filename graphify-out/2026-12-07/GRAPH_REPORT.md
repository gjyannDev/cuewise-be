# Graph Report - cuewise-be  (2026-12-07)

## Corpus Check
- 679 files · ~682,779 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 14 file(s) not represented in the graph (top: .jsonl 5, (none) 4, .example 1)

## Summary
- 9405 nodes · 26078 edges · 450 communities (383 shown, 67 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 5265 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7a30f271`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- FakeEmbedder
- test_interview_report.py
- AppError
- FakeChatModel
- AnswerService
- test_job_url_utils.py
- pytest
- test_summary_evals.py
- test_settings_base.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- profile_resume_files.py
- test_deepgram.py
- Settings
- get_logger
- test_safe_fetch.py
- interviews_schema.py
- Implementation: Prompt Registry
- cuewise-be
- PageParams
- 5. What can go wrong
- test_feedback_endpoint.py
- decision
- interviews_feedback_evals.py
- main
- ContextManager
- Feature: Context Management for the Interview LLM Calls
- test_chat.py
- InputCase
- Completed Steps
- test_profile_eval_metrics.py
- interviews_rag_evals.py
- interviews_knowledge_utils.py
- decode_token
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_chat_contract.py
- Blind ranking
- llm
- test_transcribe.py
- test_config.py
- test_profile_read_resume.py
- profile_dependencies.py
- test_speech_contracts.py
- test_context_strategies.py
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- test_create_interview.py
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- test_ranking_verdict.py
- interviews_route.py
- test_tracing_routes.py
- interviews/conftest.py
- Rules
- prompts_sync.py
- ChatTrace
- test_retrieval_service.py
- test_generation_eval.py
- test_profile_routes.py
- test_retrieval_case_set.py
- interviews_job_url_service.py
- ErrorResponse
- Interviewer
- test_chat_chain.py
- interviews_summary_evals.py
- fakes_clients.py
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- User
- scrub_contacts
- Langfuse
- interviews_report_render.py
- Implementation Plan: U8b2a — The agent runs a saved interview
- Tracer
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- Implementation Steps
- auth_service.py
- CandidateProfile
- test_feedback_contract.py
- test_agent_call.py
- FakeProvider
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- Cuewise BE — Project Instructions
- test_answer_stream.py
- Langfuse Observability
- QuestionTurn
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- load_registry
- InterviewCall
- interviews_job_url_utils.py
- LLMResult
- FakeLangfuse
- interviews_answer_service.py
- exception_handlers.py
- Role
- test_feedback_evals.py
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- interviews_retrieve.py
- fake_reply
- Feature: Langfuse Tracing
- Langfuse
- tests/conftest.py
- merge_note_rankings
- FeedbackCaseResult
- The fundamentals
- Langfuse Implementation Notes
- test_stream_turn.py
- Implementation Steps
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- KnowledgeRepository
- Project
- Implementation Plan: U1 structlog (structured JSON logs)
- Changes Made
- Deviations from Plan
- Langfuse Dataset Construction
- Langfuse v4 project migration
- How to evaluate an AI feature: from the command to the fix
- interviews_evals.py
- Judge Calibration
- 4. How it works
- profile_reply.py
- Blind ranking
- setup_logging
- Prompt Engineering
- Implementation: Split interviews_dependencies.py by responsibility
- Langfuse Implementation Notes
- Implementation Plan: Split interviews_dependencies.py by responsibility
- app_logs
- test_prompt_check.py
- InterviewsRepository
- Langfuse v4 project migration
- Judge Calibration
- Slices in detail
- Langfuse CI/CD
- Prompt Engineering
- Implementation: Résumé-aware interview (Slice 8d)
- Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: Agentic Workflow v2
- Implementation: U8a — LiveKit spike
- test_start_reference_notes.py
- Implementation Plan: Start an Interview (backend)
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- Implementation: U2 — One tenacity retry policy for the AI call layer
- test_live_turn_service.py
- Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- GoogleEmbedder
- test_answer_with_profile.py
- test_posting_summaries.py
- audio_container
- Implementation: LLM as the Interviewer (it asks the questions)
- Implementation Plan: U8f — Live call screen
- test_start_with_profile.py
- topic_order_verdicts
- test_prompt_sync.py
- LlmSettings
- 4. How it works
- Implementation Steps
- Blind ranking
- Learn: Settings in groups, owned by the code that uses them
- parse_profile_reply
- Implementation: Follow-up Questions (decide / write split)
- run_rag_task
- hint_for
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- build_context_manager
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Feature: Settings refactor (grouped, owned by their users)
- test_realtime_livekit.py
- Feature: Interview History List (backend)
- test_turn_budget.py
- Platform and DevOps practice
- ReplyAttempts
- Implementation: Context Management for the Interview LLM Calls
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- users_utils.py
- test_reply_contract.py
- test_write.py
- run_feedback
- Implementation: U5d — Focus the questions
- test_decide.py
- check_sdks
- Backend design and operations
- UX design and engineering collaboration
- Backend fundamentals
- Data engineering
- Data fundamentals
- Frontend architecture
- Frontend fundamentals
- Full-stack delivery
- Full-stack fundamentals
- Behavioral notes for early-career candidates
- Behavioral notes for experienced candidates
- Mobile architecture and releases
- Mobile fundamentals
- Role
- Communication and priorities
- Engineering habits
- Senior judgement
- Implementation: U3a LangChain foundation + first chains
- Design fundamentals
- DevOps fundamentals
- Test strategy and quality leadership
- Quality assurance basics
- Writing a knowledge-base note (guide)
- Embedder
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- Implementation: Settings refactor (grouped, owned by their users)
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Feature: U1 structlog (structured JSON logs)
- interviews_shared_dependencies.py
- Feature: U5n — Make the notes help
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- test_note_rubric_warnings.py
- FeedbackSettings
- test_layers.py
- Feature: Job URL (Slice 8b)
- case
- test_log_context.py
- interviews_constants.py
- Implementation: AI module restructure
- Implementation: U8b1 — Live token route
- feedback_score_v1.md
- Learn: Adding interview roles (designer, qa, devops)
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- uuid
- Implementation Plan: Error Handling
- Implementation: U4 Prompt Registry
- Implementation: Start an Interview (backend)
- test_ai_config.py
- Learn: Agentic workflow patterns (reflection, tool use, bounded autonomy)
- Implementation Plan: Agentic Workflow v2
- interviewer_v2.md
- interviewer_v3.md
- Blind ranking
- Langfuse Observability
- interviewer_v4.md
- test_get_interview.py
- interviewer_v5.md
- Learn: Résumé-aware interview (Slice 8d)
- ._generate
- FakeSdk
- interview_report.py
- RecordingClient
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- Implementation: Three New Interview Roles (designer, qa, devops)
- Implementation: Layered Modules (route -> controller -> service -> repository)
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- test_turn_unavailable.py
- interviewer_v7_json.md
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- build_usage_report
- Feature: U5d — Focus the questions
- Implementation: U3b2 — Retrieval on LangChain
- test_eval_runs.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- Implementation Plan: Context Management for the Interview LLM Calls
- run_name
- Feature: LLM as the Interviewer (it asks the questions)
- run_cases
- stream_chat
- Setup complete-behavioral-junior+resume
- Learnings: U5n — Make the notes help
- Setup long-job-description-frontend-junior
- Learn: Knowledge-base RAG for the question writer (Slice 8a)
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- FakeSynthesizer
- Implementation Plan: Job URL (Slice 8b)
- .routes
- Setup neither-devops-mid
- Setup notes-designer-mid
- Implementation: U8b2a — The agent runs a saved interview
- LLMError
- Feature: U3b2 — Retrieval on LangChain
- Implementation Plan: U5d — Focus the questions
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- Feature: AI module restructure (`app/ai/` by capability)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- Setup strong-backend-mid
- Nearest
- Feature: Role-Based Access Control (single JWT)
- Slices in detail
- .validate
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- Implementation Steps
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- test_answer_interview.py
- interviewer_v10.md
- interviewer_v9.md
- LLMRateLimitError
- ._covers_every_criterion
- Implementation: Langfuse Tracing
- url
- U5n: notes per input case vs the notes-on baseline
- Implementation: U1 structlog (structured JSON logs)
- Learn: the live call screen (U8f)
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Plan: Résumé-aware interview (Slice 8d)
- U5d: topic order per input case vs U5n's shipped prompts
- _reset_request_id
- test_tracing_lifespan.py
- Implementation Plan: UUID primary keys
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- Learn: Langfuse experiments for the interviews evals
- QuestionMoved
- SafeFetcher
- ._provider_call
- Learn: Layered architecture (route -> controller -> service -> repository)
- prompt_template
- test_context_controller.py
- FeedbackOut
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- Feature: U8f — Live call screen
- Outage
- interviewer_v13_json.md
- Langfuse CI/CD
- InterviewFeedback
- GroupVariety
- fakes_live.py
- Implementation Plan: Follow-up Questions (decide / write split)
- 5. What can go wrong
- test_agent_livekit.py
- interviews_knowledge_ingest.py
- Implementation Plan: Role-Based Access Control (single JWT)
- profile_service.py
- test_retrieve.py
- main
- _Stt
- Learn: The `app/ai/` package (AI code organised by capability)
- Implementation Plan: U4 Prompt Registry
- U0 baselines
- .stream
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)
- test_me.py
- Langfuse Prompt Migration
- test_llm_fixture.py
- get_current_user
- Langfuse Prompt Migration
- check_core
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- test_keyterms.py
- .chat
- .__call__
- load_feedback_cases
- _group_verdict
- _print_group_verdicts
- EmptyProfileError
- experiments
- _read
- livekit_protocol_room
- _Usage
- ._fits_the_task
- lf

## God Nodes (most connected - your core abstractions)
1. `Tracer` - 190 edges
2. `FakeChatModel` - 185 edges
3. `FakeProvider` - 149 edges
4. `User` - 143 edges
5. `LLMError` - 142 edges
6. `JobRole` - 140 edges
7. `LLMResult` - 125 edges
8. `Level` - 119 edges
9. `LLMServerError` - 106 edges
10. `InterviewsRepository` - 101 edges

## Surprising Connections (you probably didn't know these)
- `Edge Cases` --references--> `get_chat_model()`  [INFERRED]
  docs/features/ai-module-restructure/spec.md → app/ai/ai_dependencies.py
- `Functional` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py
- `Affected Files & Patterns` --references--> `build_embedder()`  [INFERRED]
  docs/features/ai-module-restructure/plan.md → app/ai/embeddings/embeddings_factory.py
- `Skills Consulted During Implementation` --references--> `GoogleEmbedder`  [INFERRED]
  docs/features/u3b2-retrieval/task.md → app/ai/embeddings/embeddings_google.py
- `10. Adding an eval for a new AI feature` --references--> `run_cases()`  [INFERRED]
  docs/evaluation-guide.md → app/ai/evals/evals_runs.py

## Import Cycles
- None detected.

## Communities (450 total, 67 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.06
Nodes (54): ChatGoogleGenerativeAI, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+46 more)

### Community 1 - "LLMServerError"
Cohesion: 0.12
Nodes (49): anyio_lowlevel, LLMServerError, 5xx or a dropped connection: the provider's side failed., raise_for_status(), Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is…, Any, Response, One POST that never waits past the total budget; a non-2xx or failed request… (+41 more)

### Community 2 - "FakeEmbedder"
Cohesion: 0.09
Nodes (53): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, FakeEmbedder, Deterministic vectors (seeded by each text), or scripted ones per text so a…, ProviderChatModel, `route` is one provider, or a function from the call's system prompt to the…, test_fake_embedder_is_deterministic_and_records_texts_kinds_and_budgets(), AlignedEmbedder (+45 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.11
Nodes (62): log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http() (+54 more)

### Community 4 - "AppError"
Cohesion: 0.16
Nodes (22): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+14 more)

### Community 5 - "FakeChatModel"
Cohesion: 0.12
Nodes (32): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), FakeChatModel, BaseChatModel, Pops one scripted reply per call: text (wrapped by `fake_reply`), a ready…, Uses up the budget on its first call, so a retry would start with less than…, score() (+24 more)

### Community 6 - "AnswerService"
Cohesion: 0.03
Nodes (118): log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, Delta, PhaseChanged, The next chunk of the question being written (shown as it arrives)., The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent, answer_out() (+110 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.12
Nodes (39): extract_job_text(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, At most `limit` characters, cut at the last whitespace so no word is split;…, truncate_on_word(), jsonld() (+31 more)

### Community 8 - "pytest"
Cohesion: 0.04
Nodes (82): AgentServer, AiSettings, build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, ChatChain, Ordered `(provider name, chat model)` pairs; the first is the primary., build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in… (+74 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.14
Nodes (25): check_summary(), _has_fact(), The app's own summary call (`summarize_job_description`, as `InterviewsService`…, run_summary_case(), case(), checks_by_name(), good_summary_for_every_case(), lf() (+17 more)

### Community 10 - "test_settings_base.py"
Cohesion: 0.07
Nodes (49): LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., check_env_file(), load_subgroups(), Any, BaseModel (+41 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (36): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+28 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "profile_resume_files.py"
Cohesion: 0.12
Nodes (30): _content(), _escape(), _fill(), Image, make_pdf(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, A PDF with one page per list. `encrypt` adds a standard security handler whose… (+22 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.10
Nodes (38): anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+30 more)

### Community 16 - "Settings"
Cohesion: 0.10
Nodes (25): App, database and auth settings. Every other group lives with its owner: the AI…, Settings, env_names(), The environment variable names a settings group reads: the field's alias, or…, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions (+17 more)

### Community 17 - "get_logger"
Cohesion: 0.05
Nodes (50): BaseTransport, get_logger(), Logger, Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, log_retrieval(), Which reference notes an interview got at start: mode, count, scores, how many…, ASGIApp (+42 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (42): FetchedPage, Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request (+34 more)

### Community 19 - "interviews_schema.py"
Cohesion: 0.06
Nodes (67): ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, sum_known(), interviewer_inputs(), llm_question(), How an answer turn's inputs are built from the session, and how a question the…, A question the LLM wrote; `results` is every call of the turn, so the stored…, HistorySortColumn (+59 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 26 - "PageParams"
Cohesion: 0.08
Nodes (33): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, UsersController (+25 more)

### Community 27 - "5. What can go wrong"
Cohesion: 0.16
Nodes (20): 5. What can go wrong, _import_ai_config(), CompletedProcess, Path, Import the module in a clean process from a directory with no .env (a…, test_ai_settings_load_when_the_module_is_imported(), test_an_invalid_llm_environment_fails_the_import_with_the_same_message(), test_the_os_environment_wins_over_the_env_file() (+12 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.15
Nodes (47): 5. What can go wrong, happy(), interview(), post(), parametrize, POST and GET /api/v1/interviews/{id}/feedback: the end-to-end seam for the…, Insert a stored interview: one main question per answer, optional follow-ups…, row() (+39 more)

### Community 29 - "decision"
Cohesion: 0.13
Nodes (34): 5. What can go wrong, decision(), hints_of(), labelled_cases(), mentions(), The hints on one case's result in Langfuse., The trace id the fake gives a case in the given repeat's run (write and stream…, run_decide() (+26 more)

### Community 30 - "interviews_feedback_evals.py"
Cohesion: 0.04
Nodes (108): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, assess_evidence(), build_threads(), _check_lengths() (+100 more)

### Community 31 - "main"
Cohesion: 0.09
Nodes (43): _action_and_gap(), _add_usage(), _case_inputs(), CaseResult, decide_run_scores(), DecisionSummary, EvalCase, hints_for() (+35 more)

### Community 32 - "ContextManager"
Cohesion: 0.05
Nodes (72): ContextManager, ContextReport, estimate_tokens(), _log(), NamedTuple, Task, Any, What the template sends for `values`, in our message shape: the system text,… (+64 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "test_chat.py"
Cohesion: 0.11
Nodes (33): NamedTuple, A structured call's outcome: the parsed object, or None with `error` saying why…, Structured, call(), BaseModel, RetryInfo, The LangChain call helper (`complete_chat`, `complete_structured`): budget,…, Reply (+25 more)

### Community 35 - "InputCase"
Cohesion: 0.15
Nodes (15): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, `top_k_by_input` is how many notes each input case gets (0 = none; default the…, A U5n setup that can't be built; the message starts with the setup id., SetupError, ids_of(), parametrize, U5n Step 3: the generation eval's setups grouped by input case (AC1; seam: the… (+7 more)

### Community 36 - "Completed Steps"
Cohesion: 0.05
Nodes (60): Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip, _eligible(), EligibleChunk, NamedTuple, Active chunks scoped to this role (or every role) and this level. Role and… (+52 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.09
Nodes (49): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+41 more)

### Community 38 - "interviews_rag_evals.py"
Cohesion: 0.03
Nodes (171): What produced a run, as the strings Langfuse stores: the run explains itself…, run_metadata(), Each active note's roles and levels, by note key: who can be given it (the eval…, interviewer_prompt_version(), The interviewer prompt a write or stream run actually used: `--prompt` for the…, _arm_pins(), ArmInterview, ArmSummary (+163 more)

### Community 39 - "interviews_knowledge_utils.py"
Cohesion: 0.06
Nodes (66): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, cosine_similarity(), _hash(), _listed() (+58 more)

### Community 40 - "decode_token"
Cohesion: 0.12
Nodes (32): BadRequestError, InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, create_token(), decode_token() (+24 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_chat_contract.py"
Cohesion: 0.06
Nodes (64): GoogleSettings, Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones…, Build, 5. What can go wrong, 5. What can go wrong, 6. Try it yourself, Affected Files & Patterns (+56 more)

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "llm"
Cohesion: 0.04
Nodes (64): complete_chat(), complete_structured(), Any, ChatModel, Runnable, T, TraceLabels, `prompt | model.with_structured_output(schema)` (Gemini's native JSON schema).… (+56 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.15
Nodes (19): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, subprocess, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development() (+11 more)

### Community 48 - "test_profile_read_resume.py"
Cohesion: 0.12
Nodes (42): make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), _clean(), _has_external_relationship(), Exception, NamedTuple, Reading an uploaded résumé: untrusted bytes in, visible text in reading order… (+34 more)

### Community 49 - "profile_dependencies.py"
Cohesion: 0.11
Nodes (29): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, build_live_turn_service(), open_unit(), ChatModel, get_profile_clock(), get_profile_controller(), get_profile_now() (+21 more)

### Community 50 - "test_speech_contracts.py"
Cohesion: 0.05
Nodes (61): _google_chat_model(), BaseChatModel, _DeepgramAdapter, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer(), build_transcriber(), Speech-to-text for voice answers; None without a key. Never traced: audio and…, Text-to-speech for the interviewer's voice; None without a key (the interview… (+53 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.15
Nodes (40): ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., decide(), fu(), full(), inputs(), parametrize (+32 more)

### Community 52 - "Implementation Plan: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+4 more)

### Community 53 - "test_create_interview.py"
Cohesion: 0.17
Nodes (18): parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_different_users_each_keep_their_own_in_progress_session(), test_failure_while_saving_questions_rolls_everything_back() (+10 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.15
Nodes (36): 5. What can go wrong, fail(), error(), import_url(), _post(), long_posting(), page(), paste() (+28 more)

### Community 56 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (16): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal (+8 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.09
Nodes (52): analyze_interview(), analyze_rollup(), _answer_growth(), _avg(), Bundle, _call_table(), Checks, bad_parent() (+44 more)

### Community 58 - "test_ranking_verdict.py"
Cohesion: 0.20
Nodes (24): group_verdicts(), ranking_verdict(), Do the notes help? Shown only when the notes arm (C) was ranked first in…, One verdict per input case for a sheet of A against one notes arm; `firsts`…, firsts(), ids(), parametrize, The blind ranking's verdict (U5a, seam S3): the notes arm (C) wins only when it… (+16 more)

### Community 59 - "interviews_route.py"
Cohesion: 0.08
Nodes (61): alias, AnswerControllerDep, ForbiddenError, Permission, permissions_for(), The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Route guard: the caller's DB role must be one of `roles`. Use for coarse gates…, Route guard: the caller's DB role must grant every permission in `perms`. (+53 more)

### Community 60 - "test_tracing_routes.py"
Cohesion: 0.14
Nodes (4): fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, traces()

### Community 61 - "interviews/conftest.py"
Cohesion: 0.04
Nodes (61): Per-user cap on live-token requests. One limiter instance per process (see…, Per-user caps on paid speech calls. One limiter instance per process: every…, RateLimiter, In-memory fixed-window rate limiting for sensitive endpoints. Per process only:…, Count one request for `key`: None when allowed, else whole seconds until its…, get_resume_limiter(), Tests swap in a fresh limiter so counts never leak between them., What the code already shows (graphify + reads) (+53 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.10
Nodes (27): PromptEntry, PromptRegistry, PromptSource, check(), main(), promote(), push(), Any (+19 more)

### Community 64 - "ChatTrace"
Cohesion: 0.11
Nodes (15): chat_messages(), ChatTrace, Any, BaseMessage, TraceLabels, One traced call: started by the first model run it sees, finished by the call…, A stream closed before it finished (client left, or the turn's deadline ran…, LangChain messages in our own shape, so the trace reads as role + text. (+7 more)

### Community 65 - "test_retrieval_service.py"
Cohesion: 0.12
Nodes (44): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, NamedTuple, competencies(), embedder_for(), RetrievalService.retrieve with the candidate profile's query (resume-aware-… (+36 more)

### Community 66 - "test_generation_eval.py"
Cohesion: 0.08
Nodes (46): Read your filled-in sheet, print how often each arm ranked first, then post…, run_ranking(), Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview Feedback and Scoring (Slice 6), Functional (+38 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.14
Nodes (45): case_set_problems(), _is_short_items(), _label_problems(), What is wrong with the labelled set, one message each (empty = fine). With…, Every expected and distractor note exists and is eligible for the case's role…, 5. What can go wrong, Affected Files & Patterns, NotePools (+37 more)

### Community 69 - "interviews_job_url_service.py"
Cohesion: 0.11
Nodes (34): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError (+26 more)

### Community 70 - "ErrorResponse"
Cohesion: 0.06
Nodes (36): ErrorResponse, BaseModel, Test Cases, Project Conventions, Project Conventions, Acceptance Criteria, Blockers, Constraints (+28 more)

### Community 71 - "Interviewer"
Cohesion: 0.08
Nodes (50): decide(), ChatModel, UUID, At most two attempts within the decide cap; any failure means "next_question"…, ChatModel, UUID, At most two attempts. Only a reply that came back but broke the contract is…, write() (+42 more)

### Community 72 - "test_chat_chain.py"
Cohesion: 0.14
Nodes (24): 5. What can go wrong, chain(), anyio, BaseModel, parametrize, The provider chain (U3c step 1): `complete_chat`, `complete_structured` and…, Reply, switches() (+16 more)

### Community 73 - "interviews_summary_evals.py"
Cohesion: 0.17
Nodes (22): Check, _dataset_items(), load_summary_cases(), _print_case(), _print_summary(), Any, BaseModel, ChatModel (+14 more)

### Community 74 - "fakes_clients.py"
Cohesion: 0.05
Nodes (40): AgentDispatchError, Exception, The live-voice contract features code against: a ticket to join one room, and…, The vendor failed to build or sign a room token. The message is generic: the…, The vendor failed to send the agent into a room. The message is generic: the…, What a client needs to join: the server URL, a token for one room, the room,…, RoomAccess, RoomTokenError (+32 more)

### Community 75 - "test_speech.py"
Cohesion: 0.10
Nodes (20): answered(), assert_hidden(), code(), fixture, GET /interviews/{id}/questions/{qid}/speech and /messages/{mid}/speech: the…, An owner with a started backend interview: (owner, session_id, first question)., The first question answered: (owner, session_id, q1, the reaction, q2)., row() (+12 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "User"
Cohesion: 0.05
Nodes (53): NotFoundError, User, AuthRepository, AuthService, UUID, Registration, login, token checks and admin bootstrap. Returns the domain…, A user by id, for callers that already hold a verified id (the live agent: the…, Response (+45 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.30
Nodes (11): The text with email addresses and phone numbers replaced by placeholders;…, scrub_contacts(), parametrize, scrub_contacts: email addresses and phone numbers removed before the résumé…, test_a_plain_email_is_removed(), test_an_email_with_plus_dots_and_subdomains_is_removed(), test_phone_numbers_in_common_formats_are_removed(), test_several_contacts_in_one_line_are_all_removed() (+3 more)

### Community 79 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 80 - "interviews_report_render.py"
Cohesion: 0.15
Nodes (30): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+22 more)

### Community 81 - "Implementation Plan: U8b2a — The agent runs a saved interview"
Cohesion: 0.09
Nodes (20): UUID, QuestionSource, Who wrote a stored question: the LLM, or (older sessions, whose questions were…, pick_reaction(), Random, A predefined, neutral acknowledgement for the answer just given; never the same…, ChatContext, Implementation Steps (+12 more)

### Community 82 - "Tracer"
Cohesion: 0.05
Nodes (37): Send what is still buffered, then stop the background exporter. Called once at…, Tracer, ChatModel, The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_with_a_prompt_link_links_its_generation_to_the_prompt(), test_a_call_without_a_link_has_no_prompt_field() (+29 more)

### Community 83 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 84 - "Implementation Steps"
Cohesion: 0.09
Nodes (21): Deviations Found During Implementation, Implementation Plan: SSE Streaming of the Interview Turn (Slice 4), Implementation Steps, Overview, Phase A: plumbing and progress events, Phase B: streaming the question text, Project Rules Applied, Ready to Implement (+13 more)

### Community 85 - "auth_service.py"
Cohesion: 0.10
Nodes (29): hash_password(), verify_password(), AuthController, Request -> service call, domain result -> response schema., get_controller(), login(), me(), post (+21 more)

### Community 86 - "CandidateProfile"
Cohesion: 0.19
Nodes (20): CandidateProfile, BaseModel, The multipart upload: exactly one part, `file`. Extra form fields are refused., ResumeUploadIn, ExpectedProfile, _key(), ProfileScore, BaseModel (+12 more)

### Community 87 - "test_feedback_contract.py"
Cohesion: 0.14
Nodes (39): parse_score_reply(), parse_write_reply(), The score call's closed JSON, checked against the interview it scored. Raises…, The write call's text, slot by slot: every section once and in order, list…, Failures, Langfuse nesting (spec assumption to verify), Scores, U3b1 stage 4 (feedback on LangChain, structured score) vs. the baseline (+31 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.14
Nodes (32): 5. What can go wrong, Let every ready task run (a few loop turns), so a test sees the effect of the…, settle(), `InterviewCall`: the live agent's rules, with fake ports and a hand-advanced…, The candidate's text reaches the call `after` seconds after the last question…, Rig, test_a_blank_answer_submits_nothing_and_the_agent_keeps_listening(), test_a_long_answer_is_not_cut_while_the_candidate_is_still_speaking() (+24 more)

### Community 89 - "FakeProvider"
Cohesion: 0.07
Nodes (84): Check, check_decision(), check_reply(), check_streamed_reply(), load_cases(), pause_for(), Path, Rule checks for one reply. Text checks look at the parsed question, or at the… (+76 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.13
Nodes (32): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+24 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 93 - "test_answer_stream.py"
Cohesion: 0.03
Nodes (71): ErrorBody, Save one whole turn in one commit: advance the session, the answer, the…, AnswerOut, done(), Blockers, Constraints, Edge Cases, Feature: Layered Modules (route -> controller -> service -> repository) (+63 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "QuestionTurn"
Cohesion: 0.04
Nodes (81): BuiltContext, Any, Protocol, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, How many oldest entries may be dropped; everything else is required., Strategy, StrategyOutput, PromptStore (+73 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.21
Nodes (23): IngestError, Exception, Ingestion stopped; the message names the chunk (or the setting) and the reason,…, active(), chunks(), corpus(), FailingOn, interview() (+15 more)

### Community 98 - "load_registry"
Cohesion: 0.14
Nodes (29): load_registry(), StrEnum, Status, _entry(), ok(), fixture, The JSON prompt registry: typed lookup and the guards that keep files, hashes,…, Write `<name>.md` files and a registry describing them; `overrides` patches… (+21 more)

### Community 99 - "InterviewCall"
Cohesion: 0.14
Nodes (13): InterviewCall, VoiceEvent, A final transcript of the candidate's speech. Speech that began before the…, While the candidate is speaking the silence timer waits, so a long answer is…, The candidate left: gathered speech is dropped; a turn already submitted is…, Speech (STT or TTS) stopped working., Say the fixed line if speech still works, then leave. Once only; the interview…, End the job, once. An agent left in the room after its session closed would… (+5 more)

### Community 100 - "interviews_job_url_utils.py"
Cohesion: 0.08
Nodes (30): is_public_address(), True only for a globally routable unicast address., _job_url(), Shape only: http(s), a host, a valid port, no credentials. Whether the address…, _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text() (+22 more)

### Community 101 - "LLMResult"
Cohesion: 0.03
Nodes (121): anyio, pacer(), What every eval task moved onto Langfuse experiments shares (langfuse-…, Local time, as the Langfuse list shows the run's start: the name and the…, `wait()` sleeps `pause` seconds on every call but the first. Called before each…, run_stamp(), as_chain(), log_switch() (+113 more)

### Community 102 - "FakeLangfuse"
Cohesion: 0.06
Nodes (26): contextvars, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Eval log (AI features only), Learn: Prompt registry (one place for prompt versions and routing) (+18 more)

### Community 103 - "interviews_answer_service.py"
Cohesion: 0.09
Nodes (26): anyio_to_thread, ConflictError, InterviewerUnavailableError, QuestionNotCurrentError, Every LLM provider failed (or the reply was unusable) before a question could…, SessionNotInProgressError, bind_log_context(), Adds fields to every later log line of the current request (or, outside a… (+18 more)

### Community 104 - "exception_handlers.py"
Cohesion: 0.17
Nodes (24): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+16 more)

### Community 105 - "Role"
Cohesion: 0.17
Nodes (22): Role, _appears(), ground_profile(), keep(), _normalized(), _phone_or_keep(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing… (+14 more)

### Community 106 - "test_feedback_evals.py"
Cohesion: 0.16
Nodes (19): Grader, main(), Step 8 of the feedback plan: the feedback eval task (`--task feedback`). The…, A fake provider: scores every criterion `value`, quoting the start of each…, _result(), run_main(), scores_on(), test_a_langfuse_outage_does_not_change_the_run() (+11 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.11
Nodes (27): Call, group_requests(), _int(), _json_event(), LogEvent, parse_log(), NamedTuple, Reading the app's own log back: what each request did for an interview, from… (+19 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "interviews_retrieve.py"
Cohesion: 0.20
Nodes (7): _Chunk, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, langchain_core_callbacks, langchain_core_documents, langchain_core_retrievers

### Community 111 - "fake_reply"
Cohesion: 0.08
Nodes (38): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, extract_profile(), ExtractionFailedError, ChatModel, Exception, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the…, Raises ExtractionFailedError, or EmptyProfileError when a valid reply holds no… (+30 more)

### Community 112 - "Feature: Langfuse Tracing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: Langfuse Tracing, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "tests/conftest.py"
Cohesion: 0.07
Nodes (25): health_check(), CurrentUserDep, sqlalchemy_pool, StringIO, tempfile, AppLogs, client(), default_chat_model() (+17 more)

### Community 115 - "merge_note_rankings"
Cohesion: 0.30
Nodes (14): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores., test_a_job_description_fill_note_also_in_the_profile_side_is_kept_once(), test_a_profile_note_the_job_description_already_picked_is_not_repeated() (+6 more)

### Community 116 - "FeedbackCaseResult"
Cohesion: 0.15
Nodes (20): criterion_spread(), feedback_hints_for(), feedback_trace_output(), FeedbackCaseResult, level_gap_check(), _print_case(), The pair's check, or None when there is nothing to compare: no pair, or either…, Per case: the largest gap between the highest and lowest score any one… (+12 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_stream_turn.py"
Cohesion: 0.09
Nodes (49): ActionKnown, What one answer turn of the LLM interviewer hands around: its action, its…, The turn's final action, sent only once nothing can change it (a follow-up only…, The question text streamed so far is taken back: that draft failed, another one…, Reset, Settled, What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase (+41 more)

### Community 120 - "Implementation Steps"
Cohesion: 0.04
Nodes (66): AbstractContextManager, Any, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,…, Run `task` once per item as one Langfuse experiment run (a dataset run the UI… (+58 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "KnowledgeRepository"
Cohesion: 0.09
Nodes (43): KnowledgeRepository, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, _embed(), ingest_corpus(), embedding_text(), NoteChunk, What a chunk is embedded as: its heading, then its text. The heading names the… (+35 more)

### Community 124 - "Project"
Cohesion: 0.24
Nodes (19): candidate_profile_block(), profile_query_text(), The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, Testing Strategy, _profile(), resume-aware-interview Step 2 (seam S1): the profile as prompt text and as… (+11 more)

### Community 125 - "Implementation Plan: U1 structlog (structured JSON logs)"
Cohesion: 0.18
Nodes (10): Approaches Considered, Blockers & Resolutions, Implementation Plan: U1 structlog (structured JSON logs), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 126 - "Changes Made"
Cohesion: 0.09
Nodes (22): fail_undecided(), The decide call gave no usable decision: the turn ends here, before a write…, InterviewerFailedError, Exception, The turn could not produce a question: the decide or the write failed (or the…, Baseline Failures, Changes Made, Completed Steps (+14 more)

### Community 127 - "Deviations from Plan"
Cohesion: 0.13
Nodes (14): NamedTuple, What one summary call gave: the usable summary (None when it can't replace the…, SummaryOutcome, Deviations from Plan, Approaches Considered, FakeChatReply, FakeStreamReply, AIMessage (+6 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.11
Nodes (20): notes_fingerprint(), A short id for the ingested notes: changes when any note changes, not when the…, injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output (+12 more)

### Community 131 - "interviews_evals.py"
Cohesion: 0.04
Nodes (101): anyio_from_thread, InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, _check_question(), HeaderSplit (+93 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "4. How it works"
Cohesion: 0.09
Nodes (31): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _hex_lightness(), _in_reading_order() (+23 more)

### Community 134 - "profile_reply.py"
Cohesion: 0.16
Nodes (16): fit(), ModelProject, ModelRole, BaseModel, The contract for the profile-extraction reply, and the check that enforces it.…, Whitespace tidied, then cut to `max_length` on a word boundary (a single over-…, Tidied, blanks dropped, duplicates merged ignoring case (the first spelling…, RawProfile (+8 more)

### Community 135 - "Blind ranking"
Cohesion: 0.06
Nodes (33): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid, Setup notes-qa-junior (+25 more)

### Community 136 - "setup_logging"
Cohesion: 0.13
Nodes (18): _formatter(), _json(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler (+10 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.05
Nodes (34): 2. Open work on 8a (yours, in this order), 9. Go deeper / Still open, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Goals and edge cases (stand-in for the spec), Implementation Plan: Three New Interview Roles (designer, qa, devops), Implementation Steps (+26 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.10
Nodes (17): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 7. What surprised me, 8. Check your understanding, 9. Still open, Learn: Splitting the interviews dependency wiring (+9 more)

### Community 142 - "app_logs"
Cohesion: 0.05
Nodes (36): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Error Handling, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+28 more)

### Community 143 - "test_prompt_check.py"
Cohesion: 0.14
Nodes (24): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., 5. What can go wrong, shutil, append_to() (+16 more)

### Community 144 - "InterviewsRepository"
Cohesion: 0.04
Nodes (76): InterviewMessage, InterviewQuestion, InterviewSession, A candidate answer or the interviewer's reaction to one question. The questions…, A question as it was shown: written by the LLM, or (older sessions) stored up…, InterviewsRepository, Any, datetime (+68 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "Slices in detail"
Cohesion: 0.18
Nodes (11): Slice 10: Provider fallback chain, Slice 1: Answer → reply (no streaming), Slice 2: Prompts as data + injection safety, Slice 4: SSE streaming, Slice 5: Evals (the habit, made repeatable), Slice 6: Feedback and scoring, Slice 7: Eval maturity (trust the judge, catch regressions), Slice 9: Tool use and agents (+3 more)

### Community 148 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 151 - "Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.17
Nodes (11): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: U8a — LiveKit spike"
Cohesion: 0.11
Nodes (17): Baseline Failures, Changes Made, Check results, Completed Steps, Debug Log, Findings, Implementation: U8a — LiveKit spike, Links (+9 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.12
Nodes (29): embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job…, retrieval_lines() (+21 more)

### Community 156 - "Implementation Plan: Start an Interview (backend)"
Cohesion: 0.11
Nodes (18): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Start an Interview (backend), Module Structure & Layer Rules, Overview, Project Rules Applied, Ready to Implement (+10 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.11
Nodes (17): wait(), 7. What surprised me, Eval log, 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log (+9 more)

### Community 160 - "test_live_turn_service.py"
Cohesion: 0.14
Nodes (30): Acknowledge, CallRefused, The agent can't run this room. `reason`: `bad_room`, `not_found` or…, Spoken at once when an answer is submitted; never saved., The turn is saved: the saved reaction and the next question, or on completion…, SpeakAfterSave, candidate_rows(), opened() (+22 more)

### Community 161 - "Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Eval log (+5 more)

### Community 162 - "GoogleEmbedder"
Cohesion: 0.05
Nodes (72): EmbeddingKind, EmbeddingResult, EmbeddingSizeError, BaseModel, StrEnum, The embedding contract features code against, separate from the chat model. An…, A vector of another length than configured. Vectors of different sizes can't be…, GoogleEmbedder (+64 more)

### Community 163 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 164 - "test_posting_summaries.py"
Cohesion: 0.29
Nodes (13): fill_summaries(), main(), ChatModel, Path, The postings with a summary added where there was none, and one message per…, save_postings(), posting(), The posting-summaries command (U5a): the app's own summary call, once per… (+5 more)

### Community 165 - "audio_container"
Cohesion: 0.28
Nodes (13): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+5 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "Implementation Plan: U8f — Live call screen"
Cohesion: 0.09
Nodes (20): Clock, Protocol, Done when the line has been played or interrupted. Raises when speech is not…, Room, Speaker, Affected Files & Patterns, Approaches Considered, Architecture & Design (+12 more)

### Community 169 - "test_start_with_profile.py"
Cohesion: 0.22
Nodes (17): 5. What can go wrong, embedder(), first_question(), profile_of(), fixture, Starting an interview with the candidate's profile (resume-aware-interview Step…, A synthetic profile whose every free-text field carries `marker`, so a leak…, sent() (+9 more)

### Community 170 - "topic_order_verdicts"
Cohesion: 0.21
Nodes (16): U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), parametrize, ranked(), U5d: which input cases keep the topic-order prompt, from the blind ranking of…, group -> (setups O is first in, setups S is first in); returns (firsts, groups)., test_a_resume_case_that_is_behind_blocks_the_shared_prompt_even_if_the_pool_is_won(), test_a_tie_or_a_loss_keeps_the_shipped_prompt() (+8 more)

### Community 171 - "test_prompt_sync.py"
Cohesion: 0.17
Nodes (18): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing() (+10 more)

### Community 172 - "LlmSettings"
Cohesion: 0.12
Nodes (14): LlmSettings, model_validator, Path, Self, Build every group from the environment and `env_file` (`None`: the environment…, 4. How it works, Final results (2026-11-29), field_validator (+6 more)

### Community 173 - "4. How it works"
Cohesion: 0.11
Nodes (20): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+12 more)

### Community 174 - "Implementation Steps"
Cohesion: 0.08
Nodes (33): get_synthesizer(), get_transcriber(), Request dependencies for the AI services every feature shares, built once at…, Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when no Deepgram key is configured…, Protocol, Transcriber, Protocol (+25 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "Learn: Settings in groups, owned by the code that uses them"
Cohesion: 0.12
Nodes (16): Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, SpeechSettings, SttSettings, TtsSettings, 1. Why it exists, 2. What it is (+8 more)

### Community 177 - "parse_profile_reply"
Cohesion: 0.29
Nodes (16): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, parametrize, parse_profile_reply: the model's JSON -> a capped, cleaned CandidateProfile, or…, reply(), test_a_fenced_reply_is_read(), test_a_reply_outside_the_schema_is_invalid(), test_a_reply_that_is_not_one_json_object_is_invalid() (+8 more)

### Community 178 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 179 - "run_rag_task"
Cohesion: 0.12
Nodes (18): Namespace, run_rag_task(), _session(), 13. Phase 2 real runs (yours), Baseline Failures, Changes Made, Current Step, Deviations from Plan (+10 more)

### Community 180 - "hint_for"
Cohesion: 0.17
Nodes (12): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the…, reason_codes(), test_a_rate_limit_hint_says_it_is_not_a_quality_problem(), test_every_other_failure_has_a_hint() (+4 more)

### Community 181 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 182 - "build_context_manager"
Cohesion: 0.05
Nodes (63): lifespan(), The labelled text the write call is asked for (the parser reads it back…, build_context_manager(), FeedbackScoreInputs, FeedbackWriteInputs, NamedTuple, A main-question write that carries the interview's own data: reference notes…, How many notes and whether the profile went into this write (numbers only, for… (+55 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "Feature: Settings refactor (grouped, owned by their users)"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: Settings refactor (grouped, owned by their users), Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 185 - "test_realtime_livekit.py"
Cohesion: 0.07
Nodes (34): build_agent_dispatcher(), build_room_token_issuer(), Room tokens for live voice; None unless the LiveKit URL, key and secret are all…, Sends the interviewer agent into a room on every join; None unless the LiveKit…, LiveKitAgentDispatcher, LiveKitTokenIssuer, LiveKit room tokens, signed locally (no network call). The grant is the least a…, Asks LiveKit to send the named agent into a room (explicit dispatch). A token's… (+26 more)

### Community 186 - "Feature: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal, Non-Functional (+5 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.29
Nodes (10): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds(), test_a_write_retry_is_skipped_below_the_retry_minimum() (+2 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "ReplyAttempts"
Cohesion: 0.09
Nodes (23): BaseModel, T, UUID, At most two attempts of the write call only. Failing is fine: the template…, `schema` set: a structured call (the model fills it; `parse` still checks the…, Iterate to get `(attempt, seconds_left)` for each reply attempt that may start.…, ReplyAttempts, An extra set of runs (not used for the verdict) (+15 more)

### Community 190 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 191 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.15
Nodes (16): Testing Strategy, Baseline Failures, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module), Baseline Failures, Baseline Failures, Baseline Failures, Baseline Failures, Baseline Failures (+8 more)

### Community 193 - "test_reply_contract.py"
Cohesion: 0.06
Nodes (61): Slice 3: Structured follow-up decisions, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open (+53 more)

### Community 203 - "test_write.py"
Cohesion: 0.31
Nodes (16): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried() (+8 more)

### Community 207 - "run_feedback"
Cohesion: 0.14
Nodes (16): feedback_dataset_items(), feedback_run_scores(), FeedbackSummary, _post_spread(), _print_summary(), Any, ChatModel, Namespace (+8 more)

### Community 210 - "Implementation: U5d — Focus the questions"
Cohesion: 0.10
Nodes (19): 4 (done) → waiting for the maintainer, Baseline Failures, Check results, Current Step, Debug Log, Implementation: U5d — Focus the questions, Known Issues, Links (+11 more)

### Community 212 - "test_decide.py"
Cohesion: 0.29
Nodes (17): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build() (+9 more)

### Community 220 - "check_sdks"
Cohesion: 0.15
Nodes (15): Review, check_sdks(), _imports(), _is_agent_folder(), _is_allowed_in_agent(), _is_llm_library(), parametrize, Every import of LangChain or a vendor SDK in an `app/` file outside `app/ai/`… (+7 more)

### Community 221 - "Backend design and operations"
Cohesion: 0.33
Nodes (5): API design and versioning, Backend design and operations, Caching and scaling reads, Data consistency and transactions, Observability and incidents

### Community 222 - "UX design and engineering collaboration"
Cohesion: 0.25
Nodes (7): Checking feasibility with engineers, Clear wording in forms and instructions, From requirements to user flows, Measuring whether a design worked, Usability testing and reporting findings, User research that changes a design, UX design and engineering collaboration

### Community 223 - "Backend fundamentals"
Cohesion: 0.40
Nodes (4): Backend fundamentals, Debugging a failing request, HTTP and REST basics, SQL and data modelling

### Community 224 - "Data engineering"
Cohesion: 0.40
Nodes (4): Data engineering, Data quality and contracts, Modelling for analytics, Pipelines and orchestration

### Community 225 - "Data fundamentals"
Cohesion: 0.40
Nodes (4): Cleaning messy data, Communicating a result, Data fundamentals, SQL for analysis

### Community 226 - "Frontend architecture"
Cohesion: 0.40
Nodes (4): Frontend architecture, Performance and Core Web Vitals, State management at scale, Testing user interfaces

### Community 227 - "Frontend fundamentals"
Cohesion: 0.40
Nodes (4): Component state, Frontend fundamentals, HTML, CSS and accessibility, JavaScript and the DOM

### Community 228 - "Full-stack delivery"
Cohesion: 0.40
Nodes (4): API contracts between client and server, End-to-end feature ownership, Full-stack delivery, Security across the stack

### Community 229 - "Full-stack fundamentals"
Cohesion: 0.40
Nodes (4): A feature from form to database, Full-stack fundamentals, Reading a stack trace, Sessions and authentication basics

### Community 230 - "Behavioral notes for early-career candidates"
Cohesion: 0.40
Nodes (4): Behavioral notes for early-career candidates, Learning and asking for help, Taking feedback, Working on a team project

### Community 231 - "Behavioral notes for experienced candidates"
Cohesion: 0.40
Nodes (4): Behavioral notes for experienced candidates, Disagreement and influence, Ownership and delivery, Raising others

### Community 232 - "Mobile architecture and releases"
Cohesion: 0.40
Nodes (4): Mobile architecture and releases, Offline-first and sync, Performance and battery, Releases and crash management

### Community 233 - "Mobile fundamentals"
Cohesion: 0.40
Nodes (4): App lifecycle, Layouts across screen sizes, Mobile fundamentals, Networking on unreliable connections

### Community 234 - "Role"
Cohesion: 0.09
Nodes (24): StrEnum, Role, _assert_401(), parametrize, test_bad_tokens_are_token_invalid(), test_expired_token_is_token_expired(), test_forged_admin_claim_does_not_grant_access(), test_guards_allow_or_forbid_by_db_role() (+16 more)

### Community 235 - "Communication and priorities"
Cohesion: 0.50
Nodes (3): Communication and priorities, Explaining technical work, Prioritising under pressure

### Community 236 - "Engineering habits"
Cohesion: 0.50
Nodes (3): Code review, Engineering habits, Testing strategy

### Community 237 - "Senior judgement"
Cohesion: 0.50
Nodes (3): Ambiguous problems, Senior judgement, Technical direction

### Community 238 - "Implementation: U3a LangChain foundation + first chains"
Cohesion: 0.12
Nodes (15): 9 -> 10. Stop: user-run comparison evals, Check results, Completed Steps, Current Step, Debug Log, Implementation: U3a LangChain foundation + first chains, Known Issues, Links (+7 more)

### Community 239 - "Design fundamentals"
Cohesion: 0.29
Nodes (6): Accessibility basics, Design fundamentals, Handing a design to developers, Taking critique, User flows and wireframes, Visual hierarchy and layout

### Community 240 - "DevOps fundamentals"
Cohesion: 0.29
Nodes (6): Cloud basics, Containers with Docker, DevOps fundamentals, Git and a first CI pipeline, Linux and shell basics, Reading logs and basic monitoring

### Community 241 - "Test strategy and quality leadership"
Cohesion: 0.29
Nodes (6): Leading a release sign-off, Quality gates in CI and releases, Quality metrics that matter, Risk-based test planning, Test strategy and quality leadership, What to automate and the test pyramid

### Community 242 - "Quality assurance basics"
Cohesion: 0.29
Nodes (6): Quality assurance basics, Raising edge cases before code exists, Regression and cross-platform testing, Test case design techniques, Verifying an API and the data behind a screen, Writing a reproducible bug report

### Community 243 - "Writing a knowledge-base note (guide)"
Cohesion: 0.33
Nodes (5): Check a note before ingesting (reads the file only; no database, no API call), Rules the ingest CLI enforces (a broken rule refuses the whole file), What makes a section good, Where real material comes from, Writing a knowledge-base note (guide)

### Community 244 - "Embedder"
Cohesion: 0.15
Nodes (10): Embedder, Protocol, 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding, Slice 8: Embeddings and RAG (split into 8a to 8e) (+2 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.11
Nodes (18): ProviderConfig, BaseModel, One listed provider, resolved from its vendor settings., Assertion edits for renamed setting paths (AC10), Completed Steps, Current Step, Debug Log, Deviations from Plan (+10 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 249 - "interviews_shared_dependencies.py"
Cohesion: 0.07
Nodes (57): get_chat_model(), get_tracer(), ChatModel, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); a disabled tracer when the lifespan…, RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., get_db() (+49 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 252 - "test_note_rubric_warnings.py"
Cohesion: 0.25
Nodes (13): header(), parametrize, Rubric checks at ingest (U5d step 1; AC1, EC1-EC3): a section judges an answer…, test_a_section_with_one_strong_and_one_weak_answer_has_no_warning(), test_each_problem_is_its_own_warning_and_the_section_is_still_ingested(), test_lowercase_words_in_a_sentence_are_not_answers(), test_neither_strong_nor_weak_is_one_warning_naming_both(), test_no_strong_answer_is_one_warning() (+5 more)

### Community 253 - "FeedbackSettings"
Cohesion: 0.27
Nodes (14): FeedbackSettings, End-of-interview feedback: a score call, then a write call, under one budget…, env(), fixture, MonkeyPatch, parametrize, Path, test_a_live_agent_setting_must_be_above_zero() (+6 more)

### Community 255 - "test_layers.py"
Cohesion: 0.20
Nodes (18): ast, 5. What can go wrong, _one(), The layer rules of app/modules (CLAUDE.md, "Architecture"): route -> controller…, test_a_feature_importing_another_features_repository_is_reported(), test_a_feature_importing_another_features_tooling_is_reported(), test_a_layer_file_left_at_a_module_root_is_reported(), test_a_service_may_use_the_core_chat_model_alias() (+10 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "case"
Cohesion: 0.23
Nodes (14): feedback_scores_for(), (name, value, comment) per check, plus `valid_reply` and `case_passed`. An…, case(), run_feedback_case(), test_a_case_in_its_band_passes_every_check(), test_a_provider_error_is_the_cases_error(), test_an_errored_case_scores_only_validity_and_the_verdict(), test_quotes_rejected_on_both_attempts_make_the_case_an_error() (+6 more)

### Community 258 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 259 - "interviews_constants.py"
Cohesion: 0.03
Nodes (145): prompt_registry(), The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, The app's registry, loaded once per process., InterviewerInputs, What the interview LLM calls send: the tasks and strategies registered with the…, Plain values for one interviewer or decide call., Data, InterviewType (+137 more)

### Community 260 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 261 - "Implementation: U8b1 — Live token route"
Cohesion: 0.09
Nodes (20): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: a ticket into one LiveKit room (U8b1 live token route) (+12 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 264 - "feedback_score_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 265 - "Implementation: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Interview History List (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 266 - "Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?), Links, Open Questions (+6 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "uuid"
Cohesion: 0.03
Nodes (65): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so… (+57 more)

### Community 270 - "Implementation Plan: Error Handling"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied, Ready to Implement (+5 more)

### Community 271 - "Implementation: U4 Prompt Registry"
Cohesion: 0.13
Nodes (14): 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U4 Prompt Registry, Known Issues, Links (+6 more)

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 273 - "test_ai_config.py"
Cohesion: 0.17
Nodes (40): EmbeddingsSettings, Reference-note retrieval, through Gemini's native endpoint. The key is…, env(), _google(), _load(), fixture, MonkeyPatch, parametrize (+32 more)

### Community 274 - "Learn: Agentic workflow patterns (reflection, tool use, bounded autonomy)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 275 - "Implementation Plan: Agentic Workflow v2"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Agentic Workflow v2, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 276 - "interviewer_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 277 - "interviewer_v3.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 290 - "Blind ranking"
Cohesion: 0.40
Nodes (4): Blind ranking, Setup neither-frontend-senior, X, Y

### Community 291 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 292 - "interviewer_v4.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 293 - "test_get_interview.py"
Cohesion: 0.15
Nodes (5): fixture, parametrize, An owner with one started 3-question interview; returns (owner, POST response…, started(), test_interview_routes_document_error_responses()

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+5 more)

### Community 296 - "._generate"
Cohesion: 0.50
Nodes (3): Any, BaseMessage, ChatResult

### Community 297 - "FakeSdk"
Cohesion: 0.19
Nodes (6): Skills Consulted, Testing Strategy, Constraints, FakeSdk, The slice of the Langfuse SDK the sync uses. A label lives on one version of a…, The registry version that carries `label` on this prompt.

### Community 298 - "interview_report.py"
Cohesion: 0.13
Nodes (22): render_text(), html_target(), main(), Path, UUID, Print the cost, effectiveness and efficiency of the interviewer. Numbers and…, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order. (+14 more)

### Community 299 - "RecordingClient"
Cohesion: 0.12
Nodes (10): stream(), submit_the_same_answer_elsewhere(), fresh_limiter(), owner(), fixture, Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, Fake wall clock for the claim token and the stale takeover., recording() (+2 more)

### Community 300 - "interviewer_v6.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 301 - "interviewer_v6_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 302 - "interviewer_v7.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 303 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.15
Nodes (12): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 304 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.10
Nodes (34): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, 5. What can go wrong, anyio_backend(), _Broken, code_of() (+26 more)

### Community 309 - "test_turn_unavailable.py"
Cohesion: 0.23
Nodes (12): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+4 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+1 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "build_usage_report"
Cohesion: 0.35
Nodes (11): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums(), test_no_percentiles_without_llm_turns() (+3 more)

### Community 316 - "Feature: U5d — Focus the questions"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions, Functional, Goal, Non-Functional (+6 more)

### Community 317 - "Implementation: U3b2 — Retrieval on LangChain"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Current Step, Debug Log, Implementation: U3b2 — Retrieval on LangChain, Known Issues, Links, Open Questions (+4 more)

### Community 318 - "test_eval_runs.py"
Cohesion: 0.12
Nodes (26): final_line(), git_commit(), CompletedProcess, The console's last line: which Langfuse runs to open, or why nothing was…, The short commit hash, `-dirty` when the working tree has changes, `unknown`…, `--note` as the run's description: blank gives none, a long one is cut., run_description(), ExperimentRun (+18 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 322 - "run_name"
Cohesion: 0.11
Nodes (18): Unique per command, repeat and arm (Langfuse merges runs that share a name on…, run_name(), Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional (+10 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "run_cases"
Cohesion: 0.20
Nodes (10): _evaluation(), Any, Score, Run every case once, in order, as one Langfuse experiment run; whatever the run…, run_cases(), item_scores(), C, 6. Try it yourself (+2 more)

### Community 325 - "stream_chat"
Cohesion: 0.05
Nodes (59): Any, ChatModel, Runnable, TraceLabels, `prompt | model` streamed: text chunks, then the LLMResult. Raises an LLMError…, stream_chat(), _RawScoreReply, At most two attempts; a retry only for a reply that came back but broke the… (+51 more)

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "Learnings: U5n — Make the notes help"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04) (+5 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "Learn: Knowledge-base RAG for the question writer (Slice 8a)"
Cohesion: 0.11
Nodes (18): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, Learn: Knowledge-base RAG for the question writer (Slice 8a), Edge Cases (+10 more)

### Community 330 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 331 - "Setup long-job-description-frontend-junior+resume"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior+resume, X, Y

### Community 332 - "Setup near-empty-data-intern"
Cohesion: 0.67
Nodes (3): Setup near-empty-data-intern, X, Y

### Community 333 - "Setup near-empty-data-intern+resume"
Cohesion: 0.67
Nodes (3): Setup near-empty-data-intern+resume, X, Y

### Community 334 - "Setup neither-backend-junior"
Cohesion: 0.67
Nodes (3): Setup neither-backend-junior, X, Y

### Community 335 - "FakeSynthesizer"
Cohesion: 0.20
Nodes (7): BaseModel, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip., SynthesisResult, Affected Files & Patterns, FakeSynthesizer, Scripted clips (bytes, a full result, or an error), one per call; records each…

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - ".routes"
Cohesion: 0.13
Nodes (16): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+8 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Implementation: U8b2a — The agent runs a saved interview"
Cohesion: 0.12
Nodes (15): 9. Live run and learnings (maintainer; learnings.md written with the results pending), Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U8b2a — The agent runs a saved interview, Known Issues, Links (+7 more)

### Community 341 - "LLMError"
Cohesion: 0.03
Nodes (88): LLMError, Exception, Base for every provider failure. `retryable` marks faults that may pass on…, Attempted, _Call, _OutOfTime, parse_retry_after(), BaseException (+80 more)

### Community 344 - "Feature: U3b2 — Retrieval on LangChain"
Cohesion: 0.17
Nodes (11): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3b2 — Retrieval on LangChain, Goal, Non-Functional, Problem (+3 more)

### Community 347 - "Implementation Plan: U5d — Focus the questions"
Cohesion: 0.17
Nodes (11): Approaches Considered, Blockers & Resolutions, Implementation Plan: U5d — Focus the questions, Moved to PM1 (post-MVP; not part of U5d), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 348 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 354 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 361 - "Setup notes-devops-senior"
Cohesion: 0.67
Nodes (3): Setup notes-devops-senior, X, Y

### Community 362 - "Setup notes-fullstack-mid"
Cohesion: 0.67
Nodes (3): Setup notes-fullstack-mid, X, Y

### Community 363 - "Setup notes-mobile-mid"
Cohesion: 0.67
Nodes (3): Setup notes-mobile-mid, X, Y

### Community 364 - "Setup notes-qa-junior"
Cohesion: 0.67
Nodes (3): Setup notes-qa-junior, X, Y

### Community 365 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "Nearest"
Cohesion: 0.22
Nodes (10): Nearest, NamedTuple, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever, BaseRetriever, CallbackManagerForRetrieverRun, 4. How it works: one interview start, through the code, Acceptance Criteria (+2 more)

### Community 368 - "Feature: Role-Based Access Control (single JWT)"
Cohesion: 0.18
Nodes (10): Blockers, Constraints, Feature: Role-Based Access Control (single JWT), Goal, Non-Functional, Out of Scope, Problem, Requirements (+2 more)

### Community 369 - "Slices in detail"
Cohesion: 0.13
Nodes (14): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, Slices in detail, U0: Baselines (+6 more)

### Community 370 - ".validate"
Cohesion: 0.12
Nodes (11): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding (+3 more)

### Community 371 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+6 more)

### Community 372 - "Implementation Steps"
Cohesion: 0.07
Nodes (42): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_agent_dispatcher(), get_room_token_issuer(), Request, Built once at startup (app lifespan); None when LiveKit is not configured or…, Built once at startup (app lifespan); None when LiveKit is not configured or…, AgentDispatcher (+34 more)

### Community 373 - "Setup strong-backend-mid-no-jd+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid-no-jd+resume, X, Y

### Community 374 - "Setup strong-backend-mid+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid+resume, X, Y

### Community 375 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Job URL (Slice 8b), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 376 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "LLMRateLimitError"
Cohesion: 0.06
Nodes (52): LLMRateLimitError, LLMRequestError, Other 4xx (bad key, bad request): retrying sends the same broken request again., _from_status(), _google_error(), _mapped(), BaseException, Map what the LangChain/Gemini call layer raises to our LLMError types (spec… (+44 more)

### Community 381 - "Implementation: Langfuse Tracing"
Cohesion: 0.17
Nodes (11): Baseline Failures, Commit message suggestion, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 382 - "url"
Cohesion: 0.13
Nodes (16): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+8 more)

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links, Open Questions (+5 more)

### Community 385 - "Learn: the live call screen (U8f)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 386 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.14
Nodes (13): Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 387 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Ready to Implement, Skills Consulted (+2 more)

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 390 - "test_tracing_lifespan.py"
Cohesion: 0.20
Nodes (7): fastapi_testclient, The app lifespan runs the prompt check before anything else (prompt-registry…, The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 391 - "Implementation Plan: UUID primary keys"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: UUID primary keys, Overview, Project Rules Applied, Ready to Implement, Requirements (no spec; derived) -> Implementation (+2 more)

### Community 392 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 393 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

### Community 394 - "QuestionMoved"
Cohesion: 0.17
Nodes (11): QuestionMoved, The question was answered elsewhere (a lost race): the current question, or the…, 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+3 more)

### Community 395 - "SafeFetcher"
Cohesion: 0.07
Nodes (22): _decode(), FetchError, BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach…, Scheme, credentials, port and every resolved address. Returns the address to…, One hop: a page, or the redirect's Location to check next. (+14 more)

### Community 396 - "._provider_call"
Cohesion: 0.31
Nodes (6): _message(), AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 397 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 398 - "prompt_template"
Cohesion: 0.19
Nodes (17): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, ChatPromptTemplate, 7. What surprised me, Eval log, build(), parametrize, The shared prompt loader (prompt-registry AC9, EC13) and the text -> LangChain… (+9 more)

### Community 399 - "test_context_controller.py"
Cohesion: 0.36
Nodes (10): candidate_messages(), noted(), run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer(), test_notes_never_appear_in_responses_or_logs() (+2 more)

### Community 400 - "FeedbackOut"
Cohesion: 0.27
Nodes (7): FeedbackController, UUID, The feedback and True when generated now (201), False when it was already…, get_feedback_controller(), FeedbackOut, The stored feedback. Scores and text only once `generated`; `enough_evidence`…, FeedbackServiceDep

### Community 401 - "interviewer_v13.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 402 - "interviewer_v11.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 403 - "interviewer_v11_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 404 - "interviewer_v12.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 405 - "interviewer_v12_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 406 - "Feature: U8f — Live call screen"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8f — Live call screen, Functional, Goal, Non-Functional (+5 more)

### Community 407 - "Outage"
Cohesion: 0.27
Nodes (7): _after_save(), Outage, UUID, VoiceEvent, Yields `Acknowledge` first, then exactly one closing event. Never raises: a…, The interview as it stands after another submit won: its current question, or…, The turn failed and nothing was saved. `code` is a stable code, never text from…

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 410 - "InterviewFeedback"
Cohesion: 0.14
Nodes (12): InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, The first claim of an interview's feedback. False when another request inserted…, 1. Why it exists, 2. What it is, 3. When to use it, 8. Check your understanding, 9. Go deeper / Still open (+4 more)

### Community 411 - "GroupVariety"
Cohesion: 0.24
Nodes (10): GroupVariety, A group's topic variety: per arm, the mean over its setups of the distinct…, `groups`: setup -> input case; `competencies`: arm -> setup -> each repeat's…, variety_summary(), comps(), A filled-in two-arm sheet, its key and its groups sidecar; `ranked` maps a…, One setup's per-repeat competencies, written "ab" for ["a", "b"]., test_variety_is_the_group_mean_of_distinct_competencies_and_a_margin_is_its_repeat_spread() (+2 more)

### Community 412 - "fakes_live.py"
Cohesion: 0.10
Nodes (10): Event, FakeRoom, FakeSleep, FakeSpeaker, FakeTurns, VoiceEvent, Test doubles for the live agent's ports (U8b2a): a speaker, a room, a scripted…, Records every line as (text, interruptible). A line whose text is in `hold`… (+2 more)

### Community 413 - "Implementation Plan: Follow-up Questions (decide / write split)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Follow-up Questions (decide / write split), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 414 - "5. What can go wrong"
Cohesion: 0.25
Nodes (9): 5. What can go wrong, 6. Try it yourself, check_ai(), Every `app/ai` import of a feature module (`app.modules...`): the AI package is…, test_a_core_file_importing_the_ai_package_is_reported(), test_an_ai_file_importing_a_feature_module_is_reported(), test_an_ai_file_importing_only_core_and_its_own_package_is_clean(), test_app_ai_and_a_feature_ai_folder_at_any_depth_may_import_langchain_and_vendor_sdks() (+1 more)

### Community 415 - "test_agent_livekit.py"
Cohesion: 0.05
Nodes (52): Agent, AgentSession, attach_events(), on_close(), on_error(), spawn(), InterviewerAgent, JobRoom (+44 more)

### Community 416 - "interviews_knowledge_ingest.py"
Cohesion: 0.13
Nodes (22): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), main(), _parser(), ArgumentParser, Ingest the reference notes into the database (knowledge-base RAG). uv run…, langchain_text_splitters (+14 more)

### Community 417 - "Implementation Plan: Role-Based Access Control (single JWT)"
Cohesion: 0.22
Nodes (8): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Role-Based Access Control (single JWT), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Trade-offs & Rationale

### Community 418 - "profile_service.py"
Cohesion: 0.08
Nodes (26): ProfileExtractionFailedError, ProfileNotFoundError, Over the byte, page or unzipped-size limit of a résumé upload., Not a PDF or a Word document by its content (the file name is never trusted)., Encrypted, corrupt, scanned, too little text, or no usable profile in it., The model gave no valid profile after the retry, timed out, or the provider…, ResumeTooLargeError, ResumeUnreadableError (+18 more)

### Community 419 - "test_retrieve.py"
Cohesion: 0.31
Nodes (7): Chunk, NamedTuple, The vector retriever (U3b2 Step 4, AC3): a LangChain `BaseRetriever` over the…, recording_search(), test_invoke_returns_documents_in_search_order_carrying_id_competency_text_and_score(), test_nearest_returns_plain_chunks_and_applies_no_similarity_floor(), test_nothing_found_is_an_empty_list()

### Community 420 - "main"
Cohesion: 0.08
Nodes (31): build_file(), case_scores(), CaseResult, EvalCase, load_cases(), main(), run_one(), _parser() (+23 more)

### Community 421 - "_Stt"
Cohesion: 0.22
Nodes (5): The speech-to-text seam of a test: a scripted transcriber and a fresh per-test…, LiveKit refuses to send the agent., No LiveKit configured for dispatching., No transcriber configured (DEEPGRAM_API_KEY blank)., _Stt

### Community 422 - "Learn: The `app/ai/` package (AI code organised by capability)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: The `app/ai/` package (AI code organised by capability)

### Community 423 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.25
Nodes (7): Approaches Considered, Blockers & Resolutions, Implementation Plan: U4 Prompt Registry, Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation

### Community 424 - "U0 baselines"
Cohesion: 0.18
Nodes (10): Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines, U5a baselines (new retrieval case set; notes vs no notes) (+2 more)

### Community 425 - ".stream"
Cohesion: 0.36
Nodes (3): ReasoningEffort, Reply, A text reply is streamed word by word; a FakeStream as scripted. An LLMError…

### Community 426 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 427 - "Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)"
Cohesion: 0.29
Nodes (6): 1. Where 8a stands, 3. Commands, 4. Environment gotchas, 5. Test baseline to compare against, 7. Reference material, Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)

### Community 428 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 429 - "Langfuse Prompt Migration"
Cohesion: 0.33
Nodes (5): 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites

### Community 431 - "test_llm_fixture.py"
Cohesion: 0.33
Nodes (9): _ask(), parametrize, The `llm` fixture (U3b1): the chat model the app gets serves every task,…, _streamed(), test_a_scripted_error_reaches_the_chat_model_caller_unchanged(), test_one_write_script_serves_blocking_and_streamed_calls_in_order(), test_the_chat_model_routes_by_system_prompt(), test_the_summary_goes_to_its_own_chat_fake() (+1 more)

### Community 432 - "get_current_user"
Cohesion: 0.33
Nodes (6): get_current_user(), Depends, AuthServiceDep, bearer_scheme, Architecture & Design, HTTPAuthorizationCredentials

### Community 433 - "Langfuse Prompt Migration"
Cohesion: 0.33
Nodes (5): 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites

### Community 434 - "check_core"
Cohesion: 0.33
Nodes (6): Skills Consulted During Implementation, check_core(), Every `app/core` import of a feature module (`app.modules...`) or of…, test_a_core_file_importing_a_feature_module_is_reported(), test_a_core_file_importing_only_core_and_libraries_is_clean(), test_the_real_core_imports_no_feature_module()

### Community 435 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 436 - "test_keyterms.py"
Cohesion: 0.47
Nodes (5): parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text()

### Community 437 - ".chat"
Cohesion: 0.40
Nodes (4): 1. Inventory every prompt (before writing any code), 1. Inventory every prompt (before writing any code), Constraints, LLMStream

### Community 438 - ".__call__"
Cohesion: 0.40
Nodes (3): Receive, Scope, Send

### Community 439 - "load_feedback_cases"
Cohesion: 0.40
Nodes (5): load_feedback_cases(), Path, parametrize, test_a_badly_labelled_case_is_rejected(), test_a_pair_must_name_an_earlier_case()

### Community 440 - "_group_verdict"
Cohesion: 0.70
Nodes (5): _check_verdict(), _group_verdict(), GroupVerdict, _tally(), _too_few()

### Community 441 - "_print_group_verdicts"
Cohesion: 0.60
Nodes (5): _print_group_verdicts(), RankingReport, A U5n sheet: the verdict and topic variety of each input case, from the run's…, test_ranking_a_u5d_sheet_prints_which_prompt_each_case_keeps(), test_ranking_r_prints_it_against_each_other_arm_on_the_resume_cases()

### Community 442 - "EmptyProfileError"
Cohesion: 0.50
Nodes (4): EmptyProfileError, Exception, No skills and no roles: not a résumé we can use (refused as unreadable, nothing…, Layer test and the note parser (step 7)

### Community 443 - "experiments"
Cohesion: 0.50
Nodes (4): case(), experiments(), fixture, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…

### Community 447 - "_Usage"
Cohesion: 0.67
Nodes (3): The four usage fields of FeedbackCaseResult, so `**_usage(...)` is checked…, _Usage, TypedDict

### Community 449 - "lf"
Cohesion: 0.67
Nodes (3): lf(), fixture, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse…

## Knowledge Gaps
- **1685 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1680 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3683 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **67 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `FakeEmbedder`, `interviews_evals.py`, `AppError`, `FakeChatModel`, `interviews_constants.py`, `AnswerService`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `interviews_feedback_evals.py`, `main`, `GoogleEmbedder`, `test_chat.py`, `Completed Steps`, `interviews_rag_evals.py`, `test_chat_contract.py`, `llm`, `Implementation Steps`, `test_speech_contracts.py`, `test_gateway.py`, `ChatTrace`, `stream_chat`, `Interviewer`, `test_chat_chain.py`, `fakes_clients.py`, `User`, `FakeSynthesizer`, `Implementation Plan: U8b2a — The agent runs a saved interview`, `Implementation Steps`, `Feature: U3b2 — Retrieval on LangChain`, `FakeProvider`, `Cuewise BE — Project Instructions`, `LLMResult`, `fake_reply`, `Feature: Langfuse Tracing`, `LLMRateLimitError`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `test_stream_turn.py`, `KnowledgeRepository`, `Changes Made`, `Deviations from Plan`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Why does `Tracer` connect `Tracer` to `test_langchain_behaviour.py`, `FakeEmbedder`, `interviews_evals.py`, `interviews_constants.py`, `FakeChatModel`, `AnswerService`, `test_tracing_lifespan.py`, `pytest`, `test_summary_evals.py`, `InterviewsRepository`, `interviews_schema.py`, `5. What can go wrong`, `test_feedback_endpoint.py`, `decision`, `interviews_feedback_evals.py`, `main`, `test_live_turn_service.py`, `test_chat.py`, `InputCase`, `Completed Steps`, `main`, `interviews_rag_evals.py`, `test_chat_contract.py`, `test_prompt_sync.py`, `llm`, `Implementation Steps`, `RecordingClient`, `profile_dependencies.py`, `run_rag_task`, `build_context_manager`, `test_ranking_verdict.py`, `experiments`, `test_tracing_routes.py`, `test_eval_runs.py`, `prompts_sync.py`, `ChatTrace`, `test_generation_eval.py`, `run_name`, `run_cases`, `test_chat_chain.py`, `interviews_summary_evals.py`, `test_write.py`, `run_feedback`, `test_decide.py`, `FakeProvider`, `test_prompt_store.py`, `QuestionTurn`, `LLMResult`, `FakeLangfuse`, `interviews_answer_service.py`, `test_feedback_evals.py`, `KnowledgeRepository`, `fake_reply`, `Implementation Steps`, `interviews_shared_dependencies.py`, `LLMRateLimitError`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Why does `FakeChatModel` connect `FakeChatModel` to `FakeEmbedder`, `interviews_constants.py`, `Implementation: AI module restructure`, `AnswerService`, `pytest`, `test_summary_evals.py`, `test_chat.py`, `test_posting_summaries.py`, `main`, `Learn: The `app/ai/` package (AI code organised by capability)`, `test_chat_contract.py`, `llm`, `build_context_manager`, `Learn: a provider fallback chain (U3c, built; real-model runs pending)`, `interviews/conftest.py`, `test_retrieval_case_set.py`, `stream_chat`, `Interviewer`, `test_chat_chain.py`, `test_write.py`, `.routes`, `Implementation Plan: U8b2a — The agent runs a saved interview`, `Tracer`, `test_decide.py`, `FakeProvider`, `LLMResult`, `FakeLangfuse`, `fake_reply`, `tests/conftest.py`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `Implementation Steps`, `Deviations from Plan`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Are the 57 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 57 INFERRED edges - model-reasoned connections that need verification._
- **Are the 32 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 32 INFERRED edges - model-reasoned connections that need verification._
- **Are the 64 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 64 INFERRED edges - model-reasoned connections that need verification._
- **Are the 58 inferred relationships involving `User` (e.g. with `AuthController` and `get_current_user()`) actually correct?**
  _`User` has 58 INFERRED edges - model-reasoned connections that need verification._
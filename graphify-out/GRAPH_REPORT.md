# Graph Report - cuewise-be  (2026-12-08)

## Corpus Check
- 679 files · ~683,848 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 15 file(s) not represented in the graph (top: .jsonl 5, (none) 4, .log 2)

## Summary
- 9409 nodes · 26093 edges · 427 communities (363 shown, 64 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 5268 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7a30f271`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- test_retry.py
- test_generation_arms.py
- test_interview_report.py
- errors.py
- User
- interviews_answer_service.py
- test_job_url_utils.py
- build_chat_model
- test_summary_evals.py
- test_settings_base.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- build_context_manager
- test_deepgram.py
- Settings
- get_logger
- test_safe_fetch.py
- interviews_service.py
- Implementation: Prompt Registry
- cuewise-be
- pagination.py
- 5. What can go wrong
- test_feedback_endpoint.py
- LLMServerError
- test_feedback_contract.py
- CaseResult
- ContextManager
- Feature: Context Management for the Interview LLM Calls
- FakeChatModel
- interviews_rag_evals.py
- interviews_retrieval_service.py
- test_profile_eval_metrics.py
- retrieval_run_scores
- parse_note
- decode_token
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_chat_contract.py
- Blind ranking
- llm
- test_transcribe.py
- test_config.py
- test_profile_read_resume.py
- test_answer_llm.py
- Implementation Steps
- test_context_strategies.py
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- test_prompt_store_lifespan.py
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- test_ranking_verdict.py
- test_feedback_turn.py
- test_tracing_routes.py
- auth_header
- Rules
- prompts_sync.py
- FollowUpAction
- FakeEmbedder
- test_generation_eval.py
- test_profile_routes.py
- test_retrieval_case_set.py
- interviews_job_url_service.py
- ErrorResponse
- InterviewerInputs
- test_chat_stream.py
- decision
- test_live_token.py
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- AuthService
- scrub_contacts
- Langfuse
- interviews_report_render.py
- failed
- bind_log_context
- Implementation: U5n — Make the notes help
- interviews_knowledge_utils.py
- AuthController
- CandidateProfile
- interviews_job_url_utils.py
- test_agent_call.py
- test_evals.py
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- Cuewise BE — Project Instructions
- test_stream_answer.py
- Langfuse Observability
- QuestionTurn
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- load_registry
- InterviewCall
- Step 2: Event contract
- typing
- Tracer
- Feature: U8b2a — The agent runs a saved interview
- exception_handlers.py
- test_create_interview.py
- test_feedback_evals.py
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- upload_resume
- profile_extract.py
- Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)
- Langfuse
- app_logs
- merge_note_rankings
- test_profile_utils.py
- The fundamentals
- Langfuse Implementation Notes
- test_stream_turn.py
- Any
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- KnowledgeRepository
- profile_schema.py
- Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction
- Langfuse Dataset Construction
- Langfuse v4 project migration
- How to evaluate an AI feature: from the command to the fix
- interviews_constants.py
- Judge Calibration
- profile_service.py
- U3a (LangChain foundation) vs. the baselines
- Blind ranking
- setup_logging
- Prompt Engineering
- Implementation: Split interviews_dependencies.py by responsibility
- Langfuse Implementation Notes
- Learn: Splitting the interviews dependency wiring
- test_answer_stream.py
- check_prompts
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
- FeedbackCaseResult
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- Implementation: U2 — One tenacity retry policy for the AI call layer
- test_live_turn_service.py
- Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Embedder
- test_answer_with_profile.py
- Completed Steps
- audio_container
- Implementation: LLM as the Interviewer (it asks the questions)
- Implementation Plan: U8f — Live call screen
- test_start_with_profile.py
- topic_order_verdicts
- test_prompt_sync.py
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- 4. How it works
- check_layers
- Blind ranking
- LlmSettings
- InvalidReplyError
- Implementation: Follow-up Questions (decide / write split)
- Implementation: Langfuse experiments for the interviews evals
- hint_for
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- Learnings: U5d — Focus the questions
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- run_feedback_case
- case
- Feature: Interview History List (backend)
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- Platform and DevOps practice
- LLMResult
- Implementation: Context Management for the Interview LLM Calls
- test_tracing_lifespan.py
- users_utils.py
- test_reply_contract.py
- test_write.py
- test_list_users.py
- Implementation: U5d — Focus the questions
- test_decide.py
- Feature: Interview Feedback and Scoring (Slice 6)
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
- Implementation: U1 structlog (structured JSON logs)
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- .__init__
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Feature: U1 structlog (structured JSON logs)
- interviews_route.py
- Feature: U5n — Make the notes help
- Learn: Knowledge-base RAG for the question writer (Slice 8a)
- note_parsing.py
- main.py
- test_layers.py
- Feature: Job URL (Slice 8b)
- Implementation Steps
- test_log_context.py
- JobRole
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
- TranscriptionResult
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
- RetrievalCase
- ._generate
- Implementation Plan: U4 Prompt Registry
- interview_report.py
- RecordingClient
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- Implementation: Three New Interview Roles (designer, qa, devops)
- Implementation: Error Handling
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
- Implementation: Langfuse Tracing
- run_generation
- job_description_summary_v1.md
- job_description_summary_v2.md
- Feature: Role-Based Access Control (single JWT)
- Feature: Langfuse experiments for the interviews evals
- Feature: LLM as the Interviewer (it asks the questions)
- Band
- Implementation: U3b1 Interview calls on LangChain
- Setup complete-behavioral-junior+resume
- Learnings: U5n — Make the notes help
- Setup long-job-description-frontend-junior
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- Implementation Plan: Job URL (Slice 8b)
- Implementation Plan: U5d — Focus the questions
- Setup neither-devops-mid
- Setup notes-designer-mid
- types.py
- LLMError
- Implementation Plan: Langfuse Tracing
- Implementation Plan: Split interviews_dependencies.py by responsibility
- hints_of
- Feature: AI module restructure (`app/ai/` by capability)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- Setup strong-backend-mid
- interviews_retrieve.py
- test_retrieval_profile_cases.py
- test_knowledge_ingest_cli.py
- Learn: A prompt registry with Langfuse Prompt Management (U4)
- Feature: Langfuse Tracing
- Implementation Steps
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- test_answer_interview.py
- interviewer_v10.md
- interviewer_v9.md
- LLMTimeoutError
- interviews_schema.py
- ChatTrace
- url
- U5n: notes per input case vs the notes-on baseline
- Web
- Learn: the live call screen (U8f)
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Learn: Langfuse experiments for the interviews evals
- U5d: topic order per input case vs U5n's shipped prompts
- Review
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- Implementation Plan: UUID primary keys
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- LoggedLine
- inputs
- SafeFetcher
- ._provider_call
- Learn: Layered architecture (route -> controller -> service -> repository)
- prompt_template
- pytest
- feedback_out
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- FakeStream
- CallOpened
- interviewer_v13_json.md
- Langfuse CI/CD
- InterviewFeedback
- LangfuseSettings
- fakes_live.py
- started
- interviews_agent_main.py
- get_current_user
- ProfileService
- profile_evals.py
- RateLimiter
- FakeProvider
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- test_me.py
- Completed Steps
- experiments
- livekit_protocol_room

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
- `6. Try it yourself` --references--> `get_tracer()`  [INFERRED]
  docs/features/split-interviews-dependencies/learnings.md → app/ai/ai_dependencies.py
- `Acceptance Criteria` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py
- `Functional` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py
- `Affected Files & Patterns` --references--> `build_embedder()`  [INFERRED]
  docs/features/ai-module-restructure/plan.md → app/ai/embeddings/embeddings_factory.py

## Import Cycles
- None detected.

## Communities (427 total, 64 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.08
Nodes (44): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, google_protobuf, google_rpc, chunks(), _Flaky (+36 more)

### Community 1 - "test_retry.py"
Cohesion: 0.12
Nodes (49): anyio_lowlevel, LLMRateLimitError, parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is…, 7. What surprised me, Eval log (+41 more)

### Community 2 - "test_generation_arms.py"
Cohesion: 0.10
Nodes (49): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, ProviderChatModel, `route` is one provider, or a function from the call's system prompt to the…, AlignedEmbedder, backend_notes(), notes_of(), fixture (+41 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.12
Nodes (58): analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http(), emit_start(), html_for() (+50 more)

### Community 4 - "errors.py"
Cohesion: 0.09
Nodes (39): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+31 more)

### Community 5 - "User"
Cohesion: 0.07
Nodes (38): NotFoundError, SessionNotInProgressError, User, LiveController, Response, UUID, The live voice adapter, HTTP side: request -> LiveService, domain result ->…, `private, no-store`: the body is a credential, so no cache may keep it. (+30 more)

### Community 6 - "interviews_answer_service.py"
Cohesion: 0.04
Nodes (109): anyio_to_thread, QuestionNotCurrentError, current_request_id(), log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, Delta, PhaseChanged, The next chunk of the question being written (shown as it arrives). (+101 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (41): extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, How many different job-ad terms the text contains; repeats count once., At most `limit` characters, cut at the last whitespace so no word is split;… (+33 more)

### Community 8 - "build_chat_model"
Cohesion: 0.09
Nodes (34): as_chain(), ChatChain, log_switch(), BaseChatModel, Logger, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, Ordered `(provider name, chat model)` pairs; the first is the primary., A bare chat model (tests, a single provider) is a chain of one. (+26 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (49): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+41 more)

### Community 10 - "test_settings_base.py"
Cohesion: 0.07
Nodes (58): EmbeddingsSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Reference-note retrieval, through Gemini's native endpoint. The key is…, check_env_file(), env_names(), load_subgroups(), Any (+50 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (36): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+28 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "build_context_manager"
Cohesion: 0.03
Nodes (83): PromptStore, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built…, The route's last good Langfuse text, else its routed repo version. Never does…, Exactly this registry version's repo file (an eval's `--prompt`, or a test),…, Fetch every served route's label once. A failure or an unmatched text leaves…, repo_prompt_store(), ResolvedPrompt (+75 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.08
Nodes (45): attempt(), _parse(), Response, The first channel's best transcript (blank for silence) and the reported audio…, anyio_backend(), audio(), Clock, listen_body() (+37 more)

### Community 16 - "Settings"
Cohesion: 0.07
Nodes (31): App, database and auth settings. Every other group lives with its owner: the AI…, Settings, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Settings refactor (grouped, owned by their users), Overview (+23 more)

### Community 17 - "get_logger"
Cohesion: 0.07
Nodes (35): get_logger(), Logger, Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, AsyncBaseTransport, Architecture & Design, 5. What can go wrong (+27 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (41): Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request, Response (+33 more)

### Community 19 - "interviews_service.py"
Cohesion: 0.06
Nodes (61): InterviewerUnavailableError, ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, Every LLM provider failed (or the reply was unusable) before a question could…, PageParams, NamedTuple, interviewer_inputs(), llm_question() (+53 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Links (+6 more)

### Community 26 - "pagination.py"
Cohesion: 0.11
Nodes (20): Page, page_params(), BaseModel, Query, Offset pagination shared by every list endpoint, so clients see one query…, UsersController, get_controller(), get_service() (+12 more)

### Community 27 - "5. What can go wrong"
Cohesion: 0.16
Nodes (20): 5. What can go wrong, _import_ai_config(), CompletedProcess, Path, Import the module in a clean process from a directory with no .env (a…, test_ai_settings_load_when_the_module_is_imported(), test_an_invalid_llm_environment_fails_the_import_with_the_same_message(), test_the_os_environment_wins_over_the_env_file() (+12 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.15
Nodes (46): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, 5. What can go wrong, interview(), post(), parametrize, POST and GET /api/v1/interviews/{id}/feedback: the end-to-end seam for the…, Insert a stored interview: one main question per answer, optional follow-ups… (+38 more)

### Community 29 - "LLMServerError"
Cohesion: 0.04
Nodes (86): EmbeddingKind, EmbeddingSizeError, StrEnum, A vector of another length than configured. Vectors of different sizes can't be…, GoogleEmbedder, Any, Response, invoke() (+78 more)

### Community 30 - "test_feedback_contract.py"
Cohesion: 0.06
Nodes (90): assess_evidence(), build_threads(), _check_lengths(), compute_overall(), Evidence, FeedbackThread, _has_markup(), _normalized() (+82 more)

### Community 31 - "CaseResult"
Cohesion: 0.18
Nodes (22): _add_usage(), _case_inputs(), CaseResult, EvalCase, hints_for(), _print_case(), ChatModel, Namespace (+14 more)

### Community 32 - "ContextManager"
Cohesion: 0.04
Nodes (97): ContextManager, ContextReport, estimate_tokens(), _log(), Any, NamedTuple, Protocol, Context management: the one place that decides what each LLM call sends. The… (+89 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.05
Nodes (103): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), 5. What can go wrong, 5. What can go wrong, call() (+95 more)

### Community 35 - "interviews_rag_evals.py"
Cohesion: 0.04
Nodes (81): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, _arm_notes(), _arm_pins(), ArmInterview, ArmSummary, _check_verdict(), _group_verdict() (+73 more)

### Community 36 - "interviews_retrieval_service.py"
Cohesion: 0.06
Nodes (44): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip, EligibleChunk, NamedTuple (+36 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.07
Nodes (57): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+49 more)

### Community 38 - "retrieval_run_scores"
Cohesion: 0.31
Nodes (13): distractor_outranks(), The run's averages, as the console prints them: an errored case counts as a…, True when a distractor sits above the best expected note in the full ranking…, retrieval_run_scores(), case(), CaseKind, The retrieval run's U5a scores (seam S2): per-kind averages, hard negatives the…, row() (+5 more)

### Community 39 - "parse_note"
Cohesion: 0.07
Nodes (46): _check_hidden(), CorpusError, load_corpus(), parse_note(), Exception, Path, One note file -> its chunks. Raises CorpusError naming the file for anything…, Every `*.md` note in the folder, in file-name order; stops at the first invalid… (+38 more)

### Community 40 - "decode_token"
Cohesion: 0.12
Nodes (29): InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, create_token(), decode_token(), Any (+21 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_chat_contract.py"
Cohesion: 0.09
Nodes (33): GoogleSettings, Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones…, Build, StreamOutcome, _collect(), _fake_stream(), _gemini() (+25 more)

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "llm"
Cohesion: 0.04
Nodes (79): complete_chat(), complete_structured(), Any, ChatModel, NamedTuple, Runnable, T, TraceLabels (+71 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.16
Nodes (18): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development(), test_core_holds_only_app_database_and_auth_settings() (+10 more)

### Community 48 - "test_profile_read_resume.py"
Cohesion: 0.09
Nodes (60): build_file(), The case as the file a candidate would upload. Hidden lines are white (PDF) or…, _content(), _escape(), _fill(), Image, make_docx(), make_pdf() (+52 more)

### Community 49 - "test_answer_llm.py"
Cohesion: 0.07
Nodes (30): LiveUnit, NamedTuple, Random, What one call or turn works with, over one DB session; `close` ends that…, 2. What it is, Learning Log (`learnings.md`), 5. What can go wrong, Known Follow-ups (story 3: Chat with the interviewer) (+22 more)

### Community 50 - "Implementation Steps"
Cohesion: 0.03
Nodes (101): get_synthesizer(), get_transcriber(), Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when no Deepgram key is configured…, _google_chat_model(), BaseChatModel, Attempted, What one call returned, plus how many attempts and how long it took (for the… (+93 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.15
Nodes (39): ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., decide(), fu(), full(), inputs(), parametrize (+31 more)

### Community 52 - "Implementation Plan: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 53 - "test_prompt_store_lifespan.py"
Cohesion: 0.10
Nodes (34): get_tracer(), Built once at startup (app lifespan); a disabled tracer when the lifespan…, get_answer_controller(), get_answer_service(), ChatModel, Depends, get_feedback_limiter(), get_feedback_service() (+26 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.14
Nodes (37): 5. What can go wrong, fail(), error(), import_url(), _post(), long_posting(), page(), paste() (+29 more)

### Community 56 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (16): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal (+8 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.09
Nodes (57): analyze_interview(), analyze_rollup(), _answer_growth(), _avg(), Bundle, _call_table(), Checks, bad_parent() (+49 more)

### Community 58 - "test_ranking_verdict.py"
Cohesion: 0.12
Nodes (37): GroupVariety, _print_group_verdicts(), ranking_verdict(), RankingReport, A U5n sheet: the verdict and topic variety of each input case, from the run's…, Do the notes help? Shown only when the notes arm (C) was ranked first in…, A group's topic variety: per arm, the mean over its setups of the distinct…, `groups`: setup -> input case; `competencies`: arm -> setup -> each repeat's… (+29 more)

### Community 59 - "test_feedback_turn.py"
Cohesion: 0.16
Nodes (22): Clock, generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, score(), score_inputs(), score_json(), SlowFirstCall (+14 more)

### Community 60 - "test_tracing_routes.py"
Cohesion: 0.14
Nodes (4): fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, traces()

### Community 61 - "auth_header"
Cohesion: 0.10
Nodes (20): auth_header(), _header(), Bearer header for a user; pass role to mint a token whose role claim differs…, answer(), _answer(), live_token(), _live_token(), POST a recording to the transcription endpoint; `audio=None` sends no file part… (+12 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.09
Nodes (31): PromptEntry, PromptRegistry, The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), PromptSource, check(), main(), promote() (+23 more)

### Community 64 - "FollowUpAction"
Cohesion: 0.12
Nodes (32): _RawScoreReply, ModelDecision, ModelEvidence, ModelQuestionScore, ModelScore, BaseModel, What the model is asked to fill on the LangChain layer's structured calls…, The decide call's reply (follow_up_decision_v1): `gap` is null for… (+24 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.10
Nodes (50): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, competencies() (+42 more)

### Community 66 - "test_generation_eval.py"
Cohesion: 0.12
Nodes (34): Read your filled-in sheet, print how often each arm ranked first, then post…, run_ranking(), arm_of(), corpus(), fill(), generated(), lf(), posted() (+26 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.20
Nodes (35): case_set_problems(), _is_short_items(), What is wrong with the labelled set, one message each (empty = fine). With…, case(), cells(), full_set(), hard_negatives(), multi_note() (+27 more)

### Community 69 - "interviews_job_url_service.py"
Cohesion: 0.12
Nodes (30): JobTextUnreadableError, A pasted page held no job description (too little text, or not recognisably a…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError, JobTextFormat, Which clipboard copy the client sent: the HTML one when the browser has it (its…, JobUrlController, Job posting links and pasted pages: request -> JobUrlService, job text ->… (+22 more)

### Community 70 - "ErrorResponse"
Cohesion: 0.05
Nodes (46): ErrorResponse, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied, Ready to Implement (+38 more)

### Community 71 - "InterviewerInputs"
Cohesion: 0.05
Nodes (91): ChatModel, UUID, The streamed write step (interviewer_v5): the question is shown as it is…, One streamed attempt: the question's text chunks (never the CATEGORY line),…, `write` for interviewer_v5, streamed: question text as Deltas, then the Written…, stream_draft(), stream_write(), _counts() (+83 more)

### Community 72 - "test_chat_stream.py"
Cohesion: 0.11
Nodes (36): 1. Why it exists, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Still open, Learn: the interview calls on LangChain (U3b1), Deviations from Plan, Tests Pending (+28 more)

### Community 73 - "decision"
Cohesion: 0.17
Nodes (27): 5. What can go wrong, Deviations from Plan, decision(), labelled_cases(), last_line(), The trace id the fake gives a case in the given repeat's run (write and stream…, The console lines but the last, with the measured latencies blanked., run_decide() (+19 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.08
Nodes (25): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+17 more)

### Community 75 - "test_speech.py"
Cohesion: 0.09
Nodes (26): 5. What can go wrong, test_a_transcription_fills_every_result_field(), test_a_vendor_failure_is_an_llm_error_with_its_attempts(), answered(), assert_hidden(), code(), fixture, GET /interviews/{id}/questions/{qid}/speech and /messages/{mid}/speech: the… (+18 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "AuthService"
Cohesion: 0.09
Nodes (27): ConflictError, hash_password(), verify_password(), get_controller(), AuthRepository, AuthService, UUID, Registration, login, token checks and admin bootstrap. Returns the domain… (+19 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.24
Nodes (13): _phone_or_keep(), The text with email addresses and phone numbers replaced by placeholders;…, scrub_contacts(), Match, parametrize, scrub_contacts: email addresses and phone numbers removed before the résumé…, test_a_plain_email_is_removed(), test_an_email_with_plus_dots_and_subdomains_is_removed() (+5 more)

### Community 79 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 80 - "interviews_report_render.py"
Cohesion: 0.15
Nodes (24): _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card(), _html_metric_row(), _html_table() (+16 more)

### Community 81 - "failed"
Cohesion: 0.11
Nodes (25): Check, check_decision(), check_reply(), check_streamed_reply(), pause_for(), Rule checks for one reply. Text checks look at the parsed question, or at the…, check_reply for interviewer_v5's streamed format: the CATEGORY line, then the…, The checks on what the candidate would read, whatever the reply format. (+17 more)

### Community 82 - "bind_log_context"
Cohesion: 0.15
Nodes (22): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, log_retrieval(), log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, Which reference notes an interview got at start: mode, count, scores, how many…, Implementation Steps, structlog (+14 more)

### Community 83 - "Implementation: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U5n — Make the notes help, Links, Open Questions (+6 more)

### Community 84 - "interviews_knowledge_utils.py"
Cohesion: 0.13
Nodes (20): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, Corpus, _hash(), _listed(), _parse_header(), ParsedNote, NamedTuple (+12 more)

### Community 85 - "AuthController"
Cohesion: 0.19
Nodes (18): AuthController, Request -> service call, domain result -> response schema., UUID, login(), post, register(), LoginIn, MeOut (+10 more)

### Community 86 - "CandidateProfile"
Cohesion: 0.19
Nodes (19): CandidateProfile, UUID, The user's stored profile for an interview prompt, read live (never copied onto…, ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple (+11 more)

### Community 87 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.15
Nodes (30): 5. What can go wrong, Let every ready task run (a few loop turns), so a test sees the effect of the…, settle(), `InterviewCall`: the live agent's rules, with fake ports and a hand-advanced…, The candidate's text reaches the call `after` seconds after the last question…, Rig, test_a_blank_answer_submits_nothing_and_the_agent_keeps_listening(), test_a_long_answer_is_not_cut_while_the_candidate_is_still_speaking() (+22 more)

### Community 89 - "test_evals.py"
Cohesion: 0.09
Nodes (55): load_cases(), Path, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat(), console_number(), long_case(), main() (+47 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.14
Nodes (31): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+23 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 93 - "test_stream_answer.py"
Cohesion: 0.06
Nodes (43): Save one whole turn in one commit: advance the session, the answer, the…, done(), Edge Cases, Deviations from Plan, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works (+35 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "QuestionTurn"
Cohesion: 0.05
Nodes (47): An earlier question as the model would have written it. A follow-up was written…, interviewer_history(), interviewer_input_messages(), job_description_block(), main_numbers(), NamedTuple, QuestionTurn, One answered question as the interviewer LLM sees it (reactions are app copy,… (+39 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.14
Nodes (34): _embed(), ingest_corpus(), IngestCounts, IngestError, Exception, NamedTuple, Ingestion: turn the validated note chunks into stored rows with their…, Ingestion stopped; the message names the chunk (or the setting) and the reason,… (+26 more)

### Community 98 - "load_registry"
Cohesion: 0.12
Nodes (31): load_registry(), Path, StrEnum, _read(), Status, _entry(), ok(), fixture (+23 more)

### Community 99 - "InterviewCall"
Cohesion: 0.04
Nodes (52): InterviewCall, A final transcript of the candidate's speech. Speech that began before the…, While the candidate is speaking the silence timer waits, so a long answer is…, The candidate left: gathered speech is dropped; a turn already submitted is…, Speech (STT or TTS) stopped working., Say the fixed line if speech still works, then leave. Once only; the interview…, End the job, once. An agent left in the room after its session closed would…, The opening line, then the question as saved. Both can be spoken over; only… (+44 more)

### Community 100 - "Step 2: Event contract"
Cohesion: 0.14
Nodes (11): Affected Files & Patterns, Step 2: Event contract, parse_sse(), NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, Split a text/event-stream body into (event, data) pairs; returns them and the…, POST an answer to the streaming endpoint and read the whole stream (or the JSON… (+3 more)

### Community 101 - "typing"
Cohesion: 0.05
Nodes (76): anyio, get_chat_model(), get_prompt_store(), ChatModel, Request dependencies for the AI services every feature shares, built once at…, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, EmbeddingResult (+68 more)

### Community 102 - "Tracer"
Cohesion: 0.03
Nodes (60): build_tracer(), Create the dataset if needed and upsert its items (each carries its own `id`,…, Send what is still buffered, then stop the background exporter. Called once at…, On only when both keys are set. `environment` labels every trace: the caller…, Tracer, ChatModel, Implementation Steps, Completed Steps (+52 more)

### Community 103 - "Feature: U8b2a — The agent runs a saved interview"
Cohesion: 0.14
Nodes (12): Blockers, Constraints, Defaults chosen without asking (overrule at review), Feature: U8b2a — The agent runs a saved interview, Goal, Non-Functional, Out of Scope, Problem (+4 more)

### Community 104 - "exception_handlers.py"
Cohesion: 0.13
Nodes (27): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+19 more)

### Community 105 - "test_create_interview.py"
Cohesion: 0.17
Nodes (18): parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_different_users_each_keep_their_own_in_progress_session(), test_failure_while_saving_questions_rolls_everything_back() (+10 more)

### Community 106 - "test_feedback_evals.py"
Cohesion: 0.14
Nodes (22): Grader, lf(), main(), fixture, Step 8 of the feedback plan: the feedback eval task (`--task feedback`). The…, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse…, A fake provider: scores every criterion `value`, quoting the start of each…, _result() (+14 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.10
Nodes (28): Call, group_requests(), _int(), _json_event(), LogEvent, parse_log(), NamedTuple, Reading the app's own log back: what each request did for an interview, from… (+20 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "upload_resume"
Cohesion: 0.20
Nodes (12): delete_profile(), get_profile(), post, ProfileUser, A PDF or Word résumé (multipart part `file`, up to 2 MB and 5 pages) becomes…, The signed-in user's profile; 404 `PROFILE_NOT_FOUND` before the first upload., Remove the signed-in user's profile for good; 204 also when there was none., upload_resume() (+4 more)

### Community 111 - "profile_extract.py"
Cohesion: 0.06
Nodes (38): build_messages(), extract_profile(), Extraction, ExtractionFailedError, ChatModel, Exception, NamedTuple, The extraction call: scrubbed résumé text in, a validated profile out (resume-… (+30 more)

### Community 112 - "Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "app_logs"
Cohesion: 0.04
Nodes (51): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+43 more)

### Community 115 - "merge_note_rankings"
Cohesion: 0.30
Nodes (14): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores., test_a_job_description_fill_note_also_in_the_profile_side_is_kept_once(), test_a_profile_note_the_job_description_already_picked_is_not_repeated() (+6 more)

### Community 116 - "test_profile_utils.py"
Cohesion: 0.21
Nodes (19): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Testing Strategy, _profile(), resume-aware-interview Step 2 (seam S1): the profile as prompt text and as… (+11 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_stream_turn.py"
Cohesion: 0.24
Nodes (23): What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, collect(), collect_failed(), kinds(), make_interviewer(), Interviewer.stream_turn: the streamed answer turn yields what it is doing,…, The events a turn yielded before it ended in `InterviewerFailedError`, and the… (+15 more)

### Community 120 - "Any"
Cohesion: 0.05
Nodes (41): AbstractContextManager, Any, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, The Langfuse SDK client, for tooling in `ai` that manages prompts (the sync…, A named step inside the current trace (a Langfuse `chain`): the generations and… (+33 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "KnowledgeRepository"
Cohesion: 0.11
Nodes (30): KnowledgeRepository, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, embedder(), labelled(), lf(), fixture, quiet() (+22 more)

### Community 124 - "profile_schema.py"
Cohesion: 0.08
Nodes (46): NamedTuple, What one summary call gave: the usable summary (None when it can't replace the…, SummaryOutcome, clean_profile(), fit(), ModelProject, ModelRole, BaseModel (+38 more)

### Community 125 - "Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 126 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links, Open Questions (+7 more)

### Community 127 - "test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction"
Cohesion: 0.11
Nodes (15): Approaches Considered, FakeChatReply, FakeStreamReply, counting(), handler(), anyio, parametrize, A transport handler that answers from `responses` in turn and counts the… (+7 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.14
Nodes (16): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+8 more)

### Community 131 - "interviews_constants.py"
Cohesion: 0.04
Nodes (99): anyio_from_thread, The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, _check_question(), HeaderSplit, InterviewerReply, _normalized(), parse_interviewer_reply(), parse_streamed_reply() (+91 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_service.py"
Cohesion: 0.08
Nodes (42): Limits, thresholds and messages of the résumé upload (resume-upload spec)., The résumé upload, in separate steps: read -> scrub -> extract (LLM) -> parse…, _clean(), _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective() (+34 more)

### Community 134 - "U3a (LangChain foundation) vs. the baselines"
Cohesion: 0.40
Nodes (4): Failures, Scores, U3a (LangChain foundation) vs. the baselines, What this shows

### Community 135 - "Blind ranking"
Cohesion: 0.06
Nodes (33): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid, Setup notes-qa-junior (+25 more)

### Community 136 - "setup_logging"
Cohesion: 0.16
Nodes (12): _formatter(), _json(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler (+4 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+2 more)

### Community 142 - "test_answer_stream.py"
Cohesion: 0.05
Nodes (36): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Start an Interview (backend), Module Structure & Layer Rules, Overview, Project Rules Applied, Ready to Implement (+28 more)

### Community 143 - "check_prompts"
Cohesion: 0.10
Nodes (34): check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 2. What it is, 3. When to use it, 5. What can go wrong (+26 more)

### Community 144 - "InterviewsRepository"
Cohesion: 0.05
Nodes (58): QuestionSource, Who wrote a stored question: the LLM, or (older sessions, whose questions were…, InterviewMessage, InterviewQuestion, InterviewSession, A candidate answer or the interviewer's reaction to one question. The questions…, A question as it was shown: written by the LLM, or (older sessions) stored up…, InterviewsRepository (+50 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "Slices in detail"
Cohesion: 0.18
Nodes (11): Slice 10: Provider fallback chain, Slice 1: Answer → reply (no streaming), Slice 2: Prompts as data + injection safety, Slice 3: Structured follow-up decisions, Slice 4: SSE streaming, Slice 5: Evals (the habit, made repeatable), Slice 7: Eval maturity (trust the judge, catch regressions), Slice 9: Tool use and agents (+3 more)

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
Cohesion: 0.13
Nodes (15): ExtraSetup, A generation-only setup (not a shared eval case): the injection and mismatch…, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?), Implementation Steps (+7 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: U8a — LiveKit spike"
Cohesion: 0.11
Nodes (17): Baseline Failures, Changes Made, Check results, Completed Steps, Debug Log, Findings, Implementation: U8a — LiveKit spike, Links (+9 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.10
Nodes (34): get_embedder(), Request, Built once at startup (app lifespan); None without the Google key or when the…, embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID (+26 more)

### Community 156 - "FeedbackCaseResult"
Cohesion: 0.17
Nodes (18): criterion_spread(), feedback_hints_for(), feedback_trace_output(), FeedbackCaseResult, level_gap_check(), _print_case(), The pair's check, or None when there is nothing to compare: no pair, or either…, Per case: the largest gap between the highest and lowest score any one… (+10 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.13
Nodes (14): 9. Review gate (user), Baseline Failures, Changes Made, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links, Open Questions (+6 more)

### Community 159 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.11
Nodes (18): wait(), 7. What surprised me, Eval log, 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log (+10 more)

### Community 160 - "test_live_turn_service.py"
Cohesion: 0.16
Nodes (26): Acknowledge, Spoken at once when an answer is submitted; never saved., The turn is saved: the saved reaction and the next question, or on completion…, SpeakAfterSave, test_after_the_interview_completes_later_speech_is_ignored(), test_the_next_answer_is_submitted_against_the_new_question(), candidate_rows(), opened() (+18 more)

### Community 161 - "Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open (+6 more)

### Community 162 - "Embedder"
Cohesion: 0.07
Nodes (28): Embedder, Protocol, 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding, Slice 8: Embeddings and RAG (split into 8a to 8e) (+20 more)

### Community 163 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 164 - "Completed Steps"
Cohesion: 0.16
Nodes (25): fill_summaries(), main(), ChatModel, Path, The postings with a summary added where there was none, and one message per…, save_postings(), load_gaps(), load_postings() (+17 more)

### Community 165 - "audio_container"
Cohesion: 0.28
Nodes (13): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+5 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "Implementation Plan: U8f — Live call screen"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8f — Live call screen, Overview, Plan Review, Project Rules Applied (+5 more)

### Community 169 - "test_start_with_profile.py"
Cohesion: 0.13
Nodes (24): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+16 more)

### Community 170 - "topic_order_verdicts"
Cohesion: 0.21
Nodes (16): U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), parametrize, ranked(), U5d: which input cases keep the topic-order prompt, from the blind ranking of…, group -> (setups O is first in, setups S is first in); returns (firsts, groups)., test_a_resume_case_that_is_behind_blocks_the_shared_prompt_even_if_the_pool_is_won(), test_a_tie_or_a_loss_keeps_the_shipped_prompt() (+8 more)

### Community 171 - "test_prompt_sync.py"
Cohesion: 0.17
Nodes (18): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing() (+10 more)

### Community 172 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.05
Nodes (41): ProviderConfig, BaseModel, Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, One listed provider, resolved from its vendor settings., SpeechSettings, SttSettings (+33 more)

### Community 173 - "4. How it works"
Cohesion: 0.11
Nodes (20): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+12 more)

### Community 174 - "check_layers"
Cohesion: 0.11
Nodes (17): Testing Strategy, Blockers & Resolutions, Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Known Issues, Links, Open Questions (+9 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "LlmSettings"
Cohesion: 0.13
Nodes (13): LlmSettings, model_validator, Path, Self, Build every group from the environment and `env_file` (`None`: the environment…, 4. How it works, Final results (2026-11-29), field_validator (+5 more)

### Community 177 - "InvalidReplyError"
Cohesion: 0.12
Nodes (30): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, 1. Why it exists (+22 more)

### Community 178 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 179 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): 13. Phase 2 real runs (yours), Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 180 - "hint_for"
Cohesion: 0.17
Nodes (12): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the…, reason_codes(), test_a_rate_limit_hint_says_it_is_not_a_quality_problem(), test_every_other_failure_has_a_hint() (+4 more)

### Community 181 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 182 - "Learnings: U5d — Focus the questions"
Cohesion: 0.14
Nodes (15): Why a section can't serve as a rubric. Judging an answer needs one Strong and…, _rubric_problems(), 6. Try it yourself, Edge Cases, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works (+7 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "run_feedback_case"
Cohesion: 0.14
Nodes (16): check_feedback(), feedback_dataset_items(), FeedbackEvalCase, load_feedback_cases(), Any, ChatModel, Path, The case's labels against what came out. Check names stay stable: Langfuse… (+8 more)

### Community 185 - "case"
Cohesion: 0.21
Nodes (15): feedback_scores_for(), (name, value, comment) per check, plus `valid_reply` and `case_passed`. An…, case(), run_feedback_case(), test_a_case_in_its_band_passes_every_check(), test_a_provider_error_is_the_cases_error(), test_an_errored_case_scores_only_validity_and_the_verdict(), test_quotes_rejected_on_both_attempts_make_the_case_an_error() (+7 more)

### Community 186 - "Feature: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal, Non-Functional (+5 more)

### Community 187 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.17
Nodes (17): Baseline Failures, Baseline Failures, 7. What surprised me, Baseline Failures, Baseline Failures, budget(), llm_lines(), fixture (+9 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "LLMResult"
Cohesion: 0.04
Nodes (98): LLMResult, BuiltContext, FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, decide() (+90 more)

### Community 190 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 191 - "test_tracing_lifespan.py"
Cohesion: 0.20
Nodes (7): fastapi_testclient, The app lifespan runs the prompt check before anything else (prompt-registry…, The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 193 - "test_reply_contract.py"
Cohesion: 0.06
Nodes (61): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split) (+53 more)

### Community 203 - "test_write.py"
Cohesion: 0.31
Nodes (16): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried() (+8 more)

### Community 207 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

### Community 210 - "Implementation: U5d — Focus the questions"
Cohesion: 0.14
Nodes (13): 4 (done) → waiting for the maintainer, Baseline Failures, Current Step, Debug Log, Implementation: U5d — Focus the questions, Known Issues, Links, Open Questions (+5 more)

### Community 212 - "test_decide.py"
Cohesion: 0.29
Nodes (17): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build() (+9 more)

### Community 220 - "Feature: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview Feedback and Scoring (Slice 6), Functional, Goal, Non-Functional (+5 more)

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
Nodes (29): permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role, CurrentUserDep, test_admin_holds_every_user_permission(), test_every_role_has_a_permission_entry(), test_unknown_role_has_no_permissions_and_is_logged() (+21 more)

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
Nodes (16): 9 -> 10. Stop: user-run comparison evals, Baseline Failures, Check results, Completed Steps, Current Step, Debug Log, Implementation: U3a LangChain foundation + first chains, Known Issues (+8 more)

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

### Community 244 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links (+5 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - ".__init__"
Cohesion: 0.18
Nodes (9): Clock, Protocol, VoiceEvent, Done when the line has been played or interrupted. Raises when speech is not…, Room, Speaker, TurnSource, Implementation Steps (+1 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 249 - "interviews_route.py"
Cohesion: 0.06
Nodes (68): alias, AnswerControllerDep, health_check(), Permission, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), me(), limit_feedback() (+60 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "Learn: Knowledge-base RAG for the question writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Knowledge-base RAG for the question writer (Slice 8a), Testing Strategy (+4 more)

### Community 252 - "note_parsing.py"
Cohesion: 0.12
Nodes (21): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), header() (+13 more)

### Community 253 - "main.py"
Cohesion: 0.06
Nodes (60): AiSettings, build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, build_prompt_store(), build_agent_dispatcher(), build_room_token_issuer(), Room tokens for live voice; None unless the LiveKit URL, key and secret are all…, Sends the interviewer agent into a room on every join; None unless the LiveKit… (+52 more)

### Community 255 - "test_layers.py"
Cohesion: 0.09
Nodes (40): ast, 5. What can go wrong, 6. Try it yourself, 5. What can go wrong, check_ai(), check_sdks(), _imports(), _is_agent_folder() (+32 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "Implementation Steps"
Cohesion: 0.15
Nodes (13): Implementation Steps, Phase A: plumbing and progress events, Phase B: streaming the question text, Step 0: Rename the provider to a vendor-neutral name, Step 10: `OpenAICompatibleProvider.stream`, Step 11: `FakeProvider.stream`, Step 14: The event loop stays free, Step 15: Evals (+5 more)

### Community 258 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 259 - "JobRole"
Cohesion: 0.05
Nodes (95): prompt_registry(), The app's registry, loaded once per process., InterviewType, JobRole, Level, StrEnum, EvalSetup, FeedbackEvalSetup (+87 more)

### Community 260 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 261 - "Implementation: U8b1 — Live token route"
Cohesion: 0.15
Nodes (12): Baseline Failures, Commit message suggestion, Implementation: U8b1 — Live token route, Links, Open Questions, Review, Skills Consulted During Implementation, Status (+4 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 8. Check your understanding, 9. Still open (+1 more)

### Community 264 - "feedback_score_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 265 - "Implementation: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Interview History List (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 266 - "Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.10
Nodes (20): Each active note's roles and levels, by note key: who can be given it (the eval…, Baseline Failures, Changes Made, Check results, Current Step, Debug Log, Deviations from Plan, Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?) (+12 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "uuid"
Cohesion: 0.03
Nodes (58): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin, Base (+50 more)

### Community 270 - "TranscriptionResult"
Cohesion: 0.25
Nodes (5): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, test_125_s_or_an_unreported_duration_is_accepted()

### Community 271 - "Implementation: U4 Prompt Registry"
Cohesion: 0.09
Nodes (19): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log (+11 more)

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions (+6 more)

### Community 273 - "test_ai_config.py"
Cohesion: 0.19
Nodes (37): env(), _google(), _load(), fixture, MonkeyPatch, parametrize, A clean AI environment, so a developer's real keys (shell or .env) never leak…, test_a_blank_deepgram_key_counts_as_unset() (+29 more)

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

### Community 295 - "RetrievalCase"
Cohesion: 0.18
Nodes (12): _label_problems(), _posting_case(), posting_cases(), The raw case of every posting, and the summary case of each posting that has a…, Every expected and distractor note exists and is eligible for the case's role…, RetrievalCase, NotePools, case() (+4 more)

### Community 296 - "._generate"
Cohesion: 0.50
Nodes (3): Any, BaseMessage, ChatResult

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.06
Nodes (26): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+18 more)

### Community 298 - "interview_report.py"
Cohesion: 0.11
Nodes (26): render_text(), html_target(), main(), Path, UUID, Print the cost, effectiveness and efficiency of the interviewer. Numbers and…, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order. (+18 more)

### Community 299 - "RecordingClient"
Cohesion: 0.12
Nodes (11): stream(), submit_the_same_answer_elsewhere(), fresh_limiter(), happy(), owner(), fixture, Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, Fake wall clock for the claim token and the stale takeover. (+3 more)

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

### Community 304 - "Implementation: Error Handling"
Cohesion: 0.17
Nodes (11): Baseline Failures, Implementation: Error Handling, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status, Suggested Commit (+3 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.16
Nodes (26): anyio_backend(), _Broken, code_of(), fixture, parametrize, The speech gateway: the generic half of every speech call (checks, vendor…, A vendor adapter with a bug: it raises something that isn't an LLMError., stt_lines() (+18 more)

### Community 309 - "test_turn_unavailable.py"
Cohesion: 0.23
Nodes (12): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+4 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.17
Nodes (11): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+3 more)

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

### Community 317 - "Implementation: Langfuse Tracing"
Cohesion: 0.17
Nodes (11): Baseline Failures, Commit message suggestion, Deviations from Plan, Implementation: Langfuse Tracing, Known Issues, Links, Skills Consulted During Implementation, Status (+3 more)

### Community 318 - "run_generation"
Cohesion: 0.04
Nodes (110): _evaluation(), final_line(), git_commit(), notes_fingerprint(), Any, CompletedProcess, Score, What every eval task moved onto Langfuse experiments shares (langfuse-… (+102 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "Feature: Role-Based Access Control (single JWT)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Edge Cases, Feature: Role-Based Access Control (single JWT), Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 322 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional (+6 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "Band"
Cohesion: 0.29
Nodes (4): Band, _band_check(), model_validator, Self

### Community 325 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.12
Nodes (15): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+7 more)

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "Learnings: U5n — Make the notes help"
Cohesion: 0.15
Nodes (12): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04) (+4 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 330 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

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

### Community 335 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - "Implementation Plan: U5d — Focus the questions"
Cohesion: 0.07
Nodes (28): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+20 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "types.py"
Cohesion: 0.18
Nodes (8): downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, portable_vector(), Column types shared by every module., A fixed-size vector column: pgvector's `vector(size)` on Postgres, a JSON list…, pgvector_sqlalchemy, sqlalchemy_types, TypeEngine

### Community 341 - "LLMError"
Cohesion: 0.03
Nodes (96): BaseTransport, attempt(), LLMError, Exception, Base for every provider failure. `retryable` marks faults that may pass on…, _Call, _OutOfTime, BaseException (+88 more)

### Community 344 - "Implementation Plan: Langfuse Tracing"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 347 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.20
Nodes (9): Architecture & Design, Goals (standing in for the spec), Implementation Plan: Split interviews_dependencies.py by responsibility, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 348 - "hints_of"
Cohesion: 0.33
Nodes (10): hints_of(), mentions(), The hints on one case's result in Langfuse., test_a_cut_off_reply_hints_at_max_tokens_before_quality(), test_a_provider_error_hints_that_it_is_not_a_quality_problem(), test_a_reply_that_does_not_parse_hints_at_the_format(), test_a_right_action_with_a_different_gap_hints_at_an_ambiguous_label(), test_over_probing_a_normal_case_does_not_blame_an_injection() (+2 more)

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
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (23): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+15 more)

### Community 368 - "test_retrieval_profile_cases.py"
Cohesion: 0.31
Nodes (9): case(), CaseKind, parametrize, Profile cases in the retrieval eval (resume-aware-interview Step 9c; seam S5).…, row(), test_a_profile_case_must_be_short_items(), test_job_description_averages_leave_the_profile_cases_out(), test_the_shipped_case_set_has_profile_cases_and_no_problems() (+1 more)

### Community 369 - "test_knowledge_ingest_cli.py"
Cohesion: 0.10
Nodes (27): main(), _parser(), ArgumentParser, After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06) (+19 more)

### Community 370 - "Learn: A prompt registry with Langfuse Prompt Management (U4)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log, Learn: A prompt registry with Langfuse Prompt Management (U4)

### Community 371 - "Feature: Langfuse Tracing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: Langfuse Tracing, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 372 - "Implementation Steps"
Cohesion: 0.03
Nodes (77): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_agent_dispatcher(), get_room_token_issuer(), Request, Built once at startup (app lifespan); None when LiveKit is not configured or…, Built once at startup (app lifespan); None when LiveKit is not configured or…, AgentDispatcher (+69 more)

### Community 373 - "Setup strong-backend-mid-no-jd+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid-no-jd+resume, X, Y

### Community 374 - "Setup strong-backend-mid+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid+resume, X, Y

### Community 375 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 376 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "LLMTimeoutError"
Cohesion: 0.04
Nodes (71): LLMRequestError, LLMTimeoutError, Other 4xx (bad key, bad request): retrying sends the same broken request again., _from_status(), _google_error(), _mapped(), BaseException, Map what the LangChain/Gemini call layer raises to our LLMError types (spec… (+63 more)

### Community 380 - "interviews_schema.py"
Cohesion: 0.11
Nodes (33): MessageKind, MessageRole, Transcript item kinds: a question comes from interview_questions, the other two…, interview_out(), UUID, question_out(), Interview lifecycle: request -> InterviewsService, domain result -> response…, End-of-interview feedback: request -> FeedbackService, stored row ->… (+25 more)

### Community 381 - "ChatTrace"
Cohesion: 0.06
Nodes (27): chat_messages(), ChatTrace, Any, BaseMessage, TraceLabels, One traced call: started by the first model run it sees, finished by the call…, A stream closed before it finished (client left, or the turn's deadline ran…, LangChain messages in our own shape, so the trace reads as role + text. (+19 more)

### Community 382 - "url"
Cohesion: 0.07
Nodes (29): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+21 more)

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "Web"
Cohesion: 0.22
Nodes (4): Request, Response, The outside world of a test: which names resolve where, what each host serves,…, Web

### Community 385 - "Learn: the live call screen (U8f)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 386 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+6 more)

### Community 387 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "Review"
Cohesion: 0.29
Nodes (7): Check results, Open findings: commands for you (R1, R2), R2 result (run `20261206-105258`, `--arms C,D --blocking --repeat 2 --seed 2614`, gemini-3.5-flash-lite, 2026-12-06), R6 plan (decided with the maintainer on 2026-12-06: tighten the rule in a v13 and re-test), R6 result (run `20261206-121054`, `--arms S,O,R --repeat 2 --seed 2615`, gemini-3.5-flash-lite, 2026-12-06), Review, Traceability

### Community 390 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 391 - "Implementation Plan: UUID primary keys"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: UUID primary keys, Overview, Project Rules Applied, Ready to Implement, Requirements (no spec; derived) -> Implementation (+2 more)

### Community 392 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 393 - "LoggedLine"
Cohesion: 0.33
Nodes (3): LoggedLine, One JSON line of the log file, read the way older tests read a log record:…, _shown()

### Community 394 - "inputs"
Cohesion: 0.33
Nodes (6): follow_up_json(), inputs(), parametrize, test_leaving_mid_question_cancels_the_provider_call(), test_the_streamed_outcome_equals_the_json_turns(), script()

### Community 395 - "SafeFetcher"
Cohesion: 0.07
Nodes (29): _decode(), FetchedPage, FetchError, is_public_address(), BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach… (+21 more)

### Community 396 - "._provider_call"
Cohesion: 0.31
Nodes (6): _message(), AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 397 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 398 - "prompt_template"
Cohesion: 0.23
Nodes (15): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, ChatPromptTemplate, build(), parametrize, The shared prompt loader (prompt-registry AC9, EC13) and the text -> LangChain…, _system(), test_a_missing_variable_fails_before_any_model_call_naming_it() (+7 more)

### Community 399 - "pytest"
Cohesion: 0.11
Nodes (22): pytest, parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text(), candidate_messages(), noted() (+14 more)

### Community 400 - "feedback_out"
Cohesion: 0.07
Nodes (28): feedback_out(), FeedbackController, UUID, The feedback and True when generated now (201), False when it was already…, What the client sees. Scores and text only once generated, so a half-written or…, get_feedback_controller(), Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository) (+20 more)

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

### Community 406 - "FakeStream"
Cohesion: 0.40
Nodes (5): Deviations from Plan, FakeStream, NamedTuple, A scripted streamed reply: these chunks (each after `delay` seconds), then…, test_the_question_streams_in_chunks_without_its_category_line()

### Community 407 - "CallOpened"
Cohesion: 0.21
Nodes (10): CallOpened, Outage, UUID, VoiceEvent, Yields `Acknowledge` first, then exactly one closing event. Never raises: a…, The interview as it stands after another submit won: its current question, or…, The room's interview as the agent needs it: who owns it and the question it is…, The turn failed and nothing was saved. `code` is a stable code, never text from… (+2 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 410 - "InterviewFeedback"
Cohesion: 0.12
Nodes (14): InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, The first claim of an interview's feedback. False when another request inserted…, 1. Why it exists, 2. What it is, 3. When to use it, 8. Check your understanding, 9. Go deeper / Still open (+6 more)

### Community 412 - "fakes_live.py"
Cohesion: 0.10
Nodes (10): Event, FakeRoom, FakeSleep, FakeSpeaker, FakeTurns, VoiceEvent, Test doubles for the live agent's ports (U8b2a): a speaker, a room, a scripted…, Records every line as (text, interruptible). A line whose text is in `hold`… (+2 more)

### Community 413 - "started"
Cohesion: 0.67
Nodes (3): fixture, An owner with a started interview of 3 questions: (owner, created response…, started()

### Community 415 - "interviews_agent_main.py"
Cohesion: 0.04
Nodes (71): Agent, AgentServer, AgentSession, build_live_stt(), build_live_tts(), The Deepgram plugins the live agent worker plugs into its LiveKit session:…, Streaming transcription for the call; None without a Deepgram key., The interviewer's voice for the call; None without a Deepgram key. (+63 more)

### Community 417 - "get_current_user"
Cohesion: 0.11
Nodes (20): ForbiddenError, get_current_user(), Depends, Route guard: the caller's DB role must be one of `roles`. Use for coarse gates…, check(), require_roles(), check(), AuthServiceDep (+12 more)

### Community 418 - "ProfileService"
Cohesion: 0.06
Nodes (37): ProfileExtractionFailedError, ProfileNotFoundError, Encrypted, corrupt, scanned, too little text, or no usable profile in it., The model gave no valid profile after the retry, timed out, or the provider…, ResumeUnreadableError, _out(), ProfileController, The signed-in user's résumé profile: request -> ProfileService, stored row ->… (+29 more)

### Community 420 - "profile_evals.py"
Cohesion: 0.08
Nodes (32): pacer(), `wait()` sleeps `pause` seconds on every call but the first. Called before each…, case_scores(), CaseResult, EvalCase, load_cases(), main(), run_one() (+24 more)

### Community 421 - "RateLimiter"
Cohesion: 0.08
Nodes (28): RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., RateLimiter, Count one request for `key`: None when allowed, else whole seconds until its…, per_user_limit(), dependency(), A route dependency that charges the signed-in user one hit on `get_limiter()`'s…, get_resume_limiter() (+20 more)

### Community 425 - "FakeProvider"
Cohesion: 0.18
Nodes (14): ChatMessage, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, ReasoningEffort, Reply, FakeProvider, A text reply is streamed word by word; a FakeStream as scripted. An LLMError…, test_a_slow_fake_embedder_waits_at_most_its_budget_then_times_out() (+6 more)

### Community 426 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 428 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 435 - "Completed Steps"
Cohesion: 0.09
Nodes (48): _non_negative_seconds(), _parser(), _positive(), ArgumentParser, build_sheet(), competencies_of(), filter_baseline(), Collection (+40 more)

### Community 443 - "experiments"
Cohesion: 0.50
Nodes (4): case(), experiments(), fixture, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…

## Knowledge Gaps
- **1685 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1680 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3683 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **64 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `test_generation_arms.py`, `interviews_constants.py`, `interviews_answer_service.py`, `build_chat_model`, `test_summary_evals.py`, `build_context_manager`, `interviews_service.py`, `5. What can go wrong`, `test_feedback_endpoint.py`, `LLMServerError`, `test_live_turn_service.py`, `FakeChatModel`, `interviews_rag_evals.py`, `interviews_retrieval_service.py`, `profile_evals.py`, `FakeProvider`, `test_prompt_sync.py`, `RecordingClient`, `llm`, `test_prompt_store_lifespan.py`, `run_feedback_case`, `test_ranking_verdict.py`, `test_feedback_turn.py`, `test_tracing_routes.py`, `LLMResult`, `run_generation`, `prompts_sync.py`, `experiments`, `test_tracing_lifespan.py`, `test_generation_eval.py`, `Feature: Langfuse experiments for the interviews evals`, `InterviewerInputs`, `test_chat_stream.py`, `decision`, `test_write.py`, `test_decide.py`, `LLMError`, `test_evals.py`, `test_prompt_store.py`, `typing`, `test_feedback_evals.py`, `profile_extract.py`, `Any`, `main.py`, `KnowledgeRepository`, `ChatTrace`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Why does `LLMError` connect `LLMError` to `test_retry.py`, `Implementation Steps`, `interviews_constants.py`, `errors.py`, `interviews_answer_service.py`, `build_chat_model`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `TranscriptionResult`, `InterviewsRepository`, `interviews_service.py`, `FakeStream`, `LLMServerError`, `CaseResult`, `FakeChatModel`, `interviews_rag_evals.py`, `interviews_retrieval_service.py`, `Embedder`, `FakeProvider`, `llm`, `Implementation Steps`, `Completed Steps`, `test_gateway.py`, `test_prompt_store_lifespan.py`, `LLMResult`, `FollowUpAction`, `FakeEmbedder`, `Implementation: U3b1 Interview calls on LangChain`, `InterviewerInputs`, `test_chat_stream.py`, `test_speech.py`, `Implementation Plan: Langfuse Tracing`, `Cuewise BE — Project Instructions`, `test_knowledge_ingest.py`, `typing`, `profile_extract.py`, `Feature: Langfuse Tracing`, `Any`, `LLMTimeoutError`, `profile_schema.py`, `ChatTrace`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Why does `FakeChatModel` connect `FakeChatModel` to `test_generation_arms.py`, `interviews_constants.py`, `Implementation: AI module restructure`, `interviews_answer_service.py`, `build_chat_model`, `test_summary_evals.py`, `uuid`, `build_context_manager`, `Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)`, `Completed Steps`, `profile_evals.py`, `test_chat_contract.py`, `llm`, `Learn: a provider fallback chain (U3c, built; real-model runs pending)`, `test_feedback_turn.py`, `FollowUpAction`, `Implementation: U3b1 Interview calls on LangChain`, `InterviewerInputs`, `test_chat_stream.py`, `test_write.py`, `Implementation Plan: U5d — Focus the questions`, `test_decide.py`, `LLMError`, `test_evals.py`, `QuestionTurn`, `typing`, `Tracer`, `app_logs`, `Implementation Steps`, `Any`, `main.py`, `test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **Are the 57 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 57 INFERRED edges - model-reasoned connections that need verification._
- **Are the 32 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 32 INFERRED edges - model-reasoned connections that need verification._
- **Are the 64 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 64 INFERRED edges - model-reasoned connections that need verification._
- **Are the 58 inferred relationships involving `User` (e.g. with `AuthController` and `get_current_user()`) actually correct?**
  _`User` has 58 INFERRED edges - model-reasoned connections that need verification._
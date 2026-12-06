# Graph Report - cuewise-be  (2026-12-06)

## Corpus Check
- 651 files · ~642,771 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 12 file(s) not represented in the graph (top: (none) 5, .example 2, .ini 1)

## Summary
- 8895 nodes · 24750 edges · 410 communities (346 shown, 64 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 4936 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5c9cf522`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- test_generation_arms.py
- test_interview_report.py
- errors.py
- interviews_route.py
- AnswerService
- test_job_url_utils.py
- ai_config.py
- test_summary_evals.py
- test_settings_base.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- test_answer_llm.py
- test_deepgram.py
- SettingsGroup
- get_logger
- test_safe_fetch.py
- pagination.py
- Implementation: Prompt Registry
- cuewise-be
- decode_token
- InterviewerInputs
- test_feedback_endpoint.py
- Feature: Interview History List (backend)
- interviews_feedback_service.py
- interviews_evals.py
- test_profile_context.py
- Feature: Context Management for the Interview LLM Calls
- FakeChatModel
- EmbeddingKind
- Completed Steps
- test_profile_eval_metrics.py
- interviews_rag_evals.py
- interviews_knowledge_utils.py
- prompt_registry
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_chat_contract.py
- Blind ranking
- llm
- test_transcribe.py
- Settings
- profile_resume_files.py
- retrieval_run_scores
- test_speech_contracts.py
- test_context_strategies.py
- test_generation_eval.py
- test_create_interview.py
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- test_ranking_verdict.py
- User
- test_tracing_routes.py
- test_feedback_contract.py
- Rules
- prompts_sync.py
- typing
- FakeEmbedder
- test_rag_evals.py
- test_profile_routes.py
- test_retrieval_case_set.py
- interviews_job_url_service.py
- ErrorResponse
- interviews_answer_service.py
- Tracer
- u8a_agent.py
- test_context.py
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- CandidateProfile
- scrub_contacts
- Langfuse CLI Reference
- interviews_report_render.py
- test_feedback_turn.py
- test_tracing.py
- interviews_schema.py
- failed
- Reply
- How to evaluate an AI feature: from the command to the fix
- QuestionTurn
- InterviewMessage
- FakeProvider
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- profile_evals.py
- .record_turn
- Langfuse Observability
- test_knowledge_utils.py
- 5. What can go wrong
- test_knowledge_ingest.py
- prompts_registry.py
- profile_reply.py
- interviews_job_url_utils.py
- interviews_write.py
- Implementation: Context Management for the Interview LLM Calls
- pytest
- exception_handlers.py
- test_profile_read_resume.py
- test_feedback_evals.py
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- interviews_retrieve.py
- u8a_turn.py
- Feature: Langfuse Tracing
- Langfuse
- Implementation: U2 — One tenacity retry policy for the AI call layer
- merge_note_rankings
- profile_controller.py
- The fundamentals
- Langfuse Implementation Notes
- test_reference_note_context.py
- interviews_feedback_evals.py
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- KnowledgeRepository
- Project
- app_logs
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- validate_summary
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Learnings: U5n — Make the notes help
- QuestionCategory
- Judge Calibration
- profile_resume_utils.py
- build_usage_report
- Blind ranking
- hint_for
- Prompt Engineering
- Implementation: Split interviews_dependencies.py by responsibility
- Langfuse Implementation Notes
- InterviewsRepository
- main.py
- check_prompts
- topic_order_verdicts
- Langfuse v4 project migration
- Judge Calibration
- Slices in detail
- Langfuse CI/CD
- Prompt Engineering
- Feature: Settings refactor (grouped, owned by their users)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: Agentic Workflow v2
- Implementation: U8a — LiveKit spike
- test_start_reference_notes.py
- Role
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- decision
- test_follow_ups.py
- test_answer_with_profile.py
- interviews_constants.py
- main
- audio_container
- Web
- Implementation: LLM as the Interviewer (it asks the questions)
- Implementation Plan: Follow-up Questions (decide / write split)
- test_start_with_profile.py
- simulate_main_questions
- test_prompt_sync.py
- .routes
- 4. How it works
- .load
- Blind ranking
- Implementation: Three New Interview Roles (designer, qa, devops)
- summarize_job_description
- Implementation: Follow-up Questions (decide / write split)
- Implementation: Langfuse experiments for the interviews evals
- interviews_posting_summaries.py
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- interviews_context.py
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation Plan: Eval runs in Langfuse (scores + datasets)
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- follow_up
- test_turn_budget.py
- Platform and DevOps practice
- Implementation: Résumé-aware interview (Slice 8d)
- test_tracing_lifespan.py
- Implementation: U5n — Make the notes help
- users_utils.py
- test_reply_contract.py
- build_context_manager
- Implementation: Eval runs in Langfuse (scores + datasets)
- parse_profile_reply
- test_decide.py
- LLMTimeoutError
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
- Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Communication and priorities
- Engineering habits
- Senior judgement
- Implementation: U3a LangChain foundation + first chains
- Design fundamentals
- DevOps fundamentals
- Test strategy and quality leadership
- Quality assurance basics
- Writing a knowledge-base note (guide)
- Implementation Plan: Résumé-aware interview (Slice 8d)
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- Implementation: Settings refactor (grouped, owned by their users)
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Feature: U1 structlog (structured JSON logs)
- auth_header
- Feature: U5n — Make the notes help
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- test_note_rubric_warnings.py
- U0 baselines
- test_layers.py
- Feature: Job URL (Slice 8b)
- ._provider_call
- test_log_context.py
- JobRole
- Implementation: AI module restructure
- Implementation Plan: U5d — Focus the questions
- feedback_score_v1.md
- Learn: Adding interview roles (designer, qa, devops)
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- ContextManager
- Learn: Splitting the interviews dependency wiring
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
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- interviewer_v5.md
- Learn: Résumé-aware interview (Slice 8d)
- _RoutedChatModel
- FakeSdk
- interview_report.py
- Feature: AI module restructure (`app/ai/` by capability)
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- Langfuse Prompt Migration
- interviews_feedback_controller.py
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- Implementation Plan: Interview Room (backend)
- interviewer_v7_json.md
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- Langfuse CLI Reference
- Feature: U5d — Focus the questions
- Learn: Langfuse experiments for the interviews evals
- test_eval_runs.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- test_answer_interview.py
- Implementation Plan: U4 Prompt Registry
- Feature: LLM as the Interviewer (it asks the questions)
- Implementation: U3b2 — Retrieval on LangChain
- u8a_summary.py
- Setup complete-behavioral-junior+resume
- RecordingClient
- Setup long-job-description-frontend-junior
- Learn: Knowledge-base RAG for the question writer (Slice 8a)
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- InterviewQuestion
- Implementation Plan: Job URL (Slice 8b)
- compute_overall
- Setup neither-devops-mid
- Setup notes-designer-mid
- Feature: Follow-up Questions (decide / write split)
- GoogleEmbedder
- SafeFetcher
- Learn: Résumé upload and the candidate profile (Slice 8c)
- collections_abc
- FeedbackSettings
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- build_embedder
- Setup strong-backend-mid
- Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- Implementation Plan: Three New Interview Roles (designer, qa, devops)
- Slices in detail
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- Langfuse
- traces
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- test_list_users.py
- interviewer_v10.md
- interviewer_v9.md
- LLMError
- load_cases
- Implementation: Langfuse Tracing
- Langfuse Prompt Migration
- U5n: notes per input case vs the notes-on baseline
- _parse
- 2. Langfuse Documentation
- Embedder
- U8a spike: LiveKit voice latency
- U5d: topic order per input case vs U5n's shipped prompts
- note_parsing.py
- test_shipped_corpus.py
- experiments
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- LLMResult
- test_knowledge_ingest_cli.py
- Learn: A prompt registry with Langfuse Prompt Management (U4)
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- interviews_model.py
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- interviewer_v13_json.md
- Langfuse CI/CD
- test_me.py
- U3c (provider chain, question bank removed, old layer deleted) vs. the baseline
- profile_extract_v1.md

## God Nodes (most connected - your core abstractions)
1. `Tracer` - 186 edges
2. `FakeChatModel` - 183 edges
3. `FakeProvider` - 149 edges
4. `LLMError` - 144 edges
5. `JobRole` - 140 edges
6. `User` - 133 edges
7. `LLMResult` - 127 edges
8. `Level` - 119 edges
9. `LLMServerError` - 105 edges
10. `InterviewType` - 98 edges

## Surprising Connections (you probably didn't know these)
- `Edge Cases` --references--> `get_chat_model()`  [INFERRED]
  docs/features/ai-module-restructure/spec.md → app/ai/ai_dependencies.py
- `6. Try it yourself` --references--> `get_tracer()`  [INFERRED]
  docs/features/split-interviews-dependencies/learnings.md → app/ai/ai_dependencies.py
- `6. Try it yourself` --references--> `EmbeddingSizeError`  [INFERRED]
  docs/features/u3b2-retrieval/learnings.md → app/ai/embeddings/embeddings_contract.py
- `Skills Consulted During Implementation` --references--> `GoogleEmbedder`  [INFERRED]
  docs/features/u3b2-retrieval/task.md → app/ai/embeddings/embeddings_google.py
- `Assumptions to verify (external system behaviour)` --references--> `run_name()`  [INFERRED]
  docs/features/langfuse-experiments/spec.md → app/ai/evals/evals_runs.py

## Import Cycles
- None detected.

## Communities (410 total, 64 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.07
Nodes (46): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, Any, chunks(), _ClosingStreamClient, chunks() (+38 more)

### Community 1 - "LLMServerError"
Cohesion: 0.07
Nodes (69): anyio_lowlevel, LLMRequestError, LLMServerError, 5xx or a dropped connection: the provider's side failed., Other 4xx (bad key, bad request): retrying sends the same broken request again., parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP… (+61 more)

### Community 2 - "test_generation_arms.py"
Cohesion: 0.10
Nodes (50): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, ProviderChatModel, `route` is one provider, or a function from the call's system prompt to the…, AlignedEmbedder, backend_notes(), notes_of(), fixture (+42 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.09
Nodes (73): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, log_retrieval(), log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, Which reference notes an interview got at start: mode, count, scores, how many…, render_text(), Implementation Steps (+65 more)

### Community 4 - "errors.py"
Cohesion: 0.06
Nodes (54): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+46 more)

### Community 5 - "interviews_route.py"
Cohesion: 0.05
Nodes (75): alias, AnswerControllerDep, ForbiddenError, Permission, permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., get_current_user() (+67 more)

### Community 6 - "AnswerService"
Cohesion: 0.04
Nodes (70): SessionNotInProgressError, log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, AnswerService, _elapsed_ms(), AnswerEvent, UUID, The stream's terminal error: a stable code and a generic message (details are… (+62 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (43): _job_url(), Shape only: http(s), a host, a valid port, no credentials. Whether the address…, extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our… (+35 more)

### Community 8 - "ai_config.py"
Cohesion: 0.06
Nodes (47): AiSettings, ChatChain, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, Ordered `(provider name, chat model)` pairs; the first is the primary., build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in…, asyncio, Architecture & Design (+39 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (49): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+41 more)

### Community 10 - "test_settings_base.py"
Cohesion: 0.08
Nodes (46): check_env_file(), env_names(), load_subgroups(), Any, BaseModel, Path, Self, Build the group from the environment and `env_file`; `None` reads the… (+38 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (36): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+28 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "test_answer_llm.py"
Cohesion: 0.07
Nodes (30): 2. What it is, Learning Log (`learnings.md`), 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself (+22 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.10
Nodes (39): anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+31 more)

### Community 16 - "SettingsGroup"
Cohesion: 0.04
Nodes (47): EmbeddingsSettings, GoogleSettings, LangfuseSettings, PromptsSettings, Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, Where routed prompt text comes from: `repo` sends the app/prompts/ files with… (+39 more)

### Community 17 - "get_logger"
Cohesion: 0.06
Nodes (45): get_logger(), Logger, 5. What can go wrong, fastapi_responses, structlog, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on…, test_a_key_that_only_contains_a_sensitive_word_is_kept() (+37 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (41): Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request, Response (+33 more)

### Community 19 - "pagination.py"
Cohesion: 0.13
Nodes (16): Offset pagination shared by every list endpoint, so clients see one query…, UsersController, get_controller(), get_service(), Depends, Session, Session, UsersRepository (+8 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 26 - "decode_token"
Cohesion: 0.09
Nodes (37): TokenExpiredError, TokenInvalidError, create_token(), decode_token(), Any, UUID, UUID, Implementation Steps (+29 more)

### Community 27 - "InterviewerInputs"
Cohesion: 0.07
Nodes (58): ChatModel, UUID, At most two attempts. Only a reply that came back but broke the contract is…, write(), InterviewerInputs, Plain values for one interviewer or decide call., Decision, parse_decision_reply() (+50 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.11
Nodes (61): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, The first claim of an interview's feedback. False when another request inserted…, 5. What can go wrong, 8. Check your understanding, fresh_limiter() (+53 more)

### Community 29 - "Feature: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal, Non-Functional (+5 more)

### Community 30 - "interviews_feedback_service.py"
Cohesion: 0.11
Nodes (28): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, CallUsage, log_feedback_summary(), One call's cost, summed over its attempts (what the feedback row stores). (+20 more)

### Community 31 - "interviews_evals.py"
Cohesion: 0.07
Nodes (53): anyio_from_thread, _action_and_gap(), _add_usage(), _case_inputs(), CaseResult, decide_run_scores(), DecisionSummary, EvalCase (+45 more)

### Community 32 - "test_profile_context.py"
Cohesion: 0.11
Nodes (40): ContextReport, estimate_tokens(), _log(), NamedTuple, Task, ThreadTurn, Step 4 of the feedback plan: what the score and write calls send, through the…, score_inputs() (+32 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.04
Nodes (113): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, 5. What can go wrong, 5. What can go wrong, Approaches Considered, FakeChatReply, langchain_core_output_parsers, langchain_core_outputs (+105 more)

### Community 35 - "EmbeddingKind"
Cohesion: 0.14
Nodes (28): EmbeddingKind, StrEnum, langchain_core_embeddings, Clock, make_embedder(), _make(), handler(), ok() (+20 more)

### Community 36 - "Completed Steps"
Cohesion: 0.08
Nodes (43): EmbeddingSizeError, A vector of another length than configured. Vectors of different sizes can't be…, log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip (+35 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.09
Nodes (47): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+39 more)

### Community 38 - "interviews_rag_evals.py"
Cohesion: 0.05
Nodes (76): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, presumption_hits(), Indexes of the questions that contain a presumption phrase (case-insensitive…, ArmInterview, ArmSummary, _check_verdict(), generation_item() (+68 more)

### Community 39 - "interviews_knowledge_utils.py"
Cohesion: 0.13
Nodes (27): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, _hash(), _listed(), load_corpus() (+19 more)

### Community 40 - "prompt_registry"
Cohesion: 0.08
Nodes (39): prompt_registry(), The app's registry, loaded once per process., Any, What the template sends for `values`, in our message shape: the system text,…, render_messages(), ChatPromptTemplate, 5. What can go wrong, test_every_prompt_has_its_own_role_line() (+31 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_chat_contract.py"
Cohesion: 0.07
Nodes (55): Build, 5. What can go wrong, 6. Try it yourself, FakeStreamReply, StreamOutcome, _collect(), _fake_stream(), _gemini() (+47 more)

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "llm"
Cohesion: 0.03
Nodes (126): as_chain(), log_switch(), BaseChatModel, Logger, A bare chat model (tests, a single provider) is a chain of one., One event per hand-over: provider names and the error class only, never text., complete_chat(), complete_structured() (+118 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "Settings"
Cohesion: 0.08
Nodes (35): App, database and auth settings. Every other group lives with its owner: the AI…, Settings, Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: Settings refactor (grouped, owned by their users), Overview, Project Rules Applied (+27 more)

### Community 48 - "profile_resume_files.py"
Cohesion: 0.14
Nodes (19): _content(), _escape(), _fill(), Image, make_pdf(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, A PDF with one page per list. `encrypt` adds a standard security handler whose… (+11 more)

### Community 49 - "retrieval_run_scores"
Cohesion: 0.18
Nodes (22): One retrieval case's outcome: the ranking by meaning and its metrics, the…, The run's averages, as the console prints them: an errored case counts as a…, retrieval_run_scores(), RetrievalRow, case(), CaseKind, parametrize, Profile cases in the retrieval eval (resume-aware-interview Step 9c; seam S5).… (+14 more)

### Community 50 - "test_speech_contracts.py"
Cohesion: 0.05
Nodes (47): _DeepgramAdapter, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer(), build_transcriber(), Speech-to-text for voice answers; None without a key. Never traced: audio and…, Text-to-speech for the interviewer's voice; None without a key (the interview…, DeepgramTranscriber, Any (+39 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.17
Nodes (37): decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap(), test_a_maximum_interview_stays_under_the_limit_and_beats_full_history_once_it_outgrows_the_window() (+29 more)

### Community 52 - "test_generation_eval.py"
Cohesion: 0.07
Nodes (47): Slice 6: Feedback and scoring, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview Feedback and Scoring (Slice 6), Functional, Goal (+39 more)

### Community 53 - "test_create_interview.py"
Cohesion: 0.17
Nodes (18): parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_different_users_each_keep_their_own_in_progress_session(), test_failure_while_saving_questions_rolls_everything_back() (+10 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.14
Nodes (37): 5. What can go wrong, Open Questions, fail(), error(), import_url(), long_posting(), page(), paste() (+29 more)

### Community 56 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal, Known limits (+7 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.06
Nodes (68): QuestionSource, Who wrote a stored question: the LLM, or (older sessions, whose questions were…, Call, group_requests(), _int(), NamedTuple, The events of each request, oldest request first (the id is on every line of…, The requests that logged this session, oldest first: the start, then one… (+60 more)

### Community 58 - "test_ranking_verdict.py"
Cohesion: 0.10
Nodes (45): group_verdicts(), GroupVariety, _post_judgements(), _print_group_verdicts(), ranking_verdict(), RankingReport, A U5n sheet: the verdict and topic variety of each input case, from the run's…, Read your filled-in sheet, print how often each arm ranked first, then post… (+37 more)

### Community 59 - "User"
Cohesion: 0.05
Nodes (66): alembic_config, hash_password(), verify_password(), Role, AuthController, Request -> service call, domain result -> response schema., get_controller(), get_service() (+58 more)

### Community 61 - "test_feedback_contract.py"
Cohesion: 0.08
Nodes (62): assess_evidence(), build_threads(), _check_lengths(), Evidence, FeedbackThread, _has_markup(), _normalized(), parse_score_reply() (+54 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.08
Nodes (33): placeholders(), PromptEntry, PromptRegistry, Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, PromptSource, check(), main() (+25 more)

### Community 64 - "typing"
Cohesion: 0.05
Nodes (42): Protocol, The speech-to-text contract features code against, separate from the text-only…, Transcriber, Protocol, The text-to-speech contract features code against, next to the speech-to-text…, SpeechSynthesizer, attempt(), NotFoundError (+34 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.10
Nodes (50): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, competencies() (+42 more)

### Community 66 - "test_rag_evals.py"
Cohesion: 0.06
Nodes (54): build_sheet(), competencies_of(), distractor_outranks(), filter_baseline(), _print_retrieval_row(), Collection, Exception, UUID (+46 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.10
Nodes (35): Limits, thresholds and messages of the résumé upload (resume-upload spec)., 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-… (+27 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.09
Nodes (69): Each active note's roles and levels, by note key: who can be given it (the eval…, case_set_problems(), ExtraSetup, _label_problems(), load_gaps(), load_postings(), Posting, _posting_case() (+61 more)

### Community 69 - "interviews_job_url_service.py"
Cohesion: 0.10
Nodes (38): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError (+30 more)

### Community 70 - "ErrorResponse"
Cohesion: 0.04
Nodes (58): ErrorResponse, BaseModel, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied (+50 more)

### Community 71 - "interviews_answer_service.py"
Cohesion: 0.06
Nodes (83): Interviewer, Deadline, fail_undecided(), The decide call gave no usable decision: the turn ends here, before a write…, The turn's LLM time budget, set once and asked by every call (an injectable…, The write's result decides the outcome, and the turn's summary line is logged.…, settle(), ChatModel (+75 more)

### Community 72 - "Tracer"
Cohesion: 0.06
Nodes (35): AbstractContextManager, The Langfuse SDK client, for tooling in `ai` that manages prompts (the sync…, Send what is still buffered, then stop the background exporter. Called once at…, Tracer, ChatModel, test_the_script_refuses_to_run_with_tracing_off(), The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result() (+27 more)

### Community 73 - "u8a_agent.py"
Cohesion: 0.07
Nodes (31): Agent, AgentServer, ChatContext, ConversationItemAddedEvent, livekit, livekit_agents, livekit_plugins, ModelSettings (+23 more)

### Community 74 - "test_context.py"
Cohesion: 0.09
Nodes (34): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, Inputs, manager(), NamedTuple, parametrize, System prompt, then every turn still kept, then the latest one; oldest turns go…, Stub (+26 more)

### Community 75 - "test_speech.py"
Cohesion: 0.08
Nodes (26): Review, test_any_other_speak_request_failure_is_a_server_error_not_a_crash(), test_every_configurable_encoding_has_a_media_type(), answered(), assert_hidden(), code(), fixture, parametrize (+18 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "CandidateProfile"
Cohesion: 0.19
Nodes (19): CandidateProfile, BaseModel, The candidate profile: what a résumé becomes, what is stored, and what the API…, The multipart upload: exactly one part, `file`. Extra form fields are refused., ResumeUploadIn, ExpectedProfile, _key(), BaseModel (+11 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.15
Nodes (19): _appears(), keep(), _normalized(), _phone_or_keep(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, The text with email addresses and phone numbers replaced by placeholders;…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, scrub_contacts() (+11 more)

### Community 79 - "Langfuse CLI Reference"
Cohesion: 0.20
Nodes (7): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options

### Community 80 - "interviews_report_render.py"
Cohesion: 0.15
Nodes (26): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+18 more)

### Community 81 - "test_feedback_turn.py"
Cohesion: 0.10
Nodes (30): FeedbackGenerator, BaseModel, T, UUID, At most two attempts; a retry only for a reply that came back but broke the…, At most two attempts of the write call only. Failing is fine: the template…, `schema` set: a structured call (the model fills it; `parse` still checks the…, Testing Strategy (+22 more)

### Community 82 - "test_tracing.py"
Cohesion: 0.05
Nodes (28): build_tracer(), On only when both keys are set. `environment` labels every trace: the caller…, contextvars, Completed Steps, client(), experiment(), propagated(), fixture (+20 more)

### Community 83 - "interviews_schema.py"
Cohesion: 0.05
Nodes (70): Page, BaseModel, MessageKind, MessageRole, Transcript item kinds: a question comes from interview_questions, the other two…, The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent, answer_out() (+62 more)

### Community 84 - "failed"
Cohesion: 0.12
Nodes (24): Check, check_decision(), check_reply(), check_streamed_reply(), pause_for(), Rule checks for one reply. Text checks look at the parsed question, or at the…, check_reply for interviewer_v5's streamed format: the CATEGORY line, then the…, The checks on what the candidate would read, whatever the reply format. (+16 more)

### Community 86 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.07
Nodes (30): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+22 more)

### Community 87 - "QuestionTurn"
Cohesion: 0.11
Nodes (28): An earlier question as the model would have written it. A follow-up was written…, interviewer_history(), interviewer_input_messages(), job_description_block(), NamedTuple, QuestionTurn, One answered question as the interviewer LLM sees it (reactions are app copy,…, Untrusted text, fenced as data. Tags inside it are neutralised so it can't… (+20 more)

### Community 88 - "InterviewMessage"
Cohesion: 0.06
Nodes (40): InterviewMessage, A candidate answer or the interviewer's reaction to one question. The questions…, 5. What can go wrong, 6. Try it yourself, AnswerController.stream_answer driven directly, for what a test client can't…, saved_answers(), summaries(), test_closing_the_stream_mid_turn_saves_nothing() (+32 more)

### Community 89 - "FakeProvider"
Cohesion: 0.11
Nodes (59): FakeProvider, as_chat(), console_number(), hints_of(), long_case(), main(), mentions(), noted() (+51 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.13
Nodes (32): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+24 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "profile_evals.py"
Cohesion: 0.09
Nodes (35): pacer(), wait(), `wait()` sleeps `pause` seconds on every call but the first. Called before each…, ProfileScore, NamedTuple, build_file(), case_scores(), CaseResult (+27 more)

### Community 93 - ".record_turn"
Cohesion: 0.04
Nodes (64): ErrorBody, QuestionNotCurrentError, Save one whole turn in one commit: advance the session, the answer, the…, Turn the outcome into rows and save the whole turn in one commit. `reaction` is…, done(), Baseline Failures, Changes Made, Deviations from Plan (+56 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "test_knowledge_utils.py"
Cohesion: 0.13
Nodes (24): pick_filter_notes(), T, UUID, Up to k of the eligible notes in an order seeded by the interview id: the same…, 5. What can go wrong, header(), parametrize, Path (+16 more)

### Community 96 - "5. What can go wrong"
Cohesion: 0.16
Nodes (20): 5. What can go wrong, Acceptance criteria trace, _example_names(), problems(), Which variables are not read by any group, or read into a different value., test_env_example_lists_exactly_the_variables_the_groups_read(), test_every_variable_is_still_read_into_the_same_value(), test_the_contract_names_a_variable_that_no_group_reads_or_reads_wrongly() (+12 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.14
Nodes (34): _embed(), ingest_corpus(), IngestCounts, IngestError, Exception, NamedTuple, Ingestion: turn the validated note chunks into stored rows with their…, Ingestion stopped; the message names the chunk (or the setting) and the reason,… (+26 more)

### Community 98 - "prompts_registry.py"
Cohesion: 0.11
Nodes (33): load_registry(), Path, StrEnum, The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, _read(), Status, hashlib, _entry() (+25 more)

### Community 99 - "profile_reply.py"
Cohesion: 0.15
Nodes (17): clean_profile(), fit(), ModelProject, ModelRole, BaseModel, The contract for the profile-extraction reply, and the check that enforces it.…, A schema-valid reply made safe to store: trimmed and cut to the caps, blanks…, Whitespace tidied, then cut to `max_length` on a word boundary (a single over-… (+9 more)

### Community 100 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 101 - "interviews_write.py"
Cohesion: 0.12
Nodes (19): The blocking write step: the interviewer writes the next question (or a follow-…, The attempt header the four reply loops share: decide, write, write stream and…, Iterate to get `(attempt, seconds_left)` for each reply attempt that may start.…, ReplyAttempts, An extra set of runs (not used for the verdict), Failures, Scores, Still to do (+11 more)

### Community 102 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 103 - "pytest"
Cohesion: 0.08
Nodes (17): pytest, parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text(), fixture, parametrize (+9 more)

### Community 104 - "exception_handlers.py"
Cohesion: 0.19
Nodes (22): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+14 more)

### Community 105 - "test_profile_read_resume.py"
Cohesion: 0.14
Nodes (39): make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), Text, read_resume(), ResumeUnsupportedRefusal, Run, one_column() (+31 more)

### Community 106 - "test_feedback_evals.py"
Cohesion: 0.10
Nodes (42): case(), Grader, lf(), main(), fixture, parametrize, Step 8 of the feedback plan: the feedback eval task (`--task feedback`). The…, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse… (+34 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.10
Nodes (29): _json_event(), LogEvent, parse_log(), Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).…, Reads both log formats, so a log that rotated mid-change (`app.log.1` text,…, _split_fields(), _text() (+21 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (24): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+16 more)

### Community 111 - "u8a_turn.py"
Cohesion: 0.11
Nodes (15): anyio_to_thread, LookupError, random, FloorTurns, Run A: one plain streamed call on the app's own provider chain; no decide, no…, TurnRecord, _ms(), _NoInterview (+7 more)

### Community 112 - "Feature: Langfuse Tracing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: Langfuse Tracing, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 113 - "Langfuse"
Cohesion: 0.17
Nodes (12): 1. Langfuse API via CLI, 2. Langfuse Documentation, 2a. Documentation Index (llms.txt), 2b. Fetch Individual Pages as Markdown, 2c. Search Documentation, Core Principles, Credentials, Detailed CLI Reference (+4 more)

### Community 114 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.13
Nodes (14): 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U2 — One tenacity retry policy for the AI call layer, Known Issues (+6 more)

### Community 115 - "merge_note_rankings"
Cohesion: 0.30
Nodes (14): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores., test_a_job_description_fill_note_also_in_the_profile_side_is_kept_once(), test_a_profile_note_the_job_description_already_picked_is_not_repeated() (+6 more)

### Community 116 - "profile_controller.py"
Cohesion: 0.14
Nodes (16): _out(), ProfileController, The signed-in user's résumé profile: request -> ProfileService, stored row ->…, delete_profile(), get_profile(), post, ProfileUser, A PDF or Word résumé (multipart part `file`, up to 2 MB and 5 pages) becomes… (+8 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_reference_note_context.py"
Cohesion: 0.18
Nodes (20): A note an interview was given: what the question writer sees (competency and…, ReferenceNote, first_user(), inputs(), _max_note(), anyio, parametrize, Reference notes in the question writer's input (knowledge-base-rag Step 9;… (+12 more)

### Community 120 - "interviews_feedback_evals.py"
Cohesion: 0.07
Nodes (50): Who wrote the feedback text: the write call, or the code's template when that…, TextSource, Band, _band_check(), check_feedback(), criterion_spread(), feedback_dataset_items(), feedback_hints_for() (+42 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "KnowledgeRepository"
Cohesion: 0.10
Nodes (31): KnowledgeRepository, Session, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, embedder(), labelled(), lf(), fixture (+23 more)

### Community 124 - "Project"
Cohesion: 0.18
Nodes (23): candidate_profile_block(), profile_items(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items: skills and technologies first (closest to note…, The profile's short items as one retrieval query. None: nothing to embed., Project (+15 more)

### Community 125 - "app_logs"
Cohesion: 0.03
Nodes (67): current_request_id(), _formatter(), _json(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging() (+59 more)

### Community 126 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links, Open Questions (+7 more)

### Community 127 - "validate_summary"
Cohesion: 0.12
Nodes (19): A running note is optional model output about the latest answer; it is sent…, The job-description summary replaces the original on every later call, so it…, validate_note(), validate_summary(), Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls (+11 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "Learnings: U5n — Make the notes help"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04) (+5 more)

### Community 131 - "QuestionCategory"
Cohesion: 0.10
Nodes (40): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, _check_question(), HeaderSplit, InterviewerReply (+32 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.10
Nodes (38): _clean(), _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship() (+30 more)

### Community 134 - "build_usage_report"
Cohesion: 0.35
Nodes (11): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums(), test_no_percentiles_without_llm_turns() (+3 more)

### Community 135 - "Blind ranking"
Cohesion: 0.06
Nodes (33): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid, Setup notes-qa-junior (+25 more)

### Community 136 - "hint_for"
Cohesion: 0.20
Nodes (10): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the…, reason_codes(), test_a_rate_limit_hint_says_it_is_not_a_quality_problem(), test_every_other_failure_has_a_hint() (+2 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "InterviewsRepository"
Cohesion: 0.04
Nodes (84): InterviewerUnavailableError, ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, Every LLM provider failed (or the reply was unusable) before a question could…, page_params(), PageParams, NamedTuple, Query (+76 more)

### Community 142 - "main.py"
Cohesion: 0.05
Nodes (46): Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, health_check(), known_env_names(), Every variable some settings group reads: core, AI and the interviews feedback…, ASGIApp, CurrentUserDep, Architecture & Design (+38 more)

### Community 143 - "check_prompts"
Cohesion: 0.10
Nodes (33): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 2. What it is (+25 more)

### Community 144 - "topic_order_verdicts"
Cohesion: 0.21
Nodes (16): U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), parametrize, ranked(), U5d: which input cases keep the topic-order prompt, from the blind ranking of…, group -> (setups O is first in, setups S is first in); returns (firsts, groups)., test_a_resume_case_that_is_behind_blocks_the_shared_prompt_even_if_the_pool_is_won(), test_a_tie_or_a_loss_keeps_the_shipped_prompt() (+8 more)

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

### Community 150 - "Feature: Settings refactor (grouped, owned by their users)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Edge Cases, Feature: Settings refactor (grouped, owned by their users), Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 151 - "Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.11
Nodes (18): Baseline Failures, Changes Made, Check results, Current Step, Debug Log, Deviations from Plan, Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?), Known Issues (+10 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: U8a — LiveKit spike"
Cohesion: 0.11
Nodes (17): 6. Live runs and learnings, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8a — LiveKit spike (+9 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.12
Nodes (29): embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job…, retrieval_lines() (+21 more)

### Community 156 - "Role"
Cohesion: 0.26
Nodes (16): Role, ground_profile(), The profile with every short item the source text does not contain dropped, and…, max_profile(), Every list full and every field at its cap: the largest profile 8c can store., profile(), parametrize, ground_profile: short items the model returned must appear in the text it was… (+8 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - "decision"
Cohesion: 0.16
Nodes (28): 5. What can go wrong, Deviations from Plan, decision(), labelled_cases(), last_line(), The trace id the fake gives a case in the given repeat's run (write and stream…, The console lines but the last, with the measured latencies blanked., run_decide() (+20 more)

### Community 160 - "test_follow_ups.py"
Cohesion: 0.25
Nodes (17): answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries(), test_a_failed_follow_up_write_ends_the_turn_and_saves_nothing() (+9 more)

### Community 161 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 162 - "interviews_constants.py"
Cohesion: 0.15
Nodes (20): Criterion, LevelGroup, What the score call rates, 1 to 5. Which ones apply depends on the question's…, Reactions are warmer for people early in their career and briefer for…, pick_reaction(), Random, A predefined, neutral acknowledgement for the answer just given; never the same…, Testing Strategy (+12 more)

### Community 163 - "main"
Cohesion: 0.05
Nodes (59): Any, TraceLabels, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,…, Run `task` once per item as one Langfuse experiment run (a dataset run the UI… (+51 more)

### Community 164 - "audio_container"
Cohesion: 0.25
Nodes (14): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, enum (+6 more)

### Community 165 - "Web"
Cohesion: 0.20
Nodes (5): fixture, Request, Response, The outside world of a test: which names resolve where, what each host serves,…, Web

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "Implementation Plan: Follow-up Questions (decide / write split)"
Cohesion: 0.12
Nodes (14): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Follow-up Questions (decide / write split), Overview (+6 more)

### Community 169 - "test_start_with_profile.py"
Cohesion: 0.22
Nodes (17): 5. What can go wrong, embedder(), first_question(), profile_of(), fixture, Starting an interview with the candidate's profile (resume-aware-interview Step…, A synthetic profile whose every free-text field carries `marker`, so a leak…, sent() (+9 more)

### Community 170 - "simulate_main_questions"
Cohesion: 0.07
Nodes (32): _arm_pins(), _pinned_context(), PinnedPrompts, _profile_scores(), ChatModel, Versions an arm pins on the stream route's variants; None leaves a variant on…, One interview's résumé metrics, for its Langfuse result; the same for every…, The versions an arm pins; None sends what the registry routes. (+24 more)

### Community 171 - "test_prompt_sync.py"
Cohesion: 0.21
Nodes (15): parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing(), test_check_exits_non_zero_on_edited_text_naming_route_and_version_and_writes_nothing(), test_check_reports_a_routed_version_that_was_never_pushed() (+7 more)

### Community 172 - ".routes"
Cohesion: 0.12
Nodes (17): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+9 more)

### Community 173 - "4. How it works"
Cohesion: 0.08
Nodes (25): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, Makes `fields` (at least `request_id`) part of every log line inside the block., ReadableRenderer, redact_sensitive() (+17 more)

### Community 174 - ".load"
Cohesion: 0.14
Nodes (15): Path, Self, Build every group from the environment and `env_file` (`None`: the environment…, fixture, `AiSettings` built from the env vars given, on top of a valid default provider;…, settings_with(), _settings(), _settings() (+7 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.15
Nodes (12): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 177 - "summarize_job_description"
Cohesion: 0.08
Nodes (35): ChatModel, NamedTuple, The job-description summary (made once at interview start), on the LangChain…, What one summary call gave: the usable summary (None when it can't replace the…, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), SummaryOutcome, log_llm_call() (+27 more)

### Community 178 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 179 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): 13. Phase 2 real runs (yours), Baseline Failures, Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions (+5 more)

### Community 180 - "interviews_posting_summaries.py"
Cohesion: 0.26
Nodes (14): fill_summaries(), main(), ChatModel, Path, Saves the summary of each messy posting in `retrieval_eval_postings.json`…, The postings with a summary added where there was none, and one message per…, save_postings(), posting() (+6 more)

### Community 181 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 182 - "interviews_context.py"
Cohesion: 0.06
Nodes (48): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, build_prompt_store(), PromptStore, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built… (+40 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "Implementation Plan: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.12
Nodes (14): Architecture & Design, Decisions (grilled with the user), Deviations from the first version of this plan (found during /implement), Implementation Plan: Eval runs in Langfuse (scores + datasets), Implementation Steps, Overview, Plan-defined criteria, Project Rules Applied (+6 more)

### Community 185 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 186 - "follow_up"
Cohesion: 0.17
Nodes (15): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+7 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.29
Nodes (10): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds(), test_a_write_retry_is_skipped_below_the_retry_minimum() (+2 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 190 - "test_tracing_lifespan.py"
Cohesion: 0.20
Nodes (7): fastapi_testclient, The app lifespan runs the prompt check before anything else (prompt-registry…, The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 191 - "Implementation: U5n — Make the notes help"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U5n — Make the notes help, Links, Open Questions (+5 more)

### Community 193 - "test_reply_contract.py"
Cohesion: 0.31
Nodes (17): parse(), parametrize, reply(), test_a_bad_note_is_dropped_but_the_question_is_kept(), test_a_field_other_than_question_category_and_note_is_still_rejected(), test_a_question_already_asked_is_rejected_ignoring_case_and_spacing(), test_a_single_code_fence_is_accepted(), test_a_valid_note_is_kept_trimmed() (+9 more)

### Community 203 - "build_context_manager"
Cohesion: 0.07
Nodes (42): lifespan(), FastAPI, The labelled text the write call is asked for (the parser reads it back…, build_context_manager(), A main-question write that carries the interview's own data: reference notes…, How many notes and whether the profile went into this write (numbers only, for…, `prompts` maps a strategy name to a prompt version (the eval runner's --prompt,…, WindowLedger (+34 more)

### Community 207 - "Implementation: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Deviations from Plan, Implementation: Eval runs in Langfuse (scores + datasets), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 210 - "parse_profile_reply"
Cohesion: 0.29
Nodes (16): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, parametrize, parse_profile_reply: the model's JSON -> a capped, cleaned CandidateProfile, or…, reply(), test_a_fenced_reply_is_read(), test_a_reply_outside_the_schema_is_invalid(), test_a_reply_that_is_not_one_json_object_is_invalid() (+8 more)

### Community 212 - "test_decide.py"
Cohesion: 0.22
Nodes (21): ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run() (+13 more)

### Community 220 - "LLMTimeoutError"
Cohesion: 0.05
Nodes (62): LLMTimeoutError, _from_status(), _google_error(), _mapped(), BaseException, Map what the LangChain/Gemini call layer raises to our LLMError types (spec…, The LLMError for `exc`, with `exc` as its cause. Messages are fixed text: a…, Seconds from the error's `google.rpc.RetryInfo` detail (Google's Retry-After);… (+54 more)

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

### Community 234 - "Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.17
Nodes (11): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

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

### Community 244 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.08
Nodes (25): LlmSettings, ProviderConfig, BaseModel, model_validator, One listed provider, resolved from its vendor settings., 4. How it works, Implementation Steps, Assertion edits for renamed setting paths (AC10) (+17 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 249 - "auth_header"
Cohesion: 0.04
Nodes (55): Affected Files & Patterns, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Start an Interview (backend), Module Structure & Layer Rules, Overview, Project Rules Applied (+47 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 252 - "test_note_rubric_warnings.py"
Cohesion: 0.25
Nodes (13): header(), parametrize, Rubric checks at ingest (U5d step 1; AC1, EC1-EC3): a section judges an answer…, test_a_section_with_one_strong_and_one_weak_answer_has_no_warning(), test_each_problem_is_its_own_warning_and_the_section_is_still_ingested(), test_lowercase_words_in_a_sentence_are_not_answers(), test_neither_strong_nor_weak_is_one_warning_naming_both(), test_no_strong_answer_is_one_warning() (+5 more)

### Community 253 - "U0 baselines"
Cohesion: 0.18
Nodes (10): Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines, U5a baselines (new retrieval case set; notes vs no notes) (+2 more)

### Community 255 - "test_layers.py"
Cohesion: 0.08
Nodes (50): _google_chat_model(), BaseChatModel, ast, 4. How it works, 5. What can go wrong, Implementation Steps, Changes Made, Skills Consulted During Implementation (+42 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "._provider_call"
Cohesion: 0.39
Nodes (4): Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 258 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 259 - "JobRole"
Cohesion: 0.07
Nodes (79): FeedbackScoreInputs, FeedbackWriteInputs, NamedTuple, Plain values for the score call: the whole interview, read once the interview…, Plain values for the write call: the stored scores and evidence, never the…, InterviewType, JobRole, Level (+71 more)

### Community 260 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 261 - "Implementation Plan: U5d — Focus the questions"
Cohesion: 0.17
Nodes (11): Approaches Considered, Blockers & Resolutions, Implementation Plan: U5d — Focus the questions, Moved to PM1 (post-MVP; not part of U5d), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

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

### Community 266 - "Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Eval log (+5 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "ContextManager"
Cohesion: 0.06
Nodes (48): get_chat_model(), ChatModel, The provider chain, built once at startup (app lifespan). Tests override this…, ContextManager, get_answer_controller(), get_answer_service(), ChatModel, Depends (+40 more)

### Community 270 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

### Community 271 - "Implementation: U4 Prompt Registry"
Cohesion: 0.11
Nodes (16): The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U4 Prompt Registry (+8 more)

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

### Community 293 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Goal, Non-Functional, Out of Scope (+5 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open, Eval log (+1 more)

### Community 296 - "_RoutedChatModel"
Cohesion: 0.33
Nodes (5): Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel

### Community 297 - "FakeSdk"
Cohesion: 0.16
Nodes (8): Skills Consulted, Testing Strategy, Constraints, FakeSdk, fixture, The slice of the Langfuse SDK the sync uses. A label lives on one version of a…, The registry version that carries `label` on this prompt., sdk()

### Community 298 - "interview_report.py"
Cohesion: 0.15
Nodes (19): html_target(), main(), Path, Session, UUID, Print the cost, effectiveness and efficiency of the interviewer. Numbers and…, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order. (+11 more)

### Community 299 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 300 - "interviewer_v6.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 301 - "interviewer_v6_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 302 - "interviewer_v7.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 303 - "Langfuse Prompt Migration"
Cohesion: 0.18
Nodes (9): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), Constraints (+1 more)

### Community 304 - "interviews_feedback_controller.py"
Cohesion: 0.07
Nodes (33): feedback_out(), FeedbackController, UUID, End-of-interview feedback: request -> FeedbackService, stored row ->…, The feedback and True when generated now (201), False when it was already…, What the client sees. Scores and text only once generated, so a half-written or…, get_feedback_controller(), FeedbackEvidenceOut (+25 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.12
Nodes (16): The notes stored for this interview at start, rank order; none for interviews…, 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Deviations from Plan, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues (+8 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.09
Nodes (37): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, 5. What can go wrong, anyio_backend(), _Broken, code_of() (+29 more)

### Community 309 - "Implementation Plan: Interview Room (backend)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Interview Room (backend), Overview, Project Rules Applied, Ready to Implement (+2 more)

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

### Community 315 - "Langfuse CLI Reference"
Cohesion: 0.20
Nodes (7): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options

### Community 316 - "Feature: U5d — Focus the questions"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions, Functional, Goal, Non-Functional (+6 more)

### Community 317 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

### Community 318 - "test_eval_runs.py"
Cohesion: 0.06
Nodes (51): _evaluation(), final_line(), git_commit(), notes_fingerprint(), Any, CompletedProcess, Score, What every eval task moved onto Langfuse experiments shares (langfuse-… (+43 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 322 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.25
Nodes (7): Approaches Considered, Blockers & Resolutions, Implementation Plan: U4 Prompt Registry, Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "Implementation: U3b2 — Retrieval on LangChain"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U3b2 — Retrieval on LangChain, Known Issues, Links (+5 more)

### Community 325 - "u8a_summary.py"
Cohesion: 0.36
Nodes (7): main(), _p50(), _p90(), Path, Per-stage p50/p90 of one or more run files, measured turns only (saved and not…, summarize(), statistics

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "RecordingClient"
Cohesion: 0.25
Nodes (3): Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, recording(), RecordingClient

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "Learn: Knowledge-base RAG for the question writer (Slice 8a)"
Cohesion: 0.10
Nodes (20): Why a section can't serve as a rubric. Judging an answer needs one Strong and…, _rubric_problems(), 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+12 more)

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

### Community 335 - "InterviewQuestion"
Cohesion: 0.06
Nodes (41): InterviewQuestion, InterviewSession, A question as it was shown: written by the LLM, or (older sessions) stored up…, Every stored question, grouped by interview in creation order (UUIDv7), for the…, Abandon the user's active session and save the new one with its questions and…, bad_parent(), main(), Session (+33 more)

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - "compute_overall"
Cohesion: 0.18
Nodes (12): compute_overall(), The mean of every criterion score of every main question, rounded half up to…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 9. Go deeper / Still open (+4 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Feature: Follow-up Questions (decide / write split)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Follow-up Questions (decide / write split), Functional, Goal, Non-Functional (+6 more)

### Community 341 - "GoogleEmbedder"
Cohesion: 0.06
Nodes (43): EmbeddingResult, BaseModel, GoogleEmbedder, Any, BaseTransport, Response, invoke(), The top-k eligible notes for one query vector that clear the threshold, most… (+35 more)

### Community 344 - "SafeFetcher"
Cohesion: 0.07
Nodes (26): _decode(), FetchedPage, FetchError, is_public_address(), BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach… (+18 more)

### Community 347 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 348 - "collections_abc"
Cohesion: 0.05
Nodes (69): get_synthesizer(), get_tracer(), get_transcriber(), Request, Request dependencies for the AI services every feature shares, built once at…, Built once at startup (app lifespan); a disabled tracer when the lifespan…, Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when no Deepgram key is configured… (+61 more)

### Community 354 - "FeedbackSettings"
Cohesion: 0.29
Nodes (12): FeedbackSettings, End-of-interview feedback: a score call, then a write call, under one budget…, env(), fixture, MonkeyPatch, parametrize, Path, test_a_value_out_of_bounds_refuses_to_start() (+4 more)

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

### Community 365 - "build_embedder"
Cohesion: 0.08
Nodes (25): build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+17 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.17
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 368 - "Implementation Plan: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.08
Nodes (24): 9. Go deeper / Still open, Architecture & Design, Blockers & Resolutions, Goals and edge cases (stand-in for the spec), Implementation Plan: Three New Interview Roles (designer, qa, devops), Overview, Project Rules Applied, Skills Consulted (+16 more)

### Community 369 - "Slices in detail"
Cohesion: 0.12
Nodes (15): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, Slices in detail, The rules for this path (+7 more)

### Community 370 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.18
Nodes (10): Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+2 more)

### Community 371 - "Langfuse"
Cohesion: 0.29
Nodes (7): 1. Langfuse API via CLI, Core Principles, Credentials, Detailed CLI Reference, Langfuse, Skill Feedback, Use case specific references

### Community 372 - "traces"
Cohesion: 0.29
Nodes (3): fixture, RecordingClient, traces()

### Community 373 - "Setup strong-backend-mid-no-jd+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid-no-jd+resume, X, Y

### Community 374 - "Setup strong-backend-mid+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid+resume, X, Y

### Community 375 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b), Known Issues, Links, Skills Consulted During Implementation, Status (+4 more)

### Community 376 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "LLMError"
Cohesion: 0.03
Nodes (102): Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, LLMError, Exception, Base for every provider failure. `retryable` marks faults that may pass on…, Attempted, _Call, _OutOfTime, BaseException (+94 more)

### Community 380 - "load_cases"
Cohesion: 0.33
Nodes (6): load_cases(), Path, test_at_least_ten_shipped_cases_are_labelled_with_both_injections(), test_shipped_cases_include_long_histories_and_a_long_job_description(), test_shipped_cases_load_and_cover_every_kind(), test_the_at_cap_case_carries_a_thread_with_two_follow_ups()

### Community 381 - "Implementation: Langfuse Tracing"
Cohesion: 0.15
Nodes (12): Baseline Failures, Commit message suggestion, Deviations from Plan, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+4 more)

### Community 382 - "Langfuse Prompt Migration"
Cohesion: 0.33
Nodes (5): 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "_parse"
Cohesion: 0.40
Nodes (4): attempt(), _parse(), Response, The first channel's best transcript (blank for silence) and the reported audio…

### Community 385 - "2. Langfuse Documentation"
Cohesion: 0.40
Nodes (5): 2. Langfuse Documentation, 2a. Documentation Index (llms.txt), 2b. Fetch Individual Pages as Markdown, 2c. Search Documentation, Documentation Workflow

### Community 386 - "Embedder"
Cohesion: 0.05
Nodes (39): Embedder, Protocol, `top_k_by_input` is how many notes each input case gets (0 = none; default the…, 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding (+31 more)

### Community 387 - "U8a spike: LiveKit voice latency"
Cohesion: 0.40
Nodes (4): Runs, Setup (once), Summary, U8a spike: LiveKit voice latency

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "note_parsing.py"
Cohesion: 0.23
Nodes (8): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), `parse_note` and `load_corpus` with the real section splitter, for tests that…

### Community 390 - "test_shipped_corpus.py"
Cohesion: 0.38
Nodes (6): is_rubric_warning(), parametrize, The shipped reference-note corpus (data/knowledge/): valid, broad enough, and…, test_every_role_and_level_has_enough_notes_for_filter_mode(), test_every_shipped_note_is_valid_and_raises_no_warning(), test_shipped_notes_do_not_add_rubric_problems()

### Community 391 - "experiments"
Cohesion: 0.50
Nodes (4): case(), experiments(), fixture, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…

### Community 392 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 395 - "LLMResult"
Cohesion: 0.03
Nodes (105): anyio, _finish_reason(), AIMessage, BaseChatModel, NamedTuple, The LangChain call layer's public face (U3a): the `ChatModel` type services are…, A structured call's outcome: the parsed object, or None with `error` saying why…, _result() (+97 more)

### Community 397 - "test_knowledge_ingest_cli.py"
Cohesion: 0.27
Nodes (14): main(), _parser(), ArgumentParser, Session, ingest(), Path, The ingest command: python -m…, test_a_failure_partway_names_the_chunk_and_exits_1() (+6 more)

### Community 398 - "Learn: A prompt registry with Langfuse Prompt Management (U4)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (+1 more)

### Community 399 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.14
Nodes (17): Testing Strategy, Baseline Failures, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module), Baseline Failures, Known Issues, Baseline Failures, Baseline Failures, Baseline Failures (+9 more)

### Community 400 - "interviews_model.py"
Cohesion: 0.05
Nodes (43): Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin (+35 more)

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

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 415 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 419 - "U3c (provider chain, question bank removed, old layer deleted) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U3c (provider chain, question bank removed, old layer deleted) vs. the baseline

### Community 420 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

## Knowledge Gaps
- **1587 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1582 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3472 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **64 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `Embedder`, `JobRole`, `test_generation_arms.py`, `AnswerService`, `experiments`, `ai_config.py`, `test_summary_evals.py`, `LLMResult`, `InterviewsRepository`, `ContextManager`, `Implementation: U4 Prompt Registry`, `InterviewerInputs`, `test_feedback_endpoint.py`, `interviews_feedback_service.py`, `interviews_evals.py`, `decision`, `FakeChatModel`, `main`, `Completed Steps`, `interviews_rag_evals.py`, `test_chat_contract.py`, `test_prompt_sync.py`, `llm`, `summarize_job_description`, `test_generation_eval.py`, `interviews_context.py`, `Implementation Plan: Eval runs in Langfuse (scores + datasets)`, `test_ranking_verdict.py`, `test_tracing_routes.py`, `test_eval_runs.py`, `prompts_sync.py`, `test_tracing_lifespan.py`, `test_retrieval_case_set.py`, `interviews_answer_service.py`, `RecordingClient`, `Implementation: Eval runs in Langfuse (scores + datasets)`, `test_feedback_turn.py`, `test_tracing.py`, `test_decide.py`, `How to evaluate an AI feature: from the command to the fix`, `FakeProvider`, `test_prompt_store.py`, `collections_abc`, `profile_evals.py`, `5. What can go wrong`, `test_feedback_evals.py`, `KnowledgeRepository`, `traces`, `interviews_feedback_evals.py`, `LLMError`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `errors.py`, `AnswerService`, `ai_config.py`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `LLMResult`, `ContextManager`, `SettingsGroup`, `InterviewerInputs`, `interviews_feedback_service.py`, `interviews_evals.py`, `FakeChatModel`, `Completed Steps`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `interviews_rag_evals.py`, `simulate_main_questions`, `test_chat_contract.py`, `llm`, `summarize_job_description`, `test_speech_contracts.py`, `test_gateway.py`, `Implementation Plan: Interview Room (backend)`, `interviews_report.py`, `typing`, `FakeEmbedder`, `test_rag_evals.py`, `interviews_answer_service.py`, `u8a_agent.py`, `test_speech.py`, `test_feedback_turn.py`, `GoogleEmbedder`, `FakeProvider`, `LLMTimeoutError`, `collections_abc`, `test_knowledge_ingest.py`, `interviews_write.py`, `u8a_turn.py`, `Feature: Langfuse Tracing`, `test_layers.py`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Why does `FakeProvider` connect `FakeProvider` to `._provider_call`, `test_generation_arms.py`, `JobRole`, `Implementation: AI module restructure`, `LLMResult`, `ContextManager`, `SettingsGroup`, `Slices in detail`, `InterviewerInputs`, `test_feedback_endpoint.py`, `decision`, `Feature: Context Management for the Interview LLM Calls`, `main`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `Feature: AI module restructure (`app/ai/` by capability)`, `llm`, `summarize_job_description`, `test_generation_eval.py`, `Learn: a provider fallback chain (U3c, built; real-model runs pending)`, `Implementation Plan: Eval runs in Langfuse (scores + datasets)`, `test_rag_evals.py`, `ErrorResponse`, `interviews_answer_service.py`, `failed`, `Reply`, `QuestionTurn`, `collections_abc`, `.record_turn`, `build_embedder`, `Implementation Plan: Résumé upload and candidate profile (Slice 8c)`, `The fundamentals`, `LLMError`, `Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 56 INFERRED edges - model-reasoned connections that need verification._
- **Are the 30 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Are the 64 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 64 INFERRED edges - model-reasoned connections that need verification._
- **Are the 100 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 100 INFERRED edges - model-reasoned connections that need verification._
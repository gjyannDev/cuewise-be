# Graph Report - cuewise-be  (2026-12-07)

## Corpus Check
- 667 files · ~653,954 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 12 file(s) not represented in the graph (top: (none) 5, .example 2, .ini 1)

## Summary
- 9064 nodes · 25152 edges · 431 communities (362 shown, 69 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 5032 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `2bd30887`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- test_generation_arms.py
- test_interview_report.py
- errors.py
- User
- AnswerService
- test_job_url_utils.py
- build_chat_model
- test_summary_evals.py
- test_settings_base.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- test_answer_llm.py
- test_deepgram.py
- main.py
- get_logger
- test_safe_fetch.py
- PageParams
- Implementation: Prompt Registry
- cuewise-be
- decode_token
- Strategy
- test_feedback_endpoint.py
- Feature: Interview History List (backend)
- interviews_feedback_evals.py
- interviews_evals.py
- InterviewerInputs
- Feature: Context Management for the Interview LLM Calls
- test_chat.py
- EmbeddingKind
- interviews_retrieval_service.py
- test_profile_eval_metrics.py
- interviews_rag_evals.py
- interviews_knowledge_utils.py
- prompt_registry
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- FakeChatModel
- Blind ranking
- llm
- test_transcribe.py
- test_config.py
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
- auth_model.py
- test_tracing_routes.py
- interviews_live_service.py
- Rules
- prompts_sync.py
- interviews_voice_service.py
- FakeEmbedder
- read_rankings
- test_profile_routes.py
- test_retrieval_case_set.py
- interviews_job_url_service.py
- ErrorResponse
- Interviewer
- FakeClient
- json
- test_realtime_livekit.py
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- CandidateProfile
- scrub_contacts
- Langfuse CLI Reference
- interviews_report_render.py
- auth_header
- FakeLangfuse
- interviews_answer_controller.py
- failed
- FakeProvider
- How to evaluate an AI feature: from the command to the fix
- test_interviewer_messages.py
- test_answer_stream.py
- test_evals.py
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- profile_evals.py
- .record_turn
- Langfuse Observability
- interviews_answer_service.py
- test_tracing.py
- test_knowledge_ingest.py
- load_registry
- get_current_user
- interviews_job_url_utils.py
- LLMResult
- Implementation: Context Management for the Interview LLM Calls
- pytest
- exception_handlers.py
- test_profile_read_resume.py
- test_feedback_evals.py
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- Implementation: U3b2 — Retrieval on LangChain
- test_profile_extract.py
- Feature: Langfuse Tracing
- Langfuse
- Implementation: U2 — One tenacity retry policy for the AI call layer
- merge_note_rankings
- ProfileService
- The fundamentals
- Langfuse Implementation Notes
- test_stream_turn.py
- run_generation
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- Project
- app_logs
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- Implementation Plan: Context Management for the Interview LLM Calls
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Learnings: U5n — Make the notes help
- QuestionCategory
- Judge Calibration
- profile_resume_utils.py
- Implementation Steps
- Blind ranking
- Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)
- Prompt Engineering
- Implementation: Split interviews_dependencies.py by responsibility
- Langfuse Implementation Notes
- Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted
- test_guards.py
- test_prompt_check.py
- InterviewQuestion
- Langfuse v4 project migration
- Judge Calibration
- Slices in detail
- Langfuse CI/CD
- Prompt Engineering
- Feature: Settings refactor (grouped, owned by their users)
- RetrievalCase
- Implementation: Agentic Workflow v2
- Implementation: U8a — LiveKit spike
- test_start_reference_notes.py
- Role
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- decision
- InterviewSession
- test_answer_with_profile.py
- Embedder
- Tracer
- Completed Steps
- interviews_summary_evals.py
- Implementation: LLM as the Interviewer (it asks the questions)
- setup_logging
- test_start_with_profile.py
- topic_order_verdicts
- test_prompt_sync.py
- .routes
- 4. How it works
- .load
- Blind ranking
- Implementation: Three New Interview Roles (designer, qa, devops)
- summarize_job_description
- Implementation: Follow-up Questions (decide / write split)
- Implementation: Langfuse experiments for the interviews evals
- test_feedback_contract.py
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- interviews_context.py
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- test_chat_contract.py
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- FakeTranscriber
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- Platform and DevOps practice
- ReplyAttempts
- test_tracing_lifespan.py
- LogCapture
- users_utils.py
- test_reply_contract.py
- build_context_manager
- LlmSettings
- parse_profile_reply
- test_decide.py
- test_turn_unavailable.py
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
- test_profile_redaction.py
- Communication and priorities
- Engineering habits
- Senior judgement
- Implementation: U3a LangChain foundation + first chains
- Design fundamentals
- DevOps fundamentals
- Test strategy and quality leadership
- Quality assurance basics
- Writing a knowledge-base note (guide)
- test_stream_answer.py
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- Implementation: Settings refactor (grouped, owned by their users)
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Feature: U1 structlog (structured JSON logs)
- interviews/conftest.py
- Feature: U5n — Make the notes help
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- note_parsing.py
- U0 baselines
- test_layers.py
- Feature: Job URL (Slice 8b)
- Changes Made
- test_log_context.py
- JobRole
- Implementation: AI module restructure
- ContextManager
- feedback_score_v1.md
- Learn: Adding interview roles (designer, qa, devops)
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- KnowledgeRepository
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
- Implementation Plan: U4 Prompt Registry
- main
- Feature: AI module restructure (`app/ai/` by capability)
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- run_task
- check_layers
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- FakeSynthesizer
- interviewer_v7_json.md
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- Langfuse CLI Reference
- Feature: U5d — Focus the questions
- test_retry_budget.py
- test_eval_runs.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- realtime_livekit.py
- Feature: Langfuse experiments for the interviews evals
- Feature: LLM as the Interviewer (it asks the questions)
- Implementation: U3b1 Interview calls on LangChain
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
- InterviewMessage
- Implementation Plan: Job URL (Slice 8b)
- test_transcript.py
- Setup neither-devops-mid
- Setup notes-designer-mid
- follow_up
- LLMError
- SafeFetcher
- Learn: Résumé upload and the candidate profile (Slice 8c)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- test_interview_report_formats.py
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- Setup strong-backend-mid
- Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- Implementation Plan: Three New Interview Roles (designer, qa, devops)
- AI Engineering Upgrade Path (Cuewise)
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- Langfuse
- traces
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- test_list_users.py
- interviewer_v10.md
- interviewer_v9.md
- LLMTimeoutError
- Cuewise BE — Project Instructions
- Implementation: Langfuse Tracing
- Feature: U8b1 — Live token route
- U5n: notes per input case vs the notes-on baseline
- Implementation: U1 structlog (structured JSON logs)
- 2. Langfuse Documentation
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- U8a spike: LiveKit voice latency
- U5d: topic order per input case vs U5n's shipped prompts
- build_usage_report
- Learn: The `app/ai/` package (AI code organised by capability)
- experiments
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- ChatTrace
- check_sdks
- test_knowledge_ingest_cli.py
- prompt_template
- Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)
- interviews_model.py
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- Implementation Plan: LLM as the Interviewer (it asks the questions)
- Feature: Layered Modules (route -> controller -> service -> repository)
- interviewer_v13_json.md
- Langfuse CI/CD
- Implementation Plan: Langfuse Tracing
- Implementation: U5d — Focus the questions
- Implementation Plan: UUID primary keys
- test_context_controller.py
- Implementation Plan: Split interviews_dependencies.py by responsibility
- TurnRecord
- Implementation Plan: U3a LangChain foundation + first chains
- Feature: U3b1 Interview calls on LangChain
- Implementation Plan: U8a — LiveKit spike
- test_llm_fixture.py
- profile_extract_v1.md
- Learn: A prompt registry with Langfuse Prompt Management (U4)
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- FakeObservation
- .__call__
- Clock
- _Usage
- env
- _reset_request_id
- stream

## God Nodes (most connected - your core abstractions)
1. `Tracer` - 186 edges
2. `FakeChatModel` - 183 edges
3. `FakeProvider` - 149 edges
4. `LLMError` - 144 edges
5. `User` - 140 edges
6. `JobRole` - 140 edges
7. `LLMResult` - 127 edges
8. `Level` - 119 edges
9. `LLMServerError` - 106 edges
10. `InterviewType` - 98 edges

## Surprising Connections (you probably didn't know these)
- `Final results (2026-11-29)` --references--> `LlmSettings`  [INFERRED]
  docs/features/config-refactor/task.md → app/ai/ai_config.py
- `Edge Cases` --references--> `get_chat_model()`  [INFERRED]
  docs/features/ai-module-restructure/spec.md → app/ai/ai_dependencies.py
- `6. Try it yourself` --references--> `get_tracer()`  [INFERRED]
  docs/features/split-interviews-dependencies/learnings.md → app/ai/ai_dependencies.py
- `Acceptance Criteria` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py
- `Functional` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py

## Import Cycles
- None detected.

## Communities (431 total, 69 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.07
Nodes (49): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, StreamOutcome, _gemini(), _gemini_stream(), Any (+41 more)

### Community 1 - "LLMServerError"
Cohesion: 0.09
Nodes (59): anyio_lowlevel, LLMRateLimitError, LLMServerError, 5xx or a dropped connection: the provider's side failed., parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is… (+51 more)

### Community 2 - "test_generation_arms.py"
Cohesion: 0.08
Nodes (56): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, 5. What can go wrong, _message(), ProviderChatModel, AIMessage, Any, BaseMessage (+48 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.10
Nodes (67): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, log_retrieval(), Which reference notes an interview got at start: mode, count, scores, how many…, analysis(), answer(), emit_answer_turn(), emit_call() (+59 more)

### Community 4 - "errors.py"
Cohesion: 0.08
Nodes (51): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, _cause() (+43 more)

### Community 5 - "User"
Cohesion: 0.07
Nodes (65): alias, AnswerControllerDep, RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., Permission, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), User (+57 more)

### Community 6 - "AnswerService"
Cohesion: 0.07
Nodes (57): anyio_to_thread, Delta, PhaseChanged, NamedTuple, The next chunk of the question being written (shown as it arrives)., The question text streamed so far is taken back: that draft failed, another one…, Reset, AnswerService (+49 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.12
Nodes (36): extract_job_text(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, At most `limit` characters, cut at the last whitespace so no word is split;…, truncate_on_word(), jsonld(), page() (+28 more)

### Community 8 - "build_chat_model"
Cohesion: 0.13
Nodes (24): build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in…, asyncio, Changes Made, langchain_google_genai, primary(), fixture, `build_chat_model`: the provider chain, one LangChain chat model per listed… (+16 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.12
Nodes (27): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, check_summary(), _has_fact(), ChatModel, The app's own summary call (`summarize_job_description`, as `InterviewsService`…, run_summary_case(), case() (+19 more)

### Community 10 - "test_settings_base.py"
Cohesion: 0.06
Nodes (61): LangfuseSettings, PromptsSettings, Text-to-speech (the interviewer's voice)., Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., TtsSettings, check_env_file(), BaseSettings (+53 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (37): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+29 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "test_answer_llm.py"
Cohesion: 0.07
Nodes (32): 2. What it is, Learning Log (`learnings.md`), 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself (+24 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.11
Nodes (38): anyio_backend(), audio(), listen_body(), make_synthesizer(), _make(), make_transcriber(), _make(), handler() (+30 more)

### Community 16 - "main.py"
Cohesion: 0.04
Nodes (98): AiSettings, ProviderConfig, BaseModel, Speech-to-text (voice answers). The names do not share a prefix, so each field…, The speech vendor (Deepgram): one key and base URL serve both directions. No…, One listed provider, resolved from its vendor settings., SpeechSettings, SttSettings (+90 more)

### Community 17 - "get_logger"
Cohesion: 0.08
Nodes (31): get_logger(), Logger, AsyncBaseTransport, 5. What can go wrong, fastapi_responses, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on…, test_a_key_that_only_contains_a_sensitive_word_is_kept() (+23 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (42): FetchedPage, Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request (+34 more)

### Community 19 - "PageParams"
Cohesion: 0.07
Nodes (36): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, UsersController (+28 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 26 - "decode_token"
Cohesion: 0.12
Nodes (31): InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, create_token(), decode_token(), Any (+23 more)

### Community 27 - "Strategy"
Cohesion: 0.40
Nodes (4): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.11
Nodes (58): InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, 5. What can go wrong, 8. Check your understanding, fresh_limiter(), happy(), interview(), post() (+50 more)

### Community 29 - "Feature: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal, Non-Functional (+5 more)

### Community 30 - "interviews_feedback_evals.py"
Cohesion: 0.04
Nodes (114): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, build_threads(), _check_lengths(), compute_overall() (+106 more)

### Community 31 - "interviews_evals.py"
Cohesion: 0.06
Nodes (72): anyio_from_thread, _action_and_gap(), _add_usage(), _case_inputs(), CaseResult, Check, check_reply(), check_streamed_reply() (+64 more)

### Community 32 - "InterviewerInputs"
Cohesion: 0.05
Nodes (79): estimate_tokens(), InterviewerInputs, Plain values for one interviewer or decide call., An earlier question as the model would have written it. A follow-up was written…, A main-question write that carries the interview's own data: reference notes…, How many notes and whether the profile went into this write (numbers only, for…, WindowLedger, WithInterviewData (+71 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "test_chat.py"
Cohesion: 0.07
Nodes (59): NamedTuple, A structured call's outcome: the parsed object, or None with `error` saying why…, Structured, LLMRequestError, Other 4xx (bad key, bad request): retrying sends the same broken request again., 5. What can go wrong, 5. What can go wrong, call() (+51 more)

### Community 35 - "EmbeddingKind"
Cohesion: 0.10
Nodes (38): EmbeddingKind, EmbeddingSizeError, StrEnum, A vector of another length than configured. Vectors of different sizes can't be…, 6. Try it yourself, langchain_core_embeddings, Clock, make_embedder() (+30 more)

### Community 36 - "interviews_retrieval_service.py"
Cohesion: 0.05
Nodes (55): One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, Step, Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip, The notes stored for this interview at start, rank order; none for interviews…, _degrade_reason() (+47 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.10
Nodes (43): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+35 more)

### Community 38 - "interviews_rag_evals.py"
Cohesion: 0.04
Nodes (90): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, presumption_hits(), Indexes of the questions that contain a presumption phrase (case-insensitive…, ArmSummary, _check_verdict(), filter_baseline(), _group_verdict() (+82 more)

### Community 39 - "interviews_knowledge_utils.py"
Cohesion: 0.07
Nodes (53): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, _hash(), _listed(), load_corpus() (+45 more)

### Community 40 - "prompt_registry"
Cohesion: 0.08
Nodes (49): prompt_registry(), The app's registry, loaded once per process., decision_values(), interviewer_v2_values(), Per-interview constants only, so the text is identical on every call of an…, Per-interview constants only, like v2: the decide call's system prompt never…, summary_values(), parametrize (+41 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "FakeChatModel"
Cohesion: 0.07
Nodes (67): 5. What can go wrong, 6. Try it yourself, 9. Still open, Affected Files & Patterns, anyio, test_a_stream_that_fails_after_its_first_chunk_does_not_switch(), test_a_stream_that_fails_before_its_first_chunk_switches_provider(), test_a_stream_with_every_provider_down_raises_the_last_error() (+59 more)

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "llm"
Cohesion: 0.04
Nodes (103): ChatChain, log_switch(), Logger, Ordered `(provider name, chat model)` pairs; the first is the primary., One event per hand-over: provider names and the error class only, never text., complete_chat(), complete_structured(), Any (+95 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.16
Nodes (18): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development(), test_core_holds_only_app_database_and_auth_settings() (+10 more)

### Community 48 - "profile_resume_files.py"
Cohesion: 0.10
Nodes (37): build_file(), The case as the file a candidate would upload. Hidden lines are white (PDF) or…, _content(), _escape(), _fill(), Image, make_pdf(), plain_zip() (+29 more)

### Community 49 - "retrieval_run_scores"
Cohesion: 0.16
Nodes (24): distractor_outranks(), One retrieval case's outcome: the ranking by meaning and its metrics, the…, The run's averages, as the console prints them: an errored case counts as a…, True when a distractor sits above the best expected note in the full ranking…, retrieval_run_scores(), RetrievalRow, case(), CaseKind (+16 more)

### Community 50 - "test_speech_contracts.py"
Cohesion: 0.06
Nodes (43): _DeepgramAdapter, T, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer(), build_transcriber(), Speech-to-text for voice answers; None without a key. Never traced: audio and…, Text-to-speech for the interviewer's voice; None without a key (the interview…, DeepgramTranscriber (+35 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.17
Nodes (36): decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap(), test_a_maximum_interview_stays_under_the_limit_and_beats_full_history_once_it_outgrows_the_window() (+28 more)

### Community 52 - "test_generation_eval.py"
Cohesion: 0.07
Nodes (45): argparse, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview Feedback and Scoring (Slice 6), Functional, Goal (+37 more)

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
Cohesion: 0.08
Nodes (57): group_requests(), The events of each request, oldest request first (the id is on every line of…, analyze_interview(), analyze_rollup(), _answer_growth(), _avg(), Bundle, _call_table() (+49 more)

### Community 58 - "test_ranking_verdict.py"
Cohesion: 0.12
Nodes (37): GroupVariety, _print_group_verdicts(), ranking_verdict(), RankingReport, A U5n sheet: the verdict and topic variety of each input case, from the run's…, Do the notes help? Shown only when the notes arm (C) was ranked first in…, A group's topic variety: per arm, the mean over its setups of the distinct…, `groups`: setup -> input case; `competencies`: arm -> setup -> each repeat's… (+29 more)

### Community 59 - "auth_model.py"
Cohesion: 0.06
Nodes (54): hash_password(), verify_password(), permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role, AuthController, Request -> service call, domain result -> response schema. (+46 more)

### Community 61 - "interviews_live_service.py"
Cohesion: 0.05
Nodes (54): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, Exception, The vendor failed to build or sign a room token. The message is generic: the…, What a client needs to join: the server URL, a token for one room, the room,…, A token that lets `identity` join `room` only. Raises `RoomTokenError` when it…, RoomAccess, RoomTokenError (+46 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.07
Nodes (34): placeholders(), PromptEntry, PromptRegistry, Every problem, each naming the version or route: files, hashes, variables,…, The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, text_sha256(), PromptSource (+26 more)

### Community 64 - "interviews_voice_service.py"
Cohesion: 0.07
Nodes (33): get_synthesizer(), get_transcriber(), Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when no Deepgram key is configured…, Protocol, Transcriber, Protocol, `text` spoken in the configured voice, as one whole clip. (+25 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.10
Nodes (49): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, competencies(), embedder_for() (+41 more)

### Community 66 - "read_rankings"
Cohesion: 0.11
Nodes (25): Each active note's roles and levels, by note key: who can be given it (the eval…, build_sheet(), Exception, _ranking(), _rating(), One block per setup with each arm's question set under a neutral label in a…, Every setup of the key must have one complete ranking; anything else, and any…, `fit relevance variety specificity`, whole numbers 1 to 5; relevance may be `-`… (+17 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.18
Nodes (38): case_set_problems(), _is_short_items(), What is wrong with the labelled set, one message each (empty = fine). With…, 5. What can go wrong, case(), cells(), full_set(), hard_negatives() (+30 more)

### Community 69 - "interviews_job_url_service.py"
Cohesion: 0.11
Nodes (35): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError (+27 more)

### Community 70 - "ErrorResponse"
Cohesion: 0.04
Nodes (55): ErrorResponse, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied, Ready to Implement (+47 more)

### Community 71 - "Interviewer"
Cohesion: 0.08
Nodes (49): Decision, Interviewer, apply_limits(), Deadline, _decision_label(), fail_undecided(), plan_write(), UUID (+41 more)

### Community 72 - "FakeClient"
Cohesion: 0.11
Nodes (22): The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_with_a_prompt_link_links_its_generation_to_the_prompt(), test_a_call_without_a_link_has_no_prompt_field(), test_a_disabled_tracer_records_nothing(), test_a_failed_call_records_an_error_with_the_error_class(), test_a_langfuse_failure_never_fails_the_call() (+14 more)

### Community 73 - "json"
Cohesion: 0.10
Nodes (24): AgentServer, json, livekit, livekit_agents, livekit_plugins, _build_server(), entrypoint(), FloorTurns (+16 more)

### Community 74 - "test_realtime_livekit.py"
Cohesion: 0.06
Nodes (37): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+29 more)

### Community 75 - "test_speech.py"
Cohesion: 0.08
Nodes (29): 5. What can go wrong, Review, test_any_other_speak_request_failure_is_a_server_error_not_a_crash(), test_every_configurable_encoding_has_a_media_type(), test_a_transcription_fills_every_result_field(), test_a_vendor_failure_is_an_llm_error_with_its_attempts(), answered(), assert_hidden() (+21 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues (+8 more)

### Community 77 - "CandidateProfile"
Cohesion: 0.19
Nodes (20): CandidateProfile, BaseModel, The multipart upload: exactly one part, `file`. Extra form fields are refused., ResumeUploadIn, ExpectedProfile, _key(), ProfileScore, BaseModel (+12 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.24
Nodes (13): _phone_or_keep(), The text with email addresses and phone numbers replaced by placeholders;…, scrub_contacts(), Match, parametrize, scrub_contacts: email addresses and phone numbers removed before the résumé…, test_a_plain_email_is_removed(), test_an_email_with_plus_dots_and_subdomains_is_removed() (+5 more)

### Community 79 - "Langfuse CLI Reference"
Cohesion: 0.20
Nodes (7): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options

### Community 80 - "interviews_report_render.py"
Cohesion: 0.14
Nodes (28): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+20 more)

### Community 81 - "auth_header"
Cohesion: 0.06
Nodes (29): Affected Files & Patterns, auth_header(), _header(), Bearer header for a user; pass role to mint a token whose role claim differs…, answer(), _answer(), live_token(), _live_token() (+21 more)

### Community 82 - "FakeLangfuse"
Cohesion: 0.07
Nodes (24): 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Eval log (AI features only), Learn: Prompt registry (one place for prompt versions and routing), experiment() (+16 more)

### Community 83 - "interviews_answer_controller.py"
Cohesion: 0.08
Nodes (41): The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent, answer_out(), AnswerController, _error_event(), _event(), _frame(), AnswerEvent (+33 more)

### Community 84 - "failed"
Cohesion: 0.13
Nodes (19): check_decision(), pause_for(), The decide reply against the case's label; the injection check reads the raw…, Seconds to wait between cases: what `--pause-seconds` asked for, else the…, Slice 6: Feedback and scoring, failed(), labelled(), parametrize (+11 more)

### Community 85 - "FakeProvider"
Cohesion: 0.17
Nodes (16): ReasoningEffort, Reply, FakeProvider, A text reply is streamed word by word; a FakeStream as scripted. An LLMError…, hints_of(), mentions(), The hints on one case's result in Langfuse., test_a_cut_off_reply_hints_at_max_tokens_before_quality() (+8 more)

### Community 86 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.14
Nodes (17): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+9 more)

### Community 87 - "test_interviewer_messages.py"
Cohesion: 0.12
Nodes (26): interviewer_history(), interviewer_input_messages(), job_description_block(), Untrusted text, fenced as data. Tags inside it are neutralised so it can't…, The interview's reference notes, fenced as data like the job description, most…, Answered questions with their answers (and the model's note on each), in…, Everything after the system prompt: the job description as user data (with the…, reference_notes_block() (+18 more)

### Community 88 - "test_answer_stream.py"
Cohesion: 0.08
Nodes (21): assert_one_terminal(), follow_up_json(), message_count(), anyio, fixture, parametrize, POST /interviews/{id}/messages/stream: one answer turn as Server-Sent Events…, An owner with a started 3-question behavioral interview: (owner, session_id,… (+13 more)

### Community 89 - "test_evals.py"
Cohesion: 0.13
Nodes (37): load_cases(), Path, last_line(), long_case(), main(), noted(), The console lines but the last, with the measured latencies blanked., reply() (+29 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.14
Nodes (31): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+23 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "profile_evals.py"
Cohesion: 0.10
Nodes (29): pacer(), wait(), `wait()` sleeps `pause` seconds on every call but the first. Called before each…, build_tracer(), On only when both keys are set. `environment` labels every trace: the caller…, case_scores(), CaseResult, EvalCase (+21 more)

### Community 93 - ".record_turn"
Cohesion: 0.05
Nodes (57): QuestionNotCurrentError, ActionKnown, The turn's final action, sent only once nothing can change it (a follow-up only…, Save one whole turn in one commit: advance the session, the answer, the…, AnswerOut, Turn the outcome into rows and save the whole turn in one commit. `reaction` is…, done(), Architecture & Design (+49 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "interviews_answer_service.py"
Cohesion: 0.09
Nodes (36): InterviewerUnavailableError, Every LLM provider failed (or the reply was unusable) before a question could…, sum_known(), interviewer_inputs(), llm_question(), How an answer turn's inputs are built from the session, and how a question the…, A question the LLM wrote; `results` is every call of the turn, so the stored…, SortDirection (+28 more)

### Community 96 - "test_tracing.py"
Cohesion: 0.08
Nodes (12): client(), propagated(), fixture, Langfuse tracing: the Tracer (on/off, fail-open: traces, steps, scores,…, result(), _settings(), test_both_keys_build_an_enabled_tracer(), test_close_on_a_disabled_tracer_does_nothing() (+4 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.19
Nodes (25): InterviewSessionChunk, A reference note one interview was given at start: the same notes for every…, IngestError, Exception, Ingestion stopped; the message names the chunk (or the setting) and the reason,…, active(), chunks(), corpus() (+17 more)

### Community 98 - "load_registry"
Cohesion: 0.12
Nodes (31): load_registry(), Path, StrEnum, _read(), Status, _entry(), ok(), fixture (+23 more)

### Community 99 - "get_current_user"
Cohesion: 0.08
Nodes (27): ForbiddenError, Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, get_current_user(), Depends, Route guard: the caller's DB role must be one of `roles`. Use for coarse gates…, check(), require_roles() (+19 more)

### Community 100 - "interviews_job_url_utils.py"
Cohesion: 0.14
Nodes (16): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+8 more)

### Community 101 - "LLMResult"
Cohesion: 0.04
Nodes (88): anyio, The embedding contract features code against, separate from the chat model. An…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, _finish_reason(), AIMessage, BaseChatModel, The LangChain call layer's public face (U3a): the `ChatModel` type services are… (+80 more)

### Community 102 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 103 - "pytest"
Cohesion: 0.08
Nodes (14): pytest, parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions(), parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms() (+6 more)

### Community 104 - "exception_handlers.py"
Cohesion: 0.17
Nodes (24): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+16 more)

### Community 105 - "test_profile_read_resume.py"
Cohesion: 0.21
Nodes (24): make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), read_resume(), ResumeUnsupportedRefusal, Run, parametrize, read_resume: untrusted résumé bytes -> visible text in reading order, or a… (+16 more)

### Community 106 - "test_feedback_evals.py"
Cohesion: 0.05
Nodes (74): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, criterion_spread(), feedback_dataset_items(), feedback_hints_for(), feedback_trace_output(), FeedbackCaseResult, level_gap_check() (+66 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.10
Nodes (27): Call, _int(), _json_event(), LogEvent, parse_log(), NamedTuple, Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).… (+19 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "Implementation: U3b2 — Retrieval on LangChain"
Cohesion: 0.05
Nodes (36): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+28 more)

### Community 111 - "test_profile_extract.py"
Cohesion: 0.09
Nodes (36): The job-description summary replaces the original on every later call, so it…, validate_summary(), extract_profile(), ExtractionFailedError, ChatModel, Exception, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the…, Raises ExtractionFailedError, or EmptyProfileError when a valid reply holds no… (+28 more)

### Community 112 - "Feature: Langfuse Tracing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: Langfuse Tracing, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 113 - "Langfuse"
Cohesion: 0.17
Nodes (12): 1. Langfuse API via CLI, 2. Langfuse Documentation, 2a. Documentation Index (llms.txt), 2b. Fetch Individual Pages as Markdown, 2c. Search Documentation, Core Principles, Credentials, Detailed CLI Reference (+4 more)

### Community 114 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.13
Nodes (14): 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U2 — One tenacity retry policy for the AI call layer, Links (+6 more)

### Community 115 - "merge_note_rankings"
Cohesion: 0.07
Nodes (40): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview (+32 more)

### Community 116 - "ProfileService"
Cohesion: 0.06
Nodes (35): _out(), ProfileController, The signed-in user's résumé profile: request -> ProfileService, stored row ->…, CandidateProfileRow, A user's résumé profile: at most one per user (the unique user_id is the…, ProfileRepository, datetime, Session (+27 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_stream_turn.py"
Cohesion: 0.14
Nodes (36): Settled, What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, FakeStream, NamedTuple, A scripted streamed reply: these chunks (each after `delay` seconds), then…, anyio, test_a_reset_retry_in_a_stream_reuses_the_same_notes() (+28 more)

### Community 120 - "run_generation"
Cohesion: 0.06
Nodes (63): final_line(), The console's last line: which Langfuse runs to open, or why nothing was…, What produced a run, as the strings Langfuse stores: the run explains itself…, Unique per command, repeat and arm (Langfuse merges runs that share a name on…, Local time, as the Langfuse list shows the run's start: the name and the…, run_metadata(), run_name(), run_stamp() (+55 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.14
Nodes (27): embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small…, 15 cases with the kinds the label rules require: most expect API design first;… (+19 more)

### Community 124 - "Project"
Cohesion: 0.15
Nodes (26): What a ranker judges the questions against: the interview's setup, the full job…, sheet_context(), candidate_profile_block(), profile_items(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items: skills and technologies first (closest to note… (+18 more)

### Community 125 - "app_logs"
Cohesion: 0.05
Nodes (40): ConflictError, ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Error Handling, Known Issues (+32 more)

### Community 126 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links (+7 more)

### Community 127 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "Learnings: U5n — Make the notes help"
Cohesion: 0.15
Nodes (12): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04) (+4 more)

### Community 131 - "QuestionCategory"
Cohesion: 0.05
Nodes (81): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, _check_question(), HeaderSplit, InterviewerReply (+73 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.10
Nodes (38): _clean(), _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship() (+30 more)

### Community 134 - "Implementation Steps"
Cohesion: 0.15
Nodes (14): current_request_id(), Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U1 structlog (structured JSON logs), Implementation Steps, Overview (+6 more)

### Community 135 - "Blind ranking"
Cohesion: 0.06
Nodes (33): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid, Setup notes-qa-junior (+25 more)

### Community 136 - "Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)"
Cohesion: 0.33
Nodes (5): 1. Why it exists, 2. What it is, 3. When to use it, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.08
Nodes (22): Approaches Considered, Blockers & Resolutions, Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+14 more)

### Community 142 - "test_guards.py"
Cohesion: 0.10
Nodes (27): health_check(), CurrentUserDep, raise_conflict(), raise_crash(), raise_db_down(), raise_expired(), raise_integrity(), admin_role() (+19 more)

### Community 143 - "test_prompt_check.py"
Cohesion: 0.16
Nodes (21): PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., 5. What can go wrong, shutil, append_to(), folder(), fixture (+13 more)

### Community 144 - "InterviewQuestion"
Cohesion: 0.06
Nodes (32): InterviewQuestion, A question as it was shown: written by the LLM, or (older sessions) stored up…, _history_filter(), InterviewsRepository, Any, datetime, Session, UUID (+24 more)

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
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: Settings refactor (grouped, owned by their users), Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 151 - "RetrievalCase"
Cohesion: 0.09
Nodes (25): ExtraSetup, _label_problems(), _posting_case(), posting_cases(), BaseModel, A base setup run with its synthetic profile: with its job description (the both…, The raw case of every posting, and the summary case of each posting that has a…, Every expected and distractor note exists and is eligible for the case's role… (+17 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: U8a — LiveKit spike"
Cohesion: 0.11
Nodes (17): Baseline Failures, Changes Made, Check results, Completed Steps, Debug Log, Findings, Implementation: U8a — LiveKit spike, Links (+9 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.12
Nodes (29): embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job…, retrieval_lines() (+21 more)

### Community 156 - "Role"
Cohesion: 0.19
Nodes (20): Role, _appears(), ground_profile(), keep(), _normalized(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, The profile with every short item the source text does not contain dropped, and… (+12 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.13
Nodes (14): 9. Review gate (user), Baseline Failures, Changes Made, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links, Open Questions (+6 more)

### Community 159 - "decision"
Cohesion: 0.21
Nodes (22): 5. What can go wrong, Deviations from Plan, decision(), labelled_cases(), The trace id the fake gives a case in the given repeat's run (write and stream…, run_decide(), scores_on(), test_a_failed_decision_shows_the_verdict_the_decision_and_the_expected_one() (+14 more)

### Community 160 - "InterviewSession"
Cohesion: 0.10
Nodes (30): InterviewSession, _history_order(), The requested column (its stored value, not the label), then `id desc` so ties…, test_database_rejects_two_in_progress_sessions_for_one_user(), session_for(), answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the… (+22 more)

### Community 161 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 162 - "Embedder"
Cohesion: 0.09
Nodes (20): Embedder, Protocol, `top_k_by_input` is how many notes each input case gets (0 = none; default the…, 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding (+12 more)

### Community 163 - "Tracer"
Cohesion: 0.04
Nodes (61): AbstractContextManager, Any, TraceLabels, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Create the dataset if needed and upsert its items (each carries its own `id`,…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, The Langfuse SDK client, for tooling in `ai` that manages prompts (the sync… (+53 more)

### Community 164 - "Completed Steps"
Cohesion: 0.16
Nodes (25): fill_summaries(), main(), ChatModel, Path, The postings with a summary added where there was none, and one message per…, save_postings(), load_gaps(), load_postings() (+17 more)

### Community 165 - "interviews_summary_evals.py"
Cohesion: 0.15
Nodes (23): Check, _dataset_items(), load_summary_cases(), _print_case(), _print_summary(), Any, BaseModel, model_validator (+15 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "setup_logging"
Cohesion: 0.08
Nodes (25): _formatter(), _json(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler (+17 more)

### Community 169 - "test_start_with_profile.py"
Cohesion: 0.22
Nodes (17): 5. What can go wrong, embedder(), first_question(), profile_of(), fixture, Starting an interview with the candidate's profile (resume-aware-interview Step…, A synthetic profile whose every free-text field carries `marker`, so a leak…, sent() (+9 more)

### Community 170 - "topic_order_verdicts"
Cohesion: 0.14
Nodes (23): _arm_pins(), PinnedPrompts, Versions an arm pins on the stream route's variants; None leaves a variant on…, The versions an arm pins; None sends what the registry routes., U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), 4. How it works, Changes Made (+15 more)

### Community 171 - "test_prompt_sync.py"
Cohesion: 0.20
Nodes (16): parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing(), test_check_exits_non_zero_on_edited_text_naming_route_and_version_and_writes_nothing(), test_check_reports_a_routed_version_that_was_never_pushed() (+8 more)

### Community 172 - ".routes"
Cohesion: 0.13
Nodes (16): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+8 more)

### Community 173 - "4. How it works"
Cohesion: 0.18
Nodes (12): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+4 more)

### Community 174 - ".load"
Cohesion: 0.15
Nodes (15): Path, Build every group from the environment and `env_file` (`None`: the environment…, fixture, `AiSettings` built from the env vars given, on top of a valid default provider;…, settings_with(), _settings(), _settings(), _import_ai_config() (+7 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 177 - "summarize_job_description"
Cohesion: 0.07
Nodes (44): ChatModel, NamedTuple, What one summary call gave: the usable summary (None when it can't replace the…, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), SummaryOutcome, clean_profile(), fit() (+36 more)

### Community 178 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 179 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): 13. Phase 2 real runs (yours), Baseline Failures, Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions (+6 more)

### Community 180 - "test_feedback_contract.py"
Cohesion: 0.17
Nodes (34): assess_evidence(), parse_score_reply(), The pre-check, before any LLM call: enough main questions have a real answer to…, The score call's closed JSON, checked against the interview it scored. Raises…, 6. Try it yourself, parametrize, question_json(), The feedback contract (interviews_feedback.py): the code pre-check, the score… (+26 more)

### Community 181 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 182 - "interviews_context.py"
Cohesion: 0.04
Nodes (76): ChatMessage, One turn of the conversation sent to the model. The model keeps no memory:…, BuiltContext, ContextReport, _log(), NamedTuple, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput (+68 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "test_chat_contract.py"
Cohesion: 0.16
Nodes (23): Build, _collect(), _fake(), Profile, AIMessageChunk, BaseException, BaseModel, Exception (+15 more)

### Community 185 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 186 - "FakeTranscriber"
Cohesion: 0.11
Nodes (14): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, attempt(), _parse(), Response, The first channel's best transcript (blank for silence) and the reported audio… (+6 more)

### Community 187 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.26
Nodes (12): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, result(), start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds() (+4 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "ReplyAttempts"
Cohesion: 0.14
Nodes (17): Iterate to get `(attempt, seconds_left)` for each reply attempt that may start.…, ReplyAttempts, An extra set of runs (not used for the verdict), Failures, Scores, Still to do, U2 (tenacity) vs. the U0 baseline, clock_of() (+9 more)

### Community 190 - "test_tracing_lifespan.py"
Cohesion: 0.20
Nodes (7): fastapi_testclient, The app lifespan runs the prompt check before anything else (prompt-registry…, The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 191 - "LogCapture"
Cohesion: 0.12
Nodes (8): StringIO, AppLogs, LogCapture, LoggedLine, Path, What the real logging pipeline wrote during a test: the file's JSON lines and…, One JSON line of the log file, read the way older tests read a log record:…, _shown()

### Community 193 - "test_reply_contract.py"
Cohesion: 0.31
Nodes (17): parse(), parametrize, reply(), test_a_bad_note_is_dropped_but_the_question_is_kept(), test_a_field_other_than_question_category_and_note_is_still_rejected(), test_a_question_already_asked_is_rejected_ignoring_case_and_spacing(), test_a_single_code_fence_is_accepted(), test_a_valid_note_is_kept_trimmed() (+9 more)

### Community 203 - "build_context_manager"
Cohesion: 0.09
Nodes (39): The labelled text the write call is asked for (the parser reads it back…, ChatModel, At most two attempts. Only a reply that came back but broke the contract is…, write(), build_context_manager(), The labels of one write call. A write whose prompt carries the candidate…, `prompts` maps a strategy name to a prompt version (the eval runner's --prompt,…, write_trace_labels() (+31 more)

### Community 207 - "LlmSettings"
Cohesion: 0.11
Nodes (13): EmbeddingsSettings, GoogleSettings, LlmSettings, model_validator, Self, Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones…, Reference-note retrieval, through Gemini's native endpoint. The key is… (+5 more)

### Community 210 - "parse_profile_reply"
Cohesion: 0.29
Nodes (16): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, parametrize, parse_profile_reply: the model's JSON -> a capped, cleaned CandidateProfile, or…, reply(), test_a_fenced_reply_is_read(), test_a_reply_outside_the_schema_is_invalid(), test_a_reply_that_is_not_one_json_object_is_invalid() (+8 more)

### Community 212 - "test_decide.py"
Cohesion: 0.29
Nodes (17): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build() (+9 more)

### Community 220 - "test_turn_unavailable.py"
Cohesion: 0.23
Nodes (12): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+4 more)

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

### Community 234 - "test_profile_redaction.py"
Cohesion: 0.29
Nodes (15): assert_redacted(), assert_traced_in_full(), generations(), inputs(), anyio, resume-aware-interview Step 5: a write whose prompt carries the profile is…, A chat model replying `reply`, with the tracer riding on it as the factory…, run_stream_write() (+7 more)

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

### Community 244 - "test_stream_answer.py"
Cohesion: 0.21
Nodes (16): 5. What can go wrong, 6. Try it yourself, Tests Pending, closed_soon(), Whether a vendor stream closed within `ticks` event-loop turns after the caller…, AnswerController.stream_answer driven directly, for what a test client can't…, saved_answers(), summaries() (+8 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.09
Nodes (23): Baseline Failures, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module), Completed Steps, Current Step, Debug Log, Deviations from Plan, Final results (2026-11-29), Implementation: Settings refactor (grouped, owned by their users) (+15 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 249 - "interviews/conftest.py"
Cohesion: 0.04
Nodes (97): get_chat_model(), get_prompt_store(), get_room_token_issuer(), get_tracer(), ChatModel, Request, Request dependencies for the AI services every feature shares, built once at…, The provider chain, built once at startup (app lifespan). Tests override this… (+89 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 252 - "note_parsing.py"
Cohesion: 0.12
Nodes (21): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), header() (+13 more)

### Community 253 - "U0 baselines"
Cohesion: 0.18
Nodes (10): Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines, U5a baselines (new retrieval case set; notes vs no notes) (+2 more)

### Community 255 - "test_layers.py"
Cohesion: 0.22
Nodes (16): ast, 5. What can go wrong, _one(), The layer rules of app/modules (CLAUDE.md, "Architecture"): route -> controller…, test_a_feature_importing_another_features_repository_is_reported(), test_a_feature_importing_another_features_tooling_is_reported(), test_a_layer_file_left_at_a_module_root_is_reported(), test_a_service_may_use_the_core_chat_model_alias() (+8 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "Changes Made"
Cohesion: 0.17
Nodes (16): 4. How it works, Changes Made, Skills Consulted During Implementation, check_ai(), check_core(), _imports_of(), _may_import_llm_libraries(), <path>: <label> imports <module>" for each import under `package` of a module… (+8 more)

### Community 258 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 259 - "JobRole"
Cohesion: 0.06
Nodes (88): Data, HistorySortColumn, InterviewType, JobRole, Level, MessageKind, MessageRole, StrEnum (+80 more)

### Community 260 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 261 - "ContextManager"
Cohesion: 0.11
Nodes (31): ContextManager, Task, FeedbackScore, The score call: every thread whole, nothing droppable. Over its own limit it…, Blockers & Resolutions, Implementation Plan: Follow-up Questions (decide / write split), Overview, Project Rules Applied (+23 more)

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

### Community 269 - "KnowledgeRepository"
Cohesion: 0.06
Nodes (57): alembic_config, log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, KnowledgeChunk, KnowledgeChunkScope, One (role, level) a chunk applies to. Rows instead of array columns, so the…, _eligible(), EligibleChunk (+49 more)

### Community 270 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

### Community 271 - "Implementation: U4 Prompt Registry"
Cohesion: 0.13
Nodes (14): 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U4 Prompt Registry, Known Issues, Links (+6 more)

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 273 - "test_ai_config.py"
Cohesion: 0.23
Nodes (32): _google(), _load(), MonkeyPatch, parametrize, test_a_blank_deepgram_key_counts_as_unset(), test_a_blank_thinking_budget_is_unset_and_left_out_of_the_chat_params(), test_a_listed_provider_needs_its_key_and_model(), test_a_thinking_budget_reaches_the_chat_params() (+24 more)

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
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+5 more)

### Community 296 - "_RoutedChatModel"
Cohesion: 0.20
Nodes (9): Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat(), run_stream_case(), test_a_streamed_provider_error_fails_the_case_without_crashing() (+1 more)

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.10
Nodes (16): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: U4 Prompt Registry, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+8 more)

### Community 298 - "main"
Cohesion: 0.16
Nodes (18): html_target(), main(), Path, Session, UUID, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order., read_log_lines() (+10 more)

### Community 299 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.07
Nodes (25): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+17 more)

### Community 300 - "interviewer_v6.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 301 - "interviewer_v6_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 302 - "interviewer_v7.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 303 - "run_task"
Cohesion: 0.20
Nodes (16): console_number(), run_task(), test_a_failed_check_is_scored_false_with_its_detail(), test_a_good_streamed_reply_passes_every_check(), test_a_provider_error_scores_the_case_failed_and_errored_with_the_class(), down(), test_a_write_result_shows_the_reply_and_the_notes_but_no_expected_action(), test_a_write_run_per_repeat_carries_what_produced_it() (+8 more)

### Community 304 - "check_layers"
Cohesion: 0.05
Nodes (35): log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+27 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.15
Nodes (26): anyio_backend(), _Broken, code_of(), fixture, parametrize, The speech gateway: the generic half of every speech call (checks, vendor…, A vendor adapter with a bug: it raises something that isn't an LLMError., stt_lines() (+18 more)

### Community 309 - "FakeSynthesizer"
Cohesion: 0.09
Nodes (16): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: Interview Room (backend), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+8 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only), Learn: a provider fallback chain (U3c, built; real-model runs pending) (+2 more)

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

### Community 317 - "test_retry_budget.py"
Cohesion: 0.11
Nodes (19): as_chain(), BaseChatModel, A bare chat model (tests, a single provider) is a chain of one., decide(), ChatModel, UUID, At most two attempts within the decide cap; any failure means "next_question"…, anyio_backend() (+11 more)

### Community 318 - "test_eval_runs.py"
Cohesion: 0.06
Nodes (48): _evaluation(), git_commit(), notes_fingerprint(), Any, CompletedProcess, Score, What every eval task moved onto Langfuse experiments shares (langfuse-…, Run every case once, in order, as one Langfuse experiment run; whatever the run… (+40 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "realtime_livekit.py"
Cohesion: 0.22
Nodes (11): build_room_token_issuer(), Room tokens for live voice; None unless the LiveKit URL, key and secret are all…, LiveKitTokenIssuer, LiveKit room tokens, signed locally (no network call). The grant is the least a…, livekit_protocol_agent_dispatch, livekit_protocol_room, parametrize, test_a_blank_setting_counts_as_missing() (+3 more)

### Community 322 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional (+6 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+6 more)

### Community 325 - "u8a_summary.py"
Cohesion: 0.36
Nodes (7): main(), _p50(), _p90(), Path, Per-stage p50/p90 of one or more run files, measured turns only (saved and not…, summarize(), statistics

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "Learn: Knowledge-base RAG for the question writer (Slice 8a)"
Cohesion: 0.10
Nodes (20): Why a section can't serve as a rubric. Judging an answer needs one Strong and…, _rubric_problems(), 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+12 more)

### Community 330 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.20
Nodes (9): Affected Files & Patterns, Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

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

### Community 335 - "InterviewMessage"
Cohesion: 0.09
Nodes (24): InterviewMessage, A candidate answer or the interviewer's reaction to one question. The questions…, message_count(), fixture, parametrize, An owner with a started 3-question interview: (owner, session_id, first…, started(), test_any_question_but_the_current_one_is_the_same_409() (+16 more)

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - "test_transcript.py"
Cohesion: 0.27
Nodes (11): fixture, shape(), started(), test_a_legacy_answer_without_a_reaction_has_no_item(), test_abandoned_session_stops_where_it_was_left(), test_answered_turns_come_back_in_conversation_order(), test_completed_session_shows_every_question(), test_fresh_session_shows_only_the_first_question() (+3 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "follow_up"
Cohesion: 0.08
Nodes (27): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open (+19 more)

### Community 341 - "LLMError"
Cohesion: 0.02
Nodes (124): EmbeddingResult, BaseModel, GoogleEmbedder, Any, BaseTransport, Response, invoke(), LLMError (+116 more)

### Community 344 - "SafeFetcher"
Cohesion: 0.05
Nodes (35): _decode(), FetchError, is_public_address(), BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach…, Scheme, credentials, port and every resolved address. Returns the address to… (+27 more)

### Community 347 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c), test_two_columns_are_read_left_then_right_with_sentences_unmixed()

### Community 348 - "Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?), Links, Open Questions (+6 more)

### Community 354 - "test_interview_report_formats.py"
Cohesion: 0.24
Nodes (14): structlog, _call(), _context_build(), emit_golden_interview(), golden_session(), _http(), _question(), The interview report must not move when the log format changes (U1 structlog,… (+6 more)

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

### Community 365 - "Implementation Plan: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+4 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 368 - "Implementation Plan: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.06
Nodes (32): 1. Where 8a stands, 2. Open work on 8a (yours, in this order), 3. Commands, 4. Environment gotchas, 5. Test baseline to compare against, 7. Reference material, Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL), 9. Go deeper / Still open (+24 more)

### Community 369 - "AI Engineering Upgrade Path (Cuewise)"
Cohesion: 0.22
Nodes (8): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, U5c: Eval-gated changes (moved out of U5 on 2026-12-06), U6: Langfuse evaluators (moved after the MVP on 2026-12-06)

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

### Community 379 - "LLMTimeoutError"
Cohesion: 0.07
Nodes (50): LLMBadResponseError, LLMTimeoutError, A 200 whose body is unusable (not JSON, no choices, blank text). Not transient,…, _from_status(), _google_error(), _mapped(), BaseException, Map what the LangChain/Gemini call layer raises to our LLMError types (spec… (+42 more)

### Community 380 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 381 - "Implementation: Langfuse Tracing"
Cohesion: 0.17
Nodes (11): Baseline Failures, Commit message suggestion, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 382 - "Feature: U8b1 — Live token route"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+5 more)

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links, Open Questions (+5 more)

### Community 385 - "2. Langfuse Documentation"
Cohesion: 0.40
Nodes (5): 2. Langfuse Documentation, 2a. Documentation Index (llms.txt), 2b. Fetch Individual Pages as Markdown, 2c. Search Documentation, Documentation Workflow

### Community 386 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+6 more)

### Community 387 - "U8a spike: LiveKit voice latency"
Cohesion: 0.40
Nodes (4): Runs, Setup (once), Summary, U8a spike: LiveKit voice latency

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "build_usage_report"
Cohesion: 0.35
Nodes (11): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums(), test_no_percentiles_without_llm_turns() (+3 more)

### Community 390 - "Learn: The `app/ai/` package (AI code organised by capability)"
Cohesion: 0.17
Nodes (12): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+4 more)

### Community 391 - "experiments"
Cohesion: 0.50
Nodes (4): case(), experiments(), fixture, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…

### Community 392 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 395 - "ChatTrace"
Cohesion: 0.13
Nodes (13): chat_messages(), ChatTrace, Any, BaseMessage, TraceLabels, One traced call: started by the first model run it sees, finished by the call…, A stream closed before it finished (client left, or the turn's deadline ran…, LangChain messages in our own shape, so the trace reads as role + text. (+5 more)

### Community 396 - "check_sdks"
Cohesion: 0.20
Nodes (12): Layer test and the note parser (step 7), Review, check_sdks(), _imports(), _is_llm_library(), parametrize, Every import of LangChain or a vendor SDK in an `app/` file outside `app/ai/`…, (absolute module, imported names) per import statement; relative imports… (+4 more)

### Community 397 - "test_knowledge_ingest_cli.py"
Cohesion: 0.16
Nodes (20): main(), _parser(), ArgumentParser, Session, Slices in detail, U0: Baselines, U1: structlog, U4: Prompt templates + Langfuse Prompt Management (+12 more)

### Community 398 - "prompt_template"
Cohesion: 0.19
Nodes (17): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, ChatPromptTemplate, 7. What surprised me, Eval log, Deviations from Plan, parametrize, The shared prompt loader (prompt-registry AC9, EC13) and the text -> LangChain… (+9 more)

### Community 399 - "Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 400 - "interviews_model.py"
Cohesion: 0.04
Nodes (31): Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin (+23 more)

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

### Community 406 - "Implementation Plan: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.14
Nodes (13): QuestionSource, Who wrote a stored question: the LLM, or (older sessions, whose questions were…, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Implementation Steps, Learning Log (`learnings.md`) (+5 more)

### Community 407 - "Feature: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Feature: Layered Modules (route -> controller -> service -> repository), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 410 - "Implementation Plan: Langfuse Tracing"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 411 - "Implementation: U5d — Focus the questions"
Cohesion: 0.10
Nodes (19): 4 (done) → waiting for the maintainer, Baseline Failures, Check results, Current Step, Debug Log, Implementation: U5d — Focus the questions, Known Issues, Links (+11 more)

### Community 412 - "Implementation Plan: UUID primary keys"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: UUID primary keys, Overview, Project Rules Applied, Ready to Implement, Requirements (no spec; derived) -> Implementation (+2 more)

### Community 413 - "test_context_controller.py"
Cohesion: 0.36
Nodes (10): candidate_messages(), noted(), run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer(), test_notes_never_appear_in_responses_or_logs() (+2 more)

### Community 414 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.20
Nodes (9): Architecture & Design, Goals (standing in for the spec), Implementation Plan: Split interviews_dependencies.py by responsibility, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 415 - "TurnRecord"
Cohesion: 0.13
Nodes (11): Agent, ChatContext, ConversationItemAddedEvent, ModelSettings, Protocol, What the agent's LLM step asks for: the reply text of one turn, filling the…, SpikeAgent, TurnSource (+3 more)

### Community 416 - "Implementation Plan: U3a LangChain foundation + first chains"
Cohesion: 0.20
Nodes (9): Approaches Considered, Blockers & Resolutions, Implementation Plan: U3a LangChain foundation + first chains, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 417 - "Feature: U3b1 Interview calls on LangChain"
Cohesion: 0.20
Nodes (9): Blockers, Constraints, Edge Cases, Feature: U3b1 Interview calls on LangChain, Goal, Non-Functional, Out of Scope, Requirements (+1 more)

### Community 418 - "Implementation Plan: U8a — LiveKit spike"
Cohesion: 0.20
Nodes (9): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: U8a — LiveKit spike, Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation (+1 more)

### Community 419 - "test_llm_fixture.py"
Cohesion: 0.33
Nodes (9): _ask(), parametrize, The `llm` fixture (U3b1): the chat model the app gets serves every task,…, _streamed(), test_a_scripted_error_reaches_the_chat_model_caller_unchanged(), test_one_write_script_serves_blocking_and_streamed_calls_in_order(), test_the_chat_model_routes_by_system_prompt(), test_the_summary_goes_to_its_own_chat_fake() (+1 more)

### Community 420 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

### Community 421 - "Learn: A prompt registry with Langfuse Prompt Management (U4)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: A prompt registry with Langfuse Prompt Management (U4), test_an_edited_routed_file_is_refused_naming_it()

### Community 422 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 424 - ".__call__"
Cohesion: 0.40
Nodes (3): Receive, Scope, Send

### Community 426 - "_Usage"
Cohesion: 0.67
Nodes (3): The four usage fields of FeedbackCaseResult, so `**_usage(...)` is checked…, _Usage, TypedDict

### Community 427 - "env"
Cohesion: 0.67
Nodes (3): env(), fixture, A clean AI environment, so a developer's real keys (shell or .env) never leak…

## Knowledge Gaps
- **1618 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1613 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3553 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **69 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `test_generation_arms.py`, `AnswerService`, `experiments`, `build_chat_model`, `test_summary_evals.py`, `test_settings_base.py`, `ChatTrace`, `main.py`, `test_feedback_endpoint.py`, `interviews_feedback_evals.py`, `interviews_evals.py`, `Implementation Plan: U3a LangChain foundation + first chains`, `decision`, `Embedder`, `test_chat.py`, `interviews_retrieval_service.py`, `interviews_summary_evals.py`, `interviews_rag_evals.py`, `FakeChatModel`, `test_prompt_sync.py`, `llm`, `summarize_job_description`, `test_generation_eval.py`, `interviews_context.py`, `test_ranking_verdict.py`, `test_tracing_routes.py`, `test_eval_runs.py`, `prompts_sync.py`, `test_tracing_lifespan.py`, `Feature: Langfuse experiments for the interviews evals`, `FakeClient`, `build_context_manager`, `FakeLangfuse`, `test_decide.py`, `LLMError`, `test_evals.py`, `test_prompt_store.py`, `profile_evals.py`, `interviews_answer_service.py`, `test_tracing.py`, `LLMResult`, `test_profile_redaction.py`, `test_feedback_evals.py`, `test_profile_extract.py`, `traces`, `run_generation`, `interviews/conftest.py`, `test_retrieval_eval.py`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Why does `User` connect `User` to `JobRole`, `AnswerService`, `KnowledgeRepository`, `interviews_model.py`, `PageParams`, `decode_token`, `Implementation Plan: UUID primary keys`, `interviews_feedback_evals.py`, `InterviewSession`, `Tracer`, `test_create_interview.py`, `auth_model.py`, `interviews_live_service.py`, `interviews_voice_service.py`, `interviews_job_url_service.py`, `interviews_answer_controller.py`, `interviews_answer_service.py`, `get_current_user`, `LLMResult`, `ProfileService`, `interviews/conftest.py`, `app_logs`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Why does `AnswerService` connect `AnswerService` to `JobRole`, `QuestionCategory`, `ContextManager`, `User`, `Implementation Steps`, `InterviewQuestion`, `InterviewerInputs`, `Implementation Plan: U8a — LiveKit spike`, `Tracer`, `llm`, `check_layers`, `interviews_live_service.py`, `Interviewer`, `InterviewMessage`, `interviews_answer_controller.py`, `.record_turn`, `interviews_answer_service.py`, `ProfileService`, `test_stream_answer.py`, `test_stream_turn.py`, `interviews/conftest.py`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 56 INFERRED edges - model-reasoned connections that need verification._
- **Are the 30 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Are the 64 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 64 INFERRED edges - model-reasoned connections that need verification._
- **Are the 100 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 100 INFERRED edges - model-reasoned connections that need verification._
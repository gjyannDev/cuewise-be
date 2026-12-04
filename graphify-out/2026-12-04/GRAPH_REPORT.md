# Graph Report - cuewise-be  (2026-12-04)

## Corpus Check
- 612 files · ~601,676 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 4, .example 1, .ini 1)

## Summary
- 8475 nodes · 23950 edges · 383 communities (320 shown, 63 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 4770 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `959b1e48`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- test_generation_arms.py
- test_interview_report.py
- profile_service.py
- interviews_route.py
- interviews_answer_service.py
- test_job_url_utils.py
- build_chat_model
- test_summary_evals.py
- test_settings_base.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- test_answer_llm.py
- test_deepgram.py
- ai_config.py
- bind_log_context
- test_safe_fetch.py
- test_generation_eval.py
- Implementation: Prompt Registry
- cuewise-be
- User
- profile_resume_files.py
- test_feedback_endpoint.py
- PageParams
- interviews_feedback_turn.py
- fake_reply
- test_context.py
- Feature: Context Management for the Interview LLM Calls
- FakeChatModel
- LLMBadResponseError
- run_generation
- test_profile_eval_metrics.py
- test_rag_evals.py
- interviews_knowledge_utils.py
- test_chat_stream.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_chat_contract.py
- test_list_users.py
- LLMError
- test_transcribe.py
- test_config.py
- test_profile_read_resume.py
- RetrievalCase
- fakes_clients.py
- test_context_strategies.py
- AppError
- test_create_interview.py
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- interviews_rag_evals.py
- AuthService
- test_tracing_routes.py
- test_feedback_contract.py
- Rules
- prompts_sync.py
- Learn: A prompt registry with Langfuse Prompt Management (U4)
- FakeEmbedder
- interviews_feedback.py
- test_profile_routes.py
- test_retrieval_case_set.py
- time
- ErrorResponse
- test_stream_turn.py
- test_tracing.py
- exception_handlers.py
- interviews_feedback_service.py
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- score_profile
- scrub_contacts
- Langfuse
- prompts_registry.py
- test_knowledge_ingest.py
- FakeLangfuse
- prompt_registry
- EvalCase
- test_job_description_summary.py
- How to evaluate an AI feature: from the command to the fix
- failed
- test_answer_stream.py
- FakeProvider
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- interviews_evals.py
- test_turn_unavailable.py
- Langfuse Observability
- Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted
- 5. What can go wrong
- test_follow_ups.py
- test_request_context.py
- json
- interviews_job_url_utils.py
- Implementation: U4 Prompt Registry
- Implementation: Context Management for the Interview LLM Calls
- interviews_posting_summaries.py
- test_feedback_turn.py
- interviews_utils.py
- test_feedback_evals.py
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- interviews_retrieve.py
- Interviewer
- Feature: Langfuse Tracing
- Langfuse
- Implementation Plan: Résumé-aware interview (Slice 8d)
- merge_note_rankings
- Implementation Plan: LLM as the Interviewer (it asks the questions)
- The fundamentals
- Langfuse Implementation Notes
- test_answer_with_profile.py
- prompt_template
- get_logger
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- KnowledgeRepository
- CandidateProfile
- interviews/conftest.py
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- .load
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Implementation: U5n — Make the notes help
- Feature: Follow-up Questions (decide / write split)
- Judge Calibration
- profile_resume_utils.py
- build_usage_report
- Blind ranking
- Langfuse CI/CD
- Prompt Engineering
- test_transcript.py
- Langfuse Implementation Notes
- interviews_constants.py
- logging.py
- check_prompts
- Feature: Langfuse experiments for the interviews evals
- Langfuse v4 project migration
- Judge Calibration
- Slices in detail
- Langfuse CI/CD
- Prompt Engineering
- Feature: Settings refactor (grouped, owned by their users)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: Agentic Workflow v2
- Implementation: Job URL (Slice 8b)
- test_start_reference_notes.py
- Role
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- decision
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- FeedbackStatus
- test_reaction_pick.py
- Tracer
- interviews_retrieval_service.py
- test_prompt_sync.py
- Implementation: LLM as the Interviewer (it asks the questions)
- Completed Steps
- test_start_with_profile.py
- test_chat_stream_live.py
- Implementation: U2 — One tenacity retry policy for the AI call layer
- Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)
- Learn: structured logging with structlog (U1)
- Implementation: U1 structlog (structured JSON logs)
- test_decide.py
- Implementation: Three New Interview Roles (designer, qa, devops)
- summarize_job_description
- Implementation: Follow-up Questions (decide / write split)
- Implementation: Langfuse experiments for the interviews evals
- Learnings: U5n — Make the notes help
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- interviews_context.py
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- test_profile_redaction.py
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Cuewise BE — Project Instructions
- test_turn_budget.py
- Platform and DevOps practice
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- _parse
- Learn: LangChain as the call layer, one task at a time (U3a)
- users_utils.py
- QuestionCategory
- ContextManager
- Implementation: Résumé-aware interview (Slice 8d)
- Implementation Steps
- test_write.py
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
- main.py
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- Implementation: Settings refactor (grouped, owned by their users)
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Feature: U1 structlog (structured JSON logs)
- stream_write
- Feature: U5n — Make the notes help
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- note_parsing.py
- Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)
- test_layers.py
- Feature: Job URL (Slice 8b)
- ._provider_call
- test_log_context.py
- JobRole
- Learn: The `app/ai/` package (AI code organised by capability)
- Learn: Langfuse experiments for the interviews evals
- feedback_score_v1.md
- Learn: Adding interview roles (designer, qa, devops)
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- Implementation Steps
- Learn: Splitting the interviews dependency wiring
- load_cases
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
- test_get_interview.py
- ResumeRefusal
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- Implementation Plan: UUID primary keys
- interviewer_v7_json.md
- errors.py
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- Embedder
- Implementation Plan: Context Management for the Interview LLM Calls
- interviews_feedback_controller.py
- profile_evals.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- RateLimiter
- hints_of
- Feature: LLM as the Interviewer (it asks the questions)
- Transcriber
- test_retry_budget.py
- Setup complete-behavioral-junior+resume
- RecordingClient
- Setup long-job-description-frontend-junior
- Implementation: Split interviews_dependencies.py by responsibility
- Implementation Plan: Follow-up Questions (decide / write split)
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- InterviewMessage
- Implementation Plan: Job URL (Slice 8b)
- InterviewFeedback
- Setup neither-devops-mid
- Setup notes-designer-mid
- Implementation: Layered Modules (route -> controller -> service -> repository)
- GoogleEmbedder
- SafeFetcher
- Web
- interviews_start_dependencies.py
- pytest
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- Setup strong-backend-mid
- llm
- test_keyterms.py
- test_knowledge_ingest_cli.py
- Feature: U3b1 Interview calls on LangChain
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Reply
- _reset_request_id
- interviewer_v10.md
- interviewer_v9.md
- RetryPolicy
- LLMRateLimitError
- profile_schema.py
- .__init__

## God Nodes (most connected - your core abstractions)
1. `Tracer` - 186 edges
2. `FakeChatModel` - 183 edges
3. `FakeProvider` - 148 edges
4. `LLMError` - 142 edges
5. `JobRole` - 138 edges
6. `User` - 131 edges
7. `LLMResult` - 125 edges
8. `Level` - 117 edges
9. `LLMServerError` - 105 edges
10. `InterviewQuestion` - 98 edges

## Surprising Connections (you probably didn't know these)
- `Edge Cases` --references--> `get_chat_model()`  [INFERRED]
  docs/features/ai-module-restructure/spec.md → app/ai/ai_dependencies.py
- `6. Try it yourself` --references--> `get_tracer()`  [INFERRED]
  docs/features/split-interviews-dependencies/learnings.md → app/ai/ai_dependencies.py
- `6. Try it yourself` --references--> `EmbeddingSizeError`  [INFERRED]
  docs/features/u3b2-retrieval/learnings.md → app/ai/embeddings/embeddings_contract.py
- `Affected Files & Patterns` --references--> `build_embedder()`  [INFERRED]
  docs/features/ai-module-restructure/plan.md → app/ai/embeddings/embeddings_factory.py
- `Assumptions to verify (external system behaviour)` --references--> `run_name()`  [INFERRED]
  docs/features/langfuse-experiments/spec.md → app/ai/evals/evals_runs.py

## Import Cycles
- None detected.

## Communities (383 total, 63 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.09
Nodes (41): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, _Flaky, _gemini(), Any, BaseChatModel (+33 more)

### Community 1 - "LLMServerError"
Cohesion: 0.13
Nodes (46): anyio_lowlevel, LLMServerError, 5xx or a dropped connection: the provider's side failed., raise_for_status(), Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is…, 5. What can go wrong, anyio_backend(), Clock (+38 more)

### Community 2 - "test_generation_arms.py"
Cohesion: 0.10
Nodes (42): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, 5. What can go wrong, ProviderChatModel, `route` is one provider, or a function from the call's system prompt to the…, AlignedEmbedder, backend_notes(), notes_of() (+34 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.10
Nodes (66): log_retrieval(), Which reference notes an interview got at start: mode, count, scores, how many…, What needs attention comes first (watch, checks), then the sections, then the…, render_html(), analysis(), answer(), emit_answer_turn(), emit_call() (+58 more)

### Community 4 - "profile_service.py"
Cohesion: 0.06
Nodes (44): ProfileExtractionFailedError, ProfileNotFoundError, Over the byte, page or unzipped-size limit of a résumé upload., Not a PDF or a Word document by its content (the file name is never trusted)., Encrypted, corrupt, scanned, too little text, or no usable profile in it., The model gave no valid profile after the retry, timed out, or the provider…, ResumeTooLargeError, ResumeUnreadableError (+36 more)

### Community 5 - "interviews_route.py"
Cohesion: 0.07
Nodes (68): alias, AnswerControllerDep, ForbiddenError, Permission, permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role (+60 more)

### Community 6 - "interviews_answer_service.py"
Cohesion: 0.04
Nodes (91): InterviewerUnavailableError, QuestionNotCurrentError, Every LLM provider failed (or the reply was unusable) before a question could…, log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, PhaseChanged, What a streamed answer turn is doing, sent as `status` events so the candidate…, The SSE event names of a streamed turn: the contract with the client. `done`… (+83 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (41): extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, How many different job-ad terms the text contains; repeats count once., At most `limit` characters, cut at the last whitespace so no word is split;… (+33 more)

### Community 8 - "build_chat_model"
Cohesion: 0.09
Nodes (32): ProviderConfig, BaseModel, One listed provider, resolved from its vendor settings., build_chat_model(), _google_chat_model(), BaseChatModel, The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in…, 4. How it works (+24 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (47): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+39 more)

### Community 10 - "test_settings_base.py"
Cohesion: 0.08
Nodes (49): check_env_file(), env_names(), load_subgroups(), Any, BaseModel, Path, Self, Build the group from the environment and `env_file`; `None` reads the… (+41 more)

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
Cohesion: 0.08
Nodes (25): 2. What it is, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Learning Log (`learnings.md`), Overview, Project Rules Applied (+17 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.09
Nodes (43): Review, anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber() (+35 more)

### Community 16 - "ai_config.py"
Cohesion: 0.06
Nodes (37): EmbeddingsSettings, GoogleSettings, LangfuseSettings, PromptsSettings, Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, Where routed prompt text comes from: `repo` sends the app/prompts/ files with… (+29 more)

### Community 17 - "bind_log_context"
Cohesion: 0.13
Nodes (26): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, render_text(), 6. Try it yourself, Edge Cases, Implementation Steps (+18 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.12
Nodes (43): Refused before connecting, or the network side failed (DNS, timeout,…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize (+35 more)

### Community 19 - "test_generation_eval.py"
Cohesion: 0.12
Nodes (32): arm_of(), corpus(), fill(), generated(), lf(), posted(), fixture, parametrize (+24 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 26 - "User"
Cohesion: 0.04
Nodes (51): RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., get_db(), Session, User, Response, UUID, The interview voice adapter, HTTP side: request -> VoiceService, domain result… (+43 more)

### Community 27 - "profile_resume_files.py"
Cohesion: 0.10
Nodes (34): build_file(), The case as the file a candidate would upload. Hidden lines are white (PDF) or…, _content(), _escape(), _fill(), Image, make_pdf(), plain_zip() (+26 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.20
Nodes (30): interview(), post(), POST and GET /api/v1/interviews/{id}/feedback: the end-to-end seam for the…, Insert a stored interview: one main question per answer, optional follow-ups…, rows(), rows_of(), test_a_failed_score_step_is_an_error_in_the_trace(), test_a_fresh_generating_row_answers_409() (+22 more)

### Community 29 - "PageParams"
Cohesion: 0.06
Nodes (41): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, UsersController (+33 more)

### Community 30 - "interviews_feedback_turn.py"
Cohesion: 0.05
Nodes (68): ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., decide(), ChatModel, UUID, The decide step of an answer turn: the model suggests following up or moving…, At most two attempts within the decide cap; any failure means "next_question"… (+60 more)

### Community 31 - "fake_reply"
Cohesion: 0.10
Nodes (31): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, ExtractionFailedError, Exception, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the…, fake_reply(), An AIMessage shaped like Gemini's: usage in `usage_metadata` (None = the vendor…, extract() (+23 more)

### Community 32 - "test_context.py"
Cohesion: 0.13
Nodes (21): Inputs, manager(), NamedTuple, parametrize, Builds its messages by rendering a template, and hands the template, its…, System prompt, then every turn still kept, then the latest one; oldest turns go…, Stub, template_manager() (+13 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.08
Nodes (58): 5. What can go wrong, 5. What can go wrong, call(), chain(), anyio, BaseModel, parametrize, The provider chain (U3c step 1): `complete_chat`, `complete_structured` and… (+50 more)

### Community 35 - "LLMBadResponseError"
Cohesion: 0.10
Nodes (37): EmbeddingKind, EmbeddingSizeError, StrEnum, The embedding contract features code against, separate from the chat model. An…, A vector of another length than configured. Vectors of different sizes can't be…, Response, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, LLMBadResponseError (+29 more)

### Community 36 - "run_generation"
Cohesion: 0.06
Nodes (45): Run `task` once per item as one Langfuse experiment run (a dataset run the UI…, _arm_notes(), ArmInterview, competencies_of(), generation_run_scores(), _generation_scores(), _print_profile_summary(), ChatModel (+37 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.09
Nodes (47): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+39 more)

### Community 38 - "test_rag_evals.py"
Cohesion: 0.08
Nodes (44): build_sheet(), distractor_outranks(), filter_baseline(), Collection, Exception, _ranking(), _rating(), Every setup of the key must have one complete ranking; anything else, and any… (+36 more)

### Community 39 - "interviews_knowledge_utils.py"
Cohesion: 0.06
Nodes (59): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, Ingest the reference notes into the database (knowledge-base RAG). uv run…, _check_hidden(), Corpus, CorpusError, _hash(), _listed() (+51 more)

### Community 40 - "test_chat_stream.py"
Cohesion: 0.12
Nodes (33): 1. Why it exists, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Still open, Learn: the interview calls on LangChain (U3b1), anyio_backend(), _ClosingStreamClient (+25 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (16): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues (+8 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_chat_contract.py"
Cohesion: 0.10
Nodes (31): Build, StreamOutcome, _collect(), _fake(), _fake_stream(), _gemini(), _gemini_stream(), Profile (+23 more)

### Community 44 - "test_list_users.py"
Cohesion: 0.14
Nodes (7): test_me_returns_the_uuid7_id(), test_registered_user_gets_a_uuid7_id(), test_users_list_ids_are_uuid7_in_creation_order(), _uuid7(), parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

### Community 45 - "LLMError"
Cohesion: 0.04
Nodes (93): as_chain(), ChatChain, log_switch(), BaseChatModel, Logger, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, Ordered `(provider name, chat model)` pairs; the first is the primary., A bare chat model (tests, a single provider) is a chain of one. (+85 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.16
Nodes (18): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development(), test_core_holds_only_app_database_and_auth_settings() (+10 more)

### Community 48 - "test_profile_read_resume.py"
Cohesion: 0.18
Nodes (30): make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), read_resume(), ResumeTooLargeRefusal, ResumeUnreadableRefusal, ResumeUnsupportedRefusal, Run (+22 more)

### Community 49 - "RetrievalCase"
Cohesion: 0.15
Nodes (25): _label_problems(), The run's averages, as the console prints them: an errored case counts as a…, Every expected and distractor note exists and is eligible for the case's role…, retrieval_run_scores(), RetrievalCase, Implementation Steps, NotePools, case() (+17 more)

### Community 50 - "fakes_clients.py"
Cohesion: 0.06
Nodes (42): _DeepgramAdapter, What both Deepgram adapters share: one authenticated client, the retry policy…, The speech-to-text contract features code against, separate from the text-only…, DeepgramTranscriber, Any, Deepgram pre-recorded speech-to-text over plain httpx (`POST /v1/listen`, Nova…, BaseModel, The text-to-speech contract features code against, next to the speech-to-text… (+34 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.18
Nodes (35): decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap(), test_a_maximum_interview_stays_under_the_limit_and_beats_full_history_once_it_outgrows_the_window() (+27 more)

### Community 52 - "AppError"
Cohesion: 0.08
Nodes (42): AppError, FeedbackFailedError, JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any, Exception, Text-to-speech is off (no key) or its vendor failed. The interview still works:… (+34 more)

### Community 53 - "test_create_interview.py"
Cohesion: 0.17
Nodes (18): parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_different_users_each_keep_their_own_in_progress_session(), test_failure_while_saving_questions_rolls_everything_back() (+10 more)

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
Cohesion: 0.05
Nodes (91): Call, group_requests(), _int(), Reading the app's own log back: what each request did for an interview, from…, The events of each request, oldest request first (the id is on every line of…, The requests that logged this session, oldest first: the start, then one…, One `llm_call` line, with the size the context builder estimated for its input…, One HTTP request that touched an interview: the start, or one answer. (+83 more)

### Community 58 - "interviews_rag_evals.py"
Cohesion: 0.05
Nodes (94): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, ArmSummary, _check_verdict(), generation_item(), _group_verdict(), group_verdicts(), _grouped() (+86 more)

### Community 59 - "AuthService"
Cohesion: 0.06
Nodes (46): hash_password(), verify_password(), AuthController, Request -> service call, domain result -> response schema., get_controller(), get_service(), Depends, Session (+38 more)

### Community 60 - "test_tracing_routes.py"
Cohesion: 0.14
Nodes (4): fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, traces()

### Community 61 - "test_feedback_contract.py"
Cohesion: 0.16
Nodes (36): assess_evidence(), compute_overall(), parse_score_reply(), The pre-check, before any LLM call: enough main questions have a real answer to…, The score call's closed JSON, checked against the interview it scored. Raises…, The mean of every criterion score of every main question, rounded half up to…, 6. Try it yourself, parametrize (+28 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.10
Nodes (29): PromptEntry, PromptRegistry, PromptSource, check(), main(), promote(), push(), Any (+21 more)

### Community 64 - "Learn: A prompt registry with Langfuse Prompt Management (U4)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (+1 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.10
Nodes (49): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, competencies(), embedder_for() (+41 more)

### Community 66 - "interviews_feedback.py"
Cohesion: 0.11
Nodes (42): Evidence, FeedbackThread, _has_markup(), _normalized(), BaseModel, NamedTuple, _question_score(), QuestionScore (+34 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.19
Nodes (36): case_set_problems(), _is_short_items(), What is wrong with the labelled set, one message each (empty = fine). With…, case(), cells(), full_set(), hard_negatives(), multi_note() (+28 more)

### Community 69 - "time"
Cohesion: 0.20
Nodes (7): What the Deepgram speech-to-text and text-to-speech adapters share.…, Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, Architecture & Design, starlette_types, time

### Community 70 - "ErrorResponse"
Cohesion: 0.03
Nodes (77): ErrorResponse, What the candidate said in `audio`. Nothing is stored: the text only becomes an…, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied (+69 more)

### Community 71 - "test_stream_turn.py"
Cohesion: 0.14
Nodes (36): Delta, The next chunk of the question being written (shown as it arrives)., The question text streamed so far is taken back: that draft failed, another one…, Reset, Step 13: The streamed write step in `stream_turn`, FakeStream, NamedTuple, A scripted streamed reply: these chunks (each after `delay` seconds), then… (+28 more)

### Community 72 - "test_tracing.py"
Cohesion: 0.05
Nodes (33): The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_with_a_prompt_link_links_its_generation_to_the_prompt(), test_a_call_without_a_link_has_no_prompt_field(), test_a_disabled_tracer_records_nothing(), test_a_failed_call_records_an_error_with_the_error_class(), test_a_langfuse_failure_never_fails_the_call() (+25 more)

### Community 73 - "exception_handlers.py"
Cohesion: 0.12
Nodes (28): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+20 more)

### Community 74 - "interviews_feedback_service.py"
Cohesion: 0.10
Nodes (29): FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, FeedbackScoreInputs, FeedbackWriteInputs, NamedTuple, Plain values for the score call: the whole interview, read once the interview…, Plain values for the write call: the stored scores and evidence, never the… (+21 more)

### Community 75 - "test_speech.py"
Cohesion: 0.07
Nodes (32): NotFoundError, SessionNotInProgressError, UUID, The interview voice adapter: the only interview code that touches speech.…, An interviewer reaction of the owner's interview; a candidate answer is never…, Only the owner of an interview in progress may transcribe for it; returns the…, A question (main or follow-up) the owner has already been shown. No status…, VoiceService (+24 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "score_profile"
Cohesion: 0.08
Nodes (34): ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple, Scoring an extracted profile against a hand-labelled synthetic résumé (resume-…, score_profile(), Constraints (+26 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.24
Nodes (13): _phone_or_keep(), The text with email addresses and phone numbers replaced by placeholders;…, scrub_contacts(), Match, parametrize, scrub_contacts: email addresses and phone numbers removed before the résumé…, test_a_plain_email_is_removed(), test_an_email_with_plus_dots_and_subdomains_is_removed() (+5 more)

### Community 79 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 80 - "prompts_registry.py"
Cohesion: 0.10
Nodes (35): load_registry(), placeholders(), Path, StrEnum, The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, _read(), Status, Which text each route sends: Langfuse's, when it matches a registry version of… (+27 more)

### Community 81 - "test_knowledge_ingest.py"
Cohesion: 0.14
Nodes (34): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, _embed(), ingest_corpus(), IngestCounts, IngestError, Exception, NamedTuple (+26 more)

### Community 82 - "FakeLangfuse"
Cohesion: 0.07
Nodes (24): 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Eval log (AI features only), Learn: Prompt registry (one place for prompt versions and routing), experiment() (+16 more)

### Community 83 - "prompt_registry"
Cohesion: 0.15
Nodes (20): prompt_registry(), The app's registry, loaded once per process., test_every_prompt_has_its_own_role_line(), test_v1_is_unchanged_and_still_the_reference(), test_v3_is_shorter_than_v2(), parametrize, resume-aware-interview Step 3: the interviewer_v8 prompts render fully and…, _render() (+12 more)

### Community 84 - "EvalCase"
Cohesion: 0.15
Nodes (23): _add_usage(), _case_inputs(), Check, check_reply(), check_streamed_reply(), EvalCase, ChatModel, Rule checks for one reply. Text checks look at the parsed question, or at the… (+15 more)

### Community 85 - "test_job_description_summary.py"
Cohesion: 0.29
Nodes (7): google_api_core, parametrize, stored_session(), test_a_long_job_description_is_summarised_once_and_used_in_every_call(), test_a_short_or_missing_job_description_makes_no_extra_call(), test_an_unusable_summary_keeps_the_original_and_the_interview_starts(), test_summary_usage_is_logged_with_its_own_prompt_version()

### Community 86 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.14
Nodes (16): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+8 more)

### Community 87 - "failed"
Cohesion: 0.08
Nodes (30): check_decision(), pause_for(), The decide reply against the case's label; the injection check reads the raw…, Seconds to wait between cases: what `--pause-seconds` asked for, else the…, Slice 6: Feedback and scoring, Acceptance Criteria, Blockers, Constraints (+22 more)

### Community 88 - "test_answer_stream.py"
Cohesion: 0.04
Nodes (61): Save one whole turn in one commit: advance the session, the answer, the…, AnswerOut, done(), Deviations from Plan, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works (+53 more)

### Community 89 - "FakeProvider"
Cohesion: 0.13
Nodes (50): FakeProvider, as_chat(), console_number(), long_case(), main(), noted(), reply(), run_case() (+42 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.13
Nodes (33): 5. What can go wrong, BlockingClient, client(), LangfusePrompt, fixture, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version. (+25 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "interviews_evals.py"
Cohesion: 0.07
Nodes (58): anyio_from_thread, Local time, as the Langfuse list shows the run's start: the name and the…, run_stamp(), _action_and_gap(), CaseResult, dataset_items(), dataset_name(), decide_run_scores() (+50 more)

### Community 93 - "test_turn_unavailable.py"
Cohesion: 0.26
Nodes (11): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+3 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.09
Nodes (20): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+12 more)

### Community 96 - "5. What can go wrong"
Cohesion: 0.12
Nodes (20): 5. What can go wrong, fastapi_testclient, in_temp_dir(), fixture, MonkeyPatch, parametrize, Path, Server startup refuses an unknown or misspelled key in `.env`, naming it (spec… (+12 more)

### Community 97 - "test_follow_ups.py"
Cohesion: 0.25
Nodes (17): answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries(), test_a_failed_follow_up_write_ends_the_turn_and_saves_nothing() (+9 more)

### Community 98 - "test_request_context.py"
Cohesion: 0.12
Nodes (9): fastapi_responses, anyio_backend(), anyio, fixture, parametrize, test_a_log_line_after_the_request_is_outside_it(), test_concurrent_requests_and_streams_keep_their_own_context(), test_request_id_header_sent_exactly_once() (+1 more)

### Community 99 - "json"
Cohesion: 0.11
Nodes (31): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, 1. Why it exists (+23 more)

### Community 100 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 101 - "Implementation: U4 Prompt Registry"
Cohesion: 0.09
Nodes (18): Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan (+10 more)

### Community 102 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 103 - "interviews_posting_summaries.py"
Cohesion: 0.13
Nodes (30): SummaryInputs, fill_summaries(), main(), ChatModel, Path, Saves the summary of each messy posting in `retrieval_eval_postings.json`…, The postings with a summary added where there was none, and one message per…, save_postings() (+22 more)

### Community 104 - "test_feedback_turn.py"
Cohesion: 0.16
Nodes (20): Clock, generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, score(), score_json(), SlowFirstCall, test_a_cut_off_reply_is_truncated_even_if_it_parses() (+12 more)

### Community 105 - "interviews_utils.py"
Cohesion: 0.06
Nodes (61): build_threads(), Stored rows as plain values, one thread per main question in interview order (a…, MessageKind, MessageRole, QuestionKind, Transcript item kinds: a question comes from interview_questions, the other two…, A main question opens a thread; a follow-up digs into the latest answer of that…, interview_out() (+53 more)

### Community 106 - "test_feedback_evals.py"
Cohesion: 0.04
Nodes (95): wait(), Band, _band_check(), check_feedback(), criterion_spread(), feedback_dataset_items(), feedback_hints_for(), feedback_run_scores() (+87 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.10
Nodes (28): _json_event(), LogEvent, parse_log(), NamedTuple, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).…, Reads both log formats, so a log that rotated mid-change (`app.log.1` text,…, _split_fields(), _text() (+20 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (24): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+16 more)

### Community 111 - "Interviewer"
Cohesion: 0.07
Nodes (58): Decision, Interviewer, apply_limits(), Deadline, _decision_label(), fail_undecided(), plan_write(), UUID (+50 more)

### Community 112 - "Feature: Langfuse Tracing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: Langfuse Tracing, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Ready to Implement, Skills Consulted (+3 more)

### Community 115 - "merge_note_rankings"
Cohesion: 0.30
Nodes (14): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores., test_a_job_description_fill_note_also_in_the_profile_side_is_kept_once(), test_a_profile_note_the_job_description_already_picked_is_not_repeated() (+6 more)

### Community 116 - "Implementation Plan: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (15): pick_reaction(), Random, A predefined, neutral acknowledgement for the answer just given; never the same…, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Implementation Steps (+7 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 120 - "prompt_template"
Cohesion: 0.25
Nodes (14): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, ChatPromptTemplate, parametrize, The shared prompt loader (prompt-registry AC9, EC13) and the text -> LangChain…, _system(), test_a_missing_variable_fails_before_any_model_call_naming_it(), test_an_empty_history_adds_no_messages() (+6 more)

### Community 121 - "get_logger"
Cohesion: 0.12
Nodes (23): get_logger(), Logger, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, AsyncBaseTransport, 5. What can go wrong, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on… (+15 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "KnowledgeRepository"
Cohesion: 0.10
Nodes (33): KnowledgeRepository, Session, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, corpus(), embedder(), labelled(), lf() (+25 more)

### Community 124 - "CandidateProfile"
Cohesion: 0.16
Nodes (27): candidate_profile_block(), profile_items(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items: skills and technologies first (closest to note…, The profile's short items as one retrieval query. None: nothing to embed., CandidateProfile (+19 more)

### Community 125 - "interviews/conftest.py"
Cohesion: 0.05
Nodes (53): anyio, Affected Files & Patterns, 7. What surprised me, Eval log (AI features only), langchain_core_messages, langchain_core_output_parsers, langchain_core_outputs, operator (+45 more)

### Community 126 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.08
Nodes (23): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Layer test and the note parser (step 7), Learn: a provider fallback chain (U3c, built; real-model runs pending) (+15 more)

### Community 127 - ".load"
Cohesion: 0.25
Nodes (7): Path, Build every group from the environment and `env_file` (`None`: the environment…, fixture, `AiSettings` built from the env vars given, on top of a valid default provider;…, settings_with(), _settings(), _settings()

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "Implementation: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U5n — Make the notes help, Links, Open Questions (+6 more)

### Community 131 - "Feature: Follow-up Questions (decide / write split)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Follow-up Questions (decide / write split), Functional, Goal, Non-Functional (+6 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.11
Nodes (32): _clean(), _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship() (+24 more)

### Community 134 - "build_usage_report"
Cohesion: 0.20
Nodes (16): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, main(), Session, Print stored LLM usage per interview: tokens per question position and per…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind() (+8 more)

### Community 135 - "Blind ranking"
Cohesion: 0.06
Nodes (33): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid, Setup notes-qa-junior (+25 more)

### Community 136 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "test_transcript.py"
Cohesion: 0.25
Nodes (12): fixture, shape(), started(), test_a_follow_up_is_shown_with_its_kind_and_its_main_questions_number(), test_a_legacy_answer_without_a_reaction_has_no_item(), test_abandoned_session_stops_where_it_was_left(), test_answered_turns_come_back_in_conversation_order(), test_completed_session_shows_every_question() (+4 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "interviews_constants.py"
Cohesion: 0.04
Nodes (76): ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, interviewer_inputs(), llm_question(), How an answer turn's inputs are built from the session, and how a question the…, A question the LLM wrote; `results` is every call of the turn, so the stored…, HistorySortColumn, StrEnum (+68 more)

### Community 142 - "logging.py"
Cohesion: 0.04
Nodes (66): current_request_id(), _formatter(), _json(), _json_renderer(), Path, The app's logging: structlog on top of the standard library's `logging`. Every…, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):… (+58 more)

### Community 143 - "check_prompts"
Cohesion: 0.15
Nodes (26): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 5. What can go wrong (+18 more)

### Community 144 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional (+6 more)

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

### Community 151 - "Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.10
Nodes (20): Each active note's roles and levels, by note key: who can be given it (the eval…, Baseline Failures, Changes Made, Check results, Current Step, Debug Log, Deviations from Plan, Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?) (+12 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.11
Nodes (30): Decision (step 10, 2026-12-04), embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job… (+22 more)

### Community 156 - "Role"
Cohesion: 0.21
Nodes (19): Role, _appears(), ground_profile(), keep(), _normalized(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, The profile with every short item the source text does not contain dropped, and… (+11 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - "decision"
Cohesion: 0.18
Nodes (25): 5. What can go wrong, Deviations from Plan, decision(), labelled_cases(), last_line(), The trace id the fake gives a case in the given repeat's run (write and stream…, The console lines but the last, with the measured latencies blanked., run_decide() (+17 more)

### Community 160 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.16
Nodes (14): Baseline Failures, Baseline Failures, Baseline Failures, Test Results, Baseline Failures, Baseline Failures, Testing Strategy, Baseline Failures (+6 more)

### Community 161 - "FeedbackStatus"
Cohesion: 0.18
Nodes (21): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, Who wrote the feedback text: the write call, or the code's template when that…, TextSource, 5. What can go wrong, happy(), parametrize, row() (+13 more)

### Community 162 - "test_reaction_pick.py"
Cohesion: 0.29
Nodes (12): LevelGroup, Reactions are warmer for people early in their career and briefer for…, pick(), parametrize, test_a_one_entry_pool_still_works(), test_every_category_and_level_group_has_a_pool(), test_final_answer_uses_the_closing_pool(), test_never_repeats_the_previous_reaction() (+4 more)

### Community 163 - "Tracer"
Cohesion: 0.03
Nodes (77): AbstractContextManager, build_tracer(), Any, Langfuse tracing: nothing outside `ai/` imports the SDK. `Tracer` is the one…, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,… (+69 more)

### Community 164 - "interviews_retrieval_service.py"
Cohesion: 0.09
Nodes (37): One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, Step, Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip, EligibleChunk, NamedTuple (+29 more)

### Community 165 - "test_prompt_sync.py"
Cohesion: 0.17
Nodes (18): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing() (+10 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "Completed Steps"
Cohesion: 0.06
Nodes (59): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so… (+51 more)

### Community 169 - "test_start_with_profile.py"
Cohesion: 0.22
Nodes (17): 5. What can go wrong, embedder(), first_question(), profile_of(), fixture, Starting an interview with the candidate's profile (resume-aware-interview Step…, A synthetic profile whose every free-text field carries `marker`, so a leak…, sent() (+9 more)

### Community 170 - "test_chat_stream_live.py"
Cohesion: 0.23
Nodes (9): asyncio, Changes Made, _model(), AIMessageChunk, Opt-in spike (U3b1 FR1): how the real Gemini chat model streams through…, _stream(), test_stream_usage_and_finish_reason_match_a_blocking_call(), test_tiny_timeout_fails_before_the_first_chunk() (+1 more)

### Community 171 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.12
Nodes (15): 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U2 — One tenacity retry policy for the AI call layer, Known Issues (+7 more)

### Community 172 - "Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)"
Cohesion: 0.15
Nodes (14): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+6 more)

### Community 173 - "Learn: structured logging with structlog (U1)"
Cohesion: 0.14
Nodes (15): _default_request_id(), _merge_request_fields(), Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, redact_sensitive(), _redacted(), 1. Why it exists, 2. What it is, 3. When to use it (+7 more)

### Community 174 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links (+5 more)

### Community 175 - "test_decide.py"
Cohesion: 0.29
Nodes (17): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build() (+9 more)

### Community 176 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.17
Nodes (11): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 177 - "summarize_job_description"
Cohesion: 0.21
Nodes (16): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), llm_lines(), no_retry_waits(), fixture, parametrize, The job-description summary on the LangChain layer… (+8 more)

### Community 178 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 179 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): 13. Phase 2 real runs (yours), Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 180 - "Learnings: U5n — Make the notes help"
Cohesion: 0.17
Nodes (11): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Eval log (+3 more)

### Community 181 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 182 - "interviews_context.py"
Cohesion: 0.03
Nodes (100): `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, PromptStore, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built…, The route's last good Langfuse text, else its routed repo version. Never does…, Exactly this registry version's repo file (an eval's `--prompt`, or a test),…, Fetch every served route's label once. A failure or an unmatched text leaves… (+92 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "test_profile_redaction.py"
Cohesion: 0.09
Nodes (47): parse_decision_reply(), BaseModel, The contract for what the interviewer LLM must reply, and the check that…, The decide call suggests; the code still applies the follow-up cap and the time…, A running note is optional model output about the latest answer; it is sent…, The job-description summary replaces the original on every later call, so it…, A follow-up carries no category: it inherits its main question's, so the model…, _RawDecision (+39 more)

### Community 185 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 186 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.29
Nodes (10): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds(), test_a_write_retry_is_skipped_below_the_retry_minimum() (+2 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 190 - "_parse"
Cohesion: 0.40
Nodes (4): attempt(), _parse(), Response, The first channel's best transcript (blank for silence) and the reported audio…

### Community 191 - "Learn: LangChain as the call layer, one task at a time (U3a)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Decision: who owns retries (spec FR3) (+2 more)

### Community 193 - "QuestionCategory"
Cohesion: 0.07
Nodes (58): _check_question(), HeaderSplit, InterviewerReply, _normalized(), parse_interviewer_reply(), parse_streamed_reply(), NamedTuple, interviewer_v5's finished question text, checked like a v4 reply. It was… (+50 more)

### Community 203 - "ContextManager"
Cohesion: 0.08
Nodes (57): BuiltContext, ContextManager, ContextReport, estimate_tokens(), _log(), NamedTuple, Context management: the one place that decides what each LLM call sends. The…, Task (+49 more)

### Community 207 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 210 - "Implementation Steps"
Cohesion: 0.18
Nodes (10): Approaches Considered, Blockers & Resolutions, Implementation Plan: U3a LangChain foundation + first chains, Implementation Steps, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 212 - "test_write.py"
Cohesion: 0.31
Nodes (16): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried() (+8 more)

### Community 220 - "LLMTimeoutError"
Cohesion: 0.05
Nodes (65): LLMRequestError, LLMTimeoutError, Other 4xx (bad key, bad request): retrying sends the same broken request again., _from_status(), _google_error(), _mapped(), BaseException, Map what the LangChain/Gemini call layer raises to our LLMError types (spec… (+57 more)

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
Cohesion: 0.13
Nodes (14): ExtraSetup, A generation-only setup (not a shared eval case): the injection and mismatch…, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?), Overview (+6 more)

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

### Community 244 - "main.py"
Cohesion: 0.07
Nodes (48): AiSettings, build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, build_prompt_store(), build_synthesizer(), build_transcriber(), Speech-to-text for voice answers; None without a key. Never traced: audio and…, Text-to-speech for the interviewer's voice; None without a key (the interview… (+40 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.09
Nodes (21): LlmSettings, model_validator, Self, 4. How it works, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module), Completed Steps, Current Step, Debug Log (+13 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 249 - "stream_write"
Cohesion: 0.05
Nodes (57): The same rules for an async attempt; waits are awaited, so the event loop stays…, Log why a stamped error ends the call. Public for the stream, whose failure…, _RawScoreReply, ChatModel, UUID, One streamed attempt: the question's text chunks (never the CATEGORY line),…, `write` for interviewer_v5, streamed: question text as Deltas, then the Written…, stream_draft() (+49 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 252 - "note_parsing.py"
Cohesion: 0.23
Nodes (8): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), `parse_note` and `load_corpus` with the real section splitter, for tests that…

### Community 253 - "Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (+1 more)

### Community 255 - "test_layers.py"
Cohesion: 0.08
Nodes (44): ast, 5. What can go wrong, Testing Strategy, Skills Consulted During Implementation, 5. What can go wrong, Known Issues, Review, check_ai() (+36 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "._provider_call"
Cohesion: 0.31
Nodes (6): _message(), AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 258 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 259 - "JobRole"
Cohesion: 0.06
Nodes (77): InterviewType, JobRole, Level, EvalSetup, FeedbackEvalSetup, ExtraSetupFields, Gap, BaseModel (+69 more)

### Community 260 - "Learn: The `app/ai/` package (AI code organised by capability)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: The `app/ai/` package (AI code organised by capability)

### Community 261 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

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
Cohesion: 0.13
Nodes (14): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open (+6 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "Implementation Steps"
Cohesion: 0.11
Nodes (33): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, _cause() (+25 more)

### Community 270 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

### Community 271 - "load_cases"
Cohesion: 0.33
Nodes (6): load_cases(), Path, test_at_least_ten_shipped_cases_are_labelled_with_both_injections(), test_shipped_cases_include_long_histories_and_a_long_job_description(), test_shipped_cases_load_and_cover_every_kind(), test_the_at_cap_case_carries_a_thread_with_two_follow_ups()

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 273 - "test_ai_config.py"
Cohesion: 0.15
Nodes (44): env(), _google(), _import_ai_config(), _load(), CompletedProcess, fixture, MonkeyPatch, parametrize (+36 more)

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
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+5 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+5 more)

### Community 296 - "_RoutedChatModel"
Cohesion: 0.33
Nodes (5): Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.06
Nodes (26): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+18 more)

### Community 298 - "main"
Cohesion: 0.16
Nodes (18): html_target(), main(), Path, Session, UUID, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order., read_log_lines() (+10 more)

### Community 299 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem (+4 more)

### Community 300 - "interviewer_v6.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 301 - "interviewer_v6_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 302 - "interviewer_v7.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 303 - "test_get_interview.py"
Cohesion: 0.15
Nodes (5): fixture, parametrize, An owner with one started 3-question interview; returns (owner, POST response…, started(), test_interview_routes_document_error_responses()

### Community 304 - "ResumeRefusal"
Cohesion: 0.50
Nodes (3): Exception, Why a file was refused; `reason` is short and machine-readable (logged, never…, ResumeRefusal

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.14
Nodes (13): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+5 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.09
Nodes (38): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, TranscriptionResult, 5. What can go wrong, anyio_backend(), _Broken, code_of(), fixture (+30 more)

### Community 309 - "Implementation Plan: UUID primary keys"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: UUID primary keys, Overview, Project Rules Applied, Ready to Implement, Requirements (no spec; derived) -> Implementation (+2 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "errors.py"
Cohesion: 0.08
Nodes (45): BadRequestError, ConflictError, ErrorBody, InvalidCredentialsError, BaseModel, TokenExpiredError, TokenInvalidError, TokenMissingError (+37 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "Embedder"
Cohesion: 0.05
Nodes (42): Embedder, Protocol, 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding, Slice 8: Embeddings and RAG (split into 8a to 8e) (+34 more)

### Community 316 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 317 - "interviews_feedback_controller.py"
Cohesion: 0.07
Nodes (29): feedback_out(), FeedbackController, UUID, End-of-interview feedback: request -> FeedbackService, stored row ->…, The feedback and True when generated now (201), False when it was already…, What the client sees. Scores and text only once generated, so a half-written or…, FeedbackEvidenceOut, FeedbackOut (+21 more)

### Community 318 - "profile_evals.py"
Cohesion: 0.04
Nodes (79): _evaluation(), final_line(), git_commit(), notes_fingerprint(), pacer(), Any, CompletedProcess, Score (+71 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "RateLimiter"
Cohesion: 0.12
Nodes (20): get_chat_model(), ChatModel, The provider chain, built once at startup (app lifespan). Tests override this…, Per-user caps on paid speech calls. One limiter instance per process: every…, RateLimiter, In-memory fixed-window rate limiting for sensitive endpoints. Per process only:…, Count one request for `key`: None when allowed, else whole seconds until its…, get_resume_limiter() (+12 more)

### Community 322 - "hints_of"
Cohesion: 0.29
Nodes (11): hints_of(), mentions(), The hints on one case's result in Langfuse., test_a_cut_off_reply_hints_at_max_tokens_before_quality(), test_a_provider_error_hints_that_it_is_not_a_quality_problem(), down(), test_a_reply_that_does_not_parse_hints_at_the_format(), test_a_right_action_with_a_different_gap_hints_at_an_ambiguous_label() (+3 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "Transcriber"
Cohesion: 0.06
Nodes (30): get_synthesizer(), Built once at startup (app lifespan); None when no Deepgram key is configured…, Attempted, What one call returned, plus how many attempts and how long it took (for the…, T, Protocol, `audio` is a whole recording in a container the vendor detects itself (WebM,…, Transcriber (+22 more)

### Community 325 - "test_retry_budget.py"
Cohesion: 0.18
Nodes (12): anyio_backend(), Clock, counting(), fixture, The worst-case number of HTTP calls one logical call can make, across both…, Fake time: only the retry waits move it, so the HTTP calls themselves are…, A transport handler that answers from `responses` in turn and counts the…, run_decide() (+4 more)

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "RecordingClient"
Cohesion: 0.11
Nodes (11): anyio, test_other_requests_are_served_while_a_stream_waits_on_the_llm(), stream(), fresh_limiter(), owner(), fixture, Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, Fake wall clock for the claim token and the stale takeover. (+3 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.05
Nodes (38): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Knowledge-base RAG for the question writer (Slice 8a), Architecture & Design (+30 more)

### Community 330 - "Implementation Plan: Follow-up Questions (decide / write split)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Follow-up Questions (decide / write split), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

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
Cohesion: 0.08
Nodes (30): InterviewMessage, A candidate answer or the interviewer's reaction to one question. The questions…, message_count(), fixture, parametrize, An owner with a started 3-question interview: (owner, session_id, first…, started(), test_any_question_but_the_current_one_is_the_same_409() (+22 more)

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - "InterviewFeedback"
Cohesion: 0.14
Nodes (12): InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, The first claim of an interview's feedback. False when another request inserted…, 1. Why it exists, 2. What it is, 3. When to use it, 8. Check your understanding, 9. Go deeper / Still open (+4 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 341 - "GoogleEmbedder"
Cohesion: 0.05
Nodes (51): EmbeddingResult, BaseModel, GoogleEmbedder, Any, invoke(), The top-k eligible notes for one query vector that clear the threshold, most…, Case-by-case check (Langfuse), Scores (+43 more)

### Community 344 - "SafeFetcher"
Cohesion: 0.07
Nodes (29): _decode(), FetchedPage, FetchError, is_public_address(), BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach… (+21 more)

### Community 347 - "Web"
Cohesion: 0.17
Nodes (7): get_page_fetcher(), Tests swap in a fetcher with a fake resolver and transport: no network., fixture, Request, Response, The outside world of a test: which names resolve where, what each host serves,…, Web

### Community 348 - "interviews_start_dependencies.py"
Cohesion: 0.06
Nodes (56): get_prompt_store(), get_tracer(), get_transcriber(), Request, Request dependencies for the AI services every feature shares, built once at…, Built once at startup (app lifespan); a disabled tracer when the lifespan…, Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, Built once at startup (app lifespan); None when no Deepgram key is configured… (+48 more)

### Community 354 - "pytest"
Cohesion: 0.14
Nodes (17): FeedbackSettings, End-of-interview feedback: a score call, then a write call, under one budget…, os, pytest, parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions(), env() (+9 more)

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
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "llm"
Cohesion: 0.04
Nodes (49): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Interview Feedback and Scoring (Slice 6) (+41 more)

### Community 368 - "test_keyterms.py"
Cohesion: 0.47
Nodes (5): parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text()

### Community 369 - "test_knowledge_ingest_cli.py"
Cohesion: 0.11
Nodes (25): main(), _parser(), ArgumentParser, Session, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, Progress (+17 more)

### Community 370 - "Feature: U3b1 Interview calls on LangChain"
Cohesion: 0.20
Nodes (9): Blockers, Constraints, Edge Cases, Feature: U3b1 Interview calls on LangChain, Goal, Non-Functional, Out of Scope, Requirements (+1 more)

### Community 371 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 372 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 373 - "Setup strong-backend-mid-no-jd+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid-no-jd+resume, X, Y

### Community 374 - "Setup strong-backend-mid+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid+resume, X, Y

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "RetryPolicy"
Cohesion: 0.04
Nodes (58): BaseTransport, _Call, _OutOfTime, parse_retry_after(), BaseException, Logger, T, Transport retry rules shared by every vendor client in `ai` (the LLM provider,… (+50 more)

### Community 380 - "LLMRateLimitError"
Cohesion: 0.07
Nodes (26): LLMRateLimitError, Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline, 7. What surprised me, Eval log (+18 more)

### Community 381 - "profile_schema.py"
Cohesion: 0.07
Nodes (39): build_messages(), extract_profile(), Extraction, ChatModel, NamedTuple, The extraction call: scrubbed résumé text in, a validated profile out (resume-…, The user message (the system prompt is a template), the fenced text, and…, Raises ExtractionFailedError, or EmptyProfileError when a valid reply holds no… (+31 more)

## Knowledge Gaps
- **1416 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1411 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3238 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **63 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `JobRole`, `interviews_answer_service.py`, `build_chat_model`, `Implementation Steps`, `test_answer_llm.py`, `test_deepgram.py`, `User`, `interviews_feedback_turn.py`, `FakeChatModel`, `LLMBadResponseError`, `Tracer`, `interviews_retrieval_service.py`, `test_rag_evals.py`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `test_chat_stream.py`, `Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)`, `summarize_job_description`, `fakes_clients.py`, `test_gateway.py`, `test_profile_redaction.py`, `Cuewise BE — Project Instructions`, `interviews_rag_evals.py`, `Embedder`, `FakeEmbedder`, `Transcriber`, `test_stream_turn.py`, `test_knowledge_ingest.py`, `Implementation Steps`, `EvalCase`, `GoogleEmbedder`, `FakeProvider`, `interviews_evals.py`, `LLMTimeoutError`, `interviews_start_dependencies.py`, `Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)`, `Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `Interviewer`, `Feature: Langfuse Tracing`, `llm`, `Feature: U3b1 Interview calls on LangChain`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `Implementation Plan: LLM as the Interviewer (it asks the questions)`, `interviews/conftest.py`, `stream_write`, `RetryPolicy`, `LLMRateLimitError`, `profile_schema.py`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Why does `Tracer` connect `Tracer` to `test_generation_arms.py`, `interviews_answer_service.py`, `build_chat_model`, `test_summary_evals.py`, `interviews_constants.py`, `Feature: Langfuse experiments for the interviews evals`, `test_generation_eval.py`, `User`, `test_feedback_endpoint.py`, `interviews_feedback_turn.py`, `fake_reply`, `decision`, `FakeChatModel`, `run_generation`, `interviews_retrieval_service.py`, `test_prompt_sync.py`, `test_chat_stream.py`, `LLMError`, `test_decide.py`, `summarize_job_description`, `interviews_context.py`, `test_profile_redaction.py`, `interviews_rag_evals.py`, `test_tracing_routes.py`, `profile_evals.py`, `prompts_sync.py`, `Learn: LangChain as the call layer, one task at a time (U3a)`, `RecordingClient`, `test_tracing.py`, `interviews_feedback_service.py`, `prompts_registry.py`, `Implementation Steps`, `FakeLangfuse`, `test_write.py`, `EvalCase`, `FakeProvider`, `test_prompt_store.py`, `interviews_evals.py`, `interviews_start_dependencies.py`, `LLMTimeoutError`, `5. What can go wrong`, `test_feedback_turn.py`, `test_feedback_evals.py`, `main.py`, `KnowledgeRepository`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **Why does `User` connect `User` to `Tracer`, `profile_service.py`, `interviews_route.py`, `interviews_answer_service.py`, `Completed Steps`, `ErrorResponse`, `interviews_utils.py`, `interviews_feedback_service.py`, `test_speech.py`, `interviews_constants.py`, `logging.py`, `AppError`, `Implementation Plan: UUID primary keys`, `test_create_interview.py`, `errors.py`, `AuthService`, `interviews_start_dependencies.py`, `interviews_feedback_controller.py`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 56 INFERRED edges - model-reasoned connections that need verification._
- **Are the 30 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Are the 63 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 63 INFERRED edges - model-reasoned connections that need verification._
- **Are the 99 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 99 INFERRED edges - model-reasoned connections that need verification._
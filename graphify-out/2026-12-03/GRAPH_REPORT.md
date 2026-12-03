# Graph Report - cuewise-be  (2026-12-03)

## Corpus Check
- 601 files · ~573,936 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 4, .example 1, .ini 1)

## Summary
- 8246 nodes · 23404 edges · 375 communities (313 shown, 62 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 4665 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `097f1367`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- test_retry.py
- FakeLangfuse
- test_interview_report.py
- test_start_with_profile.py
- User
- interviews_answer_service.py
- test_job_url_utils.py
- tracing_tracer.py
- test_summary_evals.py
- test_settings_base.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- FeedbackSettings
- test_deepgram.py
- PageParams
- Feature: Settings refactor (grouped, owned by their users)
- test_safe_fetch.py
- interviews_rag_evals.py
- Implementation: Prompt Registry
- cuewise-be
- interviews_voice_service.py
- test_profile_read_resume.py
- test_feedback_endpoint.py
- QuestionTurn
- LLMResult
- test_profile_extract.py
- run_retrieval
- Feature: Context Management for the Interview LLM Calls
- FakeChatModel
- Implementation Steps
- run_name
- test_profile_eval_metrics.py
- tracing_chat.py
- interviews_knowledge_utils.py
- test_layers.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_chat_contract.py
- test_list_users.py
- stream_chat
- test_transcribe.py
- test_config.py
- read_resume
- interviews_job_url_service.py
- test_request_context.py
- test_context_strategies.py
- tests/conftest.py
- test_create_interview.py
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- Level
- errors.py
- test_tracing_routes.py
- test_stream_turn.py
- Rules
- prompts_sync.py
- Learn: A prompt registry with Langfuse Prompt Management (U4)
- FakeEmbedder
- test_feedback_contract.py
- test_profile_routes.py
- JobRole
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- failed
- interviews_job_url_utils.py
- interviews_constants.py
- exception_handlers.py
- interviews_feedback_service.py
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- CandidateProfile
- scrub_contacts
- Langfuse
- load_registry
- test_knowledge_ingest.py
- Tracer
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation: U3b1 Interview calls on LangChain
- Slices in detail
- How to evaluate an AI feature: from the command to the fix
- profile_service.py
- test_answer_stream.py
- FakeProvider
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- interviews_evals.py
- test_turn_unavailable.py
- Langfuse Observability
- fake_reply
- 5. What can go wrong
- auth_header
- get_logger
- InvalidReplyError
- interviews_report_render.py
- Implementation: U4 Prompt Registry
- Implementation: Context Management for the Interview LLM Calls
- interviews_posting_summaries.py
- test_feedback_turn.py
- test_context.py
- test_feedback_evals.py
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- interviews_retrieve.py
- Interviewer
- Feature: Langfuse Tracing
- Langfuse
- Learn: Résumé-aware interview (Slice 8d)
- ReferenceNote
- prompt_template
- The fundamentals
- Langfuse Implementation Notes
- test_guards.py
- profile_reply.py
- FakeSynthesizer
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- KnowledgeRepository
- test_generation_eval.py
- Implementation: U1 structlog (structured JSON logs)
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- test_chat_stream_live.py
- Langfuse Dataset Construction
- Langfuse v4 project migration
- ErrorResponse
- Implementation: Interview History List (backend)
- Judge Calibration
- 4. How it works
- build_usage_report
- Blind ranking
- Langfuse CI/CD
- Prompt Engineering
- Implementation Plan: Job URL (Slice 8b)
- Langfuse Implementation Notes
- InterviewQuestion
- LogCapture
- check_prompts
- Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Langfuse v4 project migration
- Judge Calibration
- RetrievalCase
- Langfuse CI/CD
- Prompt Engineering
- Project
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- Implementation: Agentic Workflow v2
- Implementation: Job URL (Slice 8b)
- test_start_reference_notes.py
- profile_schema.py
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- decision
- main
- audio_container
- test_knowledge_ingest_cli.py
- hint_for
- llm
- test_prompt_sync.py
- Implementation: LLM as the Interviewer (it asks the questions)
- uuid
- typing
- interviews_feedback_evals.py
- Implementation: U2 — One tenacity retry policy for the AI call layer
- Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- Implementation: Split interviews_dependencies.py by responsibility
- test_decide.py
- Implementation: Three New Interview Roles (designer, qa, devops)
- summarize_job_description
- Implementation: Follow-up Questions (decide / write split)
- run_rag_task
- test_answer_with_profile.py
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- interviews_context.py
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- FollowUpAction
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- .load
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- Platform and DevOps practice
- safe_fetch.py
- ModelDecision
- InterviewerFailedError
- users_utils.py
- test_reply_contract.py
- test_reference_note_context.py
- Implementation: Résumé-aware interview (Slice 8d)
- test_write.py
- LLMError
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
- types.py
- Communication and priorities
- Engineering habits
- Senior judgement
- Implementation: U3a LangChain foundation + first chains
- Design fundamentals
- DevOps fundamentals
- Test strategy and quality leadership
- Quality assurance basics
- Writing a knowledge-base note (guide)
- env_names
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- SettingsGroup
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Feature: U1 structlog (structured JSON logs)
- Implementation Plan: SSE Streaming of the Interview Turn (Slice 4)
- profile_route.py
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- RetryPolicy
- test_tracing_lifespan.py
- Learn: The `app/ai/` package (AI code organised by capability)
- Feature: Job URL (Slice 8b)
- .stream
- test_answer_interview.py
- InterviewType
- EmptyProfileError
- Feature: Interview History List (backend)
- feedback_score_v1.md
- Learn: Adding interview roles (designer, qa, devops)
- feedback_score_v2.md
- Implementation: U3b2 — Retrieval on LangChain
- Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- AppError
- Learn: Splitting the interviews dependency wiring
- interviews_feedback.py
- Implementation: Start an Interview (backend)
- test_ai_config.py
- Learn: Agentic workflow patterns (reflection, tool use, bounded autonomy)
- Implementation Plan: Agentic Workflow v2
- interviewer_v2.md
- interviewer_v3.md
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- Langfuse Observability
- interviewer_v4.md
- Slices in detail
- interviewer_v5.md
- FakeStream
- _RoutedChatModel
- Implementation Plan: U4 Prompt Registry
- main
- Feature: AI module restructure (`app/ai/` by capability)
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- pytest
- Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- Implementation: Settings refactor (grouped, owned by their users)
- interviewer_v7_json.md
- make_synthesizer
- interviewer_v8.md
- interviewer_v8_json.md
- setup_logging
- QuestionCategory
- test_prompt_store_context.py
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- test_eval_runs.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- Implementation: Error Handling
- Implementation Plan: Eval runs in Langfuse (scores + datasets)
- Feature: LLM as the Interviewer (it asks the questions)
- Feature: Role-Based Access Control (single JWT)
- test_retry_budget.py
- InterviewerInputs
- RecordingClient
- Feature: SSE Streaming of the Interview Turn (Slice 4)
- check_core
- StreamedTurn
- U0 baselines
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- Implementation: AI module restructure
- note_parsing.py
- test_keyterms.py
- experiments
- Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)
- Implementation: Langfuse Tracing
- test_llm_fixture.py
- Implementation: Layered Modules (route -> controller -> service -> repository)
- GoogleEmbedder
- SafeFetcher
- test_log_context.py
- interviews/conftest.py
- Implementation Plan: Résumé-aware interview (Slice 8d)
- Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted
- ProviderChatModel
- check_sdks
- Learn: Langfuse experiments for the interviews evals
- Implementation Plan: U3a LangChain foundation + first chains
- U3c (provider chain, question bank removed, old layer deleted) vs. the baseline
- Learn: Layered architecture (route -> controller -> service -> repository)
- profile_extract_v1.md
- Clock
- _Stt
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- test_user_ids.py
- ._covers_every_criterion
- SlowFake

## God Nodes (most connected - your core abstractions)
1. `Tracer` - 184 edges
2. `FakeChatModel` - 183 edges
3. `FakeProvider` - 145 edges
4. `LLMError` - 142 edges
5. `JobRole` - 136 edges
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
- `Acceptance Criteria` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py
- `Functional` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py
- `Affected Files & Patterns` --references--> `build_embedder()`  [INFERRED]
  docs/features/ai-module-restructure/plan.md → app/ai/embeddings/embeddings_factory.py

## Import Cycles
- None detected.

## Communities (375 total, 62 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.05
Nodes (59): ChatGoogleGenerativeAI, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+51 more)

### Community 1 - "test_retry.py"
Cohesion: 0.12
Nodes (44): anyio_lowlevel, parse_retry_after(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, 5. What can go wrong, anyio_backend(), Clock, fields(), make_policy() (+36 more)

### Community 2 - "FakeLangfuse"
Cohesion: 0.07
Nodes (24): contextvars, 5. What can go wrong, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Prompt registry (one place for prompt versions and routing) (+16 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.12
Nodes (56): log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http() (+48 more)

### Community 4 - "test_start_with_profile.py"
Cohesion: 0.08
Nodes (32): _out(), ProfileController, The signed-in user's résumé profile: request -> ProfileService, stored row ->…, CandidateProfileRow, A user's résumé profile: at most one per user (the unique user_id is the…, ProfileRepository, datetime, Session (+24 more)

### Community 5 - "User"
Cohesion: 0.03
Nodes (146): alias, AnswerControllerDep, Per-user caps on paid speech calls. One limiter instance per process: every…, ForbiddenError, RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., RateLimiter, In-memory fixed-window rate limiting for sensitive endpoints. Per process only:… (+138 more)

### Community 6 - "interviews_answer_service.py"
Cohesion: 0.04
Nodes (116): App, database and auth settings. Every other group lives with its owner: the AI…, Settings, ConflictError, InterviewerUnavailableError, ProfileRequiredError, QuestionNotCurrentError, An interview asked to use the candidate's profile, and there is none to use…, Every LLM provider failed (or the reply was unusable) before a question could… (+108 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.12
Nodes (37): extract_job_text(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, At most `limit` characters, cut at the last whitespace so no word is split;…, truncate_on_word(), jsonld(), page() (+29 more)

### Community 8 - "tracing_tracer.py"
Cohesion: 0.04
Nodes (85): AiSettings, ProviderConfig, BaseModel, One listed provider, resolved from its vendor settings., build_chat_model(), _google_chat_model(), BaseChatModel, The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in… (+77 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (48): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+40 more)

### Community 10 - "test_settings_base.py"
Cohesion: 0.14
Nodes (30): check_env_file(), Fail naming every key of the `.env` file that no settings group reads (a…, Review, _Aggregate, _Aliased, _env_file(), _Holder, _Outer (+22 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (37): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+29 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "FeedbackSettings"
Cohesion: 0.29
Nodes (12): FeedbackSettings, End-of-interview feedback: a score call, then a write call, under one budget…, env(), fixture, MonkeyPatch, parametrize, Path, test_a_value_out_of_bounds_refuses_to_start() (+4 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.19
Nodes (22): listen_body(), make_transcriber(), ok(), A pre-recorded /v1/listen response, trimmed to the fields the transcriber reads., Transcriber whose HTTP layer is a scripted list of responses (or exceptions),…, test_a_429_is_retried(), test_a_503_is_retried_after_backoff_then_succeeds(), test_a_dropped_connection_is_a_server_error() (+14 more)

### Community 16 - "PageParams"
Cohesion: 0.07
Nodes (38): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, InterviewListOut (+30 more)

### Community 17 - "Feature: Settings refactor (grouped, owned by their users)"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: Settings refactor (grouped, owned by their users), Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.11
Nodes (45): FetchedPage, Response, Refused before connecting, or the network side failed (DNS, timeout,…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError, UrlUnreachableError, FakeResolver, fetcher() (+37 more)

### Community 19 - "interviews_rag_evals.py"
Cohesion: 0.06
Nodes (55): notes_fingerprint(), A short id for the ingested notes: changes when any note changes, not when the…, _arm_notes(), ArmInterview, ArmSummary, competencies_of(), generation_item(), generation_run_scores() (+47 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 26 - "interviews_voice_service.py"
Cohesion: 0.08
Nodes (35): Protocol, Transcriber, Protocol, SpeechSynthesizer, NotFoundError, Response, UUID, The interview voice adapter, HTTP side: request -> VoiceService, domain result… (+27 more)

### Community 27 - "test_profile_read_resume.py"
Cohesion: 0.11
Nodes (38): _content(), _escape(), _fill(), Image, make_pdf(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, A PDF with one page per list. `encrypt` adds a standard security handler whose… (+30 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.14
Nodes (49): 5. What can go wrong, interview(), post(), parametrize, POST and GET /api/v1/interviews/{id}/feedback: the end-to-end seam for the…, Insert a stored interview: one main question per answer, optional follow-ups…, row(), rows() (+41 more)

### Community 29 - "QuestionTurn"
Cohesion: 0.07
Nodes (39): interviewer_input_messages(), job_description_block(), NamedTuple, QuestionTurn, One answered question as the interviewer LLM sees it (reactions are app copy,…, Untrusted text, fenced as data. Tags inside it are neutralised so it can't…, The interview's reference notes, fenced as data like the job description, most…, Everything after the system prompt: the job description as user data (with the… (+31 more)

### Community 30 - "LLMResult"
Cohesion: 0.04
Nodes (79): LLMResult, The LLM contract every feature codes against: message/result types and typed…, Context management: the one place that decides what each LLM call sends. The…, The app's logging: structlog on top of the standard library's `logging`. Every…, Makes `fields` (at least `request_id`) part of every log line inside the block., request_log_context(), decide(), ChatModel (+71 more)

### Community 31 - "test_profile_extract.py"
Cohesion: 0.08
Nodes (36): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, Condense a long job description once, so later calls send less…, extract_profile(), ExtractionFailedError, ChatModel, Exception, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the… (+28 more)

### Community 32 - "run_retrieval"
Cohesion: 0.12
Nodes (31): Each active note's roles and levels, by note key: who can be given it (the eval…, load_gaps(), load_postings(), _post_judgements(), Path, ranking_verdict(), RankingReport, Read your filled-in sheet, print how often each arm ranked first, then post… (+23 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.09
Nodes (59): 5. What can go wrong, 6. Try it yourself, 5. What can go wrong, call(), chain(), anyio, BaseModel, parametrize (+51 more)

### Community 35 - "Implementation Steps"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Implementation Steps, Phase A: plumbing and progress events, Phase B: streaming the question text, Step 0: Rename the provider to a vendor-neutral name, Step 11: `FakeProvider.stream`, Step 14: The event loop stays free, Step 15: Evals (+5 more)

### Community 36 - "run_name"
Cohesion: 0.04
Nodes (55): Unique per command, repeat and arm (Langfuse merges runs that share a name on…, run_name(), Any, TraceLabels, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,… (+47 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.08
Nodes (51): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+43 more)

### Community 38 - "tracing_chat.py"
Cohesion: 0.18
Nodes (8): ChatTrace, Langfuse tracing for the LangChain call layer, through our own `Tracer` (U3a,…, One traced call: started by the first model run it sees, finished by the call…, A stream closed before it finished (client left, or the turn's deadline ran…, Generation, The stream was closed before it finished (client left, or the turn's deadline…, One LLM call as Langfuse sees it. Ends exactly once; every method is safe to…, _usage_details()

### Community 39 - "interviews_knowledge_utils.py"
Cohesion: 0.05
Nodes (71): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, NamedTuple, UUID, `profile_query` is the candidate profile's short items (only for an interview…, Retrieval, _skipped(), _check_hidden() (+63 more)

### Community 40 - "test_layers.py"
Cohesion: 0.16
Nodes (22): ast, Testing Strategy, 5. What can go wrong, Blockers & Resolutions, Known Issues, check_layers(), _one(), The layer rules of app/modules (CLAUDE.md, "Architecture"): route -> controller… (+14 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_chat_contract.py"
Cohesion: 0.18
Nodes (20): Build, _collect(), Profile, AIMessageChunk, BaseException, BaseModel, Exception, parametrize (+12 more)

### Community 44 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

### Community 45 - "stream_chat"
Cohesion: 0.05
Nodes (58): log_switch(), Logger, One event per hand-over: provider names and the error class only, never text., complete_chat(), complete_structured(), Any, ChatModel, NamedTuple (+50 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.15
Nodes (19): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, subprocess, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development() (+11 more)

### Community 48 - "read_resume"
Cohesion: 0.12
Nodes (34): make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), _clean(), _has_external_relationship(), Exception, NamedTuple, Reading an uploaded résumé: untrusted bytes in, visible text in reading order… (+26 more)

### Community 49 - "interviews_job_url_service.py"
Cohesion: 0.11
Nodes (36): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, JobTextFormat, Which clipboard copy the client sent: the HTML one when the browser has it (its… (+28 more)

### Community 50 - "test_request_context.py"
Cohesion: 0.08
Nodes (13): Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, fastapi_responses, Receive, Scope, Send, anyio_backend() (+5 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.15
Nodes (40): Task, decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap() (+32 more)

### Community 52 - "tests/conftest.py"
Cohesion: 0.03
Nodes (86): current_request_id(), health_check(), Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied (+78 more)

### Community 53 - "test_create_interview.py"
Cohesion: 0.17
Nodes (18): parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_different_users_each_keep_their_own_in_progress_session(), test_failure_while_saving_questions_rolls_everything_back() (+10 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.15
Nodes (36): 5. What can go wrong, fail(), error(), import_url(), long_posting(), page(), paste(), fixture (+28 more)

### Community 56 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal, Known limits (+7 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.08
Nodes (58): group_requests(), The events of each request, oldest request first (the id is on every line of…, analyze_interview(), analyze_rollup(), _answer_growth(), _avg(), Bundle, _call_table() (+50 more)

### Community 58 - "Level"
Cohesion: 0.09
Nodes (44): Level, build_sheet(), filter_baseline(), Collection, Exception, _ranking(), _rating(), The grading file can't be read; the message starts with the line and gives the… (+36 more)

### Community 59 - "errors.py"
Cohesion: 0.06
Nodes (50): BadRequestError, ErrorBody, InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, create_token() (+42 more)

### Community 60 - "test_tracing_routes.py"
Cohesion: 0.14
Nodes (4): fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, traces()

### Community 61 - "test_stream_turn.py"
Cohesion: 0.14
Nodes (37): Delta, NamedTuple, The next chunk of the question being written (shown as it arrives)., The question text streamed so far is taken back: that draft failed, another one…, Reset, Settled, What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase (+29 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.07
Nodes (35): placeholders(), PromptEntry, PromptRegistry, StrEnum, Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, Status, PromptSource (+27 more)

### Community 64 - "Learn: A prompt registry with Langfuse Prompt Management (U4)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (+1 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.11
Nodes (44): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, competencies(), embedder_for() (+36 more)

### Community 66 - "test_feedback_contract.py"
Cohesion: 0.13
Nodes (41): assess_evidence(), compute_overall(), parse_score_reply(), The pre-check, before any LLM call: enough main questions have a real answer to…, The score call's closed JSON, checked against the interview it scored. Raises…, The mean of every criterion score of every main question, rounded half up to…, Failures, Langfuse nesting (spec assumption to verify) (+33 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "JobRole"
Cohesion: 0.17
Nodes (41): JobRole, case_set_problems(), _label_problems(), What is wrong with the labelled set, one message each (empty = fine). With…, Every expected and distractor note exists and is eligible for the case's role…, 5. What can go wrong, NotePools, case() (+33 more)

### Community 69 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Goal, Non-Functional, Out of Scope (+5 more)

### Community 70 - "failed"
Cohesion: 0.10
Nodes (23): check_decision(), The decide reply against the case's label; the injection check reads the raw…, Slice 6: Feedback and scoring, Blockers, Constraints, Edge Cases, Feature: Interview Feedback and Scoring (Slice 6), Functional (+15 more)

### Community 71 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 72 - "interviews_constants.py"
Cohesion: 0.05
Nodes (73): FeedbackStatus, HistorySortColumn, MessageKind, StrEnum, QuestionSource, Transcript item kinds: a question comes from interview_questions, the other two…, A feedback row's life: `generating` while a request holds it, then `generated`…, The history columns GET /interviews sorts by; the values are the response's… (+65 more)

### Community 73 - "exception_handlers.py"
Cohesion: 0.20
Nodes (21): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+13 more)

### Community 74 - "interviews_feedback_service.py"
Cohesion: 0.09
Nodes (35): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, FeedbackGenerator, log_feedback_summary(), UUID (+27 more)

### Community 75 - "test_speech.py"
Cohesion: 0.07
Nodes (31): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+23 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "CandidateProfile"
Cohesion: 0.24
Nodes (17): CandidateProfile, ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple, Scoring an extracted profile against a hand-labelled synthetic résumé (resume-…, score_profile() (+9 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.30
Nodes (11): The text with email addresses and phone numbers replaced by placeholders;…, scrub_contacts(), parametrize, scrub_contacts: email addresses and phone numbers removed before the résumé…, test_a_plain_email_is_removed(), test_an_email_with_plus_dots_and_subdomains_is_removed(), test_phone_numbers_in_common_formats_are_removed(), test_several_contacts_in_one_line_are_all_removed() (+3 more)

### Community 79 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 80 - "load_registry"
Cohesion: 0.13
Nodes (29): load_registry(), Path, _read(), _entry(), ok(), fixture, The JSON prompt registry: typed lookup and the guards that keep files, hashes,…, Write `<name>.md` files and a registry describing them; `overrides` patches… (+21 more)

### Community 81 - "test_knowledge_ingest.py"
Cohesion: 0.18
Nodes (27): ingest_corpus(), IngestCounts, IngestError, Exception, NamedTuple, Ingestion stopped; the message names the chunk (or the setting) and the reason,…, NoteChunk, active() (+19 more)

### Community 82 - "Tracer"
Cohesion: 0.04
Nodes (48): AbstractContextManager, Any, TraceLabels, build_tracer(), The Langfuse SDK client, for tooling in `ai` that manages prompts (the sync…, Send what is still buffered, then stop the background exporter. Called once at…, On only when both keys are set. `environment` labels every trace: the caller…, Tracer (+40 more)

### Community 83 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+6 more)

### Community 84 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+5 more)

### Community 85 - "Slices in detail"
Cohesion: 0.07
Nodes (27): 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding, AI Engineering Learning Path (Cuewise), Build order: "Chat with the interviewer", Build order: scoring, retrieval and tools (+19 more)

### Community 86 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.14
Nodes (16): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+8 more)

### Community 87 - "profile_service.py"
Cohesion: 0.12
Nodes (19): ProfileExtractionFailedError, ProfileNotFoundError, Over the byte, page or unzipped-size limit of a résumé upload., Not a PDF or a Word document by its content (the file name is never trusted)., Encrypted, corrupt, scanned, too little text, or no usable profile in it., The model gave no valid profile after the retry, timed out, or the provider…, ResumeTooLargeError, ResumeUnreadableError (+11 more)

### Community 88 - "test_answer_stream.py"
Cohesion: 0.09
Nodes (17): assert_one_terminal(), follow_up_json(), message_count(), fixture, parametrize, POST /interviews/{id}/messages/stream: one answer turn as Server-Sent Events…, An owner with a started 3-question behavioral interview: (owner, session_id,…, started() (+9 more)

### Community 89 - "FakeProvider"
Cohesion: 0.09
Nodes (68): load_cases(), Path, FakeProvider, test_fake_records_the_budget_it_was_given(), test_fake_records_the_reasoning_effort(), test_fake_runs_the_on_call_hook_at_call_time(), as_chat(), console_number() (+60 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.13
Nodes (32): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+24 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "interviews_evals.py"
Cohesion: 0.05
Nodes (86): anyio_from_thread, pacer(), wait(), What produced a run, as the strings Langfuse stores: the run explains itself…, Local time, as the Langfuse list shows the run's start: the name and the…, `wait()` sleeps `pause` seconds on every call but the first. Called before each…, run_metadata(), run_stamp() (+78 more)

### Community 93 - "test_turn_unavailable.py"
Cohesion: 0.23
Nodes (12): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+4 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "fake_reply"
Cohesion: 0.10
Nodes (21): Approaches Considered, FakeChatReply, FakeStreamReply, _fake(), test_a_prompt_link_reaches_the_generation_through_complete_chat(), test_a_reply_cut_off_by_the_token_cap_reads_length(), test_a_reply_without_usage_succeeds_with_unknown_tokens(), test_a_text_reply_is_an_llm_result_with_usage_and_the_old_finish_reason() (+13 more)

### Community 96 - "5. What can go wrong"
Cohesion: 0.26
Nodes (13): 5. What can go wrong, in_temp_dir(), fixture, MonkeyPatch, parametrize, Path, Server startup refuses an unknown or misspelled key in `.env`, naming it (spec…, The lifespan reads `.env` from the current directory; CI has none, so each test… (+5 more)

### Community 97 - "auth_header"
Cohesion: 0.11
Nodes (21): auth_header(), _header(), Bearer header for a user; pass role to mint a token whose role claim differs…, answer(), _answer(), anyio_backend(), fixture, Async tests (`pytest.mark.anyio`, anyio's own pytest plugin) run on asyncio… (+13 more)

### Community 98 - "get_logger"
Cohesion: 0.09
Nodes (40): bind_log_context(), get_logger(), Logger, Adds fields to every later log line of the current request (or, outside a…, 5. What can go wrong, structlog, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on… (+32 more)

### Community 99 - "InvalidReplyError"
Cohesion: 0.12
Nodes (30): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, 1. Why it exists (+22 more)

### Community 100 - "interviews_report_render.py"
Cohesion: 0.15
Nodes (25): _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card(), _html_metric_row(), _html_table() (+17 more)

### Community 101 - "Implementation: U4 Prompt Registry"
Cohesion: 0.13
Nodes (14): 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U4 Prompt Registry, Known Issues, Links (+6 more)

### Community 102 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 103 - "interviews_posting_summaries.py"
Cohesion: 0.15
Nodes (22): SummaryInputs, fill_summaries(), main(), ChatModel, Path, Saves the summary of each messy posting in `retrieval_eval_postings.json`…, The postings with a summary added where there was none, and one message per…, save_postings() (+14 more)

### Community 104 - "test_feedback_turn.py"
Cohesion: 0.16
Nodes (22): Clock, generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, score(), score_inputs(), score_json(), SlowFirstCall (+14 more)

### Community 105 - "test_context.py"
Cohesion: 0.22
Nodes (15): manager(), parametrize, template_manager(), test_a_named_strategy_overrides_the_default(), test_a_strategy_that_leaves_inputs_source_and_link_out_gets_the_defaults(), test_a_strategy_without_a_limit_is_never_trimmed(), test_builds_the_task_with_its_default_strategy(), test_estimate_is_characters_divided_by_four() (+7 more)

### Community 106 - "test_feedback_evals.py"
Cohesion: 0.10
Nodes (43): case(), Grader, lf(), main(), fixture, parametrize, Step 8 of the feedback plan: the feedback eval task (`--task feedback`). The…, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse… (+35 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.07
Nodes (36): Call, _int(), _json_event(), LogEvent, parse_log(), NamedTuple, Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).… (+28 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "interviews_retrieve.py"
Cohesion: 0.08
Nodes (24): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+16 more)

### Community 111 - "Interviewer"
Cohesion: 0.11
Nodes (26): Interviewer, Deadline, The turn's LLM time budget, set once and asked by every call (an injectable…, ChatModel, UUID, The same turn as `answer_turn` (same decide, limits and fallbacks), telling the…, The interview's first question; raises `InterviewerFailedError` when none could…, What the turn does after the decision, before the write call: shared by the… (+18 more)

### Community 112 - "Feature: Langfuse Tracing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: Langfuse Tracing, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+5 more)

### Community 115 - "ReferenceNote"
Cohesion: 0.27
Nodes (16): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, A note an interview was given: what the question writer sees (competency and…, ReferenceNote, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores. (+8 more)

### Community 116 - "prompt_template"
Cohesion: 0.19
Nodes (16): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, ChatPromptTemplate, Deviations from Plan, parametrize, The shared prompt loader (prompt-registry AC9, EC13) and the text -> LangChain…, _system() (+8 more)

### Community 117 - "The fundamentals"
Cohesion: 0.13
Nodes (15): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+7 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_guards.py"
Cohesion: 0.13
Nodes (20): CurrentUserDep, admin_role(), _assert_401(), authenticated(), parametrize, read_and_read_self(), test_bad_tokens_are_token_invalid(), test_expired_token_is_token_expired() (+12 more)

### Community 120 - "profile_reply.py"
Cohesion: 0.13
Nodes (24): clean_profile(), fit(), ModelProfile, ModelProject, ModelRole, BaseModel, The contract for the profile-extraction reply, and the check that enforces it.…, A schema-valid reply made safe to store: trimmed and cut to the caps, blanks… (+16 more)

### Community 121 - "FakeSynthesizer"
Cohesion: 0.10
Nodes (15): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: Interview Room (backend), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+7 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "KnowledgeRepository"
Cohesion: 0.10
Nodes (33): KnowledgeRepository, Session, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, corpus(), embedder(), labelled(), lf() (+25 more)

### Community 124 - "test_generation_eval.py"
Cohesion: 0.07
Nodes (54): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, fixture, parametrize, The generation eval's arms D and E (resume-aware-interview Step 9a; seam S5).…, The real keywords file plus one generation-only setup, so the shipped data…, A fake LLM that keeps every prompt, answering each main question with a new…, RecordingWriter (+46 more)

### Community 125 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links, Open Questions (+5 more)

### Community 126 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.13
Nodes (14): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links, Open Questions (+6 more)

### Community 127 - "test_chat_stream_live.py"
Cohesion: 0.12
Nodes (18): asyncio, _model(), AIMessageChunk, Opt-in spike (U3b1 FR1): how the real Gemini chat model streams through…, _stream(), test_stream_usage_and_finish_reason_match_a_blocking_call(), test_tiny_timeout_fails_before_the_first_chunk(), test_whether_the_timeout_bounds_the_whole_stream() (+10 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "ErrorResponse"
Cohesion: 0.06
Nodes (35): ErrorResponse, BaseModel, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview (+27 more)

### Community 131 - "Implementation: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Interview History List (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "4. How it works"
Cohesion: 0.13
Nodes (24): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _hex_lightness(), _in_reading_order() (+16 more)

### Community 134 - "build_usage_report"
Cohesion: 0.35
Nodes (11): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums(), test_no_percentiles_without_llm_turns() (+3 more)

### Community 135 - "Blind ranking"
Cohesion: 0.06
Nodes (33): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid, Setup notes-qa-junior (+25 more)

### Community 136 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "InterviewQuestion"
Cohesion: 0.03
Nodes (96): Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin, MessageRole, InterviewFeedback, InterviewMessage, InterviewQuestion, InterviewSession, A candidate answer or the interviewer's reaction to one question. The questions… (+88 more)

### Community 142 - "LogCapture"
Cohesion: 0.11
Nodes (9): StringIO, AppLogs, _start(), LogCapture, LoggedLine, Path, What the real logging pipeline wrote during a test: the file's JSON lines and…, One JSON line of the log file, read the way older tests read a log record:… (+1 more)

### Community 143 - "check_prompts"
Cohesion: 0.13
Nodes (29): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 4. How it works (+21 more)

### Community 144 - "Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.11
Nodes (17): ExtraSetup, ExtraSetupFields, Gap, BaseModel, A generation-only setup (not a shared eval case): the injection and mismatch…, Affected Files & Patterns, Approaches Considered, Architecture & Design (+9 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "RetrievalCase"
Cohesion: 0.14
Nodes (27): distractor_outranks(), The run's averages, as the console prints them: an errored case counts as a…, True when a distractor sits above the best expected note in the full ranking…, One retrieval case's outcome: the ranking by meaning and its metrics, the…, retrieval_run_scores(), RetrievalCase, RetrievalRow, 1. Case-set rules (seam S1) (+19 more)

### Community 148 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "Project"
Cohesion: 0.22
Nodes (20): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, Testing Strategy, _profile() (+12 more)

### Community 151 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.10
Nodes (20): Testing Strategy, Baseline Failures, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module), Test Results, Test Results, Baseline Failures, Changes Made, Debug Log (+12 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Job URL (Slice 8b), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.13
Nodes (27): corpus(), embedder(), has_notes(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, retrieval_lines(), session_of() (+19 more)

### Community 156 - "profile_schema.py"
Cohesion: 0.14
Nodes (25): BaseModel, The candidate profile: what a résumé becomes, what is stored, and what the API…, The multipart upload: exactly one part, `file`. Extra form fields are refused., ResumeUploadIn, Role, _appears(), ground_profile(), keep() (+17 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - "decision"
Cohesion: 0.14
Nodes (31): decision(), hints_of(), labelled_cases(), mentions(), The hints on one case's result in Langfuse., The trace id the fake gives a case in the given repeat's run (write and stream…, run_decide(), scores_on() (+23 more)

### Community 160 - "main"
Cohesion: 0.13
Nodes (21): build_file(), EvalCase, load_cases(), main(), run_one(), _parser(), _print_case(), ArgumentParser (+13 more)

### Community 161 - "audio_container"
Cohesion: 0.28
Nodes (13): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+5 more)

### Community 162 - "test_knowledge_ingest_cli.py"
Cohesion: 0.27
Nodes (13): main(), _parser(), ArgumentParser, Session, ingest(), Path, The ingest command: python -m…, test_a_failure_partway_names_the_chunk_and_exits_1() (+5 more)

### Community 163 - "hint_for"
Cohesion: 0.13
Nodes (14): A named step inside the current trace (a Langfuse `chain`): the generations and…, The code's verdict on one reply, as a Langfuse `guardrail` right after the…, hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, 4. How it works, Deviations from Plan, inspect, parametrize (+6 more)

### Community 164 - "llm"
Cohesion: 0.17
Nodes (17): 2. What it is, The order of the checks (stages 2 and 4), When a client leaves mid-stream (stage 3), Functional, Non-Functional, Requirements, as_v5_text(), _decision_json() (+9 more)

### Community 165 - "test_prompt_sync.py"
Cohesion: 0.17
Nodes (18): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing() (+10 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links (+7 more)

### Community 167 - "uuid"
Cohesion: 0.06
Nodes (54): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), Base, InterviewSessionChunk, KnowledgeChunk (+46 more)

### Community 169 - "typing"
Cohesion: 0.03
Nodes (50): anyio, What every eval task moved onto Langfuse experiments shares (langfuse-…, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, _finish_reason(), AIMessage, BaseChatModel, The LangChain call layer's public face (U3a): the `ChatModel` type services are…, _result() (+42 more)

### Community 170 - "interviews_feedback_evals.py"
Cohesion: 0.06
Nodes (62): Who wrote the feedback text: the write call, or the code's template when that…, TextSource, dataset_items(), dataset_name(), The stream task reads the same cases as write, so they share one dataset., The cases as Langfuse dataset items. The id is the case id behind the dataset's…, Band, _band_check() (+54 more)

### Community 171 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.13
Nodes (14): 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U2 — One tenacity retry policy for the AI call layer, Links (+6 more)

### Community 172 - "Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)"
Cohesion: 0.15
Nodes (14): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+6 more)

### Community 173 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 174 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.04
Nodes (41): 2. Open work on 8a (yours, in this order), 3. Commands, 4. Environment gotchas, 5. Test baseline to compare against, 7. Reference material, Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL), 1. Why it exists, 2. What it is (+33 more)

### Community 175 - "test_decide.py"
Cohesion: 0.32
Nodes (16): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), test_a_reply_that_breaks_the_schema_is_retried() (+8 more)

### Community 176 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.17
Nodes (11): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 177 - "summarize_job_description"
Cohesion: 0.21
Nodes (16): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), llm_lines(), no_retry_waits(), fixture, parametrize, The job-description summary on the LangChain layer… (+8 more)

### Community 178 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 179 - "run_rag_task"
Cohesion: 0.10
Nodes (20): ChatModel, Namespace, run_rag_task(), _session(), 13. Phase 2 real runs (yours), Baseline Failures, Changes Made, Current Step (+12 more)

### Community 180 - "test_answer_with_profile.py"
Cohesion: 0.24
Nodes (13): 5. What can go wrong, opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent() (+5 more)

### Community 181 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 182 - "interviews_context.py"
Cohesion: 0.05
Nodes (71): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, ChatMessage, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, BuiltContext, NamedTuple, `messages` is the rendered payload (token estimate, trace, fingerprint tests);… (+63 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "FollowUpAction"
Cohesion: 0.07
Nodes (42): Decision, parse_decision_reply(), BaseModel, The decide call suggests; the code still applies the follow-up cap and the time…, A running note is optional model output about the latest answer; it is sent…, A follow-up carries no category: it inherits its main question's, so the model…, _RawDecision, _RawFollowUp (+34 more)

### Community 185 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 186 - ".load"
Cohesion: 0.15
Nodes (14): Path, Build every group from the environment and `env_file` (`None`: the environment…, fixture, `AiSettings` built from the env vars given, on top of a valid default provider;…, settings_with(), _settings(), _settings(), _import_ai_config() (+6 more)

### Community 187 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.15
Nodes (19): Baseline Failures, Known Issues, Test Results, Baseline Failures, Baseline Failures, Baseline Failures, Baseline Failures, budget() (+11 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "safe_fetch.py"
Cohesion: 0.14
Nodes (10): _decode(), FetchError, BaseTransport, Exception, Fetch a web page whose address a user chose, without letting that user reach…, Header charset, else a <meta> charset, else UTF-8; never raises (bad bytes…, codecs, ipaddress (+2 more)

### Community 190 - "ModelDecision"
Cohesion: 0.15
Nodes (18): _RawScoreReply, ModelDecision, ModelEvidence, ModelQuestionScore, ModelScore, BaseModel, What the model is asked to fill on the LangChain layer's structured calls…, The decide call's reply (follow_up_decision_v1): `gap` is null for… (+10 more)

### Community 191 - "InterviewerFailedError"
Cohesion: 0.15
Nodes (13): _decision_label(), fail_undecided(), UUID, The decide call gave no usable decision: the turn ends here, before a write…, The write's result decides the outcome, and the turn's summary line is logged.…, settle(), InterviewerFailedError, Exception (+5 more)

### Community 193 - "test_reply_contract.py"
Cohesion: 0.06
Nodes (63): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+55 more)

### Community 203 - "test_reference_note_context.py"
Cohesion: 0.09
Nodes (45): ContextReport, estimate_tokens(), _log(), FollowUpGap, The one clear gap a follow-up targets. Closed, so the write call gets app data,…, default_strategy(), everything(), fingerprint() (+37 more)

### Community 207 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 212 - "test_write.py"
Cohesion: 0.23
Nodes (20): ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., build(), call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run() (+12 more)

### Community 220 - "LLMError"
Cohesion: 0.04
Nodes (104): LLMBadResponseError, LLMError, LLMRateLimitError, LLMRequestError, LLMServerError, LLMTimeoutError, Exception, Base for every provider failure. `retryable` marks faults that may pass on… (+96 more)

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

### Community 234 - "types.py"
Cohesion: 0.18
Nodes (8): downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, portable_vector(), Column types shared by every module., A fixed-size vector column: pgvector's `vector(size)` on Postgres, a JSON list…, pgvector_sqlalchemy, sqlalchemy_types, TypeEngine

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

### Community 244 - "env_names"
Cohesion: 0.07
Nodes (34): env_names(), The environment variable names a settings group reads: the field's alias, or…, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Settings refactor (grouped, owned by their users), Overview (+26 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "SettingsGroup"
Cohesion: 0.04
Nodes (46): EmbeddingsSettings, GoogleSettings, LangfuseSettings, PromptsSettings, Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, Where routed prompt text comes from: `repo` sends the app/prompts/ files with… (+38 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 249 - "Implementation Plan: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Deviations Found During Implementation, Implementation Plan: SSE Streaming of the Interview Turn (Slice 4), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 250 - "profile_route.py"
Cohesion: 0.19
Nodes (13): delete_profile(), get_profile(), post, ProfileUser, A PDF or Word résumé (multipart part `file`, up to 2 MB and 5 pages) becomes…, The signed-in user's profile; 404 `PROFILE_NOT_FOUND` before the first upload., Remove the signed-in user's profile for good; 204 also when there was none., upload_resume() (+5 more)

### Community 251 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 252 - "RetryPolicy"
Cohesion: 0.03
Nodes (86): Attempted, _Call, _OutOfTime, BaseException, Logger, T, Transport retry rules shared by every vendor client in `ai` (the LLM provider,…, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync… (+78 more)

### Community 253 - "test_tracing_lifespan.py"
Cohesion: 0.20
Nodes (7): fastapi_testclient, The app lifespan runs the prompt check before anything else (prompt-registry…, The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 255 - "Learn: The `app/ai/` package (AI code organised by capability)"
Cohesion: 0.16
Nodes (13): 1. Why it exists, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: The `app/ai/` package (AI code organised by capability), check_ai() (+5 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - ".stream"
Cohesion: 0.36
Nodes (3): ReasoningEffort, Reply, A text reply is streamed word by word; a FakeStream as scripted. An LLMError…

### Community 258 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 259 - "InterviewType"
Cohesion: 0.07
Nodes (63): prompt_registry(), The app's registry, loaded once per process., InterviewType, The feedback rubric file: ground truth for every score, versioned like a prompt., Rubric, The startup prompt check: the registry is consistent, and every routed…, feedback_score_values(), feedback_write_values() (+55 more)

### Community 260 - "EmptyProfileError"
Cohesion: 0.14
Nodes (13): EmptyProfileError, Exception, No skills and no roles: not a résumé we can use (refused as unreadable, nothing…, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me (+5 more)

### Community 261 - "Feature: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal, Non-Functional (+5 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 264 - "feedback_score_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 265 - "Implementation: U3b2 — Retrieval on LangChain"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U3b2 — Retrieval on LangChain, Known Issues, Links (+5 more)

### Community 266 - "Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Eval log (+5 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "AppError"
Cohesion: 0.15
Nodes (24): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+16 more)

### Community 270 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

### Community 271 - "interviews_feedback.py"
Cohesion: 0.09
Nodes (50): build_threads(), _check_lengths(), Evidence, FeedbackThread, _has_markup(), _normalized(), parse_write_reply(), BaseModel (+42 more)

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

### Community 290 - "Implementation Plan: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 291 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 292 - "interviewer_v4.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 293 - "Slices in detail"
Cohesion: 0.15
Nodes (12): AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, Progress, Slices in detail, U0: Baselines, U1: structlog, U4: Prompt templates + Langfuse Prompt Management (+4 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "FakeStream"
Cohesion: 0.12
Nodes (16): Changes Made, Completed Steps, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+8 more)

### Community 296 - "_RoutedChatModel"
Cohesion: 0.33
Nodes (5): Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.06
Nodes (25): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+17 more)

### Community 298 - "main"
Cohesion: 0.10
Nodes (28): render_text(), html_target(), main(), Path, Session, UUID, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order. (+20 more)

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

### Community 303 - "pytest"
Cohesion: 0.10
Nodes (9): pytest, parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions(), fixture, parametrize, An owner with one started 3-question interview; returns (owner, POST response…, started() (+1 more)

### Community 304 - "Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Functional, Goal, Non-Functional, Out of Scope (+4 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.11
Nodes (31): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, anyio_backend(), _Broken, code_of(), fixture (+23 more)

### Community 309 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.07
Nodes (30): LlmSettings, model_validator, Self, load_subgroups(), Any, BaseModel, Path, Self (+22 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "make_synthesizer"
Cohesion: 0.23
Nodes (13): audio(), make_synthesizer(), parametrize, Response, Synthesizer whose HTTP layer is a scripted list of responses (or exceptions),…, test_a_speak_timeout_is_retried_then_raised(), test_an_empty_or_non_audio_200_is_a_bad_response_and_not_retried(), test_any_other_speak_request_failure_is_a_server_error_not_a_crash() (+5 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "setup_logging"
Cohesion: 0.06
Nodes (33): _default_request_id(), _formatter(), _json(), _json_renderer(), _merge_request_fields(), Any, Path, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything… (+25 more)

### Community 315 - "QuestionCategory"
Cohesion: 0.08
Nodes (47): _check_question(), HeaderSplit, InterviewerReply, _normalized(), parse_interviewer_reply(), parse_streamed_reply(), NamedTuple, interviewer_v5's finished question text, checked like a v4 reply. It was… (+39 more)

### Community 316 - "test_prompt_store_context.py"
Cohesion: 0.06
Nodes (50): The labelled text the write call is asked for (the parser reads it back…, build_context_manager(), A main-question write that carries the interview's own data: reference notes…, `prompts` maps a strategy name to a prompt version (the eval runner's --prompt,…, WithInterviewData, Data, What an interviewer write carries beyond the job description; it picks the…, 6. Try it yourself (+42 more)

### Community 317 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.20
Nodes (9): Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 318 - "test_eval_runs.py"
Cohesion: 0.08
Nodes (37): _evaluation(), final_line(), git_commit(), Any, CompletedProcess, Score, Run every case once, in order, as one Langfuse experiment run; whatever the run…, The console's last line: which Langfuse runs to open, or why nothing was… (+29 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "Implementation: Error Handling"
Cohesion: 0.17
Nodes (11): Baseline Failures, Deviations from Plan, Implementation: Error Handling, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 322 - "Implementation Plan: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.17
Nodes (11): Architecture & Design, Decisions (grilled with the user), Implementation Plan: Eval runs in Langfuse (scores + datasets), Overview, Plan-defined criteria, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "Feature: Role-Based Access Control (single JWT)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Edge Cases, Feature: Role-Based Access Control (single JWT), Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 325 - "test_retry_budget.py"
Cohesion: 0.11
Nodes (20): as_chain(), ChatChain, BaseChatModel, Ordered `(provider name, chat model)` pairs; the first is the primary., A bare chat model (tests, a single provider) is a chain of one., anyio_backend(), Clock, counting() (+12 more)

### Community 326 - "InterviewerInputs"
Cohesion: 0.13
Nodes (22): InterviewerInputs, Plain values for one interviewer or decide call., How many notes and whether the profile went into this write (numbers only, for…, How an answer turn's inputs are built from the session, and how a question the…, One opted-in start, walked through the code, inputs(), inputs(), assert_redacted() (+14 more)

### Community 327 - "RecordingClient"
Cohesion: 0.11
Nodes (12): anyio, test_other_requests_are_served_while_a_stream_waits_on_the_llm(), stream(), fresh_limiter(), happy(), owner(), fixture, Records the trace, its steps (chains) and the code's checks (guardrails) apart,… (+4 more)

### Community 328 - "Feature: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.18
Nodes (10): Acceptance Criteria, Blockers, Constraints, Feature: SSE Streaming of the Interview Turn (Slice 4), Goal, Non-Functional, Out of Scope, Problem (+2 more)

### Community 329 - "check_core"
Cohesion: 0.20
Nodes (10): Skills Consulted During Implementation, check_core(), _imports(), _imports_of(), <path>: <label> imports <module>" for each import under `package` of a module…, Every `app/core` import of a feature module (`app.modules...`) or of…, (absolute module, imported names) per import statement; relative imports…, test_a_core_file_importing_a_feature_module_is_reported() (+2 more)

### Community 330 - "StreamedTurn"
Cohesion: 0.17
Nodes (10): _next(), parse_sse(), NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, Split a text/event-stream body into (event, data) pairs; returns them and the…, Builds a reply in the exact shape the interviewer LLM must produce., _reply_json() (+2 more)

### Community 331 - "U0 baselines"
Cohesion: 0.22
Nodes (8): Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines, U5a baselines (new retrieval case set; notes vs no notes)

### Community 332 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 333 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 334 - "note_parsing.py"
Cohesion: 0.23
Nodes (8): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), `parse_note` and `load_corpus` with the real section splitter, for tests that…

### Community 335 - "test_keyterms.py"
Cohesion: 0.47
Nodes (5): parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text()

### Community 336 - "experiments"
Cohesion: 0.50
Nodes (4): case(), experiments(), fixture, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…

### Community 337 - "Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 8. Check your understanding, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)

### Community 338 - "Implementation: Langfuse Tracing"
Cohesion: 0.17
Nodes (11): Baseline Failures, Commit message suggestion, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 339 - "test_llm_fixture.py"
Cohesion: 0.33
Nodes (9): _ask(), parametrize, The `llm` fixture (U3b1): the chat model the app gets serves every task,…, _streamed(), test_a_scripted_error_reaches_the_chat_model_caller_unchanged(), test_one_write_script_serves_blocking_and_streamed_calls_in_order(), test_the_chat_model_routes_by_system_prompt(), test_the_summary_goes_to_its_own_chat_fake() (+1 more)

### Community 340 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 341 - "GoogleEmbedder"
Cohesion: 0.03
Nodes (112): Embedder, EmbeddingKind, EmbeddingResult, EmbeddingSizeError, BaseModel, Protocol, StrEnum, The embedding contract features code against, separate from the chat model. An… (+104 more)

### Community 344 - "SafeFetcher"
Cohesion: 0.07
Nodes (22): is_public_address(), Scheme, credentials, port and every resolved address. Returns the address to…, One hop: a page, or the redirect's Location to check next., True only for a globally routable unicast address., SafeFetcher, get_page_fetcher(), Tests swap in a fetcher with a fake resolver and transport: no network., Client (+14 more)

### Community 347 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 348 - "interviews/conftest.py"
Cohesion: 0.06
Nodes (68): get_chat_model(), get_synthesizer(), get_tracer(), get_transcriber(), ChatModel, Request, Request dependencies for the AI services every feature shares, built once at…, The provider chain, built once at startup (app lifespan). Tests override this… (+60 more)

### Community 354 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 361 - "Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.22
Nodes (8): Blockers & Resolutions, Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Trade-offs & Rationale

### Community 362 - "ProviderChatModel"
Cohesion: 0.29
Nodes (8): _message(), ProviderChatModel, AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult, `route` is one provider, or a function from the call's system prompt to the…

### Community 363 - "check_sdks"
Cohesion: 0.28
Nodes (9): Review, check_sdks(), _is_llm_library(), parametrize, Every import of LangChain or a vendor SDK in an `app/` file outside `app/ai/`…, test_a_feature_folder_importing_langchain_or_a_vendor_sdk_is_reported(), test_app_ai_and_a_feature_ai_folder_at_any_depth_may_import_langchain_and_vendor_sdks(), test_app_outside_ai_may_not_import_langchain_either() (+1 more)

### Community 364 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

### Community 365 - "Implementation Plan: U3a LangChain foundation + first chains"
Cohesion: 0.25
Nodes (7): Blockers & Resolutions, Implementation Plan: U3a LangChain foundation + first chains, Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation, Testing Strategy

### Community 366 - "U3c (provider chain, question bank removed, old layer deleted) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U3c (provider chain, question bank removed, old layer deleted) vs. the baseline

### Community 367 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 368 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

### Community 369 - "Clock"
Cohesion: 0.33
Nodes (3): anyio_backend(), Clock, fixture

### Community 370 - "_Stt"
Cohesion: 0.33
Nodes (3): The speech-to-text seam of a test: a scripted transcriber and a fresh per-test…, No transcriber configured (DEEPGRAM_API_KEY blank)., _Stt

### Community 371 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Interview Feedback and Scoring (Slice 6) (+7 more)

### Community 372 - "test_user_ids.py"
Cohesion: 0.70
Nodes (4): test_me_returns_the_uuid7_id(), test_registered_user_gets_a_uuid7_id(), test_users_list_ids_are_uuid7_in_creation_order(), _uuid7()

### Community 374 - "SlowFake"
Cohesion: 0.50
Nodes (3): Any, Each call takes `cost` seconds on the test clock (the clock is not a pydantic…, SlowFake

## Knowledge Gaps
- **1332 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1327 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3124 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **62 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `test_langchain_behaviour.py`, `FakeLangfuse`, `interviews_answer_service.py`, `tracing_tracer.py`, `test_summary_evals.py`, `InterviewQuestion`, `interviews_rag_evals.py`, `test_feedback_endpoint.py`, `LLMResult`, `test_profile_extract.py`, `run_retrieval`, `main`, `FakeChatModel`, `hint_for`, `run_name`, `test_prompt_sync.py`, `tracing_chat.py`, `typing`, `interviews_feedback_evals.py`, `stream_chat`, `test_decide.py`, `summarize_job_description`, `run_rag_task`, `interviews_context.py`, `test_prompt_store_context.py`, `test_tracing_routes.py`, `test_eval_runs.py`, `prompts_sync.py`, `Implementation Plan: Eval runs in Langfuse (scores + datasets)`, `InterviewerInputs`, `RecordingClient`, `interviews_feedback_service.py`, `experiments`, `test_write.py`, `GoogleEmbedder`, `FakeProvider`, `test_prompt_store.py`, `interviews_evals.py`, `interviews/conftest.py`, `LLMError`, `fake_reply`, `5. What can go wrong`, `test_feedback_turn.py`, `test_feedback_evals.py`, `Implementation Plan: U3a LangChain foundation + first chains`, `test_generation_eval.py`, `prompt_template`, `KnowledgeRepository`, `RetryPolicy`, `test_tracing_lifespan.py`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **Why does `LLMError` connect `LLMError` to `interviews_answer_service.py`, `tracing_tracer.py`, `AppError`, `interviews_rag_evals.py`, `interviews_voice_service.py`, `LLMResult`, `test_profile_extract.py`, `FakeChatModel`, `Implementation Steps`, `llm`, `tracing_chat.py`, `FakeStream`, `typing`, `stream_chat`, `summarize_job_description`, `test_gateway.py`, `FollowUpAction`, `Level`, `QuestionCategory`, `test_stream_turn.py`, `FakeEmbedder`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `interviews_feedback_service.py`, `test_speech.py`, `GoogleEmbedder`, `FakeProvider`, `interviews_evals.py`, `interviews/conftest.py`, `Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `Interviewer`, `Feature: Langfuse Tracing`, `SettingsGroup`, `FakeSynthesizer`, `RetryPolicy`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Why does `JobRole` connect `JobRole` to `InterviewType`, `interviews_answer_service.py`, `Learn: Adding interview roles (designer, qa, devops)`, `InterviewQuestion`, `interviews_feedback.py`, `Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)`, `interviews_rag_evals.py`, `RetrievalCase`, `interviews_voice_service.py`, `QuestionTurn`, `run_retrieval`, `Implementation Steps`, `interviews_knowledge_utils.py`, `interviews_feedback_evals.py`, `Implementation: Split interviews_dependencies.py by responsibility`, `test_decide.py`, `test_transcribe.py`, `test_context_strategies.py`, `interviews_context.py`, `Level`, `QuestionCategory`, `test_prompt_store_context.py`, `test_stream_turn.py`, `test_retry_budget.py`, `InterviewerInputs`, `interviews_constants.py`, `interviews_feedback_service.py`, `test_reference_note_context.py`, `test_keyterms.py`, `test_write.py`, `interviews_evals.py`, `interviews_posting_summaries.py`, `test_feedback_turn.py`, `KnowledgeRepository`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 56 INFERRED edges - model-reasoned connections that need verification._
- **Are the 30 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Are the 60 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 60 INFERRED edges - model-reasoned connections that need verification._
- **Are the 99 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 99 INFERRED edges - model-reasoned connections that need verification._
# Graph Report - cuewise-be  (2026-12-20)

## Corpus Check
- 840 files · ~955,279 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 18 file(s) not represented in the graph (top: (none) 6, .jsonl 5, .example 1)

## Summary
- 12018 nodes · 33348 edges · 549 communities (477 shown, 72 thin omitted)
- Extraction: 79% EXTRACTED · 21% INFERRED · 0% AMBIGUOUS · INFERRED: 7112 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1cf02948`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- test_generation_arms.py
- test_interview_report.py
- test_ranking_verdict.py
- interviews_model.py
- test_drill_attempts.py
- run_generation
- test_profile_eval_metrics.py
- test_summary_evals.py
- Implementation Plan: AF3 — Format breakdown in feedback
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- interviews_drill_dependencies.py
- test_deepgram.py
- decode_token
- InterviewsRepository
- test_safe_fetch.py
- main
- DeepgramSynthesizer
- cuewise-be
- safe_fetch.py
- LLMError
- test_feedback_endpoint.py
- test_live_turn_service.py
- interviews_route.py
- test_af2_evals.py
- Reset
- Tracer
- test_chat.py
- Implementation: U2 — One tenacity retry policy for the AI call layer
- QuestionType
- interviews_rag_evals.py
- test_note_rubric_warnings.py
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- User
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- run_scenario
- Blind ranking
- test_speech.py
- test_transcribe.py
- test_config.py
- interviews_context.py
- is_repeat_request
- allowed_gaps
- Implementation: U8b2b — Repeat, finish on feedback, measure
- get_logger
- test_context_strategies.py
- test_start_llm.py
- test_job_url.py
- Slices in detail
- interviews_report.py
- interviews_job_url_service.py
- score_json
- test_feedback_contract.py
- Implementation: Context Management for the Interview LLM Calls
- Rules
- prompts_sync.py
- test_format_parts_evals.py
- FakeEmbedder
- summarize_job_description
- test_profile_routes.py
- test_retrieval_case_set.py
- test_live_summary.py
- Implementation Plan: U1 structlog (structured JSON logs)
- interviews_answer_controller.py
- EvalCase
- test_guards.py
- test_live_token.py
- .routes
- Implementation: Résumé upload and candidate profile (Slice 8c)
- test_evals.py
- Band
- load_registry
- test_feedback_evals.py
- FakeProvider
- plan_questions
- test_chat_contract.py
- topic_order_verdicts
- test_follow_ups.py
- Project
- ContextManager
- test_agent_call.py
- ai_dependencies.py
- test_prompt_store.py
- test_job_url_utils.py
- Cuewise BE — Project Instructions
- test_settings_base.py
- Langfuse Observability
- test_knowledge_ingest_cli.py
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- interviews_format_parts_evals.py
- KnowledgeRepository
- check_prompts
- Implementation: Résumé-aware interview (Slice 8d)
- profile_resume_files.py
- test_feedback_mark.py
- get_current_user
- test_create_interview.py
- Implementation: Follow-up Questions (decide / write split)
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- AppError
- AnswerIn
- Learn: marking format parts (AF0 spike)
- Langfuse
- Implementation: Live call in the interview room's UI
- merge_note_rankings
- RequestContextMiddleware
- The fundamentals
- Langfuse Implementation Notes
- Slices in detail
- test_rag_evals.py
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- test_retry_budget.py
- interviews_report_render.py
- FormatPart
- setup_logging
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Implementation: C2 — Custom Interviewer page
- test_drill_guards.py
- Judge Calibration
- profile_resume_utils.py
- run
- Blind ranking
- InterviewerInputs
- Prompt Engineering
- Implementation: C1 — Custom interviews in the backend
- Langfuse Implementation Notes
- parse_note
- test_profile_redaction.py
- Feature: Context Management for the Interview LLM Calls
- interviews_job_url_utils.py
- Langfuse v4 project migration
- Judge Calibration
- profile_dependencies.py
- test_prompt_sync.py
- Prompt Engineering
- test_profile_read_resume.py
- interviews_retrieve.py
- Implementation: Agentic Workflow v2
- Implementation: U8a — LiveKit spike
- test_start_reference_notes.py
- read_resume
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- CandidateProfileRow
- Implementation: Settings refactor (grouped, owned by their users)
- Implementation: Three New Interview Roles (designer, qa, devops)
- Implementation Plan: U8c3 — Fallback to the old voice flow
- Feature: U8c3 — Fallback to the old voice flow
- Implementation Plan: U8f — Live call screen
- 5. What can go wrong
- Implementation: LLM as the Interviewer (it asks the questions)
- exception_handlers.py
- interviews_feedback_service.py
- test_custom_interview.py
- test_type_evals.py
- .acall
- test_feedback_format_breakdown.py
- RetryPolicy
- test_realtime_livekit.py
- Blind ranking
- CandidateProfile
- Feature: U1 structlog (structured JSON logs)
- Implementation Plan: Job URL (Slice 8b)
- Feature: AF3 — Format breakdown in feedback
- Implementation Steps
- Feature: AF0 — Spike: marking format parts
- Feature: SSE Streaming of the Interview Turn (Slice 4)
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: U8c1 — Turn-taking and timing
- Implementation: AF3 — Format breakdown in feedback
- test_chat_stream.py
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- Platform and DevOps practice
- EmbeddingKind
- Implementation: T1 — Time-based interviews
- test_request_context.py
- users_utils.py
- Implementation: AF4a — Drill in the backend
- Feature: U8c2 — Barge-in
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- Implementation: U8b2a — The agent runs a saved interview
- Implementation: U8b1 — Live token route
- Feature: U8b2b — Repeat, finish on feedback, measure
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
- Implementation: Drill page (AF4b)
- Communication and priorities
- Engineering habits
- Senior judgement
- Feature: Langfuse Tracing
- Design fundamentals
- DevOps fundamentals
- Test strategy and quality leadership
- Quality assurance basics
- Writing a knowledge-base note (guide)
- Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- InterviewCall
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Implementation: AF2 — Rubric v2 and follow-up gaps per type
- Feature: Live call in the interview room's UI
- Feature: U5n — Make the notes help
- test_tracing.py
- Feature: U8f — Live call screen
- owned_session
- test_layers.py
- Feature: Job URL (Slice 8b)
- total
- Implementation: AFP1 Drill in the live call
- test_stream_turn.py
- Implementation: U4 Prompt Registry
- Implementation Plan: AF1 — Question types and the planned mix
- feedback_score_v1.md
- Feature: AF3a — Format hint while answering
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- llm
- Feature: T1 — Time-based interviews
- test_log_context.py
- test_chat_stream_live.py
- test_ai_config.py
- Learn: Agentic workflow patterns (reflection, tool use, bounded autonomy)
- Implementation Plan: Agentic Workflow v2
- interviewer_v2.md
- interviewer_v3.md
- Blind ranking
- Langfuse Observability
- interviewer_v4.md
- Implementation: Langfuse experiments for the interviews evals
- interviewer_v5.md
- Feature: AI module restructure (`app/ai/` by capability)
- test_live_caller.py
- Implementation Plan: U4 Prompt Registry
- InvalidReplyError
- to_llm_error
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- Implementation: Prompt Registry
- Implementation: U3b1 Interview calls on LangChain
- RetrievalService
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- test_question_types.py
- interviewer_v7_json.md
- Implementation Steps
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- test_drill_next.py
- test_posting_summaries.py
- ChatTrace
- Implementation Plan: Drill page (AF4b)
- job_description_summary_v1.md
- job_description_summary_v2.md
- test_generation_eval.py
- test_format_parts.py
- Feature: LLM as the Interviewer (it asks the questions)
- Implementation: U1 structlog (structured JSON logs)
- test_answer_with_profile.py
- Setup complete-behavioral-junior+resume
- test_start_with_profile.py
- Setup long-job-description-frontend-junior
- Implementation Plan: C2 — Custom Interviewer page
- Feature: C2 — Custom Interviewer page
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- build_embedder
- Learn: rubric v2 and follow-up gaps per question type (AF2)
- test_answer_stream.py
- Setup neither-devops-mid
- Setup notes-designer-mid
- Implementation: Eval runs in Langfuse (scores + datasets)
- QuestionCategory
- app_logs
- Implementation: Layered Modules (route -> controller -> service -> repository)
- test_get_interview.py
- Learn: the fallback to the old voice flow (U8c3)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- test_shipped_corpus.py
- Setup strong-backend-mid
- GoogleEmbedder
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- ErrorResponse
- Interview Modes Roadmap (Cuewise)
- Role
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- Langfuse
- interviewer_v10.md
- interviewer_v9.md
- Implementation: U8c3 — Fallback to the old voice flow
- Learn: Turn-taking and timing in a live voice interview (U8c1)
- ReadableRenderer
- .with_structured_output
- U5n: notes per input case vs the notes-on baseline
- scrub_contacts
- Learn: the live call screen (U8f)
- Feature: C3 — Feedback on custom interviews
- Feature: Drill page (AF4b)
- U5d: topic order per input case vs U5n's shipped prompts
- Implementation: AI module restructure
- Implementation: AF3a — Format hint while answering
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- test_drill_create.py
- Feature: AFP1 Drill in the live call
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation Plan: Live call in the interview room's UI
- InterviewSession
- feedback_score_v4.md
- Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)
- ai_config.py
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- LLMTimeoutError
- interviews/conftest.py
- interviewer_v13_json.md
- Feature: Langfuse experiments for the interviews evals
- follow_up_decision_v2.md
- Implementation Plan: U8b2b — Repeat, finish on feedback, measure
- InterviewCreateIn
- Implementation: Split interviews_dependencies.py by responsibility
- RubricEntry
- interviews_agent_main.py
- Learn: counting barge-in (a candidate cutting a question short)
- Settings
- failed
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- test_answer_interview.py
- Learn: Adding interview roles (designer, qa, devops)
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- Implementation Plan: Follow-up Questions (decide / write split)
- Learn: one room UI for Join now and Join live
- Learn: feedback for custom interviews (C3)
- Feature: U8c1 — Turn-taking and timing
- Learn: Context management (what to send, and what it costs)
- Feature: U8b1 — Live token route
- Implementation Plan: T1 — Time-based interviews
- main
- interviews_constants.py
- Round 1 (prompts v14-v16)
- Implementation: C3 — Feedback on custom interviews
- test_tracing_routes.py
- interviews_controller.py
- fakes_clients.py
- build_usage_report
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- pytest
- run_summary
- Feature: AF1 — Question types and the planned mix
- Feature: Résumé-aware interview (Slice 8d)
- AF3 (format breakdown in feedback) vs. the AF0 bars and the baselines
- livekit_protocol_room
- Implementation: U8c2 — Barge-in
- Langfuse CI/CD
- format_parts_v1.md
- quote_problem
- Langfuse CI/CD
- Implementation Plan: U8a — LiveKit spike
- main
- test_answer_llm.py
- Embedder
- Feature: Layered Modules (route -> controller -> service -> repository)
- Feature: U5d — Focus the questions
- Implementation: U3b2 — Retrieval on LangChain
- Learn: the Custom Interviewer page (C2)
- FakeChatModel
- StreamedTurn
- test_transcript.py
- note_parsing.py
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- Feature: U3a LangChain foundation + first chains
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- Implementation Plan: Split interviews_dependencies.py by responsibility
- C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline
- live_caller.py
- Learn: Format hint while answering (AF3a)
- feedback_score_v3.md
- feedback_write_v2.md
- Learnings: U5n — Make the notes help
- main.py
- .validate
- Implementation Plan: Résumé-aware interview (Slice 8d)
- Learn: custom interviews in the backend (C1)
- types.py
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- Feature: AF2 — Rubric v2 and follow-up gaps per type
- Learn: time-based interviews (T1)
- _RoutedChatModel
- Implementation Plan: Langfuse Tracing
- Learn: LangChain as the call layer, one task at a time (U3a)
- Implementation Plan: U8b1 — Live token route
- Call
- test_list_users.py
- Learn: Splitting the interviews dependency wiring
- Implementation Plan: AF4a — Drill in the backend
- Feature: C1 — Custom interviews in the backend
- interviewer_v14.md
- interviewer_v14_json.md
- interviewer_v15.md
- interviewer_v15_json.md
- interviewer_v16.md
- interviewer_v16_json.md
- interviewer_v17.md
- interviewer_v17_json.md
- interviewer_v18.md
- interviewer_v18_json.md
- interviewer_v19.md
- interviewer_v19_json.md
- profile_extract_v1.md
- Feature: Prompt Registry (one place for prompt versions and routing)
- Learn: Résumé-aware interview (Slice 8d)
- experiments
- Feature: U8b2a — The agent runs a saved interview
- AppLogs
- sortable
- Web
- started_ids
- test_llm_fixture.py
- Learn: a drill in the live voice call (AFP1)
- custom
- Implementation Plan: C1 — Custom interviews in the backend
- Implementation Plan: C3 — Feedback on custom interviews
- AgentAudio
- test_typed_decide.py
- InterviewState
- interviews_live_turn_service.py
- Learn: Prompt registry (one place for prompt versions and routing)
- Learn: Résumé upload and the candidate profile (Slice 8c)
- Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted
- Learn: the interviewer agent that runs a saved interview (U8b2a)
- LogCapture
- Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)
- Mic
- read_wav
- test_me.py
- RateLimitedError
- U2 (tenacity) vs. the U0 baseline
- U3b2 (retrieval on LangChain) vs. the baseline
- .complete
- Findings
- _context_app
- pause_for
- test_the_embedder_makes_at_most_its_retries_plus_one_calls
- Functional

## God Nodes (most connected - your core abstractions)
1. `FakeChatModel` - 228 edges
2. `Tracer` - 204 edges
3. `QuestionType` - 190 edges
4. `User` - 169 edges
5. `JobRole` - 162 edges
6. `FakeProvider` - 162 edges
7. `InterviewType` - 149 edges
8. `LLMError` - 147 edges
9. `Level` - 144 edges
10. `InterviewSession` - 141 edges

## Surprising Connections (you probably didn't know these)
- `Final results (2026-11-29)` --references--> `LlmSettings`  [INFERRED]
  docs/features/config-refactor/task.md → app/ai/ai_config.py
- `Edge Cases` --references--> `get_chat_model()`  [INFERRED]
  docs/features/ai-module-restructure/spec.md → app/ai/ai_dependencies.py
- `6. Try it yourself` --references--> `get_tracer()`  [INFERRED]
  docs/features/split-interviews-dependencies/learnings.md → app/ai/ai_dependencies.py
- `6. Try it yourself` --references--> `EmbeddingSizeError`  [INFERRED]
  docs/features/u3b2-retrieval/learnings.md → app/ai/embeddings/embeddings_contract.py
- `Acceptance Criteria` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py

## Import Cycles
- None detected.

## Communities (549 total, 72 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.09
Nodes (42): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, langchain_google_genai, _Flaky, _gemini(), Any (+34 more)

### Community 1 - "LLMServerError"
Cohesion: 0.11
Nodes (53): anyio_lowlevel, LLMServerError, 5xx or a dropped connection: the provider's side failed., parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is…, Any (+45 more)

### Community 2 - "test_generation_arms.py"
Cohesion: 0.10
Nodes (51): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, AlignedEmbedder, backend_notes(), notes_of(), fixture, parametrize, The generation eval's arms D and E (resume-aware-interview Step 9a; seam S5).… (+43 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.12
Nodes (58): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http() (+50 more)

### Community 4 - "test_ranking_verdict.py"
Cohesion: 0.10
Nodes (45): group_verdicts(), GroupVariety, _post_judgements(), _print_group_verdicts(), ranking_verdict(), RankingReport, A U5n sheet: the verdict and topic variety of each input case, from the run's…, Read your filled-in sheet, print how often each arm ranked first, then post… (+37 more)

### Community 5 - "interviews_model.py"
Cohesion: 0.04
Nodes (59): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin, Base (+51 more)

### Community 6 - "test_drill_attempts.py"
Cohesion: 0.08
Nodes (41): InterviewDrillAttempt, AF4a: one answer to a drill question, marked at once. A drill allows several…, Save one attempt, only if the drill is still in progress on the question it was…, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself (+33 more)

### Community 7 - "run_generation"
Cohesion: 0.03
Nodes (96): _evaluation(), final_line(), git_commit(), Any, CompletedProcess, Score, Run every case once, in order, as one Langfuse experiment run; whatever the run…, The console's last line: which Langfuse runs to open, or why nothing was… (+88 more)

### Community 8 - "test_profile_eval_metrics.py"
Cohesion: 0.05
Nodes (77): notes_fingerprint(), A short id for the ingested notes: changes when any note changes, not when the…, ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, injection_ignored() (+69 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.11
Nodes (32): Check, check_summary(), _has_fact(), load_summary_cases(), BaseModel, model_validator, Path, Self (+24 more)

### Community 10 - "Implementation Plan: AF3 — Format breakdown in feedback"
Cohesion: 0.17
Nodes (11): Approaches Considered, Blockers & Resolutions, Implementation Plan: AF3 — Format breakdown in feedback, Overview, Plan Review, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.17
Nodes (22): answered(), history(), ids_of(), parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, test_a_column_sorts_by_its_stored_value_with_ties_newest_first(), test_an_item_has_only_the_table_fields(), test_an_unknown_sort_is_422() (+14 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "interviews_drill_dependencies.py"
Cohesion: 0.09
Nodes (50): get_chat_model(), get_tracer(), get_transcriber(), ChatModel, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); a disabled tracer when the lifespan…, Built once at startup (app lifespan); None when no Deepgram key is configured…, get_db() (+42 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.10
Nodes (39): anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+31 more)

### Community 16 - "decode_token"
Cohesion: 0.08
Nodes (43): TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, create_token(), decode_token(), Any, UUID (+35 more)

### Community 17 - "InterviewsRepository"
Cohesion: 0.06
Nodes (26): _history_filter(), _history_order(), InterviewsRepository, Any, datetime, UUID, Reload rows a commit expired, so reading their fields later needs no database…, A page of the user's sessions in the requested order, each with the main-… (+18 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (42): FetchedPage, Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request (+34 more)

### Community 19 - "main"
Cohesion: 0.06
Nodes (32): AbstractContextManager, Generation, Any, TraceLabels, The stream was closed before it finished (client left, or the turn's deadline…, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, The Langfuse SDK client, for tooling in `ai` that manages prompts (the sync… (+24 more)

### Community 20 - "DeepgramSynthesizer"
Cohesion: 0.07
Nodes (43): _google_chat_model(), BaseChatModel, Attempted, What one call returned, plus how many attempts and how long it took (for the…, _DeepgramAdapter, T, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer() (+35 more)

### Community 26 - "safe_fetch.py"
Cohesion: 0.08
Nodes (20): _decode(), FetchError, is_public_address(), BaseTransport, Exception, Fetch a web page whose address a user chose, without letting that user reach…, Header charset, else a <meta> charset, else UTF-8; never raises (bad bytes…, True only for a globally routable unicast address. (+12 more)

### Community 27 - "LLMError"
Cohesion: 0.02
Nodes (205): anyio, anyio_from_thread, EmbeddingSizeError, The embedding contract features code against, separate from the chat model. An…, A vector of another length than configured. Vectors of different sizes can't be…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, pacer(), What every eval task moved onto Langfuse experiments shares (langfuse-… (+197 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.07
Nodes (82): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, The first claim of an interview's feedback. False when another request inserted…, Known Issues, 1. Why it exists, 2. What it is (+74 more)

### Community 29 - "test_live_turn_service.py"
Cohesion: 0.08
Nodes (74): Acknowledge, CallRefused, The agent can't run this room. `reason`: `bad_room`, `not_found` or…, Spoken at once when an answer is submitted; never saved., 5. What can go wrong, parts_reply(), A marking reply (AF3's format-parts shape) claiming `present` parts with a…, test_a_drill_in_progress_can_be_resumed() (+66 more)

### Community 30 - "interviews_route.py"
Cohesion: 0.06
Nodes (77): alias, AnswerControllerDep, ForbiddenError, Permission, permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role (+69 more)

### Community 31 - "test_af2_evals.py"
Cohesion: 0.12
Nodes (28): cases_for_task(), check_decision(), decide_versions(), joined_versions(), The cases a task runs. decide: the labelled ones. write: every case but the…, One label for the prompt versions a mixed run used: `follow_up_decision_v1+v2`., The decide prompt versions of these cases, each through the app's own variant…, The decide reply against the case's label; the injection check reads the raw… (+20 more)

### Community 32 - "Reset"
Cohesion: 0.13
Nodes (33): Delta, The next chunk of the question being written (shown as it arrives)., The question text streamed so far is taken back: that draft failed, another one…, Reset, _frame(), AnswerEvent, NamedTuple, The stream's terminal error: a stable code and a generic message (details are… (+25 more)

### Community 33 - "Tracer"
Cohesion: 0.06
Nodes (35): Send what is still buffered, then stop the background exporter. Called once at…, Tracer, ChatModel, ChatModel, Approaches Considered, Blockers & Resolutions, Implementation Plan: U3a LangChain foundation + first chains, Overview (+27 more)

### Community 34 - "test_chat.py"
Cohesion: 0.07
Nodes (61): NamedTuple, A structured call's outcome: the parsed object, or None with `error` saying why…, Structured, 5. What can go wrong, 5. What can go wrong, call(), chain(), anyio (+53 more)

### Community 35 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.11
Nodes (18): wait(), 7. What surprised me, Eval log, 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log (+10 more)

### Community 36 - "QuestionType"
Cohesion: 0.22
Nodes (25): parse_format_parts_reply(), QuestionType, 5. What can go wrong, Check results, build(), parametrize, test_a_fake_closing_tag_in_the_answer_is_neutralized(), test_a_pinned_version_is_the_one_sent() (+17 more)

### Community 37 - "interviews_rag_evals.py"
Cohesion: 0.07
Nodes (49): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, ArmSummary, _check_verdict(), Gap, _group_verdict(), _grouped_for(), GroupedSetup (+41 more)

### Community 38 - "test_note_rubric_warnings.py"
Cohesion: 0.25
Nodes (13): header(), parametrize, Rubric checks at ingest (U5d step 1; AC1, EC1-EC3): a section judges an answer…, test_a_section_with_one_strong_and_one_weak_answer_has_no_warning(), test_each_problem_is_its_own_warning_and_the_section_is_still_ingested(), test_lowercase_words_in_a_sentence_are_not_answers(), test_neither_strong_nor_weak_is_one_warning_naming_both(), test_no_strong_answer_is_one_warning() (+5 more)

### Community 39 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.22
Nodes (8): Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy, Trade-offs & Rationale

### Community 40 - "User"
Cohesion: 0.07
Nodes (43): InvalidCredentialsError, hash_password(), verify_password(), AuthController, Request -> service call, domain result -> response schema., get_controller(), User, AuthRepository (+35 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "run_scenario"
Cohesion: 0.20
Nodes (9): Clip, run_scenario(), _Agent, _Mic, Stands in for the microphone: nothing is played or waited for, only counted., Speaks (is loud) once the mic has said `after` clips., test_an_agent_that_never_answers_has_no_delay(), test_an_agent_that_speaks_during_the_pause_is_early() (+1 more)

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "test_speech.py"
Cohesion: 0.08
Nodes (29): 5. What can go wrong, Review, test_any_other_speak_request_failure_is_a_server_error_not_a_crash(), test_every_configurable_encoding_has_a_media_type(), test_a_transcription_fills_every_result_field(), test_a_vendor_failure_is_an_llm_error_with_its_attempts(), answered(), assert_hidden() (+21 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.15
Nodes (19): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, subprocess, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development() (+11 more)

### Community 48 - "interviews_context.py"
Cohesion: 0.02
Nodes (168): ChatMessage, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, BuiltContext, NamedTuple, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, PromptStore (+160 more)

### Community 49 - "is_repeat_request"
Cohesion: 0.10
Nodes (39): Interrupt what is playing now and anything queued behind it (LiveKit's…, DrillReply, AFP1: what a short spoken reply means after a drill answer (see…, classify_drill_reply(), is_repeat_request(), _plain_words(), Lowercase, punctuation (apostrophes too) removed, single spaces: "Didn’t catch…, A short text holding a listed repeat phrase as whole words asks to hear the… (+31 more)

### Community 50 - "allowed_gaps"
Cohesion: 0.17
Nodes (20): allowed_gaps(), The gaps a follow-up on this question may name. None (an untyped question)…, decision(), parametrize, AF2: the decide parser accepts only the gaps the question's type may name., reason_of(), test_a_gap_of_the_questions_type_is_accepted(), test_a_situation_or_result_gap_on_a_hypothetical_or_opinion_is_invalid() (+12 more)

### Community 51 - "Implementation: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.12
Nodes (15): 1. Repeat phrases and the repeat check, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8b2b — Repeat, finish on feedback, measure (+7 more)

### Community 52 - "get_logger"
Cohesion: 0.15
Nodes (21): BaseTransport, get_logger(), Logger, AsyncBaseTransport, 5. What can go wrong, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on…, test_a_key_that_only_contains_a_sensitive_word_is_kept() (+13 more)

### Community 53 - "test_context_strategies.py"
Cohesion: 0.06
Nodes (82): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split) (+74 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.18
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.14
Nodes (37): 5. What can go wrong, fail(), error(), import_url(), _post(), long_posting(), page(), paste() (+29 more)

### Community 56 - "Slices in detail"
Cohesion: 0.15
Nodes (12): AF0: Spike: marking format parts, AF1: Question types and the planned mix, AF4: Drill mode, AF4b: Drill page, AFP2: Progress per format, After the MVP, Build order, Interview Answer Formats Roadmap (Cuewise) (+4 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.09
Nodes (52): analyze_interview(), analyze_rollup(), _answer_growth(), _avg(), Bundle, _call_table(), Checks, bad_parent() (+44 more)

### Community 58 - "interviews_job_url_service.py"
Cohesion: 0.09
Nodes (46): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError (+38 more)

### Community 59 - "score_json"
Cohesion: 0.23
Nodes (13): Uses up the budget on its first call, so a retry would start with less than…, score(), score_json(), SlowFirstCall, test_a_cut_off_reply_is_truncated_even_if_it_parses(), test_a_reply_that_breaks_the_schema_is_retried(), test_a_schema_valid_reply_with_a_made_up_quote_is_rejected_by_the_parser(), test_a_transport_error_is_retried_by_the_call_layer_then_fails() (+5 more)

### Community 60 - "test_feedback_contract.py"
Cohesion: 0.06
Nodes (67): parse_score_reply(), The score call's closed JSON, checked against the interview it scored. Raises…, Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Failures (+59 more)

### Community 61 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.09
Nodes (31): PromptEntry, PromptRegistry, The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), PromptSource, check(), main(), promote() (+23 more)

### Community 64 - "test_format_parts_evals.py"
Cohesion: 0.08
Nodes (63): FormatPartsOutcome, NamedTuple, What one marking call gave: the checked result (None when no attempt gave a…, FormatPartsResult, ModelFormatParts, The format-parts call's reply (format_parts_v1): every part of the question's…, Branch, load_format_parts_cases() (+55 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.10
Nodes (50): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, competencies() (+42 more)

### Community 66 - "summarize_job_description"
Cohesion: 0.07
Nodes (42): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), clean_profile(), ModelProfile, A schema-valid reply made safe to store: trimmed and cut to the caps, blanks…, RawProfile, 7. What surprised me (+34 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.06
Nodes (92): Each active note's roles and levels, by note key: who can be given it (the eval…, CaseKind, StrEnum, case_set_problems(), ExtraSetup, _label_problems(), load_gaps(), load_postings() (+84 more)

### Community 69 - "test_live_summary.py"
Cohesion: 0.09
Nodes (51): _counts(), _left_out_reason(), lines_since(), LiveSummary, LiveUsage, main(), _models(), _ms() (+43 more)

### Community 70 - "Implementation Plan: U1 structlog (structured JSON logs)"
Cohesion: 0.18
Nodes (10): Approaches Considered, Blockers & Resolutions, Implementation Plan: U1 structlog (structured JSON logs), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 71 - "interviews_answer_controller.py"
Cohesion: 0.10
Nodes (32): current_request_id(), The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent, answer_out(), _error_event(), _event(), BaseModel, Answer turns: request -> AnswerService, domain result -> AnswerOut, and the… (+24 more)

### Community 72 - "EvalCase"
Cohesion: 0.13
Nodes (27): _add_usage(), _case_inputs(), CaseResult, Check, check_reply(), check_streamed_reply(), EvalCase, _print_case() (+19 more)

### Community 73 - "test_guards.py"
Cohesion: 0.08
Nodes (31): health_check(), CurrentUserDep, raise_conflict(), raise_crash(), raise_db_down(), raise_expired(), raise_integrity(), admin_role() (+23 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.05
Nodes (35): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+27 more)

### Community 75 - ".routes"
Cohesion: 0.07
Nodes (29): Every (path, variant) pair, variant None for a single route., Commit suggestions, Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal (+21 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues (+8 more)

### Community 77 - "test_evals.py"
Cohesion: 0.11
Nodes (47): load_cases(), Path, 5. What can go wrong, Deviations from Plan, decision(), hints_of(), labelled_cases(), last_line() (+39 more)

### Community 78 - "Band"
Cohesion: 0.29
Nodes (4): Band, _band_check(), model_validator, Self

### Community 79 - "load_registry"
Cohesion: 0.12
Nodes (31): load_registry(), Path, StrEnum, _read(), Status, _entry(), ok(), fixture (+23 more)

### Community 80 - "test_feedback_evals.py"
Cohesion: 0.05
Nodes (91): check_feedback(), criterion_spread(), feedback_dataset_items(), feedback_hints_for(), feedback_run_scores(), feedback_scores_for(), feedback_trace_output(), FeedbackCaseResult (+83 more)

### Community 81 - "FakeProvider"
Cohesion: 0.10
Nodes (49): FakeProvider, script_parts(), console_number(), long_case(), main(), noted(), parametrize, reply() (+41 more)

### Community 82 - "plan_questions"
Cohesion: 0.16
Nodes (23): plan_questions(), UUID, One entry per main question. Shuffled blocks that hold every allowed type once…, Functional, Non-Functional, Requirements, 4. How it works, AF4a: Drill in the backend (+15 more)

### Community 83 - "test_chat_contract.py"
Cohesion: 0.09
Nodes (34): GoogleSettings, Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones…, Build, StreamOutcome, _collect(), _fake(), _fake_stream() (+26 more)

### Community 84 - "topic_order_verdicts"
Cohesion: 0.05
Nodes (48): _arm_pins(), _pinned_context(), PinnedPrompts, Versions an arm pins on the stream route's variants; None leaves a variant on…, The versions an arm pins; None sends what the registry routes., U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), Why a section can't serve as a rubric. Judging an answer needs one Strong and… (+40 more)

### Community 85 - "test_follow_ups.py"
Cohesion: 0.15
Nodes (24): question_count_for_minutes(), Main questions that fit `minutes` at `rate` minutes each (a main question and…, Deviations from Plan, answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows() (+16 more)

### Community 86 - "Project"
Cohesion: 0.20
Nodes (21): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, Testing Strategy, test_a_profile_start_embeds_both_queries_in_one_call_and_notes_outlive_a_profile_delete() (+13 more)

### Community 87 - "ContextManager"
Cohesion: 0.06
Nodes (80): ContextManager, ContextReport, estimate_tokens(), _log(), Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy (+72 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.05
Nodes (95): The turn is saved: the saved reaction and the next question, or on completion…, SpeakAfterSave, 5. What can go wrong, 5. What can go wrong, 7. What surprised me, FakeRoom, FakeSleep, A `sleep` that only returns when the test advances time past its deadline. (+87 more)

### Community 89 - "ai_dependencies.py"
Cohesion: 0.08
Nodes (44): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_agent_dispatcher(), get_prompt_store(), get_room_token_issuer(), get_synthesizer(), Request, Request dependencies for the AI services every feature shares, built once at… (+36 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.14
Nodes (31): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+23 more)

### Community 91 - "test_job_url_utils.py"
Cohesion: 0.12
Nodes (37): extract_job_text(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, At most `limit` characters, cut at the last whitespace so no word is split;…, truncate_on_word(), jsonld(), page() (+29 more)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 93 - "test_settings_base.py"
Cohesion: 0.06
Nodes (62): check_env_file(), env_names(), load_subgroups(), Any, BaseModel, BaseSettings, Path, Self (+54 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "test_knowledge_ingest_cli.py"
Cohesion: 0.30
Nodes (13): main(), _parser(), ArgumentParser, ingest(), Path, The ingest command: python -m…, test_a_failure_partway_names_the_chunk_and_exits_1(), test_a_section_without_a_weak_answer_is_a_warning_and_still_ingests() (+5 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.15
Nodes (31): _embed(), ingest_corpus(), IngestCounts, IngestError, Exception, NamedTuple, Ingestion stopped; the message names the chunk (or the setting) and the reason,…, embedding_text() (+23 more)

### Community 98 - "interviews_format_parts_evals.py"
Cohesion: 0.08
Nodes (47): CaseRun, CaseScore, _dataset_item(), format_parts_run_scores(), format_parts_scores_for(), FormatPartsCase, load_cases(), load_thread_cases() (+39 more)

### Community 99 - "KnowledgeRepository"
Cohesion: 0.09
Nodes (22): KnowledgeRepository, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, _message(), ProviderChatModel, AIMessage, Any, BaseMessage (+14 more)

### Community 100 - "check_prompts"
Cohesion: 0.14
Nodes (27): check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 5. What can go wrong, Known Issues, Skills Consulted During Implementation (+19 more)

### Community 101 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 102 - "profile_resume_files.py"
Cohesion: 0.12
Nodes (25): _content(), _escape(), _fill(), Image, make_docx(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, A copy of a zip (a DOCX) with parts added or replaced: macros, embedded… (+17 more)

### Community 103 - "test_feedback_mark.py"
Cohesion: 0.21
Nodes (20): 5. What can go wrong, _ByQuestion, Clock, generator(), mark(), AF3 step 5: `FeedbackGenerator.mark` marks each typed thread that has an…, Replies by the question in the prompt, and records the thread each call ran on., reply() (+12 more)

### Community 104 - "get_current_user"
Cohesion: 0.07
Nodes (29): get_current_user(), Depends, Route guard: the caller's DB role must be one of `roles`. Use for coarse gates…, require_roles(), AuthServiceDep, bearer_scheme, Affected Files & Patterns, Architecture & Design (+21 more)

### Community 105 - "test_create_interview.py"
Cohesion: 0.14
Nodes (26): 5. What can go wrong, 5. What can go wrong, parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview() (+18 more)

### Community 106 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.10
Nodes (28): Call, group_requests(), _int(), _json_event(), LogEvent, parse_log(), NamedTuple, Reading the app's own log back: what each request did for an interview, from… (+20 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "AppError"
Cohesion: 0.14
Nodes (25): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+17 more)

### Community 111 - "AnswerIn"
Cohesion: 0.11
Nodes (20): AnswerController, UUID, The checks and reads before the stream opens (sync DB work: the route runs it…, AnswerIn, AnswerOut, Approaches Considered, Acceptance Criteria, Blockers (+12 more)

### Community 112 - "Learn: marking format parts (AF0 spike)"
Cohesion: 0.11
Nodes (17): AF0: can the model mark format parts? Results, Cost, Results per repeat, Setup, The stop rule, What it means for AF3, What was not done, Where the model and the labels disagree (+9 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Implementation: Live call in the interview room's UI"
Cohesion: 0.11
Nodes (18): Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Live call in the interview room's UI (+10 more)

### Community 115 - "merge_note_rankings"
Cohesion: 0.30
Nodes (14): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores., test_a_job_description_fill_note_also_in_the_profile_side_is_kept_once(), test_a_profile_note_the_job_description_already_picked_is_not_repeated() (+6 more)

### Community 116 - "RequestContextMiddleware"
Cohesion: 0.20
Nodes (7): Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, Architecture & Design, Receive, Scope, Send

### Community 117 - "The fundamentals"
Cohesion: 0.05
Nodes (36): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+28 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "Slices in detail"
Cohesion: 0.12
Nodes (15): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, Slices in detail, The rules for this path (+7 more)

### Community 120 - "test_rag_evals.py"
Cohesion: 0.07
Nodes (54): _non_negative_seconds(), _parser(), _positive(), ArgumentParser, build_sheet(), competencies_of(), distractor_outranks(), filter_baseline() (+46 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.14
Nodes (28): corpus(), embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small… (+20 more)

### Community 124 - "test_retry_budget.py"
Cohesion: 0.11
Nodes (18): ChatChain, Ordered `(provider name, chat model)` pairs; the first is the primary., 1. App startup: `main.py`, 2. Building the model: `ai/llm/llm_factory.py`, 8. Back up the stack: validating the reply, 9. The other LangChain pieces (not on the answer path), `ai/llm/llm_chain.py`: the provider chain, LangChain in Cuewise: a walkthrough from `main.py` to the model call (+10 more)

### Community 125 - "interviews_report_render.py"
Cohesion: 0.15
Nodes (28): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+20 more)

### Community 126 - "FormatPart"
Cohesion: 0.09
Nodes (63): AF3: the words the feedback shows for a format breakdown. Fixed text: the model…, FormatPart, LensTip, PartState, StrEnum, VariantHint, _states(), best_attempt() (+55 more)

### Community 127 - "setup_logging"
Cohesion: 0.09
Nodes (22): _formatter(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler, 1. Why it exists, 2. What it is (+14 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "Implementation: C2 — Custom Interviewer page"
Cohesion: 0.10
Nodes (19): Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: C2 — Custom Interviewer page (+11 more)

### Community 131 - "test_drill_guards.py"
Cohesion: 0.14
Nodes (22): code(), complete_drill(), count(), history(), parametrize, AF4a step 7: a drill is refused by the realistic answer and feedback paths…, Answer once per question and move on until the drill is completed., test_a_completed_drills_count_is_the_questions_attempted_not_the_question_count() (+14 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.12
Nodes (30): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship(), _hex_lightness() (+22 more)

### Community 134 - "run"
Cohesion: 0.31
Nodes (13): decision(), outcomes(), run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build(), test_a_reply_that_breaks_the_schema_is_retried(), test_a_schema_valid_reply_the_parser_rejects_is_retried() (+5 more)

### Community 135 - "Blind ranking"
Cohesion: 0.05
Nodes (37): Blind ranking, Setup complete-behavioral-junior, Setup long-job-description-frontend-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid (+29 more)

### Community 136 - "InterviewerInputs"
Cohesion: 0.02
Nodes (203): ConflictError, DrillAnswerNeededError, DrillAttemptsUsedError, DrillSessionError, InterviewerUnavailableError, NotADrillError, ProfileRequiredError, QuestionNotCurrentError (+195 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "Implementation: C1 — Custom interviews in the backend"
Cohesion: 0.11
Nodes (17): Baseline Failures, Completed Steps, Current Step, Debug Log, Final gate results, Implementation: C1 — Custom interviews in the backend, Known Issues, Links (+9 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "parse_note"
Cohesion: 0.06
Nodes (55): _check_hidden(), CorpusError, load_corpus(), parse_note(), pick_filter_notes(), Exception, Path, T (+47 more)

### Community 142 - "test_profile_redaction.py"
Cohesion: 0.18
Nodes (20): ChatModel, UUID, At most two attempts. Only a reply that came back but broke the contract is…, write(), A Langfuse client stand-in for experiment runs: datasets, `run_experiment` and…, assert_redacted(), assert_traced_in_full(), generations() (+12 more)

### Community 143 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 144 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "profile_dependencies.py"
Cohesion: 0.08
Nodes (34): build_live_turn_service(), open_unit(), ChatModel, Limits, thresholds and messages of the résumé upload (resume-upload spec)., _out(), ProfileController, The signed-in user's résumé profile: request -> ProfileService, stored row ->…, get_profile_clock() (+26 more)

### Community 148 - "test_prompt_sync.py"
Cohesion: 0.20
Nodes (16): parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing(), test_check_exits_non_zero_on_edited_text_naming_route_and_version_and_writes_nothing(), test_check_reports_a_routed_version_that_was_never_pushed() (+8 more)

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "test_profile_read_resume.py"
Cohesion: 0.23
Nodes (20): make_pdf(), A PDF with one page per list. `encrypt` adds a standard security handler whose…, Text, test_a_long_resume_is_cut_at_the_cap_and_the_log_says_so(), one_column(), pdf_text(), read_resume: untrusted résumé bytes -> visible text in reading order, or a…, test_a_document_with_only_a_few_words_is_unreadable() (+12 more)

### Community 151 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (24): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+16 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: U8a — LiveKit spike"
Cohesion: 0.09
Nodes (22): 6. Live runs and learnings (done), Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Deviations from Plan (+14 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.13
Nodes (27): embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job…, retrieval_lines() (+19 more)

### Community 156 - "read_resume"
Cohesion: 0.17
Nodes (21): _clean(), Exception, NamedTuple, Why a file was refused; `reason` is short and machine-readable (logged, never…, _read_docx(), _read_pdf(), read_resume(), ResumeRefusal (+13 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.13
Nodes (14): 9. Review gate (user), Baseline Failures, Changes Made, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links, Open Questions (+6 more)

### Community 159 - "CandidateProfileRow"
Cohesion: 0.18
Nodes (12): CandidateProfileRow, A user's résumé profile: at most one per user (the unique user_id is the…, ProfileRepository, datetime, UUID, End the read transaction before the slow model call, so no connection sits idle…, The user's one profile, inserted or replaced in one commit. Select-then-write…, Hard delete; a no-op when there is none. (+4 more)

### Community 160 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.11
Nodes (18): Assertion edits for renamed setting paths (AC10), Baseline Failures, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module), Completed Steps, Current Step, Debug Log, Deviations from Plan, Final results (2026-11-29) (+10 more)

### Community 161 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 162 - "Implementation Plan: U8c3 — Fallback to the old voice flow"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8c3 — Fallback to the old voice flow, Implementation Steps, Overview, Plan Review (+5 more)

### Community 163 - "Feature: U8c3 — Fallback to the old voice flow"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c3 — Fallback to the old voice flow, Functional, Goal, Non-Functional (+7 more)

### Community 164 - "Implementation Plan: U8f — Live call screen"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8f — Live call screen, Overview, Plan Review, Project Rules Applied (+5 more)

### Community 165 - "5. What can go wrong"
Cohesion: 0.12
Nodes (20): 5. What can go wrong, fastapi_testclient, in_temp_dir(), fixture, MonkeyPatch, parametrize, Path, Server startup refuses an unknown or misspelled key in `.env`, naming it (spec… (+12 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "exception_handlers.py"
Cohesion: 0.19
Nodes (22): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+14 more)

### Community 168 - "interviews_feedback_service.py"
Cohesion: 0.02
Nodes (177): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, _json(), _json_renderer(), assess_evidence() (+169 more)

### Community 169 - "test_custom_interview.py"
Cohesion: 0.12
Nodes (25): 5. What can go wrong, _feedback(), _no_llm_call(), fixture, parametrize, POST /api/v1/interviews/custom: an interview made of the candidate's own pasted…, Answer the current question through the plain or the streamed route:…, _stored() (+17 more)

### Community 170 - "test_type_evals.py"
Cohesion: 0.06
Nodes (61): Namespace, AF1: this repeat's typed questions as a blind sheet and a separate key (see…, _write_type_sheet(), build_sheet(), _labels(), NamedTuple, Namespace, Path (+53 more)

### Community 171 - ".acall"
Cohesion: 0.12
Nodes (15): T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync…, The same rules for an async attempt; waits are awaited, so the event loop stays…, Log why a stamped error ends the call. Public for the stream, whose failure…, once(), Review, Test Cases, Approaches Considered (+7 more)

### Community 172 - "test_feedback_format_breakdown.py"
Cohesion: 0.14
Nodes (36): interview(), old_result(), owner(), parts_reply(), fixture, AF3 step 6 end to end: after the score is stored, each typed thread with an…, A completed mixed interview of COUNT questions whose types follow the app's own…, run() (+28 more)

### Community 173 - "RetryPolicy"
Cohesion: 0.05
Nodes (43): _Call, _OutOfTime, Logger, The state of one call (its start, budget, attempt count and event label). Built…, Stop when the coming wait would end at or past the call's budget. tenacity runs…, The transport retry rules for one vendor adapter, on tenacity. It holds…, RetryPolicy, _wait() (+35 more)

### Community 174 - "test_realtime_livekit.py"
Cohesion: 0.06
Nodes (41): AgentDispatchError, Exception, The vendor failed to build or sign a room token. The message is generic: the…, The vendor failed to send the agent into a room. The message is generic: the…, RoomTokenError, build_agent_dispatcher(), build_room_token_issuer(), Room tokens for live voice; None unless the LiveKit URL, key and secret are all… (+33 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "CandidateProfile"
Cohesion: 0.22
Nodes (18): CandidateProfile, ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple, Scoring an extracted profile against a hand-labelled synthetic résumé (resume-…, score_profile() (+10 more)

### Community 177 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 178 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 179 - "Feature: AF3 — Format breakdown in feedback"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Edge Cases, Feature: AF3 — Format breakdown in feedback, Functional, Goal (+7 more)

### Community 180 - "Implementation Steps"
Cohesion: 0.06
Nodes (41): One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,…, Run `task` once per item as one Langfuse experiment run (a dataset run the UI…, dataset_items(), dataset_name(), The stream task reads the same cases as write, so they share one dataset. (+33 more)

### Community 181 - "Feature: AF0 — Spike: marking format parts"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: AF0 — Spike: marking format parts, Functional, Goal, Non-Functional (+7 more)

### Community 182 - "Feature: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.10
Nodes (17): Response, Scheme, credentials, port and every resolved address. Returns the address to…, One hop: a page, or the redirect's Location to check next., Client, Acceptance Criteria, Blockers, Constraints, Edge Cases (+9 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "Implementation: U8c1 — Turn-taking and timing"
Cohesion: 0.06
Nodes (30): Stop the line playing now and any queued behind it. True when a line was…, on_user_state(), Approaches Considered, Blockers & Resolutions, Implementation Plan: U8c1 — Turn-taking and timing, Overview, Plan Review, Project Rules Applied (+22 more)

### Community 185 - "Implementation: AF3 — Format breakdown in feedback"
Cohesion: 0.10
Nodes (20): PartMark, NamedTuple, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan (+12 more)

### Community 186 - "test_chat_stream.py"
Cohesion: 0.12
Nodes (33): 1. Why it exists, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Still open, Learn: the interview calls on LangChain (U3b1), anyio_backend(), _ClosingStreamClient (+25 more)

### Community 187 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.13
Nodes (24): Baseline Failures, Test Results, Baseline Failures, Baseline Failures, Baseline Failures, Testing Strategy, Baseline Failures, Testing Strategy (+16 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "EmbeddingKind"
Cohesion: 0.14
Nodes (28): EmbeddingKind, StrEnum, langchain_core_embeddings, Clock, make_embedder(), _make(), handler(), ok() (+20 more)

### Community 190 - "Implementation: T1 — Time-based interviews"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Implementation: T1 — Time-based interviews, Known Issues, Links, Open Questions (+6 more)

### Community 191 - "test_request_context.py"
Cohesion: 0.12
Nodes (9): fastapi_responses, anyio_backend(), anyio, fixture, parametrize, test_a_log_line_after_the_request_is_outside_it(), test_concurrent_requests_and_streams_keep_their_own_context(), test_request_id_header_sent_exactly_once() (+1 more)

### Community 193 - "Implementation: AF4a — Drill in the backend"
Cohesion: 0.12
Nodes (15): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Done: all 8 steps built; next is `/review-feature low`, Implementation: AF4a — Drill in the backend, Known Issues (+7 more)

### Community 203 - "Feature: U8c2 — Barge-in"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c2 — Barge-in, Goal, Non-Functional, Out of Scope (+4 more)

### Community 207 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (16): Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links (+8 more)

### Community 210 - "Implementation: U8b2a — The agent runs a saved interview"
Cohesion: 0.13
Nodes (14): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U8b2a — The agent runs a saved interview, Known Issues, Links, Open Questions (+6 more)

### Community 212 - "Implementation: U8b1 — Live token route"
Cohesion: 0.15
Nodes (12): Baseline Failures, Commit message suggestion, Implementation: U8b1 — Live token route, Links, Open Questions, Review, Skills Consulted During Implementation, Status (+4 more)

### Community 220 - "Feature: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decided in grilling (2026-12-08, the maintainer), Edge Cases, Feature: U8b2b — Repeat, finish on feedback, measure, Functional, Goal (+7 more)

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

### Community 234 - "Implementation: Drill page (AF4b)"
Cohesion: 0.10
Nodes (19): Baseline Failures, Changes Made, Check results (level: low, 2026-12-20), Completed Steps, Current Step, Debug Log, Deviations from Plan, Done (+11 more)

### Community 235 - "Communication and priorities"
Cohesion: 0.50
Nodes (3): Communication and priorities, Explaining technical work, Prioritising under pressure

### Community 236 - "Engineering habits"
Cohesion: 0.50
Nodes (3): Code review, Engineering habits, Testing strategy

### Community 237 - "Senior judgement"
Cohesion: 0.50
Nodes (3): Ambiguous problems, Senior judgement, Technical direction

### Community 238 - "Feature: Langfuse Tracing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: Langfuse Tracing, Functional, Goal, Non-Functional, Out of Scope (+5 more)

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

### Community 244 - "Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Eval log (+5 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "InterviewCall"
Cohesion: 0.04
Nodes (84): InterviewCall, _ms(), Played, Clock, NamedTuple, Protocol, VoiceEvent, The opening line, then the question as saved. Both can be spoken over; only… (+76 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Implementation: AF2 — Rubric v2 and follow-up gaps per type"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Done: 11. Real-model runs and comparison, Implementation: AF2 — Rubric v2 and follow-up gaps per type, Known Issues, Links (+6 more)

### Community 249 - "Feature: Live call in the interview room's UI"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Defaults chosen (review these), Edge Cases, Feature: Live call in the interview room's UI, Functional, Goal (+7 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "test_tracing.py"
Cohesion: 0.05
Nodes (32): build_tracer(), On only when both keys are set. `environment` labels every trace: the caller…, client(), experiment(), propagated(), fixture, parametrize, quiet() (+24 more)

### Community 252 - "Feature: U8f — Live call screen"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8f — Live call screen, Functional, Goal, Non-Functional (+6 more)

### Community 253 - "owned_session"
Cohesion: 0.11
Nodes (24): NotFoundError, Response, UUID, The interview voice adapter, HTTP side: request -> VoiceService, domain result…, The clip with the media type the synthesizer reported, never a hardcoded one.…, VoiceController, get_voice_controller(), Depends (+16 more)

### Community 255 - "test_layers.py"
Cohesion: 0.06
Nodes (63): EmptyProfileError, Exception, No skills and no roles: not a résumé we can use (refused as unreadable, nothing…, ast, 5. What can go wrong, Testing Strategy, Skills Consulted During Implementation, 1. Why it exists (+55 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+6 more)

### Community 257 - "total"
Cohesion: 0.15
Nodes (16): total(), Spec Requirements -> Implementation, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional (+8 more)

### Community 258 - "Implementation: AFP1 Drill in the live call"
Cohesion: 0.12
Nodes (16): 7. Client: live call for drills (`cuewise-fe`), Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: AFP1 Drill in the live call, Known Issues (+8 more)

### Community 259 - "test_stream_turn.py"
Cohesion: 0.15
Nodes (34): What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, Blockers & Resolutions, FakeStream, NamedTuple, A scripted streamed reply: these chunks (each after `delay` seconds), then…, collect(), collect_failed() (+26 more)

### Community 260 - "Implementation: U4 Prompt Registry"
Cohesion: 0.13
Nodes (14): 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U4 Prompt Registry, Known Issues, Links (+6 more)

### Community 261 - "Implementation Plan: AF1 — Question types and the planned mix"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AF1 — Question types and the planned mix, Overview, Plan Review, Project Rules Applied (+5 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "Feature: AF3a — Format hint while answering"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: AF3a — Format hint while answering, Functional, Goal, Non-Functional (+5 more)

### Community 264 - "feedback_score_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 265 - "Implementation: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Interview History List (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 266 - "Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.12
Nodes (17): Baseline Failures, Changes Made, Check results, Current Step, Debug Log, Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?), Known Issues, Links (+9 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "llm"
Cohesion: 0.04
Nodes (85): complete_chat(), complete_structured(), Any, ChatModel, Runnable, T, TraceLabels, `prompt | model.with_structured_output(schema)` (Gemini's native JSON schema).… (+77 more)

### Community 270 - "Feature: T1 — Time-based interviews"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: T1 — Time-based interviews, Goal, Non-Functional, Out of Scope (+5 more)

### Community 271 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 272 - "test_chat_stream_live.py"
Cohesion: 0.09
Nodes (21): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions (+13 more)

### Community 273 - "test_ai_config.py"
Cohesion: 0.13
Nodes (48): EmbeddingsSettings, Reference-note retrieval, through Gemini's native endpoint. The key is…, env(), _google(), _import_ai_config(), _load(), CompletedProcess, fixture (+40 more)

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

### Community 293 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): 13. Phase 2 real runs (yours), Baseline Failures, Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions (+5 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.07
Nodes (25): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+17 more)

### Community 296 - "test_live_caller.py"
Cohesion: 0.14
Nodes (14): struct, nearest_rank(), Result, anyio_backend(), fixture, The parts of the scripted caller (live_caller.py) that need no room: the WAV…, Every reading is later than the one before, so "before" and "after" never tie., test_every_pause_is_in_range_and_a_pause_answer_has_no_wait_phrase() (+6 more)

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.10
Nodes (15): Approaches Considered, Blockers & Resolutions, Implementation Plan: U4 Prompt Registry, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+7 more)

### Community 298 - "InvalidReplyError"
Cohesion: 0.09
Nodes (39): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, The check on the format-parts call's reply (AF0): which parts of the question…, fit(), ModelProject (+31 more)

### Community 299 - "to_llm_error"
Cohesion: 0.10
Nodes (35): LLMRequestError, Other 4xx (bad key, bad request): retrying sends the same broken request again., _from_status(), _google_error(), _mapped(), BaseException, Map what the LangChain/Gemini call layer raises to our LLMError types (spec…, The LLMError for `exc`, with `exc` as its cause. Messages are fixed text: a… (+27 more)

### Community 300 - "interviewer_v6.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 301 - "interviewer_v6_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 302 - "interviewer_v7.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 303 - "Implementation: Prompt Registry"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Links (+6 more)

### Community 304 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+5 more)

### Community 305 - "RetrievalService"
Cohesion: 0.05
Nodes (55): The notes stored for this interview at start, rank order; none for interviews…, NamedTuple, UUID, `profile_query` is the candidate profile's short items (only for an interview…, `top_k_by_input` is how many notes each input case gets (0 = none; default the…, Retrieval, RetrievalService, _skipped() (+47 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.12
Nodes (30): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, TranscriptionResult, anyio_backend(), _Broken, code_of(), fixture, parametrize (+22 more)

### Community 309 - "test_question_types.py"
Cohesion: 0.12
Nodes (34): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+26 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "Implementation Steps"
Cohesion: 0.18
Nodes (18): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, attempt() (+10 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "test_drill_next.py"
Cohesion: 0.18
Nodes (15): finish_drill(), parametrize, questions(), AF4a step 6: POST /interviews/{id}/drill/next moves a drill on (or completes…, Answer once and move on, until `until` questions have been answered; returns…, session_row(), test_a_drill_that_is_not_in_progress_cannot_be_advanced(), test_a_second_advance_from_the_same_position_loses_the_swap() (+7 more)

### Community 316 - "test_posting_summaries.py"
Cohesion: 0.29
Nodes (13): fill_summaries(), main(), ChatModel, Path, The postings with a summary added where there was none, and one message per…, save_postings(), posting(), The posting-summaries command (U5a): the app's own summary call, once per… (+5 more)

### Community 317 - "ChatTrace"
Cohesion: 0.18
Nodes (9): ChatTrace, Any, BaseMessage, TraceLabels, One traced call: started by the first model run it sees, finished by the call…, A stream closed before it finished (client left, or the turn's deadline ran…, BaseCallbackHandler, 0. The five LangChain ideas you need (+1 more)

### Community 318 - "Implementation Plan: Drill page (AF4b)"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Drill page (AF4b), Overview, Plan Review, Project Rules Applied (+5 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "test_generation_eval.py"
Cohesion: 0.11
Nodes (32): Acceptance Criteria, Edge Cases, Test Results, arm_of(), fill(), generated(), posted(), parametrize (+24 more)

### Community 322 - "test_format_parts.py"
Cohesion: 0.47
Nodes (9): outcomes(), The format-parts call (AF0 step 6): one question, its type and the answer in;…, run(), story_reply(), test_a_transport_error_gives_no_result_and_returns_the_error(), test_a_valid_reply_gives_the_marked_parts_and_its_usage(), test_an_invalid_first_reply_is_retried_once_and_the_second_is_used(), test_no_answer_or_quote_text_reaches_the_logs() (+1 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.15
Nodes (12): Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links, Open Questions (+4 more)

### Community 325 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "test_start_with_profile.py"
Cohesion: 0.22
Nodes (17): 5. What can go wrong, embedder(), first_question(), profile_of(), fixture, Starting an interview with the candidate's profile (resume-aware-interview Step…, A synthetic profile whose every free-text field carries `marker`, so a leak…, sent() (+9 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "Implementation Plan: C2 — Custom Interviewer page"
Cohesion: 0.12
Nodes (15): _clean_questions(), Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: C2 — Custom Interviewer page, Implementation Steps, Overview (+7 more)

### Community 330 - "Feature: C2 — Custom Interviewer page"
Cohesion: 0.18
Nodes (10): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: C2 — Custom Interviewer page, Goal, Out of Scope, Problem (+2 more)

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

### Community 335 - "build_embedder"
Cohesion: 0.08
Nodes (24): build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+16 more)

### Community 336 - "Learn: rubric v2 and follow-up gaps per question type (AF2)"
Cohesion: 0.11
Nodes (16): AF2 (rubric v2 and follow-up gaps per type) vs. the baselines, Case sets, Failures, How the runs were made, Per-call token change, Scores, What this shows, 1. Why it exists (+8 more)

### Community 337 - "test_answer_stream.py"
Cohesion: 0.05
Nodes (46): Review, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+38 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Implementation: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Deviations from Plan, Implementation: Eval runs in Langfuse (scores + datasets), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 341 - "QuestionCategory"
Cohesion: 0.05
Nodes (69): _check_question(), HeaderSplit, InterviewerReply, _normalized(), parse_interviewer_reply(), parse_streamed_reply(), BaseModel, NamedTuple (+61 more)

### Community 344 - "app_logs"
Cohesion: 0.04
Nodes (48): build_transcript(), The chat as the user saw it: each question, then its answer and reaction when…, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied (+40 more)

### Community 347 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 348 - "test_get_interview.py"
Cohesion: 0.13
Nodes (6): fixture, parametrize, An owner with one started 3-question interview; returns (owner, POST response…, started(), test_detail_returns_the_minutes_or_null(), test_interview_routes_document_error_responses()

### Community 354 - "Learn: the fallback to the old voice flow (U8c3)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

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

### Community 365 - "test_shipped_corpus.py"
Cohesion: 0.10
Nodes (19): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Knowledge-base RAG for the question writer (Slice 8a) (+11 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "GoogleEmbedder"
Cohesion: 0.08
Nodes (34): EmbeddingResult, BaseModel, GoogleEmbedder, Any, Response, The top-k eligible notes for one query vector that clear the threshold, most…, 1. Why it exists, 2. What it is (+26 more)

### Community 368 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 369 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 370 - "ErrorResponse"
Cohesion: 0.03
Nodes (62): ErrorBody, ErrorResponse, BaseModel, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview (+54 more)

### Community 371 - "Interview Modes Roadmap (Cuewise)"
Cohesion: 0.22
Nodes (8): After the MVP, Build order, Interview Modes Roadmap (Cuewise), P1: Time cap, P2: Follow-ups in custom interviews, Phases, Progress, The rules for this path

### Community 372 - "Role"
Cohesion: 0.29
Nodes (15): BaseModel, Role, ground_profile(), The profile with every short item the source text does not contain dropped, and…, profile(), parametrize, ground_profile: short items the model returned must appear in the text it was…, test_a_profile_whose_items_all_appear_is_unchanged() (+7 more)

### Community 373 - "Setup strong-backend-mid-no-jd+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid-no-jd+resume, X, Y

### Community 374 - "Setup strong-backend-mid+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid+resume, X, Y

### Community 375 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 376 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "Implementation: U8c3 — Fallback to the old voice flow"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8c3 — Fallback to the old voice flow, Known Issues, Links (+7 more)

### Community 380 - "Learn: Turn-taking and timing in a live voice interview (U8c1)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Turn-taking and timing in a live voice interview (U8c1)

### Community 381 - "ReadableRenderer"
Cohesion: 0.20
Nodes (10): _default_request_id(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted(), EventDict (+2 more)

### Community 382 - ".with_structured_output"
Cohesion: 0.17
Nodes (10): Approaches Considered, FakeChatReply, FakeStreamReply, AIMessage, Any, BaseMessage, BaseModel, ChatGenerationChunk (+2 more)

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "scrub_contacts"
Cohesion: 0.15
Nodes (19): _appears(), keep(), _normalized(), _phone_or_keep(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, The text with email addresses and phone numbers replaced by placeholders;…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, scrub_contacts() (+11 more)

### Community 385 - "Learn: the live call screen (U8f)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 386 - "Feature: C3 — Feedback on custom interviews"
Cohesion: 0.17
Nodes (11): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: C3 — Feedback on custom interviews, Goal, Out of Scope, Problem (+3 more)

### Community 387 - "Feature: Drill page (AF4b)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Drill page (AF4b), Functional, Goal, Non-Functional (+5 more)

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 390 - "Implementation: AF3a — Format hint while answering"
Cohesion: 0.13
Nodes (14): Changes Made, Completed Steps, Debug Log, Deviations from Plan, Implementation: AF3a — Format hint while answering, Known Issues, Links, Open Questions (+6 more)

### Community 391 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+5 more)

### Community 392 - "test_drill_create.py"
Cohesion: 0.22
Nodes (12): parametrize, _questions(), AF4a step 4: POST /interviews/drills creates a drill session with its first…, _sessions(), test_a_bad_create_request_is_422_and_creates_nothing(), test_a_drill_is_created_with_its_session_and_first_typed_question(), test_an_unusable_writer_reply_fails_the_start_and_saves_nothing(), test_each_type_derives_its_interview_type_and_category() (+4 more)

### Community 393 - "Feature: AFP1 Drill in the live call"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: AFP1 Drill in the live call, Functional, Goal, Non-Functional (+6 more)

### Community 394 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+6 more)

### Community 395 - "Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.18
Nodes (10): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 396 - "Implementation Plan: Live call in the interview room's UI"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Live call in the interview room's UI, Implementation Steps, Overview, Plan Review, Project Rules Applied (+5 more)

### Community 397 - "InterviewSession"
Cohesion: 0.06
Nodes (54): InterviewMessage, InterviewQuestion, InterviewSession, A question as it was shown: written by the LLM, or (older sessions) stored up…, A candidate answer or the interviewer's reaction to one question. The questions…, Abandon the user's active session and save the new one with its questions and…, Transcript, Functional (+46 more)

### Community 398 - "feedback_score_v4.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 399 - "Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request), Goal, Non-Functional, Out of Scope, Problem (+4 more)

### Community 400 - "ai_config.py"
Cohesion: 0.06
Nodes (51): AiSettings, LangfuseSettings, LlmSettings, PromptsSettings, ProviderConfig, BaseModel, field_validator, model_validator (+43 more)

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

### Community 406 - "LLMTimeoutError"
Cohesion: 0.03
Nodes (66): LLMRateLimitError, LLMTimeoutError, One budget for the whole generation, started when the request holds its claim., U2: tenacity, AF1 baselines (question types, v17-v19), AF2 baselines (rubric v2, follow-up gaps per type), AF3 baselines (format breakdown, format_parts_v1 on a larger set), Before relying on this (+58 more)

### Community 407 - "interviews/conftest.py"
Cohesion: 0.03
Nodes (80): Per-user cap on live-token requests. One limiter instance per process (see…, Per-user caps on paid speech calls. One limiter instance per process: every…, RateLimiter, In-memory fixed-window rate limiting for sensitive endpoints. Per process only:…, Count one request for `key`: None when allowed, else whole seconds until its…, get_drill_attempt_limiter(), Tests swap in a fresh limiter so counts never leak between them., get_speech_limiter() (+72 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): Assumptions to verify (external system behaviour), Blockers, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 410 - "follow_up_decision_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 411 - "Implementation Plan: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.14
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8b2b — Repeat, finish on feedback, measure, Overview, Plan Review, Project Rules Applied (+4 more)

### Community 412 - "InterviewCreateIn"
Cohesion: 0.06
Nodes (56): interview_out(), InterviewsController, question_out(), DrillController, parts_out(), UUID, Drill requests -> DrillService, domain result -> response schema., The stored parts with the app's own labels and notes (the model writes none of… (+48 more)

### Community 413 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 414 - "RubricEntry"
Cohesion: 0.36
Nodes (4): model_validator, Self, What one criterion asks, an anchor per score, and what each level group needs., RubricEntry

### Community 415 - "interviews_agent_main.py"
Cohesion: 0.03
Nodes (116): AgentServer, AgentSession, AgentSessionUsage, build_prompt_store(), build_live_stt(), build_live_tts(), The Deepgram plugins the live agent worker plugs into its LiveKit session:…, Streaming transcription for the call; None without a Deepgram key. (+108 more)

### Community 416 - "Learn: counting barge-in (a candidate cutting a question short)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: counting barge-in (a candidate cutting a question short)

### Community 417 - "Settings"
Cohesion: 0.07
Nodes (29): App, database and auth settings. Every other group lives with its owner: the AI…, Settings, 1. Why it exists, Approaches Considered, Overview, Blockers, Constraints, Edge Cases (+21 more)

### Community 418 - "failed"
Cohesion: 0.09
Nodes (22): summarize_decisions(), Slice 6: Feedback and scoring, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+14 more)

### Community 419 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+1 more)

### Community 420 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 421 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 422 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 423 - "Implementation Plan: Follow-up Questions (decide / write split)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Follow-up Questions (decide / write split), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 424 - "Learn: one room UI for Join now and Join live"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 425 - "Learn: feedback for custom interviews (C3)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: feedback for custom interviews (C3)

### Community 426 - "Feature: U8c1 — Turn-taking and timing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c1 — Turn-taking and timing, Functional, Goal, Non-Functional (+5 more)

### Community 427 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 428 - "Feature: U8b1 — Live token route"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+6 more)

### Community 429 - "Implementation Plan: T1 — Time-based interviews"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: T1 — Time-based interviews, Overview, Plan Review, Project Rules Applied, Ready to Implement (+4 more)

### Community 431 - "main"
Cohesion: 0.09
Nodes (30): render_text(), html_target(), main(), Path, UUID, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order., read_log_lines() (+22 more)

### Community 432 - "interviews_constants.py"
Cohesion: 0.02
Nodes (223): prompt_registry(), The app's registry, loaded once per process., The status lines that carry a planned question's type and variant hint to the…, FollowUpAction, FollowUpGap, InterviewType, JobRole, Level (+215 more)

### Community 433 - "Round 1 (prompts v14-v16)"
Cohesion: 0.14
Nodes (12): AF1 (question types and the planned mix) vs. the baselines, Failures, Left to do, Left to do, Round 1 (prompts v14-v16), Round 2 (prompts v17-v19, sharper type definitions), Scores, Scores (+4 more)

### Community 434 - "Implementation: C3 — Feedback on custom interviews"
Cohesion: 0.12
Nodes (15): 9. The baseline comparison (after the maintainer's runs), Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: C3 — Feedback on custom interviews, Links (+7 more)

### Community 435 - "test_tracing_routes.py"
Cohesion: 0.12
Nodes (6): Testing Strategy, Deviations from Plan, fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, traces()

### Community 436 - "interviews_controller.py"
Cohesion: 0.06
Nodes (42): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, HistorySortColumn (+34 more)

### Community 437 - "fakes_clients.py"
Cohesion: 0.05
Nodes (37): Protocol, `audio` is a whole recording in a container the vendor detects itself (WebM,…, Transcriber, BaseModel, Protocol, The text-to-speech contract features code against, next to the speech-to-text…, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip. (+29 more)

### Community 438 - "build_usage_report"
Cohesion: 0.24
Nodes (14): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, main(), q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums() (+6 more)

### Community 439 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 440 - "pytest"
Cohesion: 0.13
Nodes (21): pytest, parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text(), candidate_messages(), noted() (+13 more)

### Community 441 - "run_summary"
Cohesion: 0.09
Nodes (27): _dataset_items(), _print_case(), _print_summary(), Any, ChatModel, Namespace, Score, One boolean per check, then `case_passed` and `errored` (an errored case has no… (+19 more)

### Community 442 - "Feature: AF1 — Question types and the planned mix"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Edge Cases, Feature: AF1 — Question types and the planned mix, Functional, Goal (+7 more)

### Community 443 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (16): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal (+8 more)

### Community 444 - "AF3 (format breakdown in feedback) vs. the AF0 bars and the baselines"
Cohesion: 0.20
Nodes (9): AF3 (format breakdown in feedback) vs. the AF0 bars and the baselines, Cost and time, Decision, Per type (agreement on required parts), Regression: AF0's 30 cases alone (`--cases af0`), Regression: feedback, Runs (the first attempt, 2026-12-16, is kept as history), The bars (44 cases, the worst of the repeats decides) (+1 more)

### Community 447 - "Implementation: U8c2 — Barge-in"
Cohesion: 0.10
Nodes (20): call_usage_log_fields(), Any, The fields of the call's one `live_call_usage` line: numbers and model names…, Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan (+12 more)

### Community 448 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 449 - "format_parts_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 450 - "quote_problem"
Cohesion: 0.10
Nodes (24): _question_score(), normalized_quote_text(), quote_problem(), Case and whitespace don't make a quote different; anything else (words,…, Why a quote can't be shown to the candidate (`quote_length` or…, Baseline Failures, Changes Made, Current Step (+16 more)

### Community 451 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 452 - "Implementation Plan: U8a — LiveKit spike"
Cohesion: 0.17
Nodes (10): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8a — LiveKit spike, Overview, Project Rules Applied, Ready to Implement (+2 more)

### Community 453 - "main"
Cohesion: 0.12
Nodes (22): done(), build_file(), EvalCase, load_cases(), main(), run_one(), _parser(), _print_case() (+14 more)

### Community 454 - "test_answer_llm.py"
Cohesion: 0.07
Nodes (32): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Learning Log (`learnings.md`), Overview, Project Rules Applied, Ready to Implement (+24 more)

### Community 455 - "Embedder"
Cohesion: 0.09
Nodes (22): Embedder, Protocol, 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding, Slice 8: Embeddings and RAG (split into 8a to 8e) (+14 more)

### Community 456 - "Feature: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.18
Nodes (10): Blockers, Constraints, Feature: Layered Modules (route -> controller -> service -> repository), Goal, Non-Functional, Out of Scope, Problem, Requirements (+2 more)

### Community 457 - "Feature: U5d — Focus the questions"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions, Functional, Goal, Non-Functional (+6 more)

### Community 458 - "Implementation: U3b2 — Retrieval on LangChain"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U3b2 — Retrieval on LangChain, Known Issues, Links (+5 more)

### Community 459 - "Learn: the Custom Interviewer page (C2)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 460 - "FakeChatModel"
Cohesion: 0.07
Nodes (61): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, ExtractionFailedError, Exception, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the…, json, FakeChatModel, BaseChatModel (+53 more)

### Community 461 - "StreamedTurn"
Cohesion: 0.15
Nodes (11): parse_sse(), NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, Split a text/event-stream body into (event, data) pairs; returns them and the…, POST an answer to the streaming endpoint and read the whole stream (or the JSON…, stream_answer(), _stream() (+3 more)

### Community 462 - "test_transcript.py"
Cohesion: 0.27
Nodes (11): fixture, shape(), started(), test_a_legacy_answer_without_a_reaction_has_no_item(), test_abandoned_session_stops_where_it_was_left(), test_answered_turns_come_back_in_conversation_order(), test_completed_session_shows_every_question(), test_fresh_session_shows_only_the_first_question() (+3 more)

### Community 463 - "note_parsing.py"
Cohesion: 0.23
Nodes (8): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), `parse_note` and `load_corpus` with the real section splitter, for tests that…

### Community 464 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 465 - "Feature: U3a LangChain foundation + first chains"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Feature: U3a LangChain foundation + first chains, Functional, Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 466 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 467 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.20
Nodes (9): Architecture & Design, Goals (standing in for the spec), Implementation Plan: Split interviews_dependencies.py by responsibility, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 468 - "C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline"
Cohesion: 0.29
Nodes (6): C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline, Decision, Failures, Scores, The new cases, What this shows

### Community 469 - "live_caller.py"
Cohesion: 0.38
Nodes (11): build_clips(), clock(), main(), part_a(), part_b(), part_c(), _pause(), _phrase() (+3 more)

### Community 470 - "Learn: Format hint while answering (AF3a)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 471 - "feedback_score_v3.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 472 - "feedback_write_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 473 - "Learnings: U5n — Make the notes help"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04) (+5 more)

### Community 474 - "main.py"
Cohesion: 0.08
Nodes (45): known_env_names(), lifespan(), FastAPI, Every variable some settings group reads: core, AI and the interviews feedback…, FeedbackSettings, LiveAgentSettings, model_validator, Self (+37 more)

### Community 475 - ".validate"
Cohesion: 0.08
Nodes (20): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AF2 — Rubric v2 and follow-up gaps per type, Overview (+12 more)

### Community 476 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 477 - "Learn: custom interviews in the backend (C1)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: custom interviews in the backend (C1)

### Community 478 - "types.py"
Cohesion: 0.18
Nodes (8): downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, portable_vector(), Column types shared by every module., A fixed-size vector column: pgvector's `vector(size)` on Postgres, a JSON list…, pgvector_sqlalchemy, sqlalchemy_types, TypeEngine

### Community 479 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 480 - "Feature: AF2 — Rubric v2 and follow-up gaps per type"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Edge Cases, Feature: AF2 — Rubric v2 and follow-up gaps per type, Functional, Goal (+6 more)

### Community 481 - "Learn: time-based interviews (T1)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: time-based interviews (T1)

### Community 482 - "_RoutedChatModel"
Cohesion: 0.18
Nodes (10): Plan Review, Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat(), run_stream_case() (+2 more)

### Community 483 - "Implementation Plan: Langfuse Tracing"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 484 - "Learn: LangChain as the call layer, one task at a time (U3a)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Decision: who owns retries (spec FR3) (+2 more)

### Community 485 - "Implementation Plan: U8b1 — Live token route"
Cohesion: 0.18
Nodes (10): Approaches Considered, Blockers & Resolutions, Implementation Plan: U8b1 — Live token route, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 486 - "Call"
Cohesion: 0.22
Nodes (6): RemoteParticipant, Call, listen(), Self, One interview: started through the API, joined as its owner, with a microphone…, Track

### Community 487 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

### Community 488 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

### Community 489 - "Implementation Plan: AF4a — Drill in the backend"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: AF4a — Drill in the backend, Overview, Plan Review, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 490 - "Feature: C1 — Custom interviews in the backend"
Cohesion: 0.20
Nodes (9): Constraints, Feature: C1 — Custom interviews in the backend, Goal, Non-Functional, Out of Scope, Problem, Requirements, User Flow (+1 more)

### Community 491 - "interviewer_v14.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 492 - "interviewer_v14_json.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 493 - "interviewer_v15.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 494 - "interviewer_v15_json.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 495 - "interviewer_v16.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 496 - "interviewer_v16_json.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 497 - "interviewer_v17.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 498 - "interviewer_v17_json.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 499 - "interviewer_v18.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 500 - "interviewer_v18_json.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 501 - "interviewer_v19.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 502 - "interviewer_v19_json.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 503 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

### Community 504 - "Feature: Prompt Registry (one place for prompt versions and routing)"
Cohesion: 0.20
Nodes (9): Blockers, Constraints, Edge Cases, Feature: Prompt Registry (one place for prompt versions and routing), Non-Functional, Out of Scope, Requirements, User Flow (+1 more)

### Community 505 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open, Eval log (+1 more)

### Community 506 - "experiments"
Cohesion: 0.33
Nodes (6): case(), experiments(), fixture, A write or stream run writes AF1's type sheets next to `--sheet` (default…, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…, type_sheet_dir()

### Community 507 - "Feature: U8b2a — The agent runs a saved interview"
Cohesion: 0.14
Nodes (12): Blockers, Constraints, Defaults chosen without asking (overrule at review), Feature: U8b2a — The agent runs a saved interview, Goal, Non-Functional, Out of Scope, Problem (+4 more)

### Community 508 - "AppLogs"
Cohesion: 0.20
Nodes (4): AppLogs, LoggedLine, One JSON line of the log file, read the way older tests read a log record:…, _shown()

### Community 509 - "sortable"
Cohesion: 0.40
Nodes (5): fixture, Five sessions stored directly (oldest first), with values that sort differently…, One interview of each status, started in this order: completed, then abandoned,…, sortable(), three_statuses()

### Community 510 - "Web"
Cohesion: 0.20
Nodes (5): fixture, Request, Response, The outside world of a test: which names resolve where, what each host serves,…, Web

### Community 511 - "started_ids"
Cohesion: 0.20
Nodes (9): Start `n` interviews in a row; returns their ids newest first (each start…, started_ids(), test_a_page_costs_the_same_queries_whatever_its_size(), record(), test_a_sorted_page_costs_the_same_queries_whatever_its_size(), test_limit_and_offset_select_the_requested_window(), test_newest_first_with_the_in_progress_interview_on_top(), test_offset_past_the_end_is_an_empty_page_with_the_real_total() (+1 more)

### Community 512 - "test_llm_fixture.py"
Cohesion: 0.33
Nodes (9): _ask(), parametrize, The `llm` fixture (U3b1): the chat model the app gets serves every task,…, _streamed(), test_a_scripted_error_reaches_the_chat_model_caller_unchanged(), test_one_write_script_serves_blocking_and_streamed_calls_in_order(), test_the_chat_model_routes_by_system_prompt(), test_the_summary_goes_to_its_own_chat_fake() (+1 more)

### Community 513 - "Learn: a drill in the live voice call (AFP1)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Eval log (AI features only), Learn: a drill in the live voice call (AFP1)

### Community 514 - "custom"
Cohesion: 0.22
Nodes (9): 2. What it is, Blockers, 2. What it is, Functional, Non-Functional, Requirements, Completed Steps, custom() (+1 more)

### Community 515 - "Implementation Plan: C1 — Custom interviews in the backend"
Cohesion: 0.22
Nodes (8): Approaches Considered, Blockers & Resolutions, Implementation Plan: C1 — Custom interviews in the backend, Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation, Trade-offs & Rationale

### Community 516 - "Implementation Plan: C3 — Feedback on custom interviews"
Cohesion: 0.22
Nodes (8): Blockers & Resolutions, Implementation Plan: C3 — Feedback on custom interviews, Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation, Testing Strategy, Trade-offs & Rationale

### Community 517 - "AgentAudio"
Cohesion: 0.22
Nodes (3): AgentAudio, What the agent's audio track did: when it was loud and for how long. Pure, so…, test_agent_audio_counts_only_loud_frames()

### Community 518 - "test_typed_decide.py"
Cohesion: 0.47
Nodes (8): illegal_gap(), plan_of(), AF2 step 7b: the answer turn hands the decide call the CURRENT thread's planned…, rows(), start_mixed(), test_a_gap_the_threads_type_may_not_name_is_a_failed_decision(), test_a_typed_turn_decides_with_v2_and_the_threads_type(), test_an_untyped_interview_decides_with_v1_and_cannot_use_a_new_gap()

### Community 519 - "InterviewState"
Cohesion: 0.25
Nodes (6): HistoryPage, InterviewState, NamedTuple, UUID, One page of the user's interviews, each with its answered main-question count,…, 6. Try it yourself

### Community 520 - "interviews_live_turn_service.py"
Cohesion: 0.06
Nodes (62): anyio_to_thread, StrEnum, The live interviewer's rules, with no LiveKit in them (U8b2a): what to say on…, _State, TurnSource, _after_save(), CallOpened, _DrillMarks (+54 more)

### Community 521 - "Learn: Prompt registry (one place for prompt versions and routing)"
Cohesion: 0.25
Nodes (7): 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Eval log (AI features only), Learn: Prompt registry (one place for prompt versions and routing)

### Community 522 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 523 - "Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.25
Nodes (7): Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Trade-offs & Rationale

### Community 524 - "Learn: the interviewer agent that runs a saved interview (U8b2a)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: the interviewer agent that runs a saved interview (U8b2a), Start the worker

### Community 525 - "LogCapture"
Cohesion: 0.29
Nodes (4): StringIO, LogCapture, Path, What the real logging pipeline wrote during a test: the file's JSON lines and…

### Community 526 - "Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)"
Cohesion: 0.29
Nodes (6): 1. Where 8a stands, 3. Commands, 4. Environment gotchas, 5. Test baseline to compare against, 7. Reference material, Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)

### Community 527 - "Mic"
Cohesion: 0.38
Nodes (3): Mic, A microphone that never goes silent on the wire: waiting is done by feeding…, Feed silence until `done()` or `timeout` seconds; True when `done()` came first.

### Community 528 - "read_wav"
Cohesion: 0.29
Nodes (7): The PCM of an Aura `linear16` WAV. Parsed by hand: a streamed WAV may carry a…, read_wav(), parametrize, A WAV header the way a streamed response writes it (an unknown data length)…, test_read_wav_refuses_what_it_cannot_play(), test_read_wav_takes_the_audio_even_when_the_declared_length_is_wrong(), wav()

### Community 529 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 530 - "RateLimitedError"
Cohesion: 0.40
Nodes (6): RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., per_user_limit(), dependency(), A route dependency that charges the signed-in user one hit on `get_limiter()`'s…, What the code already shows (graphify + reads)

### Community 531 - "U2 (tenacity) vs. the U0 baseline"
Cohesion: 0.33
Nodes (5): An extra set of runs (not used for the verdict), Failures, Scores, Still to do, U2 (tenacity) vs. the U0 baseline

### Community 532 - "U3b2 (retrieval on LangChain) vs. the baseline"
Cohesion: 0.33
Nodes (4): Case-by-case check (Langfuse), Scores, Should this be the new baseline?, U3b2 (retrieval on LangChain) vs. the baseline

### Community 533 - ".complete"
Cohesion: 0.40
Nodes (3): Tests Pending, ReasoningEffort, Reply

### Community 534 - "Findings"
Cohesion: 0.40
Nodes (5): Check results, Findings, Project rules, Review, test_minutes_are_listed_and_a_count_interview_has_none()

### Community 535 - "_context_app"
Cohesion: 0.40
Nodes (4): _context_app(), plain(), stream(), A tiny app behind the real middleware: an SSE-style stream that logs from its…

### Community 536 - "pause_for"
Cohesion: 0.50
Nodes (4): pause_for(), Seconds to wait between cases: what `--pause-seconds` asked for, else the…, Skills Consulted, test_the_pause_defaults_to_the_rag_pause_for_rag_tasks_and_none_for_the_rest()

### Community 537 - "test_the_embedder_makes_at_most_its_retries_plus_one_calls"
Cohesion: 0.50
Nodes (4): counting(), handler(), A transport handler that answers from `responses` in turn and counts the…, test_the_embedder_makes_at_most_its_retries_plus_one_calls()

### Community 548 - "Functional"
Cohesion: 0.67
Nodes (3): Functional, Non-Functional, Requirements

## Knowledge Gaps
- **2472 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+2467 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4835 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **72 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `test_stream_turn.py`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `InterviewerInputs`, `Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `llm`, `test_profile_redaction.py`, `main`, `DeepgramSynthesizer`, `LLMTimeoutError`, `Settings`, `test_chat.py`, `interviews_rag_evals.py`, `interviews_feedback_service.py`, `to_llm_error`, `.acall`, `RetryPolicy`, `test_speech.py`, `interviews_constants.py`, `RetrievalService`, `test_gateway.py`, `fakes_clients.py`, `Implementation Steps`, `test_chat_stream.py`, `ChatTrace`, `test_format_parts_evals.py`, `FakeEmbedder`, `summarize_job_description`, `test_answer_llm.py`, `Embedder`, `EvalCase`, `Feature: U3a LangChain foundation + first chains`, `FakeProvider`, `Cuewise BE — Project Instructions`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `test_knowledge_ingest.py`, `Implementation Plan: Langfuse Tracing`, `AppError`, `Feature: Langfuse Tracing`, `GoogleEmbedder`, `test_rag_evals.py`, `owned_session`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
- **Why does `Tracer` connect `Tracer` to `test_generation_arms.py`, `test_ranking_verdict.py`, `run`, `run_generation`, `InterviewerInputs`, `test_summary_evals.py`, `llm`, `interviews_drill_dependencies.py`, `test_profile_redaction.py`, `ai_config.py`, `main`, `profile_dependencies.py`, `test_prompt_sync.py`, `Feature: Langfuse experiments for the interviews evals`, `LLMError`, `test_feedback_endpoint.py`, `test_live_turn_service.py`, `interviews_agent_main.py`, `test_chat.py`, `interviews_rag_evals.py`, `5. What can go wrong`, `interviews_feedback_service.py`, `interviews_context.py`, `RetrievalService`, `interviews_constants.py`, `test_tracing_routes.py`, `Implementation Steps`, `run_summary`, `test_chat_stream.py`, `score_json`, `ChatTrace`, `prompts_sync.py`, `test_format_parts_evals.py`, `test_generation_eval.py`, `summarize_job_description`, `test_retrieval_case_set.py`, `main`, `FakeChatModel`, `test_evals.py`, `test_feedback_evals.py`, `FakeProvider`, `Implementation: Eval runs in Langfuse (scores + datasets)`, `ai_dependencies.py`, `test_prompt_store.py`, `interviews_format_parts_evals.py`, `Learn: LangChain as the call layer, one task at a time (U3a)`, `test_feedback_mark.py`, `test_retrieval_eval.py`, `experiments`, `test_tracing.py`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Why does `ContextManager` connect `ContextManager` to `run_generation`, `InterviewerInputs`, `llm`, `test_profile_redaction.py`, `interviews_drill_dependencies.py`, `profile_dependencies.py`, `LLMError`, `test_feedback_endpoint.py`, `failed`, `interviews_rag_evals.py`, `Implementation Plan: Follow-up Questions (decide / write split)`, `interviews_feedback_service.py`, `Implementation Plan: U4 Prompt Registry`, `Learn: Context management (what to send, and what it costs)`, `interviews_context.py`, `test_context_strategies.py`, `pytest`, `run_summary`, `summarize_job_description`, `EvalCase`, `test_evals.py`, `test_feedback_evals.py`, `FakeProvider`, `topic_order_verdicts`, `interviews_format_parts_evals.py`, `ErrorResponse`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Are the 37 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `Implementation Steps`) actually correct?**
  _`FakeChatModel` has 37 INFERRED edges - model-reasoned connections that need verification._
- **Are the 61 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 61 INFERRED edges - model-reasoned connections that need verification._
- **Are the 126 inferred relationships involving `QuestionType` (e.g. with `FeedbackThread` and `StoredQuestion`) actually correct?**
  _`QuestionType` has 126 INFERRED edges - model-reasoned connections that need verification._
- **Are the 67 inferred relationships involving `User` (e.g. with `AuthController` and `get_current_user()`) actually correct?**
  _`User` has 67 INFERRED edges - model-reasoned connections that need verification._
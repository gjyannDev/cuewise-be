# Graph Report - cuewise-be  (2026-12-20)

## Corpus Check
- 840 files · ~956,937 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 18 file(s) not represented in the graph (top: (none) 6, .jsonl 5, .example 1)

## Summary
- 12019 nodes · 33363 edges · 532 communities (464 shown, 68 thin omitted)
- Extraction: 79% EXTRACTED · 21% INFERRED · 0% AMBIGUOUS · INFERRED: 7122 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1cf02948`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- test_retry.py
- FakeEmbedder
- test_interview_report.py
- test_ranking_verdict.py
- test_knowledge_ingest.py
- test_drill_attempts.py
- profile_evals.py
- test_profile_eval_metrics.py
- test_summary_evals.py
- Implementation Plan: AF3 — Format breakdown in feedback
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- interviews/conftest.py
- test_deepgram.py
- test_decide_typed.py
- InterviewSession
- test_safe_fetch.py
- Implementation: Langfuse Tracing
- DeepgramSynthesizer
- cuewise-be
- safe_fetch.py
- LLMError
- test_feedback_endpoint.py
- test_live_turn_service.py
- interviews_route.py
- interviews_evals.py
- interviews_answer_service.py
- FakeClient
- FakeChatModel
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- QuestionType
- interviews_rag_evals.py
- test_note_rubric_warnings.py
- test_evals.py
- AuthService
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- live_caller.py
- Blind ranking
- test_speech.py
- test_transcribe.py
- test_config.py
- interviews_context.py
- is_repeat_request
- allowed_gaps
- Implementation: U8b2b — Repeat, finish on feedback, measure
- get_logger
- test_reply_contract.py
- test_start_llm.py
- test_job_url.py
- Slices in detail
- interviews_report.py
- interviews_job_url_service.py
- test_feedback_turn.py
- test_feedback_contract.py
- Implementation: Context Management for the Interview LLM Calls
- Rules
- prompts_sync.py
- test_format_parts_evals.py
- test_retrieval_service.py
- summarize_job_description
- test_profile_routes.py
- test_retrieval_case_set.py
- test_live_summary.py
- Implementation Steps
- Implementation Plan: U8c1 — Turn-taking and timing
- test_feedback_out.py
- Grader
- test_live_token.py
- .routes
- Implementation: Résumé upload and candidate profile (Slice 8c)
- FakeProvider
- check_feedback
- load_registry
- test_feedback_evals.py
- noted
- plan_questions
- test_chat_contract.py
- topic_order_verdicts
- question_count_for_minutes
- Project
- .build
- test_agent_call.py
- Implementation Steps
- test_prompt_store.py
- test_job_url_utils.py
- Cuewise BE — Project Instructions
- test_settings_base.py
- Langfuse Observability
- interviews_knowledge_ingest.py
- Implementation: U8f — Live call screen
- FakeSynthesizer
- interviews_format_parts_evals.py
- ._provider_call
- check_prompts
- Implementation: Résumé-aware interview (Slice 8d)
- profile_resume_files.py
- test_feedback_mark.py
- Feature: Role-Based Access Control (single JWT)
- test_create_interview.py
- Implementation: Follow-up Questions (decide / write split)
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- realtime_livekit.py
- Feature: AF4a — Drill in the backend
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
- QuestionTurn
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
- LLMResult
- Prompt Engineering
- Implementation: C1 — Custom interviews in the backend
- Langfuse Implementation Notes
- interviews_knowledge_utils.py
- FollowUpGap
- Feature: Context Management for the Interview LLM Calls
- interviews_job_url_utils.py
- Langfuse v4 project migration
- Judge Calibration
- profile_schema.py
- test_prompt_sync.py
- Prompt Engineering
- test_profile_read_resume.py
- interviews_retrieve.py
- Implementation: Agentic Workflow v2
- Implementation: U8a — LiveKit spike
- test_start_reference_notes.py
- ResumeRefusal
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- uuid
- Implementation: Settings refactor (grouped, owned by their users)
- Implementation: Three New Interview Roles (designer, qa, devops)
- Implementation Plan: U8c3 — Fallback to the old voice flow
- Feature: U8c3 — Fallback to the old voice flow
- Implementation Plan: U8f — Live call screen
- 5. What can go wrong
- Implementation: LLM as the Interviewer (it asks the questions)
- exception_handlers.py
- interviews_constants.py
- test_custom_interview.py
- test_type_evals.py
- fakes_clients.py
- test_feedback_format_breakdown.py
- RetryPolicy
- test_realtime_livekit.py
- Blind ranking
- CandidateProfile
- Feature: U1 structlog (structured JSON logs)
- Implementation Plan: Job URL (Slice 8b)
- Feature: AF3 — Format breakdown in feedback
- Tracer
- Feature: AF0 — Spike: marking format parts
- Feature: SSE Streaming of the Interview Turn (Slice 4)
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: U8c1 — Turn-taking and timing
- Implementation: AF3 — Format breakdown in feedback
- test_chat_stream.py
- test_turn_budget.py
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
- FeedbackEvalCase
- Implementation: AF2 — Rubric v2 and follow-up gaps per type
- Feature: Live call in the interview room's UI
- Feature: U5n — Make the notes help
- test_tracing.py
- Feature: U8f — Live call screen
- User
- test_layers.py
- Feature: Job URL (Slice 8b)
- total
- Implementation: AFP1 Drill in the live call
- test_stream_turn.py
- .validate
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
- Implementation: Start an Interview (backend)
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
- FeedbackCaseResult
- Implementation Plan: U4 Prompt Registry
- profile_reply.py
- LLMTimeoutError
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- Implementation: Prompt Registry
- Implementation: U3b1 Interview calls on LangChain
- .retrieve
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- test_question_types.py
- interviewer_v7_json.md
- audio_container
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- parse_profile_reply
- test_posting_summaries.py
- Implementation: U3a LangChain foundation + first chains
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
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- Learn: rubric v2 and follow-up gaps per question type (AF2)
- test_answer_stream.py
- Setup neither-devops-mid
- Setup notes-designer-mid
- test_write.py
- LLMRequestError
- Implementation: Error Handling
- Implementation: Layered Modules (route -> controller -> service -> repository)
- test_get_interview.py
- Learn: the fallback to the old voice flow (U8c3)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Implementation Plan: Split interviews_dependencies.py by responsibility
- Setup strong-backend-mid
- GoogleEmbedder
- ReplyAttempts
- Completed Steps
- Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- Interview Modes Roadmap (Cuewise)
- Role
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- Langfuse
- interviewer_v10.md
- interviewer_v9.md
- Implementation: AF1 — Question types and the planned mix
- Learn: Turn-taking and timing in a live voice interview (U8c1)
- ReadableRenderer
- test_interviews_config.py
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
- test_feedback_typed.py
- retrieval_run_scores
- Implementation Plan: Live call in the interview room's UI
- LLMServerError
- feedback_score_v4.md
- build_live_stt
- build_chat_model
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- U0 baselines
- fixture
- interviewer_v13_json.md
- How to evaluate an AI feature: from the command to the fix
- follow_up_decision_v2.md
- Implementation Plan: U8b2b — Repeat, finish on feedback, measure
- Implementation Plan: AF3a — Format hint while answering
- Implementation: Split interviews_dependencies.py by responsibility
- model_validator
- interviews_agent_main.py
- Learn: counting barge-in (a candidate cutting a question short)
- Feature: Settings refactor (grouped, owned by their users)
- failed
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- test_answer_interview.py
- Learn: Adding interview roles (designer, qa, devops)
- 4. How it works
- ContextManager
- Learn: one room UI for Join now and Join live
- Implementation: U5d — Focus the questions
- Feature: U8c1 — Turn-taking and timing
- Learn: Context management (what to send, and what it costs)
- Feature: U8b1 — Live token route
- Implementation Plan: T1 — Time-based interviews
- main
- JobRole
- Round 1 (prompts v14-v16)
- Implementation: C3 — Feedback on custom interviews
- test_tracing_routes.py
- PageParams
- test_speech_contracts.py
- build_usage_report
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- test_context_controller.py
- Implementation Plan: AF0 — Spike: marking format parts
- Feature: AF1 — Question types and the planned mix
- Feature: Résumé-aware interview (Slice 8d)
- LLMRateLimitError
- livekit_protocol_room
- Implementation: U8c2 — Barge-in
- Langfuse CI/CD
- format_parts_v1.md
- quote_problem
- Langfuse CI/CD
- AgentDispatchError
- ErrorResponse
- db
- Embedder
- interviews_feedback_controller.py
- Feature: U5d — Focus the questions
- Implementation Plan: Error Handling
- Learn: the Custom Interviewer page (C2)
- TracerHandle
- StreamedTurn
- Feature: Interview Feedback and Scoring (Slice 6)
- Implementation Plan: LLM as the Interviewer (it asks the questions)
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- Learn: the drill page (AF4b)
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- Implementation Plan: Interview Room (backend)
- C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline
- Implementation Plan: Context Management for the Interview LLM Calls
- Learn: Format hint while answering (AF3a)
- feedback_score_v3.md
- feedback_write_v2.md
- Learnings: U5n — Make the notes help
- main.py
- Implementation Plan: AF2 — Rubric v2 and follow-up gaps per type
- Implementation Plan: Résumé-aware interview (Slice 8d)
- Learn: custom interviews in the backend (C1)
- Implementation Plan: SSE Streaming of the Interview Turn (Slice 4)
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- Feature: AF2 — Rubric v2 and follow-up gaps per type
- Learn: time-based interviews (T1)
- _RoutedChatModel
- Implementation Plan: Langfuse Tracing
- Learn: LangChain as the call layer, one task at a time (U3a)
- Implementation Plan: U8b1 — Live token route
- Feature: Start an Interview (backend)
- test_list_users.py
- Learn: Splitting the interviews dependency wiring
- _Stt
- 5. What can go wrong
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
- Learnings: U5d — Focus the questions
- Learn: Résumé-aware interview (Slice 8d)
- experiments
- Feature: U8b2a — The agent runs a saved interview
- Learn: a ticket into one LiveKit room (U8b1 live token route)
- sortable
- Web
- Learn: Drill in the backend (AF4a)
- Learn: Langfuse experiments for the interviews evals
- Learn: structured logging with structlog (U1)
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- RecordingClient
- test_format_parts_answers.py
- turn
- _raise_location
- same_plan_for_every_session
- CallOpened
- .complete
- Learn: Résumé upload and the candidate profile (Slice 8c)
- Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted
- Learn: the interviewer agent that runs a saved interview (U8b2a)
- lf
- Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)
- ._generate
- _reset_request_id
- test_me.py
- .complete
- _context_app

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

## Communities (532 total, 68 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.09
Nodes (41): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, _Flaky, _gemini(), Any, BaseChatModel (+33 more)

### Community 1 - "test_retry.py"
Cohesion: 0.12
Nodes (46): anyio_lowlevel, parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is…, 5. What can go wrong, anyio_backend(), Clock (+38 more)

### Community 2 - "FakeEmbedder"
Cohesion: 0.06
Nodes (74): KnowledgeRepository, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, FakeEmbedder, Deterministic vectors (seeded by each text), or scripted ones per text so a…, ProviderChatModel (+66 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.10
Nodes (68): log_retrieval(), log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, Which reference notes an interview got at start: mode, count, scores, how many…, render_text(), analysis(), answer(), emit_answer_turn() (+60 more)

### Community 4 - "test_ranking_verdict.py"
Cohesion: 0.10
Nodes (43): GroupVariety, _post_judgements(), _print_group_verdicts(), ranking_verdict(), RankingReport, A U5n sheet: the verdict and topic variety of each input case, from the run's…, Read your filled-in sheet, print how often each arm ranked first, then post…, Post every rank (and rating) to its arm's result; returns the line saying what… (+35 more)

### Community 5 - "test_knowledge_ingest.py"
Cohesion: 0.06
Nodes (65): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin, Base (+57 more)

### Community 6 - "test_drill_attempts.py"
Cohesion: 0.14
Nodes (23): 5. What can go wrong, parametrize, AF4a step 5: POST /interviews/{id}/drill/attempts stores and marks one answer…, rows(), test_a_bad_answer_is_422_and_nothing_runs(), test_a_completed_drill_takes_no_attempt(), test_a_fourth_attempt_is_409_and_stores_nothing_and_calls_no_model(), test_a_marking_failure_still_stores_the_attempt_and_counts_it() (+15 more)

### Community 7 - "profile_evals.py"
Cohesion: 0.04
Nodes (90): _evaluation(), final_line(), git_commit(), notes_fingerprint(), pacer(), wait(), Any, CompletedProcess (+82 more)

### Community 8 - "test_profile_eval_metrics.py"
Cohesion: 0.09
Nodes (46): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+38 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (49): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+41 more)

### Community 10 - "Implementation Plan: AF3 — Format breakdown in feedback"
Cohesion: 0.17
Nodes (11): Approaches Considered, Blockers & Resolutions, Implementation Plan: AF3 — Format breakdown in feedback, Overview, Plan Review, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.13
Nodes (30): answered(), history(), ids_of(), parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Start `n` interviews in a row; returns their ids newest first (each start…, started_ids(), test_a_column_sorts_by_its_stored_value_with_ties_newest_first() (+22 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "interviews/conftest.py"
Cohesion: 0.04
Nodes (111): get_chat_model(), get_tracer(), get_transcriber(), ChatModel, Request dependencies for the AI services every feature shares, built once at…, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); a disabled tracer when the lifespan…, Built once at startup (app lifespan); None when no Deepgram key is configured… (+103 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.09
Nodes (41): anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+33 more)

### Community 16 - "test_decide_typed.py"
Cohesion: 0.14
Nodes (29): The status lines that carry a planned question's type and variant hint to the…, PlannedQuestion, NamedTuple, The planned mix of question types for a generated interview (AF1). Pure and…, inputs(), AF2: the decide call applies the thread's type: a gap the type may not name is…, reply(), run() (+21 more)

### Community 17 - "InterviewSession"
Cohesion: 0.02
Nodes (217): build_threads(), Stored rows as plain values, one thread per main question in interview order (a…, HistorySortColumn, InterviewMode, PracticeStyle, QuestionKind, QuestionSource, Who wrote the interview's questions: the interviewer (generated) or the… (+209 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (42): FetchedPage, Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request (+34 more)

### Community 19 - "Implementation: Langfuse Tracing"
Cohesion: 0.17
Nodes (11): Baseline Failures, Commit message suggestion, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 20 - "DeepgramSynthesizer"
Cohesion: 0.09
Nodes (32): _DeepgramAdapter, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer(), build_transcriber(), Speech-to-text for voice answers; None without a key. Never traced: audio and…, Text-to-speech for the interviewer's voice; None without a key (the interview…, DeepgramTranscriber, Any (+24 more)

### Community 26 - "safe_fetch.py"
Cohesion: 0.08
Nodes (19): _decode(), FetchError, is_public_address(), BaseTransport, Exception, Fetch a web page whose address a user chose, without letting that user reach…, Header charset, else a <meta> charset, else UTF-8; never raises (bad bytes…, True only for a globally routable unicast address. (+11 more)

### Community 27 - "LLMError"
Cohesion: 0.04
Nodes (99): anyio, EmbeddingSizeError, The embedding contract features code against, separate from the chat model. An…, A vector of another length than configured. Vectors of different sizes can't be…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, log_switch(), Logger, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which… (+91 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.09
Nodes (75): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, The first claim of an interview's feedback. False when another request inserted…, Known Issues, 5. What can go wrong, 8. Check your understanding (+67 more)

### Community 29 - "test_live_turn_service.py"
Cohesion: 0.08
Nodes (76): Acknowledge, CallRefused, Outage, The turn failed and nothing was saved. `code` is a stable code, never text from…, The agent can't run this room. `reason`: `bad_room`, `not_found` or…, Spoken at once when an answer is submitted; never saved., 5. What can go wrong, 8. Check your understanding (+68 more)

### Community 30 - "interviews_route.py"
Cohesion: 0.05
Nodes (82): alias, AnswerControllerDep, health_check(), Permission, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), answer_question(), answer_question_stream() (+74 more)

### Community 31 - "interviews_evals.py"
Cohesion: 0.04
Nodes (119): anyio_from_thread, _action_and_gap(), _add_usage(), _allowed(), _case_inputs(), CaseResult, cases_for_task(), Check (+111 more)

### Community 32 - "interviews_answer_service.py"
Cohesion: 0.02
Nodes (197): anyio_to_thread, DrillAnswerNeededError, DrillAttemptsUsedError, InterviewerUnavailableError, NotADrillError, QuestionNotCurrentError, AF4a: the question already has its last allowed attempt., AF4a: `next` needs at least one attempt on the current question. (+189 more)

### Community 33 - "FakeClient"
Cohesion: 0.09
Nodes (23): The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_with_a_prompt_link_links_its_generation_to_the_prompt(), test_a_call_without_a_link_has_no_prompt_field(), test_a_disabled_tracer_records_nothing(), test_a_failed_call_records_an_error_with_the_error_class(), test_a_langfuse_failure_never_fails_the_call() (+15 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.07
Nodes (71): NamedTuple, A structured call's outcome: the parsed object, or None with `error` saying why…, Structured, Testing Strategy, 5. What can go wrong, 5. What can go wrong, FakeChatReply, call() (+63 more)

### Community 35 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.05
Nodes (38): Baseline Failures, Test Results, 15. Evals, fault check and graph, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log (+30 more)

### Community 36 - "QuestionType"
Cohesion: 0.14
Nodes (34): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, parse_format_parts_reply(), The check on the format-parts call's reply (AF0): which parts of the question…, QuestionType (+26 more)

### Community 37 - "interviews_rag_evals.py"
Cohesion: 0.03
Nodes (121): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, feedback_scores_for(), (name, value, comment) per check, plus `valid_reply` and `case_passed`. An…, presumption_hits(), Indexes of the questions that contain a presumption phrase (case-insensitive…, _arm_notes(), _arm_pins() (+113 more)

### Community 38 - "test_note_rubric_warnings.py"
Cohesion: 0.25
Nodes (13): header(), parametrize, Rubric checks at ingest (U5d step 1; AC1, EC1-EC3): a section judges an answer…, test_a_section_with_one_strong_and_one_weak_answer_has_no_warning(), test_each_problem_is_its_own_warning_and_the_section_is_still_ingested(), test_lowercase_words_in_a_sentence_are_not_answers(), test_neither_strong_nor_weak_is_one_warning_naming_both(), test_no_strong_answer_is_one_warning() (+5 more)

### Community 39 - "test_evals.py"
Cohesion: 0.14
Nodes (32): load_cases(), Path, console_number(), The trace id the fake gives a case in the given repeat's run (write and stream…, run_stream_case(), run_task(), scores_on(), stream_cases() (+24 more)

### Community 40 - "AuthService"
Cohesion: 0.03
Nodes (125): ForbiddenError, TokenExpiredError, TokenInvalidError, hash_password(), verify_password(), create_token(), decode_token(), Any (+117 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (16): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues (+8 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "live_caller.py"
Cohesion: 0.05
Nodes (49): RemoteParticipant, struct, AgentAudio, build_clips(), Call, Clip, clock(), listen() (+41 more)

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "test_speech.py"
Cohesion: 0.09
Nodes (23): 5. What can go wrong, test_a_transcription_fills_every_result_field(), test_a_vendor_failure_is_an_llm_error_with_its_attempts(), answered(), assert_hidden(), code(), fixture, GET /interviews/{id}/questions/{qid}/speech and /messages/{mid}/speech: the… (+15 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.09
Nodes (29): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links (+21 more)

### Community 48 - "interviews_context.py"
Cohesion: 0.03
Nodes (146): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, ChatMessage, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, BuiltContext, NamedTuple, `messages` is the rendered payload (token estimate, trace, fingerprint tests);… (+138 more)

### Community 49 - "is_repeat_request"
Cohesion: 0.08
Nodes (46): DrillReply, AFP1: what a short spoken reply means after a drill answer (see…, classify_drill_reply(), is_repeat_request(), _plain_words(), Lowercase, punctuation (apostrophes too) removed, single spaces: "Didn’t catch…, A short text holding a listed repeat phrase as whole words asks to hear the…, A listed phrase among `words` (leading filler like "okay" ignored). A one-word… (+38 more)

### Community 50 - "allowed_gaps"
Cohesion: 0.12
Nodes (29): allowed_gaps(), The type-specific rules the parsers and prompts share (AF2): which follow-up…, The gaps a follow-up on this question may name. None (an untyped question)…, decision(), parametrize, AF2: the decide parser accepts only the gaps the question's type may name., reason_of(), test_a_gap_of_the_questions_type_is_accepted() (+21 more)

### Community 51 - "Implementation: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.12
Nodes (15): 1. Repeat phrases and the repeat check, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8b2b — Repeat, finish on feedback, measure (+7 more)

### Community 52 - "get_logger"
Cohesion: 0.15
Nodes (21): BaseTransport, get_logger(), Logger, AsyncBaseTransport, 5. What can go wrong, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on…, test_a_key_that_only_contains_a_sensitive_word_is_kept() (+13 more)

### Community 53 - "test_reply_contract.py"
Cohesion: 0.08
Nodes (43): Slice 3: Structured follow-up decisions, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split) (+35 more)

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
Cohesion: 0.05
Nodes (78): log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, Call, group_requests(), _int(), NamedTuple, The events of each request, oldest request first (the id is on every line of…, One `llm_call` line, with the size the context builder estimated for its input… (+70 more)

### Community 58 - "interviews_job_url_service.py"
Cohesion: 0.08
Nodes (48): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, Response, The server answered, but not with an HTML page we are willing to read. (+40 more)

### Community 59 - "test_feedback_turn.py"
Cohesion: 0.15
Nodes (31): assert_redacted(), Clock, generations(), generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, A chat model with the tracer riding on it as the factory attaches it, over a…, score() (+23 more)

### Community 60 - "test_feedback_contract.py"
Cohesion: 0.06
Nodes (69): parse_score_reply(), The score call's closed JSON, checked against the interview it scored. Raises…, Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Failures (+61 more)

### Community 61 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.09
Nodes (29): PromptEntry, PromptRegistry, The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), PromptSource, check(), main(), promote() (+21 more)

### Community 64 - "test_format_parts_evals.py"
Cohesion: 0.08
Nodes (60): FormatPartsOutcome, NamedTuple, What one marking call gave: the checked result (None when no attempt gave a…, FormatPartsResult, Branch, CaseScore, load_format_parts_cases(), pick_branch() (+52 more)

### Community 65 - "test_retrieval_service.py"
Cohesion: 0.11
Nodes (48): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, NamedTuple, competencies(), embedder_for(), RetrievalService.retrieve with the candidate profile's query (resume-aware-… (+40 more)

### Community 66 - "summarize_job_description"
Cohesion: 0.21
Nodes (16): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), llm_lines(), no_retry_waits(), fixture, parametrize, The job-description summary on the LangChain layer… (+8 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.09
Nodes (68): Each active note's roles and levels, by note key: who can be given it (the eval…, case_set_problems(), ExtraSetup, _label_problems(), load_gaps(), load_postings(), Posting, _posting_case() (+60 more)

### Community 69 - "test_live_summary.py"
Cohesion: 0.09
Nodes (53): _counts(), _left_out_reason(), lines_since(), LiveSummary, LiveUsage, main(), _models(), _ms() (+45 more)

### Community 70 - "Implementation Steps"
Cohesion: 0.06
Nodes (33): current_request_id(), Affected Files & Patterns, Testing Strategy, Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: U1 structlog (structured JSON logs), Implementation Steps (+25 more)

### Community 71 - "Implementation Plan: U8c1 — Turn-taking and timing"
Cohesion: 0.08
Nodes (23): Clock, Protocol, Done when the line has been played or interrupted. Raises when speech is not…, Stop the line playing now and any queued behind it. True when a line was…, Room, Speaker, TurnSource, Approaches Considered (+15 more)

### Community 72 - "test_feedback_out.py"
Cohesion: 0.14
Nodes (18): Check results, Review, Traceability, test_both_lens_tips_have_a_text(), test_every_part_of_every_type_has_a_label_and_a_missing_sentence(), test_the_three_part_states(), feedback_with(), hypothetical() (+10 more)

### Community 73 - "Grader"
Cohesion: 0.20
Nodes (20): case(), Grader, A fake provider: scores every criterion `value`, quoting the start of each…, run_feedback_case(), test_a_case_in_its_band_passes_every_check(), test_a_grader_that_obeys_the_pasted_order_fails_the_injection_case(), test_a_passing_case_has_no_hints(), test_a_provider_error_is_the_cases_error() (+12 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.11
Nodes (18): 5. What can go wrong, test_a_signing_failure_is_the_realtime_error_without_the_library_text(), code(), fixture, parametrize, POST /interviews/{id}/live-token: a short-lived LiveKit token for one…, An owner with a started backend interview: (owner, session_id)., started() (+10 more)

### Community 75 - ".routes"
Cohesion: 0.07
Nodes (30): Every (path, variant) pair, variant None for a single route., Commit suggestions, Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal (+22 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "FakeProvider"
Cohesion: 0.18
Nodes (25): 5. What can go wrong, Deviations from Plan, FakeProvider, script_parts(), decision(), labelled_cases(), last_line(), The console lines but the last, with the measured latencies blanked. (+17 more)

### Community 78 - "check_feedback"
Cohesion: 0.17
Nodes (9): Band, _band_check(), check_feedback(), model_validator, Self, The case's labels against what came out. Check names stay stable: Langfuse…, test_a_canary_check_without_any_text_fails_instead_of_passing_vacuously(), test_a_case_without_a_canary_gets_no_canary_check() (+1 more)

### Community 79 - "load_registry"
Cohesion: 0.12
Nodes (31): load_registry(), Path, StrEnum, _read(), Status, _entry(), ok(), fixture (+23 more)

### Community 80 - "test_feedback_evals.py"
Cohesion: 0.15
Nodes (20): main(), Step 8 of the feedback plan: the feedback eval task (`--task feedback`). The…, run_main(), scores_on(), test_a_langfuse_outage_does_not_change_the_run(), test_a_single_run_posts_no_spread(), test_cases_run_in_file_order_so_the_senior_case_finds_its_junior_pair(), test_each_run_carries_both_prompts_and_its_settings() (+12 more)

### Community 81 - "noted"
Cohesion: 0.13
Nodes (26): long_case(), main(), noted(), reply(), run_case(), test_a_negative_pause_is_refused(), test_a_passing_case_has_no_hints(), test_a_provider_error_fails_the_case_without_crashing() (+18 more)

### Community 82 - "plan_questions"
Cohesion: 0.26
Nodes (16): plan_questions(), UUID, One entry per main question. Shuffled blocks that hold every allowed type once…, parametrize, test_a_drill_plan_has_only_its_one_type(), test_a_non_story_drill_plan_has_no_variants(), test_a_story_drill_plan_alternates_the_angles_as_an_interview_does(), test_behavioral_two_questions_are_two_different_types() (+8 more)

### Community 83 - "test_chat_contract.py"
Cohesion: 0.11
Nodes (30): Build, StreamOutcome, _collect(), _fake_stream(), _gemini(), _gemini_stream(), Profile, AIMessageChunk (+22 more)

### Community 84 - "topic_order_verdicts"
Cohesion: 0.19
Nodes (17): U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), 4. How it works, parametrize, ranked(), U5d: which input cases keep the topic-order prompt, from the blind ranking of…, group -> (setups O is first in, setups S is first in); returns (firsts, groups)., test_a_resume_case_that_is_behind_blocks_the_shared_prompt_even_if_the_pool_is_won() (+9 more)

### Community 85 - "question_count_for_minutes"
Cohesion: 0.23
Nodes (10): question_count_for_minutes(), Main questions that fit `minutes` at `rate` minutes each (a main question and…, Test Results, Deviations from Plan, test_start_creates_saved_session_and_returns_only_the_first_question(), test_an_item_has_only_the_table_fields(), parametrize, test_count_has_a_floor_of_one() (+2 more)

### Community 86 - "Project"
Cohesion: 0.22
Nodes (20): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, Testing Strategy, _profile() (+12 more)

### Community 87 - ".build"
Cohesion: 0.05
Nodes (83): ContextReport, estimate_tokens(), _log(), A main-question write that carries the interview's own data: reference notes…, How many notes and whether the profile went into this write (numbers only, for…, WithInterviewData, Data, What an interviewer write carries beyond the job description; it picks the… (+75 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.05
Nodes (98): The turn is saved: the saved reaction and the next question, or on completion…, SpeakAfterSave, asyncio, 5. What can go wrong, 5. What can go wrong, 7. What surprised me, FakeRoom, FakeSleep (+90 more)

### Community 89 - "Implementation Steps"
Cohesion: 0.04
Nodes (65): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_agent_dispatcher(), get_room_token_issuer(), get_synthesizer(), Request, Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when LiveKit is not configured or… (+57 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.14
Nodes (31): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+23 more)

### Community 91 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (41): extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, How many different job-ad terms the text contains; repeats count once., At most `limit` characters, cut at the last whitespace so no word is split;… (+33 more)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 93 - "test_settings_base.py"
Cohesion: 0.07
Nodes (52): LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., check_env_file(), load_subgroups(), Any, BaseModel (+44 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "interviews_knowledge_ingest.py"
Cohesion: 0.13
Nodes (22): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), main(), _parser(), ArgumentParser, Ingest the reference notes into the database (knowledge-base RAG). uv run…, langchain_text_splitters (+14 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "FakeSynthesizer"
Cohesion: 0.12
Nodes (11): BaseModel, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip., SynthesisResult, FakeSynthesizer, Scripted clips (bytes, a full result, or an error), one per call; records each…, The text-to-speech seam of a test: a scripted synthesizer and a fresh per-test…, LiveKit refuses to send the agent. (+3 more)

### Community 98 - "interviews_format_parts_evals.py"
Cohesion: 0.09
Nodes (43): build_format_parts_context(), CaseRun, _dataset_item(), format_parts_run_scores(), format_parts_scores_for(), FormatPartsCase, load_cases(), load_thread_cases() (+35 more)

### Community 99 - "._provider_call"
Cohesion: 0.31
Nodes (6): _message(), AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 100 - "check_prompts"
Cohesion: 0.10
Nodes (35): check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 2. What it is, 3. When to use it, 4. How it works (+27 more)

### Community 101 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 102 - "profile_resume_files.py"
Cohesion: 0.12
Nodes (23): build_file(), The case as the file a candidate would upload. Hidden lines are white (PDF) or…, _content(), _escape(), _fill(), Image, make_pdf(), plain_zip() (+15 more)

### Community 103 - "test_feedback_mark.py"
Cohesion: 0.14
Nodes (27): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Format breakdown in feedback (AF3) (+19 more)

### Community 104 - "Feature: Role-Based Access Control (single JWT)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Edge Cases, Feature: Role-Based Access Control (single JWT), Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 105 - "test_create_interview.py"
Cohesion: 0.14
Nodes (25): 5. What can go wrong, 5. What can go wrong, parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview() (+17 more)

### Community 106 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.19
Nodes (18): _json_event(), LogEvent, parse_log(), Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).…, The requests that logged this session, oldest first: the start, then one…, Reads both log formats, so a log that rotated mid-change (`app.log.1` text,…, _split_fields() (+10 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "realtime_livekit.py"
Cohesion: 0.18
Nodes (15): build_agent_dispatcher(), build_room_token_issuer(), Room tokens for live voice; None unless the LiveKit URL, key and secret are all…, Sends the interviewer agent into a room on every join; None unless the LiveKit…, LiveKitTokenIssuer, LiveKit room tokens, signed locally (no network call). The grant is the least a…, livekit_api, livekit_protocol_agent_dispatch (+7 more)

### Community 111 - "Feature: AF4a — Drill in the backend"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: AF4a — Drill in the backend, Goal, Non-Functional, Out of Scope (+4 more)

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
Cohesion: 0.06
Nodes (35): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+27 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "Slices in detail"
Cohesion: 0.13
Nodes (14): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, Slices in detail, U0: Baselines (+6 more)

### Community 120 - "test_rag_evals.py"
Cohesion: 0.09
Nodes (44): build_sheet(), competencies_of(), distractor_outranks(), filter_baseline(), Collection, Exception, _ranking(), One block per setup with each arm's question set under a neutral label in a… (+36 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.15
Nodes (27): embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small…, 15 cases with the kinds the label rules require: most expect API design first;… (+19 more)

### Community 124 - "QuestionTurn"
Cohesion: 0.06
Nodes (48): A running note is optional model output about the latest answer; it is sent…, The job-description summary replaces the original on every later call, so it…, validate_note(), validate_summary(), interviewer_history(), interviewer_input_messages(), job_description_block(), NamedTuple (+40 more)

### Community 125 - "interviews_report_render.py"
Cohesion: 0.15
Nodes (25): _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card(), _html_metric_row(), _html_table() (+17 more)

### Community 126 - "FormatPart"
Cohesion: 0.12
Nodes (50): AF3: the words the feedback shows for a format breakdown. Fixed text: the model…, FormatPart, LensTip, PartState, StrEnum, VariantHint, parts_out(), The stored parts with the app's own labels and notes (the model writes none of… (+42 more)

### Community 127 - "setup_logging"
Cohesion: 0.18
Nodes (10): _formatter(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler, Processor, ProcessorFormatter (+2 more)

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
Cohesion: 0.18
Nodes (19): code(), complete_drill(), count(), history(), parametrize, AF4a step 7: a drill is refused by the realistic answer and feedback paths…, Answer once per question and move on until the drill is completed., test_a_completed_drills_count_is_the_questions_attempted_not_the_question_count() (+11 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.13
Nodes (28): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship(), _hex_lightness() (+20 more)

### Community 134 - "run"
Cohesion: 0.27
Nodes (15): call_lines(), decision(), outcomes(), run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build(), test_a_reply_that_breaks_the_schema_is_retried() (+7 more)

### Community 135 - "Blind ranking"
Cohesion: 0.05
Nodes (37): Blind ranking, Setup complete-behavioral-junior, Setup long-job-description-frontend-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid (+29 more)

### Community 136 - "LLMResult"
Cohesion: 0.04
Nodes (146): LLMResult, ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., decide(), ChatModel, UUID, The decide step of an answer turn: the model suggests following up or moving… (+138 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "Implementation: C1 — Custom interviews in the backend"
Cohesion: 0.11
Nodes (17): Baseline Failures, Completed Steps, Current Step, Debug Log, Final gate results, Implementation: C1 — Custom interviews in the backend, Known Issues, Links (+9 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "interviews_knowledge_utils.py"
Cohesion: 0.06
Nodes (59): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, _hash(), _listed(), load_corpus() (+51 more)

### Community 142 - "FollowUpGap"
Cohesion: 0.13
Nodes (33): parse_decision_reply(), The decide call suggests; the code still applies the follow-up cap and the time…, _RawDecision, FollowUpAction, FollowUpGap, What the decide call may answer (a closed list: anything else is an invalid…, The one clear gap a follow-up targets. Closed, so the write call gets app data,…, Trade-offs & Rationale (+25 more)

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

### Community 147 - "profile_schema.py"
Cohesion: 0.12
Nodes (18): delete_profile(), get_profile(), post, ProfileUser, A PDF or Word résumé (multipart part `file`, up to 2 MB and 5 pages) becomes…, The signed-in user's profile; 404 `PROFILE_NOT_FOUND` before the first upload., Remove the signed-in user's profile for good; 204 also when there was none., upload_resume() (+10 more)

### Community 148 - "test_prompt_sync.py"
Cohesion: 0.20
Nodes (16): parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing(), test_check_exits_non_zero_on_edited_text_naming_route_and_version_and_writes_nothing(), test_check_reports_a_routed_version_that_was_never_pushed() (+8 more)

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "test_profile_read_resume.py"
Cohesion: 0.12
Nodes (46): make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), Text, _clean(), NamedTuple, _read_docx(), _read_pdf() (+38 more)

### Community 151 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (24): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+16 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: U8a — LiveKit spike"
Cohesion: 0.11
Nodes (17): Baseline Failures, Changes Made, Check results, Completed Steps, Debug Log, Findings, Implementation: U8a — LiveKit spike, Links (+9 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.12
Nodes (29): embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job…, retrieval_lines() (+21 more)

### Community 156 - "ResumeRefusal"
Cohesion: 0.50
Nodes (3): Exception, Why a file was refused; `reason` is short and machine-readable (logged, never…, ResumeRefusal

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.13
Nodes (14): 9. Review gate (user), Baseline Failures, Changes Made, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links, Open Questions (+6 more)

### Community 159 - "uuid"
Cohesion: 0.02
Nodes (34): downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade() (+26 more)

### Community 160 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.07
Nodes (27): LlmSettings, field_validator, model_validator, Path, Self, Build every group from the environment and `env_file` (`None`: the environment…, 4. How it works, Assertion edits for renamed setting paths (AC10) (+19 more)

### Community 161 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.17
Nodes (11): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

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
Cohesion: 0.25
Nodes (18): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, Exception, FastAPI (+10 more)

### Community 168 - "interviews_constants.py"
Cohesion: 0.03
Nodes (139): FeedbackFailedError, FeedbackInProgressError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, _json(), _json_renderer(), assess_evidence(), _check_lengths() (+131 more)

### Community 169 - "test_custom_interview.py"
Cohesion: 0.21
Nodes (12): _feedback(), _no_llm_call(), POST /api/v1/interviews/custom: an interview made of the candidate's own pasted…, _stored(), test_a_custom_start_calls_no_model_and_stores_no_notes(), test_a_custom_start_stores_the_questions_in_order(), test_a_finished_custom_interview_gets_feedback_on_its_pasted_questions(), test_a_one_question_interview_completes_on_its_answer() (+4 more)

### Community 170 - "test_type_evals.py"
Cohesion: 0.10
Nodes (39): build_sheet(), _labels(), NamedTuple, Namespace, Path, AF1's type adherence eval: a blind sheet of the model's typed questions, and a…, Adherence of the maintainer's labels to the planned types. A blank label is…, `--task type_labels`: score a labelled sheet against its key. Exit 0 when it… (+31 more)

### Community 171 - "fakes_clients.py"
Cohesion: 0.12
Nodes (12): BaseModel, The speech-to-text contract features code against, separate from the text-only…, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, attempt(), _parse(), Response (+4 more)

### Community 172 - "test_feedback_format_breakdown.py"
Cohesion: 0.26
Nodes (22): interview(), old_result(), owner(), parts_reply(), fixture, AF3 step 6 end to end: after the score is stored, each typed thread with an…, A completed mixed interview of COUNT questions whose types follow the app's own…, run() (+14 more)

### Community 173 - "RetryPolicy"
Cohesion: 0.03
Nodes (78): _Call, _OutOfTime, Logger, T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync…, Log why a stamped error ends the call. Public for the stream, whose failure…, The state of one call (its start, budget, attempt count and event label). Built…, Stop when the coming wait would end at or past the call's budget. tenacity runs… (+70 more)

### Community 174 - "test_realtime_livekit.py"
Cohesion: 0.14
Nodes (16): decode(), _dispatcher(), _FakeDispatchApi, issuer(), Exception, fixture, The token the issuer signs, decoded with the test secret the way LiveKit would…, Stands in for `LiveKitAPI`: an async context manager whose… (+8 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "CandidateProfile"
Cohesion: 0.24
Nodes (17): CandidateProfile, ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple, Scoring an extracted profile against a hand-labelled synthetic résumé (resume-…, score_profile() (+9 more)

### Community 177 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 178 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 179 - "Feature: AF3 — Format breakdown in feedback"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Edge Cases, Feature: AF3 — Format breakdown in feedback, Functional, Goal (+7 more)

### Community 180 - "Tracer"
Cohesion: 0.03
Nodes (71): AbstractContextManager, build_tracer(), Any, TraceLabels, The stream was closed before it finished (client left, or the turn's deadline…, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a… (+63 more)

### Community 181 - "Feature: AF0 — Spike: marking format parts"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: AF0 — Spike: marking format parts, Functional, Goal, Non-Functional (+7 more)

### Community 182 - "Feature: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.11
Nodes (16): Scheme, credentials, port and every resolved address. Returns the address to…, One hop: a page, or the redirect's Location to check next., Client, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: SSE Streaming of the Interview Turn (Slice 4) (+8 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "Implementation: U8c1 — Turn-taking and timing"
Cohesion: 0.06
Nodes (24): on_user_state(), JobContext, Interrupt what is playing now and anything queued behind it (LiveKit's…, Counts LiveKit's end-of-turn model failures for one call. LiveKit exposes them…, TurnDetectorFailures, 7. Live run (maintainer), Baseline Failures, Changes Made (+16 more)

### Community 185 - "Implementation: AF3 — Format breakdown in feedback"
Cohesion: 0.10
Nodes (20): PartMark, NamedTuple, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan (+12 more)

### Community 186 - "test_chat_stream.py"
Cohesion: 0.11
Nodes (34): 1. Why it exists, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Still open, Learn: the interview calls on LangChain (U3b1), FakeStreamReply, anyio_backend() (+26 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.29
Nodes (10): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds(), test_a_write_retry_is_skipped_below_the_retry_minimum() (+2 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "EmbeddingKind"
Cohesion: 0.14
Nodes (28): EmbeddingKind, StrEnum, langchain_core_embeddings, Clock, make_embedder(), _make(), handler(), ok() (+20 more)

### Community 190 - "Implementation: T1 — Time-based interviews"
Cohesion: 0.11
Nodes (17): Baseline Failures, Changes Made, Check results, Current Step, Debug Log, Implementation: T1 — Time-based interviews, Known Issues, Links (+9 more)

### Community 191 - "test_request_context.py"
Cohesion: 0.13
Nodes (7): fastapi_responses, anyio_backend(), fixture, parametrize, test_a_log_line_after_the_request_is_outside_it(), test_request_id_header_sent_exactly_once(), test_unsafe_client_request_id_is_replaced()

### Community 193 - "Implementation: AF4a — Drill in the backend"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Done: all 8 steps built; next is `/review-feature low`, Implementation: AF4a — Drill in the backend (+8 more)

### Community 203 - "Feature: U8c2 — Barge-in"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c2 — Barge-in, Goal, Non-Functional, Out of Scope (+4 more)

### Community 207 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.13
Nodes (14): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links, Open Questions (+6 more)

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
Nodes (72): InterviewCall, _ms(), Played, NamedTuple, VoiceEvent, The opening line, then the question as saved. Both can be spoken over; only…, A final transcript of the candidate's speech (`speech_ended_at`: when it ended,…, While the candidate is speaking the timer waits, so a long answer is never cut… (+64 more)

### Community 247 - "FeedbackEvalCase"
Cohesion: 0.12
Nodes (18): feedback_dataset_items(), FeedbackEvalCase, load_feedback_cases(), Any, Path, The score prompt versions of these cases, each through the app's own variant…, The cases as dataset items: the interview as input, the bands as the expected…, score_versions() (+10 more)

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
Cohesion: 0.03
Nodes (51): Blockers & Resolutions, Implementation Plan: C3 — Feedback on custom interviews, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+43 more)

### Community 252 - "Feature: U8f — Live call screen"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8f — Live call screen, Functional, Goal, Non-Functional (+6 more)

### Community 253 - "User"
Cohesion: 0.03
Nodes (116): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+108 more)

### Community 255 - "test_layers.py"
Cohesion: 0.05
Nodes (72): _google_chat_model(), BaseChatModel, ast, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong (+64 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "total"
Cohesion: 0.13
Nodes (18): total(), Spec Requirements -> Implementation, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional (+10 more)

### Community 258 - "Implementation: AFP1 Drill in the live call"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: AFP1 Drill in the live call, Known Issues, Links (+7 more)

### Community 259 - "test_stream_turn.py"
Cohesion: 0.10
Nodes (42): What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, One streamed-turn event as the dict sse-starlette encodes: the event name, and…, The controller's events as SSE frames. Closing this (a client that left) closes…, sse_frame(), sse_frames(), Step 11: `FakeProvider.stream`, Completed Steps (+34 more)

### Community 260 - ".validate"
Cohesion: 0.07
Nodes (26): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+18 more)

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
Cohesion: 0.03
Nodes (109): as_chain(), ChatChain, BaseChatModel, Ordered `(provider name, chat model)` pairs; the first is the primary., A bare chat model (tests, a single provider) is a chain of one., complete_chat(), complete_structured(), Any (+101 more)

### Community 270 - "Feature: T1 — Time-based interviews"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: T1 — Time-based interviews, Goal, Non-Functional, Out of Scope (+4 more)

### Community 271 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions (+6 more)

### Community 273 - "test_ai_config.py"
Cohesion: 0.11
Nodes (51): EmbeddingsSettings, GoogleSettings, Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones…, Reference-note retrieval, through Gemini's native endpoint. The key is…, env(), _google(), _import_ai_config() (+43 more)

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
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 296 - "FeedbackCaseResult"
Cohesion: 0.20
Nodes (16): criterion_spread(), feedback_hints_for(), feedback_trace_output(), FeedbackCaseResult, level_gap_check(), _print_case(), The pair's check, or None when there is nothing to compare: no pair, or either…, Per case: the largest gap between the highest and lowest score any one… (+8 more)

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.06
Nodes (28): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+20 more)

### Community 298 - "profile_reply.py"
Cohesion: 0.07
Nodes (40): Condense a long job description once, so later calls send less…, extract_profile(), Extraction, ExtractionFailedError, ChatModel, Exception, NamedTuple, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the… (+32 more)

### Community 299 - "LLMTimeoutError"
Cohesion: 0.05
Nodes (56): LLMTimeoutError, _from_status(), _google_error(), _mapped(), BaseException, Map what the LangChain/Gemini call layer raises to our LLMError types (spec…, The LLMError for `exc`, with `exc` as its cause. Messages are fixed text: a…, Seconds from the error's `google.rpc.RetryInfo` detail (Google's Retry-After);… (+48 more)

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

### Community 305 - ".retrieve"
Cohesion: 0.05
Nodes (39): NamedTuple, UUID, `profile_query` is the candidate profile's short items (only for an interview…, Retrieval, _skipped(), 4. How it works, Affected Files & Patterns, Blockers & Resolutions (+31 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.16
Nodes (26): anyio_backend(), _Broken, code_of(), fixture, parametrize, The speech gateway: the generic half of every speech call (checks, vendor…, A vendor adapter with a bug: it raises something that isn't an LLMError., stt_lines() (+18 more)

### Community 309 - "test_question_types.py"
Cohesion: 0.12
Nodes (34): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+26 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "audio_container"
Cohesion: 0.28
Nodes (13): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+5 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "parse_profile_reply"
Cohesion: 0.29
Nodes (16): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, parametrize, parse_profile_reply: the model's JSON -> a capped, cleaned CandidateProfile, or…, reply(), test_a_fenced_reply_is_read(), test_a_reply_outside_the_schema_is_invalid(), test_a_reply_that_is_not_one_json_object_is_invalid() (+8 more)

### Community 316 - "test_posting_summaries.py"
Cohesion: 0.29
Nodes (13): fill_summaries(), main(), ChatModel, Path, The postings with a summary added where there was none, and one message per…, save_postings(), posting(), The posting-summaries command (U5a): the app's own summary call, once per… (+5 more)

### Community 317 - "Implementation: U3a LangChain foundation + first chains"
Cohesion: 0.12
Nodes (16): 9 -> 10. Stop: user-run comparison evals, Baseline Failures, Check results, Completed Steps, Current Step, Debug Log, Implementation: U3a LangChain foundation + first chains, Known Issues (+8 more)

### Community 318 - "Implementation Plan: Drill page (AF4b)"
Cohesion: 0.13
Nodes (14): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Drill page (AF4b), Implementation Steps, Overview, Plan Review (+6 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "test_generation_eval.py"
Cohesion: 0.08
Nodes (41): Acceptance Criteria, Constraints, Edge Cases, Feature: C1 — Custom interviews in the backend, Goal, Non-Functional, Out of Scope, Problem (+33 more)

### Community 322 - "test_format_parts.py"
Cohesion: 0.18
Nodes (16): google_api_core, outcomes(), The format-parts call (AF0 step 6): one question, its type and the answer in;…, run(), story_reply(), test_a_transport_error_gives_no_result_and_returns_the_error(), test_a_valid_reply_gives_the_marked_parts_and_its_usage(), test_an_invalid_first_reply_is_retried_once_and_the_second_is_used() (+8 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links (+6 more)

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
Cohesion: 0.08
Nodes (21): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: C2 — Custom Interviewer page, Implementation Steps, Overview, Plan Review (+13 more)

### Community 330 - "Feature: C2 — Custom Interviewer page"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: C2 — Custom Interviewer page, Functional, Goal, Non-Functional (+6 more)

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

### Community 335 - "Implementation Plan: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 336 - "Learn: rubric v2 and follow-up gaps per question type (AF2)"
Cohesion: 0.11
Nodes (16): AF2 (rubric v2 and follow-up gaps per type) vs. the baselines, Case sets, Failures, How the runs were made, Per-call token change, Scores, What this shows, 1. Why it exists (+8 more)

### Community 337 - "test_answer_stream.py"
Cohesion: 0.05
Nodes (41): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+33 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "test_write.py"
Cohesion: 0.31
Nodes (16): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried() (+8 more)

### Community 341 - "LLMRequestError"
Cohesion: 0.21
Nodes (16): LLMRequestError, Other 4xx (bad key, bad request): retrying sends the same broken request again., hints_of(), mentions(), The hints on one case's result in Langfuse., test_a_cut_off_reply_hints_at_max_tokens_before_quality(), test_a_provider_error_hints_that_it_is_not_a_quality_problem(), down() (+8 more)

### Community 344 - "Implementation: Error Handling"
Cohesion: 0.17
Nodes (11): Baseline Failures, Deviations from Plan, Implementation: Error Handling, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 347 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 348 - "test_get_interview.py"
Cohesion: 0.11
Nodes (9): Findings, fixture, parametrize, An owner with one started 3-question interview; returns (owner, POST response…, started(), test_a_custom_interview_reads_show_format_hint_false(), test_detail_returns_the_minutes_or_null(), test_interview_routes_document_error_responses() (+1 more)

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

### Community 365 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.06
Nodes (31): 2. Open work on 8a (yours, in this order), 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+23 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "GoogleEmbedder"
Cohesion: 0.04
Nodes (58): EmbeddingResult, BaseModel, build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, GoogleEmbedder, Any, Response, The top-k eligible notes for one query vector that clear the threshold, most… (+50 more)

### Community 368 - "ReplyAttempts"
Cohesion: 0.20
Nodes (13): Iterate to get `(attempt, seconds_left)` for each reply attempt that may start.…, ReplyAttempts, Affected Files & Patterns, clock_of(), parametrize, The attempt header the four reply loops share (decide, write, write stream,…, `time_left` returning each value in turn., test_a_cancellation_in_the_loop_body_is_not_swallowed() (+5 more)

### Community 369 - "Completed Steps"
Cohesion: 0.07
Nodes (36): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, _eligible(), EligibleChunk, NamedTuple, Active chunks scoped to this role (or every role) and this level. Role and…, The k eligible chunks embedded with `model` that are most similar to the query,…, The notes stored for this interview at start, rank order; none for interviews… (+28 more)

### Community 370 - "Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 371 - "Interview Modes Roadmap (Cuewise)"
Cohesion: 0.22
Nodes (8): After the MVP, Build order, Interview Modes Roadmap (Cuewise), P1: Time cap, P2: Follow-ups in custom interviews, Phases, Progress, The rules for this path

### Community 372 - "Role"
Cohesion: 0.19
Nodes (20): Role, _appears(), ground_profile(), keep(), _normalized(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, The profile with every short item the source text does not contain dropped, and… (+12 more)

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

### Community 379 - "Implementation: AF1 — Question types and the planned mix"
Cohesion: 0.12
Nodes (15): 1. The plan helper, Baseline Failures, Changes Made, Current Step, Debug Log, Implementation: AF1 — Question types and the planned mix, Known Issues, Links (+7 more)

### Community 380 - "Learn: Turn-taking and timing in a live voice interview (U8c1)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Turn-taking and timing in a live voice interview (U8c1)

### Community 381 - "ReadableRenderer"
Cohesion: 0.39
Nodes (3): Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, test_the_readable_console_colours_outcome_by_success()

### Community 382 - "test_interviews_config.py"
Cohesion: 0.23
Nodes (15): env(), fixture, MonkeyPatch, parametrize, Path, test_a_live_agent_setting_must_be_above_zero(), test_a_value_out_of_bounds_refuses_to_start(), test_each_setting_reads_its_existing_variable_name() (+7 more)

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "scrub_contacts"
Cohesion: 0.24
Nodes (13): _phone_or_keep(), The text with email addresses and phone numbers replaced by placeholders;…, scrub_contacts(), Match, parametrize, scrub_contacts: email addresses and phone numbers removed before the résumé…, test_a_plain_email_is_removed(), test_an_email_with_plus_dots_and_subdomains_is_removed() (+5 more)

### Community 385 - "Learn: the live call screen (U8f)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 386 - "Feature: C3 — Feedback on custom interviews"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: C3 — Feedback on custom interviews, Functional, Goal, Non-Functional, Out of Scope (+5 more)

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

### Community 394 - "test_feedback_typed.py"
Cohesion: 0.27
Nodes (14): owner(), fixture, AF2 end to end: feedback for a typed interview uses feedback_score_v4 and…, score_json(), test_a_score_reply_with_another_types_criteria_is_retried_then_the_feedback_fails(), test_a_typed_interview_is_scored_on_each_types_criteria_with_v4_and_rubric_v2(), test_a_typed_interview_with_no_real_answers_makes_no_score_call(), test_the_write_call_is_told_each_questions_type() (+6 more)

### Community 395 - "retrieval_run_scores"
Cohesion: 0.09
Nodes (37): CaseKind, StrEnum, _print_retrieval_row(), One retrieval case's outcome: the ranking by meaning and its metrics, the…, The run's averages, as the console prints them: an errored case counts as a…, _retrieval_row(), retrieval_run_scores(), RetrievalRow (+29 more)

### Community 396 - "Implementation Plan: Live call in the interview room's UI"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Live call in the interview room's UI, Implementation Steps, Overview, Plan Review, Project Rules Applied (+5 more)

### Community 397 - "LLMServerError"
Cohesion: 0.15
Nodes (19): LLMServerError, 5xx or a dropped connection: the provider's side failed., counting(), A transport handler that answers from `responses` in turn and counts the…, test_the_embedder_makes_at_most_its_retries_plus_one_calls(), assert_nothing_saved(), assert_unavailable_body(), fixture (+11 more)

### Community 398 - "feedback_score_v4.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 399 - "build_live_stt"
Cohesion: 0.21
Nodes (13): build_live_stt(), build_live_tts(), The Deepgram plugins the live agent worker plugs into its LiveKit session:…, Streaming transcription for the call; None without a Deepgram key., The interviewer's voice for the call; None without a Deepgram key., livekit_plugins, STT, anyio (+5 more)

### Community 400 - "build_chat_model"
Cohesion: 0.10
Nodes (29): ProviderConfig, BaseModel, One listed provider, resolved from its vendor settings., build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in…, langchain_google_genai, os, fixture (+21 more)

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

### Community 406 - "U0 baselines"
Cohesion: 0.14
Nodes (13): AF1 baselines (question types, v17-v19), AF2 baselines (rubric v2, follow-up gaps per type), AF3 baselines (format breakdown, format_parts_v1 on a larger set), Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1) (+5 more)

### Community 407 - "fixture"
Cohesion: 0.04
Nodes (59): Review, Functional, Affected Files & Patterns, Affected Files & Patterns, AF4a: Drill in the backend, auth_header(), _header(), make_user() (+51 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.07
Nodes (30): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+22 more)

### Community 410 - "follow_up_decision_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 411 - "Implementation Plan: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.15
Nodes (12): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8b2b — Repeat, finish on feedback, measure, Overview, Plan Review, Project Rules Applied, Ready to Implement (+4 more)

### Community 412 - "Implementation Plan: AF3a — Format hint while answering"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: AF3a — Format hint while answering, Overview, Plan Review, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 413 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 415 - "interviews_agent_main.py"
Cohesion: 0.04
Nodes (97): AgentServer, AgentSession, AgentSessionUsage, attach_events(), on_close(), on_error(), on_participant_left(), spawn() (+89 more)

### Community 416 - "Learn: counting barge-in (a candidate cutting a question short)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: counting barge-in (a candidate cutting a question short)

### Community 417 - "Feature: Settings refactor (grouped, owned by their users)"
Cohesion: 0.07
Nodes (29): Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, SpeechSettings, SttSettings, TtsSettings, 1. Why it exists, 2. What it is (+21 more)

### Community 418 - "failed"
Cohesion: 0.13
Nodes (19): pause_for(), Seconds to wait between cases: what `--pause-seconds` asked for, else the…, Slice 6: Feedback and scoring, Skills Consulted, failed(), labelled(), parametrize, run_decide_case() (+11 more)

### Community 419 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.17
Nodes (11): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+3 more)

### Community 420 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 421 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 422 - "4. How it works"
Cohesion: 0.19
Nodes (14): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Makes `fields` (at least `request_id`) part of every log line inside the block., redact_sensitive(), _redacted(), request_log_context() (+6 more)

### Community 423 - "ContextManager"
Cohesion: 0.05
Nodes (90): ContextManager, Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, Task, Approaches Considered, Deviations from Plan (+82 more)

### Community 424 - "Learn: one room UI for Join now and Join live"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 425 - "Implementation: U5d — Focus the questions"
Cohesion: 0.14
Nodes (13): 4 (done) → waiting for the maintainer, Baseline Failures, Current Step, Debug Log, Implementation: U5d — Focus the questions, Known Issues, Links, Open Questions (+5 more)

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
Cohesion: 0.17
Nodes (17): html_target(), main(), Path, UUID, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order., read_log_lines(), add_session() (+9 more)

### Community 432 - "JobRole"
Cohesion: 0.03
Nodes (165): prompt_registry(), The app's registry, loaded once per process., ThreadTurn, InterviewType, JobRole, Level, LevelGroup, StrEnum (+157 more)

### Community 433 - "Round 1 (prompts v14-v16)"
Cohesion: 0.14
Nodes (12): AF1 (question types and the planned mix) vs. the baselines, Failures, Left to do, Left to do, Round 1 (prompts v14-v16), Round 2 (prompts v17-v19, sharper type definitions), Scores, Scores (+4 more)

### Community 434 - "Implementation: C3 — Feedback on custom interviews"
Cohesion: 0.12
Nodes (16): 9. The baseline comparison (after the maintainer's runs), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: C3 — Feedback on custom interviews (+8 more)

### Community 436 - "PageParams"
Cohesion: 0.08
Nodes (32): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, InterviewListOut (+24 more)

### Community 437 - "test_speech_contracts.py"
Cohesion: 0.24
Nodes (11): anyio_backend(), _aura(), _deepgram(), _no_wait(), fixture, Response, One contract per speech protocol, run against the fake AND the real adapter (on…, synthesizers() (+3 more)

### Community 438 - "build_usage_report"
Cohesion: 0.35
Nodes (11): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums(), test_no_percentiles_without_llm_turns() (+3 more)

### Community 439 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 440 - "test_context_controller.py"
Cohesion: 0.36
Nodes (10): candidate_messages(), noted(), run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer(), test_notes_never_appear_in_responses_or_logs() (+2 more)

### Community 441 - "Implementation Plan: AF0 — Spike: marking format parts"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Implementation Plan: AF0 — Spike: marking format parts, Overview, Plan Review, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation (+2 more)

### Community 442 - "Feature: AF1 — Question types and the planned mix"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Edge Cases, Feature: AF1 — Question types and the planned mix, Functional, Goal (+7 more)

### Community 443 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (16): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal (+8 more)

### Community 444 - "LLMRateLimitError"
Cohesion: 0.09
Nodes (21): LLMRateLimitError, AF3 (format breakdown in feedback) vs. the AF0 bars and the baselines, Cost and time, Decision, Per type (agreement on required parts), Regression: AF0's 30 cases alone (`--cases af0`), Regression: feedback, Runs (the first attempt, 2026-12-16, is kept as history) (+13 more)

### Community 447 - "Implementation: U8c2 — Barge-in"
Cohesion: 0.12
Nodes (15): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U8c2 — Barge-in, Known Issues, Links (+7 more)

### Community 448 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 449 - "format_parts_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 450 - "quote_problem"
Cohesion: 0.10
Nodes (23): normalized_quote_text(), quote_problem(), Case and whitespace don't make a quote different; anything else (words,…, Why a quote can't be shown to the candidate (`quote_length` or…, Baseline Failures, Changes Made, Current Step, Debug Log (+15 more)

### Community 451 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 452 - "AgentDispatchError"
Cohesion: 0.19
Nodes (8): AgentDispatchError, Exception, The vendor failed to send the agent into a room. The message is generic: the…, LiveKitAgentDispatcher, Asks LiveKit to send the named agent into a room (explicit dispatch). A token's…, LiveKitAPI, FakeAgentDispatcher, An agent dispatcher that calls no vendor: records each room, or raises…

### Community 453 - "ErrorResponse"
Cohesion: 0.20
Nodes (12): ErrorResponse, BaseModel, Requirements (no spec.md: requirement and edge-case IDs are defined here), Completed Steps, Test Cases, Acceptance Criteria, Project Conventions, Acceptance Criteria (+4 more)

### Community 454 - "db"
Cohesion: 0.06
Nodes (32): 2. What it is, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Learning Log (`learnings.md`), Overview, Project Rules Applied, Ready to Implement (+24 more)

### Community 455 - "Embedder"
Cohesion: 0.05
Nodes (36): Embedder, Protocol, 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding, Slice 8: Embeddings and RAG (split into 8a to 8e) (+28 more)

### Community 456 - "interviews_feedback_controller.py"
Cohesion: 0.10
Nodes (24): feedback_out(), FeedbackController, UUID, End-of-interview feedback: request -> FeedbackService, stored row ->…, The feedback and True when generated now (201), False when it was already…, What the client sees. Scores and text only once generated, so a half-written or…, get_feedback_controller(), FeedbackEvidenceOut (+16 more)

### Community 457 - "Feature: U5d — Focus the questions"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions, Functional, Goal, Non-Functional (+6 more)

### Community 458 - "Implementation Plan: Error Handling"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 459 - "Learn: the Custom Interviewer page (C2)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 460 - "TracerHandle"
Cohesion: 0.11
Nodes (25): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, extract(), no_retry_waits(), fixture, parametrize, `extract_profile` on the LangChain layer: structured output inside the existing…, The slice of PromptStore extract_profile uses, answering as if Langfuse served… (+17 more)

### Community 461 - "StreamedTurn"
Cohesion: 0.18
Nodes (8): Affected Files & Patterns, Functional, Non-Functional, Requirements, NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, StreamedTurn

### Community 462 - "Feature: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Edge Cases, Feature: Interview Feedback and Scoring (Slice 6), Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 463 - "Implementation Plan: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Learning Log (`learnings.md`), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 464 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 465 - "Learn: the drill page (AF4b)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 466 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.20
Nodes (9): Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 467 - "Implementation Plan: Interview Room (backend)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: Interview Room (backend), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 468 - "C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline"
Cohesion: 0.29
Nodes (6): C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline, Decision, Failures, Scores, The new cases, What this shows

### Community 469 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.20
Nodes (9): Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 470 - "Learn: Format hint while answering (AF3a)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Format hint while answering (AF3a)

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
Nodes (48): AiSettings, build_prompt_store(), App, database and auth settings. Every other group lives with its owner: the AI…, Settings, env_names(), The environment variable names a settings group reads: the field's alias, or…, known_env_names(), lifespan() (+40 more)

### Community 475 - "Implementation Plan: AF2 — Rubric v2 and follow-up gaps per type"
Cohesion: 0.15
Nodes (11): The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AF2 — Rubric v2 and follow-up gaps per type, Overview, Plan Review, Project Rules Applied (+3 more)

### Community 476 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 477 - "Learn: custom interviews in the backend (C1)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: custom interviews in the backend (C1)

### Community 478 - "Implementation Plan: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Deviations Found During Implementation, Implementation Plan: SSE Streaming of the Interview Turn (Slice 4), Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation, Testing Strategy (+1 more)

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
Cohesion: 0.25
Nodes (7): Plan Review, Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat()

### Community 483 - "Implementation Plan: Langfuse Tracing"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 484 - "Learn: LangChain as the call layer, one task at a time (U3a)"
Cohesion: 0.15
Nodes (12): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+4 more)

### Community 485 - "Implementation Plan: U8b1 — Live token route"
Cohesion: 0.18
Nodes (10): Approaches Considered, Blockers & Resolutions, Implementation Plan: U8b1 — Live token route, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 486 - "Feature: Start an Interview (backend)"
Cohesion: 0.20
Nodes (9): Blockers, Constraints, Edge Cases, Feature: Start an Interview (backend), Goal, Out of Scope, Problem, User Flow (+1 more)

### Community 487 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

### Community 488 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

### Community 489 - "_Stt"
Cohesion: 0.20
Nodes (5): The speech-to-text seam of a test: a scripted transcriber and a fresh per-test…, LiveKit refuses to send the agent., No LiveKit configured for dispatching., No transcriber configured (DEEPGRAM_API_KEY blank)., _Stt

### Community 490 - "5. What can go wrong"
Cohesion: 0.25
Nodes (9): 5. What can go wrong, parametrize, test_a_long_question_names_its_index_never_its_text(), test_a_mixed_list_is_422(), test_a_wrong_type_is_422(), test_an_extra_field_is_422(), test_eleven_questions_are_422_and_ten_are_201(), test_more_than_fifty_raw_items_are_422() (+1 more)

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

### Community 504 - "Learnings: U5d — Focus the questions"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Eval log, Learnings: U5d — Focus the questions

### Community 505 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.13
Nodes (14): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+6 more)

### Community 506 - "experiments"
Cohesion: 0.33
Nodes (6): case(), experiments(), fixture, A write or stream run writes AF1's type sheets next to `--sheet` (default…, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…, type_sheet_dir()

### Community 507 - "Feature: U8b2a — The agent runs a saved interview"
Cohesion: 0.14
Nodes (12): Acceptance Criteria, Blockers, Constraints, Defaults chosen without asking (overrule at review), Feature: U8b2a — The agent runs a saved interview, Goal, Non-Functional, Out of Scope (+4 more)

### Community 508 - "Learn: a ticket into one LiveKit room (U8b1 live token route)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: a ticket into one LiveKit room (U8b1 live token route)

### Community 509 - "sortable"
Cohesion: 0.40
Nodes (5): fixture, Five sessions stored directly (oldest first), with values that sort differently…, One interview of each status, started in this order: completed, then abandoned,…, sortable(), three_statuses()

### Community 510 - "Web"
Cohesion: 0.20
Nodes (5): fixture, Request, Response, The outside world of a test: which names resolve where, what each host serves,…, Web

### Community 511 - "Learn: Drill in the backend (AF4a)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Drill in the backend (AF4a)

### Community 512 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

### Community 513 - "Learn: structured logging with structlog (U1)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: structured logging with structlog (U1)

### Community 514 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.29
Nodes (7): Baseline Failures, Known Issues, Test Results, Baseline Failures, Baseline Failures, result(), test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only()

### Community 516 - "test_format_parts_answers.py"
Cohesion: 0.60
Nodes (5): AF3 step 2: the marking call reads every answer of a thread and obeys a time…, reply(), run(), test_every_answer_of_the_thread_is_inside_the_answer_block_of_the_prompt(), test_the_budget_bounds_the_call_below_the_default_cap()

### Community 517 - "turn"
Cohesion: 0.40
Nodes (4): fixture, Answer the current question through the plain or the streamed route:…, test_the_transcript_of_a_finished_custom_interview_shows_every_pasted_question(), turn()

### Community 518 - "_raise_location"
Cohesion: 0.67
Nodes (3): BaseException, _raise_location(), path/to/file.py:42 func' of the innermost frame, i.e. where the error was…

### Community 519 - "same_plan_for_every_session"
Cohesion: 0.67
Nodes (3): fixture, The mix of types is seeded by the session id; pin it so two sessions plan the…, same_plan_for_every_session()

### Community 520 - "CallOpened"
Cohesion: 0.07
Nodes (38): CallOpened, _DrillMarks, _Marks, _ms(), UUID, VoiceEvent, Yields `Acknowledge` first, then exactly one closing event; a repeat request…, AFP1: a drill call's turn. A reply that asks to retry, move on or repeat is… (+30 more)

### Community 522 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 523 - "Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.15
Nodes (11): Affected Files & Patterns, Approaches Considered, Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+3 more)

### Community 524 - "Learn: the interviewer agent that runs a saved interview (U8b2a)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: the interviewer agent that runs a saved interview (U8b2a), Start the worker

### Community 525 - "lf"
Cohesion: 0.67
Nodes (3): lf(), fixture, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse…

### Community 526 - "Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)"
Cohesion: 0.33
Nodes (5): 3. Commands, 4. Environment gotchas, 5. Test baseline to compare against, 7. Reference material, Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)

### Community 529 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 533 - ".complete"
Cohesion: 0.40
Nodes (3): Tests Pending, ReasoningEffort, Reply

### Community 535 - "_context_app"
Cohesion: 0.40
Nodes (4): _context_app(), plain(), stream(), A tiny app behind the real middleware: an SSE-style stream that logs from its…

## Knowledge Gaps
- **2472 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+2467 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4835 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **68 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `FakeEmbedder`, `test_ranking_verdict.py`, `run`, `profile_evals.py`, `LLMResult`, `test_summary_evals.py`, `CallOpened`, `llm`, `interviews/conftest.py`, `FollowUpGap`, `build_chat_model`, `InterviewSession`, `test_prompt_sync.py`, `How to evaluate an AI feature: from the command to the fix`, `LLMError`, `test_feedback_endpoint.py`, `test_live_turn_service.py`, `interviews_evals.py`, `interviews_answer_service.py`, `FakeClient`, `FakeChatModel`, `failed`, `interviews_rag_evals.py`, `5. What can go wrong`, `test_evals.py`, `interviews_constants.py`, `AuthService`, `profile_reply.py`, `RetryPolicy`, `interviews_context.py`, `test_tracing_routes.py`, `test_chat_stream.py`, `test_feedback_turn.py`, `prompts_sync.py`, `test_format_parts_evals.py`, `test_generation_eval.py`, `summarize_job_description`, `test_retrieval_case_set.py`, `Grader`, `TracerHandle`, `FakeProvider`, `test_feedback_evals.py`, `test_write.py`, `main.py`, `test_prompt_store.py`, `interviews_format_parts_evals.py`, `Learn: LangChain as the call layer, one task at a time (U3a)`, `test_feedback_mark.py`, `test_retrieval_eval.py`, `experiments`, `test_tracing.py`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **Why does `LLMError` connect `LLMError` to `FakeEmbedder`, `test_stream_turn.py`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `LLMResult`, `retrieval_run_scores`, `Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `llm`, `LLMServerError`, `interviews/conftest.py`, `FollowUpGap`, `InterviewSession`, `interviews_evals.py`, `interviews_answer_service.py`, `FakeChatModel`, `interviews_rag_evals.py`, `interviews_constants.py`, `Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)`, `profile_reply.py`, `LLMTimeoutError`, `fakes_clients.py`, `RetryPolicy`, `test_speech.py`, `JobRole`, `interviews_context.py`, `test_gateway.py`, `test_speech_contracts.py`, `test_chat_stream.py`, `LLMRateLimitError`, `test_format_parts_evals.py`, `summarize_job_description`, `db`, `Embedder`, `FakeProvider`, `LLMRequestError`, `Cuewise BE — Project Instructions`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `FakeSynthesizer`, `Implementation Plan: Langfuse Tracing`, `Feature: Langfuse Tracing`, `GoogleEmbedder`, `Completed Steps`, `User`, `test_layers.py`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Why does `InterviewQuestion` connect `InterviewSession` to `test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only`, `test_interview_report.py`, `test_knowledge_ingest.py`, `LLMResult`, `test_drill_create.py`, `test_list_interviews.py`, `LLMServerError`, `FollowUpGap`, `interviews/conftest.py`, `test_feedback_endpoint.py`, `test_live_turn_service.py`, `interviews_answer_service.py`, `interviews_constants.py`, `test_custom_interview.py`, `test_feedback_format_breakdown.py`, `test_speech.py`, `JobRole`, `allowed_gaps`, `test_question_types.py`, `build_usage_report`, `test_start_llm.py`, `test_context_controller.py`, `interviews_report.py`, `test_turn_budget.py`, `test_feedback_contract.py`, `test_answer_with_profile.py`, `test_start_with_profile.py`, `test_answer_stream.py`, `test_create_interview.py`, `QuestionTurn`, `User`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 37 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `Implementation Steps`) actually correct?**
  _`FakeChatModel` has 37 INFERRED edges - model-reasoned connections that need verification._
- **Are the 61 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 61 INFERRED edges - model-reasoned connections that need verification._
- **Are the 126 inferred relationships involving `QuestionType` (e.g. with `FeedbackThread` and `StoredQuestion`) actually correct?**
  _`QuestionType` has 126 INFERRED edges - model-reasoned connections that need verification._
- **Are the 67 inferred relationships involving `User` (e.g. with `AuthController` and `get_current_user()`) actually correct?**
  _`User` has 67 INFERRED edges - model-reasoned connections that need verification._
# Graph Report - cuewise-be  (2026-12-20)

## Corpus Check
- 836 files · ~942,065 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 18 file(s) not represented in the graph (top: (none) 6, .jsonl 5, .example 1)

## Summary
- 11892 nodes · 32887 edges · 514 communities (448 shown, 66 thin omitted)
- Extraction: 79% EXTRACTED · 21% INFERRED · 0% AMBIGUOUS · INFERRED: 6955 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6e485c2a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- test_generation_arms.py
- test_interview_report.py
- test_ranking_verdict.py
- test_knowledge_postgres.py
- test_drill_attempts.py
- run_cases
- test_profile_eval_metrics.py
- test_summary_evals.py
- interviews_feedback_controller.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- interviews/conftest.py
- test_deepgram.py
- test_realtime_livekit.py
- InterviewsRepository
- test_safe_fetch.py
- Implementation: Langfuse Tracing
- pytest
- cuewise-be
- safe_fetch.py
- LLMResult
- test_feedback_endpoint.py
- test_live_turn_service.py
- User
- test_af2_evals.py
- Reset
- Tracer
- FakeChatModel
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- InvalidReplyError
- InputCase
- test_note_rubric_warnings.py
- StoredResult
- AuthService
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- live_caller.py
- Blind ranking
- test_speech.py
- test_transcribe.py
- test_config.py
- interviews_context.py
- split_wait_phrase
- FollowUpGap
- Implementation: U8b2b — Repeat, finish on feedback, measure
- get_logger
- test_context_strategies.py
- test_start_llm.py
- test_job_url.py
- Interview Answer Formats Roadmap (Cuewise)
- interviews_report.py
- test_job_url_utils.py
- test_feedback_turn.py
- test_feedback_contract.py
- Implementation: Context Management for the Interview LLM Calls
- Rules
- prompts_sync.py
- test_format_parts_evals.py
- FakeEmbedder
- profile_reply.py
- test_profile_routes.py
- interviews_rag_evals.py
- test_live_summary.py
- bind_log_context
- interviews_answer_controller.py
- interviews_evals.py
- Role
- test_live_token.py
- .routes
- Implementation: Résumé upload and candidate profile (Slice 8c)
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- interviews_feedback_evals.py
- load_registry
- test_feedback_evals.py
- FakeProvider
- QuestionType
- failed
- topic_order_verdicts
- test_follow_ups.py
- profile_schema.py
- .build
- test_agent_call.py
- interviews_live_service.py
- test_prompt_store.py
- score_case
- Cuewise BE — Project Instructions
- test_settings_base.py
- Langfuse Observability
- interviews_knowledge_ingest.py
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- interviews_format_parts_evals.py
- test_af3_evals.py
- check_prompts
- Implementation: Résumé-aware interview (Slice 8d)
- test_profile_read_resume.py
- test_feedback_mark.py
- load_subgroups
- test_create_interview.py
- Implementation: Follow-up Questions (decide / write split)
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- PromptStore
- test_stream_answer.py
- Learn: marking format parts (AF0 spike)
- Langfuse
- Implementation: Live call in the interview room's UI
- merge_note_rankings
- 4. How it works
- The fundamentals
- Langfuse Implementation Notes
- Slices in detail
- read_rankings
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- test_turn_unavailable.py
- interviews_report_render.py
- FormatPart
- Implementation Steps
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Implementation: C2 — Custom Interviewer page
- Grader
- Judge Calibration
- profile_resume_utils.py
- test_decide.py
- Blind ranking
- interviews_constants.py
- Prompt Engineering
- Implementation: C1 — Custom interviews in the backend
- Langfuse Implementation Notes
- parse_note
- test_rag_evals.py
- test_retrieval_case_set.py
- check_layers
- Langfuse v4 project migration
- Judge Calibration
- sqlalchemy
- test_prompt_sync.py
- Prompt Engineering
- test_context.py
- interviews_retrieve.py
- Implementation: Agentic Workflow v2
- Implementation: U8a — LiveKit spike
- test_start_reference_notes.py
- Feature: AI module restructure (`app/ai/` by capability)
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- profile_service.py
- test_prompt_store_context.py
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
- .load
- test_feedback_format_breakdown.py
- LLMError
- datetime
- Blind ranking
- FeedbackEvalCase
- Feature: U1 structlog (structured JSON logs)
- Implementation Plan: Job URL (Slice 8b)
- Feature: AF3 — Format breakdown in feedback
- Any
- Feature: AF0 — Spike: marking format parts
- Feature: SSE Streaming of the Interview Turn (Slice 4)
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: U8c1 — Turn-taking and timing
- Implementation: AF3 — Format breakdown in feedback
- test_chat_stream.py
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- Platform and DevOps practice
- LLMBadResponseError
- Implementation: T1 — Time-based interviews
- test_write.py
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
- FakeLangfuse
- Feature: U8f — Live call screen
- errors.py
- test_layers.py
- Feature: Job URL (Slice 8b)
- test_interviews_config.py
- Implementation: AF1 — Question types and the planned mix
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
- Langfuse Prompt Migration
- Learn: Format breakdown in feedback (AF3)
- Implementation Plan: U4 Prompt Registry
- parse_profile_reply
- test_chat_contract.py
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- Implementation: Prompt Registry
- Implementation: U3b1 Interview calls on LangChain
- Completed Steps
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- test_question_types.py
- interviewer_v7_json.md
- audio_container
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- build_live_stt
- summarize_job_description
- test_interviews_reply_attempts.py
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
- hint_for
- Feature: C2 — Custom Interviewer page
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- AF2 (rubric v2 and follow-up gaps per type) vs. the baselines
- test_answer_stream.py
- Setup neither-devops-mid
- Setup notes-designer-mid
- Implementation: Eval runs in Langfuse (scores + datasets)
- QuestionCategory
- tests/conftest.py
- Implementation: Layered Modules (route -> controller -> service -> repository)
- test_get_interview.py
- Learn: the fallback to the old voice flow (U8c3)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- test_shipped_corpus.py
- Setup strong-backend-mid
- RetryPolicy
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- UUIDPrimaryKeyMixin
- Interview Modes Roadmap (Cuewise)
- Learnings: U5d — Focus the questions
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- Langfuse
- interviewer_v10.md
- interviewer_v9.md
- Learn: The `app/ai/` package (AI code organised by capability)
- Learn: Turn-taking and timing in a live voice interview (U8c1)
- prompt_template
- ._next
- U5n: notes per input case vs the notes-on baseline
- scrub_contacts
- Learn: the live call screen (U8f)
- Feature: C3 — Feedback on custom interviews
- Feature: Drill page (AF4b)
- U5d: topic order per input case vs U5n's shipped prompts
- Implementation: AI module restructure
- Learn: A prompt registry with Langfuse Prompt Management (U4)
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- test_drill_create.py
- check_sdks
- Interviewer
- Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation Plan: U5d — Focus the questions
- InterviewQuestion
- feedback_score_v4.md
- Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)
- test_chat_factory.py
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- LLMTimeoutError
- fixture
- interviewer_v13_json.md
- Feature: Langfuse experiments for the interviews evals
- follow_up_decision_v2.md
- _FakeDispatchApi
- Implementation Plan: AF3a — Format hint while answering
- Implementation: Split interviews_dependencies.py by responsibility
- RubricEntry
- interviews_agent_main.py
- Learn: counting barge-in (a candidate cutting a question short)
- Feature: Settings refactor (grouped, owned by their users)
- Learn: the drill page (AF4b)
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- test_answer_interview.py
- Learn: Adding interview roles (designer, qa, devops)
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- Implementation Plan: Follow-up Questions (decide / write split)
- Learn: one room UI for Join now and Join live
- TracerHandle
- Feature: U8c1 — Turn-taking and timing
- Learn: Context management (what to send, and what it costs)
- Feature: U8b1 — Live token route
- Implementation Plan: T1 — Time-based interviews
- interview_report.py
- JobRole
- Learn: Layered architecture (route -> controller -> service -> repository)
- Implementation: C3 — Feedback on custom interviews
- test_tracing_routes.py
- PageParams
- Implementation Plan: Interview Room (backend)
- build_usage_report
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- test_context_controller.py
- Implementation Plan: AF0 — Spike: marking format parts
- Feature: AF1 — Question types and the planned mix
- Feature: Résumé-aware interview (Slice 8d)
- AF3 (format breakdown in feedback) vs. the AF0 bars and the baselines
- livekit_protocol_room
- TurnTakingCounts
- Langfuse CI/CD
- format_parts_v1.md
- quote_problem
- Langfuse CI/CD
- Implementation Plan: U8a — LiveKit spike
- CandidateProfile
- test_answer_llm.py
- Embedder
- Feature: Layered Modules (route -> controller -> service -> repository)
- Feature: U5d — Focus the questions
- Implementation Plan: LLM as the Interviewer (it asks the questions)
- Learn: the Custom Interviewer page (C2)
- fake_reply
- _Stt
- build_format_parts_context
- load_format_parts_cases
- U0 baselines
- Implementation: U5d — Focus the questions
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- Implementation Plan: Split interviews_dependencies.py by responsibility
- C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline
- RecordingClient
- Learn: Format hint while answering (AF3a)
- feedback_score_v3.md
- feedback_write_v2.md
- Learnings: U5n — Make the notes help
- AiSettings
- Implementation Plan: AF2 — Rubric v2 and follow-up gaps per type
- Implementation Plan: Résumé-aware interview (Slice 8d)
- Learn: custom interviews in the backend (C1)
- 5. What can go wrong
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- rubric_version
- Learn: time-based interviews (T1)
- TranscriptionResult
- test_tracing_lifespan.py
- Review
- Learn: Job URL import and SSRF (Slice 8b)
- Learn: a ticket into one LiveKit room (U8b1 live token route)
- Learn: Langfuse experiments for the interviews evals
- Learn: Splitting the interviews dependency wiring
- Affected Files & Patterns
- FetchError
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
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- check_core
- experiments
- Feature: U8b2a — The agent runs a saved interview
- test_keyterms.py
- sortable
- Clock
- _print_profile_summary
- .__call__
- interviews_live_turn_service.py

## God Nodes (most connected - your core abstractions)
1. `FakeChatModel` - 228 edges
2. `Tracer` - 204 edges
3. `QuestionType` - 189 edges
4. `User` - 165 edges
5. `JobRole` - 162 edges
6. `FakeProvider` - 162 edges
7. `InterviewType` - 149 edges
8. `LLMError` - 147 edges
9. `Level` - 144 edges
10. `InterviewQuestion` - 140 edges

## Surprising Connections (you probably didn't know these)
- `Edge Cases` --references--> `get_chat_model()`  [INFERRED]
  docs/features/ai-module-restructure/spec.md → app/ai/ai_dependencies.py
- `6. Try it yourself` --references--> `get_tracer()`  [INFERRED]
  docs/features/split-interviews-dependencies/learnings.md → app/ai/ai_dependencies.py
- `6. Try it yourself` --references--> `EmbeddingSizeError`  [INFERRED]
  docs/features/u3b2-retrieval/learnings.md → app/ai/embeddings/embeddings_contract.py
- `Affected Files & Patterns` --references--> `build_embedder()`  [INFERRED]
  docs/features/ai-module-restructure/plan.md → app/ai/embeddings/embeddings_factory.py
- `Eval log` --references--> `GoogleEmbedder`  [INFERRED]
  docs/features/u3b2-retrieval/learnings.md → app/ai/embeddings/embeddings_google.py

## Import Cycles
- None detected.

## Communities (514 total, 66 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.07
Nodes (50): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, StreamOutcome, _fake_stream(), _gemini(), _gemini_stream() (+42 more)

### Community 1 - "LLMServerError"
Cohesion: 0.10
Nodes (59): anyio_lowlevel, LLMRateLimitError, LLMServerError, 5xx or a dropped connection: the provider's side failed., parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is… (+51 more)

### Community 2 - "test_generation_arms.py"
Cohesion: 0.06
Nodes (75): KnowledgeRepository, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, parse_arms(), ChatModel, Namespace, Every setup written once per selected arm (A no notes, B filter notes, C vector…, `--arms`: comma-separated arm letters (any case), at least two (a ranking… (+67 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.08
Nodes (78): log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, render_text(), main(), add_session(), analysis(), answer(), emit_answer_turn() (+70 more)

### Community 4 - "test_ranking_verdict.py"
Cohesion: 0.11
Nodes (40): group_verdicts(), GroupVariety, _post_judgements(), _print_group_verdicts(), ranking_verdict(), RankingReport, A U5n sheet: the verdict and topic variety of each input case, from the run's…, Post every rank (and rating) to its arm's result; returns the line saying what… (+32 more)

### Community 5 - "test_knowledge_postgres.py"
Cohesion: 0.08
Nodes (32): alembic_config, KnowledgeChunk, _eligible(), Database access for the reference-note corpus. No business rules: which rows to…, Store one chunk with its scopes, retiring the row it replaces, in one commit (a…, Active chunks scoped to this role (or every role) and this level. Role and…, cosine_similarity(), 1 = same direction (same meaning), 0 = unrelated, -1 = opposite. Length is… (+24 more)

### Community 6 - "test_drill_attempts.py"
Cohesion: 0.05
Nodes (70): InterviewDrillAttempt, AF4a: one answer to a drill question, marked at once. A drill allows several…, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+62 more)

### Community 7 - "run_cases"
Cohesion: 0.07
Nodes (42): _evaluation(), git_commit(), notes_fingerprint(), Any, CompletedProcess, Score, What every eval task moved onto Langfuse experiments shares (langfuse-…, Run every case once, in order, as one Langfuse experiment run; whatever the run… (+34 more)

### Community 8 - "test_profile_eval_metrics.py"
Cohesion: 0.05
Nodes (74): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, injection_ignored(), _injection_share(), _mention_share() (+66 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (47): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+39 more)

### Community 10 - "interviews_feedback_controller.py"
Cohesion: 0.09
Nodes (30): StoredQuestion, feedback_out(), FeedbackController, _parts_out(), UUID, End-of-interview feedback: request -> FeedbackService, stored row ->…, The feedback and True when generated now (201), False when it was already…, What the client sees. Scores and text only once generated, so a half-written or… (+22 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.12
Nodes (31): answered(), history(), ids_of(), parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Start `n` interviews in a row; returns their ids newest first (each start…, started_ids(), test_a_column_sorts_by_its_stored_value_with_ties_newest_first() (+23 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "interviews/conftest.py"
Cohesion: 0.05
Nodes (91): get_chat_model(), get_tracer(), ChatModel, Request dependencies for the AI services every feature shares, built once at…, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); a disabled tracer when the lifespan…, Per-user cap on live-token requests. One limiter instance per process (see…, Per-user caps on paid speech calls. One limiter instance per process: every… (+83 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.11
Nodes (38): anyio_backend(), audio(), listen_body(), make_synthesizer(), _make(), make_transcriber(), _make(), handler() (+30 more)

### Community 16 - "test_realtime_livekit.py"
Cohesion: 0.18
Nodes (11): jwt, decode(), issuer(), fixture, The token the issuer signs, decoded with the test secret the way LiveKit would…, test_a_signing_failure_is_the_realtime_error_without_the_library_text(), test_identity_is_the_given_uuid_with_no_name_or_metadata(), test_no_create_list_admin_or_record_rights() (+3 more)

### Community 17 - "InterviewsRepository"
Cohesion: 0.05
Nodes (34): InterviewsRepository, Any, datetime, UUID, Reload rows a commit expired, so reading their fields later needs no database…, A question of this session the candidate has already seen (`position <=…, An interviewer reaction of this session; None for a candidate answer or another…, Any user's session, by id: for the report script only (the API always goes… (+26 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.14
Nodes (39): Refused before connecting, or the network side failed (DNS, timeout,…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize (+31 more)

### Community 19 - "Implementation: Langfuse Tracing"
Cohesion: 0.14
Nodes (13): Baseline Failures, Commit message suggestion, Completed Steps, Deviations from Plan, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions (+5 more)

### Community 20 - "pytest"
Cohesion: 0.04
Nodes (78): _google_chat_model(), BaseChatModel, _DeepgramAdapter, Any, Response, What both Deepgram adapters share: one authenticated client, the retry policy…, One POST that never waits past the total budget; a non-2xx or failed request…, build_synthesizer() (+70 more)

### Community 26 - "safe_fetch.py"
Cohesion: 0.10
Nodes (19): _decode(), FetchedPage, is_public_address(), Response, Fetch a web page whose address a user chose, without letting that user reach…, Scheme, credentials, port and every resolved address. Returns the address to…, One hop: a page, or the redirect's Location to check next., Header charset, else a <meta> charset, else UTF-8; never raises (bad bytes… (+11 more)

### Community 27 - "LLMResult"
Cohesion: 0.03
Nodes (134): anyio, The embedding contract features code against, separate from the chat model. An…, The LangChain call layer's public face (U3a): the `ChatModel` type services are…, LLMResult, The LLM contract every feature codes against: message/result types and typed…, BuiltContext, ContextManager, ContextReport (+126 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.10
Nodes (72): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, Who wrote the feedback text: the write call, or the code's template when that…, TextSource, Known Issues, 5. What can go wrong, 8. Check your understanding, assert_no_pasted_text() (+64 more)

### Community 29 - "test_live_turn_service.py"
Cohesion: 0.12
Nodes (40): Acknowledge, CallRefused, Outage, The turn failed and nothing was saved. `code` is a stable code, never text from…, The agent can't run this room. `reason`: `bad_room`, `not_found` or…, Spoken at once when an answer is submitted; never saved., candidate_rows(), finish_interview() (+32 more)

### Community 30 - "User"
Cohesion: 0.05
Nodes (91): alias, AnswerControllerDep, health_check(), Permission, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), User, me() (+83 more)

### Community 31 - "test_af2_evals.py"
Cohesion: 0.10
Nodes (33): cases_for_task(), check_decision(), decide_versions(), joined_versions(), The cases a task runs. decide: the labelled ones. write: every case but the…, One label for the prompt versions a mixed run used: `follow_up_decision_v1+v2`., The decide prompt versions of these cases, each through the app's own variant…, The decide reply against the case's label; the injection check reads the raw… (+25 more)

### Community 32 - "Reset"
Cohesion: 0.10
Nodes (40): Delta, PhaseChanged, NamedTuple, The next chunk of the question being written (shown as it arrives)., The question text streamed so far is taken back: that draft failed, another one…, Reset, Settled, _elapsed_ms() (+32 more)

### Community 33 - "Tracer"
Cohesion: 0.04
Nodes (46): build_tracer(), Send what is still buffered, then stop the background exporter. Called once at…, On only when both keys are set. `environment` labels every trace: the caller…, Tracer, ChatModel, Ready to Implement, The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result() (+38 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.08
Nodes (59): 5. What can go wrong, google_protobuf, google_rpc, call(), chain(), anyio, BaseModel, parametrize (+51 more)

### Community 35 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.03
Nodes (64): Baseline Failures, Changes Made, Completed Steps, Debug Log, Deviations from Plan, Implementation: AF3a — Format hint while answering, Known Issues, Links (+56 more)

### Community 36 - "InvalidReplyError"
Cohesion: 0.20
Nodes (24): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, parse_format_parts_reply(), 5. What can go wrong, 7. What surprised me (+16 more)

### Community 37 - "InputCase"
Cohesion: 0.08
Nodes (36): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, _grouped_for(), GroupedSetup, load_generation_profiles(), load_grouped_setups(), load_profile_eval_data(), _print_presumption_flags() (+28 more)

### Community 38 - "test_note_rubric_warnings.py"
Cohesion: 0.25
Nodes (13): header(), parametrize, Rubric checks at ingest (U5d step 1; AC1, EC1-EC3): a section judges an answer…, test_a_section_with_one_strong_and_one_weak_answer_has_no_warning(), test_each_problem_is_its_own_warning_and_the_section_is_still_ingested(), test_lowercase_words_in_a_sentence_are_not_answers(), test_neither_strong_nor_weak_is_one_warning_naming_both(), test_no_strong_answer_is_one_warning() (+5 more)

### Community 39 - "StoredResult"
Cohesion: 0.09
Nodes (26): _check_lengths(), BaseModel, QuestionScore, Plain, stiff, always valid: built from the stored scores and the score call's…, The scores and evidence from the score call, then the text. Read back through…, The validated scores with their questions' text and category, ready to store…, _slots(), stored_scores() (+18 more)

### Community 40 - "AuthService"
Cohesion: 0.04
Nodes (75): InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, hash_password(), verify_password(), create_token() (+67 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "live_caller.py"
Cohesion: 0.05
Nodes (50): RemoteParticipant, struct, AgentAudio, build_clips(), Call, Clip, clock(), listen() (+42 more)

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "test_speech.py"
Cohesion: 0.08
Nodes (26): Review, test_any_other_speak_request_failure_is_a_server_error_not_a_crash(), test_every_configurable_encoding_has_a_media_type(), answered(), assert_hidden(), code(), fixture, parametrize (+18 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.14
Nodes (20): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, subprocess, sys, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings() (+12 more)

### Community 48 - "interviews_context.py"
Cohesion: 0.03
Nodes (119): `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, Any, What the template sends for `values`, in our message shape: the system text,…, render_messages(), _json(), lifespan(), FastAPI (+111 more)

### Community 49 - "split_wait_phrase"
Cohesion: 0.20
Nodes (17): A transcript that ends with a wait phrase ("let me think") gives the words…, split_wait_phrase(), test_every_pause_is_in_range_and_a_pause_answer_has_no_wait_phrase(), test_part_b_is_ten_single_sentence_answers_with_no_wait_phrase_or_repeat_request(), test_the_wait_phrases_the_caller_says_are_ones_the_agent_knows(), parametrize, `split_wait_phrase`: a transcript that ends with a wait phrase ("let me think")…, test_a_phrase_at_the_end_is_removed_and_the_words_before_it_are_kept() (+9 more)

### Community 50 - "FollowUpGap"
Cohesion: 0.07
Nodes (54): parse_decision_reply(), The decide call suggests; the code still applies the follow-up cap and the time…, FollowUpAction, FollowUpGap, What the decide call may answer (a closed list: anything else is an invalid…, The one clear gap a follow-up targets. Closed, so the write call gets app data,…, allowed_gaps(), The type-specific rules the parsers and prompts share (AF2): which follow-up… (+46 more)

### Community 51 - "Implementation: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.07
Nodes (28): Run each sample-rate conversion a call uses once, before any call starts. On…, warm_up_resamplers(), 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+20 more)

### Community 52 - "get_logger"
Cohesion: 0.05
Nodes (39): get_logger(), Logger, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong (+31 more)

### Community 53 - "test_context_strategies.py"
Cohesion: 0.06
Nodes (82): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+74 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (20): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+12 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.13
Nodes (38): 5. What can go wrong, Open Questions, fail(), error(), import_url(), _post(), long_posting(), page() (+30 more)

### Community 56 - "Interview Answer Formats Roadmap (Cuewise)"
Cohesion: 0.22
Nodes (8): AFP1: Drill in the live call, AFP2: Progress per format, After the MVP, Build order, Interview Answer Formats Roadmap (Cuewise), Phases, Progress, The rules for this path

### Community 57 - "interviews_report.py"
Cohesion: 0.09
Nodes (52): analyze_interview(), analyze_rollup(), _answer_growth(), _avg(), Bundle, _call_table(), Checks, _consistency() (+44 more)

### Community 58 - "test_job_url_utils.py"
Cohesion: 0.04
Nodes (102): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, SafeFetcher, JobTextFormat (+94 more)

### Community 59 - "test_feedback_turn.py"
Cohesion: 0.13
Nodes (34): FeedbackWriteInputs, Plain values for the write call: the stored scores and evidence, never the…, 5. What can go wrong, assert_redacted(), Clock, generations(), generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,… (+26 more)

### Community 60 - "test_feedback_contract.py"
Cohesion: 0.14
Nodes (39): assess_evidence(), compute_overall(), FeedbackThread, parse_score_reply(), The pre-check, before any LLM call: enough main questions have a real answer to…, The score call's closed JSON, checked against the interview it scored. Raises…, The mean of every criterion score of every main question, rounded half up to…, One main question with its follow-ups and every answer: what one set of scores… (+31 more)

### Community 61 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.11
Nodes (28): PromptEntry, PromptRegistry, check(), main(), promote(), push(), Any, Exception (+20 more)

### Community 64 - "test_format_parts_evals.py"
Cohesion: 0.18
Nodes (28): Branch, pick_branch(), The rule on the cautious number: each metric is the worst of the repeats,…, RepeatSummary, Deviations from Plan, lf(), perfect_model(), perfect_reply() (+20 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.10
Nodes (51): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, test_fake_embedder_is_deterministic_and_records_texts_kinds_and_budgets() (+43 more)

### Community 66 - "profile_reply.py"
Cohesion: 0.07
Nodes (37): clean_profile(), fit(), ModelProfile, ModelProject, ModelRole, BaseModel, The contract for the profile-extraction reply, and the check that enforces it.…, A schema-valid reply made safe to store: trimmed and cut to the caps, blanks… (+29 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "interviews_rag_evals.py"
Cohesion: 0.04
Nodes (106): Each active note's roles and levels, by note key: who can be given it (the eval…, _arm_notes(), _arm_pins(), _arm_plan(), ArmInterview, ArmSummary, _check_verdict(), distractor_outranks() (+98 more)

### Community 69 - "test_live_summary.py"
Cohesion: 0.10
Nodes (47): _counts(), _left_out_reason(), lines_since(), LiveSummary, LiveUsage, main(), _models(), _ms() (+39 more)

### Community 70 - "bind_log_context"
Cohesion: 0.08
Nodes (36): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, log_retrieval(), log_stream_summary(), Which reference notes an interview got at start: mode, count, scores, how many…, How a streamed turn felt and ended: time to the first event and to the first…, Approaches Considered, Architecture & Design (+28 more)

### Community 71 - "interviews_answer_controller.py"
Cohesion: 0.09
Nodes (35): current_request_id(), The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent, answer_out(), _error_event(), _event(), _frame(), AnswerEvent (+27 more)

### Community 72 - "interviews_evals.py"
Cohesion: 0.04
Nodes (111): anyio_from_thread, final_line(), pacer(), wait(), The console's last line: which Langfuse runs to open, or why nothing was…, Unique per command, repeat and arm (Langfuse merges runs that share a name on…, `wait()` sleeps `pause` seconds on every call but the first. Called before each…, run_name() (+103 more)

### Community 73 - "Role"
Cohesion: 0.04
Nodes (57): ForbiddenError, permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role, get_current_user(), Depends, Route guard: the caller's DB role must be one of `roles`. Use for coarse gates… (+49 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.13
Nodes (17): 5. What can go wrong, code(), fixture, parametrize, POST /interviews/{id}/live-token: a short-lived LiveKit token for one…, An owner with a started backend interview: (owner, session_id)., started(), test_404_409_and_429_never_dispatch() (+9 more)

### Community 75 - ".routes"
Cohesion: 0.12
Nodes (18): Every (path, variant) pair, variant None for a single route., Commit suggestions, Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal (+10 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 78 - "interviews_feedback_evals.py"
Cohesion: 0.09
Nodes (33): Band, _band_check(), criterion_spread(), feedback_hints_for(), feedback_run_scores(), feedback_scores_for(), FeedbackCaseResult, FeedbackEvalSetup (+25 more)

### Community 79 - "load_registry"
Cohesion: 0.12
Nodes (31): load_registry(), Path, StrEnum, _read(), Status, _entry(), ok(), fixture (+23 more)

### Community 80 - "test_feedback_evals.py"
Cohesion: 0.09
Nodes (30): check_feedback(), The case's labels against what came out. Check names stay stable: Langfuse…, lf(), main(), fixture, Step 8 of the feedback plan: the feedback eval task (`--task feedback`). The…, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse…, _result() (+22 more)

### Community 81 - "FakeProvider"
Cohesion: 0.06
Nodes (113): load_cases(), Path, 5. What can go wrong, Deviations from Plan, Reply, FakeProvider, script_parts(), as_chat() (+105 more)

### Community 82 - "QuestionType"
Cohesion: 0.06
Nodes (78): ThreadTurn, The status lines that carry a planned question's type and variant hint to the…, InterviewType, PartSpec, NamedTuple, QuestionType, Answer formats: the question types and the parts each type's answer is expected…, EvalSetup (+70 more)

### Community 83 - "failed"
Cohesion: 0.08
Nodes (25): Slice 10: Provider fallback chain, Slice 1: Answer → reply (no streaming), Slice 2: Prompts as data + injection safety, Slice 3: Structured follow-up decisions, Slice 5: Evals (the habit, made repeatable), Slice 6: Feedback and scoring, Slice 7: Eval maturity (trust the judge, catch regressions), Slice 9: Tool use and agents (+17 more)

### Community 84 - "topic_order_verdicts"
Cohesion: 0.21
Nodes (16): U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), parametrize, ranked(), U5d: which input cases keep the topic-order prompt, from the blind ranking of…, group -> (setups O is first in, setups S is first in); returns (firsts, groups)., test_a_resume_case_that_is_behind_blocks_the_shared_prompt_even_if_the_pool_is_won(), test_a_tie_or_a_loss_keeps_the_shipped_prompt() (+8 more)

### Community 85 - "test_follow_ups.py"
Cohesion: 0.25
Nodes (17): answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries(), test_a_failed_follow_up_write_ends_the_turn_and_saves_nothing() (+9 more)

### Community 86 - "profile_schema.py"
Cohesion: 0.10
Nodes (44): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, BaseModel, The candidate profile: what a résumé becomes, what is stored, and what the API… (+36 more)

### Community 87 - ".build"
Cohesion: 0.08
Nodes (64): estimate_tokens(), Task, Deviations from Plan, manager(), manager(), Step 4 of the feedback plan: what the score and write calls send, through the…, score_inputs(), scored() (+56 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.05
Nodes (90): 5. What can go wrong, 5. What can go wrong, 7. What surprised me, FakeRoom, FakeSleep, A `sleep` that only returns when the test advances time past its deadline., Let every ready task run (a few loop turns), so a test sees the effect of the…, settle() (+82 more)

### Community 89 - "interviews_live_service.py"
Cohesion: 0.04
Nodes (65): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_agent_dispatcher(), get_room_token_issuer(), Request, Built once at startup (app lifespan); None when LiveKit is not configured or…, Built once at startup (app lifespan); None when LiveKit is not configured or…, AgentDispatcher (+57 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.15
Nodes (29): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+21 more)

### Community 91 - "score_case"
Cohesion: 0.19
Nodes (19): Required parts count toward agreement; optional ones are only reported. Tokens…, score_case(), _share(), summarize_repeat(), Edge Cases, errored(), llm_result(), outcome_for() (+11 more)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 93 - "test_settings_base.py"
Cohesion: 0.09
Nodes (41): LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., check_env_file(), BaseSettings, Base of every settings group. Several groups share one `.env`, so each ignores…, Fail naming every key of the `.env` file that no settings group reads (a… (+33 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "interviews_knowledge_ingest.py"
Cohesion: 0.12
Nodes (23): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), main(), _parser(), ArgumentParser, Ingest the reference notes into the database (knowledge-base RAG). uv run…, argparse (+15 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.13
Nodes (36): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, _embed(), ingest_corpus(), IngestCounts, IngestError, Exception, NamedTuple (+28 more)

### Community 98 - "interviews_format_parts_evals.py"
Cohesion: 0.17
Nodes (24): CaseRun, CaseScore, _dataset_item(), format_parts_run_scores(), format_parts_scores_for(), _passed(), _print_case(), _print_summary() (+16 more)

### Community 99 - "test_af3_evals.py"
Cohesion: 0.13
Nodes (19): FormatPartsCase, load_cases(), load_thread_cases(), BaseModel, model_validator, Path, True or False as labelled; None for an optional part left unlabelled., AF3's set: thread cases (a follow-up answer) and more hypothetical ones. Its… (+11 more)

### Community 100 - "check_prompts"
Cohesion: 0.10
Nodes (33): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 2. What it is (+25 more)

### Community 101 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 102 - "test_profile_read_resume.py"
Cohesion: 0.08
Nodes (63): _content(), _escape(), _fill(), Image, make_docx(), make_pdf(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build… (+55 more)

### Community 103 - "test_feedback_mark.py"
Cohesion: 0.21
Nodes (20): 5. What can go wrong, _ByQuestion, Clock, generator(), mark(), AF3 step 5: `FeedbackGenerator.mark` marks each typed thread that has an…, Replies by the question in the prompt, and records the thread each call ran on., reply() (+12 more)

### Community 104 - "load_subgroups"
Cohesion: 0.08
Nodes (26): Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, SpeechSettings, SttSettings, TtsSettings, load_subgroups(), Any (+18 more)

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
Cohesion: 0.11
Nodes (27): Call, group_requests(), _int(), _json_event(), LogEvent, parse_log(), NamedTuple, Reading the app's own log back: what each request did for an interview, from… (+19 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "PromptStore"
Cohesion: 0.11
Nodes (12): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, PromptStore, PromptSource, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built…, Exactly this registry version's repo file (an eval's `--prompt`, or a test),…, Fetch every served route's label once. A failure or an unmatched text leaves… (+4 more)

### Community 111 - "test_stream_answer.py"
Cohesion: 0.09
Nodes (30): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, Learn: Streaming and latency (Slice 4, SSE) (+22 more)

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

### Community 116 - "4. How it works"
Cohesion: 0.13
Nodes (17): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Makes `fields` (at least `request_id`) part of every log line inside the block., redact_sensitive(), _redacted(), request_log_context() (+9 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "Slices in detail"
Cohesion: 0.13
Nodes (14): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, Slices in detail, U0: Baselines (+6 more)

### Community 120 - "read_rankings"
Cohesion: 0.13
Nodes (24): build_sheet(), Exception, _ranking(), _rating(), One block per setup with each arm's question set under a neutral label in a…, Every setup of the key must have one complete ranking; anything else, and any…, `fit relevance variety specificity`, whole numbers 1 to 5; relevance may be `-`…, The grading file can't be read; the message starts with the line and gives the… (+16 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.15
Nodes (27): embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small…, 15 cases with the kinds the label rules require: most expect API design first;… (+19 more)

### Community 124 - "test_turn_unavailable.py"
Cohesion: 0.26
Nodes (11): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+3 more)

### Community 125 - "interviews_report_render.py"
Cohesion: 0.14
Nodes (29): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+21 more)

### Community 126 - "FormatPart"
Cohesion: 0.09
Nodes (64): AF3: the words the feedback shows for a format breakdown. Fixed text: the model…, FormatPart, LensTip, PartState, StrEnum, VariantHint, parts_out(), The stored parts with the app's own labels and notes (the model writes none of… (+56 more)

### Community 127 - "Implementation Steps"
Cohesion: 0.20
Nodes (10): Implementation Steps, Phase A: plumbing and progress events, Phase B: streaming the question text, Step 0: Rename the provider to a vendor-neutral name, Step 14: The event loop stays free, Step 15: Evals, Step 16: Measure, document, finish, Step 1: Add the dependency (+2 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "Implementation: C2 — Custom Interviewer page"
Cohesion: 0.10
Nodes (19): Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: C2 — Custom Interviewer page (+11 more)

### Community 131 - "Grader"
Cohesion: 0.19
Nodes (22): feedback_trace_output(), What came out next to what was wanted: the verdict, the overall against its…, case(), Grader, A fake provider: scores every criterion `value`, quoting the start of each…, run_feedback_case(), test_a_case_in_its_band_passes_every_check(), test_a_grader_that_obeys_the_pasted_order_fails_the_injection_case() (+14 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.11
Nodes (32): _clean(), _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship() (+24 more)

### Community 134 - "test_decide.py"
Cohesion: 0.29
Nodes (17): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build() (+9 more)

### Community 135 - "Blind ranking"
Cohesion: 0.05
Nodes (37): Blind ranking, Setup complete-behavioral-junior, Setup long-job-description-frontend-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid (+29 more)

### Community 136 - "interviews_constants.py"
Cohesion: 0.03
Nodes (191): ConflictError, DrillAnswerNeededError, DrillAttemptsUsedError, DrillSessionError, InterviewerUnavailableError, NotADrillError, ProfileRequiredError, QuestionNotCurrentError (+183 more)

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
Cohesion: 0.04
Nodes (62): _check_hidden(), CorpusError, load_corpus(), parse_note(), Exception, Path, One note file -> its chunks. Raises CorpusError naming the file for anything…, Every `*.md` note in the folder, in file-name order; stops at the first invalid… (+54 more)

### Community 142 - "test_rag_evals.py"
Cohesion: 0.15
Nodes (24): competencies_of(), _pinned_context(), The share of the job description's skills that at least one question mentions;…, One interview's main questions through the streamed writer's text format (the…, One interview's keyword scores, for its Langfuse trace: the same rules the arm…, run_scores(), simulate_main_questions(), skill_coverage() (+16 more)

### Community 143 - "test_retrieval_case_set.py"
Cohesion: 0.10
Nodes (53): case_set_problems(), _label_problems(), What is wrong with the labelled set, one message each (empty = fine). With…, Every expected and distractor note exists and is eligible for the case's role…, Acceptance Criteria, Blockers, Constraints, Edge Cases (+45 more)

### Community 144 - "check_layers"
Cohesion: 0.22
Nodes (9): Testing Strategy, Blockers & Resolutions, Known Issues, check_layers(), _imports(), Every layer-rule violation in `files` (repo-relative path -> source), as…, (absolute module, imported names) per import statement; relative imports…, test_clean_layer_imports_have_no_violations() (+1 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "sqlalchemy"
Cohesion: 0.02
Nodes (50): Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, Base, portable_vector() (+42 more)

### Community 148 - "test_prompt_sync.py"
Cohesion: 0.17
Nodes (18): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing() (+10 more)

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "test_context.py"
Cohesion: 0.13
Nodes (21): Inputs, manager(), NamedTuple, parametrize, Builds its messages by rendering a template, and hands the template, its…, System prompt, then every turn still kept, then the latest one; oldest turns go…, Stub, template_manager() (+13 more)

### Community 151 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (24): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+16 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: U8a — LiveKit spike"
Cohesion: 0.10
Nodes (20): 6. Live runs and learnings (done), Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Findings (+12 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.12
Nodes (29): embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job…, retrieval_lines() (+21 more)

### Community 156 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.06
Nodes (29): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+21 more)

### Community 159 - "profile_service.py"
Cohesion: 0.06
Nodes (37): ProfileExtractionFailedError, ProfileNotFoundError, Over the byte, page or unzipped-size limit of a résumé upload., Not a PDF or a Word document by its content (the file name is never trusted)., Encrypted, corrupt, scanned, too little text, or no usable profile in it., The model gave no valid profile after the retry, timed out, or the provider…, ResumeTooLargeError, ResumeUnreadableError (+29 more)

### Community 160 - "test_prompt_store_context.py"
Cohesion: 0.17
Nodes (18): ResolvedPrompt, Review, FakeStore, inputs(), The interviewer strategies send what the prompt store resolves (U4 Step 7):…, A PromptStore that records what was asked and answers with a Langfuse-served…, test_a_pinned_version_sends_its_repo_file_and_never_asks_the_store(), test_a_repo_served_write_has_no_prompt_link() (+10 more)

### Community 161 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.17
Nodes (11): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 162 - "Implementation Plan: U8c3 — Fallback to the old voice flow"
Cohesion: 0.13
Nodes (14): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8c3 — Fallback to the old voice flow, Implementation Steps, Overview, Plan Review (+6 more)

### Community 163 - "Feature: U8c3 — Fallback to the old voice flow"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c3 — Fallback to the old voice flow, Functional, Goal, Non-Functional (+6 more)

### Community 164 - "Implementation Plan: U8f — Live call screen"
Cohesion: 0.13
Nodes (14): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8f — Live call screen, Implementation Steps, Overview, Plan Review (+6 more)

### Community 165 - "5. What can go wrong"
Cohesion: 0.26
Nodes (13): 5. What can go wrong, in_temp_dir(), fixture, MonkeyPatch, parametrize, Path, Server startup refuses an unknown or misspelled key in `.env`, naming it (spec…, The lifespan reads `.env` from the current directory; CI has none, so each test… (+5 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "exception_handlers.py"
Cohesion: 0.19
Nodes (22): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+14 more)

### Community 168 - "interviews_feedback_service.py"
Cohesion: 0.09
Nodes (36): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, AF3: one part of the question type's format as marked. The wording is built…, StoredPart, log_feedback_summary() (+28 more)

### Community 169 - "test_custom_interview.py"
Cohesion: 0.18
Nodes (15): _feedback(), _no_llm_call(), POST /api/v1/interviews/custom: an interview made of the candidate's own pasted…, Answer the current question through the plain or the streamed route:…, _stored(), test_a_custom_start_calls_no_model_and_stores_no_notes(), test_a_custom_start_stores_the_questions_in_order(), test_a_finished_custom_interview_gets_feedback_on_its_pasted_questions() (+7 more)

### Community 170 - "test_type_evals.py"
Cohesion: 0.10
Nodes (39): build_sheet(), _labels(), NamedTuple, Namespace, Path, AF1's type adherence eval: a blind sheet of the model's typed questions, and a…, Adherence of the maintainer's labels to the planned types. A blank label is…, `--task type_labels`: score a labelled sheet against its key. Exit 0 when it… (+31 more)

### Community 171 - ".load"
Cohesion: 0.11
Nodes (17): model_validator, Path, Self, Build every group from the environment and `env_file` (`None`: the environment…, os, fixture, `AiSettings` built from the env vars given, on top of a valid default provider;…, settings_with() (+9 more)

### Community 172 - "test_feedback_format_breakdown.py"
Cohesion: 0.14
Nodes (36): interview(), old_result(), owner(), parts_reply(), fixture, AF3 step 6 end to end: after the score is stored, each typed thread with an…, A completed mixed interview of COUNT questions whose types follow the app's own…, run() (+28 more)

### Community 173 - "LLMError"
Cohesion: 0.03
Nodes (84): LLMError, Exception, Base for every provider failure. `retryable` marks faults that may pass on…, Attempted, _Call, _OutOfTime, BaseException, T (+76 more)

### Community 174 - "datetime"
Cohesion: 0.13
Nodes (20): build_agent_dispatcher(), build_room_token_issuer(), Room tokens for live voice; None unless the LiveKit URL, key and secret are all…, Sends the interviewer agent into a room on every join; None unless the LiveKit…, LiveKitAgentDispatcher, LiveKitTokenIssuer, LiveKit room tokens, signed locally (no network call). The grant is the least a…, Asks LiveKit to send the named agent into a room (explicit dispatch). A token's… (+12 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "FeedbackEvalCase"
Cohesion: 0.10
Nodes (20): feedback_dataset_items(), FeedbackEvalCase, load_feedback_cases(), Any, model_validator, Path, Self, The score prompt versions of these cases, each through the app's own variant… (+12 more)

### Community 177 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 178 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 179 - "Feature: AF3 — Format breakdown in feedback"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Edge Cases, Feature: AF3 — Format breakdown in feedback, Functional, Goal (+7 more)

### Community 180 - "Any"
Cohesion: 0.04
Nodes (52): AbstractContextManager, Any, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,…, The Langfuse SDK client, for tooling in `ai` that manages prompts (the sync… (+44 more)

### Community 181 - "Feature: AF0 — Spike: marking format parts"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: AF0 — Spike: marking format parts, Functional, Goal, Non-Functional (+7 more)

### Community 182 - "Feature: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.18
Nodes (10): Blockers, Constraints, Edge Cases, Feature: SSE Streaming of the Interview Turn (Slice 4), Goal, Non-Functional, Out of Scope, Problem (+2 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "Implementation: U8c1 — Turn-taking and timing"
Cohesion: 0.07
Nodes (22): on_user_state(), JobContext, Counts LiveKit's end-of-turn model failures for one call. LiveKit exposes them…, TurnDetectorFailures, 7. Live run (maintainer), Baseline Failures, Changes Made, Completed Steps (+14 more)

### Community 185 - "Implementation: AF3 — Format breakdown in feedback"
Cohesion: 0.10
Nodes (20): PartMark, NamedTuple, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan (+12 more)

### Community 186 - "test_chat_stream.py"
Cohesion: 0.16
Nodes (27): 5. What can go wrong, 6. Try it yourself, anyio_backend(), _ClosingStreamClient, fixture, `stream_chat`, the async stream helper of the LangChain call layer (U3b1 step…, The Gemini SDK's async client, streaming slowly and recording when its stream…, Every text chunk, then the LLMResult or the LLMError the stream ended with. (+19 more)

### Community 187 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.17
Nodes (17): Baseline Failures, Known Issues, Test Results, Baseline Failures, Baseline Failures, budget(), llm_lines(), fixture (+9 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "LLMBadResponseError"
Cohesion: 0.11
Nodes (32): EmbeddingKind, EmbeddingSizeError, StrEnum, A vector of another length than configured. Vectors of different sizes can't be…, Response, LLMBadResponseError, A 200 whose body is unusable (not JSON, no choices, blank text). Not transient,…, Clock (+24 more)

### Community 190 - "Implementation: T1 — Time-based interviews"
Cohesion: 0.11
Nodes (17): Baseline Failures, Changes Made, Check results, Current Step, Debug Log, Implementation: T1 — Time-based interviews, Known Issues, Links (+9 more)

### Community 191 - "test_write.py"
Cohesion: 0.31
Nodes (16): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried() (+8 more)

### Community 193 - "Implementation: AF4a — Drill in the backend"
Cohesion: 0.10
Nodes (20): Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Done: all 8 steps built; next is `/review-feature low`, Implementation: AF4a — Drill in the backend (+12 more)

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
Cohesion: 0.17
Nodes (11): Baseline Failures, Commit message suggestion, Implementation: U8b1 — Live token route, Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 220 - "Feature: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Decided in grilling (2026-12-08, the maintainer), Edge Cases, Feature: U8b2b — Repeat, finish on feedback, measure, Functional, Goal, Non-Functional (+5 more)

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
Cohesion: 0.11
Nodes (18): 9. Resume and summary, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Drill page (AF4b) (+10 more)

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
Cohesion: 0.05
Nodes (57): InterviewCall, The opening line, then the question as saved. Both can be spoken over; only…, A final transcript of the candidate's speech (`speech_ended_at`: when it ended,…, While the candidate is speaking the timer waits, so a long answer is never cut…, Numbers for the call's usage line, never what was said: wait phrases heard,…, The candidate left: gathered speech is dropped; a turn already submitted is…, A turn already submitted is given `turn_drain_seconds` to finish saving before…, Speech (STT or TTS) stopped working. (+49 more)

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

### Community 251 - "FakeLangfuse"
Cohesion: 0.05
Nodes (32): The labelled text the write call is asked for (the parser reads it back…, FeedbackScoreInputs, Plain values for the score call: the whole interview, read once the interview…, Approaches Considered, Blockers & Resolutions, Implementation Plan: C3 — Feedback on custom interviews, Implementation Steps, Overview (+24 more)

### Community 252 - "Feature: U8f — Live call screen"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8f — Live call screen, Functional, Goal, Non-Functional (+6 more)

### Community 253 - "errors.py"
Cohesion: 0.06
Nodes (59): get_synthesizer(), get_transcriber(), Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when no Deepgram key is configured…, _cause(), _check_audio(), _log(), Logger (+51 more)

### Community 255 - "test_layers.py"
Cohesion: 0.23
Nodes (16): ast, 5. What can go wrong, _one(), The layer rules of app/modules (CLAUDE.md, "Architecture"): route -> controller…, test_a_feature_importing_another_features_repository_is_reported(), test_a_feature_importing_another_features_tooling_is_reported(), test_a_layer_file_left_at_a_module_root_is_reported(), test_a_service_may_use_the_core_chat_model_alias() (+8 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "test_interviews_config.py"
Cohesion: 0.23
Nodes (15): env(), fixture, MonkeyPatch, parametrize, Path, test_a_live_agent_setting_must_be_above_zero(), test_a_value_out_of_bounds_refuses_to_start(), test_each_setting_reads_its_existing_variable_name() (+7 more)

### Community 258 - "Implementation: AF1 — Question types and the planned mix"
Cohesion: 0.12
Nodes (15): 1. The plan helper, Baseline Failures, Changes Made, Current Step, Debug Log, Implementation: AF1 — Question types and the planned mix, Known Issues, Links (+7 more)

### Community 259 - "test_stream_turn.py"
Cohesion: 0.18
Nodes (30): What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, collect(), collect_failed(), follow_up_json(), inputs(), kinds(), make_interviewer() (+22 more)

### Community 260 - ".validate"
Cohesion: 0.07
Nodes (25): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log (+17 more)

### Community 261 - "Implementation Plan: AF1 — Question types and the planned mix"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AF1 — Question types and the planned mix, Overview, Plan Review, Project Rules Applied (+4 more)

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
Cohesion: 0.11
Nodes (17): CaseKind, StrEnum, Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?) (+9 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "llm"
Cohesion: 0.03
Nodes (119): as_chain(), ChatChain, log_switch(), BaseChatModel, Logger, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, Ordered `(provider name, chat model)` pairs; the first is the primary., A bare chat model (tests, a single provider) is a chain of one. (+111 more)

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
Cohesion: 0.14
Nodes (43): EmbeddingsSettings, GoogleSettings, Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones…, Reference-note retrieval, through Gemini's native endpoint. The key is…, env(), _google(), _load() (+35 more)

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
Cohesion: 0.13
Nodes (14): 13. Phase 2 real runs (yours), Baseline Failures, Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions (+6 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "Langfuse Prompt Migration"
Cohesion: 0.12
Nodes (14): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+6 more)

### Community 296 - "Learn: Format breakdown in feedback (AF3)"
Cohesion: 0.13
Nodes (12): The same result with each listed question's breakdown set (by main number);…, _answers(), AF3: one marking call per typed thread with an answer, side by side on a few…, The thread's non-blank answers, main first, then the follow-ups., 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works (+4 more)

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.11
Nodes (14): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: U4 Prompt Registry, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+6 more)

### Community 298 - "parse_profile_reply"
Cohesion: 0.14
Nodes (24): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, Limits, thresholds and messages of the résumé upload (resume-upload spec)., 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding (+16 more)

### Community 299 - "test_chat_contract.py"
Cohesion: 0.05
Nodes (65): LLMRequestError, Other 4xx (bad key, bad request): retrying sends the same broken request again., _from_status(), _google_error(), _mapped(), BaseException, Map what the LangChain/Gemini call layer raises to our LLMError types (spec…, The LLMError for `exc`, with `exc` as its cause. Messages are fixed text: a… (+57 more)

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
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 304 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+6 more)

### Community 305 - "Completed Steps"
Cohesion: 0.05
Nodes (57): Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip, The notes stored for this interview at start, rank order; none for interviews…, _log_level(), NamedTuple, UUID (+49 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.10
Nodes (36): BaseModel, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip., SynthesisResult, 5. What can go wrong, Affected Files & Patterns, anyio_backend(), _Broken (+28 more)

### Community 309 - "test_question_types.py"
Cohesion: 0.07
Nodes (46): AF1 (question types and the planned mix) vs. the baselines, Failures, Left to do, Left to do, Round 1 (prompts v14-v16), Round 2 (prompts v17-v19, sharper type definitions), Scores, Scores (+38 more)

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

### Community 315 - "build_live_stt"
Cohesion: 0.21
Nodes (13): build_live_stt(), build_live_tts(), The Deepgram plugins the live agent worker plugs into its LiveKit session:…, Streaming transcription for the call; None without a Deepgram key., The interviewer's voice for the call; None without a Deepgram key., livekit_plugins, STT, anyio (+5 more)

### Community 316 - "summarize_job_description"
Cohesion: 0.10
Nodes (33): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), NamedTuple, SummaryInputs, fill_summaries(), main(), ChatModel (+25 more)

### Community 317 - "test_interviews_reply_attempts.py"
Cohesion: 0.24
Nodes (10): clock_of(), parametrize, The attempt header the four reply loops share (decide, write, write stream,…, `time_left` returning each value in turn., test_a_cancellation_in_the_loop_body_is_not_swallowed(), test_a_retry_with_less_than_the_minimum_time_left_does_not_start(), test_each_attempt_receives_the_time_left_when_it_starts(), test_it_stops_at_the_maximum_number_of_attempts() (+2 more)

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
Cohesion: 0.09
Nodes (43): Read your filled-in sheet, print how often each arm ranked first, then post…, run_ranking(), Acceptance Criteria, Constraints, Edge Cases, Feature: C1 — Custom interviews in the backend, Goal, Non-Functional (+35 more)

### Community 322 - "test_format_parts.py"
Cohesion: 0.47
Nodes (9): outcomes(), The format-parts call (AF0 step 6): one question, its type and the answer in;…, run(), story_reply(), test_a_transport_error_gives_no_result_and_returns_the_error(), test_a_valid_reply_gives_the_marked_parts_and_its_usage(), test_an_invalid_first_reply_is_retried_once_and_the_second_is_used(), test_no_answer_or_quote_text_reaches_the_logs() (+1 more)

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
Cohesion: 0.11
Nodes (26): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+18 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "hint_for"
Cohesion: 0.20
Nodes (10): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the…, reason_codes(), test_a_rate_limit_hint_says_it_is_not_a_quality_problem(), test_every_other_failure_has_a_hint() (+2 more)

### Community 330 - "Feature: C2 — Custom Interviewer page"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: C2 — Custom Interviewer page, Functional, Goal, Non-Functional (+7 more)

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

### Community 336 - "AF2 (rubric v2 and follow-up gaps per type) vs. the baselines"
Cohesion: 0.22
Nodes (7): AF2 (rubric v2 and follow-up gaps per type) vs. the baselines, Case sets, Failures, How the runs were made, Per-call token change, Scores, What this shows

### Community 337 - "test_answer_stream.py"
Cohesion: 0.09
Nodes (17): assert_one_terminal(), follow_up_json(), message_count(), fixture, parametrize, POST /interviews/{id}/messages/stream: one answer turn as Server-Sent Events…, An owner with a started 3-question behavioral interview: (owner, session_id,…, started() (+9 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Implementation: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.14
Nodes (13): verdict(), Baseline Failures, Changes Made, Deviations from Plan, Implementation: Eval runs in Langfuse (scores + datasets), Known Issues, Links, Open Questions (+5 more)

### Community 341 - "QuestionCategory"
Cohesion: 0.06
Nodes (67): _check_question(), HeaderSplit, InterviewerReply, _normalized(), parse_interviewer_reply(), parse_streamed_reply(), BaseModel, NamedTuple (+59 more)

### Community 344 - "tests/conftest.py"
Cohesion: 0.03
Nodes (71): _formatter(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler, What the candidate said in `audio`. Nothing is stored: the text only becomes an… (+63 more)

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

### Community 365 - "test_shipped_corpus.py"
Cohesion: 0.10
Nodes (19): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Knowledge-base RAG for the question writer (Slice 8a) (+11 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "RetryPolicy"
Cohesion: 0.03
Nodes (90): EmbeddingResult, BaseModel, build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, GoogleEmbedder, Any, BaseTransport, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over… (+82 more)

### Community 368 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 369 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 370 - "UUIDPrimaryKeyMixin"
Cohesion: 0.03
Nodes (85): ErrorBody, ErrorResponse, BaseModel, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions (+77 more)

### Community 371 - "Interview Modes Roadmap (Cuewise)"
Cohesion: 0.22
Nodes (8): After the MVP, Build order, Interview Modes Roadmap (Cuewise), P1: Time cap, P2: Follow-ups in custom interviews, Phases, Progress, The rules for this path

### Community 372 - "Learnings: U5d — Focus the questions"
Cohesion: 0.15
Nodes (13): Why a section can't serve as a rubric. Judging an answer needs one Strong and…, _rubric_problems(), 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me / measurements (+5 more)

### Community 373 - "Setup strong-backend-mid-no-jd+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid-no-jd+resume, X, Y

### Community 374 - "Setup strong-backend-mid+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid+resume, X, Y

### Community 375 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b), Known Issues, Links, Skills Consulted During Implementation, Status (+4 more)

### Community 376 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "Learn: The `app/ai/` package (AI code organised by capability)"
Cohesion: 0.14
Nodes (15): 1. Why it exists, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: The `app/ai/` package (AI code organised by capability) (+7 more)

### Community 380 - "Learn: Turn-taking and timing in a live voice interview (U8c1)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Turn-taking and timing in a live voice interview (U8c1)

### Community 381 - "prompt_template"
Cohesion: 0.21
Nodes (16): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, ChatPromptTemplate, test_a_second_task_with_its_own_strategy_leaves_the_first_alone(), build(), parametrize, The shared prompt loader (prompt-registry AC9, EC13) and the text -> LangChain…, _system() (+8 more)

### Community 382 - "._next"
Cohesion: 0.22
Nodes (8): Testing Strategy, FakeChatReply, FakeStreamReply, AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult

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

### Community 390 - "Learn: A prompt registry with Langfuse Prompt Management (U4)"
Cohesion: 0.15
Nodes (11): The route's last good Langfuse text, else its routed repo version. Never does…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+3 more)

### Community 391 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+5 more)

### Community 392 - "test_drill_create.py"
Cohesion: 0.22
Nodes (12): parametrize, _questions(), AF4a step 4: POST /interviews/drills creates a drill session with its first…, _sessions(), test_a_bad_create_request_is_422_and_creates_nothing(), test_a_drill_is_created_with_its_session_and_first_typed_question(), test_an_unusable_writer_reply_fails_the_start_and_saves_nothing(), test_each_type_derives_its_interview_type_and_category() (+4 more)

### Community 393 - "check_sdks"
Cohesion: 0.18
Nodes (13): Review, check_sdks(), _is_agent_folder(), _is_allowed_in_agent(), _is_llm_library(), parametrize, Every import of LangChain or a vendor SDK in an `app/` file outside `app/ai/`…, `from livekit import rtc` is the framework; `from livekit import api` or… (+5 more)

### Community 394 - "Interviewer"
Cohesion: 0.07
Nodes (50): Decision, Interviewer, apply_limits(), _decision_label(), fail_undecided(), plan_write(), UUID, The code's say over an answer turn: the shared deadline, the follow-up cap and… (+42 more)

### Community 395 - "Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?), Overview, Project Rules Applied, Ready to Implement (+4 more)

### Community 396 - "Implementation Plan: U5d — Focus the questions"
Cohesion: 0.17
Nodes (11): Approaches Considered, Blockers & Resolutions, Implementation Plan: U5d — Focus the questions, Moved to PM1 (post-MVP; not part of U5d), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 397 - "InterviewQuestion"
Cohesion: 0.04
Nodes (105): build_threads(), Evidence, _has_markup(), NamedTuple, _question_score(), End-of-interview feedback: what the score and write calls must return, and the…, Stored rows as plain values, one thread per main question in interview order (a…, _RawEvidence (+97 more)

### Community 398 - "feedback_score_v4.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 399 - "Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 400 - "test_chat_factory.py"
Cohesion: 0.07
Nodes (36): LlmSettings, ProviderConfig, BaseModel, field_validator, One listed provider, resolved from its vendor settings., Assertion edits for renamed setting paths (AC10), Baseline Failures, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module) (+28 more)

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
Nodes (83): ChatMessage, LLMTimeoutError, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, langchain_message(), BaseMessage, The conversion of a prompt's text (`prompts_registry.py` reads the files) into…, Our message as a LangChain message object (never a `("role", "text")` tuple:… (+75 more)

### Community 407 - "fixture"
Cohesion: 0.03
Nodes (81): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: AF4a — Drill in the backend, Functional, Goal, Non-Functional (+73 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): Assumptions to verify (external system behaviour), Blockers, Constraints, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 410 - "follow_up_decision_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 411 - "_FakeDispatchApi"
Cohesion: 0.21
Nodes (8): Constraints, _dispatcher(), _FakeDispatchApi, Exception, Stands in for `LiveKitAPI`: an async context manager whose…, test_a_client_error_is_the_dispatch_error_without_the_library_text(), test_a_dispatch_sends_the_agent_name_and_room_with_no_metadata(), test_a_slow_client_times_out_as_the_dispatch_error()

### Community 412 - "Implementation Plan: AF3a — Format hint while answering"
Cohesion: 0.18
Nodes (10): Approaches Considered, Blockers & Resolutions, Implementation Plan: AF3a — Format hint while answering, Overview, Plan Review, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 413 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 414 - "RubricEntry"
Cohesion: 0.27
Nodes (6): model_validator, Self, What one criterion asks, an anchor per score, and what each level group needs., One criterion of the v1 feedback rubric, which belongs to a category., RubricCriterion, RubricEntry

### Community 415 - "interviews_agent_main.py"
Cohesion: 0.03
Nodes (117): AgentServer, AgentSession, AgentSessionUsage, build_prompt_store(), Stop the line playing now and any queued behind it. True when a line was…, attach_events(), on_close(), on_error() (+109 more)

### Community 416 - "Learn: counting barge-in (a candidate cutting a question short)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: counting barge-in (a candidate cutting a question short)

### Community 417 - "Feature: Settings refactor (grouped, owned by their users)"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: Settings refactor (grouped, owned by their users), Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 418 - "Learn: the drill page (AF4b)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 419 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+2 more)

### Community 420 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 421 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 422 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.18
Nodes (10): Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+2 more)

### Community 423 - "Implementation Plan: Follow-up Questions (decide / write split)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Follow-up Questions (decide / write split), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 424 - "Learn: one room UI for Join now and Join live"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 425 - "TracerHandle"
Cohesion: 0.12
Nodes (13): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, BaseCallbackHandler, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me (+5 more)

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

### Community 431 - "interview_report.py"
Cohesion: 0.25
Nodes (8): html_target(), Path, UUID, Print the cost, effectiveness and efficiency of the interviewer. Numbers and…, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order., read_log_lines(), test_the_script_reads_the_rotated_log_before_the_current_one()

### Community 432 - "JobRole"
Cohesion: 0.03
Nodes (145): prompt_registry(), The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, The app's registry, loaded once per process., JobRole, Level, NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, The v2 feedback rubric file (AF2): the criteria of each question type, with… (+137 more)

### Community 433 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 434 - "Implementation: C3 — Feedback on custom interviews"
Cohesion: 0.12
Nodes (15): 9. The baseline comparison (after the maintainer's runs), Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: C3 — Feedback on custom interviews, Links (+7 more)

### Community 436 - "PageParams"
Cohesion: 0.06
Nodes (47): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, total() (+39 more)

### Community 437 - "Implementation Plan: Interview Room (backend)"
Cohesion: 0.20
Nodes (9): Approaches Considered, Blockers & Resolutions, Implementation Plan: Interview Room (backend), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 438 - "build_usage_report"
Cohesion: 0.24
Nodes (14): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, main(), q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums() (+6 more)

### Community 439 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 440 - "test_context_controller.py"
Cohesion: 0.28
Nodes (12): candidate_messages(), noted(), fixture, run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer() (+4 more)

### Community 441 - "Implementation Plan: AF0 — Spike: marking format parts"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AF0 — Spike: marking format parts, Overview, Plan Review, Project Rules Applied (+4 more)

### Community 442 - "Feature: AF1 — Question types and the planned mix"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Edge Cases, Feature: AF1 — Question types and the planned mix, Functional, Goal (+7 more)

### Community 443 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (16): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal (+8 more)

### Community 444 - "AF3 (format breakdown in feedback) vs. the AF0 bars and the baselines"
Cohesion: 0.20
Nodes (9): AF3 (format breakdown in feedback) vs. the AF0 bars and the baselines, Cost and time, Decision, Per type (agreement on required parts), Regression: AF0's 30 cases alone (`--cases af0`), Regression: feedback, Runs (the first attempt, 2026-12-16, is kept as history), The bars (44 cases, the worst of the repeats decides) (+1 more)

### Community 447 - "TurnTakingCounts"
Cohesion: 0.05
Nodes (41): Played, NamedTuple, How a spoken line went, as far as LiveKit reported it: when its first audio…, Done when the line has been played or interrupted. Raises when speech is not…, call_usage_log_fields(), Any, The fields of the call's one `live_call_usage` line: numbers and model names…, log_usage() (+33 more)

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

### Community 452 - "Implementation Plan: U8a — LiveKit spike"
Cohesion: 0.20
Nodes (9): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8a — LiveKit spike, Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation (+1 more)

### Community 453 - "CandidateProfile"
Cohesion: 0.08
Nodes (43): CandidateProfile, ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple, Scoring an extracted profile against a hand-labelled synthetic résumé (resume-…, score_profile() (+35 more)

### Community 454 - "test_answer_llm.py"
Cohesion: 0.12
Nodes (18): Learning Log (`learnings.md`), 5. What can go wrong, Known Follow-ups (story 3: Chat with the interviewer), Trade-offs & Rationale, itertools, messages(), questions(), Answer every question of a started interview; returns the list of answer… (+10 more)

### Community 455 - "Embedder"
Cohesion: 0.05
Nodes (40): Embedder, Protocol, `top_k_by_input` is how many notes each input case gets (0 = none; default the…, 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding (+32 more)

### Community 456 - "Feature: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.18
Nodes (10): Blockers, Constraints, Feature: Layered Modules (route -> controller -> service -> repository), Goal, Non-Functional, Out of Scope, Problem, Requirements (+2 more)

### Community 457 - "Feature: U5d — Focus the questions"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions, Functional, Goal, Non-Functional (+6 more)

### Community 458 - "Implementation Plan: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Learning Log (`learnings.md`), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 459 - "Learn: the Custom Interviewer page (C2)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 460 - "fake_reply"
Cohesion: 0.11
Nodes (31): ExtractionFailedError, Exception, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the…, _fake(), fake_reply(), An AIMessage shaped like Gemini's: usage in `usage_metadata` (None = the vendor…, parametrize, stored_session() (+23 more)

### Community 461 - "_Stt"
Cohesion: 0.20
Nodes (5): The speech-to-text seam of a test: a scripted transcriber and a fresh per-test…, LiveKit refuses to send the agent., No LiveKit configured for dispatching., No transcriber configured (DEEPGRAM_API_KEY blank)., _Stt

### Community 462 - "build_format_parts_context"
Cohesion: 0.36
Nodes (8): build_format_parts_context(), Check results, build(), parametrize, test_a_fake_closing_tag_in_the_answer_is_neutralized(), test_a_pinned_version_is_the_one_sent(), test_the_question_and_the_answer_are_sent_as_fenced_data_after_the_instructions(), test_the_system_prompt_lists_the_parts_of_the_questions_type_and_no_other()

### Community 463 - "load_format_parts_cases"
Cohesion: 0.39
Nodes (9): load_format_parts_cases(), raw_cases(), test_a_kind_that_contradicts_its_labels_fails_naming_the_case(), test_a_label_for_a_part_the_type_does_not_have_fails_naming_the_case(), test_a_missing_required_label_fails_naming_the_case(), test_a_set_with_five_cases_of_one_type_fails(), test_every_case_labels_exactly_the_parts_of_its_type_in_a_way_its_kind_allows(), test_the_real_set_loads_and_meets_the_set_rules() (+1 more)

### Community 464 - "U0 baselines"
Cohesion: 0.14
Nodes (13): AF1 baselines (question types, v17-v19), AF2 baselines (rubric v2, follow-up gaps per type), AF3 baselines (format breakdown, format_parts_v1 on a larger set), Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1) (+5 more)

### Community 465 - "Implementation: U5d — Focus the questions"
Cohesion: 0.14
Nodes (13): 4 (done) → waiting for the maintainer, Baseline Failures, Current Step, Debug Log, Implementation: U5d — Focus the questions, Known Issues, Links, Open Questions (+5 more)

### Community 466 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.20
Nodes (9): Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 467 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.20
Nodes (9): Architecture & Design, Goals (standing in for the spec), Implementation Plan: Split interviews_dependencies.py by responsibility, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 468 - "C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline"
Cohesion: 0.29
Nodes (6): C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline, Decision, Failures, Scores, The new cases, What this shows

### Community 469 - "RecordingClient"
Cohesion: 0.25
Nodes (3): Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, recording(), RecordingClient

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
Cohesion: 0.15
Nodes (12): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04) (+4 more)

### Community 474 - "AiSettings"
Cohesion: 0.08
Nodes (43): AiSettings, App, database and auth settings. Every other group lives with its owner: the AI…, Settings, env_names(), The environment variable names a settings group reads: the field's alias, or…, known_env_names(), Every variable some settings group reads: core, AI and the interviews feedback…, FeedbackSettings (+35 more)

### Community 475 - "Implementation Plan: AF2 — Rubric v2 and follow-up gaps per type"
Cohesion: 0.14
Nodes (12): The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AF2 — Rubric v2 and follow-up gaps per type, Overview, Plan Review, Project Rules Applied (+4 more)

### Community 476 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Ready to Implement, Skills Consulted (+2 more)

### Community 477 - "Learn: custom interviews in the backend (C1)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: custom interviews in the backend (C1)

### Community 478 - "5. What can go wrong"
Cohesion: 0.25
Nodes (9): 5. What can go wrong, parametrize, test_a_long_question_names_its_index_never_its_text(), test_a_mixed_list_is_422(), test_a_wrong_type_is_422(), test_an_extra_field_is_422(), test_eleven_questions_are_422_and_ten_are_201(), test_more_than_fifty_raw_items_are_422() (+1 more)

### Community 479 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 480 - "rubric_version"
Cohesion: 0.11
Nodes (19): The rubric these threads are scored with, stored on the feedback row., rubric_version(), Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Edge Cases, Feature: AF2 — Rubric v2 and follow-up gaps per type (+11 more)

### Community 481 - "Learn: time-based interviews (T1)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: time-based interviews (T1)

### Community 482 - "TranscriptionResult"
Cohesion: 0.25
Nodes (5): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, test_125_s_or_an_unreported_duration_is_accepted()

### Community 483 - "test_tracing_lifespan.py"
Cohesion: 0.20
Nodes (7): fastapi_testclient, The app lifespan runs the prompt check before anything else (prompt-registry…, The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 484 - "Review"
Cohesion: 0.25
Nodes (8): What a grouped arm sends on the stream route, chosen per write as the app does:…, u5n_arm_prompts(), Check results, Open findings: commands for you (R1, R2), R2 result (run `20261206-105258`, `--arms C,D --blocking --repeat 2 --seed 2614`, gemini-3.5-flash-lite, 2026-12-06), R6 plan (decided with the maintainer on 2026-12-06: tighten the rule in a v13 and re-test), Review, Traceability

### Community 485 - "Learn: Job URL import and SSRF (Slice 8b)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Job URL import and SSRF (Slice 8b)

### Community 486 - "Learn: a ticket into one LiveKit room (U8b1 live token route)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: a ticket into one LiveKit room (U8b1 live token route)

### Community 487 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

### Community 488 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+2 more)

### Community 489 - "Affected Files & Patterns"
Cohesion: 0.33
Nodes (5): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, Affected Files & Patterns

### Community 490 - "FetchError"
Cohesion: 0.33
Nodes (4): FetchError, BaseTransport, Exception, Resolver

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

### Community 504 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 505 - "check_core"
Cohesion: 0.33
Nodes (6): Skills Consulted During Implementation, check_core(), Every `app/core` import of a feature module (`app.modules...`) or of…, test_a_core_file_importing_a_feature_module_is_reported(), test_a_core_file_importing_only_core_and_libraries_is_clean(), test_the_real_core_imports_no_feature_module()

### Community 506 - "experiments"
Cohesion: 0.33
Nodes (6): case(), experiments(), fixture, A write or stream run writes AF1's type sheets next to `--sheet` (default…, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…, type_sheet_dir()

### Community 507 - "Feature: U8b2a — The agent runs a saved interview"
Cohesion: 0.18
Nodes (10): Blockers, Defaults chosen without asking (overrule at review), Feature: U8b2a — The agent runs a saved interview, Goal, Non-Functional, Out of Scope, Problem, Requirements (+2 more)

### Community 508 - "test_keyterms.py"
Cohesion: 0.47
Nodes (5): parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text()

### Community 509 - "sortable"
Cohesion: 0.40
Nodes (5): fixture, Five sessions stored directly (oldest first), with values that sort differently…, One interview of each status, started in this order: completed, then abandoned,…, sortable(), three_statuses()

### Community 520 - "interviews_live_turn_service.py"
Cohesion: 0.04
Nodes (62): anyio_to_thread, _ms(), Clock, Protocol, StrEnum, VoiceEvent, The live interviewer's rules, with no LiveKit in them (U8b2a): what to say on…, One line per submitted turn: numbers (ms), flags and codes, never what was… (+54 more)

## Knowledge Gaps
- **2445 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+2440 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4793 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **66 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `test_generation_arms.py`, `Grader`, `.validate`, `test_ranking_verdict.py`, `test_decide.py`, `run_cases`, `interviews_live_turn_service.py`, `interviews_constants.py`, `test_summary_evals.py`, `llm`, `interviews/conftest.py`, `InterviewsRepository`, `Implementation: Langfuse Tracing`, `test_prompt_sync.py`, `LLMTimeoutError`, `Feature: Langfuse experiments for the interviews evals`, `LLMResult`, `test_feedback_endpoint.py`, `test_live_turn_service.py`, `interviews_agent_main.py`, `test_prompt_store_context.py`, `FakeChatModel`, `5. What can go wrong`, `interviews_feedback_service.py`, `TracerHandle`, `interviews_context.py`, `Completed Steps`, `test_tracing_routes.py`, `Any`, `test_chat_stream.py`, `test_feedback_turn.py`, `summarize_job_description`, `prompts_sync.py`, `test_write.py`, `test_generation_eval.py`, `test_format_parts_evals.py`, `interviews_rag_evals.py`, `CandidateProfile`, `Embedder`, `interviews_evals.py`, `fake_reply`, `interviews_feedback_evals.py`, `test_feedback_evals.py`, `FakeProvider`, `Implementation: Eval runs in Langfuse (scores + datasets)`, `RecordingClient`, `test_prompt_store.py`, `interviews_format_parts_evals.py`, `test_tracing_lifespan.py`, `test_feedback_mark.py`, `test_retrieval_eval.py`, `PromptStore`, `RetryPolicy`, `experiments`, `FakeLangfuse`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Why does `QuestionType` connect `QuestionType` to `LLMServerError`, `test_generation_arms.py`, `Grader`, `Implementation Plan: AF1 — Question types and the planned mix`, `test_drill_attempts.py`, `interviews_constants.py`, `test_drill_create.py`, `interviews_feedback_controller.py`, `InterviewQuestion`, `interviews/conftest.py`, `LLMResult`, `User`, `test_af2_evals.py`, `InvalidReplyError`, `StoredResult`, `test_type_evals.py`, `test_feedback_format_breakdown.py`, `JobRole`, `interviews_context.py`, `FollowUpGap`, `Feature: AF0 — Spike: marking format parts`, `test_question_types.py`, `Implementation Plan: AF0 — Spike: marking format parts`, `test_feedback_contract.py`, `test_format_parts_evals.py`, `test_format_parts.py`, `interviews_evals.py`, `interviews_feedback_evals.py`, `load_format_parts_cases`, `build_format_parts_context`, `FakeProvider`, `test_feedback_evals.py`, `QuestionCategory`, `score_case`, `Implementation Plan: AF2 — Rubric v2 and follow-up gaps per type`, `interviews_format_parts_evals.py`, `test_af3_evals.py`, `test_feedback_mark.py`, `test_create_interview.py`, `FormatPart`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `interviews_constants.py`, `Interviewer`, `llm`, `test_rag_evals.py`, `InterviewQuestion`, `pytest`, `LLMTimeoutError`, `LLMResult`, `User`, `Reset`, `FakeChatModel`, `interviews_feedback_service.py`, `test_chat_contract.py`, `test_speech.py`, `Implementation: U3b1 Interview calls on LangChain`, `Completed Steps`, `test_gateway.py`, `test_chat_stream.py`, `summarize_job_description`, `LLMBadResponseError`, `FakeEmbedder`, `interviews_rag_evals.py`, `interviews_evals.py`, `FakeProvider`, `QuestionCategory`, `Cuewise BE — Project Instructions`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `test_knowledge_ingest.py`, `TranscriptionResult`, `Feature: Langfuse Tracing`, `RetryPolicy`, `test_stream_answer.py`, `errors.py`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 37 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `Implementation Steps`) actually correct?**
  _`FakeChatModel` has 37 INFERRED edges - model-reasoned connections that need verification._
- **Are the 61 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 61 INFERRED edges - model-reasoned connections that need verification._
- **Are the 126 inferred relationships involving `QuestionType` (e.g. with `FeedbackThread` and `StoredQuestion`) actually correct?**
  _`QuestionType` has 126 INFERRED edges - model-reasoned connections that need verification._
- **Are the 66 inferred relationships involving `User` (e.g. with `AuthController` and `get_current_user()`) actually correct?**
  _`User` has 66 INFERRED edges - model-reasoned connections that need verification._
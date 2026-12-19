# Graph Report - cuewise-be  (2026-12-19)

## Corpus Check
- 832 files · ~931,112 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 18 file(s) not represented in the graph (top: (none) 6, .jsonl 5, .example 1)

## Summary
- 11829 nodes · 32803 edges · 513 communities (448 shown, 65 thin omitted)
- Extraction: 79% EXTRACTED · 21% INFERRED · 0% AMBIGUOUS · INFERRED: 6936 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8d2e8fde`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- FakeEmbedder
- test_interview_report.py
- test_ranking_verdict.py
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- test_drill_attempts.py
- run_cases
- test_profile_eval_metrics.py
- test_summary_evals.py
- interviews_feedback_controller.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- collections_abc
- test_deepgram.py
- test_realtime_livekit.py
- InterviewsRepository
- test_safe_fetch.py
- Implementation: Langfuse Tracing
- DeepgramSynthesizer
- cuewise-be
- SafeFetcher
- typing
- test_feedback_endpoint.py
- test_live_turn_service.py
- User
- test_af2_evals.py
- interviews_answer_service.py
- Tracer
- FakeChatModel
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- QuestionType
- interviews_rag_evals.py
- note_parsing.py
- interviews_feedback.py
- auth_dependencies.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- live_caller.py
- Blind ranking
- test_speech.py
- test_transcribe.py
- test_config.py
- interviews_context.py
- split_wait_phrase
- parse_decision_reply
- Implementation: U8b2b — Repeat, finish on feedback, measure
- get_logger
- ContextManager
- test_start_llm.py
- test_job_url.py
- Interview Answer Formats Roadmap (Cuewise)
- interviews_report.py
- interviews_job_url_service.py
- test_feedback_turn.py
- test_feedback_contract.py
- Implementation: Context Management for the Interview LLM Calls
- Rules
- prompts_sync.py
- test_format_parts_evals.py
- test_retrieval_service.py
- profile_reply.py
- test_profile_routes.py
- test_retrieval_case_set.py
- test_live_summary.py
- Implementation Plan: UUID primary keys
- test_job_url_utils.py
- interviews_evals.py
- tests/conftest.py
- test_live_token.py
- .routes
- Implementation: Résumé upload and candidate profile (Slice 8c)
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- test_feedback_evals.py
- load_registry
- RetryPolicy
- FakeProvider
- InterviewerInputs
- Feature: Interview Feedback and Scoring (Slice 6)
- topic_order_verdicts
- test_follow_ups.py
- Role
- .build
- test_agent_call.py
- Implementation Steps
- test_prompt_store.py
- Implementation Steps
- SettingsGroup
- test_settings_base.py
- Langfuse Observability
- Implementation Plan: U8b2a — The agent runs a saved interview
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- interviews_format_parts_evals.py
- test_af3_evals.py
- check_prompts
- Implementation: Résumé-aware interview (Slice 8d)
- test_profile_read_resume.py
- test_feedback_mark.py
- interviews_job_url_utils.py
- test_create_interview.py
- Implementation: Follow-up Questions (decide / write split)
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- test_feedback_context.py
- InterviewQuestion
- Learn: marking format parts (AF0 spike)
- Langfuse
- Implementation: Live call in the interview room's UI
- merge_note_rankings
- 4. How it works
- The fundamentals
- Langfuse Implementation Notes
- U3: Migrate to LangChain + provider fallback chain
- test_rag_evals.py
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
- Feature: Follow-up Questions (decide / write split)
- Judge Calibration
- profile_resume_utils.py
- test_decide.py
- Blind ranking
- interviews_constants.py
- Prompt Engineering
- Implementation: C1 — Custom interviews in the backend
- Langfuse Implementation Notes
- parse_note
- test_reply_contract.py
- Feature: Context Management for the Interview LLM Calls
- Implementation Steps
- Langfuse v4 project migration
- Judge Calibration
- interviews_model.py
- test_prompt_sync.py
- Prompt Engineering
- test_drill_guards.py
- interviews_retrieve.py
- Implementation: Agentic Workflow v2
- Implementation: U8a — LiveKit spike
- test_start_reference_notes.py
- Feature: AI module restructure (`app/ai/` by capability)
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- profile_evals.py
- How to evaluate an AI feature: from the command to the fix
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
- LlmSettings
- test_feedback_format_breakdown.py
- .acall
- realtime_livekit.py
- Blind ranking
- total
- Feature: U1 structlog (structured JSON logs)
- Implementation Plan: Job URL (Slice 8b)
- Feature: AF3 — Format breakdown in feedback
- Any
- Feature: AF0 — Spike: marking format parts
- Feature: SSE Streaming of the Interview Turn (Slice 4)
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: U8c1 — Turn-taking and timing
- test_profile_evals.py
- test_chat_stream.py
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- Platform and DevOps practice
- EmbeddingKind
- Implementation: T1 — Time-based interviews
- test_write.py
- users_utils.py
- Implementation Plan: Live call in the interview room's UI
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
- StreamedTurn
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
- interviews_feedback_turn.py
- Feature: U8f — Live call screen
- errors.py
- test_layers.py
- Feature: Job URL (Slice 8b)
- LiveAgentSettings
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
- complete_structured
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
- Implementation Plan: U3b1 Interview calls on LangChain
- Implementation: U3a LangChain foundation + first chains
- Implementation Plan: U4 Prompt Registry
- parse_profile_reply
- test_chat_contract.py
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- Implementation: Prompt Registry
- 2. What it is
- Completed Steps
- Implementation Steps
- interview-room/README.md
- fakes_clients.py
- test_question_types.py
- interviewer_v7_json.md
- test_type_prompts.py
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- pytest
- summarize_job_description
- ReplyAttempts
- test_retry_budget.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- test_generation_eval.py
- json
- Feature: LLM as the Interviewer (it asks the questions)
- log_llm_call
- test_answer_with_profile.py
- Setup complete-behavioral-junior+resume
- test_start_with_profile.py
- Setup long-job-description-frontend-junior
- _Live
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
- run_summary
- test_rubric_v2.py
- app_logs
- Implementation: Layered Modules (route -> controller -> service -> repository)
- test_get_interview.py
- Learn: the fallback to the old voice flow (U8c3)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Learn: Knowledge-base RAG for the question writer (Slice 8a)
- Setup strong-backend-mid
- GoogleEmbedder
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- ErrorResponse
- Interview Modes Roadmap (Cuewise)
- Implementation Plan: U8b1 — Live token route
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- Langfuse
- interviewer_v10.md
- interviewer_v9.md
- build_embedder
- Learn: Turn-taking and timing in a live voice interview (U8c1)
- prompt_template
- Implementation Steps
- U5n: notes per input case vs the notes-on baseline
- test_typed_decide.py
- Learn: the live call screen (U8f)
- Feature: C3 — Feedback on custom interviews
- profile_resume_files.py
- U5d: topic order per input case vs U5n's shipped prompts
- Implementation: AI module restructure
- Implementation: U2 — One tenacity retry policy for the AI call layer
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- test_drill_create.py
- Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)
- QuestionCategory
- Feature: AF4a — Drill in the backend
- Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- QuestionTurn
- feedback_score_v4.md
- test_format_parts_answers.py
- Implementation: Settings refactor (grouped, owned by their users)
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- LLMError
- fixture
- interviewer_v13_json.md
- Feature: Langfuse experiments for the interviews evals
- follow_up_decision_v2.md
- test_shipped_corpus.py
- test_transcript.py
- Implementation: Split interviews_dependencies.py by responsibility
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- test_agent_livekit.py
- Learn: counting barge-in (a candidate cutting a question short)
- llm
- Feature: Start an Interview (backend)
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- test_answer_interview.py
- Learn: Adding interview roles (designer, qa, devops)
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- .stream
- Learn: one room UI for Join now and Join live
- Learn: feedback for custom interviews (C3)
- Feature: U8c1 — Turn-taking and timing
- Learn: Context management (what to send, and what it costs)
- Feature: U8b1 — Live token route
- Implementation Plan: T1 — Time-based interviews
- main
- JobRole
- Learn: Layered architecture (route -> controller -> service -> repository)
- Implementation: C3 — Feedback on custom interviews
- test_tracing_routes.py
- PageParams
- test_me.py
- build_usage_report
- Slices in detail
- test_context_controller.py
- Implementation Plan: AF0 — Spike: marking format parts
- Feature: AF1 — Question types and the planned mix
- Feature: Résumé-aware interview (Slice 8d)
- AF3 (format breakdown in feedback) vs. the AF0 bars and the baselines
- livekit_protocol_room
- Implementation: U8c2 — Barge-in
- Langfuse CI/CD
- format_parts_v1.md
- quote_problem
- Langfuse CI/CD
- Implementation: AF3a — Format hint while answering
- CandidateProfile
- test_answer_llm.py
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Feature: Layered Modules (route -> controller -> service -> repository)
- test_knowledge_ingest_cli.py
- Implementation Plan: LLM as the Interviewer (it asks the questions)
- Learn: the Custom Interviewer page (C2)
- test_job_description_summary.py
- Implementation Plan: Start an Interview (backend)
- Feature: U3a LangChain foundation + first chains
- load_format_parts_cases
- U0 baselines
- Implementation: U5d — Focus the questions
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- Implementation Plan: Split interviews_dependencies.py by responsibility
- C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline
- RecordingClient
- Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)
- feedback_score_v3.md
- feedback_write_v2.md
- Learnings: U5n — Make the notes help
- Settings
- Implementation Plan: AF2 — Rubric v2 and follow-up gaps per type
- Implementation Plan: Résumé-aware interview (Slice 8d)
- Learn: LangChain as the call layer, one task at a time (U3a)
- ._provider_call
- Learn: Résumé-aware interview (Slice 8d)
- Feature: AF2 — Rubric v2 and follow-up gaps per type
- test_feedback_typed_context.py
- Implementation Plan: Interview History List (backend)
- test_tracing_lifespan.py
- test_llm_fixture.py
- Learn: Prompt registry (one place for prompt versions and routing)
- Learn: a ticket into one LiveKit room (U8b1 live token route)
- Learn: the interviewer agent that runs a saved interview (U8b2a)
- Learn: Splitting the interviews dependency wiring
- Learn: Résumé upload and the candidate profile (Slice 8c)
- test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction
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
- Learn: Drill in the backend (AF4a)
- U2 (tenacity) vs. the U0 baseline
- Feature: U8b2a — The agent runs a saved interview
- test_keyterms.py
- 7. What surprised me
- .insert_feedback
- ._generate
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
- `Acceptance Criteria` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py
- `Functional` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py

## Import Cycles
- None detected.

## Communities (513 total, 65 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.08
Nodes (44): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, Any, chunks(), chunks(), _Flaky (+36 more)

### Community 1 - "LLMServerError"
Cohesion: 0.10
Nodes (58): anyio_lowlevel, LLMRateLimitError, LLMServerError, 5xx or a dropped connection: the provider's side failed., parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is… (+50 more)

### Community 2 - "FakeEmbedder"
Cohesion: 0.07
Nodes (68): KnowledgeRepository, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, FakeEmbedder, Deterministic vectors (seeded by each text), or scripted ones per text so a…, ProviderChatModel (+60 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.10
Nodes (67): log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http() (+59 more)

### Community 4 - "test_ranking_verdict.py"
Cohesion: 0.11
Nodes (44): _check_verdict(), _group_verdict(), group_verdicts(), GroupVariety, GroupVerdict, _print_group_verdicts(), ranking_verdict(), RankingReport (+36 more)

### Community 5 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 6 - "test_drill_attempts.py"
Cohesion: 0.07
Nodes (54): InterviewDrillAttempt, AF4a: one answer to a drill question, marked at once. A drill allows several…, Save one attempt, only if the drill is still in progress on the question it was…, 5. What can go wrong, 7. What surprised me, parts_reply(), A marking reply (AF3's format-parts shape) claiming `present` parts with a…, _question() (+46 more)

### Community 7 - "run_cases"
Cohesion: 0.05
Nodes (49): _evaluation(), git_commit(), notes_fingerprint(), Any, CompletedProcess, Score, Run every case once, in order, as one Langfuse experiment run; whatever the run…, The short commit hash, `-dirty` when the working tree has changes, `unknown`… (+41 more)

### Community 8 - "test_profile_eval_metrics.py"
Cohesion: 0.08
Nodes (51): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+43 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.10
Nodes (33): Check, check_summary(), _has_fact(), load_summary_cases(), BaseModel, ChatModel, model_validator, Path (+25 more)

### Community 10 - "interviews_feedback_controller.py"
Cohesion: 0.05
Nodes (51): PartMark, NamedTuple, feedback_out(), FeedbackController, _parts_out(), UUID, End-of-interview feedback: request -> FeedbackService, stored row ->…, The feedback and True when generated now (201), False when it was already… (+43 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.06
Nodes (53): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: AF4a — Drill in the backend, Known Issues, Links (+45 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "collections_abc"
Cohesion: 0.05
Nodes (86): get_chat_model(), get_tracer(), ChatModel, Request dependencies for the AI services every feature shares, built once at…, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); a disabled tracer when the lifespan…, Context management: the one place that decides what each LLM call sends. The…, Per-user cap on live-token requests. One limiter instance per process (see… (+78 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.09
Nodes (42): Review, anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber() (+34 more)

### Community 16 - "test_realtime_livekit.py"
Cohesion: 0.13
Nodes (17): decode(), _dispatcher(), _FakeDispatchApi, issuer(), Exception, fixture, The token the issuer signs, decoded with the test secret the way LiveKit would…, Stands in for `LiveKitAPI`: an async context manager whose… (+9 more)

### Community 17 - "InterviewsRepository"
Cohesion: 0.06
Nodes (28): _history_filter(), _history_order(), InterviewsRepository, Any, datetime, UUID, Reload rows a commit expired, so reading their fields later needs no database…, A page of the user's sessions in the requested order, each with the main-… (+20 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (42): FetchedPage, Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request (+34 more)

### Community 19 - "Implementation: Langfuse Tracing"
Cohesion: 0.15
Nodes (12): Baseline Failures, Commit message suggestion, Deviations from Plan, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+4 more)

### Community 20 - "DeepgramSynthesizer"
Cohesion: 0.11
Nodes (22): build_synthesizer(), build_transcriber(), Speech-to-text for voice answers; None without a key. Never traced: audio and…, Text-to-speech for the interviewer's voice; None without a key (the interview…, DeepgramSynthesizer, Any, Aura text-to-speech: the text goes in a JSON body, the voice (`model`) and…, Skills Consulted During Implementation (+14 more)

### Community 26 - "SafeFetcher"
Cohesion: 0.05
Nodes (37): _decode(), FetchError, is_public_address(), BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach…, Scheme, credentials, port and every resolved address. Returns the address to… (+29 more)

### Community 27 - "typing"
Cohesion: 0.04
Nodes (83): anyio, AiSettings, ChatChain, Ordered `(provider name, chat model)` pairs; the first is the primary., build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in…, load_object(), Reading a model's JSON reply: one optional ```json fence around one JSON… (+75 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.11
Nodes (65): InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, Known Issues, 5. What can go wrong, 8. Check your understanding, assert_no_pasted_text(), custom_interview(), interview() (+57 more)

### Community 29 - "test_live_turn_service.py"
Cohesion: 0.13
Nodes (37): Acknowledge, CallRefused, The agent can't run this room. `reason`: `bad_room`, `not_found` or…, Spoken at once when an answer is submitted; never saved., Where one turn's time went, in ms (None when the turn never reached that…, TurnStages, candidate_rows(), finish_interview() (+29 more)

### Community 30 - "User"
Cohesion: 0.06
Nodes (82): alias, AnswerControllerDep, ForbiddenError, RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., Permission, Route guard: the caller's DB role must be one of `roles`. Use for coarse gates…, Route guard: the caller's DB role must grant every permission in `perms`. (+74 more)

### Community 31 - "test_af2_evals.py"
Cohesion: 0.10
Nodes (30): cases_for_task(), joined_versions(), The cases a task runs. decide: the labelled ones. write: every case but the…, One label for the prompt versions a mixed run used: `follow_up_decision_v1+v2`., Plan Review, Any, BaseMessage, ChatResult (+22 more)

### Community 32 - "interviews_answer_service.py"
Cohesion: 0.02
Nodes (165): current_request_id(), log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, interviewer_inputs(), ActionKnown, Delta, PhaseChanged, NamedTuple (+157 more)

### Community 33 - "Tracer"
Cohesion: 0.03
Nodes (70): AbstractContextManager, build_tracer(), The Langfuse SDK client, for tooling in `ai` that manages prompts (the sync…, Send what is still buffered, then stop the background exporter. Called once at…, On only when both keys are set. `environment` labels every trace: the caller…, Tracer, ChatModel, Completed Steps (+62 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.06
Nodes (87): NamedTuple, A structured call's outcome: the parsed object, or None with `error` saying why…, Structured, LLMRequestError, Other 4xx (bad key, bad request): retrying sends the same broken request again., 5. What can go wrong, 5. What can go wrong, call() (+79 more)

### Community 35 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.05
Nodes (36): Baseline Failures, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: C2 — Custom Interviewer page, Implementation Steps, Overview (+28 more)

### Community 36 - "QuestionType"
Cohesion: 0.12
Nodes (39): InvalidReplyError, Exception, mark_format_parts(), ChatModel, Transport errors are retried by the call helper (on `clock`, waiting with…, FormatPartsInputs, NamedTuple, parse_format_parts_reply() (+31 more)

### Community 37 - "interviews_rag_evals.py"
Cohesion: 0.04
Nodes (99): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, presumption_hits(), Indexes of the questions that contain a presumption phrase (case-insensitive…, _arm_pins(), _arm_plan(), ArmInterview, ArmSummary (+91 more)

### Community 38 - "note_parsing.py"
Cohesion: 0.12
Nodes (21): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), header() (+13 more)

### Community 39 - "interviews_feedback.py"
Cohesion: 0.08
Nodes (62): build_threads(), _check_lengths(), Evidence, FeedbackThread, _has_markup(), is_typed(), parse_write_reply(), BaseModel (+54 more)

### Community 40 - "auth_dependencies.py"
Cohesion: 0.03
Nodes (109): InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, hash_password(), verify_password(), create_token() (+101 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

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
Nodes (22): answered(), assert_hidden(), code(), fixture, parametrize, GET /interviews/{id}/questions/{qid}/speech and /messages/{mid}/speech: the…, An owner with a started backend interview: (owner, session_id, first question)., The first question answered: (owner, session_id, q1, the reaction, q2). (+14 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.08
Nodes (29): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+21 more)

### Community 47 - "test_config.py"
Cohesion: 0.16
Nodes (18): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development(), test_core_holds_only_app_database_and_auth_settings() (+10 more)

### Community 48 - "interviews_context.py"
Cohesion: 0.03
Nodes (147): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, ChatMessage, One turn of the conversation sent to the model. The model keeps no memory:…, BuiltContext, NamedTuple, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput (+139 more)

### Community 49 - "split_wait_phrase"
Cohesion: 0.07
Nodes (40): Stop the line playing now and any queued behind it. True when a line was…, is_repeat_request(), _plain_words(), Lowercase, punctuation (apostrophes too) removed, single spaces: "Didn’t catch…, A short text holding a listed repeat phrase as whole words asks to hear the…, A transcript that ends with a wait phrase ("let me think") gives the words…, split_wait_phrase(), Affected Files & Patterns (+32 more)

### Community 50 - "parse_decision_reply"
Cohesion: 0.12
Nodes (31): parse_decision_reply(), The decide call suggests; the code still applies the follow-up cap and the time…, allowed_gaps(), The type-specific rules the parsers and prompts share (AF2): which follow-up…, The gaps a follow-up on this question may name. None (an untyped question)…, decision(), parametrize, The decide call's contract: {action, gap, note}, closed lists, gap present… (+23 more)

### Community 51 - "Implementation: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.06
Nodes (33): AgentSessionUsage, call_usage_fields(), What the call used, for the cost per minute: counts and vendor/model names, no…, Run each sample-rate conversion a call uses once, before any call starts. On…, warm_up_resamplers(), 1. Why it exists, 2. What it is, 3. When to use it (+25 more)

### Community 52 - "get_logger"
Cohesion: 0.05
Nodes (55): bind_log_context(), get_logger(), Logger, Adds fields to every later log line of the current request (or, outside a…, Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, log_retrieval(), Which reference notes an interview got at start: mode, count, scores, how many… (+47 more)

### Community 53 - "ContextManager"
Cohesion: 0.08
Nodes (66): ContextManager, ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., Task, 5. What can go wrong, Findings, manager() (+58 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (20): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+12 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.12
Nodes (40): 5. What can go wrong, Open Questions, Review, fail(), error(), import_url(), _post(), long_posting() (+32 more)

### Community 56 - "Interview Answer Formats Roadmap (Cuewise)"
Cohesion: 0.22
Nodes (8): AFP1: Drill in the live call, AFP2: Progress per format, After the MVP, Build order, Interview Answer Formats Roadmap (Cuewise), Phases, Progress, The rules for this path

### Community 57 - "interviews_report.py"
Cohesion: 0.07
Nodes (66): Call, group_requests(), _int(), NamedTuple, The events of each request, oldest request first (the id is on every line of…, The requests that logged this session, oldest first: the start, then one…, One `llm_call` line, with the size the context builder estimated for its input…, One HTTP request that touched an interview: the start, or one answer. (+58 more)

### Community 58 - "interviews_job_url_service.py"
Cohesion: 0.11
Nodes (36): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError (+28 more)

### Community 59 - "test_feedback_turn.py"
Cohesion: 0.15
Nodes (31): assert_redacted(), Clock, generations(), generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, A chat model with the tracer riding on it as the factory attaches it, over a…, score() (+23 more)

### Community 60 - "test_feedback_contract.py"
Cohesion: 0.16
Nodes (36): assess_evidence(), compute_overall(), parse_score_reply(), The pre-check, before any LLM call: enough main questions have a real answer to…, The score call's closed JSON, checked against the interview it scored. Raises…, The mean of every criterion score of every main question, rounded half up to…, 6. Try it yourself, parametrize (+28 more)

### Community 61 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.10
Nodes (28): PromptEntry, PromptRegistry, PromptSource, check(), main(), promote(), push(), Any (+20 more)

### Community 64 - "test_format_parts_evals.py"
Cohesion: 0.18
Nodes (28): Branch, pick_branch(), The rule on the cautious number: each metric is the worst of the repeats,…, RepeatSummary, Deviations from Plan, lf(), perfect_model(), perfect_reply() (+20 more)

### Community 65 - "test_retrieval_service.py"
Cohesion: 0.11
Nodes (48): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, NamedTuple, competencies(), embedder_for(), RetrievalService.retrieve with the candidate profile's query (resume-aware-… (+40 more)

### Community 66 - "profile_reply.py"
Cohesion: 0.13
Nodes (24): clean_profile(), fit(), ModelProfile, ModelProject, ModelRole, BaseModel, The contract for the profile-extraction reply, and the check that enforces it.…, A schema-valid reply made safe to store: trimmed and cut to the caps, blanks… (+16 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.06
Nodes (97): Each active note's roles and levels, by note key: who can be given it (the eval…, case_set_problems(), ExtraSetup, _label_problems(), load_gaps(), load_postings(), Posting, _posting_case() (+89 more)

### Community 69 - "test_live_summary.py"
Cohesion: 0.10
Nodes (49): _counts(), _left_out_reason(), lines_since(), LiveSummary, LiveUsage, main(), _models(), _ms() (+41 more)

### Community 70 - "Implementation Plan: UUID primary keys"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: UUID primary keys, Overview, Project Rules Applied, Ready to Implement, Requirements (no spec; derived) -> Implementation (+2 more)

### Community 71 - "test_job_url_utils.py"
Cohesion: 0.12
Nodes (36): extract_job_text(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, At most `limit` characters, cut at the last whitespace so no word is split;…, truncate_on_word(), jsonld(), page() (+28 more)

### Community 72 - "interviews_evals.py"
Cohesion: 0.04
Nodes (115): anyio_from_thread, final_line(), pacer(), wait(), What every eval task moved onto Langfuse experiments shares (langfuse-…, The console's last line: which Langfuse runs to open, or why nothing was…, What produced a run, as the strings Langfuse stores: the run explains itself…, Unique per command, repeat and arm (Langfuse merges runs that share a name on… (+107 more)

### Community 73 - "tests/conftest.py"
Cohesion: 0.06
Nodes (44): _formatter(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler, health_check() (+36 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.12
Nodes (19): 5. What can go wrong, FakeRoomTokenIssuer, A room token issuer that signs nothing: records each (room, identity) and…, code(), fixture, parametrize, POST /interviews/{id}/live-token: a short-lived LiveKit token for one…, An owner with a started backend interview: (owner, session_id). (+11 more)

### Community 75 - ".routes"
Cohesion: 0.12
Nodes (17): Every (path, variant) pair, variant None for a single route., Commit suggestions, Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal (+9 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 78 - "test_feedback_evals.py"
Cohesion: 0.04
Nodes (114): Who wrote the feedback text: the write call, or the code's template when that…, TextSource, Band, _band_check(), check_feedback(), criterion_spread(), feedback_dataset_items(), feedback_hints_for() (+106 more)

### Community 79 - "load_registry"
Cohesion: 0.12
Nodes (31): load_registry(), Path, StrEnum, _read(), Status, _entry(), ok(), fixture (+23 more)

### Community 80 - "RetryPolicy"
Cohesion: 0.08
Nodes (27): BaseTransport, Logger, The transport retry rules for one vendor adapter, on tenacity. It holds…, RetryPolicy, AsyncBaseTransport, Affected Files & Patterns, Approaches Considered, Architecture & Design (+19 more)

### Community 81 - "FakeProvider"
Cohesion: 0.06
Nodes (118): load_cases(), pause_for(), Path, Seconds to wait between cases: what `--pause-seconds` asked for, else the…, 5. What can go wrong, Deviations from Plan, FakeProvider, as_chat() (+110 more)

### Community 82 - "InterviewerInputs"
Cohesion: 0.06
Nodes (62): _json(), _gap_meaning(), InterviewerInputs, Plain values for one interviewer or decide call., The six AF2 gaps are new to the writer: say what each means (built from the…, The status lines that carry a planned question's type and variant hint to the…, Empty when the question is untyped, so an untyped interview sends exactly what…, type_status_lines() (+54 more)

### Community 83 - "Feature: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: Interview Feedback and Scoring (Slice 6), Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 84 - "topic_order_verdicts"
Cohesion: 0.10
Nodes (29): U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), Why a section can't serve as a rubric. Judging an answer needs one Strong and…, _rubric_problems(), 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works (+21 more)

### Community 85 - "test_follow_ups.py"
Cohesion: 0.25
Nodes (17): answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries(), test_a_failed_follow_up_write_ends_the_turn_and_saves_nothing() (+9 more)

### Community 86 - "Role"
Cohesion: 0.12
Nodes (39): candidate_profile_block(), profile_query_text(), The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, BaseModel, Role, _appears() (+31 more)

### Community 87 - ".build"
Cohesion: 0.09
Nodes (46): ContextReport, estimate_tokens(), _log(), A note an interview was given: what the question writer sees (competency and…, ReferenceNote, Deviations from Plan, default_strategy(), everything() (+38 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.05
Nodes (87): 5. What can go wrong, 5. What can go wrong, 7. What surprised me, Let every ready task run (a few loop turns), so a test sees the effect of the…, settle(), parametrize, `InterviewCall`: the live agent's rules, with fake ports and a hand-advanced…, The candidate's text reaches the call `after` seconds after the last question… (+79 more)

### Community 89 - "Implementation Steps"
Cohesion: 0.11
Nodes (33): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_agent_dispatcher(), get_room_token_issuer(), Built once at startup (app lifespan); None when LiveKit is not configured or…, Built once at startup (app lifespan); None when LiveKit is not configured or…, AgentDispatcher, AgentDispatchError (+25 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.14
Nodes (31): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+23 more)

### Community 91 - "Implementation Steps"
Cohesion: 0.13
Nodes (30): FormatPartsOutcome, NamedTuple, What one marking call gave: the checked result (None when no attempt gave a…, FormatPartsResult, ModelFormatParts, The format-parts call's reply (format_parts_v1): every part of the question's…, CaseScore, Required parts count toward agreement; optional ones are only reported. Tokens… (+22 more)

### Community 92 - "SettingsGroup"
Cohesion: 0.06
Nodes (30): EmbeddingsSettings, GoogleSettings, LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones… (+22 more)

### Community 93 - "test_settings_base.py"
Cohesion: 0.08
Nodes (47): check_env_file(), env_names(), load_subgroups(), Any, BaseModel, Path, Self, Build the group from the environment and `env_file`; `None` reads the… (+39 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "Implementation Plan: U8b2a — The agent runs a saved interview"
Cohesion: 0.08
Nodes (23): ChatContext, Approaches Considered, Architecture & Design, Implementation Plan: U8b2a — The agent runs a saved interview, Overview, Plan Review, Project Rules Applied, Ready to Implement (+15 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.15
Nodes (31): _embed(), ingest_corpus(), IngestCounts, IngestError, Exception, NamedTuple, Ingestion stopped; the message names the chunk (or the setting) and the reason,…, embedding_text() (+23 more)

### Community 98 - "interviews_format_parts_evals.py"
Cohesion: 0.17
Nodes (24): CaseRun, _dataset_item(), format_parts_run_scores(), format_parts_scores_for(), _passed(), verdict(), _print_case(), _print_summary() (+16 more)

### Community 99 - "test_af3_evals.py"
Cohesion: 0.13
Nodes (19): FormatPartsCase, load_cases(), load_thread_cases(), BaseModel, model_validator, True or False as labelled; None for an optional part left unlabelled., AF3's set: thread cases (a follow-up answer) and more hypothetical ones. Its…, `--cases`: AF0's set alone (its numbers can be re-run), AF3's alone, or both… (+11 more)

### Community 100 - "check_prompts"
Cohesion: 0.12
Nodes (27): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 5. What can go wrong (+19 more)

### Community 101 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 102 - "test_profile_read_resume.py"
Cohesion: 0.14
Nodes (38): make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), read_resume(), ResumeUnreadableRefusal, ResumeUnsupportedRefusal, Run, one_column() (+30 more)

### Community 103 - "test_feedback_mark.py"
Cohesion: 0.14
Nodes (27): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Format breakdown in feedback (AF3) (+19 more)

### Community 104 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 105 - "test_create_interview.py"
Cohesion: 0.07
Nodes (42): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+34 more)

### Community 106 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.09
Nodes (30): _json_event(), LogEvent, parse_log(), Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).…, Reads both log formats, so a log that rotated mid-change (`app.log.1` text,…, _split_fields(), _text() (+22 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "test_feedback_context.py"
Cohesion: 0.28
Nodes (21): 5. What can go wrong, Step 4 of the feedback plan: what the score and write calls send, through the…, score_inputs(), scored(), test_a_question_that_is_only_a_tag_still_sits_inside_the_fence(), test_an_answer_over_the_cap_is_shortened_and_counted_but_quotes_still_verify(), test_an_interview_over_the_limit_raises_instead_of_dropping_an_answer(), test_closing_tags_inside_untrusted_text_are_neutralised() (+13 more)

### Community 111 - "InterviewQuestion"
Cohesion: 0.08
Nodes (42): InterviewMessage, InterviewQuestion, InterviewSession, A question as it was shown: written by the LLM, or (older sessions) stored up…, A candidate answer or the interviewer's reaction to one question. The questions…, 5. What can go wrong, test_threads_group_follow_ups_under_their_main_question_in_order(), A completed generated interview with one answered main question per given type… (+34 more)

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
Cohesion: 0.11
Nodes (20): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+12 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "U3: Migrate to LangChain + provider fallback chain"
Cohesion: 0.12
Nodes (15): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, Slices in detail, U0: Baselines (+7 more)

### Community 120 - "test_rag_evals.py"
Cohesion: 0.08
Nodes (43): build_sheet(), distractor_outranks(), filter_baseline(), _print_retrieval_row(), Collection, Exception, _ranking(), _rating() (+35 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.13
Nodes (29): corpus(), embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small… (+21 more)

### Community 124 - "test_turn_unavailable.py"
Cohesion: 0.23
Nodes (12): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+4 more)

### Community 125 - "interviews_report_render.py"
Cohesion: 0.15
Nodes (26): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+18 more)

### Community 126 - "FormatPart"
Cohesion: 0.09
Nodes (63): AF3: the words the feedback shows for a format breakdown. Fixed text: the model…, FormatPart, LensTip, PartState, StrEnum, VariantHint, _states(), best_attempt() (+55 more)

### Community 127 - "Implementation Steps"
Cohesion: 0.09
Nodes (21): Blockers & Resolutions, Deviations Found During Implementation, Implementation Plan: SSE Streaming of the Interview Turn (Slice 4), Implementation Steps, Overview, Phase A: plumbing and progress events, Phase B: streaming the question text, Project Rules Applied (+13 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "Implementation: C2 — Custom Interviewer page"
Cohesion: 0.10
Nodes (19): Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: C2 — Custom Interviewer page (+11 more)

### Community 131 - "Feature: Follow-up Questions (decide / write split)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Follow-up Questions (decide / write split), Functional, Goal, Non-Functional (+6 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.10
Nodes (36): _clean(), _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship() (+28 more)

### Community 134 - "test_decide.py"
Cohesion: 0.32
Nodes (16): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), test_a_reply_that_breaks_the_schema_is_retried() (+8 more)

### Community 135 - "Blind ranking"
Cohesion: 0.05
Nodes (37): Blind ranking, Setup complete-behavioral-junior, Setup long-job-description-frontend-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid (+29 more)

### Community 136 - "interviews_constants.py"
Cohesion: 0.03
Nodes (159): ConflictError, DrillAnswerNeededError, DrillAttemptsUsedError, DrillSessionError, InterviewerUnavailableError, NotADrillError, ProfileRequiredError, QuestionNotCurrentError (+151 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "Implementation: C1 — Custom interviews in the backend"
Cohesion: 0.12
Nodes (16): Completed Steps, Current Step, Debug Log, Final gate results, Implementation: C1 — Custom interviews in the backend, Known Issues, Links, Open Questions (+8 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "parse_note"
Cohesion: 0.04
Nodes (67): _check_hidden(), CorpusError, load_corpus(), parse_note(), pick_filter_notes(), Exception, Path, T (+59 more)

### Community 142 - "test_reply_contract.py"
Cohesion: 0.31
Nodes (17): parse(), parametrize, reply(), test_a_bad_note_is_dropped_but_the_question_is_kept(), test_a_field_other_than_question_category_and_note_is_still_rejected(), test_a_question_already_asked_is_rejected_ignoring_case_and_spacing(), test_a_single_code_fence_is_accepted(), test_a_valid_note_is_kept_trimmed() (+9 more)

### Community 143 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 144 - "Implementation Steps"
Cohesion: 0.15
Nodes (20): _google_chat_model(), BaseChatModel, 4. How it works, Implementation Steps, Changes Made, check_core(), check_layers(), _imports() (+12 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "interviews_model.py"
Cohesion: 0.03
Nodes (55): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so… (+47 more)

### Community 148 - "test_prompt_sync.py"
Cohesion: 0.17
Nodes (18): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing() (+10 more)

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "test_drill_guards.py"
Cohesion: 0.18
Nodes (18): code(), complete_drill(), count(), history(), parametrize, AF4a step 7: a drill is refused by the realistic answer, feedback and live-…, Answer once per question and move on until the drill is completed., test_a_completed_drills_count_is_the_questions_attempted_not_the_question_count() (+10 more)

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

### Community 156 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem (+4 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.11
Nodes (17): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues (+9 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - "profile_evals.py"
Cohesion: 0.04
Nodes (69): ProfileExtractionFailedError, ProfileNotFoundError, Over the byte, page or unzipped-size limit of a résumé upload., Encrypted, corrupt, scanned, too little text, or no usable profile in it., The model gave no valid profile after the retry, timed out, or the provider…, ResumeTooLargeError, ResumeUnreadableError, _out() (+61 more)

### Community 160 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.14
Nodes (16): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+8 more)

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
Cohesion: 0.09
Nodes (20): Clock, Protocol, Room, Speaker, Approaches Considered, Affected Files & Patterns, Approaches Considered, Architecture & Design (+12 more)

### Community 165 - "5. What can go wrong"
Cohesion: 0.10
Nodes (26): Text-to-speech (the interviewer's voice)., TtsSettings, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+18 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "exception_handlers.py"
Cohesion: 0.13
Nodes (27): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+19 more)

### Community 168 - "interviews_feedback_service.py"
Cohesion: 0.09
Nodes (35): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, AF3: one part of the question type's format as marked. The wording is built…, The same result with each listed question's breakdown set (by main number);…, StoredPart (+27 more)

### Community 169 - "test_custom_interview.py"
Cohesion: 0.08
Nodes (33): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+25 more)

### Community 170 - "test_type_evals.py"
Cohesion: 0.10
Nodes (39): build_sheet(), _labels(), NamedTuple, Namespace, Path, AF1's type adherence eval: a blind sheet of the model's typed questions, and a…, Adherence of the maintainer's labels to the planned types. A blank label is…, `--task type_labels`: score a labelled sheet against its key. Exit 0 when it… (+31 more)

### Community 171 - "LlmSettings"
Cohesion: 0.12
Nodes (14): LlmSettings, field_validator, model_validator, Path, Self, Build every group from the environment and `env_file` (`None`: the environment…, 4. How it works, Final results (2026-11-29) (+6 more)

### Community 172 - "test_feedback_format_breakdown.py"
Cohesion: 0.26
Nodes (22): interview(), old_result(), owner(), parts_reply(), fixture, AF3 step 6 end to end: after the score is stored, each typed thread with an…, A completed mixed interview of COUNT questions whose types follow the app's own…, run() (+14 more)

### Community 173 - ".acall"
Cohesion: 0.09
Nodes (19): _Call, _OutOfTime, T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync…, The same rules for an async attempt; waits are awaited, so the event loop stays…, Log why a stamped error ends the call. Public for the stream, whose failure…, The state of one call (its start, budget, attempt count and event label). Built…, Stop when the coming wait would end at or past the call's budget. tenacity runs… (+11 more)

### Community 174 - "realtime_livekit.py"
Cohesion: 0.13
Nodes (18): build_agent_dispatcher(), build_room_token_issuer(), Room tokens for live voice; None unless the LiveKit URL, key and secret are all…, Sends the interviewer agent into a room on every join; None unless the LiveKit…, LiveKitAgentDispatcher, LiveKitTokenIssuer, LiveKit room tokens, signed locally (no network call). The grant is the least a…, Asks LiveKit to send the named agent into a room (explicit dispatch). A token's… (+10 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "total"
Cohesion: 0.14
Nodes (17): total(), Spec Requirements -> Implementation, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional (+9 more)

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
Nodes (51): Any, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,…, Run `task` once per item as one Langfuse experiment run (a dataset run the UI…, The code's verdict on one reply, as a Langfuse `guardrail` right after the…, Run an SDK call; on any failure log what failed (not why: the message could… (+43 more)

### Community 181 - "Feature: AF0 — Spike: marking format parts"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: AF0 — Spike: marking format parts, Functional, Goal, Non-Functional (+7 more)

### Community 182 - "Feature: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: SSE Streaming of the Interview Turn (Slice 4), Goal, Non-Functional, Out of Scope (+3 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "Implementation: U8c1 — Turn-taking and timing"
Cohesion: 0.06
Nodes (24): on_user_state(), JobContext, Interrupt what is playing now and anything queued behind it (LiveKit's…, Counts LiveKit's end-of-turn model failures for one call. LiveKit exposes them…, TurnDetectorFailures, 7. Live run (maintainer), Baseline Failures, Changes Made (+16 more)

### Community 185 - "test_profile_evals.py"
Cohesion: 0.17
Nodes (12): build_file(), load_cases(), Path, The case as the file a candidate would upload. Hidden lines are white (PDF) or…, LabelledModel, Any, The profile eval runner offline: every synthetic case builds into a readable…, Answers each case with its own label, so the scores test the pipeline and the… (+4 more)

### Community 186 - "test_chat_stream.py"
Cohesion: 0.11
Nodes (35): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, BaseCallbackHandler, 5. What can go wrong, 6. Try it yourself, When a client leaves mid-stream (stage 3), Tests Pending, anyio_backend() (+27 more)

### Community 187 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.17
Nodes (17): Baseline Failures, Known Issues, Test Results, Baseline Failures, Baseline Failures, budget(), llm_lines(), fixture (+9 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "EmbeddingKind"
Cohesion: 0.11
Nodes (34): EmbeddingKind, StrEnum, langchain_core_embeddings, Clock, make_embedder(), _make(), handler(), ok() (+26 more)

### Community 190 - "Implementation: T1 — Time-based interviews"
Cohesion: 0.11
Nodes (17): Baseline Failures, Changes Made, Check results, Current Step, Debug Log, Implementation: T1 — Time-based interviews, Known Issues, Links (+9 more)

### Community 191 - "test_write.py"
Cohesion: 0.34
Nodes (15): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried(), test_a_repeated_question_is_an_invalid_reply() (+7 more)

### Community 193 - "Implementation Plan: Live call in the interview room's UI"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Live call in the interview room's UI, Implementation Steps, Overview, Plan Review, Project Rules Applied (+5 more)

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
Cohesion: 0.13
Nodes (14): Blockers, Constraints, Decided in grilling (2026-12-08, the maintainer), Edge Cases, Feature: U8b2b — Repeat, finish on feedback, measure, Functional, Goal, Non-Functional (+6 more)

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

### Community 234 - "StreamedTurn"
Cohesion: 0.12
Nodes (13): Affected Files & Patterns, parse_sse(), NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, Split a text/event-stream body into (event, data) pairs; returns them and the…, POST an answer to the streaming endpoint and read the whole stream (or the JSON…, stream_answer() (+5 more)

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
Nodes (62): InterviewCall, Played, NamedTuple, VoiceEvent, The opening line, then the question as saved. Both can be spoken over; only…, A final transcript of the candidate's speech (`speech_ended_at`: when it ended,…, While the candidate is speaking the timer waits, so a long answer is never cut…, Numbers for the call's usage line, never what was said: wait phrases heard,… (+54 more)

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

### Community 251 - "interviews_feedback_turn.py"
Cohesion: 0.05
Nodes (46): ScoreResult, _answers(), _Attempts, FeedbackGenerator, hint_for(), BaseModel, NamedTuple, T (+38 more)

### Community 252 - "Feature: U8f — Live call screen"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8f — Live call screen, Functional, Goal, Non-Functional (+6 more)

### Community 253 - "errors.py"
Cohesion: 0.04
Nodes (88): get_synthesizer(), get_transcriber(), Request, Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when no Deepgram key is configured…, Attempted, What one call returned, plus how many attempts and how long it took (for the…, _DeepgramAdapter (+80 more)

### Community 255 - "test_layers.py"
Cohesion: 0.10
Nodes (38): ast, 5. What can go wrong, 6. Try it yourself, 5. What can go wrong, check_ai(), check_sdks(), _is_agent_folder(), _is_allowed_in_agent() (+30 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "LiveAgentSettings"
Cohesion: 0.12
Nodes (29): known_env_names(), Every variable some settings group reads: core, AI and the interviews feedback…, FeedbackSettings, LiveAgentSettings, model_validator, Self, End-of-interview feedback: a score call, then a write call, under one budget…, The live interviewer agent (U8b2a). The owner wait is an estimate, not a… (+21 more)

### Community 258 - "Implementation: AF1 — Question types and the planned mix"
Cohesion: 0.12
Nodes (15): 1. The plan helper, Baseline Failures, Changes Made, Current Step, Debug Log, Implementation: AF1 — Question types and the planned mix, Known Issues, Links (+7 more)

### Community 259 - "test_stream_turn.py"
Cohesion: 0.15
Nodes (34): What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, Deviations from Plan, FakeStream, NamedTuple, A scripted streamed reply: these chunks (each after `delay` seconds), then…, collect(), collect_failed() (+26 more)

### Community 260 - ".validate"
Cohesion: 0.06
Nodes (28): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, Skills Consulted, 1. Why it exists, 2. What it is, 3. When to use it (+20 more)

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
Cohesion: 0.11
Nodes (17): CaseKind, StrEnum, Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?) (+9 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "complete_structured"
Cohesion: 0.10
Nodes (27): complete_chat(), complete_structured(), Any, ChatModel, Runnable, T, TraceLabels, `prompt | model.with_structured_output(schema)` (Gemini's native JSON schema).… (+19 more)

### Community 270 - "Feature: T1 — Time-based interviews"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: T1 — Time-based interviews, Goal, Non-Functional, Out of Scope (+4 more)

### Community 271 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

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

### Community 293 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): 13. Phase 2 real runs (yours), Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "Implementation Plan: U3b1 Interview calls on LangChain"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: U3b1 Interview calls on LangChain, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 296 - "Implementation: U3a LangChain foundation + first chains"
Cohesion: 0.12
Nodes (16): 9 -> 10. Stop: user-run comparison evals, Baseline Failures, Check results, Completed Steps, Current Step, Debug Log, Implementation: U3a LangChain foundation + first chains, Known Issues (+8 more)

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.06
Nodes (26): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+18 more)

### Community 298 - "parse_profile_reply"
Cohesion: 0.29
Nodes (16): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, parametrize, parse_profile_reply: the model's JSON -> a capped, cleaned CandidateProfile, or…, reply(), test_a_fenced_reply_is_read(), test_a_reply_outside_the_schema_is_invalid(), test_a_reply_that_is_not_one_json_object_is_invalid() (+8 more)

### Community 299 - "test_chat_contract.py"
Cohesion: 0.12
Nodes (29): Build, StreamOutcome, _collect(), _fake(), _fake_stream(), _gemini(), _gemini_stream(), Profile (+21 more)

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

### Community 304 - "2. What it is"
Cohesion: 0.07
Nodes (37): _RawScoreReply, ModelDecision, ModelEvidence, ModelPartMark, ModelQuestionScore, ModelScore, BaseModel, What the model is asked to fill on the LangChain layer's structured calls… (+29 more)

### Community 305 - "Completed Steps"
Cohesion: 0.05
Nodes (58): One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, A named step inside the current trace (a Langfuse `chain`): the generations and…, Step, Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip, EligibleChunk (+50 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "fakes_clients.py"
Cohesion: 0.04
Nodes (79): BaseModel, The speech-to-text contract features code against, separate from the text-only…, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, DeepgramTranscriber, attempt(), _parse() (+71 more)

### Community 309 - "test_question_types.py"
Cohesion: 0.07
Nodes (46): AF1 (question types and the planned mix) vs. the baselines, Failures, Left to do, Left to do, Round 1 (prompts v14-v16), Round 2 (prompts v17-v19, sharper type definitions), Scores, Scores (+38 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "test_type_prompts.py"
Cohesion: 0.39
Nodes (8): parametrize, The six AF1 interviewer prompts: one shared type-rules section each, and the…, section(), test_a_new_version_is_its_base_plus_the_type_section_and_nothing_else(), test_all_six_carry_the_same_section_and_name_the_five_types_and_the_app_decides(), test_each_live_interviewer_route_sends_its_af1_version(), test_round_two_changes_only_the_type_section(), test_the_section_draws_the_lines_the_round_one_eval_found_crossed()

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "pytest"
Cohesion: 0.18
Nodes (20): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, pytest, owner(), fixture, AF2 end to end: feedback for a typed interview uses feedback_score_v4 and…, score_json(), test_a_score_reply_with_another_types_criteria_is_retried_then_the_feedback_fails() (+12 more)

### Community 316 - "summarize_job_description"
Cohesion: 0.21
Nodes (16): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), llm_lines(), no_retry_waits(), fixture, parametrize, The job-description summary on the LangChain layer… (+8 more)

### Community 317 - "ReplyAttempts"
Cohesion: 0.20
Nodes (13): Iterate to get `(attempt, seconds_left)` for each reply attempt that may start.…, ReplyAttempts, Affected Files & Patterns, clock_of(), parametrize, The attempt header the four reply loops share (decide, write, write stream,…, `time_left` returning each value in turn., test_a_cancellation_in_the_loop_body_is_not_swallowed() (+5 more)

### Community 318 - "test_retry_budget.py"
Cohesion: 0.22
Nodes (9): anyio_backend(), Clock, fixture, The worst-case number of HTTP calls one logical call can make, across both…, Fake time: only the retry waits move it, so the HTTP calls themselves are…, run_decide(), test_a_transport_error_stops_the_reply_loop(), test_both_layers_fully_used_never_exceed_the_worst_case() (+1 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "test_generation_eval.py"
Cohesion: 0.08
Nodes (43): Read your filled-in sheet, print how often each arm ranked first, then post…, run_ranking(), Acceptance Criteria, Constraints, Edge Cases, Feature: C1 — Custom interviews in the backend, Goal, Non-Functional (+35 more)

### Community 322 - "json"
Cohesion: 0.15
Nodes (25): fill_summaries(), main(), ChatModel, Path, Saves the summary of each messy posting in `retrieval_eval_postings.json`…, The postings with a summary added where there was none, and one message per…, save_postings(), google_api_core (+17 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "log_llm_call"
Cohesion: 0.09
Nodes (22): log_llm_call(), 1. Why it exists, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+14 more)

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

### Community 329 - "_Live"
Cohesion: 0.13
Nodes (9): Affected Files & Patterns, FakeAgentDispatcher, An agent dispatcher that calls no vendor: records each room, or raises…, _Live, The live-voice seam of a test: a fake room token issuer, a fake agent…, The vendor library fails to build the token., LiveKit refuses to send the agent., No LiveKit configured for dispatching. (+1 more)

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
Nodes (11): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 336 - "Learn: rubric v2 and follow-up gaps per question type (AF2)"
Cohesion: 0.11
Nodes (17): AF2 (rubric v2 and follow-up gaps per type) vs. the baselines, Case sets, Failures, How the runs were made, Per-call token change, Scores, What this shows, 1. Why it exists (+9 more)

### Community 337 - "test_answer_stream.py"
Cohesion: 0.06
Nodes (30): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Streaming and latency (Slice 4, SSE) (+22 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "run_summary"
Cohesion: 0.20
Nodes (15): _dataset_items(), _print_case(), _print_summary(), Any, Namespace, Score, One boolean per check, then `case_passed` and `errored` (an errored case has no…, The run-level numbers, from the same values the console prints. Averages are… (+7 more)

### Community 341 - "test_rubric_v2.py"
Cohesion: 0.09
Nodes (35): LevelGroup, Reactions are warmer for people early in their career and briefer for…, model_validator, Self, The v2 feedback rubric file (AF2): the criteria of each question type, with…, TypedRubric, load_typed_rubric(), pick_reaction() (+27 more)

### Community 344 - "app_logs"
Cohesion: 0.04
Nodes (53): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+45 more)

### Community 347 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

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

### Community 365 - "Learn: Knowledge-base RAG for the question writer (Slice 8a)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Knowledge-base RAG for the question writer (Slice 8a) (+5 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "GoogleEmbedder"
Cohesion: 0.03
Nodes (79): Embedder, EmbeddingResult, BaseModel, Protocol, GoogleEmbedder, Any, Response, The top-k eligible notes for one query vector that clear the threshold, most… (+71 more)

### Community 368 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 369 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 370 - "ErrorResponse"
Cohesion: 0.07
Nodes (32): ErrorBody, ErrorResponse, BaseModel, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview (+24 more)

### Community 371 - "Interview Modes Roadmap (Cuewise)"
Cohesion: 0.22
Nodes (8): After the MVP, Build order, Interview Modes Roadmap (Cuewise), P1: Time cap, P2: Follow-ups in custom interviews, Phases, Progress, The rules for this path

### Community 372 - "Implementation Plan: U8b1 — Live token route"
Cohesion: 0.09
Nodes (20): LiveController, Response, UUID, The live voice adapter, HTTP side: request -> LiveService, domain result ->…, `private, no-store`: the body is a credential, so no cache may keep it., LiveTokenOut, POST /interviews/{id}/live-token: what the call screen needs to join the…, 2. What it is (+12 more)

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

### Community 379 - "build_embedder"
Cohesion: 0.17
Nodes (13): build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+5 more)

### Community 380 - "Learn: Turn-taking and timing in a live voice interview (U8c1)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Turn-taking and timing in a live voice interview (U8c1)

### Community 381 - "prompt_template"
Cohesion: 0.21
Nodes (16): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, ChatPromptTemplate, 7. What surprised me, Eval log, parametrize, The shared prompt loader (prompt-registry AC9, EC13) and the text -> LangChain…, _system() (+8 more)

### Community 382 - "Implementation Steps"
Cohesion: 0.14
Nodes (12): Implementation Steps, Testing Strategy, Approaches Considered, FakeChatReply, FakeStreamReply, AIMessage, Any, BaseMessage (+4 more)

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "test_typed_decide.py"
Cohesion: 0.47
Nodes (8): illegal_gap(), plan_of(), AF2 step 7b: the answer turn hands the decide call the CURRENT thread's planned…, rows(), start_mixed(), test_a_gap_the_threads_type_may_not_name_is_a_failed_decision(), test_a_typed_turn_decides_with_v2_and_the_threads_type(), test_an_untyped_interview_decides_with_v1_and_cannot_use_a_new_gap()

### Community 385 - "Learn: the live call screen (U8f)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 386 - "Feature: C3 — Feedback on custom interviews"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: C3 — Feedback on custom interviews, Functional, Goal, Non-Functional (+6 more)

### Community 387 - "profile_resume_files.py"
Cohesion: 0.14
Nodes (21): _content(), _escape(), _fill(), Image, make_pdf(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, A PDF with one page per list. `encrypt` adds a standard security handler whose… (+13 more)

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 390 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.13
Nodes (14): 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U2 — One tenacity retry policy for the AI call layer, Known Issues (+6 more)

### Community 391 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+6 more)

### Community 392 - "test_drill_create.py"
Cohesion: 0.22
Nodes (12): parametrize, _questions(), AF4a step 4: POST /interviews/drills creates a drill session with its first…, _sessions(), test_a_bad_create_request_is_422_and_creates_nothing(), test_a_drill_is_created_with_its_session_and_first_typed_question(), test_an_unusable_writer_reply_fails_the_start_and_saves_nothing(), test_each_type_derives_its_interview_type_and_category() (+4 more)

### Community 393 - "Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)"
Cohesion: 0.33
Nodes (5): 1. Why it exists, 2. What it is, 3. When to use it, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)

### Community 394 - "QuestionCategory"
Cohesion: 0.03
Nodes (154): decide(), ChatModel, UUID, The decide step of an answer turn: the model suggests following up or moving…, At most two attempts within the decide cap; any failure means "next_question"…, ChatModel, UUID, The blocking write step: the interviewer writes the next question (or a follow-… (+146 more)

### Community 395 - "Feature: AF4a — Drill in the backend"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: AF4a — Drill in the backend, Functional, Goal, Non-Functional (+5 more)

### Community 396 - "Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 397 - "QuestionTurn"
Cohesion: 0.04
Nodes (63): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, MessageKind, MessageRole, Transcript item kinds: a question comes from interview_questions, the other two…, One line of the chat as the user saw it. Usage metadata (model, tokens) is… (+55 more)

### Community 398 - "feedback_score_v4.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 399 - "test_format_parts_answers.py"
Cohesion: 0.60
Nodes (5): AF3 step 2: the marking call reads every answer of a thread and obeys a time…, reply(), run(), test_every_answer_of_the_thread_is_inside_the_answer_block_of_the_prompt(), test_the_budget_bounds_the_call_below_the_default_cap()

### Community 400 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.08
Nodes (26): ProviderConfig, BaseModel, Speech-to-text (voice answers). The names do not share a prefix, so each field…, The speech vendor (Deepgram): one key and base URL serve both directions. No…, One listed provider, resolved from its vendor settings., SpeechSettings, SttSettings, 9. Go deeper / Still open (+18 more)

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

### Community 406 - "LLMError"
Cohesion: 0.02
Nodes (157): EmbeddingSizeError, The embedding contract features code against, separate from the chat model. An…, A vector of another length than configured. Vectors of different sizes can't be…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, as_chain(), log_switch(), BaseChatModel, Logger (+149 more)

### Community 407 - "fixture"
Cohesion: 0.05
Nodes (49): Affected Files & Patterns, Affected Files & Patterns, auth_header(), _header(), make_user(), Insert a user straight into the test DB; password defaults to 'password123'., Bearer header for a user; pass role to mint a token whose role claim differs…, answer() (+41 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): Assumptions to verify (external system behaviour), Blockers, Constraints, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 410 - "follow_up_decision_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 411 - "test_shipped_corpus.py"
Cohesion: 0.38
Nodes (6): is_rubric_warning(), parametrize, The shipped reference-note corpus (data/knowledge/): valid, broad enough, and…, test_every_role_and_level_has_enough_notes_for_filter_mode(), test_every_shipped_note_is_valid_and_raises_no_warning(), test_shipped_notes_do_not_add_rubric_problems()

### Community 412 - "test_transcript.py"
Cohesion: 0.27
Nodes (11): fixture, shape(), started(), test_a_legacy_answer_without_a_reaction_has_no_item(), test_abandoned_session_stops_where_it_was_left(), test_answered_turns_come_back_in_conversation_order(), test_completed_session_shows_every_question(), test_fresh_session_shows_only_the_first_question() (+3 more)

### Community 413 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 414 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 415 - "test_agent_livekit.py"
Cohesion: 0.04
Nodes (76): AgentSession, UUID, A user by id, for callers that already hold a verified id (the live agent: the…, attach_events(), on_close(), on_error(), on_participant_left(), spawn() (+68 more)

### Community 416 - "Learn: counting barge-in (a candidate cutting a question short)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: counting barge-in (a candidate cutting a question short)

### Community 417 - "llm"
Cohesion: 0.08
Nodes (28): Functional, Non-Functional, Requirements, Functional, Non-Functional, Requirements, Affected Files & Patterns, Architecture & Design (+20 more)

### Community 418 - "Feature: Start an Interview (backend)"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: Start an Interview (backend), Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 419 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Layer test and the note parser (step 7), Learn: a provider fallback chain (U3c, built; real-model runs pending)

### Community 420 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 421 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 422 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 423 - ".stream"
Cohesion: 0.36
Nodes (3): ReasoningEffort, Reply, A text reply is streamed word by word; a FakeStream as scripted. An LLMError…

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
Cohesion: 0.17
Nodes (17): html_target(), main(), Path, UUID, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order., read_log_lines(), add_session() (+9 more)

### Community 432 - "JobRole"
Cohesion: 0.05
Nodes (110): prompt_registry(), The app's registry, loaded once per process., InterviewType, JobRole, Level, The feedback rubric file: ground truth for every score, versioned like a prompt., Rubric, EvalSetup (+102 more)

### Community 433 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 434 - "Implementation: C3 — Feedback on custom interviews"
Cohesion: 0.12
Nodes (15): 9. The baseline comparison (after the maintainer's runs), Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: C3 — Feedback on custom interviews, Links (+7 more)

### Community 436 - "PageParams"
Cohesion: 0.11
Nodes (22): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, UsersController (+14 more)

### Community 437 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 438 - "build_usage_report"
Cohesion: 0.24
Nodes (14): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, main(), q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums() (+6 more)

### Community 439 - "Slices in detail"
Cohesion: 0.17
Nodes (12): Slice 10: Provider fallback chain, Slice 1: Answer → reply (no streaming), Slice 2: Prompts as data + injection safety, Slice 3: Structured follow-up decisions, Slice 4: SSE streaming, Slice 5: Evals (the habit, made repeatable), Slice 6: Feedback and scoring, Slice 7: Eval maturity (trust the judge, catch regressions) (+4 more)

### Community 440 - "test_context_controller.py"
Cohesion: 0.36
Nodes (10): candidate_messages(), noted(), run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer(), test_notes_never_appear_in_responses_or_logs() (+2 more)

### Community 441 - "Implementation Plan: AF0 — Spike: marking format parts"
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Implementation Plan: AF0 — Spike: marking format parts, Overview, Plan Review, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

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
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8c2 — Barge-in, Known Issues (+8 more)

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

### Community 452 - "Implementation: AF3a — Format hint while answering"
Cohesion: 0.11
Nodes (17): Baseline Failures, Changes Made, Completed Steps, Debug Log, Deviations from Plan, Implementation: AF3a — Format hint while answering, Known Issues, Links (+9 more)

### Community 453 - "CandidateProfile"
Cohesion: 0.19
Nodes (19): CandidateProfile, UUID, The user's stored profile for an interview prompt, read live (never copied onto…, ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple (+11 more)

### Community 454 - "test_answer_llm.py"
Cohesion: 0.05
Nodes (43): 2. What it is, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Learning Log (`learnings.md`), Overview, Project Rules Applied (+35 more)

### Community 455 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+6 more)

### Community 456 - "Feature: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Feature: Layered Modules (route -> controller -> service -> repository), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 457 - "test_knowledge_ingest_cli.py"
Cohesion: 0.10
Nodes (27): main(), _parser(), ArgumentParser, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions (+19 more)

### Community 458 - "Implementation Plan: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Learning Log (`learnings.md`), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 459 - "Learn: the Custom Interviewer page (C2)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 460 - "test_job_description_summary.py"
Cohesion: 0.33
Nodes (6): parametrize, stored_session(), test_a_long_job_description_is_summarised_once_and_used_in_every_call(), test_a_short_or_missing_job_description_makes_no_extra_call(), test_an_unusable_summary_keeps_the_original_and_the_interview_starts(), test_summary_usage_is_logged_with_its_own_prompt_version()

### Community 461 - "Implementation Plan: Start an Interview (backend)"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Implementation Plan: Start an Interview (backend), Module Structure & Layer Rules, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 462 - "Feature: U3a LangChain foundation + first chains"
Cohesion: 0.18
Nodes (10): Blockers, Constraints, Feature: U3a LangChain foundation + first chains, Goal, Non-Functional, Out of Scope, Problem, Requirements (+2 more)

### Community 463 - "load_format_parts_cases"
Cohesion: 0.33
Nodes (10): load_format_parts_cases(), Path, raw_cases(), test_a_kind_that_contradicts_its_labels_fails_naming_the_case(), test_a_label_for_a_part_the_type_does_not_have_fails_naming_the_case(), test_a_missing_required_label_fails_naming_the_case(), test_a_set_with_five_cases_of_one_type_fails(), test_every_case_labels_exactly_the_parts_of_its_type_in_a_way_its_kind_allows() (+2 more)

### Community 464 - "U0 baselines"
Cohesion: 0.14
Nodes (13): AF1 baselines (question types, v17-v19), AF2 baselines (rubric v2, follow-up gaps per type), AF3 baselines (format breakdown, format_parts_v1 on a larger set), Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1) (+5 more)

### Community 465 - "Implementation: U5d — Focus the questions"
Cohesion: 0.10
Nodes (19): 4 (done) → waiting for the maintainer, Baseline Failures, Check results, Current Step, Debug Log, Implementation: U5d — Focus the questions, Known Issues, Links (+11 more)

### Community 466 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 467 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.20
Nodes (9): Architecture & Design, Goals (standing in for the spec), Implementation Plan: Split interviews_dependencies.py by responsibility, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 468 - "C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline"
Cohesion: 0.29
Nodes (6): C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline, Decision, Failures, Scores, The new cases, What this shows

### Community 469 - "RecordingClient"
Cohesion: 0.14
Nodes (9): fresh_limiter(), happy(), owner(), fixture, Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, Fake wall clock for the claim token and the stale takeover., recording(), RecordingClient (+1 more)

### Community 470 - "Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (+1 more)

### Community 471 - "feedback_score_v3.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 472 - "feedback_write_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 473 - "Learnings: U5n — Make the notes help"
Cohesion: 0.15
Nodes (12): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04) (+4 more)

### Community 474 - "Settings"
Cohesion: 0.09
Nodes (26): App, database and auth settings. Every other group lives with its owner: the AI…, Settings, Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: Settings refactor (grouped, owned by their users), Implementation Steps, Overview (+18 more)

### Community 475 - "Implementation Plan: AF2 — Rubric v2 and follow-up gaps per type"
Cohesion: 0.18
Nodes (10): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AF2 — Rubric v2 and follow-up gaps per type, Overview, Plan Review, Project Rules Applied, Ready to Implement (+2 more)

### Community 476 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Ready to Implement, Skills Consulted (+2 more)

### Community 477 - "Learn: LangChain as the call layer, one task at a time (U3a)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Decision: who owns retries (spec FR3) (+2 more)

### Community 478 - "._provider_call"
Cohesion: 0.31
Nodes (6): _message(), AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 479 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+5 more)

### Community 480 - "Feature: AF2 — Rubric v2 and follow-up gaps per type"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Feature: AF2 — Rubric v2 and follow-up gaps per type, Functional, Goal, Non-Functional (+5 more)

### Community 481 - "test_feedback_typed_context.py"
Cohesion: 0.53
Nodes (9): build(), AF2: a typed interview's score call sends feedback_score_v4 with the rubric of…, system_and_user(), test_a_mixed_interview_lists_all_five_types(), test_a_typed_behavioral_interview_sends_v4_with_only_the_behavioral_types(), test_a_typed_technical_interview_lists_only_concept_and_design(), test_an_untyped_interview_still_sends_v3_and_names_the_category(), test_the_candidates_words_never_change_the_system_prompt() (+1 more)

### Community 482 - "Implementation Plan: Interview History List (backend)"
Cohesion: 0.22
Nodes (8): Blockers & Resolutions, Implementation Plan: Interview History List (backend), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Testing Strategy, Trade-offs & Rationale

### Community 483 - "test_tracing_lifespan.py"
Cohesion: 0.33
Nodes (5): The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 484 - "test_llm_fixture.py"
Cohesion: 0.33
Nodes (9): _ask(), parametrize, The `llm` fixture (U3b1): the chat model the app gets serves every task,…, _streamed(), test_a_scripted_error_reaches_the_chat_model_caller_unchanged(), test_one_write_script_serves_blocking_and_streamed_calls_in_order(), test_the_chat_model_routes_by_system_prompt(), test_the_summary_goes_to_its_own_chat_fake() (+1 more)

### Community 485 - "Learn: Prompt registry (one place for prompt versions and routing)"
Cohesion: 0.25
Nodes (7): 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Eval log (AI features only), Learn: Prompt registry (one place for prompt versions and routing)

### Community 486 - "Learn: a ticket into one LiveKit room (U8b1 live token route)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: a ticket into one LiveKit room (U8b1 live token route)

### Community 487 - "Learn: the interviewer agent that runs a saved interview (U8b2a)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: the interviewer agent that runs a saved interview (U8b2a), Start the worker

### Community 488 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

### Community 489 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 490 - "test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction"
Cohesion: 0.25
Nodes (7): counting(), handler(), anyio, parametrize, A transport handler that answers from `responses` in turn and counts the…, test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction(), test_the_embedder_makes_at_most_its_retries_plus_one_calls()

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

### Community 505 - "Learn: Drill in the backend (AF4a)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 9. Go deeper / Still open, Learn: Drill in the backend (AF4a)

### Community 506 - "U2 (tenacity) vs. the U0 baseline"
Cohesion: 0.33
Nodes (5): An extra set of runs (not used for the verdict), Failures, Scores, Still to do, U2 (tenacity) vs. the U0 baseline

### Community 507 - "Feature: U8b2a — The agent runs a saved interview"
Cohesion: 0.15
Nodes (11): Blockers, Constraints, Defaults chosen without asking (overrule at review), Feature: U8b2a — The agent runs a saved interview, Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 508 - "test_keyterms.py"
Cohesion: 0.47
Nodes (5): parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text()

### Community 509 - "7. What surprised me"
Cohesion: 0.50
Nodes (4): 7. What surprised me, Eval log (AI features only), _llm_by_default(), There is no LLM-off mode: every interviews test has the scripted LLM, which…

### Community 520 - "interviews_live_turn_service.py"
Cohesion: 0.04
Nodes (54): AgentServer, anyio_to_thread, _ms(), StrEnum, The live interviewer's rules, with no LiveKit in them (U8b2a): what to say on…, Milliseconds from `start` to `end` (seconds); None when either is unknown., _State, TurnSource (+46 more)

## Knowledge Gaps
- **2401 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+2396 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4745 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **65 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `FakeEmbedder`, `.validate`, `test_ranking_verdict.py`, `test_decide.py`, `run_cases`, `interviews_live_turn_service.py`, `interviews_constants.py`, `QuestionCategory`, `test_summary_evals.py`, `complete_structured`, `collections_abc`, `test_prompt_sync.py`, `LLMError`, `Feature: Langfuse experiments for the interviews evals`, `typing`, `test_feedback_endpoint.py`, `test_live_turn_service.py`, `profile_evals.py`, `interviews_answer_service.py`, `FakeChatModel`, `interviews_rag_evals.py`, `5. What can go wrong`, `interviews_feedback_service.py`, `interviews_context.py`, `Completed Steps`, `test_tracing_routes.py`, `Any`, `test_profile_evals.py`, `test_chat_stream.py`, `test_feedback_turn.py`, `summarize_job_description`, `prompts_sync.py`, `test_write.py`, `test_generation_eval.py`, `test_format_parts_evals.py`, `test_retrieval_case_set.py`, `interviews_evals.py`, `test_feedback_evals.py`, `FakeProvider`, `run_summary`, `RecordingClient`, `test_prompt_store.py`, `Learn: LangChain as the call layer, one task at a time (U3a)`, `interviews_format_parts_evals.py`, `test_tracing_lifespan.py`, `test_feedback_mark.py`, `test_retrieval_eval.py`, `GoogleEmbedder`, `U3: Migrate to LangChain + provider fallback chain`, `interviews_feedback_turn.py`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `FakeEmbedder`, `test_stream_turn.py`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `QuestionCategory`, `QuestionTurn`, `complete_structured`, `test_deepgram.py`, `Implementation Steps`, `typing`, `interviews_answer_service.py`, `llm`, `FakeChatModel`, `QuestionType`, `interviews_rag_evals.py`, `Implementation Plan: U3b1 Interview calls on LangChain`, `interviews_feedback_service.py`, `.acall`, `JobRole`, `Completed Steps`, `fakes_clients.py`, `test_chat_stream.py`, `summarize_job_description`, `log_llm_call`, `test_answer_llm.py`, `interviews_evals.py`, `Feature: U3a LangChain foundation + first chains`, `RetryPolicy`, `FakeProvider`, `test_rubric_v2.py`, `Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)`, `Implementation Steps`, `SettingsGroup`, `test_knowledge_ingest.py`, `Feature: Langfuse Tracing`, `GoogleEmbedder`, `U3: Migrate to LangChain + provider fallback chain`, `test_rag_evals.py`, `interviews_feedback_turn.py`, `errors.py`, `Implementation Steps`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **Why does `LLMServerError` connect `LLMServerError` to `test_stream_turn.py`, `test_deepgram.py`, `LLMError`, `typing`, `test_feedback_endpoint.py`, `test_start_reference_notes.py`, `interviews_answer_service.py`, `Tracer`, `FakeChatModel`, `test_chat_contract.py`, `.acall`, `test_speech.py`, `test_transcribe.py`, `fakes_clients.py`, `get_logger`, `test_start_llm.py`, `test_chat_stream.py`, `EmbeddingKind`, `test_retry_budget.py`, `test_retrieval_service.py`, `test_profile_routes.py`, `log_llm_call`, `test_feedback_evals.py`, `FakeProvider`, `.build`, `test_knowledge_ingest.py`, `test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction`, `GoogleEmbedder`, `test_retrieval_eval.py`, `test_turn_unavailable.py`, `errors.py`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Are the 37 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `Implementation Steps`) actually correct?**
  _`FakeChatModel` has 37 INFERRED edges - model-reasoned connections that need verification._
- **Are the 61 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 61 INFERRED edges - model-reasoned connections that need verification._
- **Are the 126 inferred relationships involving `QuestionType` (e.g. with `FeedbackThread` and `StoredQuestion`) actually correct?**
  _`QuestionType` has 126 INFERRED edges - model-reasoned connections that need verification._
- **Are the 66 inferred relationships involving `User` (e.g. with `AuthController` and `get_current_user()`) actually correct?**
  _`User` has 66 INFERRED edges - model-reasoned connections that need verification._
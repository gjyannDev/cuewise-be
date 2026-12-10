# Graph Report - cuewise-be  (2026-12-09)

## Corpus Check
- 694 files · ~723,024 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 14 file(s) not represented in the graph (top: .jsonl 5, (none) 4, .example 1)

## Summary
- 9827 nodes · 27114 edges · 427 communities (362 shown, 65 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 5500 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `927a4f27`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- test_generation_arms.py
- test_interview_report.py
- interviews_rag_evals.py
- errors.py
- Feature: U8b2a — The agent runs a saved interview
- test_job_url_utils.py
- InterviewsRepository
- test_summary_evals.py
- test_settings_base.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- interviews_context.py
- test_deepgram.py
- LiveAgentSettings
- get_logger
- test_safe_fetch.py
- Implementation: Layered Modules (route -> controller -> service -> repository)
- Implementation: Prompt Registry
- cuewise-be
- PageParams
- 5. What can go wrong
- test_feedback_endpoint.py
- GoogleEmbedder
- test_feedback_contract.py
- interviews_evals.py
- test_reference_note_context.py
- Feature: Context Management for the Interview LLM Calls
- FakeChatModel
- Implementation: U5d — Focus the questions
- RetrievalService
- test_profile_eval_metrics.py
- retrieval_run_scores
- interviews_knowledge_utils.py
- User
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_live_caller.py
- Blind ranking
- llm
- test_transcribe.py
- test_config.py
- test_profile_read_resume.py
- test_request_context.py
- DeepgramSynthesizer
- ContextManager
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- FakeSynthesizer
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- test_ranking_verdict.py
- test_rag_evals.py
- test_tracing_routes.py
- profile_route.py
- Rules
- prompts_sync.py
- interviews_feedback.py
- FakeEmbedder
- require_permissions
- test_profile_routes.py
- test_retrieval_case_set.py
- test_live_summary.py
- decode_token
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- RateLimiter
- test_chat_contract.py
- test_live_token.py
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- AnswerService
- scrub_contacts
- Langfuse
- test_chat_stream.py
- InputCase
- FakeProvider
- Learnings: U5n — Make the notes help
- topic_order_verdicts
- AuthController
- json
- interviews_job_url_utils.py
- test_agent_call.py
- test_prompt_store_context.py
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- Cuewise BE — Project Instructions
- env_names
- Langfuse Observability
- QuestionTurn
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- load_registry
- InterviewCall
- SafeFetcher
- _Session
- Tracer
- typing
- exception_handlers.py
- test_create_interview.py
- test_feedback_evals.py
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- FakeLangfuse
- test_stream_answer.py
- run_summary
- Langfuse
- FakeTurns
- merge_note_rankings
- CandidateProfile
- The fundamentals
- Langfuse Implementation Notes
- test_stream_turn.py
- Implementation Steps
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- profile_reply.py
- test_realtime_livekit.py
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- .load
- Langfuse Dataset Construction
- Langfuse v4 project migration
- LLMResult
- PromptStore
- Judge Calibration
- 4. How it works
- test_feedback_turn.py
- Blind ranking
- test_prompt_sync.py
- Prompt Engineering
- interviews_constants.py
- Langfuse Implementation Notes
- test_tracing_lifespan.py
- U3c (provider chain, question bank removed, old layer deleted) vs. the baseline
- check_prompts
- test_answer_llm.py
- Langfuse v4 project migration
- Judge Calibration
- Feature: SSE Streaming of the Interview Turn (Slice 4)
- test_context.py
- Prompt Engineering
- Implementation: Résumé-aware interview (Slice 8d)
- ReplyAttempts
- Implementation: Agentic Workflow v2
- Implementation: U8a — LiveKit spike
- test_start_reference_notes.py
- interviews_feedback_evals.py
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- test_live_turn_service.py
- Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Learn: Résumé-aware interview (Slice 8d)
- auth_header
- audio_container
- Implementation: LLM as the Interviewer (it asks the questions)
- Implementation Plan: U8f — Live call screen
- test_start_with_profile.py
- _Live
- build_usage_report
- test_follow_ups.py
- app_logs
- test_feedback_context.py
- Blind ranking
- Implementation: Settings refactor (grouped, owned by their users)
- .insert_feedback
- Implementation: Follow-up Questions (decide / write split)
- Implementation: Langfuse experiments for the interviews evals
- hint_for
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- pytest
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: U8c1 — Turn-taking and timing
- prompt_template
- test_guards.py
- test_turn_budget.py
- Platform and DevOps practice
- InterviewerInputs
- Implementation: Context Management for the Interview LLM Calls
- CandidateProfileRow
- users_utils.py
- test_reply_contract.py
- Implementation: U2 — One tenacity retry policy for the AI call layer
- interviews_feedback_controller.py
- Implementation: U8b2a — The agent runs a saved interview
- test_decide.py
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
- url
- Communication and priorities
- Engineering habits
- Senior judgement
- Implementation: U3a LangChain foundation + first chains
- Design fundamentals
- DevOps fundamentals
- Test strategy and quality leadership
- Quality assurance basics
- Writing a knowledge-base note (guide)
- test_write.py
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- Implementation Plan: U8b2a — The agent runs a saved interview
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Feature: U1 structlog (structured JSON logs)
- interviews_job_url_service.py
- Feature: U5n — Make the notes help
- Implementation: U4 Prompt Registry
- note_parsing.py
- Feature: AI module restructure (`app/ai/` by capability)
- test_layers.py
- Feature: Job URL (Slice 8b)
- build_live_stt
- test_log_context.py
- prompt_registry
- Implementation: AI module restructure
- Implementation: U8b1 — Live token route
- feedback_score_v1.md
- load_subgroups
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- uuid
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- Posting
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
- Implementation Steps
- Feature: Follow-up Questions (decide / write split)
- Implementation Plan: U4 Prompt Registry
- run_scenario
- RecordingClient
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- Implementation: Three New Interview Roles (designer, qa, devops)
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- interviews_feedback_service.py
- interviewer_v7_json.md
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- test_reaction_pick.py
- test_knowledge_ingest_cli.py
- Implementation Plan: Role-Based Access Control (single JWT)
- test_eval_runs.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- test_generation_eval.py
- Feature: Langfuse experiments for the interviews evals
- Feature: LLM as the Interviewer (it asks the questions)
- is_repeat_request
- Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Setup complete-behavioral-junior+resume
- Implementation Plan: UUID primary keys
- Setup long-job-description-frontend-junior
- InvalidReplyError
- ErrorResponse
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- build_tracer
- Implementation Plan: Job URL (Slice 8b)
- Settings
- Setup neither-devops-mid
- Setup notes-designer-mid
- test_retry_budget.py
- LLMError
- Call
- test_context_controller.py
- Implementation: U3b2 — Retrieval on LangChain
- Clip
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Learnings: U5d — Focus the questions
- Setup strong-backend-mid
- interviews_retrieve.py
- TurnDetectorTimeouts
- AgentAudio
- Learn: A prompt registry with Langfuse Prompt Management (U4)
- Feature: Langfuse Tracing
- interviews_live_service.py
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- Implementation: U3b1 Interview calls on LangChain
- interviewer_v10.md
- interviewer_v9.md
- LLMTimeoutError
- Implementation: Error Handling
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- U5n: notes per input case vs the notes-on baseline
- RoomTokenError
- Learn: the live call screen (U8f)
- ._provider_call
- Mic
- U5d: topic order per input case vs U5n's shipped prompts
- Learn: Adding interview roles (designer, qa, devops)
- ._hear
- Feature: U8f — Live call screen
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- ._post
- safe_fetch.py
- Feature: U8c1 — Turn-taking and timing
- Learn: Layered architecture (route -> controller -> service -> repository)
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- test_answer_interview.py
- failed
- interviewer_v13_json.md
- realtime_livekit.py
- Implementation: Eval runs in Langfuse (scores + datasets)
- Implementation: U8b2b — Repeat, finish on feedback, measure
- Learn: the interviewer agent that runs a saved interview (U8b2a)
- interviews_agent_main.py
- Learn: Turn-taking and timing in a live voice interview (U8c1)
- Implementation Plan: U8b1 — Live token route
- test_keyterms.py
- Langfuse CI/CD
- profile_evals.py
- Langfuse CI/CD
- Slices in detail
- experiments
- profile_extract_v1.md
- Learn: a ticket into one LiveKit room (U8b1 live token route)
- test_me.py
- Implementation: Split interviews_dependencies.py by responsibility
- LoggedLine
- ._covers_every_criterion
- livekit_protocol_room

## God Nodes (most connected - your core abstractions)
1. `Tracer` - 190 edges
2. `FakeChatModel` - 185 edges
3. `FakeProvider` - 149 edges
4. `LLMError` - 143 edges
5. `User` - 143 edges
6. `JobRole` - 140 edges
7. `LLMResult` - 126 edges
8. `Level` - 119 edges
9. `LLMServerError` - 106 edges
10. `InterviewsRepository` - 101 edges

## Surprising Connections (you probably didn't know these)
- `Final results (2026-11-29)` --references--> `LlmSettings`  [INFERRED]
  docs/features/config-refactor/task.md → app/ai/ai_config.py
- `Edge Cases` --references--> `get_chat_model()`  [INFERRED]
  docs/features/ai-module-restructure/spec.md → app/ai/ai_dependencies.py
- `Acceptance Criteria` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py
- `Functional` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py
- `Affected Files & Patterns` --references--> `build_embedder()`  [INFERRED]
  docs/features/ai-module-restructure/plan.md → app/ai/embeddings/embeddings_factory.py

## Import Cycles
- None detected.

## Communities (427 total, 65 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.06
Nodes (55): ChatGoogleGenerativeAI, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+47 more)

### Community 1 - "LLMServerError"
Cohesion: 0.10
Nodes (56): anyio_lowlevel, LLMRateLimitError, LLMServerError, 5xx or a dropped connection: the provider's side failed., parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is… (+48 more)

### Community 2 - "test_generation_arms.py"
Cohesion: 0.09
Nodes (56): KnowledgeRepository, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, parse_arms(), ChatModel, Namespace, Every setup written once per selected arm (A no notes, B filter notes, C vector…, `--arms`: comma-separated arm letters (any case), at least two (a ranking… (+48 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.07
Nodes (90): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, log_retrieval(), log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, Which reference notes an interview got at start: mode, count, scores, how many…, render_text(), html_target() (+82 more)

### Community 4 - "interviews_rag_evals.py"
Cohesion: 0.05
Nodes (71): ArmInterview, ArmSummary, distractor_outranks(), ExtraSetup, filter_baseline(), generation_item(), generation_run_scores(), _generation_scores() (+63 more)

### Community 5 - "errors.py"
Cohesion: 0.10
Nodes (39): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+31 more)

### Community 6 - "Feature: U8b2a — The agent runs a saved interview"
Cohesion: 0.15
Nodes (11): Blockers, Constraints, Defaults chosen without asking (overrule at review), Feature: U8b2a — The agent runs a saved interview, Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.12
Nodes (37): extract_job_text(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, At most `limit` characters, cut at the last whitespace so no word is split;…, truncate_on_word(), jsonld(), page() (+29 more)

### Community 8 - "InterviewsRepository"
Cohesion: 0.03
Nodes (74): InterviewMessage, InterviewQuestion, InterviewSession, A candidate answer or the interviewer's reaction to one question. The questions…, A question as it was shown: written by the LLM, or (older sessions) stored up…, _history_filter(), InterviewsRepository, Any (+66 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.11
Nodes (32): Check, check_summary(), _has_fact(), load_summary_cases(), BaseModel, model_validator, Path, Self (+24 more)

### Community 10 - "test_settings_base.py"
Cohesion: 0.09
Nodes (41): LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., check_env_file(), BaseSettings, Base of every settings group. Several groups share one `.env`, so each ignores…, Fail naming every key of the `.env` file that no settings group reads (a… (+33 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (36): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+28 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "interviews_context.py"
Cohesion: 0.04
Nodes (90): BuiltContext, NamedTuple, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, The route's last good Langfuse text, else its routed repo version. Never does…, lifespan(), FastAPI, build_context_manager() (+82 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.08
Nodes (42): attempt(), _parse(), Response, The first channel's best transcript (blank for silence) and the reported audio…, anyio_backend(), audio(), Clock, listen_body() (+34 more)

### Community 16 - "LiveAgentSettings"
Cohesion: 0.15
Nodes (25): known_env_names(), Every variable some settings group reads: core, AI and the interviews feedback…, FeedbackSettings, LiveAgentSettings, model_validator, Self, End-of-interview feedback: a score call, then a write call, under one budget…, The live interviewer agent (U8b2a). The owner wait is an estimate, not a… (+17 more)

### Community 17 - "get_logger"
Cohesion: 0.06
Nodes (53): get_logger(), Logger, log_llm_call(), 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+45 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (42): FetchedPage, Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request (+34 more)

### Community 19 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 26 - "PageParams"
Cohesion: 0.06
Nodes (47): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, total() (+39 more)

### Community 27 - "5. What can go wrong"
Cohesion: 0.16
Nodes (20): 5. What can go wrong, Acceptance criteria trace, _example_names(), problems(), Which variables are not read by any group, or read into a different value., test_env_example_lists_exactly_the_variables_the_groups_read(), test_every_variable_is_still_read_into_the_same_value(), test_the_contract_names_a_variable_that_no_group_reads_or_reads_wrongly() (+12 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.13
Nodes (52): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, 5. What can go wrong, 8. Check your understanding, interview(), post() (+44 more)

### Community 29 - "GoogleEmbedder"
Cohesion: 0.04
Nodes (84): Embedder, EmbeddingKind, EmbeddingResult, EmbeddingSizeError, BaseModel, Protocol, StrEnum, A vector of another length than configured. Vectors of different sizes can't be… (+76 more)

### Community 30 - "test_feedback_contract.py"
Cohesion: 0.14
Nodes (41): assess_evidence(), build_threads(), compute_overall(), FeedbackThread, parse_score_reply(), The pre-check, before any LLM call: enough main questions have a real answer to…, The score call's closed JSON, checked against the interview it scored. Raises…, The mean of every criterion score of every main question, rounded half up to… (+33 more)

### Community 31 - "interviews_evals.py"
Cohesion: 0.05
Nodes (83): anyio_from_thread, final_line(), pacer(), wait(), The console's last line: which Langfuse runs to open, or why nothing was…, Local time, as the Langfuse list shows the run's start: the name and the…, `wait()` sleeps `pause` seconds on every call but the first. Called before each…, run_stamp() (+75 more)

### Community 32 - "test_reference_note_context.py"
Cohesion: 0.09
Nodes (47): ContextReport, estimate_tokens(), _log(), Abandon the user's active session and save the new one with its questions and…, A note an interview was given: what the question writer sees (competency and…, ReferenceNote, Architecture & Design, default_strategy() (+39 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.07
Nodes (53): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), Approaches Considered, FakeChatReply, FakeStreamReply, call(), parametrize (+45 more)

### Community 35 - "Implementation: U5d — Focus the questions"
Cohesion: 0.14
Nodes (13): 4 (done) → waiting for the maintainer, Baseline Failures, Current Step, Debug Log, Implementation: U5d — Focus the questions, Known Issues, Links, Open Questions (+5 more)

### Community 36 - "RetrievalService"
Cohesion: 0.04
Nodes (61): _eligible(), EligibleChunk, NamedTuple, Active chunks scoped to this role (or every role) and this level. Role and…, The k eligible chunks embedded with `model` that are most similar to the query,…, _log_level(), NamedTuple, UUID (+53 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.05
Nodes (71): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, injection_ignored(), _injection_share(), _mention_share() (+63 more)

### Community 38 - "retrieval_run_scores"
Cohesion: 0.19
Nodes (20): The run's averages, as the console prints them: an errored case counts as a…, retrieval_run_scores(), case(), CaseKind, parametrize, Profile cases in the retrieval eval (resume-aware-interview Step 9c; seam S5).…, row(), test_a_profile_case_must_be_short_items() (+12 more)

### Community 39 - "interviews_knowledge_utils.py"
Cohesion: 0.07
Nodes (58): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, cosine_similarity(), embedding_text(), _hash() (+50 more)

### Community 40 - "User"
Cohesion: 0.07
Nodes (43): ConflictError, hash_password(), verify_password(), get_db(), get_service(), User, AuthRepository, AuthService (+35 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_live_caller.py"
Cohesion: 0.14
Nodes (15): struct, nearest_rank(), _pause(), _phrase(), Result, Scenario, anyio_backend(), fixture (+7 more)

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "llm"
Cohesion: 0.02
Nodes (138): get_chat_model(), ChatModel, The provider chain, built once at startup (app lifespan). Tests override this…, as_chain(), log_switch(), BaseChatModel, Logger, A bare chat model (tests, a single provider) is a chain of one. (+130 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.15
Nodes (19): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, subprocess, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development() (+11 more)

### Community 48 - "test_profile_read_resume.py"
Cohesion: 0.06
Nodes (77): _content(), _escape(), _fill(), Image, make_docx(), make_pdf(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build… (+69 more)

### Community 49 - "test_request_context.py"
Cohesion: 0.07
Nodes (19): Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, Architecture & Design, fastapi_responses, Receive, Scope, Send (+11 more)

### Community 50 - "DeepgramSynthesizer"
Cohesion: 0.07
Nodes (44): _google_chat_model(), BaseChatModel, _DeepgramAdapter, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer(), build_transcriber(), Speech-to-text for voice answers; None without a key. Never traced: audio and…, Text-to-speech for the interviewer's voice; None without a key (the interview… (+36 more)

### Community 51 - "ContextManager"
Cohesion: 0.13
Nodes (46): ContextManager, ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., Task, build(), build(), decide() (+38 more)

### Community 52 - "Implementation Plan: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 53 - "FakeSynthesizer"
Cohesion: 0.07
Nodes (21): BaseModel, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip., SynthesisResult, Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: Interview Room (backend) (+13 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.15
Nodes (36): 5. What can go wrong, fail(), error(), import_url(), long_posting(), page(), paste(), fixture (+28 more)

### Community 56 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.09
Nodes (21): _formatter(), _json(), _json_renderer(), Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases (+13 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.05
Nodes (93): QuestionSource, Who wrote a stored question: the LLM, or (older sessions, whose questions were…, Call, _int(), NamedTuple, The requests that logged this session, oldest first: the start, then one…, One `llm_call` line, with the size the context builder estimated for its input…, One HTTP request that touched an interview: the start, or one answer. (+85 more)

### Community 58 - "test_ranking_verdict.py"
Cohesion: 0.11
Nodes (44): _check_verdict(), _group_verdict(), group_verdicts(), GroupVariety, GroupVerdict, _print_group_verdicts(), ranking_verdict(), RankingReport (+36 more)

### Community 59 - "test_rag_evals.py"
Cohesion: 0.07
Nodes (51): notes_fingerprint(), A short id for the ingested notes: changes when any note changes, not when the…, build_sheet(), competencies_of(), Exception, _ranking(), _rating(), One block per setup with each arm's question set under a neutral label in a… (+43 more)

### Community 60 - "test_tracing_routes.py"
Cohesion: 0.14
Nodes (4): fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, traces()

### Community 61 - "profile_route.py"
Cohesion: 0.17
Nodes (15): delete_profile(), get_profile(), post, ProfileUser, A PDF or Word résumé (multipart part `file`, up to 2 MB and 5 pages) becomes…, The signed-in user's profile; 404 `PROFILE_NOT_FOUND` before the first upload., Remove the signed-in user's profile for good; 204 also when there was none., upload_resume() (+7 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.08
Nodes (32): placeholders(), PromptEntry, PromptRegistry, Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, PromptSource, check(), main() (+24 more)

### Community 64 - "interviews_feedback.py"
Cohesion: 0.12
Nodes (32): _check_lengths(), Evidence, _has_markup(), _normalized(), parse_write_reply(), BaseModel, NamedTuple, _question_score() (+24 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.10
Nodes (50): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, competencies() (+42 more)

### Community 66 - "require_permissions"
Cohesion: 0.06
Nodes (69): alias, AnswerControllerDep, ForbiddenError, Permission, permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role (+61 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.19
Nodes (37): case_set_problems(), What is wrong with the labelled set, one message each (empty = fine). With…, 5. What can go wrong, case(), cells(), full_set(), hard_negatives(), multi_note() (+29 more)

### Community 69 - "test_live_summary.py"
Cohesion: 0.10
Nodes (44): _counts(), _left_out_reason(), lines_since(), LiveSummary, LiveUsage, main(), _models(), _ms() (+36 more)

### Community 70 - "decode_token"
Cohesion: 0.11
Nodes (33): InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, create_token(), decode_token(), Any (+25 more)

### Community 71 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.12
Nodes (15): 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding, Slice 8: Embeddings and RAG (split into 8a to 8e), Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a) (+7 more)

### Community 72 - "RateLimiter"
Cohesion: 0.10
Nodes (25): RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., RateLimiter, Count one request for `key`: None when allowed, else whole seconds until its…, get_feedback_limiter(), limit_feedback(), interviews_feedback, Tests swap in a fresh limiter so counts never leak between them. (+17 more)

### Community 73 - "test_chat_contract.py"
Cohesion: 0.13
Nodes (27): Build, StreamOutcome, _collect(), _fake_stream(), _gemini_stream(), Profile, AIMessageChunk, BaseException (+19 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.12
Nodes (19): 5. What can go wrong, FakeRoomTokenIssuer, A room token issuer that signs nothing: records each (room, identity) and…, code(), fixture, parametrize, POST /interviews/{id}/live-token: a short-lived LiveKit token for one…, An owner with a started backend interview: (owner, session_id). (+11 more)

### Community 75 - "test_speech.py"
Cohesion: 0.08
Nodes (26): Review, test_any_other_speak_request_failure_is_a_server_error_not_a_crash(), test_every_configurable_encoding_has_a_media_type(), answered(), assert_hidden(), code(), fixture, parametrize (+18 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues (+8 more)

### Community 77 - "AnswerService"
Cohesion: 0.03
Nodes (144): ErrorBody, QuestionNotCurrentError, log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, Delta, PhaseChanged, NamedTuple, The next chunk of the question being written (shown as it arrives). (+136 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.13
Nodes (21): done(), Store the profile read from this file, replacing the user's previous one; any…, _appears(), keep(), _normalized(), _phone_or_keep(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, The text with email addresses and phone numbers replaced by placeholders;… (+13 more)

### Community 79 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 80 - "test_chat_stream.py"
Cohesion: 0.06
Nodes (59): 5. What can go wrong, 6. Try it yourself, 5. What can go wrong, chain(), anyio, BaseModel, The provider chain (U3c step 1): `complete_chat`, `complete_structured` and…, Reply (+51 more)

### Community 81 - "InputCase"
Cohesion: 0.05
Nodes (45): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, `top_k_by_input` is how many notes each input case gets (0 = none; default the…, GroupedSetup, load_generation_profiles(), load_grouped_setups(), _print_retrieval_modes(), The U5n set, sorted by id: the shared and U5a setups (with a job description,… (+37 more)

### Community 82 - "FakeProvider"
Cohesion: 0.07
Nodes (98): load_cases(), Path, 5. What can go wrong, Deviations from Plan, Reply, FakeProvider, as_chat(), console_number() (+90 more)

### Community 83 - "Learnings: U5n — Make the notes help"
Cohesion: 0.15
Nodes (12): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04) (+4 more)

### Community 84 - "topic_order_verdicts"
Cohesion: 0.11
Nodes (28): _arm_pins(), _grouped_for(), PinnedPrompts, Versions an arm pins on the stream route's variants; None leaves a variant on…, The versions an arm pins; None sends what the registry routes., The grouped setups an arm set runs on; empty for the older arms (they keep…, U5d: which input cases keep the topic-order prompt, from the blind ranking of…, run_one() (+20 more)

### Community 85 - "AuthController"
Cohesion: 0.16
Nodes (21): AuthController, Request -> service call, domain result -> response schema., get_controller(), login(), me(), post, register(), LoginIn (+13 more)

### Community 86 - "json"
Cohesion: 0.13
Nodes (26): ExtractionFailedError, Exception, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the…, json, extract(), no_retry_waits(), fixture, parametrize (+18 more)

### Community 87 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.06
Nodes (75): 5. What can go wrong, 5. What can go wrong, FakeRoom, FakeSleep, A `sleep` that only returns when the test advances time past its deadline., Let every ready task run (a few loop turns), so a test sees the effect of the…, settle(), parametrize (+67 more)

### Community 89 - "test_prompt_store_context.py"
Cohesion: 0.13
Nodes (18): Exactly this registry version's repo file (an eval's `--prompt`, or a test),…, ResolvedPrompt, Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, FakeStore, inputs(), The interviewer strategies send what the prompt store resolves (U4 Step 7):…, A PromptStore that records what was asked and answers with a Langfuse-served… (+10 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.15
Nodes (30): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+22 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 93 - "env_names"
Cohesion: 0.10
Nodes (23): env_names(), The environment variable names a settings group reads: the field's alias, or…, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Settings refactor (grouped, owned by their users), Overview (+15 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "QuestionTurn"
Cohesion: 0.05
Nodes (52): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, ChatModel, Random, ChatModel, EvalTurn (+44 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.18
Nodes (26): ingest_corpus(), IngestCounts, IngestError, Exception, NamedTuple, Ingestion stopped; the message names the chunk (or the setting) and the reason,…, active(), chunks() (+18 more)

### Community 98 - "load_registry"
Cohesion: 0.12
Nodes (31): load_registry(), Path, StrEnum, _read(), Status, _entry(), ok(), fixture (+23 more)

### Community 99 - "InterviewCall"
Cohesion: 0.05
Nodes (49): InterviewCall, _ms(), Clock, Protocol, VoiceEvent, The opening line, then the question as saved. Both can be spoken over; only…, A final transcript of the candidate's speech (`speech_ended_at`: when it ended,…, While the candidate is speaking the timer waits, so a long answer is never cut… (+41 more)

### Community 100 - "SafeFetcher"
Cohesion: 0.10
Nodes (17): Response, Scheme, credentials, port and every resolved address. Returns the address to…, One hop: a page, or the redirect's Location to check next., SafeFetcher, get_job_url_controller(), get_job_url_service(), get_page_fetcher(), Depends (+9 more)

### Community 101 - "_Session"
Cohesion: 0.04
Nodes (65): get_tracer(), get_transcriber(), Built once at startup (app lifespan); a disabled tracer when the lifespan…, Built once at startup (app lifespan); None when no Deepgram key is configured…, get_answer_controller(), get_answer_service(), ChatModel, Depends (+57 more)

### Community 102 - "Tracer"
Cohesion: 0.05
Nodes (33): Send what is still buffered, then stop the background exporter. Called once at…, Tracer, The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_that_never_reached_the_model_still_records_its_failure(), test_a_call_with_a_prompt_link_links_its_generation_to_the_prompt(), test_a_call_without_a_link_has_no_prompt_field() (+25 more)

### Community 103 - "typing"
Cohesion: 0.04
Nodes (101): anyio, get_agent_dispatcher(), get_room_token_issuer(), Request, Request dependencies for the AI services every feature shares, built once at…, Built once at startup (app lifespan); None when LiveKit is not configured or…, Built once at startup (app lifespan); None when LiveKit is not configured or…, The embedding contract features code against, separate from the chat model. An… (+93 more)

### Community 104 - "exception_handlers.py"
Cohesion: 0.19
Nodes (22): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+14 more)

### Community 105 - "test_create_interview.py"
Cohesion: 0.17
Nodes (18): parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_different_users_each_keep_their_own_in_progress_session(), test_failure_while_saving_questions_rolls_everything_back() (+10 more)

### Community 106 - "test_feedback_evals.py"
Cohesion: 0.10
Nodes (46): feedback_trace_output(), What came out next to what was wanted: the verdict, the overall against its…, case(), Grader, lf(), main(), fixture, parametrize (+38 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.09
Nodes (32): group_requests(), _json_event(), LogEvent, parse_log(), Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).…, The events of each request, oldest request first (the id is on every line of…, Reads both log formats, so a log that rotated mid-change (`app.log.1` text,… (+24 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "FakeLangfuse"
Cohesion: 0.07
Nodes (21): contextvars, fields(), experiment(), parametrize, quiet(), Runs `tracer.run_experiment` with a task that echoes the item id, and records…, test_a_case_removed_from_the_file_is_not_run_although_its_item_stays_in_langfuse(), test_a_langfuse_failure_returns_none_never_raises_and_logs_the_class_only() (+13 more)

### Community 111 - "test_stream_answer.py"
Cohesion: 0.09
Nodes (31): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+23 more)

### Community 112 - "run_summary"
Cohesion: 0.18
Nodes (16): _dataset_items(), _print_case(), _print_summary(), Any, ChatModel, Namespace, Score, One boolean per check, then `case_passed` and `errored` (an errored case has no… (+8 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "FakeTurns"
Cohesion: 0.40
Nodes (4): Event, FakeTurns, VoiceEvent, `voice_turn` replays `events` (the acknowledgement first, as the real one does)…

### Community 115 - "merge_note_rankings"
Cohesion: 0.30
Nodes (14): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores., test_a_job_description_fill_note_also_in_the_profile_side_is_kept_once(), test_a_profile_note_the_job_description_already_picked_is_not_repeated() (+6 more)

### Community 116 - "CandidateProfile"
Cohesion: 0.09
Nodes (54): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., CandidateProfile, Project, BaseModel (+46 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_stream_turn.py"
Cohesion: 0.18
Nodes (30): What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, collect(), collect_failed(), follow_up_json(), inputs(), kinds(), make_interviewer() (+22 more)

### Community 120 - "Implementation Steps"
Cohesion: 0.04
Nodes (58): AbstractContextManager, Any, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,…, Run `task` once per item as one Langfuse experiment run (a dataset run the UI… (+50 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.13
Nodes (29): corpus(), embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small… (+21 more)

### Community 124 - "profile_reply.py"
Cohesion: 0.08
Nodes (44): clean_profile(), fit(), ModelProfile, ModelProject, ModelRole, parse_profile_reply(), BaseModel, The contract for the profile-extraction reply, and the check that enforces it.… (+36 more)

### Community 125 - "test_realtime_livekit.py"
Cohesion: 0.14
Nodes (16): decode(), _dispatcher(), _FakeDispatchApi, issuer(), Exception, fixture, The token the issuer signs, decoded with the test secret the way LiveKit would…, Stands in for `LiveKitAPI`: an async context manager whose… (+8 more)

### Community 126 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links, Open Questions (+7 more)

### Community 127 - ".load"
Cohesion: 0.15
Nodes (14): Path, Build every group from the environment and `env_file` (`None`: the environment…, fixture, `AiSettings` built from the env vars given, on top of a valid default provider;…, settings_with(), _settings(), _settings(), _import_ai_config() (+6 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "LLMResult"
Cohesion: 0.03
Nodes (75): ChatMessage, LLMResult, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, langchain_message(), Any, BaseMessage, Our message as a LangChain message object (never a `("role", "text")` tuple:… (+67 more)

### Community 131 - "PromptStore"
Cohesion: 0.10
Nodes (25): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, PromptStore, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built…, Fetch every served route's label once. A failure or an unmatched text leaves…, repo_prompt_store(), build_live_turn_service() (+17 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "4. How it works"
Cohesion: 0.10
Nodes (25): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _has_external_relationship(), _hex_lightness(), _lightness() (+17 more)

### Community 134 - "test_feedback_turn.py"
Cohesion: 0.16
Nodes (22): Clock, generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, score(), score_inputs(), score_json(), SlowFirstCall (+14 more)

### Community 135 - "Blind ranking"
Cohesion: 0.06
Nodes (33): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid, Setup notes-qa-junior (+25 more)

### Community 136 - "test_prompt_sync.py"
Cohesion: 0.17
Nodes (18): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing() (+10 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "interviews_constants.py"
Cohesion: 0.04
Nodes (127): InterviewerUnavailableError, ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, Every LLM provider failed (or the reply was unusable) before a question could…, sum_known(), interviewer_inputs(), llm_question(), How an answer turn's inputs are built from the session, and how a question the… (+119 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "test_tracing_lifespan.py"
Cohesion: 0.20
Nodes (7): fastapi_testclient, The app lifespan runs the prompt check before anything else (prompt-registry…, The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 142 - "U3c (provider chain, question bank removed, old layer deleted) vs. the baseline"
Cohesion: 0.40
Nodes (4): Baseline, Failures, Scores, U3c (provider chain, question bank removed, old layer deleted) vs. the baseline

### Community 143 - "check_prompts"
Cohesion: 0.10
Nodes (33): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 2. What it is (+25 more)

### Community 144 - "test_answer_llm.py"
Cohesion: 0.08
Nodes (27): 2. What it is, Learning Log (`learnings.md`), 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself (+19 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "Feature: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: SSE Streaming of the Interview Turn (Slice 4), Goal, Non-Functional, Out of Scope (+3 more)

### Community 148 - "test_context.py"
Cohesion: 0.14
Nodes (19): Inputs, manager(), NamedTuple, parametrize, System prompt, then every turn still kept, then the latest one; oldest turns go…, Stub, template_manager(), test_a_named_strategy_overrides_the_default() (+11 more)

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues (+8 more)

### Community 151 - "ReplyAttempts"
Cohesion: 0.07
Nodes (31): _Attempts, CallUsage, BaseModel, NamedTuple, T, UUID, One call's cost, summed over its attempts (what the feedback row stores)., At most two attempts; a retry only for a reply that came back but broke the… (+23 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: U8a — LiveKit spike"
Cohesion: 0.11
Nodes (18): Baseline Failures, Changes Made, Check results, Completed Steps, Debug Log, Findings, Implementation: U8a — LiveKit spike, Known Issues (+10 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.12
Nodes (28): embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job…, retrieval_lines() (+20 more)

### Community 156 - "interviews_feedback_evals.py"
Cohesion: 0.06
Nodes (54): FeedbackGenerator, ChatModel, Who wrote the feedback text: the write call, or the code's template when that…, TextSource, Band, _band_check(), check_feedback(), criterion_spread() (+46 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.20
Nodes (9): Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 160 - "test_live_turn_service.py"
Cohesion: 0.07
Nodes (62): anyio_to_thread, StrEnum, The live interviewer's rules, with no LiveKit in them (U8b2a): what to say on…, _State, Acknowledge, CallRefused, Outage, QuestionMoved (+54 more)

### Community 161 - "Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.12
Nodes (15): Each active note's roles and levels, by note key: who can be given it (the eval…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding (+7 more)

### Community 162 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+5 more)

### Community 163 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+5 more)

### Community 164 - "auth_header"
Cohesion: 0.05
Nodes (38): Affected Files & Patterns, Affected Files & Patterns, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Start an Interview (backend), Module Structure & Layer Rules, Overview (+30 more)

### Community 165 - "audio_container"
Cohesion: 0.28
Nodes (13): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+5 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "Implementation Plan: U8f — Live call screen"
Cohesion: 0.13
Nodes (14): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8f — Live call screen, Implementation Steps, Overview, Plan Review (+6 more)

### Community 169 - "test_start_with_profile.py"
Cohesion: 0.12
Nodes (29): 5. What can go wrong, opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent() (+21 more)

### Community 170 - "_Live"
Cohesion: 0.15
Nodes (8): FakeAgentDispatcher, An agent dispatcher that calls no vendor: records each room, or raises…, _Live, The live-voice seam of a test: a fake room token issuer, a fake agent…, The vendor library fails to build the token., LiveKit refuses to send the agent., No LiveKit configured for dispatching., No LiveKit configured.

### Community 171 - "build_usage_report"
Cohesion: 0.35
Nodes (11): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums(), test_no_percentiles_without_llm_turns() (+3 more)

### Community 172 - "test_follow_ups.py"
Cohesion: 0.24
Nodes (18): 5. What can go wrong, answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries() (+10 more)

### Community 173 - "app_logs"
Cohesion: 0.03
Nodes (64): current_request_id(), _default_request_id(), _merge_request_fields(), Any, Path, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, Writes to whatever `sys.stderr` is at the time of the write (test runners and… (+56 more)

### Community 174 - "test_feedback_context.py"
Cohesion: 0.15
Nodes (23): ThreadTurn, FeedbackScoreInputs, FeedbackWriteInputs, NamedTuple, Plain values for the score call: the whole interview, read once the interview…, Plain values for the write call: the stored scores and evidence, never the…, SummaryInputs, test_the_summary_task_sends_the_job_description_as_data() (+15 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.11
Nodes (17): Assertion edits for renamed setting paths (AC10), Baseline Failures, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module), Completed Steps, Current Step, Debug Log, Deviations from Plan, Final results (2026-11-29) (+9 more)

### Community 178 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 179 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): 13. Phase 2 real runs (yours), Baseline Failures, Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions (+6 more)

### Community 180 - "hint_for"
Cohesion: 0.20
Nodes (10): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the…, reason_codes(), test_a_rate_limit_hint_says_it_is_not_a_quality_problem(), test_every_other_failure_has_a_hint() (+2 more)

### Community 181 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 182 - "pytest"
Cohesion: 0.05
Nodes (59): AiSettings, GoogleSettings, LlmSettings, ProviderConfig, BaseModel, One listed provider, resolved from its vendor settings., Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones… (+51 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "Implementation: U8c1 — Turn-taking and timing"
Cohesion: 0.06
Nodes (24): Played, NamedTuple, How a spoken line went, as far as LiveKit reported it: when its first audio…, Interrupt what is playing now and anything queued behind it (LiveKit's…, 7. Live run (maintainer), Baseline Failures, Changes Made, Completed Steps (+16 more)

### Community 185 - "prompt_template"
Cohesion: 0.21
Nodes (16): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, ChatPromptTemplate, test_a_second_task_with_its_own_strategy_leaves_the_first_alone(), build(), parametrize, The shared prompt loader (prompt-registry AC9, EC13) and the text -> LangChain…, _system() (+8 more)

### Community 186 - "test_guards.py"
Cohesion: 0.10
Nodes (27): health_check(), CurrentUserDep, raise_conflict(), raise_crash(), raise_db_down(), raise_expired(), raise_integrity(), admin_role() (+19 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.26
Nodes (11): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, result(), start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds() (+3 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "InterviewerInputs"
Cohesion: 0.04
Nodes (130): ChatModel, UUID, The blocking write step: the interviewer writes the next question (or a follow-…, At most two attempts. Only a reply that came back but broke the contract is…, ChatModel, UUID, The streamed write step (interviewer_v5): the question is shown as it is…, One streamed attempt: the question's text chunks (never the CATEGORY line),… (+122 more)

### Community 190 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 191 - "CandidateProfileRow"
Cohesion: 0.08
Nodes (24): CandidateProfileRow, A user's résumé profile: at most one per user (the unique user_id is the…, ProfileRepository, datetime, UUID, End the read transaction before the slow model call, so no connection sits idle…, The user's one profile, inserted or replaced in one commit. Select-then-write…, Hard delete; a no-op when there is none. (+16 more)

### Community 193 - "test_reply_contract.py"
Cohesion: 0.14
Nodes (30): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split), Functional (+22 more)

### Community 203 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.12
Nodes (15): 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U2 — One tenacity retry policy for the AI call layer, Links (+7 more)

### Community 207 - "interviews_feedback_controller.py"
Cohesion: 0.10
Nodes (23): feedback_out(), FeedbackController, UUID, End-of-interview feedback: request -> FeedbackService, stored row ->…, The feedback and True when generated now (201), False when it was already…, What the client sees. Scores and text only once generated, so a half-written or…, get_feedback_controller(), FeedbackEvidenceOut (+15 more)

### Community 210 - "Implementation: U8b2a — The agent runs a saved interview"
Cohesion: 0.13
Nodes (14): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U8b2a — The agent runs a saved interview, Known Issues, Links, Open Questions (+6 more)

### Community 212 - "test_decide.py"
Cohesion: 0.21
Nodes (20): ModelEvidence, ModelQuestionScore, BaseModel, What the model is asked to fill on the LangChain layer's structured calls…, call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step… (+12 more)

### Community 220 - "Feature: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Decided in grilling (2026-12-08, the maintainer), Edge Cases, Feature: U8b2b — Repeat, finish on feedback, measure, Goal, Non-Functional, Out of Scope (+5 more)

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

### Community 234 - "url"
Cohesion: 0.14
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+7 more)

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
Cohesion: 0.13
Nodes (14): 9 -> 10. Stop: user-run comparison evals, Check results, Completed Steps, Current Step, Debug Log, Implementation: U3a LangChain foundation + first chains, Known Issues, Links (+6 more)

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

### Community 244 - "test_write.py"
Cohesion: 0.34
Nodes (15): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried(), test_a_repeated_question_is_an_invalid_reply() (+7 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "Implementation Plan: U8b2a — The agent runs a saved interview"
Cohesion: 0.08
Nodes (22): ChatContext, Approaches Considered, Architecture & Design, Implementation Plan: U8b2a — The agent runs a saved interview, Overview, Plan Review, Project Rules Applied, Ready to Implement (+14 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 249 - "interviews_job_url_service.py"
Cohesion: 0.12
Nodes (31): JobTextUnreadableError, A pasted page held no job description (too little text, or not recognisably a…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError, JobTextFormat, Which clipboard copy the client sent: the HTML one when the browser has it (its…, JobUrlController, Job posting links and pasted pages: request -> JobUrlService, job text ->… (+23 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "Implementation: U4 Prompt Registry"
Cohesion: 0.11
Nodes (17): The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U4 Prompt Registry (+9 more)

### Community 252 - "note_parsing.py"
Cohesion: 0.12
Nodes (21): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), header() (+13 more)

### Community 253 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 255 - "test_layers.py"
Cohesion: 0.06
Nodes (55): ast, 1. Why it exists, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: The `app/ai/` package (AI code organised by capability) (+47 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "build_live_stt"
Cohesion: 0.21
Nodes (13): build_live_stt(), build_live_tts(), The Deepgram plugins the live agent worker plugs into its LiveKit session:…, Streaming transcription for the call; None without a Deepgram key., The interviewer's voice for the call; None without a Deepgram key., livekit_plugins, STT, anyio (+5 more)

### Community 258 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 259 - "prompt_registry"
Cohesion: 0.05
Nodes (78): prompt_registry(), The app's registry, loaded once per process., A running note is optional model output about the latest answer; it is sent…, The job-description summary replaces the original on every later call, so it…, interviewer_v5's `CATEGORY: <value>` first line (next-question mode), read…, split_header(), validate_note(), validate_summary() (+70 more)

### Community 260 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 261 - "Implementation: U8b1 — Live token route"
Cohesion: 0.10
Nodes (19): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, Response, UUID, `private, no-store`: the body is a credential, so no cache may keep it., Baseline Failures, Commit message suggestion, Completed Steps (+11 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "load_subgroups"
Cohesion: 0.07
Nodes (28): model_validator, Self, Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, SpeechSettings, SttSettings, TtsSettings (+20 more)

### Community 264 - "feedback_score_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 265 - "Implementation: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Interview History List (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 266 - "Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.11
Nodes (19): Baseline Failures, Changes Made, Check results, Current Step, Debug Log, Deviations from Plan, Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?), Known Issues (+11 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "uuid"
Cohesion: 0.03
Nodes (61): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so… (+53 more)

### Community 270 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Goal, Non-Functional, Out of Scope (+5 more)

### Community 271 - "Posting"
Cohesion: 0.24
Nodes (16): fill_summaries(), main(), ChatModel, Path, The postings with a summary added where there was none, and one message per…, save_postings(), Posting, _posting_problems() (+8 more)

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions (+6 more)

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

### Community 295 - "Implementation Steps"
Cohesion: 0.06
Nodes (41): get_synthesizer(), Built once at startup (app lifespan); None when no Deepgram key is configured…, Attempted, What one call returned, plus how many attempts and how long it took (for the…, T, Protocol, Transcriber, Protocol (+33 more)

### Community 296 - "Feature: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Follow-up Questions (decide / write split), Goal, Non-Functional, Out of Scope (+5 more)

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.06
Nodes (27): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+19 more)

### Community 298 - "run_scenario"
Cohesion: 0.22
Nodes (8): run_scenario(), _Agent, _Mic, Stands in for the microphone: nothing is played or waited for, only counted., Speaks (is loud) once the mic has said `after` clips., test_an_agent_that_never_answers_has_no_delay(), test_an_agent_that_speaks_during_the_pause_is_early(), test_an_agent_that_waits_for_the_last_words_is_not_early()

### Community 299 - "RecordingClient"
Cohesion: 0.15
Nodes (8): fresh_limiter(), happy(), fixture, Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, Fake wall clock for the claim token and the stale takeover., recording(), RecordingClient, wall()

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
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 304 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.08
Nodes (40): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, 5. What can go wrong, anyio_backend(), _Broken, code_of() (+32 more)

### Community 309 - "interviews_feedback_service.py"
Cohesion: 0.12
Nodes (26): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, log_feedback_summary(), How one generation ended (generated, insufficient, failed) and what it cost.…, _Claim (+18 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.15
Nodes (12): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+4 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "test_reaction_pick.py"
Cohesion: 0.19
Nodes (17): LevelGroup, Reactions are warmer for people early in their career and briefer for…, pick_reaction(), Random, A predefined, neutral acknowledgement for the answer just given; never the same…, Affected Files & Patterns, test_the_rubric_anchors_five_levels_for_every_criterion_and_both_level_groups(), pick() (+9 more)

### Community 316 - "test_knowledge_ingest_cli.py"
Cohesion: 0.10
Nodes (27): main(), _parser(), ArgumentParser, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions (+19 more)

### Community 317 - "Implementation Plan: Role-Based Access Control (single JWT)"
Cohesion: 0.17
Nodes (10): Create `email` as an admin, or promote it if it exists. Safe to run repeatedly., Affected Files & Patterns, Blockers & Resolutions, Implementation Deviations (recorded during /implement), Implementation Plan: Role-Based Access Control (single JWT), Overview, Project Rules Applied, Ready to Implement (+2 more)

### Community 318 - "test_eval_runs.py"
Cohesion: 0.06
Nodes (47): _evaluation(), git_commit(), Any, CompletedProcess, Score, Run every case once, in order, as one Langfuse experiment run; whatever the run…, The short commit hash, `-dirty` when the working tree has changes, `unknown`…, What produced a run, as the strings Langfuse stores: the run explains itself… (+39 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "test_generation_eval.py"
Cohesion: 0.07
Nodes (47): Read your filled-in sheet, print how often each arm ranked first, then post…, run_ranking(), Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview Feedback and Scoring (Slice 6), Functional (+39 more)

### Community 322 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): Assumptions to verify (external system behaviour), Blockers, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "is_repeat_request"
Cohesion: 0.08
Nodes (36): Stop the line playing now and any queued behind it. True when a line was…, is_repeat_request(), _plain_words(), Lowercase, punctuation (apostrophes too) removed, single spaces: "Didn’t catch…, A short text holding a listed repeat phrase as whole words asks to hear the…, A transcript that ends with a wait phrase ("let me think") gives the words…, split_wait_phrase(), Affected Files & Patterns (+28 more)

### Community 325 - "Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.17
Nodes (11): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "Implementation Plan: UUID primary keys"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: UUID primary keys, Overview, Project Rules Applied, Ready to Implement, Requirements (no spec; derived) -> Implementation (+2 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "InvalidReplyError"
Cohesion: 0.12
Nodes (17): InvalidReplyError, load_object(), Exception, The reply as a JSON object: one optional fence around it, nothing else before…, 7. What surprised me, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions (+9 more)

### Community 330 - "ErrorResponse"
Cohesion: 0.03
Nodes (61): ErrorResponse, BaseModel, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied (+53 more)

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

### Community 335 - "build_tracer"
Cohesion: 0.11
Nodes (19): build_tracer(), On only when both keys are set. `environment` labels every trace: the caller…, Ready to Implement, Baseline Failures, Commit message suggestion, Completed Steps, Implementation: Langfuse Tracing, Known Issues (+11 more)

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - "Settings"
Cohesion: 0.05
Nodes (42): Every (path, variant) pair, variant None for a single route., App, database and auth settings. Every other group lives with its owner: the AI…, Settings, Blockers, Constraints, Edge Cases, Feature: Settings refactor (grouped, owned by their users), Functional (+34 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "test_retry_budget.py"
Cohesion: 0.13
Nodes (15): anyio_backend(), Clock, counting(), handler(), anyio, fixture, parametrize, The worst-case number of HTTP calls one logical call can make, across both… (+7 more)

### Community 341 - "LLMError"
Cohesion: 0.03
Nodes (74): BaseTransport, LLMError, Exception, Base for every provider failure. `retryable` marks faults that may pass on…, _Call, _OutOfTime, BaseException, Logger (+66 more)

### Community 344 - "Call"
Cohesion: 0.31
Nodes (9): build_clips(), Call, clock(), main(), part_a(), part_b(), part_c(), One interview: started through the API, joined as its owner, with a microphone… (+1 more)

### Community 347 - "test_context_controller.py"
Cohesion: 0.36
Nodes (10): candidate_messages(), noted(), run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer(), test_notes_never_appear_in_responses_or_logs() (+2 more)

### Community 348 - "Implementation: U3b2 — Retrieval on LangChain"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U3b2 — Retrieval on LangChain, Known Issues, Links (+5 more)

### Community 354 - "Clip"
Cohesion: 0.22
Nodes (8): Clip, The PCM of an Aura `linear16` WAV. Parsed by hand: a streamed WAV may carry a…, read_wav(), parametrize, A WAV header the way a streamed response writes it (an unknown data length)…, test_read_wav_refuses_what_it_cannot_play(), test_read_wav_takes_the_audio_even_when_the_declared_length_is_wrong(), wav()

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

### Community 365 - "Learnings: U5d — Focus the questions"
Cohesion: 0.17
Nodes (12): 6. Try it yourself, Edge Cases, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding (+4 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "interviews_retrieve.py"
Cohesion: 0.08
Nodes (24): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+16 more)

### Community 368 - "TurnDetectorTimeouts"
Cohesion: 0.22
Nodes (4): JobContext, Counts LiveKit's end-of-turn model failures. LiveKit exposes them only as…, TurnDetectorTimeouts, LogRecord

### Community 369 - "AgentAudio"
Cohesion: 0.22
Nodes (3): AgentAudio, What the agent's audio track did: when it was loud and for how long. Pure, so…, test_agent_audio_counts_only_loud_frames()

### Community 370 - "Learn: A prompt registry with Langfuse Prompt Management (U4)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (+1 more)

### Community 371 - "Feature: Langfuse Tracing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: Langfuse Tracing, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 372 - "interviews_live_service.py"
Cohesion: 0.13
Nodes (24): AgentDispatcher, Protocol, The live-voice contract features code against: a ticket to join one room, and…, What a client needs to join: the server URL, a token for one room, the room,…, A token that lets `identity` join `room` only. Raises `RoomTokenError` when it…, Ask the vendor to send the interviewer agent into `room`, and wait for the…, RoomAccess, RoomTokenIssuer (+16 more)

### Community 373 - "Setup strong-backend-mid-no-jd+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid-no-jd+resume, X, Y

### Community 374 - "Setup strong-backend-mid+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid+resume, X, Y

### Community 375 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Job URL (Slice 8b), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 376 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+6 more)

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "LLMTimeoutError"
Cohesion: 0.05
Nodes (70): NamedTuple, A structured call's outcome: the parsed object, or None with `error` saying why…, Structured, LLMRequestError, LLMTimeoutError, Other 4xx (bad key, bad request): retrying sends the same broken request again., _from_status(), _google_error() (+62 more)

### Community 380 - "Implementation: Error Handling"
Cohesion: 0.15
Nodes (12): Baseline Failures, Deviations from Plan, Implementation: Error Handling, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 381 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.43
Nodes (8): Baseline Failures, Baseline Failures, Testing Strategy, Baseline Failures, Testing Strategy, Baseline Failures, test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only(), test_a_valid_docx_gives_its_paragraphs_then_its_table()

### Community 382 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "RoomTokenError"
Cohesion: 0.29
Nodes (4): Exception, The vendor failed to build or sign a room token. The message is generic: the…, RoomTokenError, test_a_signing_failure_is_the_realtime_error_without_the_library_text()

### Community 385 - "Learn: the live call screen (U8f)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 386 - "._provider_call"
Cohesion: 0.39
Nodes (4): Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 387 - "Mic"
Cohesion: 0.38
Nodes (3): Mic, A microphone that never goes silent on the wire: waiting is done by feeding…, Feed silence until `done()` or `timeout` seconds; True when `done()` came first.

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 390 - "._hear"
Cohesion: 0.40
Nodes (4): RemoteParticipant, listen(), Self, Track

### Community 391 - "Feature: U8f — Live call screen"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8f — Live call screen, Functional, Goal, Non-Functional (+6 more)

### Community 392 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 393 - "._post"
Cohesion: 0.50
Nodes (3): Any, Response, One POST that never waits past the total budget; a non-2xx or failed request…

### Community 395 - "safe_fetch.py"
Cohesion: 0.08
Nodes (19): _decode(), FetchError, is_public_address(), BaseTransport, Exception, Fetch a web page whose address a user chose, without letting that user reach…, Header charset, else a <meta> charset, else UTF-8; never raises (bad bytes…, True only for a globally routable unicast address. (+11 more)

### Community 396 - "Feature: U8c1 — Turn-taking and timing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c1 — Turn-taking and timing, Functional, Goal, Non-Functional (+5 more)

### Community 397 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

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

### Community 406 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 407 - "failed"
Cohesion: 0.09
Nodes (28): Check, check_decision(), check_reply(), check_streamed_reply(), Rule checks for one reply. Text checks look at the parsed question, or at the…, check_reply for interviewer_v5's streamed format: the CATEGORY line, then the…, The checks on what the candidate would read, whatever the reply format., The decide reply against the case's label; the injection check reads the raw… (+20 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 410 - "realtime_livekit.py"
Cohesion: 0.12
Nodes (21): AgentDispatchError, The vendor failed to send the agent into a room. The message is generic: the…, build_agent_dispatcher(), build_room_token_issuer(), Room tokens for live voice; None unless the LiveKit URL, key and secret are all…, Sends the interviewer agent into a room on every join; None unless the LiveKit…, LiveKitAgentDispatcher, LiveKitTokenIssuer (+13 more)

### Community 411 - "Implementation: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Deviations from Plan, Implementation: Eval runs in Langfuse (scores + datasets), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 412 - "Implementation: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.07
Nodes (28): Run each sample-rate conversion a call uses once, before any call starts. On…, warm_up_resamplers(), 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+20 more)

### Community 413 - "Learn: the interviewer agent that runs a saved interview (U8b2a)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: the interviewer agent that runs a saved interview (U8b2a), Start the worker

### Community 415 - "interviews_agent_main.py"
Cohesion: 0.04
Nodes (81): AgentServer, AgentSession, AgentSessionUsage, attach_events(), on_close(), on_error(), on_participant_left(), spawn() (+73 more)

### Community 416 - "Learn: Turn-taking and timing in a live voice interview (U8c1)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Turn-taking and timing in a live voice interview (U8c1)

### Community 417 - "Implementation Plan: U8b1 — Live token route"
Cohesion: 0.18
Nodes (10): Approaches Considered, Blockers & Resolutions, Implementation Plan: U8b1 — Live token route, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 418 - "test_keyterms.py"
Cohesion: 0.47
Nodes (5): parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text()

### Community 419 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 420 - "profile_evals.py"
Cohesion: 0.11
Nodes (28): build_file(), case_scores(), CaseResult, EvalCase, load_cases(), main(), run_one(), _parser() (+20 more)

### Community 425 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 426 - "Slices in detail"
Cohesion: 0.12
Nodes (15): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, Slices in detail, The rules for this path (+7 more)

### Community 428 - "experiments"
Cohesion: 0.50
Nodes (4): case(), experiments(), fixture, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…

### Community 429 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

### Community 432 - "Learn: a ticket into one LiveKit room (U8b1 live token route)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: a ticket into one LiveKit room (U8b1 live token route)

### Community 433 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 435 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.04
Nodes (43): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Knowledge-base RAG for the question writer (Slice 8a) (+35 more)

### Community 436 - "LoggedLine"
Cohesion: 0.33
Nodes (3): LoggedLine, One JSON line of the log file, read the way older tests read a log record:…, _shown()

## Knowledge Gaps
- **1752 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1747 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3836 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **65 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `test_langchain_behaviour.py`, `LLMResult`, `PromptStore`, `interviews_rag_evals.py`, `test_generation_arms.py`, `test_feedback_turn.py`, `test_prompt_sync.py`, `test_summary_evals.py`, `interviews_constants.py`, `test_tracing_lifespan.py`, `Implementation: Eval runs in Langfuse (scores + datasets)`, `interviews_feedback_evals.py`, `test_feedback_endpoint.py`, `5. What can go wrong`, `interviews_evals.py`, `test_live_turn_service.py`, `FakeChatModel`, `RetrievalService`, `profile_evals.py`, `User`, `RecordingClient`, `experiments`, `llm`, `interviews_feedback_service.py`, `pytest`, `test_ranking_verdict.py`, `test_tracing_routes.py`, `InterviewerInputs`, `test_eval_runs.py`, `prompts_sync.py`, `test_generation_eval.py`, `Feature: Langfuse experiments for the interviews evals`, `AnswerService`, `build_tracer`, `test_chat_stream.py`, `InputCase`, `FakeProvider`, `test_decide.py`, `json`, `test_prompt_store_context.py`, `test_prompt_store.py`, `QuestionTurn`, `_Session`, `typing`, `test_feedback_evals.py`, `test_retrieval_eval.py`, `FakeLangfuse`, `run_summary`, `LLMTimeoutError`, `test_write.py`, `Implementation Steps`, `Implementation: U4 Prompt Registry`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `LLMResult`, `interviews_rag_evals.py`, `errors.py`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `interviews_constants.py`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `get_logger`, `interviews_feedback_evals.py`, `GoogleEmbedder`, `interviews_evals.py`, `FakeChatModel`, `RetrievalService`, `Implementation Steps`, `llm`, `DeepgramSynthesizer`, `test_gateway.py`, `interviews_feedback_service.py`, `FakeSynthesizer`, `interviews_report.py`, `InterviewerInputs`, `FakeEmbedder`, `test_speech.py`, `AnswerService`, `test_chat_stream.py`, `FakeProvider`, `Cuewise BE — Project Instructions`, `_Session`, `typing`, `test_stream_answer.py`, `Feature: Langfuse Tracing`, `Implementation: U3b1 Interview calls on LangChain`, `LLMTimeoutError`, `profile_reply.py`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **Why does `User` connect `User` to `PromptStore`, `Implementation: U8b1 — Live token route`, `InterviewsRepository`, `interviews_constants.py`, `uuid`, `PageParams`, `auth_header`, `Implementation Steps`, `interviews_feedback_service.py`, `CandidateProfileRow`, `require_permissions`, `decode_token`, `Implementation Plan: UUID primary keys`, `RateLimiter`, `AnswerService`, `scrub_contacts`, `interviews_feedback_controller.py`, `AuthController`, `QuestionTurn`, `_Session`, `typing`, `test_create_interview.py`, `interviews_live_service.py`, `Implementation Steps`, `interviews_job_url_service.py`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Are the 57 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 57 INFERRED edges - model-reasoned connections that need verification._
- **Are the 32 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 32 INFERRED edges - model-reasoned connections that need verification._
- **Are the 64 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 64 INFERRED edges - model-reasoned connections that need verification._
- **Are the 100 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 100 INFERRED edges - model-reasoned connections that need verification._
# Graph Report - cuewise-be  (2026-12-15)

## Corpus Check
- 805 files · ~882,773 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 14 file(s) not represented in the graph (top: .jsonl 5, (none) 4, .example 1)

## Summary
- 11529 nodes · 30485 edges · 521 communities (453 shown, 68 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 6217 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `792db09d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- test_retry.py
- FakeEmbedder
- test_interview_report.py
- test_ranking_verdict.py
- interviews_session_utils.py
- test_tracing.py
- errors.py
- speech_gateway.py
- test_summary_evals.py
- interviews_shared_dependencies.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- RetrievalService
- test_deepgram.py
- test_realtime_livekit.py
- check_layers
- test_safe_fetch.py
- interviews_rag_evals.py
- Implementation Steps
- cuewise-be
- profile_service.py
- 5. What can go wrong
- test_feedback_endpoint.py
- Feature: Layered Modules (route -> controller -> service -> repository)
- decode_token
- CaseResult
- InterviewsRepository
- User
- FakeChatModel
- Implementation: U8c3 — Fallback to the old voice flow
- test_format_parts_evals.py
- test_profile_eval_metrics.py
- Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- test_live_turn_service.py
- fakes_clients.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- run_scenario
- Blind ranking
- test_speech.py
- test_transcribe.py
- test_config.py
- Question type sheet
- 4. How it works
- Implementation Plan: U5d — Focus the questions
- test_context_strategies.py
- test_guards.py
- score_case
- test_start_llm.py
- test_job_url.py
- Slices in detail
- interviews_report.py
- Question type sheet
- test_feedback_turn.py
- Level
- Question type sheet
- Rules
- prompts_sync.py
- InterviewFeedback
- test_retrieval_service.py
- test_feedback_contract.py
- test_profile_routes.py
- test_retrieval_case_set.py
- test_live_summary.py
- auth_dependencies.py
- test_job_url_utils.py
- main
- test_chat_stream.py
- test_live_token.py
- InputCase
- Implementation: Résumé upload and candidate profile (Slice 8c)
- run_format_parts
- test_feedback_evals.py
- ErrorResponse
- interviews_feedback_service.py
- FakeProvider
- test_evals.py
- Slices in detail
- topic_order_verdicts
- test_follow_ups.py
- Feature: SSE Streaming of the Interview Turn (Slice 4)
- ContextManager
- test_agent_call.py
- Embedder
- test_prompt_store.py
- score_json
- Cuewise BE — Project Instructions
- test_settings_base.py
- Langfuse Observability
- test_stream_turn.py
- Implementation: U8f — Live call screen
- Completed Steps
- load_registry
- InterviewCall
- check_prompts
- test_format_parts_context.py
- test_profile_read_resume.py
- Question type sheet
- QuestionType
- test_create_interview.py
- Implementation: Follow-up Questions (decide / write split)
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- run_cases
- test_answer_stream.py
- Learn: marking format parts (AF0 spike)
- Langfuse
- Implementation: Live call in the interview room's UI
- ReferenceNote
- Implementation: U5d — Focus the questions
- The fundamentals
- Langfuse Implementation Notes
- Question type sheet
- main
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- failed
- main.py
- test_chat_chain.py
- Implementation: AI module restructure
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Implementation: C2 — Custom Interviewer page
- build_context_manager
- Judge Calibration
- profile_resume_utils.py
- profile_reply.py
- Blind ranking
- get_logger
- Prompt Engineering
- test_live_caller.py
- Langfuse Implementation Notes
- interviews_knowledge_utils.py
- Implementation Plan: Start an Interview (backend)
- Feature: Context Management for the Interview LLM Calls
- Implementation: T1 — Time-based interviews
- Langfuse v4 project migration
- Judge Calibration
- Web
- Implementation: Langfuse experiments for the interviews evals
- Prompt Engineering
- test_write.py
- interviews_retrieve.py
- Implementation: Agentic Workflow v2
- Implementation: U8a — LiveKit spike
- test_start_reference_notes.py
- profile_resume_files.py
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- .routes
- interviews_job_url_utils.py
- Implementation: Three New Interview Roles (designer, qa, devops)
- Implementation Plan: U8c3 — Fallback to the old voice flow
- Feature: U8c3 — Fallback to the old voice flow
- interviews_agent_call.py
- test_profile_evals.py
- Implementation: LLM as the Interviewer (it asks the questions)
- exception_handlers.py
- test_custom_interview.py
- FakeClient
- Implementation: U8b2b — Repeat, finish on feedback, measure
- interviews_knowledge_ingest.py
- RetryPolicy
- FakeSpeaker
- Blind ranking
- scrub_contacts
- Feature: U1 structlog (structured JSON logs)
- live_caller.py
- summarize_job_description
- Tracer
- Feature: AF0 — Spike: marking format parts
- ChatTrace
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: U8c1 — Turn-taking and timing
- test_prompt_sync.py
- to_llm_error
- test_turn_budget.py
- Platform and DevOps practice
- quote_problem
- Implementation: Context Management for the Interview LLM Calls
- test_transcript.py
- users_utils.py
- Implementation Plan: Live call in the interview room's UI
- Feature: U8c2 — Barge-in
- .with_structured_output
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
- interviews/conftest.py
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
- Implementation Plan: U8b2a — The agent runs a saved interview
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Call
- Feature: Live call in the interview room's UI
- Feature: U5n — Make the notes help
- .validate
- test_note_rubric_warnings.py
- Feature: AI module restructure (`app/ai/` by capability)
- test_layers.py
- Feature: Job URL (Slice 8b)
- Implementation: U3a LangChain foundation + first chains
- test_posting_summaries.py
- InterviewerInputs
- InterviewQuestion
- Learn: Résumé-aware interview (Slice 8d)
- feedback_score_v1.md
- test_type_evals.py
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- split_wait_phrase
- Feature: T1 — Time-based interviews
- run
- Implementation: Start an Interview (backend)
- test_ai_config.py
- Learn: Agentic workflow patterns (reflection, tool use, bounded autonomy)
- Implementation Plan: Agentic Workflow v2
- interviewer_v2.md
- interviewer_v3.md
- Blind ranking
- Langfuse Observability
- interviewer_v4.md
- Implementation Plan: C2 — Custom Interviewer page
- interviewer_v5.md
- interviews_answer_service.py
- Role
- Implementation Plan: U4 Prompt Registry
- Implementation: Prompt Registry
- RecordingClient
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- LiveAgentSettings
- Implementation: U3b1 Interview calls on LangChain
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- test_question_types.py
- interviewer_v7_json.md
- fake_reply
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- test_chat_factory.py
- Feature: U5d — Focus the questions
- Implementation: Settings refactor (grouped, owned by their users)
- Implementation Steps
- job_description_summary_v1.md
- job_description_summary_v2.md
- test_generation_eval.py
- Feature: Langfuse experiments for the interviews evals
- Feature: LLM as the Interviewer (it asks the questions)
- test_format_parts.py
- parse_profile_reply
- Setup complete-behavioral-junior+resume
- test_start_with_profile.py
- Setup long-job-description-frontend-junior
- RetrievalCase
- group_verdicts
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- EmbeddingKind
- Implementation Plan: Job URL (Slice 8b)
- InterviewSession
- Setup neither-devops-mid
- Setup notes-designer-mid
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- AgentAudio
- How to evaluate an AI feature: from the command to the fix
- LiveTurnService
- Learn: the fallback to the old voice flow (U8c3)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Implementation: Split interviews_dependencies.py by responsibility
- Setup strong-backend-mid
- GoogleEmbedder
- bind_log_context
- Mic
- Clip
- Interview Modes Roadmap (Cuewise)
- Implementation Plan: U8b1 — Live token route
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- Langfuse
- interviewer_v10.md
- interviewer_v9.md
- retrieval_run_scores
- Learn: Turn-taking and timing in a live voice interview (U8c1)
- test_get_interview.py
- test_answer_llm.py
- U5n: notes per input case vs the notes-on baseline
- ._provider_call
- Learn: the live call screen (U8f)
- hint_for
- tests/conftest.py
- U5d: topic order per input case vs U5n's shipped prompts
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- LLMServerError
- Learnings: U5d — Focus the questions
- Feature: U8b2a — The agent runs a saved interview
- prompt_registry
- uuid
- SafeFetcher
- build_live_stt
- Implementation: C3 — Feedback on custom interviews
- env_names
- U0 baselines
- build_tracer
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)
- Feature: C3 — Feedback on custom interviews
- interviewer_v13_json.md
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- interviews_live_summary.py
- test_log_context.py
- Question type sheet
- test_answer_with_profile.py
- .stream
- interviews_agent_main.py
- Project
- llm
- build_usage_report
- NamedTuple
- Band
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- Learnings: U5n — Make the notes help
- Question type sheet
- Learn: one room UI for Join now and Join live
- Question type sheet
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- Learn: Context management (what to send, and what it costs)
- url
- interviews_context.py
- Question type sheet
- InterviewType
- AI Engineering Upgrade Path (Cuewise)
- test_speech_contracts.py
- JobRole
- total
- Implementation Plan: U8c1 — Turn-taking and timing
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- pick_reaction
- Langfuse CI/CD
- _print_profile_summary
- Feature: AF1 — Question types and the planned mix
- Feature: Résumé-aware interview (Slice 8d)
- Implementation: Résumé-aware interview (Slice 8d)
- livekit_protocol_room
- Implementation: U8c2 — Barge-in
- Implementation Plan: C3 — Feedback on custom interviews
- format_parts_v1.md
- build_embedder
- _RoutedChatModel
- Learn: Résumé upload and the candidate profile (Slice 8c)
- profile_extract_v1.md
- Learn: Layered architecture (route -> controller -> service -> repository)
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- Langfuse CI/CD
- Implementation: U2 — One tenacity retry policy for the AI call layer
- raise_for_status
- pytest
- test_tracing_lifespan.py
- plan_questions
- Round 1 (prompts v14-v16)
- test_job_description_summary.py
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- Learn: feedback for custom interviews (C3)
- Implementation: U3b2 — Retrieval on LangChain
- C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline
- Learn: counting barge-in (a candidate cutting a question short)
- test_reaction_pick.py
- feedback_score_v3.md
- feedback_write_v2.md
- Implementation Plan: AF1 — Question types and the planned mix
- AiSettings
- test_tracing_routes.py
- Criterion
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- Question type sheet
- CandidateProfile
- Question type sheet
- Question type sheet
- Question type sheet
- Implementation Plan: Langfuse Tracing
- Learn: Calling an LLM safely (Slice 1, interviewer reaction)
- Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)
- InterviewMessage
- Implementation Plan: U3b2 — Retrieval on LangChain
- Learn: Splitting the interviews dependency wiring
- _arm_plan
- variety_summary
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
- Learn: Knowledge-base RAG for the question writer (Slice 8a)
- Learn: Langfuse experiments for the interviews evals
- ArmInterview
- Question type sheet
- U2 (tenacity) vs. the U0 baseline
- U3b2 (retrieval on LangChain) vs. the baseline
- async_attempt
- experiments
- main
- U3a (LangChain foundation) vs. the baselines
- Findings
- Clock
- fields
- sortable
- Clock
- answered
- test_a_sorted_page_costs_the_same_queries_whatever_its_size
- lf

## God Nodes (most connected - your core abstractions)
1. `FakeChatModel` - 200 edges
2. `Tracer` - 197 edges
3. `FakeProvider` - 156 edges
4. `LLMError` - 147 edges
5. `JobRole` - 147 edges
6. `User` - 146 edges
7. `LLMResult` - 135 edges
8. `Level` - 126 edges
9. `Question type sheet` - 126 edges
10. `InterviewType` - 120 edges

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

## Communities (521 total, 68 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.05
Nodes (60): ChatGoogleGenerativeAI, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+52 more)

### Community 1 - "test_retry.py"
Cohesion: 0.22
Nodes (29): anyio_lowlevel, 5. What can go wrong, anyio_backend(), Clock, make_policy(), anyio, fixture, Run an attempt through the policy's sync `call` or its async `acall`: both must… (+21 more)

### Community 2 - "FakeEmbedder"
Cohesion: 0.07
Nodes (69): KnowledgeRepository, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, parse_arms(), Every setup written once per selected arm (A no notes, B filter notes, C vector…, `--arms`: comma-separated arm letters (any case), at least two (a ranking…, run_generation(), FakeEmbedder (+61 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.10
Nodes (65): analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http(), emit_start(), html_for() (+57 more)

### Community 4 - "test_ranking_verdict.py"
Cohesion: 0.26
Nodes (17): ranking_verdict(), Do the notes help? Shown only when the notes arm (C) was ranked first in…, firsts(), ids(), parametrize, The blind ranking's verdict (U5a, seam S3): the notes arm (C) wins only when it…, `a` setups of the group with A first, then `notes` with the notes arm first., report() (+9 more)

### Community 5 - "interviews_session_utils.py"
Cohesion: 0.10
Nodes (24): NotFoundError, Response, UUID, The interview voice adapter, HTTP side: request -> VoiceService, domain result…, The clip with the media type the synthesizer reported, never a hardcoded one.…, VoiceController, get_voice_controller(), get_voice_service() (+16 more)

### Community 6 - "test_tracing.py"
Cohesion: 0.04
Nodes (31): Architecture & Design, Blockers & Resolutions, Implementation Plan: AF0 — Spike: marking format parts, Overview, Plan Review, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation (+23 more)

### Community 7 - "errors.py"
Cohesion: 0.08
Nodes (51): AppError, BadRequestError, ConflictError, ErrorBody, InvalidCredentialsError, JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError (+43 more)

### Community 8 - "speech_gateway.py"
Cohesion: 0.11
Nodes (32): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, _cause() (+24 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (48): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+40 more)

### Community 10 - "interviews_shared_dependencies.py"
Cohesion: 0.07
Nodes (50): get_tracer(), Built once at startup (app lifespan); a disabled tracer when the lifespan…, RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., get_db(), get_answer_controller(), get_answer_service(), ChatModel (+42 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.16
Nodes (26): history(), ids_of(), parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Start `n` interviews in a row; returns their ids newest first (each start…, started_ids(), test_a_column_sorts_by_its_stored_value_with_ties_newest_first(), test_a_page_costs_the_same_queries_whatever_its_size() (+18 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "RetrievalService"
Cohesion: 0.04
Nodes (58): EligibleChunk, NamedTuple, The k eligible chunks embedded with `model` that are most similar to the query,…, The notes stored for this interview at start, rank order; none for interviews…, NamedTuple, UUID, `profile_query` is the candidate profile's short items (only for an interview…, Retrieval (+50 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.10
Nodes (40): anyio_backend(), audio(), listen_body(), make_synthesizer(), _make(), make_transcriber(), _make(), handler() (+32 more)

### Community 16 - "test_realtime_livekit.py"
Cohesion: 0.07
Nodes (38): build_agent_dispatcher(), build_room_token_issuer(), Room tokens for live voice; None unless the LiveKit URL, key and secret are all…, Sends the interviewer agent into a room on every join; None unless the LiveKit…, LiveKitAgentDispatcher, LiveKitTokenIssuer, LiveKit room tokens, signed locally (no network call). The grant is the least a…, Asks LiveKit to send the named agent into a room (explicit dispatch). A token's… (+30 more)

### Community 17 - "check_layers"
Cohesion: 0.12
Nodes (15): Blockers & Resolutions, Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+7 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.12
Nodes (42): Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request, Response (+34 more)

### Community 19 - "interviews_rag_evals.py"
Cohesion: 0.03
Nodes (159): anyio, anyio_from_thread, EmbeddingSizeError, The embedding contract features code against, separate from the chat model. An…, A vector of another length than configured. Vectors of different sizes can't be…, Response, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which… (+151 more)

### Community 20 - "Implementation Steps"
Cohesion: 0.06
Nodes (52): _google_chat_model(), BaseChatModel, Attempted, What one call returned, plus how many attempts and how long it took (for the…, _DeepgramAdapter, T, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer() (+44 more)

### Community 26 - "profile_service.py"
Cohesion: 0.05
Nodes (57): ProfileExtractionFailedError, ProfileNotFoundError, Over the byte, page or unzipped-size limit of a résumé upload., Not a PDF or a Word document by its content (the file name is never trusted)., Encrypted, corrupt, scanned, too little text, or no usable profile in it., The model gave no valid profile after the retry, timed out, or the provider…, ResumeTooLargeError, ResumeUnreadableError (+49 more)

### Community 27 - "5. What can go wrong"
Cohesion: 0.13
Nodes (24): 5. What can go wrong, _import_ai_config(), CompletedProcess, Path, Import the module in a clean process from a directory with no .env (a…, test_ai_settings_load_when_the_module_is_imported(), test_an_invalid_llm_environment_fails_the_import_with_the_same_message(), test_the_os_environment_wins_over_the_env_file() (+16 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.14
Nodes (47): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, Known Issues, assert_no_pasted_text(), custom_interview(), interview(), post(), parametrize (+39 more)

### Community 29 - "Feature: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Feature: Layered Modules (route -> controller -> service -> repository), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 30 - "decode_token"
Cohesion: 0.09
Nodes (34): TokenInvalidError, create_token(), decode_token(), Any, UUID, Testing Strategy, Affected Files & Patterns, Architecture & Design (+26 more)

### Community 31 - "CaseResult"
Cohesion: 0.11
Nodes (33): _action_and_gap(), _add_usage(), _case_inputs(), CaseResult, EvalCase, hints_for(), _print_case(), BaseModel (+25 more)

### Community 32 - "InterviewsRepository"
Cohesion: 0.07
Nodes (20): InterviewsRepository, Any, datetime, UUID, Reload rows a commit expired, so reading their fields later needs no database…, A question of this session the candidate has already seen (`position <=…, An interviewer reaction of this session; None for a candidate answer or another…, Any user's session, by id: for the report script only (the API always goes… (+12 more)

### Community 33 - "User"
Cohesion: 0.10
Nodes (52): alias, AnswerControllerDep, Permission, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), User, UUID, A user by id, for callers that already hold a verified id (the live agent: the… (+44 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.10
Nodes (43): 5. What can go wrong, call(), parametrize, switches(), test_a_transport_error_hands_the_call_to_the_next_provider(), test_the_next_provider_gets_only_the_time_left(), test_the_provider_that_answered_is_in_the_result_and_the_trace(), Any (+35 more)

### Community 35 - "Implementation: U8c3 — Fallback to the old voice flow"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8c3 — Fallback to the old voice flow, Known Issues, Links (+7 more)

### Community 36 - "test_format_parts_evals.py"
Cohesion: 0.12
Nodes (41): Branch, load_format_parts_cases(), pick_branch(), _print_summary(), Path, StrEnum, The rule on the cautious number: each metric is the worst of the repeats,…, RepeatSummary (+33 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.08
Nodes (51): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+43 more)

### Community 38 - "Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.17
Nodes (11): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 39 - "test_live_turn_service.py"
Cohesion: 0.10
Nodes (49): Acknowledge, CallRefused, QuestionMoved, The question was answered elsewhere (a lost race): the current question, or the…, The agent can't run this room. `reason`: `bad_room`, `not_found` or…, Spoken at once when an answer is submitted; never saved., The turn is saved: the saved reaction and the next question, or on completion…, SpeakAfterSave (+41 more)

### Community 40 - "fakes_clients.py"
Cohesion: 0.05
Nodes (62): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_agent_dispatcher(), get_room_token_issuer(), get_transcriber(), Request, Request dependencies for the AI services every feature shares, built once at…, Built once at startup (app lifespan); None when no Deepgram key is configured… (+54 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "run_scenario"
Cohesion: 0.22
Nodes (8): run_scenario(), _Agent, _Mic, Stands in for the microphone: nothing is played or waited for, only counted., Speaks (is loud) once the mic has said `after` clips., test_an_agent_that_never_answers_has_no_delay(), test_an_agent_that_speaks_during_the_pause_is_early(), test_an_agent_that_waits_for_the_last_words_is_not_early()

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "test_speech.py"
Cohesion: 0.06
Nodes (35): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+27 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.11
Nodes (16): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_125_s_or_an_unreported_duration_is_accepted(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415() (+8 more)

### Community 47 - "test_config.py"
Cohesion: 0.14
Nodes (20): Acceptance criteria trace, Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, sys, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings() (+12 more)

### Community 48 - "Question type sheet"
Cohesion: 0.02
Nodes (126): q1, q10, q100, q101, q102, q103, q104, q105 (+118 more)

### Community 49 - "4. How it works"
Cohesion: 0.11
Nodes (20): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+12 more)

### Community 50 - "Implementation Plan: U5d — Focus the questions"
Cohesion: 0.17
Nodes (11): Approaches Considered, Blockers & Resolutions, Implementation Plan: U5d — Focus the questions, Moved to PM1 (post-MVP; not part of U5d), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.06
Nodes (82): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open (+74 more)

### Community 52 - "test_guards.py"
Cohesion: 0.13
Nodes (19): CurrentUserDep, admin_role(), _assert_401(), authenticated(), parametrize, test_bad_tokens_are_token_invalid(), test_expired_token_is_token_expired(), test_forged_admin_claim_does_not_grant_access() (+11 more)

### Community 53 - "score_case"
Cohesion: 0.13
Nodes (25): CaseScore, verdict(), _print_verdict(), NamedTuple, Required parts count toward agreement; optional ones are only reported. Tokens…, score_case(), _share(), summarize_repeat() (+17 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.07
Nodes (38): 1. The plan helper, Baseline Failures, Changes Made, Commit suggestions, Current Step, Debug Log, Deviations from Plan, Implementation: AF1 — Question types and the planned mix (+30 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.14
Nodes (37): 5. What can go wrong, fail(), error(), import_url(), _post(), long_posting(), page(), paste() (+29 more)

### Community 56 - "Slices in detail"
Cohesion: 0.12
Nodes (16): AF0: Spike: marking format parts, AF1: Question types and the planned mix, AF2: Rubric v2 and follow-up gaps per type, AF3: Format breakdown in feedback, AF4: Drill mode, AF4a: Drill in the backend, AF4b: Drill page, AFP1: Drill in the live call (+8 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.06
Nodes (85): group_requests(), The events of each request, oldest request first (the id is on every line of…, analyze_interview(), analyze_rollup(), _answer_growth(), _avg(), Bundle, _call_table() (+77 more)

### Community 58 - "Question type sheet"
Cohesion: 0.02
Nodes (116): q1, q10, q100, q101, q102, q103, q104, q105 (+108 more)

### Community 59 - "test_feedback_turn.py"
Cohesion: 0.15
Nodes (31): assert_redacted(), Clock, generations(), generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, A chat model with the tracer riding on it as the factory attaches it, over a…, score() (+23 more)

### Community 60 - "Level"
Cohesion: 0.07
Nodes (54): Level, _non_negative_seconds(), _parser(), _positive(), ArgumentParser, build_sheet(), competencies_of(), distractor_outranks() (+46 more)

### Community 61 - "Question type sheet"
Cohesion: 0.04
Nodes (47): q1, q10, q11, q12, q13, q14, q15, q16 (+39 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.09
Nodes (28): PromptEntry, PromptRegistry, PromptSource, check(), promote(), push(), Any, Exception (+20 more)

### Community 64 - "InterviewFeedback"
Cohesion: 0.33
Nodes (5): InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, The first claim of an interview's feedback. False when another request inserted…, test_a_fresh_generating_row_answers_409(), test_the_feedback_row_is_deleted_with_its_interview()

### Community 65 - "test_retrieval_service.py"
Cohesion: 0.11
Nodes (48): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, NamedTuple, competencies(), embedder_for(), RetrievalService.retrieve with the candidate profile's query (resume-aware-… (+40 more)

### Community 66 - "test_feedback_contract.py"
Cohesion: 0.07
Nodes (52): parse_score_reply(), The score call's closed JSON, checked against the interview it scored. Raises…, Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Failures (+44 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.19
Nodes (37): case_set_problems(), _is_short_items(), What is wrong with the labelled set, one message each (empty = fine). With…, 5. What can go wrong, case(), cells(), full_set(), hard_negatives() (+29 more)

### Community 69 - "test_live_summary.py"
Cohesion: 0.22
Nodes (24): Plain text, like U8a's summary: one `p50 / p90` row per stage, so the two runs…, render(), log_line(), The live run summary (U8b2b Step 5). Seam: `summarize_live(events)` over parsed…, One answer turn with every stage field; each stage is 100 ms unless overridden., summary(), test_a_call_logged_before_the_counts_existed_adds_zeros(), test_a_completed_turn_is_kept_and_marked() (+16 more)

### Community 70 - "auth_dependencies.py"
Cohesion: 0.04
Nodes (78): ForbiddenError, hash_password(), verify_password(), permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role, AuthController (+70 more)

### Community 71 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (41): extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, How many different job-ad terms the text contains; repeats count once., At most `limit` characters, cut at the last whitespace so no word is split;… (+33 more)

### Community 72 - "main"
Cohesion: 0.17
Nodes (17): html_target(), main(), Path, UUID, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order., read_log_lines(), add_session() (+9 more)

### Community 73 - "test_chat_stream.py"
Cohesion: 0.10
Nodes (37): 1. Why it exists, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Still open, Learn: the interview calls on LangChain (U3b1), _collect(), AIMessageChunk (+29 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.08
Nodes (25): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+17 more)

### Community 75 - "InputCase"
Cohesion: 0.07
Nodes (35): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, `top_k_by_input` is how many notes each input case gets (0 = none; default the…, GroupedSetup, load_generation_profiles(), load_grouped_setups(), load_profile_eval_data(), _print_presumption_flags() (+27 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "run_format_parts"
Cohesion: 0.14
Nodes (21): wait(), CaseRun, _dataset_item(), format_parts_run_scores(), format_parts_scores_for(), FormatPartsCase, _passed(), _print_case() (+13 more)

### Community 78 - "test_feedback_evals.py"
Cohesion: 0.06
Nodes (71): check_feedback(), criterion_spread(), feedback_dataset_items(), feedback_scores_for(), feedback_trace_output(), FeedbackCaseResult, level_gap_check(), load_feedback_cases() (+63 more)

### Community 79 - "ErrorResponse"
Cohesion: 0.04
Nodes (54): ErrorResponse, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied, Ready to Implement (+46 more)

### Community 80 - "interviews_feedback_service.py"
Cohesion: 0.04
Nodes (95): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, assess_evidence(), build_threads(), _check_lengths() (+87 more)

### Community 81 - "FakeProvider"
Cohesion: 0.11
Nodes (43): FakeProvider, console_number(), long_case(), main(), noted(), reply(), run_case(), run_task() (+35 more)

### Community 82 - "test_evals.py"
Cohesion: 0.11
Nodes (51): LLMRequestError, Other 4xx (bad key, bad request): retrying sends the same broken request again., load_cases(), Path, 5. What can go wrong, Deviations from Plan, decision(), hints_of() (+43 more)

### Community 83 - "Slices in detail"
Cohesion: 0.09
Nodes (21): AI Engineering Learning Path (Cuewise), Build order: "Chat with the interviewer", Build order: scoring, retrieval and tools, How to make it stick, Later stages (after the core is solid), `learnings.md` template (tutorial style), Progress, Slice 10: Provider fallback chain (+13 more)

### Community 84 - "topic_order_verdicts"
Cohesion: 0.21
Nodes (16): U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), parametrize, ranked(), U5d: which input cases keep the topic-order prompt, from the blind ranking of…, group -> (setups O is first in, setups S is first in); returns (firsts, groups)., test_a_resume_case_that_is_behind_blocks_the_shared_prompt_even_if_the_pool_is_won(), test_a_tie_or_a_loss_keeps_the_shipped_prompt() (+8 more)

### Community 85 - "test_follow_ups.py"
Cohesion: 0.14
Nodes (25): question_count_for_minutes(), Main questions that fit `minutes` at `rate` minutes each (a main question and…, Deviations from Plan, answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows() (+17 more)

### Community 86 - "Feature: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: SSE Streaming of the Interview Turn (Slice 4), Goal, Non-Functional, Out of Scope (+3 more)

### Community 87 - "ContextManager"
Cohesion: 0.04
Nodes (119): ContextManager, ContextReport, ContextTooLargeError, estimate_tokens(), _log(), Any, Exception, Protocol (+111 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.05
Nodes (87): 5. What can go wrong, 5. What can go wrong, 7. What surprised me, Let every ready task run (a few loop turns), so a test sees the effect of the…, settle(), parametrize, `InterviewCall`: the live agent's rules, with fake ports and a hand-advanced…, The candidate's text reaches the call `after` seconds after the last question… (+79 more)

### Community 89 - "Embedder"
Cohesion: 0.09
Nodes (21): Embedder, Protocol, 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding, Slice 8: Embeddings and RAG (split into 8a to 8e) (+13 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.13
Nodes (33): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version. (+25 more)

### Community 91 - "score_json"
Cohesion: 0.14
Nodes (21): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 8. Check your understanding, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback), happy() (+13 more)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 93 - "test_settings_base.py"
Cohesion: 0.07
Nodes (50): LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., check_env_file(), load_subgroups(), Any, BaseModel (+42 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "test_stream_turn.py"
Cohesion: 0.12
Nodes (42): ActionKnown, The turn's final action, sent only once nothing can change it (a follow-up only…, Settled, What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, One streamed-turn event as the dict sse-starlette encodes: the event name, and…, The controller's events as SSE frames. Closing this (a client that left) closes…, sse_frame() (+34 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "Completed Steps"
Cohesion: 0.13
Nodes (37): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, _embed(), ingest_corpus(), IngestCounts, IngestError, Exception, NamedTuple (+29 more)

### Community 98 - "load_registry"
Cohesion: 0.11
Nodes (32): load_registry(), Path, StrEnum, _read(), Status, hashlib, _entry(), ok() (+24 more)

### Community 99 - "InterviewCall"
Cohesion: 0.06
Nodes (48): InterviewCall, VoiceEvent, The opening line, then the question as saved. Both can be spoken over; only…, A final transcript of the candidate's speech (`speech_ended_at`: when it ended,…, While the candidate is speaking the timer waits, so a long answer is never cut…, Numbers for the call's usage line, never what was said: wait phrases heard,…, The candidate left: gathered speech is dropped; a turn already submitted is…, A turn already submitted is given `turn_drain_seconds` to finish saving before… (+40 more)

### Community 100 - "check_prompts"
Cohesion: 0.09
Nodes (37): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 2. What it is (+29 more)

### Community 101 - "test_format_parts_context.py"
Cohesion: 0.39
Nodes (7): Check results, build(), parametrize, test_a_fake_closing_tag_in_the_answer_is_neutralized(), test_a_pinned_version_is_the_one_sent(), test_the_question_and_the_answer_are_sent_as_fenced_data_after_the_instructions(), test_the_system_prompt_lists_the_parts_of_the_questions_type_and_no_other()

### Community 102 - "test_profile_read_resume.py"
Cohesion: 0.15
Nodes (35): make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), _clean(), NamedTuple, _read_docx(), _read_pdf(), read_resume() (+27 more)

### Community 103 - "Question type sheet"
Cohesion: 0.05
Nodes (43): q1, q10, q11, q12, q13, q14, q15, q16 (+35 more)

### Community 104 - "QuestionType"
Cohesion: 0.26
Nodes (22): parse_format_parts_reply(), PartMark, NamedTuple, FormatPart, StrEnum, QuestionType, True or False as labelled; None for an optional part left unlabelled., mark_of() (+14 more)

### Community 105 - "test_create_interview.py"
Cohesion: 0.10
Nodes (29): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+21 more)

### Community 106 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.05
Nodes (49): Call, _int(), _json_event(), LogEvent, parse_log(), NamedTuple, Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).… (+41 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+6 more)

### Community 110 - "run_cases"
Cohesion: 0.07
Nodes (49): _evaluation(), git_commit(), notes_fingerprint(), pacer(), Any, CompletedProcess, Score, What every eval task moved onto Langfuse experiments shares (langfuse-… (+41 more)

### Community 111 - "test_answer_stream.py"
Cohesion: 0.05
Nodes (48): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+40 more)

### Community 112 - "Learn: marking format parts (AF0 spike)"
Cohesion: 0.11
Nodes (17): AF0: can the model mark format parts? Results, Cost, Results per repeat, Setup, The stop rule, What it means for AF3, What was not done, Where the model and the labels disagree (+9 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Implementation: Live call in the interview room's UI"
Cohesion: 0.11
Nodes (18): Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Live call in the interview room's UI (+10 more)

### Community 115 - "ReferenceNote"
Cohesion: 0.10
Nodes (32): merge_note_rankings(), A note an interview was given: what the question writer sees (competency and…, The quota merge: job-description notes first, then at most `profile_slots`…, ReferenceNote, The interview's reference notes, fenced as data like the job description, most…, reference_notes_block(), UUID, The user's stored profile for an interview prompt, read live (never copied onto… (+24 more)

### Community 116 - "Implementation: U5d — Focus the questions"
Cohesion: 0.14
Nodes (13): 4 (done) → waiting for the maintainer, Baseline Failures, Current Step, Debug Log, Implementation: U5d — Focus the questions, Known Issues, Links, Open Questions (+5 more)

### Community 117 - "The fundamentals"
Cohesion: 0.13
Nodes (15): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+7 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "Question type sheet"
Cohesion: 0.05
Nodes (43): q1, q10, q11, q12, q13, q14, q15, q16 (+35 more)

### Community 120 - "main"
Cohesion: 0.06
Nodes (62): final_line(), The console's last line: which Langfuse runs to open, or why nothing was…, Local time, as the Langfuse list shows the run's start: the name and the…, run_stamp(), ExperimentRun, NamedTuple, Run `task` once per item as one Langfuse experiment run (a dataset run the UI…, What a recorded experiment run left behind: its name and link, and the trace of… (+54 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.15
Nodes (27): embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small…, 15 cases with the kinds the label rules require: most expect API design first;… (+19 more)

### Community 124 - "failed"
Cohesion: 0.06
Nodes (39): Check, check_decision(), check_reply(), check_streamed_reply(), pause_for(), Rule checks for one reply. Text checks look at the parsed question, or at the…, check_reply for interviewer_v5's streamed format: the CATEGORY line, then the…, The checks on what the candidate would read, whatever the reply format. (+31 more)

### Community 125 - "main.py"
Cohesion: 0.07
Nodes (27): Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, health_check(), known_env_names(), Every variable some settings group reads: core, AI and the interviews feedback…, ASGIApp, Architecture & Design, os (+19 more)

### Community 126 - "test_chat_chain.py"
Cohesion: 0.09
Nodes (30): as_chain(), ChatChain, BaseChatModel, Ordered `(provider name, chat model)` pairs; the first is the primary., A bare chat model (tests, a single provider) is a chain of one., 2. Building the model: `ai/llm/llm_factory.py`, `ai/llm/llm_chain.py`: the provider chain, chain() (+22 more)

### Community 127 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "Implementation: C2 — Custom Interviewer page"
Cohesion: 0.10
Nodes (19): Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: C2 — Custom Interviewer page (+11 more)

### Community 131 - "build_context_manager"
Cohesion: 0.06
Nodes (51): build_context_manager(), A main-question write that carries the interview's own data: reference notes…, How many notes and whether the profile went into this write (numbers only, for…, `prompts` maps a strategy name to a prompt version (the eval runner's --prompt,…, SummaryInputs, WithInterviewData, Data, What an interviewer write carries beyond the job description; it picks the… (+43 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.13
Nodes (28): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship(), _hex_lightness() (+20 more)

### Community 134 - "profile_reply.py"
Cohesion: 0.06
Nodes (50): NamedTuple, What one summary call gave: the usable summary (None when it can't replace the…, SummaryOutcome, build_messages(), extract_profile(), Extraction, ExtractionFailedError, ChatModel (+42 more)

### Community 135 - "Blind ranking"
Cohesion: 0.05
Nodes (37): Blind ranking, Setup complete-behavioral-junior, Setup long-job-description-frontend-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid (+29 more)

### Community 136 - "get_logger"
Cohesion: 0.08
Nodes (29): get_logger(), Logger, AsyncBaseTransport, 5. What can go wrong, fastapi_responses, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on…, test_a_key_that_only_contains_a_sensitive_word_is_kept() (+21 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "test_live_caller.py"
Cohesion: 0.16
Nodes (12): struct, nearest_rank(), Result, anyio_backend(), fixture, The parts of the scripted caller (live_caller.py) that need no room: the WAV…, Every reading is later than the one before, so "before" and "after" never tie., test_every_pause_is_in_range_and_a_pause_answer_has_no_wait_phrase() (+4 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "interviews_knowledge_utils.py"
Cohesion: 0.07
Nodes (56): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, cosine_similarity(), _hash(), _listed() (+48 more)

### Community 142 - "Implementation Plan: Start an Interview (backend)"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Implementation Plan: Start an Interview (backend), Module Structure & Layer Rules, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 143 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 144 - "Implementation: T1 — Time-based interviews"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Implementation: T1 — Time-based interviews, Known Issues, Links, Open Questions (+6 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "Web"
Cohesion: 0.20
Nodes (5): fixture, Request, Response, The outside world of a test: which names resolve where, what each host serves,…, Web

### Community 148 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.17
Nodes (11): 13. Phase 2 real runs (yours), Baseline Failures, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+3 more)

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "test_write.py"
Cohesion: 0.29
Nodes (17): call_lines(), inputs(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category() (+9 more)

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

### Community 156 - "profile_resume_files.py"
Cohesion: 0.11
Nodes (32): build_file(), The case as the file a candidate would upload. Hidden lines are white (PDF) or…, _content(), _escape(), _fill(), Image, make_pdf(), plain_zip() (+24 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - ".routes"
Cohesion: 0.12
Nodes (17): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+9 more)

### Community 160 - "interviews_job_url_utils.py"
Cohesion: 0.14
Nodes (16): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+8 more)

### Community 161 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 162 - "Implementation Plan: U8c3 — Fallback to the old voice flow"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8c3 — Fallback to the old voice flow, Implementation Steps, Overview, Plan Review (+5 more)

### Community 163 - "Feature: U8c3 — Fallback to the old voice flow"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c3 — Fallback to the old voice flow, Functional, Goal, Non-Functional (+7 more)

### Community 164 - "interviews_agent_call.py"
Cohesion: 0.06
Nodes (29): _ms(), Clock, Protocol, StrEnum, The live interviewer's rules, with no LiveKit in them (U8b2a): what to say on…, Milliseconds from `start` to `end` (seconds); None when either is unknown., Room, Speaker (+21 more)

### Community 165 - "test_profile_evals.py"
Cohesion: 0.11
Nodes (17): EvalCase, load_cases(), BaseModel, ChatModel, Path, run_case(), Exception, Why a file was refused; `reason` is short and machine-readable (logged, never… (+9 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "exception_handlers.py"
Cohesion: 0.13
Nodes (27): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+19 more)

### Community 169 - "test_custom_interview.py"
Cohesion: 0.06
Nodes (42): 5. What can go wrong, Baseline Failures, Completed Steps, Current Step, Debug Log, Final gate results, Implementation: C1 — Custom interviews in the backend, Known Issues (+34 more)

### Community 170 - "FakeClient"
Cohesion: 0.09
Nodes (24): The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_that_never_reached_the_model_still_records_its_failure(), test_a_call_with_a_prompt_link_links_its_generation_to_the_prompt(), test_a_call_without_a_link_has_no_prompt_field(), test_a_disabled_tracer_records_nothing(), test_a_failed_call_records_an_error_with_the_error_class() (+16 more)

### Community 171 - "Implementation: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.06
Nodes (30): Run each sample-rate conversion a call uses once, before any call starts. On…, warm_up_resamplers(), 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+22 more)

### Community 172 - "interviews_knowledge_ingest.py"
Cohesion: 0.09
Nodes (30): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), main(), _parser(), ArgumentParser, Ingest the reference notes into the database (knowledge-base RAG). uv run…, Why the corpus leans too much on drafted notes, or None. A model grounded on a… (+22 more)

### Community 173 - "RetryPolicy"
Cohesion: 0.04
Nodes (58): _Call, _OutOfTime, BaseException, Logger, T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync…, The same rules for an async attempt; waits are awaited, so the event loop stays…, Log why a stamped error ends the call. Public for the stream, whose failure… (+50 more)

### Community 174 - "FakeSpeaker"
Cohesion: 0.09
Nodes (22): Played, NamedTuple, How a spoken line went, as far as LiveKit reported it: when its first audio…, Done when the line has been played or interrupted. Raises when speech is not…, call_usage_log_fields(), Any, The fields of the call's one `live_call_usage` line: numbers and model names…, log_usage() (+14 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "scrub_contacts"
Cohesion: 0.24
Nodes (13): _phone_or_keep(), The text with email addresses and phone numbers replaced by placeholders;…, scrub_contacts(), Match, parametrize, scrub_contacts: email addresses and phone numbers removed before the résumé…, test_a_plain_email_is_removed(), test_an_email_with_plus_dots_and_subdomains_is_removed() (+5 more)

### Community 177 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 178 - "live_caller.py"
Cohesion: 0.38
Nodes (11): build_clips(), clock(), main(), part_a(), part_b(), part_c(), _pause(), _phrase() (+3 more)

### Community 179 - "summarize_job_description"
Cohesion: 0.21
Nodes (16): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), llm_lines(), no_retry_waits(), fixture, parametrize, The job-description summary on the LangChain layer… (+8 more)

### Community 180 - "Tracer"
Cohesion: 0.03
Nodes (71): AbstractContextManager, Any, TraceLabels, Any, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable… (+63 more)

### Community 181 - "Feature: AF0 — Spike: marking format parts"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: AF0 — Spike: marking format parts, Functional, Goal, Non-Functional (+7 more)

### Community 182 - "ChatTrace"
Cohesion: 0.10
Nodes (16): ChatTrace, BaseMessage, One traced call: started by the first model run it sees, finished by the call…, A stream closed before it finished (client left, or the turn's deadline ran…, Generation, TraceLabels, The stream was closed before it finished (client left, or the turn's deadline…, One LLM call as Langfuse sees it. Ends exactly once; every method is safe to… (+8 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "Implementation: U8c1 — Turn-taking and timing"
Cohesion: 0.06
Nodes (26): on_user_state(), JobRoom, JobContext, Interrupt what is playing now and anything queued behind it (LiveKit's…, Counts LiveKit's end-of-turn model failures for one call. LiveKit exposes them…, `Room` over the job: leaving ends the job, which closes the session and runs…, TurnDetectorFailures, 7. Live run (maintainer) (+18 more)

### Community 185 - "test_prompt_sync.py"
Cohesion: 0.19
Nodes (17): main(), parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing(), test_check_exits_non_zero_on_edited_text_naming_route_and_version_and_writes_nothing() (+9 more)

### Community 186 - "to_llm_error"
Cohesion: 0.06
Nodes (49): The LLMError for `exc`, with `exc` as its cause. Messages are fixed text: a…, to_llm_error(), Build, 4. How it works, Decision: write-stream can be built (step 11, FR1), Spike results (step 1, `tests/live/test_chat_stream_live.py`, 2026-11-27, configured Gemini model, 3 passed), What the scripted contract test showed (no network), google_protobuf (+41 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.29
Nodes (10): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds(), test_a_write_retry_is_skipped_below_the_retry_minimum() (+2 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "quote_problem"
Cohesion: 0.10
Nodes (23): normalized_quote_text(), quote_problem(), Case and whitespace don't make a quote different; anything else (words,…, Why a quote can't be shown to the candidate (`quote_length` or…, Baseline Failures, Changes Made, Current Step, Debug Log (+15 more)

### Community 190 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 191 - "test_transcript.py"
Cohesion: 0.10
Nodes (26): One line of the chat as the user saw it. Usage metadata (model, tokens) is…, TranscriptItemOut, build_transcript(), The chat as the user saw it: each question, then its answer and reaction when…, Affected Files & Patterns, Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview (+18 more)

### Community 193 - "Implementation Plan: Live call in the interview room's UI"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Live call in the interview room's UI, Implementation Steps, Overview, Plan Review, Project Rules Applied (+5 more)

### Community 203 - "Feature: U8c2 — Barge-in"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c2 — Barge-in, Goal, Non-Functional, Out of Scope (+4 more)

### Community 207 - ".with_structured_output"
Cohesion: 0.17
Nodes (10): Approaches Considered, FakeChatReply, FakeStreamReply, AIMessage, Any, BaseMessage, BaseModel, ChatGenerationChunk (+2 more)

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

### Community 234 - "interviews/conftest.py"
Cohesion: 0.03
Nodes (84): get_synthesizer(), Built once at startup (app lifespan); None when no Deepgram key is configured…, Per-user cap on live-token requests. One limiter instance per process (see…, Per-user caps on paid speech calls. One limiter instance per process: every…, RateLimiter, In-memory fixed-window rate limiting for sensitive endpoints. Per process only:…, Count one request for `key`: None when allowed, else whole seconds until its…, get_speech_limiter() (+76 more)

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
Cohesion: 0.12
Nodes (15): Each active note's roles and levels, by note key: who can be given it (the eval…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding (+7 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "Implementation Plan: U8b2a — The agent runs a saved interview"
Cohesion: 0.08
Nodes (24): ChatContext, Approaches Considered, Architecture & Design, Implementation Plan: U8b2a — The agent runs a saved interview, Overview, Plan Review, Project Rules Applied, Ready to Implement (+16 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Call"
Cohesion: 0.24
Nodes (6): RemoteParticipant, Call, listen(), Self, One interview: started through the API, joined as its owner, with a microphone…, Track

### Community 249 - "Feature: Live call in the interview room's UI"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Defaults chosen (review these), Edge Cases, Feature: Live call in the interview room's UI, Functional, Goal (+7 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - ".validate"
Cohesion: 0.06
Nodes (27): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding (+19 more)

### Community 252 - "test_note_rubric_warnings.py"
Cohesion: 0.25
Nodes (13): header(), parametrize, Rubric checks at ingest (U5d step 1; AC1, EC1-EC3): a section judges an answer…, test_a_section_with_one_strong_and_one_weak_answer_has_no_warning(), test_each_problem_is_its_own_warning_and_the_section_is_still_ingested(), test_lowercase_words_in_a_sentence_are_not_answers(), test_neither_strong_nor_weak_is_one_warning_naming_both(), test_no_strong_answer_is_one_warning() (+5 more)

### Community 253 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 255 - "test_layers.py"
Cohesion: 0.07
Nodes (55): ast, 1. Why it exists, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: The `app/ai/` package (AI code organised by capability) (+47 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "Implementation: U3a LangChain foundation + first chains"
Cohesion: 0.12
Nodes (16): 9 -> 10. Stop: user-run comparison evals, Baseline Failures, Check results, Completed Steps, Current Step, Debug Log, Implementation: U3a LangChain foundation + first chains, Known Issues (+8 more)

### Community 258 - "test_posting_summaries.py"
Cohesion: 0.29
Nodes (13): fill_summaries(), main(), ChatModel, Path, The postings with a summary added where there was none, and one message per…, save_postings(), posting(), The posting-summaries command (U5a): the app's own summary call, once per… (+5 more)

### Community 259 - "InterviewerInputs"
Cohesion: 0.05
Nodes (92): decide(), ChatModel, UUID, At most two attempts within the decide cap; any failure means "next_question"…, ChatModel, UUID, At most two attempts. Only a reply that came back but broke the contract is…, write() (+84 more)

### Community 260 - "InterviewQuestion"
Cohesion: 0.03
Nodes (99): _json(), interview_out(), question_out(), InterviewQuestion, A question as it was shown: written by the LLM, or (older sessions) stored up…, Abandon the user's active session and save the new one with its questions and…, _clean_questions(), CustomInterviewCreateIn (+91 more)

### Community 261 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+5 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "test_type_evals.py"
Cohesion: 0.12
Nodes (33): build_sheet(), _labels(), NamedTuple, Namespace, Adherence of the maintainer's labels to the planned types. A blank label is…, `--task type_labels`: score a labelled sheet against its key. Exit 0 when it…, The blind sheet text and its key (row id -> planned type, case, repeat). Rows…, Write the sheet and, beside it, its key; returns the key's path. (+25 more)

### Community 264 - "feedback_score_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 265 - "Implementation: Interview History List (backend)"
Cohesion: 0.07
Nodes (25): Blockers, Constraints, Edge Cases, Feature: C2 — Custom Interviewer page, Goal, Non-Functional, Out of Scope, Problem (+17 more)

### Community 266 - "Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.11
Nodes (18): Baseline Failures, Changes Made, Check results, Current Step, Debug Log, Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?), Known Issues, Links (+10 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "split_wait_phrase"
Cohesion: 0.11
Nodes (26): is_repeat_request(), _plain_words(), Lowercase, punctuation (apostrophes too) removed, single spaces: "Didn’t catch…, A short text holding a listed repeat phrase as whole words asks to hear the…, A transcript that ends with a wait phrase ("let me think") gives the words…, split_wait_phrase(), Affected Files & Patterns, FakeSleep (+18 more)

### Community 270 - "Feature: T1 — Time-based interviews"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: T1 — Time-based interviews, Goal, Non-Functional, Out of Scope (+4 more)

### Community 271 - "run"
Cohesion: 0.27
Nodes (15): call_lines(), decision(), outcomes(), run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build(), test_a_reply_that_breaks_the_schema_is_retried() (+7 more)

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions (+6 more)

### Community 273 - "test_ai_config.py"
Cohesion: 0.16
Nodes (40): GoogleSettings, Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones…, env(), _google(), _load(), fixture, MonkeyPatch (+32 more)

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

### Community 293 - "Implementation Plan: C2 — Custom Interviewer page"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: C2 — Custom Interviewer page, Implementation Steps, Overview, Plan Review (+5 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "interviews_answer_service.py"
Cohesion: 0.04
Nodes (128): anyio_to_thread, InterviewerUnavailableError, QuestionNotCurrentError, Every LLM provider failed (or the reply was unusable) before a question could…, current_request_id(), log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, The same turn as `answer_turn` (same decide, limits and fallbacks), telling the… (+120 more)

### Community 296 - "Role"
Cohesion: 0.17
Nodes (22): BaseModel, The multipart upload: exactly one part, `file`. Extra form fields are refused., ResumeUploadIn, Role, _appears(), ground_profile(), keep(), _normalized() (+14 more)

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.05
Nodes (30): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+22 more)

### Community 298 - "Implementation: Prompt Registry"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Links (+6 more)

### Community 299 - "RecordingClient"
Cohesion: 0.12
Nodes (10): stream(), submit_the_same_answer_elsewhere(), fresh_limiter(), owner(), fixture, Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, Fake wall clock for the claim token and the stale takeover., recording() (+2 more)

### Community 300 - "interviewer_v6.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 301 - "interviewer_v6_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 302 - "interviewer_v7.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 303 - "LiveAgentSettings"
Cohesion: 0.08
Nodes (40): How the session handles turns. LiveKit's end-of-turn model decides when an…, turn_handling_for(), FeedbackSettings, LiveAgentSettings, model_validator, Self, End-of-interview feedback: a score call, then a write call, under one budget…, The live interviewer agent (U8b2a). The owner wait is an estimate, not a… (+32 more)

### Community 304 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+5 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.14
Nodes (29): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, TranscriptionResult, anyio_backend(), _Broken, code_of(), fixture, parametrize (+21 more)

### Community 309 - "test_question_types.py"
Cohesion: 0.14
Nodes (29): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+21 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "fake_reply"
Cohesion: 0.10
Nodes (31): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, BaseCallbackHandler, _fake(), fake_reply(), An AIMessage shaped like Gemini's: usage in `usage_metadata` (None = the vendor…, A chat model replying `reply`, with the tracer riding on it as the factory…, traced() (+23 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "test_chat_factory.py"
Cohesion: 0.11
Nodes (23): LlmSettings, field_validator, model_validator, Path, Self, Build every group from the environment and `env_file` (`None`: the environment…, 4. How it works, Final results (2026-11-29) (+15 more)

### Community 316 - "Feature: U5d — Focus the questions"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions, Functional, Goal, Non-Functional (+6 more)

### Community 317 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.11
Nodes (17): Assertion edits for renamed setting paths (AC10), Baseline Failures, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module), Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Settings refactor (grouped, owned by their users) (+9 more)

### Community 318 - "Implementation Steps"
Cohesion: 0.09
Nodes (21): Affected Files & Patterns, Blockers & Resolutions, Deviations Found During Implementation, Implementation Plan: SSE Streaming of the Interview Turn (Slice 4), Implementation Steps, Overview, Phase A: plumbing and progress events, Phase B: streaming the question text (+13 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "test_generation_eval.py"
Cohesion: 0.12
Nodes (27): Test Results, arm_of(), fill(), posted(), parametrize, `run_generation` as Langfuse experiment runs (langfuse-experiments Step 11;…, The console with each arm row's start_ms (wall-clock time) dropped, and without…, Ranks every setup; `extra` maps (setup, label) to lines put right after that… (+19 more)

### Community 322 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.17
Nodes (11): Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Goal, Out of Scope, Problem (+3 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "test_format_parts.py"
Cohesion: 0.47
Nodes (9): outcomes(), The format-parts call (AF0 step 6): one question, its type and the answer in;…, run(), story_reply(), test_a_transport_error_gives_no_result_and_returns_the_error(), test_a_valid_reply_gives_the_marked_parts_and_its_usage(), test_an_invalid_first_reply_is_retried_once_and_the_second_is_used(), test_no_answer_or_quote_text_reaches_the_logs() (+1 more)

### Community 325 - "parse_profile_reply"
Cohesion: 0.29
Nodes (16): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, parametrize, parse_profile_reply: the model's JSON -> a capped, cleaned CandidateProfile, or…, reply(), test_a_fenced_reply_is_read(), test_a_reply_outside_the_schema_is_invalid(), test_a_reply_that_is_not_one_json_object_is_invalid() (+8 more)

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "test_start_with_profile.py"
Cohesion: 0.22
Nodes (17): 5. What can go wrong, embedder(), first_question(), profile_of(), fixture, Starting an interview with the candidate's profile (resume-aware-interview Step…, A synthetic profile whose every free-text field carries `marker`, so a leak…, sent() (+9 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "RetrievalCase"
Cohesion: 0.11
Nodes (29): ExtraSetup, ExtraSetupFields, Gap, _label_problems(), load_gaps(), load_postings(), Posting, _posting_case() (+21 more)

### Community 330 - "group_verdicts"
Cohesion: 0.33
Nodes (11): _check_verdict(), _group_verdict(), group_verdicts(), GroupVariety, GroupVerdict, A group's topic variety: per arm, the mean over its setups of the distinct…, One verdict per input case for a sheet of A against one notes arm; `firsts`…, _tally() (+3 more)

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

### Community 335 - "EmbeddingKind"
Cohesion: 0.15
Nodes (30): EmbeddingKind, StrEnum, langchain_core_embeddings, make_embedder(), _make(), handler(), ok(), parametrize (+22 more)

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - "InterviewSession"
Cohesion: 0.04
Nodes (83): ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, Page, page_params(), PageParams, BaseModel, NamedTuple, Query (+75 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links, Open Questions (+7 more)

### Community 341 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+5 more)

### Community 344 - "AgentAudio"
Cohesion: 0.22
Nodes (3): AgentAudio, What the agent's audio track did: when it was loud and for how long. Pure, so…, test_agent_audio_counts_only_loud_frames()

### Community 347 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.12
Nodes (19): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+11 more)

### Community 348 - "LiveTurnService"
Cohesion: 0.11
Nodes (18): LiveTurnService, _Marks, Outage, UUID, VoiceEvent, The turn failed and nothing was saved. `code` is a stable code, never text from…, The interview behind a room name. Sync DB read: the agent runs it in a worker…, Yields `Acknowledge` first, then exactly one closing event; a repeat request… (+10 more)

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

### Community 365 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.08
Nodes (25): 9. Go deeper / Still open, Testing Strategy, Baseline Failures, Testing Strategy, Baseline Failures, Changes Made, Completed Steps, Deviations from Plan (+17 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "GoogleEmbedder"
Cohesion: 0.10
Nodes (25): EmbeddingResult, BaseModel, GoogleEmbedder, Any, BaseTransport, The top-k eligible notes for one query vector that clear the threshold, most…, 1. Why it exists, 2. What it is (+17 more)

### Community 368 - "bind_log_context"
Cohesion: 0.13
Nodes (26): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, log_retrieval(), log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, Which reference notes an interview got at start: mode, count, scores, how many…, render_text(), Implementation Steps (+18 more)

### Community 369 - "Mic"
Cohesion: 0.38
Nodes (3): Mic, A microphone that never goes silent on the wire: waiting is done by feeding…, Feed silence until `done()` or `timeout` seconds; True when `done()` came first.

### Community 370 - "Clip"
Cohesion: 0.22
Nodes (8): Clip, The PCM of an Aura `linear16` WAV. Parsed by hand: a streamed WAV may carry a…, read_wav(), parametrize, A WAV header the way a streamed response writes it (an unknown data length)…, test_read_wav_refuses_what_it_cannot_play(), test_read_wav_takes_the_audio_even_when_the_declared_length_is_wrong(), wav()

### Community 371 - "Interview Modes Roadmap (Cuewise)"
Cohesion: 0.22
Nodes (8): After the MVP, Build order, Interview Modes Roadmap (Cuewise), P1: Time cap, P2: Follow-ups in custom interviews, Phases, Progress, The rules for this path

### Community 372 - "Implementation Plan: U8b1 — Live token route"
Cohesion: 0.18
Nodes (10): Approaches Considered, Blockers & Resolutions, Implementation Plan: U8b1 — Live token route, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 373 - "Setup strong-backend-mid-no-jd+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid-no-jd+resume, X, Y

### Community 374 - "Setup strong-backend-mid+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid+resume, X, Y

### Community 375 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Job URL (Slice 8b), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 376 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "retrieval_run_scores"
Cohesion: 0.15
Nodes (25): CaseKind, _print_retrieval_row(), One retrieval case's outcome: the ranking by meaning and its metrics, the…, The run's averages, as the console prints them: an errored case counts as a…, _retrieval_row(), retrieval_run_scores(), RetrievalRow, run_one() (+17 more)

### Community 380 - "Learn: Turn-taking and timing in a live voice interview (U8c1)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Turn-taking and timing in a live voice interview (U8c1)

### Community 381 - "test_get_interview.py"
Cohesion: 0.14
Nodes (6): fixture, parametrize, An owner with one started 3-question interview; returns (owner, POST response…, started(), test_detail_returns_the_minutes_or_null(), test_interview_routes_document_error_responses()

### Community 382 - "test_answer_llm.py"
Cohesion: 0.07
Nodes (26): 2. What it is, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Learning Log (`learnings.md`), Overview, Project Rules Applied (+18 more)

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "._provider_call"
Cohesion: 0.31
Nodes (6): _message(), AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 385 - "Learn: the live call screen (U8f)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 386 - "hint_for"
Cohesion: 0.12
Nodes (16): A named step inside the current trace (a Langfuse `chain`): the generations and…, The code's verdict on one reply, as a Langfuse `guardrail` right after the…, hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, feedback_hints_for(), Where to look first for each failed check (or the error), in the order the…, 4. How it works, Deviations from Plan (+8 more)

### Community 387 - "tests/conftest.py"
Cohesion: 0.03
Nodes (77): _formatter(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler, list_users() (+69 more)

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 390 - "LLMServerError"
Cohesion: 0.21
Nodes (15): LLMServerError, 5xx or a dropped connection: the provider's side failed., 5. What can go wrong, assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started() (+7 more)

### Community 391 - "Learnings: U5d — Focus the questions"
Cohesion: 0.17
Nodes (12): Why a section can't serve as a rubric. Judging an answer needs one Strong and…, _rubric_problems(), 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me / measurements (+4 more)

### Community 392 - "Feature: U8b2a — The agent runs a saved interview"
Cohesion: 0.15
Nodes (11): Blockers, Constraints, Defaults chosen without asking (overrule at review), Feature: U8b2a — The agent runs a saved interview, Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 393 - "prompt_registry"
Cohesion: 0.07
Nodes (53): prompt_registry(), The app's registry, loaded once per process., load_rubric(), Path, Read and validate a feedback rubric file; a bad one fails loudly at startup., 5. What can go wrong, parametrize, Step 3 of the feedback plan: the rubric (data) and the two prompts. Structure… (+45 more)

### Community 394 - "uuid"
Cohesion: 0.03
Nodes (71): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so… (+63 more)

### Community 395 - "SafeFetcher"
Cohesion: 0.06
Nodes (36): _decode(), FetchedPage, FetchError, is_public_address(), BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach… (+28 more)

### Community 396 - "build_live_stt"
Cohesion: 0.21
Nodes (13): build_live_stt(), build_live_tts(), The Deepgram plugins the live agent worker plugs into its LiveKit session:…, Streaming transcription for the call; None without a Deepgram key., The interviewer's voice for the call; None without a Deepgram key., livekit_plugins, STT, anyio (+5 more)

### Community 397 - "Implementation: C3 — Feedback on custom interviews"
Cohesion: 0.12
Nodes (16): 9. The baseline comparison (after the maintainer's runs), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: C3 — Feedback on custom interviews (+8 more)

### Community 398 - "env_names"
Cohesion: 0.10
Nodes (23): EmbeddingsSettings, Reference-note retrieval, through Gemini's native endpoint. The key is…, env_names(), The environment variable names a settings group reads: the field's alias, or…, Architecture & Design, Blockers & Resolutions, Implementation Plan: Settings refactor (grouped, owned by their users), Project Rules Applied (+15 more)

### Community 399 - "U0 baselines"
Cohesion: 0.17
Nodes (11): AF1 baselines (question types, v17-v19), Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines (+3 more)

### Community 400 - "build_tracer"
Cohesion: 0.10
Nodes (21): build_tracer(), On only when both keys are set. `environment` labels every trace: the caller…, 7. What surprised me, Ready to Implement, Baseline Failures, Commit message suggestion, Completed Steps, Deviations from Plan (+13 more)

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

### Community 406 - "Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 407 - "Feature: C3 — Feedback on custom interviews"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: C3 — Feedback on custom interviews, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 410 - "interviews_live_summary.py"
Cohesion: 0.14
Nodes (20): _counts(), _left_out_reason(), LiveSummary, LiveUsage, _models(), _ms(), NamedTuple, Summary of a live interview run: p50 and p90 per stage of the voice turn, and… (+12 more)

### Community 411 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 412 - "Question type sheet"
Cohesion: 0.09
Nodes (21): q1, q10, q11, q12, q13, q14, q15, q16 (+13 more)

### Community 413 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 414 - ".stream"
Cohesion: 0.36
Nodes (3): ReasoningEffort, Reply, A text reply is streamed word by word; a FakeStream as scripted. An LLMError…

### Community 415 - "interviews_agent_main.py"
Cohesion: 0.04
Nodes (73): AgentServer, AgentSession, AgentSessionUsage, build_prompt_store(), attach_events(), on_close(), on_error(), on_participant_left() (+65 more)

### Community 416 - "Project"
Cohesion: 0.24
Nodes (19): candidate_profile_block(), profile_query_text(), The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, Testing Strategy, _profile(), resume-aware-interview Step 2 (seam S1): the profile as prompt text and as… (+11 more)

### Community 417 - "llm"
Cohesion: 0.03
Nodes (128): get_chat_model(), ChatModel, The provider chain, built once at startup (app lifespan). Tests override this…, log_switch(), Logger, One event per hand-over: provider names and the error class only, never text., complete_chat(), complete_structured() (+120 more)

### Community 418 - "build_usage_report"
Cohesion: 0.35
Nodes (11): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums(), test_no_percentiles_without_llm_turns() (+3 more)

### Community 419 - "NamedTuple"
Cohesion: 0.16
Nodes (16): ArmSummary, _grouped_for(), PinnedPrompts, _print_group_verdicts(), NamedTuple, RankingReport, Versions an arm pins on the stream route's variants; None leaves a variant on…, A U5n sheet: the verdict and topic variety of each input case, from the run's… (+8 more)

### Community 420 - "Band"
Cohesion: 0.33
Nodes (3): Band, model_validator, Self

### Community 421 - "Implementation Plan: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+4 more)

### Community 422 - "Learnings: U5n — Make the notes help"
Cohesion: 0.12
Nodes (16): What a ranker judges the questions against: the interview's setup, the full job…, sheet_context(), 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open (+8 more)

### Community 423 - "Question type sheet"
Cohesion: 0.09
Nodes (21): q1, q10, q11, q12, q13, q14, q15, q16 (+13 more)

### Community 424 - "Learn: one room UI for Join now and Join live"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 425 - "Question type sheet"
Cohesion: 0.09
Nodes (21): q1, q10, q11, q12, q13, q14, q15, q16 (+13 more)

### Community 426 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.17
Nodes (11): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+3 more)

### Community 427 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 428 - "url"
Cohesion: 0.07
Nodes (29): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+21 more)

### Community 429 - "interviews_context.py"
Cohesion: 0.02
Nodes (162): ChatMessage, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, BuiltContext, NamedTuple, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, PromptStore (+154 more)

### Community 431 - "Question type sheet"
Cohesion: 0.10
Nodes (20): q1, q10, q11, q12, q13, q15, q16, q17 (+12 more)

### Community 432 - "InterviewType"
Cohesion: 0.04
Nodes (86): InvalidReplyError, load_object(), Exception, The reply as a JSON object: one optional fence around it, nothing else before…, _check_question(), HeaderSplit, InterviewerReply, _normalized() (+78 more)

### Community 433 - "AI Engineering Upgrade Path (Cuewise)"
Cohesion: 0.22
Nodes (8): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, U5c: Eval-gated changes (moved out of U5 on 2026-12-06), U6: Langfuse evaluators (moved after the MVP on 2026-12-06)

### Community 434 - "test_speech_contracts.py"
Cohesion: 0.06
Nodes (34): Protocol, `audio` is a whole recording in a container the vendor detects itself (WebM,…, Transcriber, BaseModel, Protocol, The text-to-speech contract features code against, next to the speech-to-text…, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip. (+26 more)

### Community 435 - "JobRole"
Cohesion: 0.07
Nodes (34): JobRole, EvalSetup, Constraints, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong (+26 more)

### Community 436 - "total"
Cohesion: 0.15
Nodes (16): total(), Spec Requirements -> Implementation, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional (+8 more)

### Community 437 - "Implementation Plan: U8c1 — Turn-taking and timing"
Cohesion: 0.14
Nodes (13): Stop the line playing now and any queued behind it. True when a line was…, Approaches Considered, Blockers & Resolutions, Implementation Plan: U8c1 — Turn-taking and timing, Overview, Plan Review, Project Rules Applied, Ready to Implement (+5 more)

### Community 438 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.22
Nodes (8): Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy, Trade-offs & Rationale

### Community 439 - "pick_reaction"
Cohesion: 0.13
Nodes (15): pick_reaction(), Random, A predefined, neutral acknowledgement for the answer just given; never the same…, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Implementation Steps (+7 more)

### Community 440 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 442 - "Feature: AF1 — Question types and the planned mix"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Edge Cases, Feature: AF1 — Question types and the planned mix, Functional, Goal (+7 more)

### Community 443 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal, Known limits (+7 more)

### Community 444 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 447 - "Implementation: U8c2 — Barge-in"
Cohesion: 0.12
Nodes (15): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U8c2 — Barge-in, Known Issues, Links (+7 more)

### Community 448 - "Implementation Plan: C3 — Feedback on custom interviews"
Cohesion: 0.22
Nodes (8): Blockers & Resolutions, Implementation Plan: C3 — Feedback on custom interviews, Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation, Testing Strategy, Trade-offs & Rationale

### Community 449 - "format_parts_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 450 - "build_embedder"
Cohesion: 0.17
Nodes (12): build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, 7. What surprised me, 1. Where 8a stands, 3. Commands, 4. Environment gotchas, 5. Test baseline to compare against, 7. Reference material (+4 more)

### Community 451 - "_RoutedChatModel"
Cohesion: 0.14
Nodes (14): Plan Review, Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat(), labelled() (+6 more)

### Community 452 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 453 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

### Community 454 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 455 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+6 more)

### Community 456 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.40
Nodes (4): Baseline, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 457 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 458 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.13
Nodes (14): 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U2 — One tenacity retry policy for the AI call layer, Known Issues (+6 more)

### Community 459 - "raise_for_status"
Cohesion: 0.16
Nodes (13): parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is…, Any, Response, One POST that never waits past the total budget; a non-2xx or failed request…, parametrize (+5 more)

### Community 460 - "pytest"
Cohesion: 0.16
Nodes (13): pytest, parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions(), _ask(), parametrize, The `llm` fixture (U3b1): the chat model the app gets serves every task,…, _streamed() (+5 more)

### Community 461 - "test_tracing_lifespan.py"
Cohesion: 0.20
Nodes (7): fastapi_testclient, The app lifespan runs the prompt check before anything else (prompt-registry…, The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 462 - "plan_questions"
Cohesion: 0.31
Nodes (13): plan_questions(), UUID, One entry per main question. Shuffled blocks that hold every allowed type once…, parametrize, test_behavioral_two_questions_are_two_different_types(), test_count_one_gives_a_single_allowed_type_and_the_seed_picks_it(), test_different_session_ids_give_different_orders(), test_mixed_five_questions_use_each_type_exactly_once() (+5 more)

### Community 463 - "Round 1 (prompts v14-v16)"
Cohesion: 0.14
Nodes (12): AF1 (question types and the planned mix) vs. the baselines, Failures, Left to do, Left to do, Round 1 (prompts v14-v16), Round 2 (prompts v17-v19, sharper type definitions), Scores, Scores (+4 more)

### Community 464 - "test_job_description_summary.py"
Cohesion: 0.33
Nodes (6): parametrize, stored_session(), test_a_long_job_description_is_summarised_once_and_used_in_every_call(), test_a_short_or_missing_job_description_makes_no_extra_call(), test_an_unusable_summary_keeps_the_original_and_the_interview_starts(), test_summary_usage_is_logged_with_its_own_prompt_version()

### Community 465 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.19
Nodes (14): Baseline Failures, Baseline Failures, Baseline Failures, Baseline Failures, Testing Strategy, Baseline Failures, Test Results, Testing Strategy (+6 more)

### Community 466 - "Learn: feedback for custom interviews (C3)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: feedback for custom interviews (C3)

### Community 467 - "Implementation: U3b2 — Retrieval on LangChain"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U3b2 — Retrieval on LangChain, Known Issues, Links (+5 more)

### Community 468 - "C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline"
Cohesion: 0.29
Nodes (6): C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline, Decision, Failures, Scores, The new cases, What this shows

### Community 469 - "Learn: counting barge-in (a candidate cutting a question short)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 470 - "test_reaction_pick.py"
Cohesion: 0.29
Nodes (12): LevelGroup, Reactions are warmer for people early in their career and briefer for…, pick(), parametrize, test_a_one_entry_pool_still_works(), test_every_category_and_level_group_has_a_pool(), test_final_answer_uses_the_closing_pool(), test_never_repeats_the_previous_reaction() (+4 more)

### Community 471 - "feedback_score_v3.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 472 - "feedback_write_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 473 - "Implementation Plan: AF1 — Question types and the planned mix"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AF1 — Question types and the planned mix, Overview, Plan Review, Project Rules Applied (+4 more)

### Community 474 - "AiSettings"
Cohesion: 0.05
Nodes (44): AiSettings, ProviderConfig, BaseModel, Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, One listed provider, resolved from its vendor settings., SpeechSettings (+36 more)

### Community 476 - "Criterion"
Cohesion: 0.20
Nodes (9): Criterion, What the score call rates, 1 to 5. Which ones apply depends on the question's…, FeedbackEvidenceOut, model_validator, Self, One criterion of the feedback rubric: what it asks, an anchor per score, and…, The feedback rubric file: ground truth for every score, versioned like a prompt., Rubric (+1 more)

### Community 477 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 478 - "Question type sheet"
Cohesion: 0.17
Nodes (11): q1, q10, q2, q3, q4, q5, q6, q7 (+3 more)

### Community 479 - "CandidateProfile"
Cohesion: 0.24
Nodes (17): CandidateProfile, ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple, Scoring an extracted profile against a hand-labelled synthetic résumé (resume-…, score_profile() (+9 more)

### Community 480 - "Question type sheet"
Cohesion: 0.17
Nodes (11): q1, q10, q2, q3, q4, q5, q6, q7 (+3 more)

### Community 481 - "Question type sheet"
Cohesion: 0.17
Nodes (11): q1, q10, q2, q3, q4, q5, q6, q7 (+3 more)

### Community 482 - "Question type sheet"
Cohesion: 0.17
Nodes (11): q1, q10, q2, q3, q4, q5, q6, q7 (+3 more)

### Community 483 - "Implementation Plan: Langfuse Tracing"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 484 - "Learn: Calling an LLM safely (Slice 1, interviewer reaction)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 485 - "Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (+1 more)

### Community 486 - "InterviewMessage"
Cohesion: 0.06
Nodes (37): InterviewMessage, A candidate answer or the interviewer's reaction to one question. The questions…, Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: T1 — Time-based interviews, Overview, Plan Review (+29 more)

### Community 487 - "Implementation Plan: U3b2 — Retrieval on LangChain"
Cohesion: 0.20
Nodes (9): Approaches Considered, Blockers & Resolutions, Implementation Plan: U3b2 — Retrieval on LangChain, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 488 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open, Learn: Splitting the interviews dependency wiring

### Community 489 - "_arm_plan"
Cohesion: 0.32
Nodes (8): _arm_pins(), _arm_plan(), _eval_session_id(), UUID, The versions an arm pins; None sends what the registry routes., The session id of a setup's interview in one repeat: the retrieval seed and the…, The app's plan of a setup's questions, for the arms on the AF1 prompts; a…, run_one()

### Community 490 - "variety_summary"
Cohesion: 0.29
Nodes (8): `groups`: setup -> input case; `competencies`: arm -> setup -> each repeat's…, variety_summary(), comps(), A filled-in two-arm sheet, its key and its groups sidecar; `ranked` maps a…, One setup's per-repeat competencies, written "ab" for ["a", "b"]., test_variety_is_the_group_mean_of_distinct_competencies_and_a_margin_is_its_repeat_spread(), test_with_one_repeat_there_is_no_noise_margin(), u5n_sheet()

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

### Community 503 - "Learn: Knowledge-base RAG for the question writer (Slice 8a)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, Learn: Knowledge-base RAG for the question writer (Slice 8a)

### Community 504 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

### Community 505 - "ArmInterview"
Cohesion: 0.33
Nodes (7): ArmInterview, generation_run_scores(), _generation_scores(), Score, One arm's main questions for one setup: the notes it got, what it wrote,…, One arm's averages over the setups, from the same per-setup scores Langfuse…, _retrieval_scores()

### Community 506 - "Question type sheet"
Cohesion: 0.29
Nodes (6): q1, q2, q3, q4, q5, Question type sheet

### Community 507 - "U2 (tenacity) vs. the U0 baseline"
Cohesion: 0.33
Nodes (5): An extra set of runs (not used for the verdict), Failures, Scores, Still to do, U2 (tenacity) vs. the U0 baseline

### Community 508 - "U3b2 (retrieval on LangChain) vs. the baseline"
Cohesion: 0.33
Nodes (4): Case-by-case check (Langfuse), Scores, Should this be the new baseline?, U3b2 (retrieval on LangChain) vs. the baseline

### Community 509 - "async_attempt"
Cohesion: 0.40
Nodes (6): _run(), async_attempt(), attempt(), async_attempt(), go(), async_attempt()

### Community 510 - "experiments"
Cohesion: 0.33
Nodes (6): case(), experiments(), fixture, A write or stream run writes AF1's type sheets next to `--sheet` (default…, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…, type_sheet_dir()

### Community 511 - "main"
Cohesion: 0.40
Nodes (5): lines_since(), main(), JSON log lines stamped at or after `since` (ISO text compares in time order). A…, test_since_keeps_only_the_stamped_lines_at_or_after_the_time(), test_the_command_reads_the_log_files_and_prints_the_summary()

### Community 512 - "U3a (LangChain foundation) vs. the baselines"
Cohesion: 0.40
Nodes (4): Failures, Scores, U3a (LangChain foundation) vs. the baselines, What this shows

### Community 513 - "Findings"
Cohesion: 0.40
Nodes (5): Check results, Findings, Project rules, Review, test_minutes_are_listed_and_a_count_interview_has_none()

### Community 515 - "fields"
Cohesion: 0.40
Nodes (3): fields(), A step (chain) or span opened inside a task: recorded with the item it belongs…, A check (guardrail) or generation started inside a task.

### Community 516 - "sortable"
Cohesion: 0.40
Nodes (5): fixture, Five sessions stored directly (oldest first), with values that sort differently…, One interview of each status, started in this order: completed, then abandoned,…, sortable(), three_statuses()

### Community 518 - "answered"
Cohesion: 0.67
Nodes (3): answered(), test_answered_count_after_plain_turns(), test_follow_ups_do_not_count_as_answered_questions()

### Community 520 - "lf"
Cohesion: 0.67
Nodes (3): lf(), fixture, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse…

## Knowledge Gaps
- **2724 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+2719 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4944 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **68 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `test_langchain_behaviour.py`, `hint_for`, `FakeEmbedder`, `InterviewerInputs`, `build_context_manager`, `test_tracing.py`, `InterviewQuestion`, `experiments`, `test_summary_evals.py`, `interviews_shared_dependencies.py`, `test_ranking_verdict.py`, `RetrievalService`, `run`, `build_tracer`, `interviews_rag_evals.py`, `test_write.py`, `profile_service.py`, `5. What can go wrong`, `test_feedback_endpoint.py`, `interviews_agent_main.py`, `InterviewsRepository`, `llm`, `FakeChatModel`, `test_format_parts_evals.py`, `test_profile_evals.py`, `interviews_answer_service.py`, `fakes_clients.py`, `test_live_turn_service.py`, `FakeClient`, `RecordingClient`, `interviews_context.py`, `RetryPolicy`, `summarize_job_description`, `ChatTrace`, `fake_reply`, `test_prompt_sync.py`, `test_feedback_turn.py`, `prompts_sync.py`, `test_generation_eval.py`, `Feature: Langfuse experiments for the interviews evals`, `test_chat_stream.py`, `InputCase`, `run_format_parts`, `test_feedback_evals.py`, `test_tracing_lifespan.py`, `interviews_feedback_service.py`, `InterviewSession`, `test_evals.py`, `FakeProvider`, `test_prompt_store.py`, `test_tracing_routes.py`, `run_cases`, `main`, `test_retrieval_eval.py`, `test_chat_chain.py`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **Why does `LLMError` connect `interviews_rag_evals.py` to `FakeEmbedder`, `InterviewerInputs`, `LLMServerError`, `profile_reply.py`, `speech_gateway.py`, `RetrievalService`, `Implementation Steps`, `CaseResult`, `llm`, `FakeChatModel`, `interviews_answer_service.py`, `fakes_clients.py`, `RetryPolicy`, `interviews_context.py`, `test_speech.py`, `InterviewType`, `test_speech_contracts.py`, `summarize_job_description`, `test_gateway.py`, `ChatTrace`, `pick_reaction`, `to_llm_error`, `test_chat_stream.py`, `interviews_feedback_service.py`, `FakeProvider`, `test_evals.py`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `ContextManager`, `Embedder`, `Cuewise BE — Project Instructions`, `test_stream_turn.py`, `Completed Steps`, `Implementation Plan: Langfuse Tracing`, `Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)`, `Implementation Plan: U3b2 — Retrieval on LangChain`, `interviews/conftest.py`, `Feature: Langfuse Tracing`, `GoogleEmbedder`, `retrieval_run_scores`, `test_chat_chain.py`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Why does `FakeProvider` connect `FakeProvider` to `test_langchain_behaviour.py`, `._provider_call`, `FakeEmbedder`, `InterviewerInputs`, `profile_reply.py`, `errors.py`, `Feature: Context Management for the Interview LLM Calls`, `interviews_rag_evals.py`, `Implementation Plan: Résumé upload and candidate profile (Slice 8c)`, `test_feedback_endpoint.py`, `.stream`, `llm`, `interviews_answer_service.py`, `Learn: a provider fallback chain (U3c, built; real-model runs pending)`, `interviews_context.py`, `RetryPolicy`, `Tracer`, `Level`, `Implementation Steps`, `test_generation_eval.py`, `_RoutedChatModel`, `test_chat_stream.py`, `ErrorResponse`, `test_evals.py`, `Slices in detail`, `Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `Feature: SSE Streaming of the Interview Turn (Slice 4)`, `AiSettings`, `score_json`, `Implementation Plan: Langfuse Tracing`, `interviews/conftest.py`, `failed`, `main`, `Implementation: AI module restructure`, `Feature: AI module restructure (`app/ai/` by capability)`, `test_layers.py`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Are the 35 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `Implementation Steps`) actually correct?**
  _`FakeChatModel` has 35 INFERRED edges - model-reasoned connections that need verification._
- **Are the 59 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 59 INFERRED edges - model-reasoned connections that need verification._
- **Are the 66 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 66 INFERRED edges - model-reasoned connections that need verification._
- **Are the 103 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 103 INFERRED edges - model-reasoned connections that need verification._
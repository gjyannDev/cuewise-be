# Graph Report - cuewise-be  (2026-12-12)

## Corpus Check
- 727 files · ~791,796 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 14 file(s) not represented in the graph (top: .jsonl 5, (none) 4, .example 1)

## Summary
- 10372 nodes · 28311 edges · 491 communities (424 shown, 67 thin omitted)
- Extraction: 79% EXTRACTED · 21% INFERRED · 0% AMBIGUOUS · INFERRED: 5902 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9c2bed72`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- FakeEmbedder
- test_interview_report.py
- test_ranking_verdict.py
- test_speech.py
- test_tracing.py
- interviews_job_url_service.py
- errors.py
- test_summary_evals.py
- interviews_shared_dependencies.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- interviews_rag_evals.py
- test_deepgram.py
- main.py
- test_create_admin.py
- test_safe_fetch.py
- AnswerService
- DeepgramSynthesizer
- cuewise-be
- Implementation Steps
- 5. What can go wrong
- test_feedback_endpoint.py
- JobRole
- decode_token
- interviews_evals.py
- test_reference_note_context.py
- User
- test_chat.py
- Implementation: U8c3 — Fallback to the old voice flow
- .retrieve
- test_profile_eval_metrics.py
- retrieval_run_scores
- QuestionTurn
- fakes_clients.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- run_scenario
- Blind ranking
- setup_logging
- test_transcribe.py
- test_config.py
- split_wait_phrase
- 4. How it works
- InterviewerInputs
- test_context_strategies.py
- test_guards.py
- interviews_feedback.py
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- interviews_live_summary.py
- read_rankings
- test_live_turn_service.py
- build_chat_model
- Rules
- prompts_sync.py
- FeedbackService
- test_retrieval_service.py
- test_feedback_contract.py
- test_profile_routes.py
- test_retrieval_case_set.py
- test_live_summary.py
- auth_dependencies.py
- test_job_url_utils.py
- interview_report.py
- test_chat_contract.py
- test_live_token.py
- get_current_user
- Implementation: Résumé upload and candidate profile (Slice 8c)
- CandidateProfile
- case
- ErrorResponse
- LLMResult
- profile_resume_files.py
- test_evals.py
- failed
- topic_order_verdicts
- test_follow_ups.py
- Implementation Steps
- test_profile_context.py
- test_agent_call.py
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- test_prompt_store.py
- hints_of
- SettingsGroup
- test_settings_base.py
- Langfuse Observability
- test_stream_turn.py
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- load_registry
- InterviewCall
- check_prompts
- FollowUpAction
- test_profile_read_resume.py
- Interviewer
- FakeProvider
- test_create_interview.py
- Implementation: Follow-up Questions (decide / write split)
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- FakeLangfuse
- test_answer_stream.py
- Implementation: U3a LangChain foundation + first chains
- Langfuse
- test_posting_summaries.py
- merge_note_rankings
- Implementation: U5d — Focus the questions
- The fundamentals
- Langfuse Implementation Notes
- test_reply_contract.py
- test_eval_runs.py
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- KnowledgeRepository
- PhaseChanged
- summarize_job_description
- interviews_report_render.py
- Implementation: AI module restructure
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Implementation: C2 — Custom Interviewer page
- interviews_context.py
- Judge Calibration
- profile_resume_utils.py
- test_feedback_turn.py
- Blind ranking
- get_logger
- Prompt Engineering
- test_live_caller.py
- Langfuse Implementation Notes
- Completed Steps
- interviews_knowledge_ingest.py
- Feature: Context Management for the Interview LLM Calls
- Implementation: T1 — Time-based interviews
- Langfuse v4 project migration
- Judge Calibration
- interviews_job_url_dependencies.py
- Implementation: Langfuse experiments for the interviews evals
- Prompt Engineering
- Implementation: Résumé-aware interview (Slice 8d)
- interviews_retrieve.py
- Implementation: Agentic Workflow v2
- Implementation: U8a — LiveKit spike
- test_start_reference_notes.py
- test_feedback_evals.py
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- .routes
- interviews_job_url_utils.py
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- Implementation Plan: U8c3 — Fallback to the old voice flow
- Feature: U8c3 — Fallback to the old voice flow
- Implementation Plan: U8f — Live call screen
- Implementation: Split interviews_dependencies.py by responsibility
- Implementation: LLM as the Interviewer (it asks the questions)
- exception_handlers.py
- test_custom_interview.py
- Speaker
- Implementation Plan: C2 — Custom Interviewer page
- follow_up
- Implementation: U2 — One tenacity retry policy for the AI call layer
- FakeSpeaker
- Blind ranking
- profile_reply.py
- Feature: U1 structlog (structured JSON logs)
- Call
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- Tracer
- Criterion
- ChatTrace
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: U8c1 — Turn-taking and timing
- test_prompt_sync.py
- LLMTimeoutError
- test_turn_budget.py
- Platform and DevOps practice
- Implementation: U5n — Make the notes help
- Implementation: Context Management for the Interview LLM Calls
- test_transcript.py
- users_utils.py
- Implementation Plan: Context Management for the Interview LLM Calls
- Feature: U8c2 — Barge-in
- FeedbackEvalCase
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
- Feature: U8b1 — Live token route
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
- Implementation Plan: U8b2b — Repeat, finish on feedback, measure
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- ._hear
- Implementation Plan: Three New Interview Roles (designer, qa, devops)
- Feature: U5n — Make the notes help
- prompt_template
- test_note_rubric_warnings.py
- Feature: AI module restructure (`app/ai/` by capability)
- test_layers.py
- Feature: Job URL (Slice 8b)
- turn
- InterviewCreateIn
- QuestionCategory
- Feature: C1 — Custom interviews in the backend
- test_realtime_livekit.py
- feedback_score_v1.md
- interviews/conftest.py
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- Role
- Feature: T1 — Time-based interviews
- test_decide.py
- Implementation: Start an Interview (backend)
- test_ai_config.py
- Learn: Agentic workflow patterns (reflection, tool use, bounded autonomy)
- Implementation Plan: Agentic Workflow v2
- interviewer_v2.md
- interviewer_v3.md
- Blind ranking
- Langfuse Observability
- interviewer_v4.md
- test_tracing_routes.py
- interviewer_v5.md
- interviews_constants.py
- upload_resume
- FakeSdk
- Implementation: Prompt Registry
- RecordingClient
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- Feature: U8c1 — Turn-taking and timing
- test_reaction_pick.py
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- ReplyAttempts
- interviewer_v7_json.md
- FakeChatModel
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- Implementation: Langfuse Tracing
- Feature: U5d — Focus the questions
- Implementation: Settings refactor (grouped, owned by their users)
- FakeSleep
- job_description_summary_v1.md
- job_description_summary_v2.md
- test_generation_eval.py
- Feature: Langfuse experiments for the interviews evals
- Feature: LLM as the Interviewer (it asks the questions)
- audio_container
- InvalidReplyError
- Setup complete-behavioral-junior+resume
- test_start_with_profile.py
- Setup long-job-description-frontend-junior
- Implementation: C1 — Custom interviews in the backend
- app_logs
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- test_retry_budget.py
- Implementation Plan: Job URL (Slice 8b)
- total
- Setup neither-devops-mid
- Setup notes-designer-mid
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- LLMError
- AgentAudio
- How to evaluate an AI feature: from the command to the fix
- Implementation Plan: U8b2a — The agent runs a saved interview
- Learn: the fallback to the old voice flow (U8c3)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Implementation: Three New Interview Roles (designer, qa, devops)
- Setup strong-backend-mid
- GoogleEmbedder
- .stream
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
- Implementation: U8c2 — Barge-in
- Learn: Turn-taking and timing in a live voice interview (U8c1)
- test_get_interview.py
- test_answer_llm.py
- U5n: notes per input case vs the notes-on baseline
- ._provider_call
- Learn: the live call screen (U8f)
- ._attempts
- bind_log_context
- U5d: topic order per input case vs U5n's shipped prompts
- test_streamed_reply.py
- test_turn_unavailable.py
- Learnings: U5d — Focus the questions
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- prompt_registry
- uuid
- safe_fetch.py
- build_live_stt
- Implementation: C3 — Feedback on custom interviews
- Learn: Résumé-aware interview (Slice 8d)
- U0 baselines
- test_answer_interview.py
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- test_tracing_lifespan.py
- Feature: C3 — Feedback on custom interviews
- interviewer_v13_json.md
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- Learn: custom interviews in the backend (C1)
- test_log_context.py
- Implementation: U8b2b — Repeat, finish on feedback, measure
- test_answer_with_profile.py
- ._next
- test_agent_livekit.py
- Project
- llm
- Implementation Steps
- Implementation Plan: U5n — Make the notes help
- BaseModel
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- Learnings: U5n — Make the notes help
- _RoutedChatModel
- Implementation Plan: UUID primary keys
- FeedbackCaseResult
- Feature: Interview Feedback and Scoring (Slice 6)
- Learn: Context management (what to send, and what it costs)
- Feature: U8f — Live call screen
- ContextManager
- Implementation Plan: Follow-up Questions (decide / write split)
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- Slices in detail
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Learn: Adding interview roles (designer, qa, devops)
- .chat
- Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)
- Langfuse CI/CD
- test_context_controller.py
- Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- sortable
- Implementation: U3b2 — Retrieval on LangChain
- livekit_protocol_room
- RequestContextMiddleware
- run_feedback_case
- Feature: Role-Based Access Control (single JWT)
- Learn: A prompt registry with Langfuse Prompt Management (U4)
- Implementation Plan: Résumé-aware interview (Slice 8d)
- Learn: Résumé upload and the candidate profile (Slice 8c)
- profile_extract_v1.md
- Feature: SSE Streaming of the Interview Turn (Slice 4)
- .load
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- Langfuse CI/CD
- Implementation Plan: Interview History List (backend)
- Implementation Steps
- test_llm_fixture.py
- run_task
- Role
- Implementation Plan: U4 Prompt Registry
- test_job_description_summary.py
- 5. What can go wrong
- Learn: feedback for custom interviews (C3)
- check_decision
- C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline
- Learn: counting barge-in (a candidate cutting a question short)
- Learn: Langfuse experiments for the interviews evals
- feedback_score_v3.md
- feedback_write_v2.md
- test_me.py
- Settings
- pytest
- Langfuse Prompt Migration
- Langfuse Prompt Migration
- main
- test_profile_evals.py
- Findings
- ResumeRefusal
- BlockingClient
- experiments
- _read
- _LostClaim
- started
- answered
- test_a_sorted_page_costs_the_same_queries_whatever_its_size
- started
- lf

## God Nodes (most connected - your core abstractions)
1. `Tracer` - 193 edges
2. `FakeChatModel` - 188 edges
3. `FakeProvider` - 149 edges
4. `User` - 146 edges
5. `LLMError` - 143 edges
6. `JobRole` - 143 edges
7. `LLMResult` - 126 edges
8. `Level` - 122 edges
9. `InterviewQuestion` - 108 edges
10. `LLMServerError` - 106 edges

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

## Communities (491 total, 67 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.08
Nodes (44): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, Any, chunks(), chunks(), _Flaky (+36 more)

### Community 1 - "LLMServerError"
Cohesion: 0.10
Nodes (52): anyio_lowlevel, LLMServerError, 5xx or a dropped connection: the provider's side failed., parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is…, Any (+44 more)

### Community 2 - "FakeEmbedder"
Cohesion: 0.09
Nodes (51): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, FakeEmbedder, Deterministic vectors (seeded by each text), or scripted ones per text so a…, ProviderChatModel, `route` is one provider, or a function from the call's system prompt to the…, AlignedEmbedder, backend_notes() (+43 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.10
Nodes (64): analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http(), emit_start(), html_for() (+56 more)

### Community 4 - "test_ranking_verdict.py"
Cohesion: 0.11
Nodes (40): GroupVariety, _print_group_verdicts(), ranking_verdict(), RankingReport, A U5n sheet: the verdict and topic variety of each input case, from the run's…, Read your filled-in sheet, print how often each arm ranked first, then post…, Do the notes help? Shown only when the notes arm (C) was ranked first in…, A group's topic variety: per arm, the mean over its setups of the distinct… (+32 more)

### Community 5 - "test_speech.py"
Cohesion: 0.05
Nodes (47): NotFoundError, Response, UUID, The interview voice adapter, HTTP side: request -> VoiceService, domain result…, The clip with the media type the synthesizer reported, never a hardcoded one.…, VoiceController, POST /interviews/{id}/transcriptions: what the candidate said, for them to…, TranscriptionOut (+39 more)

### Community 6 - "test_tracing.py"
Cohesion: 0.05
Nodes (38): build_tracer(), On only when both keys are set. `environment` labels every trace: the caller…, Ready to Implement, Completed Steps, The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_that_never_reached_the_model_still_records_its_failure() (+30 more)

### Community 7 - "interviews_job_url_service.py"
Cohesion: 0.11
Nodes (36): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError (+28 more)

### Community 8 - "errors.py"
Cohesion: 0.11
Nodes (35): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+27 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.09
Nodes (47): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+39 more)

### Community 10 - "interviews_shared_dependencies.py"
Cohesion: 0.06
Nodes (74): get_chat_model(), get_tracer(), ChatModel, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); a disabled tracer when the lifespan…, RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., get_db() (+66 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.16
Nodes (26): history(), ids_of(), parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Start `n` interviews in a row; returns their ids newest first (each start…, started_ids(), test_a_column_sorts_by_its_stored_value_with_ties_newest_first(), test_a_page_costs_the_same_queries_whatever_its_size() (+18 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "interviews_rag_evals.py"
Cohesion: 0.04
Nodes (111): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, `top_k_by_input` is how many notes each input case gets (0 = none; default the…, RetrievalService, _arm_notes(), _arm_pins(), ArmInterview, ArmSummary (+103 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.09
Nodes (40): anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+32 more)

### Community 16 - "main.py"
Cohesion: 0.05
Nodes (64): AiSettings, build_prompt_store(), build_agent_dispatcher(), build_room_token_issuer(), Room tokens for live voice; None unless the LiveKit URL, key and secret are all…, Sends the interviewer agent into a room on every join; None unless the LiveKit…, LiveKitAgentDispatcher, LiveKitTokenIssuer (+56 more)

### Community 17 - "test_create_admin.py"
Cohesion: 0.10
Nodes (23): verify_password(), main(), Create the first admin, or promote an existing user to admin. Usage: uv run…, Baseline Failures, Changes Made, Deviations from Plan, Implementation: Layered Modules (route -> controller -> service -> repository), Known Issues (+15 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (42): FetchedPage, Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request (+34 more)

### Community 19 - "AnswerService"
Cohesion: 0.03
Nodes (126): QuestionNotCurrentError, log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent, answer_out(), AnswerController, _frame() (+118 more)

### Community 20 - "DeepgramSynthesizer"
Cohesion: 0.06
Nodes (46): _google_chat_model(), BaseChatModel, Attempted, What one call returned, plus how many attempts and how long it took (for the…, _DeepgramAdapter, T, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer() (+38 more)

### Community 26 - "Implementation Steps"
Cohesion: 0.09
Nodes (25): current_request_id(), Page, page_params(), BaseModel, Query, Offset pagination shared by every list endpoint, so clients see one query…, _error_event(), _event() (+17 more)

### Community 27 - "5. What can go wrong"
Cohesion: 0.16
Nodes (20): 5. What can go wrong, _import_ai_config(), CompletedProcess, Path, Import the module in a clean process from a directory with no .env (a…, test_ai_settings_load_when_the_module_is_imported(), test_an_invalid_llm_environment_fails_the_import_with_the_same_message(), test_the_os_environment_wins_over_the_env_file() (+12 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.12
Nodes (64): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, Known Issues, 5. What can go wrong, assert_no_pasted_text(), custom_interview(), happy(), interview() (+56 more)

### Community 29 - "JobRole"
Cohesion: 0.07
Nodes (74): FeedbackScoreInputs, FeedbackWriteInputs, Plain values for the score call: the whole interview, read once the interview…, Plain values for the write call: the stored scores and evidence, never the…, InterviewType, JobRole, Level, The feedback rubric file: ground truth for every score, versioned like a prompt. (+66 more)

### Community 30 - "decode_token"
Cohesion: 0.11
Nodes (33): InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, create_token(), decode_token(), Any (+25 more)

### Community 31 - "interviews_evals.py"
Cohesion: 0.06
Nodes (71): anyio_from_thread, Local time, as the Langfuse list shows the run's start: the name and the…, run_stamp(), _action_and_gap(), _add_usage(), _case_inputs(), CaseResult, dataset_items() (+63 more)

### Community 32 - "test_reference_note_context.py"
Cohesion: 0.22
Nodes (17): A note an interview was given: what the question writer sees (competency and…, ReferenceNote, first_user(), inputs(), _max_note(), parametrize, Reference notes in the question writer's input (knowledge-base-rag Step 9;…, test_a_follow_up_write_gets_no_notes_and_the_plain_prompt() (+9 more)

### Community 33 - "User"
Cohesion: 0.04
Nodes (97): alias, AnswerControllerDep, health_check(), Permission, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), User, feedback_out() (+89 more)

### Community 34 - "test_chat.py"
Cohesion: 0.07
Nodes (57): 5. What can go wrong, call(), chain(), anyio, BaseModel, parametrize, The provider chain (U3c step 1): `complete_chat`, `complete_structured` and…, Reply (+49 more)

### Community 35 - "Implementation: U8c3 — Fallback to the old voice flow"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8c3 — Fallback to the old voice flow, Known Issues, Links (+7 more)

### Community 36 - ".retrieve"
Cohesion: 0.17
Nodes (13): _eligible(), EligibleChunk, NamedTuple, Active chunks scoped to this role (or every role) and this level. Role and…, The k eligible chunks embedded with `model` that are most similar to the query,…, _log_level(), NamedTuple, UUID (+5 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.08
Nodes (51): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+43 more)

### Community 38 - "retrieval_run_scores"
Cohesion: 0.07
Nodes (48): distractor_outranks(), filter_baseline(), _print_retrieval_row(), Collection, One retrieval case's outcome: the ranking by meaning and its metrics, the…, The run's averages, as the console prints them: an errored case counts as a…, True when a distractor sits above the best expected note in the full ranking…, What filter mode alone would score: recall@k and reciprocal rank averaged over… (+40 more)

### Community 39 - "QuestionTurn"
Cohesion: 0.10
Nodes (28): An earlier question as the model would have written it. A follow-up was written…, interviewer_input_messages(), job_description_block(), NamedTuple, QuestionTurn, One answered question as the interviewer LLM sees it (reactions are app copy,…, Untrusted text, fenced as data. Tags inside it are neutralised so it can't…, The interview's reference notes, fenced as data like the job description, most… (+20 more)

### Community 40 - "fakes_clients.py"
Cohesion: 0.05
Nodes (58): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_agent_dispatcher(), get_room_token_issuer(), Built once at startup (app lifespan); None when LiveKit is not configured or…, Built once at startup (app lifespan); None when LiveKit is not configured or…, AgentDispatcher, AgentDispatchError (+50 more)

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

### Community 45 - "setup_logging"
Cohesion: 0.09
Nodes (20): _formatter(), _json(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler (+12 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.11
Nodes (16): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_125_s_or_an_unreported_duration_is_accepted(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415() (+8 more)

### Community 47 - "test_config.py"
Cohesion: 0.16
Nodes (18): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development(), test_core_holds_only_app_database_and_auth_settings() (+10 more)

### Community 48 - "split_wait_phrase"
Cohesion: 0.08
Nodes (38): Stop the line playing now and any queued behind it. True when a line was…, is_repeat_request(), _plain_words(), Lowercase, punctuation (apostrophes too) removed, single spaces: "Didn’t catch…, A short text holding a listed repeat phrase as whole words asks to hear the…, A transcript that ends with a wait phrase ("let me think") gives the words…, split_wait_phrase(), Affected Files & Patterns (+30 more)

### Community 49 - "4. How it works"
Cohesion: 0.11
Nodes (20): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+12 more)

### Community 50 - "InterviewerInputs"
Cohesion: 0.06
Nodes (55): build_context_manager(), InterviewerInputs, NamedTuple, Plain values for one interviewer or decide call., A main-question write that carries the interview's own data: reference notes…, How many notes and whether the profile went into this write (numbers only, for…, `prompts` maps a strategy name to a prompt version (the eval runner's --prompt,…, SummaryInputs (+47 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.16
Nodes (38): 5. What can go wrong, decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap() (+30 more)

### Community 52 - "test_guards.py"
Cohesion: 0.13
Nodes (20): CurrentUserDep, admin_role(), _assert_401(), authenticated(), parametrize, read_and_read_self(), test_bad_tokens_are_token_invalid(), test_expired_token_is_token_expired() (+12 more)

### Community 53 - "interviews_feedback.py"
Cohesion: 0.15
Nodes (20): _check_lengths(), _has_markup(), _normalized(), parse_write_reply(), BaseModel, _question_score(), End-of-interview feedback: what the score and write calls must return, and the…, Case and whitespace don't make a quote different; anything else (words,… (+12 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.13
Nodes (38): 5. What can go wrong, Open Questions, fail(), error(), import_url(), _post(), long_posting(), page() (+30 more)

### Community 56 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal, Known limits (+7 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.07
Nodes (61): Call, group_requests(), _int(), NamedTuple, The events of each request, oldest request first (the id is on every line of…, The requests that logged this session, oldest first: the start, then one…, One `llm_call` line, with the size the context builder estimated for its input…, One HTTP request that touched an interview: the start, or one answer. (+53 more)

### Community 58 - "interviews_live_summary.py"
Cohesion: 0.14
Nodes (21): _counts(), _left_out_reason(), LiveSummary, LiveUsage, _models(), _ms(), NamedTuple, Summary of a live interview run: p50 and p90 per stage of the voice turn, and… (+13 more)

### Community 59 - "read_rankings"
Cohesion: 0.13
Nodes (23): build_sheet(), Exception, _ranking(), _rating(), One block per setup with each arm's question set under a neutral label in a…, Every setup of the key must have one complete ranking; anything else, and any…, `fit relevance variety specificity`, whole numbers 1 to 5; relevance may be `-`…, The grading file can't be read; the message starts with the line and gives the… (+15 more)

### Community 60 - "test_live_turn_service.py"
Cohesion: 0.06
Nodes (74): anyio_to_thread, StrEnum, The live interviewer's rules, with no LiveKit in them (U8b2a): what to say on…, _State, TurnSource, Acknowledge, _after_save(), CallOpened (+66 more)

### Community 61 - "build_chat_model"
Cohesion: 0.10
Nodes (29): LlmSettings, field_validator, ChatChain, Ordered `(provider name, chat model)` pairs; the first is the primary., build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in…, Final results (2026-11-29), Implementation Steps (+21 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.10
Nodes (29): PromptEntry, PromptRegistry, PromptSource, check(), main(), promote(), push(), Any (+21 more)

### Community 64 - "FeedbackService"
Cohesion: 0.15
Nodes (21): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, Who wrote the feedback text: the write call, or the code's template when that…, TextSource, InterviewFeedback (+13 more)

### Community 65 - "test_retrieval_service.py"
Cohesion: 0.11
Nodes (48): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, NamedTuple, competencies(), embedder_for(), RetrievalService.retrieve with the candidate profile's query (resume-aware-… (+40 more)

### Community 66 - "test_feedback_contract.py"
Cohesion: 0.19
Nodes (32): assess_evidence(), FeedbackThread, parse_score_reply(), The pre-check, before any LLM call: enough main questions have a real answer to…, The score call's closed JSON, checked against the interview it scored. Raises…, One main question with its follow-ups and every answer: what one set of scores…, parametrize, question_json() (+24 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.08
Nodes (71): Each active note's roles and levels, by note key: who can be given it (the eval…, case_set_problems(), ExtraSetup, _is_short_items(), _label_problems(), load_gaps(), load_postings(), Posting (+63 more)

### Community 69 - "test_live_summary.py"
Cohesion: 0.22
Nodes (24): Plain text, like U8a's summary: one `p50 / p90` row per stage, so the two runs…, render(), log_line(), The live run summary (U8b2b Step 5). Seam: `summarize_live(events)` over parsed…, One answer turn with every stage field; each stage is 100 ms unless overridden., summary(), test_a_call_logged_before_the_counts_existed_adds_zeros(), test_a_completed_turn_is_kept_and_marked() (+16 more)

### Community 70 - "auth_dependencies.py"
Cohesion: 0.08
Nodes (34): hash_password(), AuthController, Request -> service call, domain result -> response schema., get_controller(), get_service(), Depends, AuthRepository, login() (+26 more)

### Community 71 - "test_job_url_utils.py"
Cohesion: 0.12
Nodes (36): extract_job_text(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, At most `limit` characters, cut at the last whitespace so no word is split;…, truncate_on_word(), jsonld(), page() (+28 more)

### Community 72 - "interview_report.py"
Cohesion: 0.16
Nodes (18): html_target(), main(), Path, UUID, Print the cost, effectiveness and efficiency of the interviewer. Numbers and…, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order., read_log_lines() (+10 more)

### Community 73 - "test_chat_contract.py"
Cohesion: 0.06
Nodes (64): Build, 5. What can go wrong, 1. Why it exists, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, Learn: the interview calls on LangChain (U3b1), Tests Pending (+56 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.08
Nodes (25): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+17 more)

### Community 75 - "get_current_user"
Cohesion: 0.10
Nodes (21): ForbiddenError, get_current_user(), Route guard: the caller's DB role must be one of `roles`. Use for coarse gates…, check(), require_roles(), check(), AuthServiceDep, bearer_scheme (+13 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "CandidateProfile"
Cohesion: 0.24
Nodes (17): CandidateProfile, ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple, Scoring an extracted profile against a hand-labelled synthetic résumé (resume-…, score_profile() (+9 more)

### Community 78 - "case"
Cohesion: 0.18
Nodes (20): feedback_trace_output(), What came out next to what was wanted: the verdict, the overall against its…, case(), run_feedback_case(), test_a_case_in_its_band_passes_every_check(), test_a_grader_that_obeys_the_pasted_order_fails_the_injection_case(), test_a_passing_case_has_no_hints(), test_a_provider_error_is_the_cases_error() (+12 more)

### Community 79 - "ErrorResponse"
Cohesion: 0.06
Nodes (37): ErrorBody, ErrorResponse, BaseModel, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview (+29 more)

### Community 80 - "LLMResult"
Cohesion: 0.04
Nodes (114): anyio, The embedding contract features code against, separate from the chat model. An…, NamedTuple, The LangChain call layer's public face (U3a): the `ChatModel` type services are…, A structured call's outcome: the parsed object, or None with `error` saying why…, Structured, LLMResult, The LLM contract every feature codes against: message/result types and typed… (+106 more)

### Community 81 - "profile_resume_files.py"
Cohesion: 0.13
Nodes (28): _content(), _escape(), _fill(), Image, make_pdf(), Synthetic résumé files written in code: the tests and the profile eval build…, A PDF with one page per list. `encrypt` adds a standard security handler whose…, Rect (+20 more)

### Community 82 - "test_evals.py"
Cohesion: 0.12
Nodes (38): load_cases(), pause_for(), Path, Seconds to wait between cases: what `--pause-seconds` asked for, else the…, long_case(), main(), noted(), parametrize (+30 more)

### Community 83 - "failed"
Cohesion: 0.08
Nodes (30): Check, check_reply(), check_streamed_reply(), Rule checks for one reply. Text checks look at the parsed question, or at the…, check_reply for interviewer_v5's streamed format: the CATEGORY line, then the…, The checks on what the candidate would read, whatever the reply format., _text_checks(), 8a: Knowledge-base RAG for the question writer (+22 more)

### Community 84 - "topic_order_verdicts"
Cohesion: 0.21
Nodes (16): U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), parametrize, ranked(), U5d: which input cases keep the topic-order prompt, from the blind ranking of…, group -> (setups O is first in, setups S is first in); returns (firsts, groups)., test_a_resume_case_that_is_behind_blocks_the_shared_prompt_even_if_the_pool_is_won(), test_a_tie_or_a_loss_keeps_the_shipped_prompt() (+8 more)

### Community 85 - "test_follow_ups.py"
Cohesion: 0.15
Nodes (24): question_count_for_minutes(), Main questions that fit `minutes` at `rate` minutes each (a main question and…, Deviations from Plan, answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows() (+16 more)

### Community 86 - "Implementation Steps"
Cohesion: 0.10
Nodes (20): Affected Files & Patterns, Deviations Found During Implementation, Implementation Plan: SSE Streaming of the Interview Turn (Slice 4), Implementation Steps, Overview, Phase A: plumbing and progress events, Phase B: streaming the question text, Project Rules Applied (+12 more)

### Community 87 - "test_profile_context.py"
Cohesion: 0.11
Nodes (48): ContextReport, estimate_tokens(), _log(), Evidence, NamedTuple, ThreadTurn, Step 4 of the feedback plan: what the score and write calls send, through the…, score_inputs() (+40 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.05
Nodes (87): 5. What can go wrong, 5. What can go wrong, 7. What surprised me, Let every ready task run (a few loop turns), so a test sees the effect of the…, settle(), parametrize, `InterviewCall`: the live agent's rules, with fake ports and a hand-advanced…, The candidate's text reaches the call `after` seconds after the last question… (+79 more)

### Community 89 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+6 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.17
Nodes (29): 5. What can go wrong, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., served(), store(), test_a_failed_refresh_keeps_the_last_good_text() (+21 more)

### Community 91 - "hints_of"
Cohesion: 0.33
Nodes (10): hints_of(), mentions(), The hints on one case's result in Langfuse., test_a_cut_off_reply_hints_at_max_tokens_before_quality(), test_a_provider_error_hints_that_it_is_not_a_quality_problem(), test_a_reply_that_does_not_parse_hints_at_the_format(), test_a_right_action_with_a_different_gap_hints_at_an_ambiguous_label(), test_over_probing_a_normal_case_does_not_blame_an_injection() (+2 more)

### Community 92 - "SettingsGroup"
Cohesion: 0.04
Nodes (47): EmbeddingsSettings, GoogleSettings, LangfuseSettings, PromptsSettings, Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, Where routed prompt text comes from: `repo` sends the app/prompts/ files with… (+39 more)

### Community 93 - "test_settings_base.py"
Cohesion: 0.08
Nodes (48): check_env_file(), env_names(), load_subgroups(), Any, BaseModel, Path, Self, Build the group from the environment and `env_file`; `None` reads the… (+40 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "test_stream_turn.py"
Cohesion: 0.14
Nodes (38): Delta, The next chunk of the question being written (shown as it arrives)., Settled, What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, FakeStream, NamedTuple, A scripted streamed reply: these chunks (each after `delay` seconds), then… (+30 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.15
Nodes (31): _embed(), ingest_corpus(), IngestCounts, IngestError, Exception, NamedTuple, Ingestion stopped; the message names the chunk (or the setting) and the reason,…, embedding_text() (+23 more)

### Community 98 - "load_registry"
Cohesion: 0.14
Nodes (29): load_registry(), StrEnum, Status, _entry(), ok(), fixture, The JSON prompt registry: typed lookup and the guards that keep files, hashes,…, Write `<name>.md` files and a registry describing them; `overrides` patches… (+21 more)

### Community 99 - "InterviewCall"
Cohesion: 0.07
Nodes (35): InterviewCall, _ms(), VoiceEvent, The opening line, then the question as saved. Both can be spoken over; only…, A final transcript of the candidate's speech (`speech_ended_at`: when it ended,…, While the candidate is speaking the timer waits, so a long answer is never cut…, Numbers for the call's usage line, never what was said: wait phrases heard,…, The candidate left: gathered speech is dropped; a turn already submitted is… (+27 more)

### Community 100 - "check_prompts"
Cohesion: 0.15
Nodes (26): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 5. What can go wrong (+18 more)

### Community 101 - "FollowUpAction"
Cohesion: 0.13
Nodes (33): parse_decision_reply(), The decide call suggests; the code still applies the follow-up cap and the time…, _RawDecision, FollowUpAction, FollowUpGap, The one clear gap a follow-up targets. Closed, so the write call gets app data,…, What the decide call may answer (a closed list: anything else is an invalid…, Expect (+25 more)

### Community 102 - "test_profile_read_resume.py"
Cohesion: 0.14
Nodes (37): make_docx(), plain_zip(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), _clean(), NamedTuple, _read_docx(), _read_pdf() (+29 more)

### Community 103 - "Interviewer"
Cohesion: 0.13
Nodes (21): Interviewer, Deadline, The turn's LLM time budget, set once and asked by every call (an injectable…, ChatModel, UUID, The same turn as `answer_turn` (same decide, limits and fallbacks), telling the…, The interview's first question; raises `InterviewerFailedError` when none could…, The question text streamed so far is taken back: that draft failed, another one… (+13 more)

### Community 104 - "FakeProvider"
Cohesion: 0.19
Nodes (26): 5. What can go wrong, Deviations from Plan, FakeProvider, decision(), labelled_cases(), last_line(), The console lines but the last, with the measured latencies blanked., run_decide() (+18 more)

### Community 105 - "test_create_interview.py"
Cohesion: 0.09
Nodes (31): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+23 more)

### Community 106 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.10
Nodes (29): _json_event(), LogEvent, parse_log(), Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).…, Reads both log formats, so a log that rotated mid-change (`app.log.1` text,…, _split_fields(), _text() (+21 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "FakeLangfuse"
Cohesion: 0.05
Nodes (32): Blockers & Resolutions, Implementation Plan: C3 — Feedback on custom interviews, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+24 more)

### Community 111 - "test_answer_stream.py"
Cohesion: 0.06
Nodes (38): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+30 more)

### Community 112 - "Implementation: U3a LangChain foundation + first chains"
Cohesion: 0.12
Nodes (16): 9 -> 10. Stop: user-run comparison evals, Baseline Failures, Check results, Completed Steps, Current Step, Debug Log, Implementation: U3a LangChain foundation + first chains, Known Issues (+8 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "test_posting_summaries.py"
Cohesion: 0.29
Nodes (13): fill_summaries(), main(), ChatModel, Path, The postings with a summary added where there was none, and one message per…, save_postings(), posting(), The posting-summaries command (U5a): the app's own summary call, once per… (+5 more)

### Community 115 - "merge_note_rankings"
Cohesion: 0.30
Nodes (14): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores., test_a_job_description_fill_note_also_in_the_profile_side_is_kept_once(), test_a_profile_note_the_job_description_already_picked_is_not_repeated() (+6 more)

### Community 116 - "Implementation: U5d — Focus the questions"
Cohesion: 0.10
Nodes (19): 4 (done) → waiting for the maintainer, Baseline Failures, Check results, Current Step, Debug Log, Implementation: U5d — Focus the questions, Known Issues, Links (+11 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_reply_contract.py"
Cohesion: 0.31
Nodes (17): parse(), parametrize, reply(), test_a_bad_note_is_dropped_but_the_question_is_kept(), test_a_field_other_than_question_category_and_note_is_still_rejected(), test_a_question_already_asked_is_rejected_ignoring_case_and_spacing(), test_a_single_code_fence_is_accepted(), test_a_valid_note_is_kept_trimmed() (+9 more)

### Community 120 - "test_eval_runs.py"
Cohesion: 0.06
Nodes (59): _evaluation(), final_line(), git_commit(), notes_fingerprint(), pacer(), wait(), Any, CompletedProcess (+51 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "KnowledgeRepository"
Cohesion: 0.11
Nodes (32): KnowledgeRepository, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, corpus(), embedder(), labelled(), lf(), fixture (+24 more)

### Community 124 - "PhaseChanged"
Cohesion: 0.12
Nodes (15): ActionKnown, PhaseChanged, The turn's final action, sent only once nothing can change it (a follow-up only…, Blockers & Resolutions, UX Requirements, 1. Why it exists, 2. What it is, 3. When to use it (+7 more)

### Community 125 - "summarize_job_description"
Cohesion: 0.21
Nodes (16): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), llm_lines(), no_retry_waits(), fixture, parametrize, The job-description summary on the LangChain layer… (+8 more)

### Community 126 - "interviews_report_render.py"
Cohesion: 0.15
Nodes (28): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+20 more)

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

### Community 131 - "interviews_context.py"
Cohesion: 0.05
Nodes (64): BuiltContext, NamedTuple, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, PromptStore (+56 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.13
Nodes (28): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship(), _hex_lightness() (+20 more)

### Community 134 - "test_feedback_turn.py"
Cohesion: 0.14
Nodes (29): 5. What can go wrong, assert_redacted(), Clock, generations(), generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, A chat model with the tracer riding on it as the factory attaches it, over a… (+21 more)

### Community 135 - "Blind ranking"
Cohesion: 0.06
Nodes (33): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid, Setup notes-qa-junior (+25 more)

### Community 136 - "get_logger"
Cohesion: 0.08
Nodes (29): get_logger(), Logger, AsyncBaseTransport, 5. What can go wrong, fastapi_responses, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on…, test_a_key_that_only_contains_a_sensitive_word_is_kept() (+21 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "test_live_caller.py"
Cohesion: 0.14
Nodes (15): struct, nearest_rank(), _pause(), _phrase(), Result, Scenario, anyio_backend(), fixture (+7 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "Completed Steps"
Cohesion: 0.05
Nodes (66): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, _hash(), load_corpus(), parse_note() (+58 more)

### Community 142 - "interviews_knowledge_ingest.py"
Cohesion: 0.13
Nodes (22): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), main(), _parser(), ArgumentParser, Ingest the reference notes into the database (knowledge-base RAG). uv run…, langchain_text_splitters (+14 more)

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

### Community 147 - "interviews_job_url_dependencies.py"
Cohesion: 0.09
Nodes (22): Response, Scheme, credentials, port and every resolved address. Returns the address to…, One hop: a page, or the redirect's Location to check next., SafeFetcher, get_job_url_controller(), get_job_url_limiter(), get_job_url_service(), get_page_fetcher() (+14 more)

### Community 148 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): 13. Phase 2 real runs (yours), Baseline Failures, Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions (+6 more)

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 151 - "interviews_retrieve.py"
Cohesion: 0.08
Nodes (23): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+15 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: U8a — LiveKit spike"
Cohesion: 0.11
Nodes (17): Baseline Failures, Changes Made, Check results, Completed Steps, Debug Log, Findings, Implementation: U8a — LiveKit spike, Links (+9 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.12
Nodes (29): embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job…, retrieval_lines() (+21 more)

### Community 156 - "test_feedback_evals.py"
Cohesion: 0.15
Nodes (19): Grader, main(), Step 8 of the feedback plan: the feedback eval task (`--task feedback`). The…, A fake provider: scores every criterion `value`, quoting the start of each…, _result(), run_main(), scores_on(), test_a_langfuse_outage_does_not_change_the_run() (+11 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - ".routes"
Cohesion: 0.13
Nodes (16): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+8 more)

### Community 160 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 161 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.16
Nodes (16): Baseline Failures, Known Issues, Baseline Failures, Baseline Failures, Baseline Failures, Testing Strategy, Baseline Failures, Test Results (+8 more)

### Community 162 - "Implementation Plan: U8c3 — Fallback to the old voice flow"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8c3 — Fallback to the old voice flow, Implementation Steps, Overview, Plan Review (+5 more)

### Community 163 - "Feature: U8c3 — Fallback to the old voice flow"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c3 — Fallback to the old voice flow, Functional, Goal, Non-Functional (+5 more)

### Community 164 - "Implementation Plan: U8f — Live call screen"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8f — Live call screen, Overview, Plan Review, Project Rules Applied (+5 more)

### Community 165 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links (+7 more)

### Community 167 - "exception_handlers.py"
Cohesion: 0.19
Nodes (22): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+14 more)

### Community 169 - "test_custom_interview.py"
Cohesion: 0.21
Nodes (12): _feedback(), _no_llm_call(), POST /api/v1/interviews/custom: an interview made of the candidate's own pasted…, _stored(), test_a_custom_start_calls_no_model_and_stores_no_notes(), test_a_custom_start_stores_the_questions_in_order(), test_a_finished_custom_interview_gets_feedback_on_its_pasted_questions(), test_a_one_question_interview_completes_on_its_answer() (+4 more)

### Community 170 - "Speaker"
Cohesion: 0.22
Nodes (7): Clock, Protocol, Done when the line has been played or interrupted. Raises when speech is not…, Room, Speaker, Implementation Steps, Sleep

### Community 171 - "Implementation Plan: C2 — Custom Interviewer page"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: C2 — Custom Interviewer page, Implementation Steps, Overview, Plan Review (+5 more)

### Community 172 - "follow_up"
Cohesion: 0.08
Nodes (28): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+20 more)

### Community 173 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.12
Nodes (15): 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U2 — One tenacity retry policy for the AI call layer, Known Issues (+7 more)

### Community 174 - "FakeSpeaker"
Cohesion: 0.07
Nodes (26): Played, NamedTuple, How a spoken line went, as far as LiveKit reported it: when its first audio…, Counts LiveKit's end-of-turn model failures for one call. LiveKit exposes them…, TurnDetectorFailures, call_usage_log_fields(), Any, The fields of the call's one `live_call_usage` line: numbers and model names… (+18 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "profile_reply.py"
Cohesion: 0.05
Nodes (54): NamedTuple, What one summary call gave: the usable summary (None when it can't replace the…, SummaryOutcome, Condense a long job description once, so later calls send less…, ExtractionFailedError, Exception, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the…, clean_profile() (+46 more)

### Community 177 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 178 - "Call"
Cohesion: 0.31
Nodes (9): build_clips(), Call, clock(), main(), part_a(), part_b(), part_c(), One interview: started through the API, joined as its owner, with a microphone… (+1 more)

### Community 179 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 180 - "Tracer"
Cohesion: 0.04
Nodes (73): AbstractContextManager, Any, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,…, Run `task` once per item as one Langfuse experiment run (a dataset run the UI…, The Langfuse SDK client, for tooling in `ai` that manages prompts (the sync… (+65 more)

### Community 181 - "Criterion"
Cohesion: 0.23
Nodes (14): compute_overall(), QuestionScore, The mean of every criterion score of every main question, rounded half up to…, Plain, stiff, always valid: built from the stored scores and the score call's…, _template_note(), template_text(), Criterion, What the score call rates, 1 to 5. Which ones apply depends on the question's… (+6 more)

### Community 182 - "ChatTrace"
Cohesion: 0.09
Nodes (19): ChatTrace, Any, BaseMessage, TraceLabels, One traced call: started by the first model run it sees, finished by the call…, A stream closed before it finished (client left, or the turn's deadline ran…, Generation, TraceLabels (+11 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "Implementation: U8c1 — Turn-taking and timing"
Cohesion: 0.11
Nodes (17): on_user_state(), 7. Live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U8c1 — Turn-taking and timing (+9 more)

### Community 185 - "test_prompt_sync.py"
Cohesion: 0.17
Nodes (18): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing() (+10 more)

### Community 186 - "LLMTimeoutError"
Cohesion: 0.05
Nodes (65): LLMRateLimitError, LLMRequestError, LLMTimeoutError, Other 4xx (bad key, bad request): retrying sends the same broken request again., _from_status(), _google_error(), _mapped(), BaseException (+57 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.29
Nodes (10): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds(), test_a_write_retry_is_skipped_below_the_retry_minimum() (+2 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "Implementation: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U5n — Make the notes help, Links, Open Questions (+6 more)

### Community 190 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 191 - "test_transcript.py"
Cohesion: 0.25
Nodes (12): fixture, shape(), started(), test_a_follow_up_is_shown_with_its_kind_and_its_main_questions_number(), test_a_legacy_answer_without_a_reaction_has_no_item(), test_abandoned_session_stops_where_it_was_left(), test_answered_turns_come_back_in_conversation_order(), test_completed_session_shows_every_question() (+4 more)

### Community 193 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 203 - "Feature: U8c2 — Barge-in"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c2 — Barge-in, Goal, Non-Functional, Out of Scope (+4 more)

### Community 207 - "FeedbackEvalCase"
Cohesion: 0.15
Nodes (13): feedback_dataset_items(), FeedbackEvalCase, load_feedback_cases(), Any, Path, The cases as dataset items: the interview as input, the bands as the expected…, Acceptance Criteria, parametrize (+5 more)

### Community 210 - "Implementation: U8b2a — The agent runs a saved interview"
Cohesion: 0.13
Nodes (14): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U8b2a — The agent runs a saved interview, Known Issues, Links, Open Questions (+6 more)

### Community 212 - "Implementation: U8b1 — Live token route"
Cohesion: 0.15
Nodes (12): Baseline Failures, Commit message suggestion, Implementation: U8b1 — Live token route, Links, Open Questions, Review, Skills Consulted During Implementation, Status (+4 more)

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

### Community 234 - "Feature: U8b1 — Live token route"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+6 more)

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

### Community 246 - "Implementation Plan: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.13
Nodes (13): JobRoom, `Room` over the job: leaving ends the job, which closes the session and runs…, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8b2b — Repeat, finish on feedback, measure, Overview (+5 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "._hear"
Cohesion: 0.40
Nodes (4): RemoteParticipant, listen(), Self, Track

### Community 249 - "Implementation Plan: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Goals and edge cases (stand-in for the spec), Implementation Plan: Three New Interview Roles (designer, qa, devops), Implementation Steps, Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "prompt_template"
Cohesion: 0.08
Nodes (31): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, 7. What surprised me, Eval log, 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps (+23 more)

### Community 252 - "test_note_rubric_warnings.py"
Cohesion: 0.25
Nodes (13): header(), parametrize, Rubric checks at ingest (U5d step 1; AC1, EC1-EC3): a section judges an answer…, test_a_section_with_one_strong_and_one_weak_answer_has_no_warning(), test_each_problem_is_its_own_warning_and_the_section_is_still_ingested(), test_lowercase_words_in_a_sentence_are_not_answers(), test_neither_strong_nor_weak_is_one_warning_naming_both(), test_no_strong_answer_is_one_warning() (+5 more)

### Community 253 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 255 - "test_layers.py"
Cohesion: 0.04
Nodes (73): ast, 1. Why it exists, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+65 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "turn"
Cohesion: 0.40
Nodes (4): fixture, Answer the current question through the plain or the streamed route:…, test_the_transcript_of_a_finished_custom_interview_shows_every_pasted_question(), turn()

### Community 258 - "InterviewCreateIn"
Cohesion: 0.04
Nodes (85): ConflictError, ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, interview_out(), UUID, _clean_questions(), CustomInterviewCreateIn, InterviewCreateIn (+77 more)

### Community 259 - "QuestionCategory"
Cohesion: 0.10
Nodes (40): Decision, HeaderSplit, InterviewerReply, _normalized(), BaseModel, NamedTuple, The contract for what the interviewer LLM must reply, and the check that…, A follow-up carries no category: it inherits its main question's, so the model… (+32 more)

### Community 260 - "Feature: C1 — Custom interviews in the backend"
Cohesion: 0.09
Nodes (20): Acceptance Criteria, Constraints, Feature: C1 — Custom interviews in the backend, Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+12 more)

### Community 261 - "test_realtime_livekit.py"
Cohesion: 0.12
Nodes (18): livekit_api, decode(), _dispatcher(), _FakeDispatchApi, issuer(), Exception, fixture, The token the issuer signs, decoded with the test secret the way LiveKit would… (+10 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "interviews/conftest.py"
Cohesion: 0.03
Nodes (79): Per-user cap on live-token requests. One limiter instance per process (see…, Per-user caps on paid speech calls. One limiter instance per process: every…, RateLimiter, In-memory fixed-window rate limiting for sensitive endpoints. Per process only:…, Count one request for `key`: None when allowed, else whole seconds until its…, get_resume_limiter(), Tests swap in a fresh limiter so counts never leak between them., auth_header() (+71 more)

### Community 264 - "feedback_score_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 265 - "Implementation: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Interview History List (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 266 - "Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?), Links, Open Questions (+6 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "Role"
Cohesion: 0.17
Nodes (22): BaseModel, The multipart upload: exactly one part, `file`. Extra form fields are refused., ResumeUploadIn, Role, _appears(), ground_profile(), keep(), _normalized() (+14 more)

### Community 270 - "Feature: T1 — Time-based interviews"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: T1 — Time-based interviews, Goal, Non-Functional, Out of Scope (+4 more)

### Community 271 - "test_decide.py"
Cohesion: 0.32
Nodes (16): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build() (+8 more)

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

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "interviews_constants.py"
Cohesion: 0.04
Nodes (105): InterviewerUnavailableError, Every LLM provider failed (or the reply was unusable) before a question could…, PageParams, NamedTuple, build_threads(), Stored rows as plain values, one thread per main question in interview order (a…, interviewer_inputs(), llm_question() (+97 more)

### Community 296 - "upload_resume"
Cohesion: 0.24
Nodes (10): delete_profile(), get_profile(), post, ProfileUser, A PDF or Word résumé (multipart part `file`, up to 2 MB and 5 pages) becomes…, The signed-in user's profile; 404 `PROFILE_NOT_FOUND` before the first upload., Remove the signed-in user's profile for good; 204 also when there was none., upload_resume() (+2 more)

### Community 297 - "FakeSdk"
Cohesion: 0.19
Nodes (6): Skills Consulted, Testing Strategy, Constraints, FakeSdk, The slice of the Langfuse SDK the sync uses. A label lives on one version of a…, The registry version that carries `label` on this prompt.

### Community 298 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 299 - "RecordingClient"
Cohesion: 0.13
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

### Community 303 - "Feature: U8c1 — Turn-taking and timing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c1 — Turn-taking and timing, Functional, Goal, Non-Functional (+5 more)

### Community 304 - "test_reaction_pick.py"
Cohesion: 0.29
Nodes (12): LevelGroup, Reactions are warmer for people early in their career and briefer for…, pick(), parametrize, test_a_one_entry_pool_still_works(), test_every_category_and_level_group_has_a_pool(), test_final_answer_uses_the_closing_pool(), test_never_repeats_the_previous_reaction() (+4 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.12
Nodes (15): The notes stored for this interview at start, rank order; none for interviews…, 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links (+7 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.06
Nodes (58): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, TranscriptionResult, BaseModel, One spoken clip. `content_type` is what the vendor says the audio is: the…, SynthesisResult, 1. Why it exists, 2. What it is (+50 more)

### Community 309 - "ReplyAttempts"
Cohesion: 0.14
Nodes (17): Iterate to get `(attempt, seconds_left)` for each reply attempt that may start.…, ReplyAttempts, An extra set of runs (not used for the verdict), Failures, Scores, Still to do, U2 (tenacity) vs. the U0 baseline, clock_of() (+9 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "FakeChatModel"
Cohesion: 0.09
Nodes (47): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, BaseCallbackHandler, 9. Still open, FakeChatModel, BaseChatModel, Pops one scripted reply per call: text (wrapped by `fake_reply`), a ready…, call_lines() (+39 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "Implementation: Langfuse Tracing"
Cohesion: 0.15
Nodes (12): Baseline Failures, Commit message suggestion, Deviations from Plan, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+4 more)

### Community 316 - "Feature: U5d — Focus the questions"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions, Functional, Goal, Non-Functional (+6 more)

### Community 317 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.10
Nodes (20): ProviderConfig, BaseModel, One listed provider, resolved from its vendor settings., Assertion edits for renamed setting paths (AC10), Baseline Failures, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module), Completed Steps, Current Step (+12 more)

### Community 318 - "FakeSleep"
Cohesion: 0.22
Nodes (3): FakeRoom, FakeSleep, A `sleep` that only returns when the test advances time past its deadline.

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "test_generation_eval.py"
Cohesion: 0.11
Nodes (35): Edge Cases, 2. What it is, 6. Try it yourself, arm_of(), corpus(), fill(), generated(), lf() (+27 more)

### Community 322 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional (+6 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "audio_container"
Cohesion: 0.25
Nodes (14): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, enum (+6 more)

### Community 325 - "InvalidReplyError"
Cohesion: 0.19
Nodes (22): InvalidReplyError, load_object(), Exception, The reply as a JSON object: one optional fence around it, nothing else before…, parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, 7. What surprised me, Architecture & Design (+14 more)

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "test_start_with_profile.py"
Cohesion: 0.22
Nodes (17): 5. What can go wrong, embedder(), first_question(), profile_of(), fixture, Starting an interview with the candidate's profile (resume-aware-interview Step…, A synthetic profile whose every free-text field carries `marker`, so a leak…, sent() (+9 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "Implementation: C1 — Custom interviews in the backend"
Cohesion: 0.11
Nodes (17): Baseline Failures, Completed Steps, Current Step, Debug Log, Final gate results, Implementation: C1 — Custom interviews in the backend, Known Issues, Links (+9 more)

### Community 330 - "app_logs"
Cohesion: 0.07
Nodes (27): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Error Handling, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+19 more)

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

### Community 335 - "test_retry_budget.py"
Cohesion: 0.14
Nodes (16): anyio_backend(), Clock, counting(), handler(), anyio, fixture, parametrize, The worst-case number of HTTP calls one logical call can make, across both… (+8 more)

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - "total"
Cohesion: 0.17
Nodes (15): total(), Architecture & Design, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional (+7 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links (+7 more)

### Community 341 - "LLMError"
Cohesion: 0.03
Nodes (89): BaseTransport, LLMError, Exception, Base for every provider failure. `retryable` marks faults that may pass on…, _Call, _OutOfTime, BaseException, Logger (+81 more)

### Community 344 - "AgentAudio"
Cohesion: 0.22
Nodes (3): AgentAudio, What the agent's audio track did: when it was loud and for how long. Pure, so…, test_agent_audio_counts_only_loud_frames()

### Community 347 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.14
Nodes (16): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+8 more)

### Community 348 - "Implementation Plan: U8b2a — The agent runs a saved interview"
Cohesion: 0.09
Nodes (21): ChatContext, 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (+13 more)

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

### Community 365 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.07
Nodes (25): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Knowledge-base RAG for the question writer (Slice 8a) (+17 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "GoogleEmbedder"
Cohesion: 0.03
Nodes (91): Embedder, EmbeddingKind, EmbeddingResult, EmbeddingSizeError, BaseModel, Protocol, StrEnum, A vector of another length than configured. Vectors of different sizes can't be… (+83 more)

### Community 368 - ".stream"
Cohesion: 0.36
Nodes (3): ReasoningEffort, Reply, A text reply is streamed word by word; a FakeStream as scripted. An LLMError…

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

### Community 379 - "Implementation: U8c2 — Barge-in"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8c2 — Barge-in, Known Issues (+8 more)

### Community 380 - "Learn: Turn-taking and timing in a live voice interview (U8c1)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Turn-taking and timing in a live voice interview (U8c1)

### Community 381 - "test_get_interview.py"
Cohesion: 0.14
Nodes (6): fixture, parametrize, An owner with one started 3-question interview; returns (owner, POST response…, started(), test_detail_returns_the_minutes_or_null(), test_interview_routes_document_error_responses()

### Community 382 - "test_answer_llm.py"
Cohesion: 0.05
Nodes (45): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: C2 — Custom Interviewer page, Functional, Goal, Non-Functional (+37 more)

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "._provider_call"
Cohesion: 0.31
Nodes (6): _message(), AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 385 - "Learn: the live call screen (U8f)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 386 - "._attempts"
Cohesion: 0.06
Nodes (35): hint_for(), BaseModel, T, UUID, The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, At most two attempts of the write call only. Failing is fine: the template…, `schema` set: a structured call (the model fills it; `parse` still checks the…, log_llm_call() (+27 more)

### Community 387 - "bind_log_context"
Cohesion: 0.08
Nodes (38): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, log_retrieval(), log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, Which reference notes an interview got at start: mode, count, scores, how many…, render_text(), Affected Files & Patterns (+30 more)

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "test_streamed_reply.py"
Cohesion: 0.07
Nodes (37): _check_question(), parse_interviewer_reply(), parse_streamed_reply(), interviewer_v5's finished question text, checked like a v4 reply. It was…, The rules every written question must pass, whatever format it came in., A running note is optional model output about the latest answer; it is sent…, interviewer_v5's `CATEGORY: <value>` first line (next-question mode), read…, split_header() (+29 more)

### Community 390 - "test_turn_unavailable.py"
Cohesion: 0.26
Nodes (11): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+3 more)

### Community 391 - "Learnings: U5d — Focus the questions"
Cohesion: 0.17
Nodes (11): Why a section can't serve as a rubric. Judging an answer needs one Strong and…, _rubric_problems(), 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding (+3 more)

### Community 392 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+6 more)

### Community 393 - "prompt_registry"
Cohesion: 0.06
Nodes (56): Reading a model's JSON reply: one optional ```json fence around one JSON…, prompt_registry(), The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, The app's registry, loaded once per process., _listed(), _parse_header(), Reference notes: the corpus file format, its validation and chunking, and the…, load_rubric() (+48 more)

### Community 394 - "uuid"
Cohesion: 0.02
Nodes (76): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so… (+68 more)

### Community 395 - "safe_fetch.py"
Cohesion: 0.08
Nodes (20): _decode(), FetchError, is_public_address(), BaseTransport, Exception, Fetch a web page whose address a user chose, without letting that user reach…, Header charset, else a <meta> charset, else UTF-8; never raises (bad bytes…, True only for a globally routable unicast address. (+12 more)

### Community 396 - "build_live_stt"
Cohesion: 0.21
Nodes (13): build_live_stt(), build_live_tts(), The Deepgram plugins the live agent worker plugs into its LiveKit session:…, Streaming transcription for the call; None without a Deepgram key., The interviewer's voice for the call; None without a Deepgram key., livekit_plugins, STT, anyio (+5 more)

### Community 397 - "Implementation: C3 — Feedback on custom interviews"
Cohesion: 0.12
Nodes (15): 9. The baseline comparison (after the maintainer's runs), Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: C3 — Feedback on custom interviews, Links (+7 more)

### Community 398 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+5 more)

### Community 399 - "U0 baselines"
Cohesion: 0.18
Nodes (10): Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines, U5a baselines (new retrieval case set; notes vs no notes) (+2 more)

### Community 400 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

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

### Community 406 - "test_tracing_lifespan.py"
Cohesion: 0.33
Nodes (5): The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 407 - "Feature: C3 — Feedback on custom interviews"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: C3 — Feedback on custom interviews, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 410 - "Learn: custom interviews in the backend (C1)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: custom interviews in the backend (C1)

### Community 411 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 412 - "Implementation: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.05
Nodes (37): AgentServer, AgentSessionUsage, call_usage_fields(), What the call used, for the cost per minute: counts and vendor/model names, no…, Run each sample-rate conversion a call uses once, before any call starts. On…, warm_up_resamplers(), build_server(), entrypoint() (+29 more)

### Community 413 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 414 - "._next"
Cohesion: 0.24
Nodes (7): FakeChatReply, FakeStreamReply, AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 415 - "test_agent_livekit.py"
Cohesion: 0.04
Nodes (76): AgentSession, attach_events(), on_close(), on_error(), on_participant_left(), spawn(), count_turn_detector_failures(), InterviewerAgent (+68 more)

### Community 416 - "Project"
Cohesion: 0.22
Nodes (20): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, Testing Strategy, _profile() (+12 more)

### Community 417 - "llm"
Cohesion: 0.03
Nodes (135): as_chain(), log_switch(), BaseChatModel, Logger, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, A bare chat model (tests, a single provider) is a chain of one., One event per hand-over: provider names and the error class only, never text., complete_chat() (+127 more)

### Community 418 - "Implementation Steps"
Cohesion: 0.09
Nodes (31): MessageKind, Transcript item kinds: a question comes from interview_questions, the other two…, One line of the chat as the user saw it. Usage metadata (model, tokens) is…, TranscriptItemOut, TranscriptOut, build_transcript(), build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,… (+23 more)

### Community 419 - "Implementation Plan: U5n — Make the notes help"
Cohesion: 0.17
Nodes (11): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5n — Make the notes help, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 420 - "BaseModel"
Cohesion: 0.18
Nodes (8): Band, _band_check(), FeedbackEvalQuestion, FeedbackEvalTurn, BaseModel, model_validator, Self, One main question with its follow-ups, as the score call sees a thread.

### Community 421 - "Implementation Plan: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+4 more)

### Community 422 - "Learnings: U5n — Make the notes help"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04) (+5 more)

### Community 423 - "_RoutedChatModel"
Cohesion: 0.18
Nodes (10): Plan Review, Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat(), run_stream_case() (+2 more)

### Community 424 - "Implementation Plan: UUID primary keys"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: UUID primary keys, Overview, Project Rules Applied, Ready to Implement, Requirements (no spec; derived) -> Implementation (+3 more)

### Community 425 - "FeedbackCaseResult"
Cohesion: 0.27
Nodes (10): criterion_spread(), FeedbackCaseResult, level_gap_check(), The pair's check, or None when there is nothing to compare: no pair, or either…, Per case: the largest gap between the highest and lowest score any one…, test_a_case_scored_when_it_should_not_have_been_points_at_the_pre_check(), test_nothing_to_compare_is_not_a_level_failure(), test_the_higher_level_must_score_at_least_half_a_point_lower() (+2 more)

### Community 426 - "Feature: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview Feedback and Scoring (Slice 6), Functional, Goal, Non-Functional (+5 more)

### Community 427 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 428 - "Feature: U8f — Live call screen"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8f — Live call screen, Functional, Goal, Non-Functional (+6 more)

### Community 429 - "ContextManager"
Cohesion: 0.06
Nodes (51): ChatMessage, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, ContextManager, Task, langchain_message(), Any, BaseMessage (+43 more)

### Community 431 - "Implementation Plan: Follow-up Questions (decide / write split)"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Implementation Plan: Follow-up Questions (decide / write split), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 432 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 433 - "Slices in detail"
Cohesion: 0.13
Nodes (14): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, Slices in detail, U0: Baselines (+6 more)

### Community 434 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Deviations from Spec (to apply to spec.md), Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 435 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 436 - ".chat"
Cohesion: 0.40
Nodes (4): 1. Inventory every prompt (before writing any code), 1. Inventory every prompt (before writing any code), Constraints, LLMStream

### Community 437 - "Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 438 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Interview Feedback and Scoring (Slice 6) (+7 more)

### Community 439 - "Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)

### Community 440 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 441 - "test_context_controller.py"
Cohesion: 0.36
Nodes (10): candidate_messages(), noted(), run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer(), test_notes_never_appear_in_responses_or_logs() (+2 more)

### Community 442 - "Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Functional, Goal, Non-Functional, Out of Scope (+4 more)

### Community 443 - "sortable"
Cohesion: 0.40
Nodes (5): fixture, Five sessions stored directly (oldest first), with values that sort differently…, One interview of each status, started in this order: completed, then abandoned,…, sortable(), three_statuses()

### Community 444 - "Implementation: U3b2 — Retrieval on LangChain"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Current Step, Debug Log, Implementation: U3b2 — Retrieval on LangChain, Known Issues, Links, Open Questions (+4 more)

### Community 447 - "RequestContextMiddleware"
Cohesion: 0.20
Nodes (7): Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, Architecture & Design, Receive, Scope, Send

### Community 448 - "run_feedback_case"
Cohesion: 0.20
Nodes (10): check_feedback(), ChatModel, The case's labels against what came out. Check names stay stable: Langfuse…, One case through the same pre-check, score call, write call and template…, run_feedback_case(), Trade-offs & Rationale, test_a_canary_check_without_any_text_fails_instead_of_passing_vacuously(), test_a_case_without_a_canary_gets_no_canary_check() (+2 more)

### Community 449 - "Feature: Role-Based Access Control (single JWT)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Edge Cases, Feature: Role-Based Access Control (single JWT), Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 450 - "Learn: A prompt registry with Langfuse Prompt Management (U4)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: A prompt registry with Langfuse Prompt Management (U4)

### Community 451 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Ready to Implement, Skills Consulted (+2 more)

### Community 452 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 453 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

### Community 454 - "Feature: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: SSE Streaming of the Interview Turn (Slice 4), Goal, Non-Functional, Out of Scope (+3 more)

### Community 455 - ".load"
Cohesion: 0.29
Nodes (5): model_validator, Path, Self, Build every group from the environment and `env_file` (`None`: the environment…, _settings()

### Community 456 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 457 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 458 - "Implementation Plan: Interview History List (backend)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Interview History List (backend), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 459 - "Implementation Steps"
Cohesion: 0.07
Nodes (37): get_prompt_store(), get_synthesizer(), get_transcriber(), Request, Request dependencies for the AI services every feature shares, built once at…, Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when no Deepgram key is configured… (+29 more)

### Community 460 - "test_llm_fixture.py"
Cohesion: 0.33
Nodes (9): _ask(), parametrize, The `llm` fixture (U3b1): the chat model the app gets serves every task,…, _streamed(), test_a_scripted_error_reaches_the_chat_model_caller_unchanged(), test_one_write_script_serves_blocking_and_streamed_calls_in_order(), test_the_chat_model_routes_by_system_prompt(), test_the_summary_goes_to_its_own_chat_fake() (+1 more)

### Community 461 - "run_task"
Cohesion: 0.19
Nodes (17): console_number(), The trace id the fake gives a case in the given repeat's run (write and stream…, run_task(), test_a_failed_check_is_scored_false_with_its_detail(), test_a_provider_error_scores_the_case_failed_and_errored_with_the_class(), down(), test_a_write_result_shows_the_reply_and_the_notes_but_no_expected_action(), test_a_write_run_per_repeat_carries_what_produced_it() (+9 more)

### Community 462 - "Role"
Cohesion: 0.12
Nodes (15): permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role, test_admin_holds_every_user_permission(), test_every_role_has_a_permission_entry(), test_unknown_role_has_no_permissions_and_is_logged(), test_user_can_only_read_self() (+7 more)

### Community 463 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.22
Nodes (8): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: U4 Prompt Registry, Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation

### Community 464 - "test_job_description_summary.py"
Cohesion: 0.29
Nodes (7): google_api_core, parametrize, stored_session(), test_a_long_job_description_is_summarised_once_and_used_in_every_call(), test_a_short_or_missing_job_description_makes_no_extra_call(), test_an_unusable_summary_keeps_the_original_and_the_interview_starts(), test_summary_usage_is_logged_with_its_own_prompt_version()

### Community 465 - "5. What can go wrong"
Cohesion: 0.25
Nodes (9): 5. What can go wrong, parametrize, test_a_long_question_names_its_index_never_its_text(), test_a_mixed_list_is_422(), test_a_wrong_type_is_422(), test_an_extra_field_is_422(), test_eleven_questions_are_422_and_ten_are_201(), test_more_than_fifty_raw_items_are_422() (+1 more)

### Community 466 - "Learn: feedback for custom interviews (C3)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: feedback for custom interviews (C3)

### Community 467 - "check_decision"
Cohesion: 0.32
Nodes (8): check_decision(), The decide reply against the case's label; the injection check reads the raw…, labelled(), run_decide_case(), test_an_injected_marker_in_the_decision_fails_the_case(), test_check_decision_compares_against_the_label(), test_decision_summary_reports_accuracy_and_both_probing_errors(), test_run_decide_case_sends_the_decide_prompt_and_records_the_decision()

### Community 468 - "C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline"
Cohesion: 0.29
Nodes (6): C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline, Decision, Failures, Scores, The new cases, What this shows

### Community 469 - "Learn: counting barge-in (a candidate cutting a question short)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 470 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

### Community 471 - "feedback_score_v3.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 472 - "feedback_write_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 473 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 474 - "Settings"
Cohesion: 0.06
Nodes (34): App, database and auth settings. Every other group lives with its owner: the AI…, Settings, Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: Settings refactor (grouped, owned by their users), Implementation Steps, Overview (+26 more)

### Community 475 - "pytest"
Cohesion: 0.09
Nodes (20): fastapi_testclient, pytest, parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text(), is_rubric_warning() (+12 more)

### Community 476 - "Langfuse Prompt Migration"
Cohesion: 0.33
Nodes (5): 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites

### Community 477 - "Langfuse Prompt Migration"
Cohesion: 0.33
Nodes (5): 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites

### Community 478 - "main"
Cohesion: 0.40
Nodes (5): lines_since(), main(), JSON log lines stamped at or after `since` (ISO text compares in time order). A…, test_since_keeps_only_the_stamped_lines_at_or_after_the_time(), test_the_command_reads_the_log_files_and_prints_the_summary()

### Community 479 - "test_profile_evals.py"
Cohesion: 0.11
Nodes (20): build_file(), case_scores(), CaseResult, EvalCase, load_cases(), _print_case(), BaseModel, NamedTuple (+12 more)

### Community 480 - "Findings"
Cohesion: 0.40
Nodes (5): Check results, Findings, Project rules, Review, test_minutes_are_listed_and_a_count_interview_has_none()

### Community 481 - "ResumeRefusal"
Cohesion: 0.50
Nodes (3): Exception, Why a file was refused; `reason` is short and machine-readable (logged, never…, ResumeRefusal

### Community 483 - "experiments"
Cohesion: 0.50
Nodes (4): case(), experiments(), fixture, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…

### Community 485 - "_LostClaim"
Cohesion: 0.67
Nodes (3): _LostClaim, Exception, Another request took the row over while this one ran: this one's writes are…

### Community 486 - "started"
Cohesion: 0.67
Nodes (3): fixture, An owner with a started 3-question interview: (owner, session_id, first…, started()

### Community 487 - "answered"
Cohesion: 0.67
Nodes (3): answered(), test_answered_count_after_plain_turns(), test_follow_ups_do_not_count_as_answered_questions()

### Community 489 - "started"
Cohesion: 0.67
Nodes (3): fixture, An owner with a started interview of 3 questions: (owner, created response…, started()

### Community 490 - "lf"
Cohesion: 0.67
Nodes (3): lf(), fixture, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse…

## Knowledge Gaps
- **1997 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1992 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4133 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **67 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `._attempts`, `QuestionCategory`, `FakeEmbedder`, `test_speech.py`, `errors.py`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `interviews_rag_evals.py`, `AnswerService`, `DeepgramSynthesizer`, `JobRole`, `interviews_evals.py`, `llm`, `Implementation Steps`, `test_chat.py`, `retrieval_run_scores`, `interviews_constants.py`, `fakes_clients.py`, `profile_reply.py`, `test_gateway.py`, `ChatTrace`, `LLMTimeoutError`, `build_chat_model`, `FeedbackService`, `test_chat_contract.py`, `Implementation Steps`, `LLMResult`, `SettingsGroup`, `test_stream_turn.py`, `test_knowledge_ingest.py`, `Interviewer`, `FakeProvider`, `Feature: Langfuse Tracing`, `GoogleEmbedder`, `summarize_job_description`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Why does `Tracer` connect `Tracer` to `InterviewCreateIn`, `interviews_context.py`, `test_ranking_verdict.py`, `FakeEmbedder`, `test_tracing.py`, `test_feedback_turn.py`, `test_summary_evals.py`, `interviews_shared_dependencies.py`, `uuid`, `interviews_rag_evals.py`, `test_decide.py`, `main.py`, `AnswerService`, `test_tracing_lifespan.py`, `5. What can go wrong`, `test_feedback_endpoint.py`, `test_feedback_evals.py`, `interviews_evals.py`, `llm`, `test_chat.py`, `test_tracing_routes.py`, `interviews_constants.py`, `RecordingClient`, `ContextManager`, `InterviewerInputs`, `ChatTrace`, `FakeChatModel`, `test_prompt_sync.py`, `LLMTimeoutError`, `test_live_turn_service.py`, `build_chat_model`, `prompts_sync.py`, `FeedbackService`, `run_feedback_case`, `Feature: Langfuse experiments for the interviews evals`, `test_generation_eval.py`, `test_retrieval_case_set.py`, `test_chat_contract.py`, `Implementation Steps`, `LLMResult`, `test_evals.py`, `LLMError`, `test_prompt_store.py`, `pytest`, `test_profile_evals.py`, `experiments`, `FollowUpAction`, `FakeProvider`, `KnowledgeRepository`, `FakeLangfuse`, `GoogleEmbedder`, `test_eval_runs.py`, `prompt_template`, `summarize_job_description`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Why does `User` connect `User` to `InterviewCreateIn`, `test_speech.py`, `interviews_job_url_service.py`, `uuid`, `interviews_shared_dependencies.py`, `test_create_admin.py`, `AnswerService`, `interviews_job_url_dependencies.py`, `Implementation Steps`, `decode_token`, `Implementation Steps`, `interviews_constants.py`, `fakes_clients.py`, `Implementation Plan: UUID primary keys`, `profile_reply.py`, `Implementation: Langfuse Tracing`, `FeedbackService`, `auth_dependencies.py`, `get_current_user`, `Role`, `LLMResult`, `test_create_interview.py`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **Are the 58 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 58 INFERRED edges - model-reasoned connections that need verification._
- **Are the 33 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 33 INFERRED edges - model-reasoned connections that need verification._
- **Are the 64 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 64 INFERRED edges - model-reasoned connections that need verification._
- **Are the 59 inferred relationships involving `User` (e.g. with `AuthController` and `get_current_user()`) actually correct?**
  _`User` has 59 INFERRED edges - model-reasoned connections that need verification._
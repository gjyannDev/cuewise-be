# Graph Report - cuewise-be  (2026-12-17)

## Corpus Check
- 813 files · ~905,149 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 18 file(s) not represented in the graph (top: (none) 6, .jsonl 5, .example 1)

## Summary
- 11474 nodes · 31614 edges · 538 communities (456 shown, 82 thin omitted)
- Extraction: 79% EXTRACTED · 21% INFERRED · 0% AMBIGUOUS · INFERRED: 6600 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c2a5cdf9`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- test_retry.py
- test_generation_arms.py
- test_interview_report.py
- test_ranking_verdict.py
- profile_dependencies.py
- Tracer
- main
- test_knowledge_postgres.py
- test_summary_evals.py
- User
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- ContextManager
- test_deepgram.py
- test_realtime_livekit.py
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- test_safe_fetch.py
- ChatMessage
- test_speech_contracts.py
- cuewise-be
- interviews_schema.py
- test_tracing_lifespan.py
- test_feedback_endpoint.py
- Feature: Layered Modules (route -> controller -> service -> repository)
- profile_resume_files.py
- interviews_evals.py
- interviews_answer_service.py
- fake_reply
- FakeChatModel
- Implementation: U8c3 — Fallback to the old voice flow
- QuestionType
- test_profile_eval_metrics.py
- note_parsing.py
- test_feedback_contract.py
- decode_token
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- ticking_clock
- Blind ranking
- test_speech.py
- test_transcribe.py
- test_config.py
- test_context.py
- 4. How it works
- FollowUpGap
- split_wait_phrase
- test_request_context.py
- test_context_strategies.py
- test_start_llm.py
- test_job_url.py
- Interview Answer Formats Roadmap (Cuewise)
- interviews_report.py
- QuestionTurn
- test_feedback_turn.py
- test_rag_evals.py
- Implementation: Context Management for the Interview LLM Calls
- Rules
- prompts_sync.py
- test_format_parts_evals.py
- FakeEmbedder
- interviews_feedback.py
- test_profile_routes.py
- JobRole
- test_live_summary.py
- auth_model.py
- test_job_url_utils.py
- test_chat_stream.py
- Implementation Steps
- test_live_token.py
- .routes
- Implementation: Résumé upload and candidate profile (Slice 8c)
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- test_feedback_evals.py
- RateLimiter
- interviews_feedback_service.py
- FakeProvider
- test_decide_typed.py
- Slices in detail
- topic_order_verdicts
- test_follow_ups.py
- profile_schema.py
- .build
- test_agent_call.py
- ai_dependencies.py
- test_prompt_store.py
- build_chat_model
- Cuewise BE — Project Instructions
- test_settings_base.py
- Langfuse Observability
- Implementation Plan: U8b2a — The agent runs a saved interview
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- load_registry
- InterviewCall
- check_prompts
- MessageRole
- test_profile_read_resume.py
- test_feedback_mark.py
- Implementation: AF3 — Format breakdown in feedback
- test_create_interview.py
- Implementation: Follow-up Questions (decide / write split)
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- .load
- interviews_constants.py
- quote_problem
- Langfuse
- Implementation: Live call in the interview room's UI
- ReferenceNote
- test_answer_stream.py
- The fundamentals
- Langfuse Implementation Notes
- profile_evals.py
- interviews_rag_evals.py
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- profile_reply.py
- interviews_report_render.py
- interviews_formats.py
- Implementation: AI module restructure
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Implementation: C2 — Custom Interviewer page
- CandidateProfile
- Judge Calibration
- profile_resume_utils.py
- interview_report.py
- Blind ranking
- get_logger
- Prompt Engineering
- Implementation: C1 — Custom interviews in the backend
- Langfuse Implementation Notes
- parse_note
- test_reply_contract.py
- Feature: Context Management for the Interview LLM Calls
- Implementation: T1 — Time-based interviews
- Langfuse v4 project migration
- Judge Calibration
- uuid
- Implementation: Langfuse experiments for the interviews evals
- Prompt Engineering
- ReplyAttempts
- interviews_retrieve.py
- Implementation: Agentic Workflow v2
- Implementation: U8a — LiveKit spike
- test_start_reference_notes.py
- Feature: AI module restructure (`app/ai/` by capability)
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- Implementation Steps
- How to evaluate an AI feature: from the command to the fix
- Implementation: Three New Interview Roles (designer, qa, devops)
- Implementation Plan: U8c3 — Fallback to the old voice flow
- Feature: U8c3 — Fallback to the old voice flow
- Implementation Plan: U8f — Live call screen
- settle
- Implementation: LLM as the Interviewer (it asks the questions)
- exception_handlers.py
- Langfuse Prompt Migration
- test_custom_interview.py
- test_type_evals.py
- Implementation: U8b2b — Repeat, finish on feedback, measure
- test_feedback_format_breakdown.py
- LLMError
- Implementation: U4 Prompt Registry
- Blind ranking
- scrub_contacts
- Feature: U1 structlog (structured JSON logs)
- Project
- Feature: AF3 — Format breakdown in feedback
- Implementation Steps
- Feature: AF0 — Spike: marking format parts
- Implementation: U3a LangChain foundation + first chains
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: U8c1 — Turn-taking and timing
- read_resume
- test_chat_contract.py
- test_turn_budget.py
- Platform and DevOps practice
- Implementation: U2 — One tenacity retry policy for the AI call layer
- TranscriptionResult
- test_write.py
- users_utils.py
- Implementation Plan: Live call in the interview room's UI
- Feature: U8c2 — Barge-in
- Implementation: U5d — Focus the questions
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
- auth_header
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
- test_live_turn_service.py
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Implementation: AF2 — Rubric v2 and follow-up gaps per type
- Feature: Live call in the interview room's UI
- Feature: U5n — Make the notes help
- mark_format_parts
- Feature: U8f — Live call screen
- test_prompt_sync.py
- test_layers.py
- Feature: Job URL (Slice 8b)
- Feature: U8c1 — Turn-taking and timing
- Implementation: AF1 — Question types and the planned mix
- test_stream_turn.py
- .validate
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- feedback_score_v1.md
- hint_for
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- Implementation Plan: Start an Interview (backend)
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
- 5. What can go wrong
- interviewer_v5.md
- interviews_live_turn_dependencies.py
- summarize_job_description
- FakeSdk
- parse_profile_reply
- test_profile_redaction.py
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- test_interviews_config.py
- stream_write
- RetrievalService
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- test_question_types.py
- interviewer_v7_json.md
- build_context_manager
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- Implementation: Prompt Registry
- Feature: U5d — Focus the questions
- Learn: Settings in groups, owned by the code that uses them
- test_list_users.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- test_generation_eval.py
- test_posting_summaries.py
- Feature: LLM as the Interviewer (it asks the questions)
- Implementation Plan: Langfuse Tracing
- test_knowledge_ingest_cli.py
- Setup complete-behavioral-junior+resume
- test_start_with_profile.py
- Setup long-job-description-frontend-junior
- Feature: U8b2a — The agent runs a saved interview
- Feature: C2 — Custom Interviewer page
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- Clock
- total
- interviews_controller.py
- Setup neither-devops-mid
- Setup notes-designer-mid
- Implementation Plan: C2 — Custom Interviewer page
- Implementation Plan: LLM as the Interviewer (it asks the questions)
- build_tracer
- plan_questions
- Implementation: Layered Modules (route -> controller -> service -> repository)
- Learn: the fallback to the old voice flow (U8c3)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Implementation: Split interviews_dependencies.py by responsibility
- Setup strong-backend-mid
- GoogleEmbedder
- test_transcript.py
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- AppError
- Interview Modes Roadmap (Cuewise)
- Implementation Plan: U8b1 — Live token route
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- Langfuse
- interviewer_v10.md
- interviewer_v9.md
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- 5. What can go wrong
- test_get_interview.py
- .with_structured_output
- U5n: notes per input case vs the notes-on baseline
- ._provider_call
- Learn: the live call screen (U8f)
- interviews_feedback_turn.py
- test_topic_order_routing.py
- U5d: topic order per input case vs U5n's shipped prompts
- test_reaction_pick.py
- prompt_template
- test_live_caller.py
- Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)
- QuestionCategory
- LLMResult
- Round 1 (prompts v14-v16)
- build_live_stt
- Implementation: C3 — Feedback on custom interviews
- feedback_score_v4.md
- U0 baselines
- Implementation: Settings refactor (grouped, owned by their users)
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- LLMServerError
- rubric_version
- interviewer_v13_json.md
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- follow_up_decision_v2.md
- 5. What can go wrong
- Implementation Plan: Split interviews_dependencies.py by responsibility
- Feature: Settings refactor (grouped, owned by their users)
- Learn: Résumé-aware interview (Slice 8d)
- interviews_agent_main.py
- test_answer_with_profile.py
- llm
- build_usage_report
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- test_answer_interview.py
- Learn: Adding interview roles (designer, qa, devops)
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- check_sdks
- Learn: one room UI for Join now and Join live
- Learn: feedback for custom interviews (C3)
- live_caller.py
- Learn: Context management (what to send, and what it costs)
- Feature: U8b1 — Live token route
- WindowLedger
- Implementation Plan: Context Management for the Interview LLM Calls
- Level
- Implementation: Eval runs in Langfuse (scores + datasets)
- Learn: the interviewer agent that runs a saved interview (U8b2a)
- Learn: Layered architecture (route -> controller -> service -> repository)
- Implementation Steps
- test_me.py
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- tests/conftest.py
- test_context_controller.py
- Learn: custom interviews in the backend (C1)
- Feature: AF1 — Question types and the planned mix
- Feature: Résumé-aware interview (Slice 8d)
- AF3 (format breakdown in feedback) vs. the AF0 bars and the baselines
- livekit_protocol_room
- Implementation: U8c2 — Barge-in
- FakeLangfuse
- format_parts_v1.md
- Learn: time-based interviews (T1)
- Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)
- types.py
- profile_extract_v1.md
- Learn: the Custom Interviewer page (C2)
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- interviews_format_parts_evals.py
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- test_llm_fixture.py
- Learn: Résumé upload and the candidate profile (Slice 8c)
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- Feature: Langfuse experiments for the interviews evals
- Implementation Steps
- Implementation Plan: Résumé-aware interview (Slice 8d)
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- Call
- C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline
- Learn: counting barge-in (a candidate cutting a question short)
- Clip
- feedback_score_v3.md
- feedback_write_v2.md
- Implementation Plan: AF1 — Question types and the planned mix
- AiSettings
- pytest
- .build
- StreamedTurn
- interviews_feedback_controller.py
- test_format_parts.py
- AF2 (rubric v2 and follow-up gaps per type) vs. the baselines
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- AgentAudio
- test_job_description_summary.py
- question_count_for_minutes
- _RoutedChatModel
- Mic
- test_feedback_typed_context.py
- Learn: Splitting the interviews dependency wiring
- custom
- test_type_prompts.py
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
- check_layers
- Implementation Plan: U4 Prompt Registry
- .replace_for_user
- model_validator
- InterviewerInputs
- RecordingClient
- case
- usage_report.py
- Langfuse Prompt Migration
- anyio_backend
- check_core
- test_format_parts_answers.py
- Langfuse CI/CD
- sortable
- .chat
- _parser
- Langfuse CI/CD
- FakeSleep
- answered
- test_a_line_that_cannot_be_stopped_still_gets_the_repeat_spoken

## God Nodes (most connected - your core abstractions)
1. `FakeChatModel` - 227 edges
2. `Tracer` - 199 edges
3. `QuestionType` - 163 edges
4. `FakeProvider` - 162 edges
5. `JobRole` - 156 edges
6. `LLMError` - 147 edges
7. `User` - 146 edges
8. `Level` - 138 edges
9. `InterviewType` - 137 edges
10. `LLMResult` - 136 edges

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

## Communities (538 total, 82 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.07
Nodes (46): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, google_protobuf, google_rpc, Any, chunks() (+38 more)

### Community 1 - "test_retry.py"
Cohesion: 0.14
Nodes (42): anyio_lowlevel, parse_retry_after(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, 5. What can go wrong, anyio_backend(), Clock, fields(), make_policy() (+34 more)

### Community 2 - "test_generation_arms.py"
Cohesion: 0.07
Nodes (68): KnowledgeRepository, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, argparse, ProviderChatModel, `route` is one provider, or a function from the call's system prompt to the… (+60 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.09
Nodes (71): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, log_retrieval(), log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, Which reference notes an interview got at start: mode, count, scores, how many…, analysis(), answer() (+63 more)

### Community 4 - "test_ranking_verdict.py"
Cohesion: 0.08
Nodes (52): group_verdicts(), GroupVariety, _print_group_verdicts(), ranking_verdict(), RankingReport, A U5n sheet: the verdict and topic variety of each input case, from the run's…, Do the notes help? Shown only when the notes arm (C) was ranked first in…, A group's topic variety: per arm, the mean over its setups of the distinct… (+44 more)

### Community 5 - "profile_dependencies.py"
Cohesion: 0.07
Nodes (37): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, ProfileNotFoundError, Limits, thresholds and messages of the résumé upload (resume-upload spec)., _out(), ProfileController, The signed-in user's résumé profile: request -> ProfileService, stored row ->…, get_profile_controller() (+29 more)

### Community 6 - "Tracer"
Cohesion: 0.04
Nodes (50): Send what is still buffered, then stop the background exporter. Called once at…, Tracer, ChatModel, Architecture & Design, Decisions (grilled with the user), Implementation Plan: Eval runs in Langfuse (scores + datasets), Implementation Steps, Overview (+42 more)

### Community 7 - "main"
Cohesion: 0.04
Nodes (83): _evaluation(), final_line(), git_commit(), notes_fingerprint(), Any, CompletedProcess, Score, Run every case once, in order, as one Langfuse experiment run; whatever the run… (+75 more)

### Community 8 - "test_knowledge_postgres.py"
Cohesion: 0.11
Nodes (25): alembic_config, KnowledgeChunk, cuewise-be, Development database (Postgres 18 + pgvector), Reference notes (knowledge-base RAG), sqlalchemy_dialects, sqlalchemy_exc, chunk() (+17 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.12
Nodes (30): Check, check_summary(), _has_fact(), BaseModel, model_validator, Self, The app's own summary call (`summarize_job_description`, as `InterviewsService`…, run_summary_case() (+22 more)

### Community 10 - "User"
Cohesion: 0.06
Nodes (70): alias, AnswerControllerDep, Permission, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), User, interview_out(), UUID (+62 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.13
Nodes (30): answered(), history(), ids_of(), parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Start `n` interviews in a row; returns their ids newest first (each start…, started_ids(), test_a_column_sorts_by_its_stored_value_with_ties_newest_first() (+22 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "ContextManager"
Cohesion: 0.08
Nodes (52): get_chat_model(), get_tracer(), ChatModel, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); a disabled tracer when the lifespan…, ContextManager, RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`. (+44 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.09
Nodes (40): anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+32 more)

### Community 16 - "test_realtime_livekit.py"
Cohesion: 0.07
Nodes (33): build_agent_dispatcher(), build_room_token_issuer(), Room tokens for live voice; None unless the LiveKit URL, key and secret are all…, Sends the interviewer agent into a room on every join; None unless the LiveKit…, LiveKitAgentDispatcher, LiveKitTokenIssuer, Asks LiveKit to send the named agent into a room (explicit dispatch). A token's…, livekit_api (+25 more)

### Community 17 - "Implementation Plan: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.07
Nodes (60): _decode(), FetchedPage, FetchError, is_public_address(), Exception, Response, Fetch a web page whose address a user chose, without letting that user reach…, Scheme, credentials, port and every resolved address. Returns the address to… (+52 more)

### Community 19 - "ChatMessage"
Cohesion: 0.05
Nodes (38): ChatMessage, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, chat_messages(), ChatTrace, Any, BaseMessage, TraceLabels (+30 more)

### Community 20 - "test_speech_contracts.py"
Cohesion: 0.04
Nodes (67): _google_chat_model(), BaseChatModel, _DeepgramAdapter, Any, Response, What the Deepgram speech-to-text and text-to-speech adapters share.…, What both Deepgram adapters share: one authenticated client, the retry policy…, One POST that never waits past the total budget; a non-2xx or failed request… (+59 more)

### Community 26 - "interviews_schema.py"
Cohesion: 0.06
Nodes (60): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, BaseTransport, The server answered, but not with an HTML page we are willing to read. (+52 more)

### Community 27 - "test_tracing_lifespan.py"
Cohesion: 0.20
Nodes (7): fastapi_testclient, The app lifespan runs the prompt check before anything else (prompt-registry…, The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.09
Nodes (75): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, The first claim of an interview's feedback. False when another request inserted…, Known Issues, 5. What can go wrong, 8. Check your understanding (+67 more)

### Community 29 - "Feature: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.18
Nodes (10): Blockers, Constraints, Edge Cases, Feature: Layered Modules (route -> controller -> service -> repository), Goal, Out of Scope, Problem, Project Conventions (+2 more)

### Community 30 - "profile_resume_files.py"
Cohesion: 0.11
Nodes (24): _content(), _escape(), _fill(), Image, make_docx(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, A copy of a zip (a DOCX) with parts added or replaced: macros, embedded… (+16 more)

### Community 31 - "interviews_evals.py"
Cohesion: 0.04
Nodes (103): anyio_from_thread, _action_and_gap(), _add_usage(), _allowed(), _case_inputs(), CaseResult, cases_for_task(), Check (+95 more)

### Community 32 - "interviews_answer_service.py"
Cohesion: 0.03
Nodes (142): ConflictError, InterviewerUnavailableError, QuestionNotCurrentError, Every LLM provider failed (or the reply was unusable) before a question could…, SessionNotInProgressError, log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, Delta (+134 more)

### Community 33 - "fake_reply"
Cohesion: 0.10
Nodes (35): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, extract_profile(), ExtractionFailedError, ChatModel, Exception, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the…, Raises ExtractionFailedError, or EmptyProfileError when a valid reply holds no… (+27 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.08
Nodes (58): 5. What can go wrong, 5. What can go wrong, call(), chain(), anyio, BaseModel, parametrize, The provider chain (U3c step 1): `complete_chat`, `complete_structured` and… (+50 more)

### Community 35 - "Implementation: U8c3 — Fallback to the old voice flow"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8c3 — Fallback to the old voice flow, Known Issues, Links (+7 more)

### Community 36 - "QuestionType"
Cohesion: 0.20
Nodes (26): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, parse_format_parts_reply(), The check on the format-parts call's reply (AF0): which parts of the question…, QuestionType (+18 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.09
Nodes (48): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+40 more)

### Community 38 - "note_parsing.py"
Cohesion: 0.12
Nodes (21): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), header() (+13 more)

### Community 39 - "test_feedback_contract.py"
Cohesion: 0.16
Nodes (35): assess_evidence(), parse_score_reply(), The pre-check, before any LLM call: enough main questions have a real answer to…, The score call's closed JSON, checked against the interview it scored. Raises…, Failures, Langfuse nesting (spec assumption to verify), Scores, U3b1 stage 4 (feedback on LangChain, structured score) vs. the baseline (+27 more)

### Community 40 - "decode_token"
Cohesion: 0.05
Nodes (67): ForbiddenError, InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, create_token(), decode_token() (+59 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "ticking_clock"
Cohesion: 0.50
Nodes (4): anyio_backend(), fixture, Every reading is later than the one before, so "before" and "after" never tie., ticking_clock()

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "test_speech.py"
Cohesion: 0.12
Nodes (18): 5. What can go wrong, assert_hidden(), code(), parametrize, GET /interviews/{id}/questions/{qid}/speech and /messages/{mid}/speech: the…, row(), test_a_candidate_answer_is_never_spoken(), test_a_finished_interviews_lines_can_still_be_replayed() (+10 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.17
Nodes (17): Tests removed or moved in Step 10 (AC10), subprocess, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development(), test_core_holds_only_app_database_and_auth_settings(), test_core_imports_without_any_llm_variable_set() (+9 more)

### Community 48 - "test_context.py"
Cohesion: 0.10
Nodes (27): Any, What the template sends for `values`, in our message shape: the system text,…, render_messages(), ChatPromptTemplate, Inputs, manager(), NamedTuple, parametrize (+19 more)

### Community 49 - "4. How it works"
Cohesion: 0.11
Nodes (20): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+12 more)

### Community 50 - "FollowUpGap"
Cohesion: 0.09
Nodes (46): parse_decision_reply(), The decide call suggests; the code still applies the follow-up cap and the time…, _RawDecision, FollowUpAction, FollowUpGap, The one clear gap a follow-up targets. Closed, so the write call gets app data,…, What the decide call may answer (a closed list: anything else is an invalid…, allowed_gaps() (+38 more)

### Community 51 - "split_wait_phrase"
Cohesion: 0.20
Nodes (17): A transcript that ends with a wait phrase ("let me think") gives the words…, split_wait_phrase(), test_every_pause_is_in_range_and_a_pause_answer_has_no_wait_phrase(), test_part_b_is_ten_single_sentence_answers_with_no_wait_phrase_or_repeat_request(), test_the_wait_phrases_the_caller_says_are_ones_the_agent_knows(), parametrize, `split_wait_phrase`: a transcript that ends with a wait phrase ("let me think")…, test_a_phrase_at_the_end_is_removed_and_the_words_before_it_are_kept() (+9 more)

### Community 52 - "test_request_context.py"
Cohesion: 0.07
Nodes (20): Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, Architecture & Design, fastapi_responses, Receive, Scope, Send (+12 more)

### Community 53 - "test_context_strategies.py"
Cohesion: 0.11
Nodes (50): ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., Task, Deviations from Plan, 5. What can go wrong, build(), build() (+42 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.18
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.09
Nodes (47): Open Questions, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: SSE Streaming of the Interview Turn (Slice 4), Goal, Non-Functional (+39 more)

### Community 56 - "Interview Answer Formats Roadmap (Cuewise)"
Cohesion: 0.22
Nodes (8): AFP1: Drill in the live call, AFP2: Progress per format, After the MVP, Build order, Interview Answer Formats Roadmap (Cuewise), Phases, Progress, The rules for this path

### Community 57 - "interviews_report.py"
Cohesion: 0.07
Nodes (64): Call, group_requests(), _int(), NamedTuple, The events of each request, oldest request first (the id is on every line of…, The requests that logged this session, oldest first: the start, then one…, One `llm_call` line, with the size the context builder estimated for its input…, One HTTP request that touched an interview: the start, or one answer. (+56 more)

### Community 58 - "QuestionTurn"
Cohesion: 0.08
Nodes (38): An earlier question as the model would have written it. A follow-up was written…, interviewer_input_messages(), job_description_block(), NamedTuple, QuestionTurn, One answered question as the interviewer LLM sees it (reactions are app copy,…, Untrusted text, fenced as data. Tags inside it are neutralised so it can't…, The interview's reference notes, fenced as data like the job description, most… (+30 more)

### Community 59 - "test_feedback_turn.py"
Cohesion: 0.15
Nodes (31): assert_redacted(), Clock, generations(), generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, A chat model with the tracer riding on it as the factory attaches it, over a…, score() (+23 more)

### Community 60 - "test_rag_evals.py"
Cohesion: 0.11
Nodes (34): build_sheet(), distractor_outranks(), filter_baseline(), _print_retrieval_row(), Collection, Exception, _ranking(), One block per setup with each arm's question set under a neutral label in a… (+26 more)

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
Cohesion: 0.07
Nodes (70): FormatPartsOutcome, NamedTuple, What one marking call gave: the checked result (None when no attempt gave a…, The text this build sends: a pinned version's repo file, else what the store…, resolve_prompt(), FormatPartsResult, ModelFormatParts, The format-parts call's reply (format_parts_v1): every part of the question's… (+62 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.10
Nodes (51): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, test_fake_embedder_is_deterministic_and_records_texts_kinds_and_budgets() (+43 more)

### Community 66 - "interviews_feedback.py"
Cohesion: 0.08
Nodes (61): build_threads(), _check_lengths(), Evidence, FeedbackThread, _has_markup(), is_typed(), parse_write_reply(), BaseModel (+53 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "JobRole"
Cohesion: 0.06
Nodes (102): JobRole, Each active note's roles and levels, by note key: who can be given it (the eval…, CaseKind, case_set_problems(), ExtraSetup, ExtraSetupFields, Gap, _label_problems() (+94 more)

### Community 69 - "test_live_summary.py"
Cohesion: 0.10
Nodes (49): _counts(), _left_out_reason(), lines_since(), LiveSummary, LiveUsage, main(), _models(), _ms() (+41 more)

### Community 70 - "auth_model.py"
Cohesion: 0.06
Nodes (59): hash_password(), verify_password(), permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role, AuthController, Request -> service call, domain result -> response schema. (+51 more)

### Community 71 - "test_job_url_utils.py"
Cohesion: 0.06
Nodes (68): _job_url(), Shape only: http(s), a host, a valid port, no credentials. Whether the address…, extract_job_text(), _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), job_term_hits() (+60 more)

### Community 72 - "test_chat_stream.py"
Cohesion: 0.13
Nodes (31): 1. Why it exists, 5. What can go wrong, 6. Try it yourself, 9. Still open, Learn: the interview calls on LangChain (U3b1), anyio_backend(), _ClosingStreamClient, fixture (+23 more)

### Community 73 - "Implementation Steps"
Cohesion: 0.06
Nodes (38): current_request_id(), _formatter(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, Makes `fields` (at least `request_id`) part of every log line inside the block., request_log_context() (+30 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.05
Nodes (36): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+28 more)

### Community 75 - ".routes"
Cohesion: 0.12
Nodes (17): Every (path, variant) pair, variant None for a single route., Commit suggestions, Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal (+9 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues (+8 more)

### Community 77 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.07
Nodes (24): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+16 more)

### Community 78 - "test_feedback_evals.py"
Cohesion: 0.04
Nodes (102): Who wrote the feedback text: the write call, or the code's template when that…, TextSource, Band, _band_check(), check_feedback(), criterion_spread(), feedback_dataset_items(), feedback_hints_for() (+94 more)

### Community 79 - "RateLimiter"
Cohesion: 0.07
Nodes (25): RateLimiter, Count one request for `key`: None when allowed, else whole seconds until its…, get_resume_limiter(), Tests swap in a fresh limiter so counts never leak between them., What the code already shows (graphify + reads), Clock, test_a_new_window_allows_again(), test_allows_the_limit_then_refuses_with_the_seconds_left() (+17 more)

### Community 80 - "interviews_feedback_service.py"
Cohesion: 0.09
Nodes (34): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, AF3: one part of the question type's format as marked. The wording is built…, The same result with each listed question's breakdown set (by main number);…, StoredPart (+26 more)

### Community 81 - "FakeProvider"
Cohesion: 0.06
Nodes (113): load_cases(), Path, Deviations from Plan, Reply, FakeProvider, script_parts(), as_chat(), console_number() (+105 more)

### Community 82 - "test_decide_typed.py"
Cohesion: 0.16
Nodes (27): PlannedQuestion, NamedTuple, inputs(), AF2: the decide call applies the thread's type: a gap the type may not name is…, reply(), run(), test_a_gap_the_type_may_not_name_is_retried_and_the_next_valid_one_is_used(), test_an_untyped_thread_cannot_get_a_new_gap() (+19 more)

### Community 83 - "Slices in detail"
Cohesion: 0.12
Nodes (17): 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding, Slice 10: Provider fallback chain, Slice 1: Answer → reply (no streaming), Slice 2: Prompts as data + injection safety (+9 more)

### Community 84 - "topic_order_verdicts"
Cohesion: 0.10
Nodes (28): U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), Why a section can't serve as a rubric. Judging an answer needs one Strong and…, _rubric_problems(), 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself (+20 more)

### Community 85 - "test_follow_ups.py"
Cohesion: 0.25
Nodes (17): answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries(), test_a_failed_follow_up_write_ends_the_turn_and_saves_nothing() (+9 more)

### Community 86 - "profile_schema.py"
Cohesion: 0.14
Nodes (24): BaseModel, The candidate profile: what a résumé becomes, what is stored, and what the API…, The multipart upload: exactly one part, `file`. Extra form fields are refused., ResumeUploadIn, Role, _appears(), ground_profile(), keep() (+16 more)

### Community 87 - ".build"
Cohesion: 0.11
Nodes (49): ContextReport, estimate_tokens(), _log(), NamedTuple, FeedbackScore, The score call: every thread whole, nothing droppable. Over its own limit it…, 5. What can go wrong, Step 4 of the feedback plan: what the score and write calls send, through the… (+41 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.10
Nodes (39): `InterviewCall`: the live agent's rules, with fake ports and a hand-advanced…, Rig, test_a_closing_that_cannot_be_spoken_still_ends_the_call_once(), test_a_completing_turn_with_no_closing_text_still_leaves(), test_a_finished_transcript_is_submitted_at_once_when_the_extra_silence_is_zero(), test_a_lost_race_speaks_the_current_question_and_goes_on_from_it(), test_a_phrase_at_the_end_drops_the_phrase_keeps_the_rest_and_submits_after_the_hold(), test_a_question_played_to_the_end_is_spoken_and_not_interrupted() (+31 more)

### Community 89 - "ai_dependencies.py"
Cohesion: 0.08
Nodes (45): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_agent_dispatcher(), get_room_token_issuer(), Request, Request dependencies for the AI services every feature shares, built once at…, Built once at startup (app lifespan); None when LiveKit is not configured or…, Built once at startup (app lifespan); None when LiveKit is not configured or… (+37 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.15
Nodes (30): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+22 more)

### Community 91 - "build_chat_model"
Cohesion: 0.06
Nodes (49): as_chain(), ChatChain, BaseChatModel, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, Ordered `(provider name, chat model)` pairs; the first is the primary., A bare chat model (tests, a single provider) is a chain of one., build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in… (+41 more)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 93 - "test_settings_base.py"
Cohesion: 0.06
Nodes (60): EmbeddingsSettings, LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., Reference-note retrieval, through Gemini's native endpoint. The key is…, check_env_file(), env_names() (+52 more)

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
Cohesion: 0.10
Nodes (40): KnowledgeChunkScope, One (role, level) a chunk applies to. Rows instead of array columns, so the…, Store one chunk with its scopes, retiring the row it replaces, in one commit (a…, ingest_corpus(), IngestCounts, IngestError, Exception, NamedTuple (+32 more)

### Community 98 - "load_registry"
Cohesion: 0.12
Nodes (31): load_registry(), Path, StrEnum, _read(), Status, _entry(), ok(), fixture (+23 more)

### Community 99 - "InterviewCall"
Cohesion: 0.05
Nodes (49): InterviewCall, _ms(), Played, NamedTuple, VoiceEvent, The opening line, then the question as saved. Both can be spoken over; only…, A final transcript of the candidate's speech (`speech_ended_at`: when it ended,…, While the candidate is speaking the timer waits, so a long answer is never cut… (+41 more)

### Community 100 - "check_prompts"
Cohesion: 0.13
Nodes (29): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 4. How it works (+21 more)

### Community 101 - "MessageRole"
Cohesion: 0.12
Nodes (22): MessageKind, MessageRole, Transcript item kinds: a question comes from interview_questions, the other two…, One line of the chat as the user saw it. Usage metadata (model, tokens) is…, TranscriptItemOut, build_transcript(), interviewer_history(), Answered questions with their answers (and the model's note on each), in… (+14 more)

### Community 102 - "test_profile_read_resume.py"
Cohesion: 0.19
Nodes (24): make_pdf(), A PDF with one page per list. `encrypt` adds a standard security handler whose…, Rect, Text, test_a_long_resume_is_cut_at_the_cap_and_the_log_says_so(), one_column(), pdf_text(), parametrize (+16 more)

### Community 103 - "test_feedback_mark.py"
Cohesion: 0.14
Nodes (27): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Format breakdown in feedback (AF3) (+19 more)

### Community 104 - "Implementation: AF3 — Format breakdown in feedback"
Cohesion: 0.10
Nodes (20): PartMark, NamedTuple, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan (+12 more)

### Community 105 - "test_create_interview.py"
Cohesion: 0.16
Nodes (21): 5. What can go wrong, parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_different_users_each_keep_their_own_in_progress_session() (+13 more)

### Community 106 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.13
Nodes (14): 12. Measure, tune, document, Baseline Failures, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links (+6 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.10
Nodes (29): _json_event(), LogEvent, parse_log(), Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).…, Reads both log formats, so a log that rotated mid-change (`app.log.1` text,…, _split_fields(), _text() (+21 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - ".load"
Cohesion: 0.13
Nodes (15): model_validator, Path, Self, Build every group from the environment and `env_file` (`None`: the environment…, fixture, `AiSettings` built from the env vars given, on top of a valid default provider;…, settings_with(), _settings() (+7 more)

### Community 111 - "interviews_constants.py"
Cohesion: 0.03
Nodes (127): _check_audio(), AudioTooLargeError, NoSpeechError, NotFoundError, ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, UnsupportedAudioError, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so… (+119 more)

### Community 112 - "quote_problem"
Cohesion: 0.10
Nodes (23): normalized_quote_text(), quote_problem(), Case and whitespace don't make a quote different; anything else (words,…, Why a quote can't be shown to the candidate (`quote_length` or…, Baseline Failures, Changes Made, Current Step, Debug Log (+15 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Implementation: Live call in the interview room's UI"
Cohesion: 0.11
Nodes (18): Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Live call in the interview room's UI (+10 more)

### Community 115 - "ReferenceNote"
Cohesion: 0.10
Nodes (32): merge_note_rankings(), A note an interview was given: what the question writer sees (competency and…, The quota merge: job-description notes first, then at most `profile_slots`…, ReferenceNote, Baseline Failures, Changes Made, Completed Steps, Current Step (+24 more)

### Community 116 - "test_answer_stream.py"
Cohesion: 0.05
Nodes (43): Save one whole turn in one commit: advance the session, the answer, the…, Deviations from Plan, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+35 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "profile_evals.py"
Cohesion: 0.10
Nodes (32): pacer(), wait(), Local time, as the Langfuse list shows the run's start: the name and the…, `wait()` sleeps `pause` seconds on every call but the first. Called before each…, run_stamp(), build_file(), case_scores(), CaseResult (+24 more)

### Community 120 - "interviews_rag_evals.py"
Cohesion: 0.04
Nodes (104): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, presumption_hits(), Indexes of the questions that contain a presumption phrase (case-insensitive…, _arm_pins(), _arm_plan(), ArmInterview, ArmSummary (+96 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.12
Nodes (31): embedding_text(), What a chunk is embedded as: its heading, then its text. The heading names the…, corpus(), corpus(), embedder(), labelled(), lf(), fixture (+23 more)

### Community 124 - "profile_reply.py"
Cohesion: 0.13
Nodes (23): clean_profile(), fit(), ModelProfile, ModelProject, ModelRole, BaseModel, The contract for the profile-extraction reply, and the check that enforces it.…, A schema-valid reply made safe to store: trimmed and cut to the caps, blanks… (+15 more)

### Community 125 - "interviews_report_render.py"
Cohesion: 0.14
Nodes (29): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+21 more)

### Community 126 - "interviews_formats.py"
Cohesion: 0.10
Nodes (45): The status lines that carry a planned question's type and variant hint to the…, AF3: the words the feedback shows for a format breakdown. Fixed text: the model…, FormatPart, LensTip, PartSpec, PartState, NamedTuple, StrEnum (+37 more)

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
Cohesion: 0.11
Nodes (18): Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: C2 — Custom Interviewer page (+10 more)

### Community 131 - "CandidateProfile"
Cohesion: 0.17
Nodes (22): Over the byte, page or unzipped-size limit of a résumé upload., Not a PDF or a Word document by its content (the file name is never trusted)., ResumeTooLargeError, ResumeUnsupportedError, CandidateProfile, ExpectedProfile, _key(), ProfileScore (+14 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.13
Nodes (28): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship(), _hex_lightness() (+20 more)

### Community 134 - "interview_report.py"
Cohesion: 0.16
Nodes (18): html_target(), main(), Path, UUID, Print the cost, effectiveness and efficiency of the interviewer. Numbers and…, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order., read_log_lines() (+10 more)

### Community 135 - "Blind ranking"
Cohesion: 0.05
Nodes (37): Blind ranking, Setup complete-behavioral-junior, Setup long-job-description-frontend-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid (+29 more)

### Community 136 - "get_logger"
Cohesion: 0.12
Nodes (33): get_logger(), Logger, 5. What can go wrong, structlog, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on…, test_a_key_that_only_contains_a_sensitive_word_is_kept(), test_a_logged_exception_is_one_line_with_the_traceback() (+25 more)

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
Cohesion: 0.05
Nodes (63): _check_hidden(), CorpusError, cosine_similarity(), _hash(), _listed(), load_corpus(), _parse_header(), parse_note() (+55 more)

### Community 142 - "test_reply_contract.py"
Cohesion: 0.08
Nodes (44): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split) (+36 more)

### Community 143 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 144 - "Implementation: T1 — Time-based interviews"
Cohesion: 0.11
Nodes (17): Baseline Failures, Changes Made, Check results, Current Step, Debug Log, Implementation: T1 — Time-based interviews, Known Issues, Links (+9 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "uuid"
Cohesion: 0.17
Nodes (16): Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), Base, The reference-note corpus (knowledge-base RAG) and the notes each interview was…, CandidateProfileRow, A user's résumé profile: at most one per user (the unique user_id is the… (+8 more)

### Community 148 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.15
Nodes (12): 13. Phase 2 real runs (yours), Baseline Failures, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+4 more)

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "ReplyAttempts"
Cohesion: 0.14
Nodes (17): Iterate to get `(attempt, seconds_left)` for each reply attempt that may start.…, ReplyAttempts, An extra set of runs (not used for the verdict), Failures, Scores, Still to do, U2 (tenacity) vs. the U0 baseline, clock_of() (+9 more)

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
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - "Implementation Steps"
Cohesion: 0.05
Nodes (59): get_synthesizer(), get_transcriber(), Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when no Deepgram key is configured…, audio_container(), AudioContainer, _has_signature(), StrEnum (+51 more)

### Community 160 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.11
Nodes (20): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+12 more)

### Community 161 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.15
Nodes (12): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+4 more)

### Community 162 - "Implementation Plan: U8c3 — Fallback to the old voice flow"
Cohesion: 0.13
Nodes (14): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8c3 — Fallback to the old voice flow, Implementation Steps, Overview, Plan Review (+6 more)

### Community 163 - "Feature: U8c3 — Fallback to the old voice flow"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c3 — Fallback to the old voice flow, Functional, Goal, Non-Functional (+6 more)

### Community 164 - "Implementation Plan: U8f — Live call screen"
Cohesion: 0.13
Nodes (14): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8f — Live call screen, Implementation Steps, Overview, Plan Review (+6 more)

### Community 165 - "settle"
Cohesion: 0.10
Nodes (20): Let every ready task run (a few loop turns), so a test sees the effect of the…, settle(), parametrize, The candidate's text reaches the call `after` seconds after the last question…, test_a_long_answer_is_not_cut_while_the_candidate_is_still_speaking(), test_a_phrase_said_over_the_question_is_dropped_like_one_said_after_it(), test_a_question_that_ends_because_the_candidate_left_is_spoken_not_interrupted(), test_a_question_the_candidate_cut_short_is_one_interrupted_question_and_speech_is_still_discarded() (+12 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links (+7 more)

### Community 167 - "exception_handlers.py"
Cohesion: 0.19
Nodes (22): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+14 more)

### Community 168 - "Langfuse Prompt Migration"
Cohesion: 0.33
Nodes (5): 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites

### Community 169 - "test_custom_interview.py"
Cohesion: 0.12
Nodes (25): 5. What can go wrong, _feedback(), _no_llm_call(), fixture, parametrize, POST /api/v1/interviews/custom: an interview made of the candidate's own pasted…, Answer the current question through the plain or the streamed route:…, _stored() (+17 more)

### Community 170 - "test_type_evals.py"
Cohesion: 0.10
Nodes (42): AF1: this repeat's typed questions as a blind sheet and a separate key (see…, _write_type_sheet(), build_sheet(), _labels(), NamedTuple, Namespace, Path, AF1's type adherence eval: a blind sheet of the model's typed questions, and a… (+34 more)

### Community 171 - "Implementation: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.13
Nodes (14): 1. Repeat phrases and the repeat check, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U8b2b — Repeat, finish on feedback, measure, Known Issues (+6 more)

### Community 172 - "test_feedback_format_breakdown.py"
Cohesion: 0.16
Nodes (33): interview(), old_result(), owner(), parts_reply(), fixture, AF3 step 6 end to end: after the score is stored, each typed thread with an…, A completed mixed interview of COUNT questions whose types follow the app's own…, run() (+25 more)

### Community 173 - "LLMError"
Cohesion: 0.03
Nodes (101): LLMError, Exception, Base for every provider failure. `retryable` marks faults that may pass on…, open_stream(), Attempted, _Call, _OutOfTime, BaseException (+93 more)

### Community 174 - "Implementation: U4 Prompt Registry"
Cohesion: 0.11
Nodes (16): The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U4 Prompt Registry (+8 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "scrub_contacts"
Cohesion: 0.14
Nodes (19): ProfileExtractionFailedError, Encrypted, corrupt, scanned, too little text, or no usable profile in it., The model gave no valid profile after the retry, timed out, or the provider…, ResumeUnreadableError, done(), Store the profile read from this file, replacing the user's previous one; any…, _phone_or_keep(), The text with email addresses and phone numbers replaced by placeholders;… (+11 more)

### Community 177 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 178 - "Project"
Cohesion: 0.24
Nodes (19): candidate_profile_block(), profile_query_text(), The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, Testing Strategy, _profile(), resume-aware-interview Step 2 (seam S1): the profile as prompt text and as… (+11 more)

### Community 179 - "Feature: AF3 — Format breakdown in feedback"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Edge Cases, Feature: AF3 — Format breakdown in feedback, Functional, Goal (+7 more)

### Community 180 - "Implementation Steps"
Cohesion: 0.05
Nodes (47): AbstractContextManager, Any, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,…, Run `task` once per item as one Langfuse experiment run (a dataset run the UI… (+39 more)

### Community 181 - "Feature: AF0 — Spike: marking format parts"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: AF0 — Spike: marking format parts, Functional, Goal, Non-Functional (+7 more)

### Community 182 - "Implementation: U3a LangChain foundation + first chains"
Cohesion: 0.13
Nodes (14): 9 -> 10. Stop: user-run comparison evals, Check results, Completed Steps, Current Step, Debug Log, Implementation: U3a LangChain foundation + first chains, Known Issues, Links (+6 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "Implementation: U8c1 — Turn-taking and timing"
Cohesion: 0.12
Nodes (16): 7. Live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U8c1 — Turn-taking and timing, Known Issues (+8 more)

### Community 185 - "read_resume"
Cohesion: 0.19
Nodes (19): _clean(), Exception, NamedTuple, Why a file was refused; `reason` is short and machine-readable (logged, never…, _read_docx(), _read_pdf(), read_resume(), ResumeRefusal (+11 more)

### Community 186 - "test_chat_contract.py"
Cohesion: 0.12
Nodes (28): Build, StreamOutcome, _collect(), _fake_stream(), _gemini(), _gemini_stream(), Profile, AIMessageChunk (+20 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.29
Nodes (10): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds(), test_a_write_retry_is_skipped_below_the_retry_minimum() (+2 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.12
Nodes (15): 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U2 — One tenacity retry policy for the AI call layer, Known Issues (+7 more)

### Community 190 - "TranscriptionResult"
Cohesion: 0.25
Nodes (5): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, test_125_s_or_an_unreported_duration_is_accepted()

### Community 191 - "test_write.py"
Cohesion: 0.24
Nodes (18): contextvars, A Langfuse client stand-in for experiment runs: datasets, `run_experiment` and…, call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), test_a_follow_up_takes_the_main_questions_category() (+10 more)

### Community 193 - "Implementation Plan: Live call in the interview room's UI"
Cohesion: 0.13
Nodes (14): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Live call in the interview room's UI, Implementation Steps, Overview, Plan Review (+6 more)

### Community 203 - "Feature: U8c2 — Barge-in"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c2 — Barge-in, Goal, Non-Functional, Out of Scope (+4 more)

### Community 207 - "Implementation: U5d — Focus the questions"
Cohesion: 0.10
Nodes (19): 4 (done) → waiting for the maintainer, Baseline Failures, Check results, Current Step, Debug Log, Implementation: U5d — Focus the questions, Known Issues, Links (+11 more)

### Community 210 - "Implementation: U8b2a — The agent runs a saved interview"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U8b2a — The agent runs a saved interview, Known Issues, Links, Open Questions (+5 more)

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

### Community 234 - "auth_header"
Cohesion: 0.05
Nodes (42): 7. What surprised me, Eval log (AI features only), auth_header(), _header(), Bearer header for a user; pass role to mint a token whose role claim differs…, answer(), _answer(), anyio_backend() (+34 more)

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

### Community 246 - "test_live_turn_service.py"
Cohesion: 0.04
Nodes (99): anyio_to_thread, Clock, Protocol, StrEnum, The live interviewer's rules, with no LiveKit in them (U8b2a): what to say on…, Numbers for the call's usage line, never what was said: wait phrases heard,…, Done when the line has been played or interrupted. Raises when speech is not…, Room (+91 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Implementation: AF2 — Rubric v2 and follow-up gaps per type"
Cohesion: 0.12
Nodes (15): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Done: 11. Real-model runs and comparison, Implementation: AF2 — Rubric v2 and follow-up gaps per type, Known Issues (+7 more)

### Community 249 - "Feature: Live call in the interview room's UI"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Defaults chosen (review these), Edge Cases, Feature: Live call in the interview room's UI, Functional, Goal (+7 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "mark_format_parts"
Cohesion: 0.06
Nodes (31): mark_format_parts(), ChatModel, Transport errors are retried by the call helper (on `clock`, waiting with…, AF0: can the model mark format parts? Results, Cost, Results per repeat, Setup, The stop rule (+23 more)

### Community 252 - "Feature: U8f — Live call screen"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8f — Live call screen, Functional, Goal, Non-Functional (+6 more)

### Community 253 - "test_prompt_sync.py"
Cohesion: 0.17
Nodes (18): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing() (+10 more)

### Community 255 - "test_layers.py"
Cohesion: 0.14
Nodes (26): ast, 5. What can go wrong, 6. Try it yourself, 5. What can go wrong, check_ai(), _one(), The layer rules of app/modules (CLAUDE.md, "Architecture"): route -> controller…, Every `app/ai` import of a feature module (`app.modules...`): the AI package is… (+18 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "Feature: U8c1 — Turn-taking and timing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c1 — Turn-taking and timing, Functional, Goal, Non-Functional (+5 more)

### Community 258 - "Implementation: AF1 — Question types and the planned mix"
Cohesion: 0.12
Nodes (15): 1. The plan helper, Baseline Failures, Changes Made, Current Step, Debug Log, Implementation: AF1 — Question types and the planned mix, Known Issues, Links (+7 more)

### Community 259 - "test_stream_turn.py"
Cohesion: 0.16
Nodes (31): Tests Pending, closed_soon(), Whether a vendor stream closed within `ticks` event-loop turns after the caller…, collect(), collect_failed(), follow_up_json(), inputs(), kinds() (+23 more)

### Community 260 - ".validate"
Cohesion: 0.11
Nodes (14): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The route's last good Langfuse text, else its routed repo version. Never does…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself (+6 more)

### Community 261 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links (+7 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "hint_for"
Cohesion: 0.09
Nodes (22): compute_overall(), The mean of every criterion score of every main question, rounded half up to…, hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works (+14 more)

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

### Community 269 - "Implementation Plan: Start an Interview (backend)"
Cohesion: 0.11
Nodes (18): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Start an Interview (backend), Module Structure & Layer Rules, Overview, Project Rules Applied, Ready to Implement (+10 more)

### Community 270 - "Feature: T1 — Time-based interviews"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: T1 — Time-based interviews, Goal, Non-Functional, Out of Scope (+4 more)

### Community 271 - "test_decide.py"
Cohesion: 0.32
Nodes (16): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), test_a_reply_that_breaks_the_schema_is_retried() (+8 more)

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

### Community 293 - "5. What can go wrong"
Cohesion: 0.11
Nodes (18): 5. What can go wrong, test_a_blank_answer_submits_nothing_and_the_agent_keeps_listening(), test_a_speech_error_is_the_outage_path_even_when_the_line_cannot_be_spoken(), test_a_turn_that_never_finishes_is_given_up_on_after_the_drain_time(), test_an_outage_speaks_the_fixed_line_then_leaves(), test_leaving_after_submitting_lets_the_turn_finish_and_says_nothing_after(), test_leaving_drops_gathered_speech_and_nothing_is_submitted(), test_leaving_ends_the_job_so_a_rejoin_does_not_find_a_silent_interviewer_in_the_room() (+10 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "interviews_live_turn_dependencies.py"
Cohesion: 0.07
Nodes (27): open_unit(), Builds the live turn service for the agent worker, with no FastAPI request…, get_profile_clock(), Monotonic clock for the extraction's time budget; tests swap in a fake one., Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1) (+19 more)

### Community 296 - "summarize_job_description"
Cohesion: 0.21
Nodes (16): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), llm_lines(), no_retry_waits(), fixture, parametrize, The job-description summary on the LangChain layer… (+8 more)

### Community 297 - "FakeSdk"
Cohesion: 0.19
Nodes (6): Skills Consulted, Testing Strategy, Constraints, FakeSdk, The slice of the Langfuse SDK the sync uses. A label lives on one version of a…, The registry version that carries `label` on this prompt.

### Community 298 - "parse_profile_reply"
Cohesion: 0.29
Nodes (16): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, parametrize, parse_profile_reply: the model's JSON -> a capped, cleaned CandidateProfile, or…, reply(), test_a_fenced_reply_is_read(), test_a_reply_outside_the_schema_is_invalid(), test_a_reply_that_is_not_one_json_object_is_invalid() (+8 more)

### Community 299 - "test_profile_redaction.py"
Cohesion: 0.21
Nodes (19): ChatModel, UUID, At most two attempts. Only a reply that came back but broke the contract is…, write(), assert_redacted(), assert_traced_in_full(), generations(), inputs() (+11 more)

### Community 300 - "interviewer_v6.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 301 - "interviewer_v6_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 302 - "interviewer_v7.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 303 - "test_interviews_config.py"
Cohesion: 0.23
Nodes (15): env(), fixture, MonkeyPatch, parametrize, Path, test_a_live_agent_setting_must_be_above_zero(), test_a_value_out_of_bounds_refuses_to_start(), test_each_setting_reads_its_existing_variable_name() (+7 more)

### Community 304 - "stream_write"
Cohesion: 0.07
Nodes (33): ChatModel, UUID, One streamed attempt: the question's text chunks (never the CATEGORY line),…, `write` for interviewer_v5, streamed: question text as Deltas, then the Written…, stream_draft(), stream_write(), Test Results, One streamed answer turn, through the code (+25 more)

### Community 305 - "RetrievalService"
Cohesion: 0.03
Nodes (73): _log_level(), NamedTuple, UUID, `profile_query` is the candidate profile's short items (only for an interview…, `top_k_by_input` is how many notes each input case gets (0 = none; default the…, Retrieval, RetrievalService, _skipped() (+65 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.15
Nodes (27): Affected Files & Patterns, _Broken, code_of(), parametrize, The speech gateway: the generic half of every speech call (checks, vendor…, A vendor adapter with a bug: it raises something that isn't an LLMError., stt_lines(), test_a_bad_upload_is_refused_before_the_vendor_is_called() (+19 more)

### Community 309 - "test_question_types.py"
Cohesion: 0.14
Nodes (29): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+21 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "build_context_manager"
Cohesion: 0.05
Nodes (50): PromptStore, PromptSource, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built…, Exactly this registry version's repo file (an eval's `--prompt`, or a test),…, Fetch every served route's label once. A failure or an unmatched text leaves…, repo_prompt_store(), ResolvedPrompt (+42 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 316 - "Feature: U5d — Focus the questions"
Cohesion: 0.06
Nodes (28): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, Slices in detail, U0: Baselines (+20 more)

### Community 317 - "Learn: Settings in groups, owned by the code that uses them"
Cohesion: 0.13
Nodes (15): Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, SpeechSettings, SttSettings, TtsSettings, 1. Why it exists, 2. What it is (+7 more)

### Community 318 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "test_generation_eval.py"
Cohesion: 0.09
Nodes (43): Read your filled-in sheet, print how often each arm ranked first, then post…, run_ranking(), Acceptance Criteria, Constraints, Edge Cases, Feature: C1 — Custom interviews in the backend, Goal, Non-Functional (+35 more)

### Community 322 - "test_posting_summaries.py"
Cohesion: 0.29
Nodes (13): fill_summaries(), main(), ChatModel, Path, The postings with a summary added where there was none, and one message per…, save_postings(), posting(), The posting-summaries command (U5a): the app's own summary call, once per… (+5 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "Implementation Plan: Langfuse Tracing"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 325 - "test_knowledge_ingest_cli.py"
Cohesion: 0.30
Nodes (13): main(), _parser(), ArgumentParser, ingest(), Path, The ingest command: python -m…, test_a_failure_partway_names_the_chunk_and_exits_1(), test_a_section_without_a_weak_answer_is_a_warning_and_still_ingests() (+5 more)

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "test_start_with_profile.py"
Cohesion: 0.22
Nodes (17): 5. What can go wrong, embedder(), first_question(), profile_of(), fixture, Starting an interview with the candidate's profile (resume-aware-interview Step…, A synthetic profile whose every free-text field carries `marker`, so a leak…, sent() (+9 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "Feature: U8b2a — The agent runs a saved interview"
Cohesion: 0.15
Nodes (11): Blockers, Constraints, Defaults chosen without asking (overrule at review), Feature: U8b2a — The agent runs a saved interview, Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 330 - "Feature: C2 — Custom Interviewer page"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: C2 — Custom Interviewer page, Goal, Out of Scope, Problem (+4 more)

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

### Community 336 - "total"
Cohesion: 0.17
Nodes (15): total(), Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal (+7 more)

### Community 337 - "interviews_controller.py"
Cohesion: 0.06
Nodes (46): PageParams, NamedTuple, InterviewsController, Interview lifecycle: request -> InterviewsService, domain result -> response…, CustomInterviewCreateIn, InterviewCreateIn, InterviewListItemOut, InterviewListOut (+38 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Implementation Plan: C2 — Custom Interviewer page"
Cohesion: 0.13
Nodes (14): _clean_questions(), Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: C2 — Custom Interviewer page, Overview, Plan Review (+6 more)

### Community 341 - "Implementation Plan: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Learning Log (`learnings.md`), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 344 - "build_tracer"
Cohesion: 0.09
Nodes (23): build_tracer(), On only when both keys are set. `environment` labels every trace: the caller…, lifespan(), FastAPI, 7. What surprised me, Ready to Implement, Baseline Failures, Commit message suggestion (+15 more)

### Community 347 - "plan_questions"
Cohesion: 0.27
Nodes (14): plan_questions(), UUID, The planned mix of question types for a generated interview (AF1). Pure and…, One entry per main question. Shuffled blocks that hold every allowed type once…, parametrize, test_behavioral_two_questions_are_two_different_types(), test_count_one_gives_a_single_allowed_type_and_the_seed_picks_it(), test_different_session_ids_give_different_orders() (+6 more)

### Community 348 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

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
Cohesion: 0.07
Nodes (30): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, ParsedNote, Why the corpus leans too much on drafted notes, or None. A model grounded on a…, source_share_problem(), 9. Go deeper / Still open, Testing Strategy, Baseline Failures (+22 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "GoogleEmbedder"
Cohesion: 0.03
Nodes (72): Embedder, EmbeddingResult, BaseModel, Protocol, build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, GoogleEmbedder, Any (+64 more)

### Community 368 - "test_transcript.py"
Cohesion: 0.27
Nodes (11): fixture, shape(), started(), test_a_legacy_answer_without_a_reaction_has_no_item(), test_abandoned_session_stops_where_it_was_left(), test_answered_turns_come_back_in_conversation_order(), test_completed_session_shows_every_question(), test_fresh_session_shows_only_the_first_question() (+3 more)

### Community 369 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.12
Nodes (15): The notes stored for this interview at start, rank order; none for interviews…, 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links (+7 more)

### Community 370 - "AppError"
Cohesion: 0.02
Nodes (102): AppError, BadRequestError, ErrorBody, ErrorResponse, Any, BaseModel, Exception, Base for expected errors. Services raise these instead of HTTPException. (+94 more)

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

### Community 379 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Goal, Non-Functional, Out of Scope (+5 more)

### Community 380 - "5. What can go wrong"
Cohesion: 0.12
Nodes (16): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+8 more)

### Community 381 - "test_get_interview.py"
Cohesion: 0.12
Nodes (8): Findings, fixture, parametrize, An owner with one started 3-question interview; returns (owner, POST response…, started(), test_detail_returns_the_minutes_or_null(), test_interview_routes_document_error_responses(), test_minutes_are_listed_and_a_count_interview_has_none()

### Community 382 - ".with_structured_output"
Cohesion: 0.17
Nodes (10): Approaches Considered, FakeChatReply, FakeStreamReply, AIMessage, Any, BaseMessage, BaseModel, ChatGenerationChunk (+2 more)

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "._provider_call"
Cohesion: 0.31
Nodes (6): _message(), AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 385 - "Learn: the live call screen (U8f)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 386 - "interviews_feedback_turn.py"
Cohesion: 0.05
Nodes (61): BuiltContext, The labelled text the write call is asked for (the parser reads it back…, ScoreResult, _answers(), _Attempts, CallUsage, FeedbackGenerator, BaseModel (+53 more)

### Community 387 - "test_topic_order_routing.py"
Cohesion: 0.21
Nodes (15): 5. What can go wrong, inputs(), parametrize, The U5d topic-order interviewer prompts (v11 for a job description, v12 for a…, system_text(), test_a_pinned_plain_version_is_what_a_job_description_only_interview_sends(), test_a_pinned_profile_version_is_what_a_resume_interview_sends_with_or_without_a_job_description(), test_each_new_prompt_changes_only_the_topic_rules_of_its_parent() (+7 more)

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "test_reaction_pick.py"
Cohesion: 0.22
Nodes (14): pick_reaction(), Random, A predefined, neutral acknowledgement for the answer just given; never the same…, Testing Strategy, pick(), parametrize, test_a_one_entry_pool_still_works(), test_every_category_and_level_group_has_a_pool() (+6 more)

### Community 390 - "prompt_template"
Cohesion: 0.27
Nodes (13): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, parametrize, The shared prompt loader (prompt-registry AC9, EC13) and the text -> LangChain…, _system(), test_a_missing_variable_fails_before_any_model_call_naming_it(), test_an_empty_history_adds_no_messages(), test_every_registry_file_renders_exactly_like_the_old_renderer() (+5 more)

### Community 391 - "test_live_caller.py"
Cohesion: 0.16
Nodes (12): Result, run_scenario(), _Agent, _Mic, The parts of the scripted caller (live_caller.py) that need no room: the WAV…, Stands in for the microphone: nothing is played or waited for, only counted., Speaks (is loud) once the mic has said `after` clips., test_an_agent_that_never_answers_has_no_delay() (+4 more)

### Community 392 - "Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)"
Cohesion: 0.33
Nodes (5): 3. Commands, 4. Environment gotchas, 5. Test baseline to compare against, 7. Reference material, Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)

### Community 393 - "QuestionCategory"
Cohesion: 0.11
Nodes (37): _check_question(), HeaderSplit, InterviewerReply, _normalized(), parse_interviewer_reply(), parse_streamed_reply(), BaseModel, NamedTuple (+29 more)

### Community 394 - "LLMResult"
Cohesion: 0.03
Nodes (128): anyio, EmbeddingKind, EmbeddingSizeError, StrEnum, The embedding contract features code against, separate from the chat model. An…, A vector of another length than configured. Vectors of different sizes can't be…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, What every eval task moved onto Langfuse experiments shares (langfuse-… (+120 more)

### Community 395 - "Round 1 (prompts v14-v16)"
Cohesion: 0.14
Nodes (12): AF1 (question types and the planned mix) vs. the baselines, Failures, Left to do, Left to do, Round 1 (prompts v14-v16), Round 2 (prompts v17-v19, sharper type definitions), Scores, Scores (+4 more)

### Community 396 - "build_live_stt"
Cohesion: 0.21
Nodes (13): build_live_stt(), build_live_tts(), The Deepgram plugins the live agent worker plugs into its LiveKit session:…, Streaming transcription for the call; None without a Deepgram key., The interviewer's voice for the call; None without a Deepgram key., livekit_plugins, STT, anyio (+5 more)

### Community 397 - "Implementation: C3 — Feedback on custom interviews"
Cohesion: 0.12
Nodes (15): 9. The baseline comparison (after the maintainer's runs), Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: C3 — Feedback on custom interviews, Links (+7 more)

### Community 398 - "feedback_score_v4.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 399 - "U0 baselines"
Cohesion: 0.13
Nodes (14): AF1 baselines (question types, v17-v19), AF2 baselines (rubric v2, follow-up gaps per type), AF3 baselines (format breakdown, format_parts_v1 on a larger set), Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1) (+6 more)

### Community 400 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.08
Nodes (23): LlmSettings, ProviderConfig, BaseModel, field_validator, One listed provider, resolved from its vendor settings., Assertion edits for renamed setting paths (AC10), Baseline Failures, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module) (+15 more)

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

### Community 406 - "LLMServerError"
Cohesion: 0.04
Nodes (85): LLMRateLimitError, LLMRequestError, LLMServerError, LLMTimeoutError, 5xx or a dropped connection: the provider's side failed., Other 4xx (bad key, bad request): retrying sends the same broken request again., _from_status(), _google_error() (+77 more)

### Community 407 - "rubric_version"
Cohesion: 0.05
Nodes (41): The rubric these threads are scored with, stored on the feedback row., rubric_version(), 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+33 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 410 - "follow_up_decision_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 411 - "5. What can go wrong"
Cohesion: 0.26
Nodes (13): 5. What can go wrong, in_temp_dir(), fixture, MonkeyPatch, parametrize, Path, Server startup refuses an unknown or misspelled key in `.env`, naming it (spec…, The lifespan reads `.env` from the current directory; CI has none, so each test… (+5 more)

### Community 412 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Goals (standing in for the spec), Implementation Plan: Split interviews_dependencies.py by responsibility, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 413 - "Feature: Settings refactor (grouped, owned by their users)"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: Settings refactor (grouped, owned by their users), Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 414 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+5 more)

### Community 415 - "interviews_agent_main.py"
Cohesion: 0.02
Nodes (136): AgentServer, AgentSession, AgentSessionUsage, build_prompt_store(), Stop the line playing now and any queued behind it. True when a line was…, attach_events(), on_close(), on_error() (+128 more)

### Community 416 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 417 - "llm"
Cohesion: 0.04
Nodes (77): log_switch(), Logger, One event per hand-over: provider names and the error class only, never text., complete_chat(), complete_structured(), Any, ChatModel, NamedTuple (+69 more)

### Community 418 - "build_usage_report"
Cohesion: 0.35
Nodes (11): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums(), test_no_percentiles_without_llm_turns() (+3 more)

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
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+4 more)

### Community 423 - "check_sdks"
Cohesion: 0.18
Nodes (13): Review, check_sdks(), _is_agent_folder(), _is_allowed_in_agent(), _is_llm_library(), parametrize, Every import of LangChain or a vendor SDK in an `app/` file outside `app/ai/`…, `from livekit import rtc` is the framework; `from livekit import api` or… (+5 more)

### Community 424 - "Learn: one room UI for Join now and Join live"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 425 - "Learn: feedback for custom interviews (C3)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: feedback for custom interviews (C3)

### Community 426 - "live_caller.py"
Cohesion: 0.28
Nodes (14): struct, build_clips(), clock(), main(), nearest_rank(), part_a(), part_b(), part_c() (+6 more)

### Community 427 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 428 - "Feature: U8b1 — Live token route"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+6 more)

### Community 429 - "WindowLedger"
Cohesion: 0.06
Nodes (46): `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, _counts(), FullHistory, A main-question write that carries the interview's own data: reference notes…, How many notes and whether the profile went into this write (numbers only, for…, WindowLedger, WithInterviewData (+38 more)

### Community 431 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 432 - "Level"
Cohesion: 0.05
Nodes (101): prompt_registry(), The app's registry, loaded once per process., What the interview LLM calls send: the tasks and strategies registered with the…, InterviewType, Level, LevelGroup, Reactions are warmer for people early in their career and briefer for…, EvalSetup (+93 more)

### Community 433 - "Implementation: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Deviations from Plan, Implementation: Eval runs in Langfuse (scores + datasets), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 434 - "Learn: the interviewer agent that runs a saved interview (U8b2a)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: the interviewer agent that runs a saved interview (U8b2a), Start the worker

### Community 435 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 436 - "Implementation Steps"
Cohesion: 0.11
Nodes (22): Page, page_params(), BaseModel, Query, Offset pagination shared by every list endpoint, so clients see one query…, UsersController, get_controller(), get_service() (+14 more)

### Community 437 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 438 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Interview Feedback and Scoring (Slice 6) (+7 more)

### Community 439 - "tests/conftest.py"
Cohesion: 0.06
Nodes (37): health_check(), CurrentUserDep, io, sqlalchemy_pool, tempfile, AppLogs, client(), default_chat_model() (+29 more)

### Community 440 - "test_context_controller.py"
Cohesion: 0.36
Nodes (10): candidate_messages(), noted(), run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer(), test_notes_never_appear_in_responses_or_logs() (+2 more)

### Community 441 - "Learn: custom interviews in the backend (C1)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: custom interviews in the backend (C1)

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

### Community 448 - "FakeLangfuse"
Cohesion: 0.07
Nodes (24): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Prompt registry (one place for prompt versions and routing), experiment() (+16 more)

### Community 449 - "format_parts_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 450 - "Learn: time-based interviews (T1)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: time-based interviews (T1)

### Community 451 - "Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 452 - "types.py"
Cohesion: 0.18
Nodes (8): downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, portable_vector(), Column types shared by every module., A fixed-size vector column: pgvector's `vector(size)` on Postgres, a JSON list…, pgvector_sqlalchemy, sqlalchemy_types, TypeEngine

### Community 453 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

### Community 454 - "Learn: the Custom Interviewer page (C2)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 455 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+6 more)

### Community 456 - "interviews_format_parts_evals.py"
Cohesion: 0.06
Nodes (56): build_format_parts_context(), FormatParts, FormatPartsInputs, NamedTuple, CaseRun, _dataset_item(), format_parts_run_scores(), format_parts_scores_for() (+48 more)

### Community 457 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 458 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 459 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.17
Nodes (16): Testing Strategy, Baseline Failures, Test Results, Baseline Failures, Testing Strategy, Baseline Failures, Test Results, Testing Strategy (+8 more)

### Community 460 - "test_llm_fixture.py"
Cohesion: 0.33
Nodes (9): _ask(), parametrize, The `llm` fixture (U3b1): the chat model the app gets serves every task,…, _streamed(), test_a_scripted_error_reaches_the_chat_model_caller_unchanged(), test_one_write_script_serves_blocking_and_streamed_calls_in_order(), test_the_chat_model_routes_by_system_prompt(), test_the_summary_goes_to_its_own_chat_fake() (+1 more)

### Community 461 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 462 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 463 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.18
Nodes (10): Assumptions to verify (external system behaviour), Blockers, Edge Cases, Feature: Langfuse experiments for the interviews evals, Goal, Out of Scope, Problem, Project Conventions (+2 more)

### Community 464 - "Implementation Steps"
Cohesion: 0.10
Nodes (19): Deviations Found During Implementation, Implementation Plan: SSE Streaming of the Interview Turn (Slice 4), Implementation Steps, Overview, Phase A: plumbing and progress events, Phase B: streaming the question text, Project Rules Applied, Ready to Implement (+11 more)

### Community 465 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Ready to Implement, Skills Consulted (+2 more)

### Community 466 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.20
Nodes (9): Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 467 - "Call"
Cohesion: 0.24
Nodes (6): RemoteParticipant, Call, listen(), Self, One interview: started through the API, joined as its owner, with a microphone…, Track

### Community 468 - "C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline"
Cohesion: 0.29
Nodes (6): C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline, Decision, Failures, Scores, The new cases, What this shows

### Community 469 - "Learn: counting barge-in (a candidate cutting a question short)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: counting barge-in (a candidate cutting a question short)

### Community 470 - "Clip"
Cohesion: 0.22
Nodes (8): Clip, The PCM of an Aura `linear16` WAV. Parsed by hand: a streamed WAV may carry a…, read_wav(), parametrize, A WAV header the way a streamed response writes it (an unknown data length)…, test_read_wav_refuses_what_it_cannot_play(), test_read_wav_takes_the_audio_even_when_the_declared_length_is_wrong(), wav()

### Community 471 - "feedback_score_v3.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 472 - "feedback_write_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 473 - "Implementation Plan: AF1 — Question types and the planned mix"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AF1 — Question types and the planned mix, Overview, Plan Review, Project Rules Applied (+5 more)

### Community 474 - "AiSettings"
Cohesion: 0.09
Nodes (36): AiSettings, App, database and auth settings. Every other group lives with its owner: the AI…, Settings, known_env_names(), Every variable some settings group reads: core, AI and the interviews feedback…, FeedbackSettings, End-of-interview feedback: a score call, then a write call, under one budget…, 4. How it works (+28 more)

### Community 475 - "pytest"
Cohesion: 0.11
Nodes (8): pytest, parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text(), Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient

### Community 476 - ".build"
Cohesion: 0.06
Nodes (37): The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, _json(), _gap_meaning(), The six AF2 gaps are new to the writer: say what each means (built from the…, App data at the end of the last user message; untrusted parts (questions,…, _status_block(), Empty when the question is untyped, so an untyped interview sends exactly what…, type_status_lines() (+29 more)

### Community 477 - "StreamedTurn"
Cohesion: 0.33
Nodes (4): NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, StreamedTurn

### Community 478 - "interviews_feedback_controller.py"
Cohesion: 0.09
Nodes (26): feedback_out(), FeedbackController, _parts_out(), UUID, End-of-interview feedback: request -> FeedbackService, stored row ->…, The feedback and True when generated now (201), False when it was already…, What the client sees. Scores and text only once generated, so a half-written or…, FeedbackEvidenceOut (+18 more)

### Community 479 - "test_format_parts.py"
Cohesion: 0.47
Nodes (9): outcomes(), The format-parts call (AF0 step 6): one question, its type and the answer in;…, run(), story_reply(), test_a_transport_error_gives_no_result_and_returns_the_error(), test_a_valid_reply_gives_the_marked_parts_and_its_usage(), test_an_invalid_first_reply_is_retried_once_and_the_second_is_used(), test_no_answer_or_quote_text_reaches_the_logs() (+1 more)

### Community 480 - "AF2 (rubric v2 and follow-up gaps per type) vs. the baselines"
Cohesion: 0.22
Nodes (7): AF2 (rubric v2 and follow-up gaps per type) vs. the baselines, Case sets, Failures, How the runs were made, Per-call token change, Scores, What this shows

### Community 481 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 482 - "AgentAudio"
Cohesion: 0.22
Nodes (3): AgentAudio, What the agent's audio track did: when it was loud and for how long. Pure, so…, test_agent_audio_counts_only_loud_frames()

### Community 483 - "test_job_description_summary.py"
Cohesion: 0.33
Nodes (6): parametrize, stored_session(), test_a_long_job_description_is_summarised_once_and_used_in_every_call(), test_a_short_or_missing_job_description_makes_no_extra_call(), test_an_unusable_summary_keeps_the_original_and_the_interview_starts(), test_summary_usage_is_logged_with_its_own_prompt_version()

### Community 484 - "question_count_for_minutes"
Cohesion: 0.27
Nodes (8): question_count_for_minutes(), Main questions that fit `minutes` at `rate` minutes each (a main question and…, Deviations from Plan, test_an_item_has_only_the_table_fields(), parametrize, test_count_has_a_floor_of_one(), test_count_is_capped_at_the_maximum(), test_default_rate_maps_minutes_to_main_questions()

### Community 485 - "_RoutedChatModel"
Cohesion: 0.29
Nodes (6): Plan Review, Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel

### Community 486 - "Mic"
Cohesion: 0.38
Nodes (3): Mic, A microphone that never goes silent on the wire: waiting is done by feeding…, Feed silence until `done()` or `timeout` seconds; True when `done()` came first.

### Community 487 - "test_feedback_typed_context.py"
Cohesion: 0.53
Nodes (9): build(), AF2: a typed interview's score call sends feedback_score_v4 with the rubric of…, system_and_user(), test_a_mixed_interview_lists_all_five_types(), test_a_typed_behavioral_interview_sends_v4_with_only_the_behavioral_types(), test_a_typed_technical_interview_lists_only_concept_and_design(), test_an_untyped_interview_still_sends_v3_and_names_the_category(), test_the_candidates_words_never_change_the_system_prompt() (+1 more)

### Community 488 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

### Community 489 - "custom"
Cohesion: 0.22
Nodes (9): 2. What it is, Blockers, 2. What it is, Functional, Non-Functional, Requirements, Completed Steps, custom() (+1 more)

### Community 490 - "test_type_prompts.py"
Cohesion: 0.39
Nodes (8): parametrize, The six AF1 interviewer prompts: one shared type-rules section each, and the…, section(), test_a_new_version_is_its_base_plus_the_type_section_and_nothing_else(), test_all_six_carry_the_same_section_and_name_the_five_types_and_the_app_decides(), test_each_live_interviewer_route_sends_its_af1_version(), test_round_two_changes_only_the_type_section(), test_the_section_draws_the_lines_the_round_one_eval_found_crossed()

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

### Community 503 - "check_layers"
Cohesion: 0.25
Nodes (8): Testing Strategy, Blockers & Resolutions, Known Issues, check_layers(), _imports(), Every layer-rule violation in `files` (repo-relative path -> source), as…, (absolute module, imported names) per import statement; relative imports…, test_clean_layer_imports_have_no_violations()

### Community 504 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.25
Nodes (7): Approaches Considered, Blockers & Resolutions, Implementation Plan: U4 Prompt Registry, Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation

### Community 505 - ".replace_for_user"
Cohesion: 0.33
Nodes (4): datetime, UUID, The user's one profile, inserted or replaced in one commit. Select-then-write…, Hard delete; a no-op when there is none.

### Community 507 - "InterviewerInputs"
Cohesion: 0.07
Nodes (66): decide(), ChatModel, UUID, At most two attempts within the decide cap; any failure means "next_question"…, InterviewerInputs, Plain values for one interviewer or decide call., Decision, Interviewer (+58 more)

### Community 508 - "RecordingClient"
Cohesion: 0.22
Nodes (3): Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, recording(), RecordingClient

### Community 509 - "case"
Cohesion: 0.50
Nodes (4): case(), fixture, A write or stream run writes AF1's type sheets next to `--sheet` (default…, type_sheet_dir()

### Community 510 - "usage_report.py"
Cohesion: 0.53
Nodes (4): main(), Print stored LLM usage per interview: tokens per question position and per…, test_an_empty_database(), test_reports_stored_questions_grouped_by_interview()

### Community 511 - "Langfuse Prompt Migration"
Cohesion: 0.33
Nodes (5): 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites

### Community 513 - "check_core"
Cohesion: 0.33
Nodes (6): Skills Consulted During Implementation, check_core(), Every `app/core` import of a feature module (`app.modules...`) or of…, test_a_core_file_importing_a_feature_module_is_reported(), test_a_core_file_importing_only_core_and_libraries_is_clean(), test_the_real_core_imports_no_feature_module()

### Community 514 - "test_format_parts_answers.py"
Cohesion: 0.60
Nodes (5): AF3 step 2: the marking call reads every answer of a thread and obeys a time…, reply(), run(), test_every_answer_of_the_thread_is_inside_the_answer_block_of_the_prompt(), test_the_budget_bounds_the_call_below_the_default_cap()

### Community 515 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 516 - "sortable"
Cohesion: 0.40
Nodes (5): fixture, Five sessions stored directly (oldest first), with values that sort differently…, One interview of each status, started in this order: completed, then abandoned,…, sortable(), three_statuses()

### Community 517 - ".chat"
Cohesion: 0.40
Nodes (4): 1. Inventory every prompt (before writing any code), 1. Inventory every prompt (before writing any code), Constraints, LLMStream

### Community 518 - "_parser"
Cohesion: 0.40
Nodes (5): _non_negative_seconds(), _parser(), _positive(), ArgumentParser, test_the_blocking_arms_use_the_json_prompts()

### Community 519 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 521 - "answered"
Cohesion: 0.40
Nodes (5): answered(), fixture, An owner with a started backend interview: (owner, session_id, first question)., The first question answered: (owner, session_id, q1, the reaction, q2)., started()

## Knowledge Gaps
- **2334 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+2329 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4606 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **82 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LLMError` connect `LLMError` to `interviews_feedback_turn.py`, `LLMResult`, `User`, `ChatMessage`, `test_speech_contracts.py`, `LLMServerError`, `interviews_evals.py`, `Implementation Steps`, `llm`, `fake_reply`, `interviews_answer_service.py`, `FakeChatModel`, `summarize_job_description`, `test_profile_redaction.py`, `stream_write`, `RetrievalService`, `test_gateway.py`, `test_rag_evals.py`, `TranscriptionResult`, `test_format_parts_evals.py`, `FakeEmbedder`, `Implementation Plan: Langfuse Tracing`, `test_chat_stream.py`, `interviews_feedback_service.py`, `FakeProvider`, `build_chat_model`, `Cuewise BE — Project Instructions`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `MessageRole`, `Feature: Langfuse Tracing`, `interviews_constants.py`, `GoogleEmbedder`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `InterviewerInputs`, `interviews_rag_evals.py`, `mark_format_parts`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Why does `Tracer` connect `Tracer` to `interviews_feedback_turn.py`, `test_generation_arms.py`, `test_ranking_verdict.py`, `main`, `test_summary_evals.py`, `LLMResult`, `ContextManager`, `test_decide.py`, `ChatMessage`, `LLMServerError`, `5. What can go wrong`, `test_feedback_endpoint.py`, `test_tracing_lifespan.py`, `interviews_agent_main.py`, `interviews_answer_service.py`, `fake_reply`, `interviews_evals.py`, `llm`, `FakeChatModel`, `interviews_live_turn_dependencies.py`, `summarize_job_description`, `test_profile_redaction.py`, `LLMError`, `Implementation: U4 Prompt Registry`, `RetrievalService`, `Implementation: Eval runs in Langfuse (scores + datasets)`, `Implementation Steps`, `build_context_manager`, `test_feedback_turn.py`, `prompts_sync.py`, `FakeLangfuse`, `test_generation_eval.py`, `test_write.py`, `test_format_parts_evals.py`, `JobRole`, `interviews_format_parts_evals.py`, `test_chat_stream.py`, `test_feedback_evals.py`, `Feature: Langfuse experiments for the interviews evals`, `interviews_feedback_service.py`, `FakeProvider`, `build_tracer`, `ai_dependencies.py`, `test_prompt_store.py`, `build_chat_model`, `pytest`, `test_feedback_mark.py`, `interviews_constants.py`, `test_live_turn_service.py`, `profile_evals.py`, `interviews_rag_evals.py`, `test_retrieval_eval.py`, `RecordingClient`, `test_prompt_sync.py`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **Why does `InterviewSession` connect `interviews_constants.py` to `test_interview_report.py`, `sortable`, `interview_report.py`, `test_knowledge_postgres.py`, `get_logger`, `test_list_interviews.py`, `uuid`, `LLMServerError`, `test_feedback_endpoint.py`, `interviews_evals.py`, `interviews_answer_service.py`, `test_answer_interview.py`, `interviews_live_turn_dependencies.py`, `test_custom_interview.py`, `test_feedback_format_breakdown.py`, `test_speech.py`, `test_transcribe.py`, `FollowUpGap`, `test_question_types.py`, `test_start_llm.py`, `interviews_report.py`, `test_start_with_profile.py`, `test_live_token.py`, `interviews_controller.py`, `test_follow_ups.py`, `test_knowledge_ingest.py`, `test_job_description_summary.py`, `test_create_interview.py`, `test_transcript.py`, `test_answer_stream.py`, `test_live_turn_service.py`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 36 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `Implementation Steps`) actually correct?**
  _`FakeChatModel` has 36 INFERRED edges - model-reasoned connections that need verification._
- **Are the 59 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 59 INFERRED edges - model-reasoned connections that need verification._
- **Are the 109 inferred relationships involving `QuestionType` (e.g. with `FeedbackThread` and `StoredQuestion`) actually correct?**
  _`QuestionType` has 109 INFERRED edges - model-reasoned connections that need verification._
- **Are the 68 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 68 INFERRED edges - model-reasoned connections that need verification._
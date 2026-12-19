# Graph Report - cuewise-be  (2026-12-18)

## Corpus Check
- 819 files · ~914,262 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 18 file(s) not represented in the graph (top: (none) 6, .jsonl 5, .example 1)

## Summary
- 11561 nodes · 31793 edges · 514 communities (449 shown, 65 thin omitted)
- Extraction: 79% EXTRACTED · 21% INFERRED · 0% AMBIGUOUS · INFERRED: 6661 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `da27e538`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- test_retry.py
- test_generation_arms.py
- test_interview_report.py
- test_ranking_verdict.py
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- FakeClient
- profile_evals.py
- test_knowledge_postgres.py
- test_summary_evals.py
- interviews_feedback_controller.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- tests/conftest.py
- test_deepgram.py
- test_realtime_livekit.py
- interviews_constants.py
- test_safe_fetch.py
- Implementation: Langfuse Tracing
- Implementation Steps
- cuewise-be
- SafeFetcher
- tracing_tracer.py
- test_feedback_endpoint.py
- test_live_turn_service.py
- User
- test_af2_evals.py
- InterviewQuestion
- test_tracing.py
- test_chat.py
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- QuestionType
- interviews_rag_evals.py
- test_note_rubric_warnings.py
- interviews_feedback.py
- auth_dependencies.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_live_caller.py
- Blind ranking
- test_speech.py
- test_transcribe.py
- test_config.py
- interviews_context.py
- decision
- pytest
- split_wait_phrase
- get_logger
- test_context_strategies.py
- test_start_llm.py
- test_job_url.py
- Interview Answer Formats Roadmap (Cuewise)
- interviews_report.py
- validate_summary
- test_feedback_turn.py
- retrieval_run_scores
- Implementation: Context Management for the Interview LLM Calls
- Rules
- prompts_registry.py
- test_format_parts_evals.py
- FakeEmbedder
- profile_reply.py
- test_profile_routes.py
- test_retrieval_case_set.py
- test_live_summary.py
- decode_token
- test_job_url_utils.py
- Implementation Steps
- test_guards.py
- test_live_token.py
- .routes
- Implementation: Résumé upload and candidate profile (Slice 8c)
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- test_feedback_evals.py
- _Stt
- Implementation Plan: AF3 — Format breakdown in feedback
- FakeProvider
- test_decide_typed.py
- failed
- topic_order_verdicts
- test_follow_ups.py
- Project
- .build
- test_agent_call.py
- interviews_live_dependencies.py
- test_prompt_store.py
- build_chat_model
- Cuewise BE — Project Instructions
- test_settings_base.py
- Langfuse Observability
- Implementation Plan: U8b2a — The agent runs a saved interview
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- interviews_answer_controller.py
- InputCase
- check_prompts
- Implementation: Résumé-aware interview (Slice 8d)
- test_profile_read_resume.py
- test_feedback_mark.py
- Implementation: AF3 — Format breakdown in feedback
- test_create_interview.py
- Implementation: Follow-up Questions (decide / write split)
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- audio_container
- InterviewSession
- Learn: marking format parts (AF0 spike)
- Langfuse
- Implementation: Live call in the interview room's UI
- ReferenceNote
- ReadableRenderer
- The fundamentals
- Langfuse Implementation Notes
- Slices in detail
- test_rag_evals.py
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- test_turn_unavailable.py
- interviews_report_render.py
- interviews_formats.py
- interviews_feedback_evals.py
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Implementation: C2 — Custom Interviewer page
- Feature: Follow-up Questions (decide / write split)
- Judge Calibration
- profile_resume_utils.py
- test_decide.py
- Blind ranking
- interviews_controller.py
- Prompt Engineering
- Implementation: C1 — Custom interviews in the backend
- Langfuse Implementation Notes
- interviews_knowledge_utils.py
- test_reply_contract.py
- Feature: Context Management for the Interview LLM Calls
- interviews/conftest.py
- Langfuse v4 project migration
- Judge Calibration
- uuid
- Learn: Job URL import and SSRF (Slice 8b)
- Prompt Engineering
- setup_logging
- interviews_retrieve.py
- Implementation: Agentic Workflow v2
- Implementation: U8a — LiveKit spike
- test_start_reference_notes.py
- Feature: AI module restructure (`app/ai/` by capability)
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- profile_service.py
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
- interviews_evals.py
- TracerHandle
- test_feedback_format_breakdown.py
- LLMError
- realtime_livekit.py
- Blind ranking
- scrub_contacts
- Feature: U1 structlog (structured JSON logs)
- Implementation Plan: Job URL (Slice 8b)
- Feature: AF3 — Format breakdown in feedback
- Tracer
- Feature: AF0 — Spike: marking format parts
- Feature: SSE Streaming of the Interview Turn (Slice 4)
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: U8c1 — Turn-taking and timing
- test_profile_evals.py
- FakeChatModel
- test_turn_budget.py
- Platform and DevOps practice
- EmbeddingKind
- Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)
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
- run_call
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
- Implementation: U4 Prompt Registry
- Implementation Plan: AF1 — Question types and the planned mix
- feedback_score_v1.md
- Feature: AF3a — Format hint while answering
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- Feature: U3b1 Interview calls on LangChain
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
- FakeSdk
- parse_profile_reply
- test_chat_contract.py
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- PromptStore
- interviews_model_schemas.py
- RetrievalService
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- test_question_types.py
- interviewer_v7_json.md
- prompt_registry
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- InterviewFeedback
- summarize_job_description
- Learn: Settings in groups, owned by the code that uses them
- test_retry_budget.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- test_generation_eval.py
- interviews_posting_summaries.py
- Feature: LLM as the Interviewer (it asks the questions)
- Implementation Plan: Langfuse Tracing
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
- test_rubric_v2.py
- test_answer_stream.py
- Setup neither-devops-mid
- Setup notes-designer-mid
- Implementation Plan: C2 — Custom Interviewer page
- test_reaction_pick.py
- app_logs
- Implementation: Layered Modules (route -> controller -> service -> repository)
- test_knowledge_ingest_cli.py
- Learn: the fallback to the old voice flow (U8c3)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Implementation: Split interviews_dependencies.py by responsibility
- Setup strong-backend-mid
- GoogleEmbedder
- Transcriber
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
- bind_log_context
- Learn: Turn-taking and timing in a live voice interview (U8c1)
- prompt_template
- .with_structured_output
- U5n: notes per input case vs the notes-on baseline
- plan_questions
- Learn: the live call screen (U8f)
- Feature: C3 — Feedback on custom interviews
- profile_resume_files.py
- U5d: topic order per input case vs U5n's shipped prompts
- Implementation: AI module restructure
- get_current_user
- run_scenario
- quote_problem
- score_json
- InterviewerInputs
- test_list_users.py
- build_live_stt
- Implementation Plan: Follow-up Questions (decide / write split)
- feedback_score_v4.md
- json
- Implementation: Settings refactor (grouped, owned by their users)
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- typing
- auth_header
- interviewer_v13_json.md
- Grader
- follow_up_decision_v2.md
- note_parsing.py
- test_transcript.py
- Role
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- interviews_agent_main.py
- Learn: counting barge-in (a candidate cutting a question short)
- LLMResult
- Learn: Langfuse experiments for the interviews evals
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- test_answer_interview.py
- Learn: Adding interview roles (designer, qa, devops)
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- .complete
- Learn: one room UI for Join now and Join live
- Learn: feedback for custom interviews (C3)
- live_caller.py
- Learn: Context management (what to send, and what it costs)
- Feature: U8b1 — Live token route
- build_context_manager
- main
- JobRole
- Learn: Layered architecture (route -> controller -> service -> repository)
- Implementation: C3 — Feedback on custom interviews
- Learn: Streaming and latency (Slice 4, SSE)
- Implementation Steps
- test_me.py
- build_usage_report
- Implementation: U1 structlog (structured JSON logs)
- ContextManager
- test_context.py
- Feature: AF1 — Question types and the planned mix
- Feature: Résumé-aware interview (Slice 8d)
- AF3 (format breakdown in feedback) vs. the AF0 bars and the baselines
- livekit_protocol_room
- Implementation: U8c2 — Barge-in
- Langfuse CI/CD
- format_parts_v1.md
- Implementation: AF0 — Spike: marking format parts
- Langfuse CI/CD
- Implementation: AF3a — Format hint while answering
- CandidateProfile
- test_answer_llm.py
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- RetrievalCase
- Feature: U5d — Focus the questions
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- fakes_chat.py
- FeedbackEvalCase
- Learnings: U5d — Focus the questions
- Round 1 (prompts v14-v16)
- U0 baselines
- Implementation: U5d — Focus the questions
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- Call
- C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline
- RecordingClient
- Clip
- feedback_score_v3.md
- feedback_write_v2.md
- Learnings: U5n — Make the notes help
- Settings
- Implementation Plan: AF2 — Rubric v2 and follow-up gaps per type
- Implementation Plan: Résumé-aware interview (Slice 8d)
- Learn: LangChain as the call layer, one task at a time (U3a)
- Implementation Plan: Interview Room (backend)
- Learn: Résumé-aware interview (Slice 8d)
- Feature: AF2 — Rubric v2 and follow-up gaps per type
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- AgentAudio
- Web
- test_llm_fixture.py
- AF2 (rubric v2 and follow-up gaps per type) vs. the baselines
- Mic
- Implementation Plan: U4 Prompt Registry
- Learn: Splitting the interviews dependency wiring
- Learn: Résumé upload and the candidate profile (Slice 8c)
- Langfuse Prompt Migration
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
- GoogleSettings
- model_validator
- TurnSaved
- clock
- experiments
- ._generate
- .__call__
- lf
- interviews_live_turn_service.py

## God Nodes (most connected - your core abstractions)
1. `FakeChatModel` - 228 edges
2. `Tracer` - 199 edges
3. `QuestionType` - 167 edges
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

## Communities (514 total, 65 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.08
Nodes (43): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, _gemini(), chunks(), _Flaky, _gemini() (+35 more)

### Community 1 - "test_retry.py"
Cohesion: 0.13
Nodes (43): anyio_lowlevel, parse_retry_after(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, 5. What can go wrong, anyio_backend(), Clock, fields(), make_policy() (+35 more)

### Community 2 - "test_generation_arms.py"
Cohesion: 0.06
Nodes (72): KnowledgeRepository, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, _message(), ProviderChatModel, AIMessage (+64 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.10
Nodes (67): log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http() (+59 more)

### Community 4 - "test_ranking_verdict.py"
Cohesion: 0.10
Nodes (48): _check_verdict(), _group_verdict(), group_verdicts(), GroupVariety, GroupVerdict, _post_judgements(), _print_group_verdicts(), ranking_verdict() (+40 more)

### Community 5 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 6 - "FakeClient"
Cohesion: 0.09
Nodes (23): The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_that_never_reached_the_model_still_records_its_failure(), test_a_call_with_a_prompt_link_links_its_generation_to_the_prompt(), test_a_call_without_a_link_has_no_prompt_field(), test_a_disabled_tracer_records_nothing(), test_a_failed_call_records_an_error_with_the_error_class() (+15 more)

### Community 7 - "profile_evals.py"
Cohesion: 0.06
Nodes (64): _evaluation(), final_line(), git_commit(), notes_fingerprint(), pacer(), Any, CompletedProcess, Score (+56 more)

### Community 8 - "test_knowledge_postgres.py"
Cohesion: 0.11
Nodes (25): alembic_config, KnowledgeChunk, cuewise-be, Development database (Postgres 18 + pgvector), Reference notes (knowledge-base RAG), sqlalchemy_dialects, sqlalchemy_exc, chunk() (+17 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.09
Nodes (47): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+39 more)

### Community 10 - "interviews_feedback_controller.py"
Cohesion: 0.09
Nodes (28): feedback_out(), FeedbackController, _parts_out(), UUID, End-of-interview feedback: request -> FeedbackService, stored row ->…, The feedback and True when generated now (201), False when it was already…, What the client sees. Scores and text only once generated, so a half-written or…, get_feedback_controller() (+20 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (37): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+29 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "tests/conftest.py"
Cohesion: 0.04
Nodes (82): get_chat_model(), get_prompt_store(), get_tracer(), ChatModel, Request dependencies for the AI services every feature shares, built once at…, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); a disabled tracer when the lifespan…, Built once at startup (app lifespan); when the lifespan didn't run, a repo-only… (+74 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.08
Nodes (46): attempt(), _parse(), Response, The first channel's best transcript (blank for silence) and the reported audio…, Review, anyio_backend(), audio(), Clock (+38 more)

### Community 16 - "test_realtime_livekit.py"
Cohesion: 0.13
Nodes (17): decode(), _dispatcher(), _FakeDispatchApi, issuer(), Exception, fixture, The token the issuer signs, decoded with the test secret the way LiveKit would…, Stands in for `LiveKitAPI`: an async context manager whose… (+9 more)

### Community 17 - "interviews_constants.py"
Cohesion: 0.06
Nodes (66): InterviewerUnavailableError, LiveVoiceUnavailableError, NotFoundError, ProfileRequiredError, Live voice is off (LiveKit not configured) or its token could not be built. The…, An interview asked to use the candidate's profile, and there is none to use…, Every LLM provider failed (or the reply was unusable) before a question could…, SessionNotInProgressError (+58 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.15
Nodes (37): Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, SSRF-safe fetch (Slice 8b). A fake resolver and a recording MockTransport stand…, Answers from a host -> addresses table; `then` gives a different answer on… (+29 more)

### Community 19 - "Implementation: Langfuse Tracing"
Cohesion: 0.15
Nodes (12): Baseline Failures, Commit message suggestion, Completed Steps, Deviations from Plan, Implementation: Langfuse Tracing, Known Issues, Links, Skills Consulted During Implementation (+4 more)

### Community 20 - "Implementation Steps"
Cohesion: 0.07
Nodes (41): get_synthesizer(), get_transcriber(), Request, Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when no Deepgram key is configured…, _DeepgramAdapter, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer() (+33 more)

### Community 26 - "SafeFetcher"
Cohesion: 0.09
Nodes (23): _decode(), FetchedPage, FetchError, BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach…, Scheme, credentials, port and every resolved address. Returns the address to… (+15 more)

### Community 27 - "tracing_tracer.py"
Cohesion: 0.05
Nodes (48): AiSettings, build_prompt_store(), Which text each route sends: Langfuse's, when it matches a registry version of…, build_tracer(), Langfuse tracing: nothing outside `ai/` imports the SDK. `Tracer` is the one…, On only when both keys are set. `environment` labels every trace: the caller…, known_env_names(), lifespan() (+40 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.13
Nodes (49): Who wrote the feedback text: the write call, or the code's template when that…, TextSource, Known Issues, assert_no_pasted_text(), custom_interview(), interview(), post(), parametrize (+41 more)

### Community 29 - "test_live_turn_service.py"
Cohesion: 0.13
Nodes (36): Acknowledge, Spoken at once when an answer is submitted; never saved., candidate_rows(), finish_interview(), opened(), position(), fixture, parametrize (+28 more)

### Community 30 - "User"
Cohesion: 0.04
Nodes (95): alias, AnswerControllerDep, Permission, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), User, UUID, A user by id, for callers that already hold a verified id (the live agent: the… (+87 more)

### Community 31 - "test_af2_evals.py"
Cohesion: 0.06
Nodes (58): _add_usage(), _allowed(), _case_inputs(), cases_for_task(), check_decision(), check_reply(), check_streamed_reply(), decide_versions() (+50 more)

### Community 32 - "InterviewQuestion"
Cohesion: 0.05
Nodes (73): ConflictError, QuestionNotCurrentError, InterviewQuestion, A question as it was shown: written by the LLM, or (older sessions) stored up…, Abandon the user's active session and save the new one with its questions and…, _clean_questions(), CustomInterviewCreateIn, An interview made of the candidate's own questions. One category for the whole… (+65 more)

### Community 33 - "test_tracing.py"
Cohesion: 0.04
Nodes (41): Blockers & Resolutions, Implementation Plan: C3 — Feedback on custom interviews, Overview, Plan Review, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+33 more)

### Community 34 - "test_chat.py"
Cohesion: 0.08
Nodes (57): 5. What can go wrong, 5. What can go wrong, call(), chain(), anyio, BaseModel, parametrize, The provider chain (U3c step 1): `complete_chat`, `complete_structured` and… (+49 more)

### Community 35 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.09
Nodes (22): Baseline Failures, Baseline Failures, Testing Strategy, Known Issues, Baseline Failures, Changes Made, Completed Steps, Current Step (+14 more)

### Community 36 - "QuestionType"
Cohesion: 0.11
Nodes (43): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, parse_format_parts_reply(), The check on the format-parts call's reply (AF0): which parts of the question…, QuestionType (+35 more)

### Community 37 - "interviews_rag_evals.py"
Cohesion: 0.03
Nodes (123): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+115 more)

### Community 38 - "test_note_rubric_warnings.py"
Cohesion: 0.25
Nodes (13): header(), parametrize, Rubric checks at ingest (U5d step 1; AC1, EC1-EC3): a section judges an answer…, test_a_section_with_one_strong_and_one_weak_answer_has_no_warning(), test_each_problem_is_its_own_warning_and_the_section_is_still_ingested(), test_lowercase_words_in_a_sentence_are_not_answers(), test_neither_strong_nor_weak_is_one_warning_naming_both(), test_no_strong_answer_is_one_warning() (+5 more)

### Community 39 - "interviews_feedback.py"
Cohesion: 0.06
Nodes (93): assess_evidence(), build_threads(), _check_lengths(), compute_overall(), Evidence, FeedbackThread, _has_markup(), parse_score_reply() (+85 more)

### Community 40 - "auth_dependencies.py"
Cohesion: 0.06
Nodes (54): hash_password(), verify_password(), permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role, AuthController, Request -> service call, domain result -> response schema. (+46 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_live_caller.py"
Cohesion: 0.15
Nodes (13): struct, nearest_rank(), Result, anyio_backend(), fixture, The parts of the scripted caller (live_caller.py) that need no room: the WAV…, Every reading is later than the one before, so "before" and "after" never tie., test_every_pause_is_in_range_and_a_pause_answer_has_no_wait_phrase() (+5 more)

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "test_speech.py"
Cohesion: 0.09
Nodes (26): 5. What can go wrong, test_a_transcription_fills_every_result_field(), answered(), assert_hidden(), code(), fixture, parametrize, GET /interviews/{id}/questions/{qid}/speech and /messages/{mid}/speech: the… (+18 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.15
Nodes (19): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, subprocess, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development() (+11 more)

### Community 48 - "interviews_context.py"
Cohesion: 0.04
Nodes (106): ChatMessage, One turn of the conversation sent to the model. The model keeps no memory:…, BuiltContext, ContextReport, _log(), NamedTuple, Context management: the one place that decides what each LLM call sends. The…, `messages` is the rendered payload (token estimate, trace, fingerprint tests);… (+98 more)

### Community 49 - "decision"
Cohesion: 0.13
Nodes (35): 5. What can go wrong, Deviations from Plan, decision(), hints_of(), labelled_cases(), last_line(), mentions(), The hints on one case's result in Langfuse. (+27 more)

### Community 50 - "pytest"
Cohesion: 0.09
Nodes (46): parse_decision_reply(), The decide call suggests; the code still applies the follow-up cap and the time…, _RawDecision, FollowUpAction, FollowUpGap, The one clear gap a follow-up targets. Closed, so the write call gets app data,…, What the decide call may answer (a closed list: anything else is an invalid…, Expect (+38 more)

### Community 51 - "split_wait_phrase"
Cohesion: 0.05
Nodes (51): Run each sample-rate conversion a call uses once, before any call starts. On…, warm_up_resamplers(), is_repeat_request(), _plain_words(), Lowercase, punctuation (apostrophes too) removed, single spaces: "Didn’t catch…, A short text holding a listed repeat phrase as whole words asks to hear the…, A transcript that ends with a wait phrase ("let me think") gives the words…, split_wait_phrase() (+43 more)

### Community 52 - "get_logger"
Cohesion: 0.08
Nodes (28): get_logger(), Logger, 5. What can go wrong, fastapi_responses, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on…, test_a_key_that_only_contains_a_sensitive_word_is_kept(), test_a_logged_exception_is_one_line_with_the_traceback() (+20 more)

### Community 53 - "test_context_strategies.py"
Cohesion: 0.06
Nodes (61): Baseline Failures, Changes Made, Check results, Current Step, Debug Log, Findings, Implementation: T1 — Time-based interviews, Known Issues (+53 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.18
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.15
Nodes (36): 5. What can go wrong, fail(), error(), import_url(), _post(), long_posting(), page(), paste() (+28 more)

### Community 56 - "Interview Answer Formats Roadmap (Cuewise)"
Cohesion: 0.22
Nodes (8): AFP1: Drill in the live call, AFP2: Progress per format, After the MVP, Build order, Interview Answer Formats Roadmap (Cuewise), Phases, Progress, The rules for this path

### Community 57 - "interviews_report.py"
Cohesion: 0.09
Nodes (55): group_requests(), The events of each request, oldest request first (the id is on every line of…, analyze_interview(), analyze_rollup(), _answer_growth(), _avg(), Bundle, _call_table() (+47 more)

### Community 58 - "validate_summary"
Cohesion: 0.24
Nodes (10): A running note is optional model output about the latest answer; it is sent…, The job-description summary replaces the original on every later call, so it…, validate_note(), validate_summary(), Check results, Review, Testing Strategy, Deviations from Plan (+2 more)

### Community 59 - "test_feedback_turn.py"
Cohesion: 0.15
Nodes (32): 5. What can go wrong, assert_redacted(), Clock, generations(), generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, A chat model with the tracer riding on it as the factory attaches it, over a… (+24 more)

### Community 60 - "retrieval_run_scores"
Cohesion: 0.20
Nodes (20): One retrieval case's outcome: the ranking by meaning and its metrics, the…, The run's averages, as the console prints them: an errored case counts as a…, retrieval_run_scores(), RetrievalRow, case(), parametrize, Profile cases in the retrieval eval (resume-aware-interview Step 9c; seam S5).…, row() (+12 more)

### Community 61 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_registry.py"
Cohesion: 0.04
Nodes (84): load_registry(), placeholders(), PromptEntry, PromptRegistry, Path, StrEnum, The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, Every problem, each naming the version or route: files, hashes, variables,… (+76 more)

### Community 64 - "test_format_parts_evals.py"
Cohesion: 0.05
Nodes (104): wait(), Branch, CaseKind, CaseRun, CaseScore, _dataset_item(), format_parts_run_scores(), format_parts_scores_for() (+96 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.10
Nodes (50): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, competencies() (+42 more)

### Community 66 - "profile_reply.py"
Cohesion: 0.11
Nodes (27): clean_profile(), fit(), ModelProfile, ModelProject, ModelRole, BaseModel, The contract for the profile-extraction reply, and the check that enforces it.…, A schema-valid reply made safe to store: trimmed and cut to the caps, blanks… (+19 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.19
Nodes (36): case_set_problems(), _is_short_items(), What is wrong with the labelled set, one message each (empty = fine). With…, case(), cells(), full_set(), hard_negatives(), multi_note() (+28 more)

### Community 69 - "test_live_summary.py"
Cohesion: 0.10
Nodes (47): _counts(), _left_out_reason(), lines_since(), LiveSummary, LiveUsage, main(), _models(), _ms() (+39 more)

### Community 70 - "decode_token"
Cohesion: 0.08
Nodes (41): InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, create_token(), decode_token(), Any (+33 more)

### Community 71 - "test_job_url_utils.py"
Cohesion: 0.05
Nodes (86): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, JobTextFormat, Which clipboard copy the client sent: the HTML one when the browser has it (its… (+78 more)

### Community 72 - "Implementation Steps"
Cohesion: 0.08
Nodes (44): Run `task` once per item as one Langfuse experiment run (a dataset run the UI…, _action_and_gap(), CaseResult, dataset_items(), dataset_name(), decide_run_scores(), experiment_scores_for(), hints_for() (+36 more)

### Community 73 - "test_guards.py"
Cohesion: 0.10
Nodes (27): health_check(), CurrentUserDep, raise_conflict(), raise_crash(), raise_db_down(), raise_expired(), raise_integrity(), admin_role() (+19 more)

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
Cohesion: 0.11
Nodes (38): check_feedback(), feedback_trace_output(), load_feedback_cases(), Path, The case's labels against what came out. Check names stay stable: Langfuse…, What came out next to what was wanted: the verdict, the overall against its…, case(), parametrize (+30 more)

### Community 79 - "_Stt"
Cohesion: 0.20
Nodes (5): The speech-to-text seam of a test: a scripted transcriber and a fresh per-test…, LiveKit refuses to send the agent., No LiveKit configured for dispatching., No transcriber configured (DEEPGRAM_API_KEY blank)., _Stt

### Community 80 - "Implementation Plan: AF3 — Format breakdown in feedback"
Cohesion: 0.15
Nodes (12): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AF3 — Format breakdown in feedback, Overview, Plan Review, Project Rules Applied, Ready to Implement (+4 more)

### Community 81 - "FakeProvider"
Cohesion: 0.09
Nodes (65): load_cases(), Path, FakeProvider, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat(), console_number(), long_case() (+57 more)

### Community 82 - "test_decide_typed.py"
Cohesion: 0.16
Nodes (26): PlannedQuestion, NamedTuple, AF2: the decide call applies the thread's type: a gap the type may not name is…, reply(), run(), test_a_gap_the_type_may_not_name_is_retried_and_the_next_valid_one_is_used(), test_an_untyped_thread_cannot_get_a_new_gap(), test_an_untyped_thread_keeps_the_old_gaps() (+18 more)

### Community 83 - "failed"
Cohesion: 0.08
Nodes (27): pause_for(), Seconds to wait between cases: what `--pause-seconds` asked for, else the…, Slice 6: Feedback and scoring, Skills Consulted, Acceptance Criteria, Blockers, Constraints, Edge Cases (+19 more)

### Community 84 - "topic_order_verdicts"
Cohesion: 0.21
Nodes (16): U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), parametrize, ranked(), U5d: which input cases keep the topic-order prompt, from the blind ranking of…, group -> (setups O is first in, setups S is first in); returns (firsts, groups)., test_a_resume_case_that_is_behind_blocks_the_shared_prompt_even_if_the_pool_is_won(), test_a_tie_or_a_loss_keeps_the_shipped_prompt() (+8 more)

### Community 85 - "test_follow_ups.py"
Cohesion: 0.15
Nodes (24): question_count_for_minutes(), Main questions that fit `minutes` at `rate` minutes each (a main question and…, Deviations from Plan, answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows() (+16 more)

### Community 86 - "Project"
Cohesion: 0.22
Nodes (20): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, Testing Strategy, _profile() (+12 more)

### Community 87 - ".build"
Cohesion: 0.13
Nodes (43): estimate_tokens(), Step 4 of the feedback plan: what the score and write calls send, through the…, score_inputs(), scored(), test_a_question_that_is_only_a_tag_still_sits_inside_the_fence(), test_an_answer_over_the_cap_is_shortened_and_counted_but_quotes_still_verify(), test_an_interview_over_the_limit_raises_instead_of_dropping_an_answer(), test_closing_tags_inside_untrusted_text_are_neutralised() (+35 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.05
Nodes (89): The turn is saved: the saved reaction and the next question, or on completion…, SpeakAfterSave, 5. What can go wrong, 5. What can go wrong, 7. What surprised me, Let every ready task run (a few loop turns), so a test sees the effect of the…, settle(), parametrize (+81 more)

### Community 89 - "interviews_live_dependencies.py"
Cohesion: 0.15
Nodes (22): get_agent_dispatcher(), get_room_token_issuer(), Built once at startup (app lifespan); None when LiveKit is not configured or…, Built once at startup (app lifespan); None when LiveKit is not configured or…, AgentDispatcher, Protocol, The live-voice contract features code against: a ticket to join one room, and…, Ask the vendor to send the interviewer agent into `room`, and wait for the… (+14 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.13
Nodes (33): dataclasses, 5. What can go wrong, BlockingClient, client(), LangfusePrompt, fixture, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a… (+25 more)

### Community 91 - "build_chat_model"
Cohesion: 0.19
Nodes (19): ProviderConfig, BaseModel, One listed provider, resolved from its vendor settings., build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in…, Implementation Steps, langchain_google_genai, primary() (+11 more)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 93 - "test_settings_base.py"
Cohesion: 0.06
Nodes (59): EmbeddingsSettings, LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., Reference-note retrieval, through Gemini's native endpoint. The key is…, check_env_file(), env_names() (+51 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "Implementation Plan: U8b2a — The agent runs a saved interview"
Cohesion: 0.06
Nodes (32): ChatContext, 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (+24 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.13
Nodes (30): KnowledgeChunkScope, One (role, level) a chunk applies to. Rows instead of array columns, so the…, _eligible(), EligibleChunk, NamedTuple, Database access for the reference-note corpus. No business rules: which rows to…, Store one chunk with its scopes, retiring the row it replaces, in one commit (a…, Active chunks scoped to this role (or every role) and this level. Role and… (+22 more)

### Community 98 - "interviews_answer_controller.py"
Cohesion: 0.09
Nodes (38): current_request_id(), The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent, answer_out(), AnswerController, _error_event(), _event(), _frame() (+30 more)

### Community 99 - "InputCase"
Cohesion: 0.09
Nodes (30): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, `top_k_by_input` is how many notes each input case gets (0 = none; default the…, _grouped(), _grouped_for(), GroupedSetup, load_generation_profiles(), load_grouped_setups() (+22 more)

### Community 100 - "check_prompts"
Cohesion: 0.06
Nodes (50): check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 1. Why it exists, 2. What it is, 3. When to use it (+42 more)

### Community 101 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 102 - "test_profile_read_resume.py"
Cohesion: 0.13
Nodes (39): make_docx(), make_pdf(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, A PDF with one page per list. `encrypt` adds a standard security handler whose…, rezip(), _clean(), NamedTuple, _read_docx() (+31 more)

### Community 103 - "test_feedback_mark.py"
Cohesion: 0.14
Nodes (27): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Format breakdown in feedback (AF3) (+19 more)

### Community 104 - "Implementation: AF3 — Format breakdown in feedback"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: AF3 — Format breakdown in feedback, Links (+8 more)

### Community 105 - "test_create_interview.py"
Cohesion: 0.08
Nodes (37): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+29 more)

### Community 106 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.11
Nodes (27): Call, _int(), _json_event(), LogEvent, parse_log(), NamedTuple, Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).… (+19 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "audio_container"
Cohesion: 0.25
Nodes (14): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, enum (+6 more)

### Community 111 - "InterviewSession"
Cohesion: 0.04
Nodes (50): InterviewMessage, InterviewSession, A candidate answer or the interviewer's reaction to one question. The questions…, _history_filter(), InterviewsRepository, Any, datetime, UUID (+42 more)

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
Cohesion: 0.27
Nodes (16): merge_note_rankings(), A note an interview was given: what the question writer sees (competency and…, The quota merge: job-description notes first, then at most `profile_slots`…, ReferenceNote, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores. (+8 more)

### Community 116 - "ReadableRenderer"
Cohesion: 0.11
Nodes (19): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+11 more)

### Community 117 - "The fundamentals"
Cohesion: 0.05
Nodes (36): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+28 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "Slices in detail"
Cohesion: 0.13
Nodes (14): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, Slices in detail, U0: Baselines (+6 more)

### Community 120 - "test_rag_evals.py"
Cohesion: 0.10
Nodes (39): build_sheet(), distractor_outranks(), filter_baseline(), _print_retrieval_row(), Collection, Exception, _ranking(), _rating() (+31 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.15
Nodes (26): embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small…, 15 cases with the kinds the label rules require: most expect API design first;… (+18 more)

### Community 124 - "test_turn_unavailable.py"
Cohesion: 0.23
Nodes (12): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+4 more)

### Community 125 - "interviews_report_render.py"
Cohesion: 0.14
Nodes (28): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+20 more)

### Community 126 - "interviews_formats.py"
Cohesion: 0.07
Nodes (59): AF3: one part of the question type's format as marked. The wording is built…, The same result with each listed question's breakdown set (by main number);…, StoredPart, The status lines that carry a planned question's type and variant hint to the…, PartMark, NamedTuple, AF3: the words the feedback shows for a format breakdown. Fixed text: the model…, FormatPart (+51 more)

### Community 127 - "interviews_feedback_evals.py"
Cohesion: 0.09
Nodes (36): Check, Band, _band_check(), criterion_spread(), feedback_hints_for(), feedback_run_scores(), feedback_scores_for(), FeedbackCaseResult (+28 more)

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
Cohesion: 0.12
Nodes (30): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship(), _hex_lightness() (+22 more)

### Community 134 - "test_decide.py"
Cohesion: 0.29
Nodes (17): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build() (+9 more)

### Community 135 - "Blind ranking"
Cohesion: 0.05
Nodes (37): Blind ranking, Setup complete-behavioral-junior, Setup long-job-description-frontend-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid (+29 more)

### Community 136 - "interviews_controller.py"
Cohesion: 0.03
Nodes (85): page_params(), PageParams, NamedTuple, Query, InterviewMode, Who wrote the interview's questions: the interviewer (generated) or the…, interview_out(), InterviewsController (+77 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "Implementation: C1 — Custom interviews in the backend"
Cohesion: 0.12
Nodes (16): Completed Steps, Current Step, Debug Log, Final gate results, Implementation: C1 — Custom interviews in the backend, Known Issues, Links, Open Questions (+8 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "interviews_knowledge_utils.py"
Cohesion: 0.07
Nodes (57): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, cosine_similarity(), _hash(), _listed() (+49 more)

### Community 142 - "test_reply_contract.py"
Cohesion: 0.26
Nodes (19): parse(), parametrize, reply(), test_a_bad_note_is_dropped_but_the_question_is_kept(), test_a_field_other_than_question_category_and_note_is_still_rejected(), test_a_follow_up_still_asks_one_question_only(), test_a_follow_up_that_repeats_an_earlier_follow_up_is_rejected(), test_a_question_already_asked_is_rejected_ignoring_case_and_spacing() (+11 more)

### Community 143 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 144 - "interviews/conftest.py"
Cohesion: 0.09
Nodes (24): Per-user cap on live-token requests. One limiter instance per process (see…, Per-user caps on paid speech calls. One limiter instance per process: every…, RateLimiter, In-memory fixed-window rate limiting for sensitive endpoints. Per process only:…, Count one request for `key`: None when allowed, else whole seconds until its…, get_speech_limiter(), get_transcription_limiter(), Tests swap in a fresh limiter so counts never leak between them. (+16 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "uuid"
Cohesion: 0.03
Nodes (29): Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin (+21 more)

### Community 148 - "Learn: Job URL import and SSRF (Slice 8b)"
Cohesion: 0.17
Nodes (11): is_public_address(), True only for a globally routable unicast address., 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+3 more)

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "setup_logging"
Cohesion: 0.05
Nodes (33): _formatter(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler, Affected Files & Patterns (+25 more)

### Community 151 - "interviews_retrieve.py"
Cohesion: 0.08
Nodes (23): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+15 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: U8a — LiveKit spike"
Cohesion: 0.10
Nodes (20): 6. Live runs and learnings (done), Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Deviations from Plan (+12 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.12
Nodes (29): embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job…, retrieval_lines() (+21 more)

### Community 156 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.11
Nodes (18): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues (+10 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.13
Nodes (14): 9. Review gate (user), Baseline Failures, Changes Made, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links, Open Questions (+6 more)

### Community 159 - "profile_service.py"
Cohesion: 0.05
Nodes (57): ProfileExtractionFailedError, ProfileNotFoundError, Encrypted, corrupt, scanned, too little text, or no usable profile in it., The model gave no valid profile after the retry, timed out, or the provider…, ResumeUnreadableError, build_messages(), extract_profile(), Extraction (+49 more)

### Community 160 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.07
Nodes (29): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+21 more)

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
Cohesion: 0.13
Nodes (23): Path, Build every group from the environment and `env_file` (`None`: the environment…, 5. What can go wrong, _settings(), _import_ai_config(), CompletedProcess, Path, Import the module in a clean process from a directory with no .env (a… (+15 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links (+7 more)

### Community 167 - "exception_handlers.py"
Cohesion: 0.19
Nodes (22): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+14 more)

### Community 168 - "interviews_feedback_service.py"
Cohesion: 0.11
Nodes (28): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, The rubric these threads are scored with, stored on the feedback row., rubric_version(), _Claim (+20 more)

### Community 169 - "test_custom_interview.py"
Cohesion: 0.09
Nodes (31): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+23 more)

### Community 170 - "interviews_evals.py"
Cohesion: 0.06
Nodes (67): anyio_from_thread, Local time, as the Langfuse list shows the run's start: the name and the…, run_stamp(), DecisionSummary, EvalTurn, main(), _non_negative_seconds(), _parser() (+59 more)

### Community 171 - "TracerHandle"
Cohesion: 0.11
Nodes (27): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, BaseCallbackHandler, extract(), no_retry_waits(), fixture, parametrize, `extract_profile` on the LangChain layer: structured output inside the existing… (+19 more)

### Community 172 - "test_feedback_format_breakdown.py"
Cohesion: 0.26
Nodes (22): interview(), old_result(), owner(), parts_reply(), fixture, AF3 step 6 end to end: after the score is stored, each typed thread with an…, A completed mixed interview of COUNT questions whose types follow the app's own…, run() (+14 more)

### Community 173 - "LLMError"
Cohesion: 0.02
Nodes (105): LLMError, Exception, Base for every provider failure. `retryable` marks faults that may pass on…, _Call, _OutOfTime, BaseException, Logger, T (+97 more)

### Community 174 - "realtime_livekit.py"
Cohesion: 0.11
Nodes (22): What a client needs to join: the server URL, a token for one room, the room,…, A token that lets `identity` join `room` only. Raises `RoomTokenError` when it…, RoomAccess, build_agent_dispatcher(), build_room_token_issuer(), Room tokens for live voice; None unless the LiveKit URL, key and secret are all…, Sends the interviewer agent into a room on every join; None unless the LiveKit…, LiveKitAgentDispatcher (+14 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "scrub_contacts"
Cohesion: 0.15
Nodes (19): _appears(), keep(), _normalized(), _phone_or_keep(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, The text with email addresses and phone numbers replaced by placeholders;…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, scrub_contacts() (+11 more)

### Community 177 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 178 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 179 - "Feature: AF3 — Format breakdown in feedback"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Edge Cases, Feature: AF3 — Format breakdown in feedback, Functional, Goal (+7 more)

### Community 180 - "Tracer"
Cohesion: 0.04
Nodes (63): AbstractContextManager, Any, TraceLabels, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,… (+55 more)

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
Cohesion: 0.11
Nodes (17): on_user_state(), 7. Live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U8c1 — Turn-taking and timing (+9 more)

### Community 185 - "test_profile_evals.py"
Cohesion: 0.11
Nodes (21): build_file(), EvalCase, load_cases(), run_one(), _print_case(), BaseModel, ChatModel, Path (+13 more)

### Community 186 - "FakeChatModel"
Cohesion: 0.14
Nodes (32): 5. What can go wrong, 6. Try it yourself, _fake_stream(), anyio_backend(), _ClosingStreamClient, fixture, `stream_chat`, the async stream helper of the LangChain call layer (U3b1 step…, The Gemini SDK's async client, streaming slowly and recording when its stream… (+24 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.29
Nodes (10): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds(), test_a_write_retry_is_skipped_below_the_retry_minimum() (+2 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "EmbeddingKind"
Cohesion: 0.14
Nodes (28): EmbeddingKind, StrEnum, langchain_core_embeddings, Clock, make_embedder(), _make(), handler(), ok() (+20 more)

### Community 190 - "Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.17
Nodes (11): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 191 - "test_write.py"
Cohesion: 0.31
Nodes (16): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried() (+8 more)

### Community 193 - "Implementation Plan: Live call in the interview room's UI"
Cohesion: 0.13
Nodes (14): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Live call in the interview room's UI, Implementation Steps, Overview, Plan Review (+6 more)

### Community 203 - "Feature: U8c2 — Barge-in"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c2 — Barge-in, Goal, Non-Functional, Out of Scope (+4 more)

### Community 207 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links (+7 more)

### Community 210 - "Implementation: U8b2a — The agent runs a saved interview"
Cohesion: 0.13
Nodes (14): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U8b2a — The agent runs a saved interview, Known Issues, Links, Open Questions (+6 more)

### Community 212 - "Implementation: U8b1 — Live token route"
Cohesion: 0.08
Nodes (23): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me (+15 more)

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

### Community 234 - "StreamedTurn"
Cohesion: 0.17
Nodes (10): parse_sse(), NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, Split a text/event-stream body into (event, data) pairs; returns them and the…, POST an answer to the streaming endpoint and read the whole stream (or the JSON…, stream_answer(), _stream() (+2 more)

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
Cohesion: 0.13
Nodes (14): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open (+6 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "run_call"
Cohesion: 0.06
Nodes (45): AgentServer, A final transcript of the candidate's speech (`speech_ended_at`: when it ended,…, Interrupt what is playing now and anything queued behind it (LiveKit's…, build_server(), entrypoint(), JobContext, One job: one room, one interview., run_call() (+37 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Implementation: AF2 — Rubric v2 and follow-up gaps per type"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Check results, Current Step, Debug Log, Done: 11. Real-model runs and comparison, Implementation: AF2 — Rubric v2 and follow-up gaps per type, Known Issues (+8 more)

### Community 249 - "Feature: Live call in the interview room's UI"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Defaults chosen (review these), Edge Cases, Feature: Live call in the interview room's UI, Functional, Goal (+7 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "interviews_feedback_turn.py"
Cohesion: 0.05
Nodes (53): ScoreResult, _answers(), _Attempts, CallUsage, FeedbackGenerator, log_feedback_summary(), BaseModel, NamedTuple (+45 more)

### Community 252 - "Feature: U8f — Live call screen"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8f — Live call screen, Functional, Goal, Non-Functional (+6 more)

### Community 253 - "errors.py"
Cohesion: 0.12
Nodes (30): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+22 more)

### Community 255 - "test_layers.py"
Cohesion: 0.07
Nodes (59): _google_chat_model(), BaseChatModel, ast, 4. How it works, 5. What can go wrong, 6. Try it yourself, Testing Strategy, Changes Made (+51 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "LiveAgentSettings"
Cohesion: 0.04
Nodes (59): Stop the line playing now and any queued behind it. True when a line was…, How the session handles turns. LiveKit's end-of-turn model decides when an…, turn_handling_for(), FeedbackSettings, LiveAgentSettings, model_validator, Self, End-of-interview feedback: a score call, then a write call, under one budget… (+51 more)

### Community 258 - "Implementation: AF1 — Question types and the planned mix"
Cohesion: 0.11
Nodes (17): 1. The plan helper, Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: AF1 — Question types and the planned mix, Known Issues (+9 more)

### Community 259 - "test_stream_turn.py"
Cohesion: 0.08
Nodes (54): Delta, The next chunk of the question being written (shown as it arrives)., The question text streamed so far is taken back: that draft failed, another one…, Reset, What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, 4. How it works, Implementation Steps (+46 more)

### Community 260 - "Implementation: U4 Prompt Registry"
Cohesion: 0.13
Nodes (14): 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U4 Prompt Registry, Known Issues, Links (+6 more)

### Community 261 - "Implementation Plan: AF1 — Question types and the planned mix"
Cohesion: 0.08
Nodes (23): _json(), Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AF1 — Question types and the planned mix, Overview, Plan Review (+15 more)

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
Cohesion: 0.10
Nodes (19): Each active note's roles and levels, by note key: who can be given it (the eval…, Baseline Failures, Changes Made, Check results, Current Step, Debug Log, Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?), Known Issues (+11 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "Feature: U3b1 Interview calls on LangChain"
Cohesion: 0.20
Nodes (9): Blockers, Constraints, Edge Cases, Feature: U3b1 Interview calls on LangChain, Goal, Non-Functional, Out of Scope, Requirements (+1 more)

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

### Community 293 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.15
Nodes (12): 13. Phase 2 real runs (yours), Baseline Failures, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+4 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "Implementation Plan: U3b1 Interview calls on LangChain"
Cohesion: 0.20
Nodes (9): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: U3b1 Interview calls on LangChain, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 296 - "Implementation: U3a LangChain foundation + first chains"
Cohesion: 0.12
Nodes (15): 9 -> 10. Stop: user-run comparison evals, Baseline Failures, Check results, Completed Steps, Current Step, Debug Log, Implementation: U3a LangChain foundation + first chains, Known Issues (+7 more)

### Community 297 - "FakeSdk"
Cohesion: 0.12
Nodes (12): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, Skills Consulted, Testing Strategy (+4 more)

### Community 298 - "parse_profile_reply"
Cohesion: 0.29
Nodes (16): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, parametrize, parse_profile_reply: the model's JSON -> a capped, cleaned CandidateProfile, or…, reply(), test_a_fenced_reply_is_read(), test_a_reply_outside_the_schema_is_invalid(), test_a_reply_that_is_not_one_json_object_is_invalid() (+8 more)

### Community 299 - "test_chat_contract.py"
Cohesion: 0.11
Nodes (29): Build, StreamOutcome, _collect(), _fake(), _gemini_stream(), Profile, AIMessageChunk, Any (+21 more)

### Community 300 - "interviewer_v6.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 301 - "interviewer_v6_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 302 - "interviewer_v7.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 303 - "PromptStore"
Cohesion: 0.09
Nodes (15): PromptStore, PromptSource, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built…, Exactly this registry version's repo file (an eval's `--prompt`, or a test),…, Fetch every served route's label once. A failure or an unmatched text leaves…, repo_prompt_store(), 10.1 The prompt files: `prompts/*.md` (at `app/prompts/`) (+7 more)

### Community 304 - "interviews_model_schemas.py"
Cohesion: 0.07
Nodes (36): _RawScoreReply, ModelDecision, ModelEvidence, ModelFormatParts, ModelPartMark, ModelQuestionScore, ModelScore, BaseModel (+28 more)

### Community 305 - "RetrievalService"
Cohesion: 0.05
Nodes (49): Why an interview has no reference notes at all (logged as…, RetrievalSkip, The notes stored for this interview at start, rank order; none for interviews…, _log_level(), NamedTuple, UUID, `profile_query` is the candidate profile's short items (only for an interview…, The top-k eligible notes for one query vector that clear the threshold, most… (+41 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.10
Nodes (35): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, TranscriptionResult, Affected Files & Patterns, anyio_backend(), _Broken, code_of(), fixture (+27 more)

### Community 309 - "test_question_types.py"
Cohesion: 0.12
Nodes (34): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+26 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "prompt_registry"
Cohesion: 0.14
Nodes (25): prompt_registry(), The app's registry, loaded once per process., parametrize, resume-aware-interview Step 3: the interviewer_v8 prompts render fully and…, _render(), test_the_v12_versions_are_routed_for_profile_interviews(), test_v8_and_v8_json_differ_only_in_the_reply_format(), test_v8_carries_the_profile_rules() (+17 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "InterviewFeedback"
Cohesion: 0.13
Nodes (25): The labelled text the write call is asked for (the parser reads it back…, WriteText, FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, The first claim of an interview's feedback. False when another request inserted…, test_a_finished_custom_interview_gets_feedback_on_its_pasted_questions() (+17 more)

### Community 316 - "summarize_job_description"
Cohesion: 0.10
Nodes (27): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: AF0 — Spike: marking format parts, Overview (+19 more)

### Community 317 - "Learn: Settings in groups, owned by the code that uses them"
Cohesion: 0.12
Nodes (16): Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, SpeechSettings, SttSettings, TtsSettings, 1. Why it exists, 2. What it is (+8 more)

### Community 318 - "test_retry_budget.py"
Cohesion: 0.14
Nodes (16): anyio_backend(), Clock, counting(), handler(), anyio, fixture, parametrize, The worst-case number of HTTP calls one logical call can make, across both… (+8 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "test_generation_eval.py"
Cohesion: 0.08
Nodes (41): Acceptance Criteria, Constraints, Edge Cases, Feature: C1 — Custom interviews in the backend, Goal, Non-Functional, Out of Scope, Problem (+33 more)

### Community 322 - "interviews_posting_summaries.py"
Cohesion: 0.22
Nodes (17): fill_summaries(), main(), ChatModel, Path, Saves the summary of each messy posting in `retrieval_eval_postings.json`…, The postings with a summary added where there was none, and one message per…, save_postings(), Posting (+9 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "Implementation Plan: Langfuse Tracing"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied, Ready to Implement (+4 more)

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
Cohesion: 0.11
Nodes (14): AgentDispatchError, Exception, The vendor failed to build or sign a room token. The message is generic: the…, The vendor failed to send the agent into a room. The message is generic: the…, RoomTokenError, Affected Files & Patterns, FakeAgentDispatcher, An agent dispatcher that calls no vendor: records each room, or raises… (+6 more)

### Community 330 - "Feature: C2 — Custom Interviewer page"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: C2 — Custom Interviewer page, Goal, Non-Functional, Out of Scope, Problem (+4 more)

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

### Community 336 - "test_rubric_v2.py"
Cohesion: 0.11
Nodes (28): The v2 feedback rubric file (AF2): the criteria of each question type, with…, TypedRubric, load_typed_rubric(), Read and validate the per-type feedback rubric (AF2); a bad one fails loudly at…, The anchors of the criteria these question types are scored on, with this level…, feedback_score_v4's values: the same names as v3's, but the criteria and rubric…, render_typed_rubric(), typed_feedback_score_values() (+20 more)

### Community 337 - "test_answer_stream.py"
Cohesion: 0.06
Nodes (38): 5. What can go wrong, 6. Try it yourself, closed_soon(), Whether a vendor stream closed within `ticks` event-loop turns after the caller…, fixture, AnswerController.stream_answer driven directly, for what a test client can't…, A started interview and a controller wired like the app's: returns (controller,…, saved_answers() (+30 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Implementation Plan: C2 — Custom Interviewer page"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: C2 — Custom Interviewer page, Implementation Steps, Overview, Plan Review (+4 more)

### Community 341 - "test_reaction_pick.py"
Cohesion: 0.10
Nodes (27): LevelGroup, Reactions are warmer for people early in their career and briefer for…, pick_reaction(), Random, A predefined, neutral acknowledgement for the answer just given; never the same…, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions (+19 more)

### Community 344 - "app_logs"
Cohesion: 0.03
Nodes (64): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+56 more)

### Community 347 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 348 - "test_knowledge_ingest_cli.py"
Cohesion: 0.11
Nodes (25): main(), _parser(), ArgumentParser, Approaches Considered, Blockers & Resolutions, Implementation Plan: U5d — Focus the questions, Implementation Steps, Moved to PM1 (post-MVP; not part of U5d) (+17 more)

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
Cohesion: 0.05
Nodes (38): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+30 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "GoogleEmbedder"
Cohesion: 0.02
Nodes (104): Embedder, EmbeddingResult, BaseModel, Protocol, build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, GoogleEmbedder, BaseTransport (+96 more)

### Community 368 - "Transcriber"
Cohesion: 0.08
Nodes (22): Protocol, `audio` is a whole recording in a container the vendor detects itself (WebM,…, Transcriber, Protocol, `text` spoken in the configured voice, as one whole clip., SpeechSynthesizer, get_voice_controller(), get_voice_service() (+14 more)

### Community 369 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 370 - "ErrorResponse"
Cohesion: 0.04
Nodes (57): ErrorResponse, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied, Ready to Implement (+49 more)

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

### Community 379 - "bind_log_context"
Cohesion: 0.13
Nodes (26): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, log_retrieval(), log_stream_summary(), Which reference notes an interview got at start: mode, count, scores, how many…, How a streamed turn felt and ended: time to the first event and to the first…, render_text(), Implementation Steps (+18 more)

### Community 380 - "Learn: Turn-taking and timing in a live voice interview (U8c1)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Turn-taking and timing in a live voice interview (U8c1)

### Community 381 - "prompt_template"
Cohesion: 0.11
Nodes (24): The route's last good Langfuse text, else its routed repo version. Never does…, prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, ChatPromptTemplate, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works (+16 more)

### Community 382 - ".with_structured_output"
Cohesion: 0.17
Nodes (10): Approaches Considered, FakeChatReply, FakeStreamReply, AIMessage, Any, BaseMessage, BaseModel, ChatGenerationChunk (+2 more)

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "plan_questions"
Cohesion: 0.16
Nodes (23): plan_questions(), UUID, The planned mix of question types for a generated interview (AF1). Pure and…, One entry per main question. Shuffled blocks that hold every allowed type once…, Review, illegal_gap(), plan_of(), AF2 step 7b: the answer turn hands the decide call the CURRENT thread's planned… (+15 more)

### Community 385 - "Learn: the live call screen (U8f)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 386 - "Feature: C3 — Feedback on custom interviews"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Feature: C3 — Feedback on custom interviews, Functional, Goal, Non-Functional, Out of Scope, Problem (+4 more)

### Community 387 - "profile_resume_files.py"
Cohesion: 0.14
Nodes (24): _content(), _escape(), _fill(), Image, plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, Rect, Text (+16 more)

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 390 - "get_current_user"
Cohesion: 0.07
Nodes (31): ForbiddenError, Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, get_current_user(), Depends, Route guard: the caller's DB role must be one of `roles`. Use for coarse gates…, check(), require_roles() (+23 more)

### Community 391 - "run_scenario"
Cohesion: 0.22
Nodes (8): run_scenario(), _Agent, _Mic, Stands in for the microphone: nothing is played or waited for, only counted., Speaks (is loud) once the mic has said `after` clips., test_an_agent_that_never_answers_has_no_delay(), test_an_agent_that_speaks_during_the_pause_is_early(), test_an_agent_that_waits_for_the_last_words_is_not_early()

### Community 392 - "quote_problem"
Cohesion: 0.12
Nodes (19): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, normalized_quote_text(), quote_problem(), Case and whitespace don't make a quote different; anything else (words,…, Why a quote can't be shown to the candidate (`quote_length` or…, inspect, parametrize (+11 more)

### Community 393 - "score_json"
Cohesion: 0.14
Nodes (22): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 8. Check your understanding, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback), happy() (+14 more)

### Community 394 - "InterviewerInputs"
Cohesion: 0.03
Nodes (153): ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., decide(), ChatModel, UUID, The decide step of an answer turn: the model suggests following up or moving…, At most two attempts within the decide cap; any failure means "next_question"… (+145 more)

### Community 395 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

### Community 396 - "build_live_stt"
Cohesion: 0.21
Nodes (13): build_live_stt(), build_live_tts(), The Deepgram plugins the live agent worker plugs into its LiveKit session:…, Streaming transcription for the call; None without a Deepgram key., The interviewer's voice for the call; None without a Deepgram key., livekit_plugins, STT, anyio (+5 more)

### Community 397 - "Implementation Plan: Follow-up Questions (decide / write split)"
Cohesion: 0.11
Nodes (16): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Follow-up Questions (decide / write split) (+8 more)

### Community 398 - "feedback_score_v4.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 399 - "json"
Cohesion: 0.18
Nodes (21): json, AF3 step 2: the marking call reads every answer of a thread and obeys a time…, reply(), run(), test_every_answer_of_the_thread_is_inside_the_answer_block_of_the_prompt(), test_the_budget_bounds_the_call_below_the_default_cap(), assert_redacted(), assert_traced_in_full() (+13 more)

### Community 400 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.08
Nodes (24): LlmSettings, field_validator, model_validator, Self, 4. How it works, Assertion edits for renamed setting paths (AC10), Baseline Failures, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module) (+16 more)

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

### Community 406 - "typing"
Cohesion: 0.03
Nodes (136): anyio, EmbeddingSizeError, The embedding contract features code against, separate from the chat model. An…, A vector of another length than configured. Vectors of different sizes can't be…, Any, Response, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, LLMBadResponseError (+128 more)

### Community 407 - "auth_header"
Cohesion: 0.09
Nodes (23): auth_header(), _header(), Bearer header for a user; pass role to mint a token whose role claim differs…, answer(), _answer(), live_token(), _live_token(), POST a setup for `user`; any field can be overridden, or dropped by passing… (+15 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Grader"
Cohesion: 0.13
Nodes (18): Grader, main(), A fake provider: scores every criterion `value`, quoting the start of each…, _result(), run_main(), scores_on(), test_a_langfuse_outage_does_not_change_the_run(), test_a_single_run_posts_no_spread() (+10 more)

### Community 410 - "follow_up_decision_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 411 - "note_parsing.py"
Cohesion: 0.14
Nodes (14): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), is_rubric_warning() (+6 more)

### Community 412 - "test_transcript.py"
Cohesion: 0.20
Nodes (15): build_transcript(), The chat as the user saw it: each question, then its answer and reaction when…, Affected Files & Patterns, fixture, shape(), started(), test_a_follow_up_is_shown_with_its_kind_and_its_main_questions_number(), test_a_legacy_answer_without_a_reaction_has_no_item() (+7 more)

### Community 413 - "Role"
Cohesion: 0.24
Nodes (17): BaseModel, The multipart upload: exactly one part, `file`. Extra form fields are refused., ResumeUploadIn, Role, ground_profile(), The profile with every short item the source text does not contain dropped, and…, profile(), parametrize (+9 more)

### Community 414 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.22
Nodes (8): Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy, Trade-offs & Rationale

### Community 415 - "interviews_agent_main.py"
Cohesion: 0.04
Nodes (76): AgentSession, AgentSessionUsage, attach_events(), on_close(), on_error(), on_participant_left(), spawn(), call_usage_fields() (+68 more)

### Community 416 - "Learn: counting barge-in (a candidate cutting a question short)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: counting barge-in (a candidate cutting a question short)

### Community 417 - "LLMResult"
Cohesion: 0.03
Nodes (127): as_chain(), ChatChain, log_switch(), BaseChatModel, Logger, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, Ordered `(provider name, chat model)` pairs; the first is the primary., A bare chat model (tests, a single provider) is a chain of one. (+119 more)

### Community 418 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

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

### Community 423 - ".complete"
Cohesion: 0.40
Nodes (3): Tests Pending, ReasoningEffort, Reply

### Community 424 - "Learn: one room UI for Join now and Join live"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 425 - "Learn: feedback for custom interviews (C3)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: feedback for custom interviews (C3)

### Community 426 - "live_caller.py"
Cohesion: 0.38
Nodes (11): build_clips(), clock(), main(), part_a(), part_b(), part_c(), _pause(), _phrase() (+3 more)

### Community 427 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 428 - "Feature: U8b1 — Live token route"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+7 more)

### Community 429 - "build_context_manager"
Cohesion: 0.08
Nodes (45): ResolvedPrompt, build_context_manager(), FeedbackScoreInputs, FeedbackWriteInputs, NamedTuple, Plain values for the score call: the whole interview, read once the interview…, Plain values for the write call: the stored scores and evidence, never the…, The labels of one write call. A write whose prompt carries the candidate… (+37 more)

### Community 431 - "main"
Cohesion: 0.17
Nodes (17): html_target(), main(), Path, UUID, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order., read_log_lines(), add_session() (+9 more)

### Community 432 - "JobRole"
Cohesion: 0.05
Nodes (83): InterviewType, JobRole, Level, _Interview, The interview as plain values, read before the claim's commit expires the…, FeedbackEvalSetup, ExtraSetupFields, Gap (+75 more)

### Community 433 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 434 - "Implementation: C3 — Feedback on custom interviews"
Cohesion: 0.12
Nodes (16): 9. The baseline comparison (after the maintainer's runs), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: C3 — Feedback on custom interviews (+8 more)

### Community 435 - "Learn: Streaming and latency (Slice 4, SSE)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, Learn: Streaming and latency (Slice 4, SSE)

### Community 436 - "Implementation Steps"
Cohesion: 0.15
Nodes (17): Page, BaseModel, Offset pagination shared by every list endpoint, so clients see one query…, UsersController, get_controller(), get_service(), Depends, UsersRepository (+9 more)

### Community 437 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 438 - "build_usage_report"
Cohesion: 0.35
Nodes (11): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums(), test_no_percentiles_without_llm_turns() (+3 more)

### Community 439 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.12
Nodes (15): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links (+7 more)

### Community 440 - "ContextManager"
Cohesion: 0.04
Nodes (71): ContextManager, Task, An earlier question as the model would have written it. A follow-up was written…, A main-question write that carries the interview's own data: reference notes…, How many notes and whether the profile went into this write (numbers only, for…, WindowLedger, WithInterviewData, Data (+63 more)

### Community 441 - "test_context.py"
Cohesion: 0.22
Nodes (15): manager(), parametrize, template_manager(), test_a_named_strategy_overrides_the_default(), test_a_strategy_that_leaves_inputs_source_and_link_out_gets_the_defaults(), test_a_strategy_without_a_limit_is_never_trimmed(), test_builds_the_task_with_its_default_strategy(), test_estimate_is_characters_divided_by_four() (+7 more)

### Community 442 - "Feature: AF1 — Question types and the planned mix"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Edge Cases, Feature: AF1 — Question types and the planned mix, Functional, Goal (+7 more)

### Community 443 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal, Known limits (+7 more)

### Community 444 - "AF3 (format breakdown in feedback) vs. the AF0 bars and the baselines"
Cohesion: 0.20
Nodes (9): AF3 (format breakdown in feedback) vs. the AF0 bars and the baselines, Cost and time, Decision, Per type (agreement on required parts), Regression: AF0's 30 cases alone (`--cases af0`), Regression: feedback, Runs (the first attempt, 2026-12-16, is kept as history), The bars (44 cases, the worst of the repeats decides) (+1 more)

### Community 447 - "Implementation: U8c2 — Barge-in"
Cohesion: 0.10
Nodes (21): call_usage_log_fields(), Any, The fields of the call's one `live_call_usage` line: numbers and model names…, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log (+13 more)

### Community 448 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 449 - "format_parts_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 450 - "Implementation: AF0 — Spike: marking format parts"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Implementation: AF0 — Spike: marking format parts, Known Issues, Links, Open Questions (+6 more)

### Community 451 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 452 - "Implementation: AF3a — Format hint while answering"
Cohesion: 0.13
Nodes (14): Changes Made, Completed Steps, Debug Log, Deviations from Plan, Implementation: AF3a — Format hint while answering, Known Issues, Links, Open Questions (+6 more)

### Community 453 - "CandidateProfile"
Cohesion: 0.16
Nodes (22): CandidateProfile, ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple, Scoring an extracted profile against a hand-labelled synthetic résumé (resume-…, score_profile() (+14 more)

### Community 454 - "test_answer_llm.py"
Cohesion: 0.09
Nodes (21): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+13 more)

### Community 455 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+5 more)

### Community 456 - "RetrievalCase"
Cohesion: 0.15
Nodes (21): ExtraSetup, _label_problems(), load_postings(), _posting_case(), posting_cases(), BaseModel, A base setup run with its synthetic profile: with its job description (the both…, The raw case of every posting, and the summary case of each posting that has a… (+13 more)

### Community 457 - "Feature: U5d — Focus the questions"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions, Functional, Goal, Non-Functional (+6 more)

### Community 458 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 459 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.29
Nodes (7): Testing Strategy, Known Issues, Test Results, Baseline Failures, Baseline Failures, result(), test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only()

### Community 460 - "fakes_chat.py"
Cohesion: 0.14
Nodes (20): google_api_core, langchain_core_output_parsers, langchain_core_outputs, operator, A LangChain chat model for tests (spec FR6): scripted replies or errors, every…, outcomes(), The format-parts call (AF0 step 6): one question, its type and the answer in;…, run() (+12 more)

### Community 461 - "FeedbackEvalCase"
Cohesion: 0.15
Nodes (12): feedback_dataset_items(), FeedbackEvalCase, Any, model_validator, Self, The score prompt versions of these cases, each through the app's own variant…, The cases as dataset items: the interview as input, the bands as the expected…, score_versions() (+4 more)

### Community 462 - "Learnings: U5d — Focus the questions"
Cohesion: 0.15
Nodes (13): Why a section can't serve as a rubric. Judging an answer needs one Strong and…, _rubric_problems(), 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me / measurements (+5 more)

### Community 463 - "Round 1 (prompts v14-v16)"
Cohesion: 0.14
Nodes (12): AF1 (question types and the planned mix) vs. the baselines, Failures, Left to do, Left to do, Round 1 (prompts v14-v16), Round 2 (prompts v17-v19, sharper type definitions), Scores, Scores (+4 more)

### Community 464 - "U0 baselines"
Cohesion: 0.14
Nodes (13): AF1 baselines (question types, v17-v19), AF2 baselines (rubric v2, follow-up gaps per type), AF3 baselines (format breakdown, format_parts_v1 on a larger set), Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1) (+5 more)

### Community 465 - "Implementation: U5d — Focus the questions"
Cohesion: 0.14
Nodes (13): 4 (done) → waiting for the maintainer, Baseline Failures, Current Step, Debug Log, Implementation: U5d — Focus the questions, Known Issues, Links, Open Questions (+5 more)

### Community 466 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.20
Nodes (9): Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 467 - "Call"
Cohesion: 0.24
Nodes (6): RemoteParticipant, Call, listen(), Self, One interview: started through the API, joined as its owner, with a microphone…, Track

### Community 468 - "C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline"
Cohesion: 0.29
Nodes (6): C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline, Decision, Failures, Scores, The new cases, What this shows

### Community 469 - "RecordingClient"
Cohesion: 0.14
Nodes (8): fresh_limiter(), owner(), fixture, Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, Fake wall clock for the claim token and the stale takeover., recording(), RecordingClient, wall()

### Community 470 - "Clip"
Cohesion: 0.22
Nodes (8): Clip, The PCM of an Aura `linear16` WAV. Parsed by hand: a streamed WAV may carry a…, read_wav(), parametrize, A WAV header the way a streamed response writes it (an unknown data length)…, test_read_wav_refuses_what_it_cannot_play(), test_read_wav_takes_the_audio_even_when_the_declared_length_is_wrong(), wav()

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
Cohesion: 0.07
Nodes (32): App, database and auth settings. Every other group lives with its owner: the AI…, Settings, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Settings refactor (grouped, owned by their users), Overview (+24 more)

### Community 475 - "Implementation Plan: AF2 — Rubric v2 and follow-up gaps per type"
Cohesion: 0.18
Nodes (10): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AF2 — Rubric v2 and follow-up gaps per type, Overview, Plan Review, Project Rules Applied, Ready to Implement (+2 more)

### Community 476 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Ready to Implement, Skills Consulted (+2 more)

### Community 477 - "Learn: LangChain as the call layer, one task at a time (U3a)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Decision: who owns retries (spec FR3) (+2 more)

### Community 478 - "Implementation Plan: Interview Room (backend)"
Cohesion: 0.20
Nodes (9): Approaches Considered, Blockers & Resolutions, Implementation Plan: Interview Room (backend), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Testing Strategy (+1 more)

### Community 479 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open, Eval log (+1 more)

### Community 480 - "Feature: AF2 — Rubric v2 and follow-up gaps per type"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Feature: AF2 — Rubric v2 and follow-up gaps per type, Functional, Goal, Non-Functional (+5 more)

### Community 481 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 482 - "AgentAudio"
Cohesion: 0.22
Nodes (3): AgentAudio, What the agent's audio track did: when it was loud and for how long. Pure, so…, test_agent_audio_counts_only_loud_frames()

### Community 483 - "Web"
Cohesion: 0.20
Nodes (5): fixture, Request, Response, The outside world of a test: which names resolve where, what each host serves,…, Web

### Community 484 - "test_llm_fixture.py"
Cohesion: 0.33
Nodes (9): _ask(), parametrize, The `llm` fixture (U3b1): the chat model the app gets serves every task,…, _streamed(), test_a_scripted_error_reaches_the_chat_model_caller_unchanged(), test_one_write_script_serves_blocking_and_streamed_calls_in_order(), test_the_chat_model_routes_by_system_prompt(), test_the_summary_goes_to_its_own_chat_fake() (+1 more)

### Community 485 - "AF2 (rubric v2 and follow-up gaps per type) vs. the baselines"
Cohesion: 0.22
Nodes (7): AF2 (rubric v2 and follow-up gaps per type) vs. the baselines, Case sets, Failures, How the runs were made, Per-call token change, Scores, What this shows

### Community 486 - "Mic"
Cohesion: 0.38
Nodes (3): Mic, A microphone that never goes silent on the wire: waiting is done by feeding…, Feed silence until `done()` or `timeout` seconds; True when `done()` came first.

### Community 487 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.22
Nodes (8): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: U4 Prompt Registry, Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation

### Community 488 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

### Community 489 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 490 - "Langfuse Prompt Migration"
Cohesion: 0.29
Nodes (6): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites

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

### Community 505 - "GoogleSettings"
Cohesion: 0.50
Nodes (3): GoogleSettings, Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones…

### Community 507 - "TurnSaved"
Cohesion: 0.06
Nodes (40): NamedTuple, The stream's terminal error: a stable code and a generic message (details are…, TurnFailed, TurnSaved, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong (+32 more)

### Community 509 - "experiments"
Cohesion: 0.33
Nodes (6): case(), experiments(), fixture, A write or stream run writes AF1's type sheets next to `--sheet` (default…, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…, type_sheet_dir()

### Community 510 - "._generate"
Cohesion: 0.50
Nodes (3): Any, BaseMessage, ChatResult

### Community 512 - "lf"
Cohesion: 0.67
Nodes (3): lf(), fixture, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse…

### Community 520 - "interviews_live_turn_service.py"
Cohesion: 0.04
Nodes (85): anyio_to_thread, InterviewCall, _ms(), Played, Clock, NamedTuple, Protocol, StrEnum (+77 more)

## Knowledge Gaps
- **2371 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+2366 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4655 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **65 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LLMError` connect `LLMError` to `test_stream_turn.py`, `InterviewerInputs`, `Feature: U3b1 Interview calls on LangChain`, `test_deepgram.py`, `Implementation Steps`, `typing`, `tracing_tracer.py`, `User`, `profile_service.py`, `test_af2_evals.py`, `LLMResult`, `test_chat.py`, `InterviewQuestion`, `interviews_rag_evals.py`, `Implementation Plan: U3b1 Interview calls on LangChain`, `interviews_feedback_service.py`, `interviews_evals.py`, `JobRole`, `RetrievalService`, `interviews_model_schemas.py`, `test_gateway.py`, `FakeChatModel`, `summarize_job_description`, `FakeEmbedder`, `Implementation Plan: Langfuse Tracing`, `FakeProvider`, `test_reaction_pick.py`, `Cuewise BE — Project Instructions`, `Implementation Plan: Interview Room (backend)`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `Feature: Langfuse Tracing`, `GoogleEmbedder`, `test_rag_evals.py`, `interviews_feedback_turn.py`, `errors.py`, `test_layers.py`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **Why does `Tracer` connect `Tracer` to `test_generation_arms.py`, `test_ranking_verdict.py`, `FakeClient`, `profile_evals.py`, `test_decide.py`, `test_summary_evals.py`, `tests/conftest.py`, `json`, `interviews_constants.py`, `Implementation: Langfuse Tracing`, `typing`, `Grader`, `tracing_tracer.py`, `test_feedback_endpoint.py`, `test_live_turn_service.py`, `profile_service.py`, `InterviewQuestion`, `LLMResult`, `How to evaluate an AI feature: from the command to the fix`, `test_chat.py`, `test_tracing.py`, `interviews_rag_evals.py`, `5. What can go wrong`, `interviews_feedback_service.py`, `interviews_evals.py`, `TracerHandle`, `build_context_manager`, `PromptStore`, `interviews_context.py`, `RetrievalService`, `decision`, `prompt_registry`, `test_profile_evals.py`, `FakeChatModel`, `test_feedback_turn.py`, `summarize_job_description`, `prompts_registry.py`, `test_format_parts_evals.py`, `test_write.py`, `test_generation_eval.py`, `Implementation Steps`, `test_feedback_evals.py`, `FakeProvider`, `RecordingClient`, `test_prompt_store.py`, `build_chat_model`, `Learn: LangChain as the call layer, one task at a time (U3a)`, `InputCase`, `test_feedback_mark.py`, `test_retrieval_eval.py`, `InterviewSession`, `interviews_feedback_turn.py`, `experiments`, `interviews_feedback_evals.py`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Why does `InterviewsRepository` connect `InterviewSession` to `test_knowledge_postgres.py`, `interviews_live_turn_service.py`, `InterviewerInputs`, `tests/conftest.py`, `interviews/conftest.py`, `interviews_constants.py`, `uuid`, `test_start_reference_notes.py`, `test_feedback_endpoint.py`, `test_transcript.py`, `test_live_turn_service.py`, `InterviewQuestion`, `interviews_feedback_service.py`, `auth_dependencies.py`, `test_speech.py`, `main`, `RetrievalService`, `InterviewFeedback`, `test_answer_llm.py`, `test_answer_stream.py`, `test_follow_ups.py`, `interviews_live_dependencies.py`, `test_create_interview.py`, `Transcriber`, `ReferenceNote`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Are the 37 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `Implementation Steps`) actually correct?**
  _`FakeChatModel` has 37 INFERRED edges - model-reasoned connections that need verification._
- **Are the 59 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 59 INFERRED edges - model-reasoned connections that need verification._
- **Are the 112 inferred relationships involving `QuestionType` (e.g. with `FeedbackThread` and `StoredQuestion`) actually correct?**
  _`QuestionType` has 112 INFERRED edges - model-reasoned connections that need verification._
- **Are the 68 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 68 INFERRED edges - model-reasoned connections that need verification._
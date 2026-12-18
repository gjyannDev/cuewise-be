# Graph Report - cuewise-be  (2026-12-17)

## Corpus Check
- 813 files · ~905,721 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 18 file(s) not represented in the graph (top: (none) 6, .jsonl 5, .example 1)

## Summary
- 11478 nodes · 31626 edges · 481 communities (414 shown, 67 thin omitted)
- Extraction: 79% EXTRACTED · 21% INFERRED · 0% AMBIGUOUS · INFERRED: 6607 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c2a5cdf9`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- FakeEmbedder
- test_interview_report.py
- test_ranking_verdict.py
- ProfileService
- Tracer
- profile_evals.py
- Completed Steps
- test_summary_evals.py
- User
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- interviews_shared_dependencies.py
- test_deepgram.py
- test_realtime_livekit.py
- build_embedder
- test_safe_fetch.py
- ChatTrace
- Implementation Steps
- cuewise-be
- SafeFetcher
- 5. What can go wrong
- test_feedback_endpoint.py
- Feature: Layered Modules (route -> controller -> service -> repository)
- require_permissions
- interviews_evals.py
- interviews_constants.py
- TracerHandle
- FakeChatModel
- Implementation: U8c3 — Fallback to the old voice flow
- QuestionType
- test_profile_eval_metrics.py
- note_parsing.py
- test_feedback_contract.py
- errors.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- ticking_clock
- Blind ranking
- test_speech.py
- test_transcribe.py
- test_config.py
- ChatMessage
- decision
- FollowUpGap
- split_wait_phrase
- logging.py
- test_context_strategies.py
- test_start_llm.py
- test_job_url.py
- Interview Answer Formats Roadmap (Cuewise)
- interviews_report.py
- QuestionTurn
- test_feedback_turn.py
- retrieval_run_scores
- Implementation: Context Management for the Interview LLM Calls
- Rules
- push
- test_format_parts_evals.py
- test_retrieval_service.py
- interviews_feedback.py
- test_profile_routes.py
- test_retrieval_case_set.py
- test_live_summary.py
- Permission
- test_job_url_utils.py
- test_af2_evals.py
- tests/conftest.py
- test_live_token.py
- .routes
- Implementation: Résumé upload and candidate profile (Slice 8c)
- test_decide.py
- test_feedback_evals.py
- interviews/conftest.py
- interviews_feedback_service.py
- FakeProvider
- test_decide_typed.py
- failed
- topic_order_verdicts
- test_follow_ups.py
- CandidateProfile
- test_profile_context.py
- test_agent_call.py
- interviews_live_service.py
- test_prompt_store.py
- build_chat_model
- Cuewise BE — Project Instructions
- test_settings_base.py
- Langfuse Observability
- Implementation Plan: U8b2b — Repeat, finish on feedback, measure
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- load_registry
- .build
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
- InterviewQuestion
- quote_problem
- Langfuse
- Implementation: Live call in the interview room's UI
- interviews_knowledge_utils.py
- follow_up
- The fundamentals
- Langfuse Implementation Notes
- Feature: U5d — Focus the questions
- interviews_rag_evals.py
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- test_turn_unavailable.py
- interviews_report_render.py
- interviews_formats.py
- Feature: C1 — Custom interviews in the backend
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Implementation: C2 — Custom Interviewer page
- Feature: Follow-up Questions (decide / write split)
- Judge Calibration
- profile_resume_utils.py
- main
- Blind ranking
- Implementation Plan: T1 — Time-based interviews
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
- Learn: Job URL import and SSRF (Slice 8b)
- Prompt Engineering
- test_interviews_reply_attempts.py
- interviews_retrieve.py
- Implementation: Agentic Workflow v2
- Implementation: U8a — LiveKit spike
- test_start_reference_notes.py
- Feature: AI module restructure (`app/ai/` by capability)
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- AppError
- errored
- Implementation: Three New Interview Roles (designer, qa, devops)
- Implementation Plan: U8c3 — Fallback to the old voice flow
- Feature: U8c3 — Fallback to the old voice flow
- Implementation Plan: U8f — Live call screen
- settle
- Implementation: LLM as the Interviewer (it asks the questions)
- exception_handlers.py
- upload_resume
- test_custom_interview.py
- json
- Implementation: U8b2b — Repeat, finish on feedback, measure
- test_feedback_format_breakdown.py
- RetryPolicy
- Implementation: U4 Prompt Registry
- Blind ranking
- scrub_contacts
- Feature: U1 structlog (structured JSON logs)
- Implementation Plan: Job URL (Slice 8b)
- Feature: AF3 — Format breakdown in feedback
- Any
- Feature: AF0 — Spike: marking format parts
- Feature: SSE Streaming of the Interview Turn (Slice 4)
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: U8c1 — Turn-taking and timing
- profile_service.py
- test_chat_contract.py
- test_turn_budget.py
- Platform and DevOps practice
- Implementation: U2 — One tenacity retry policy for the AI call layer
- test_speech_contracts.py
- test_write.py
- users_utils.py
- Implementation Plan: Live call in the interview room's UI
- Feature: U8c2 — Barge-in
- Implementation Plan: U5n — Make the notes help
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
- Turn
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- test_live_turn_service.py
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Implementation: AF2 — Rubric v2 and follow-up gaps per type
- Feature: Live call in the interview room's UI
- Feature: U5n — Make the notes help
- Implementation Plan: AF0 — Spike: marking format parts
- Feature: U8f — Live call screen
- test_prompt_sync.py
- test_layers.py
- Feature: Job URL (Slice 8b)
- Feature: U8c1 — Turn-taking and timing
- plan_questions
- test_stream_turn.py
- PromptRegistry
- Implementation Plan: Interview Room (backend)
- feedback_score_v1.md
- hint_for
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
- 5. What can go wrong
- interviewer_v5.md
- 5. What can go wrong
- summarize_job_description
- Implementation Plan: U4 Prompt Registry
- parse_profile_reply
- Learn: a ticket into one LiveKit room (U8b1 live token route)
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- FeedbackSettings
- Implementation: U3b1 Interview calls on LangChain
- Implementation: U5n — Make the notes help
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
- Slices in detail
- main.py
- interviews_model_schemas.py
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
- Learn: Format breakdown in feedback (AF3)
- Feature: C2 — Custom Interviewer page
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- EmbeddingKind
- test_keyterms.py
- interviews_schema.py
- Setup neither-devops-mid
- Setup notes-designer-mid
- Implementation Plan: C2 — Custom Interviewer page
- Implementation Plan: LLM as the Interviewer (it asks the questions)
- .__call__
- _reset_request_id
- Learn: the fallback to the old voice flow (U8c3)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Implementation: Split interviews_dependencies.py by responsibility
- Setup strong-backend-mid
- GoogleEmbedder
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
- 5. What can go wrong
- test_get_interview.py
- Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted
- U5n: notes per input case vs the notes-on baseline
- ._provider_call
- Learn: the live call screen (U8f)
- neutralize_app_tags
- test_topic_order_routing.py
- U5d: topic order per input case vs U5n's shipped prompts
- test_rubric_v2.py
- test_live_caller.py
- test_streamed_reply.py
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
- LLMError
- Feature: AF2 — Rubric v2 and follow-up gaps per type
- interviewer_v13_json.md
- follow_up_decision_v2.md
- Implementation Plan: Split interviews_dependencies.py by responsibility
- test_agent_livekit.py
- llm
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- test_answer_interview.py
- Learn: Adding interview roles (designer, qa, devops)
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- Learn: one room UI for Join now and Join live
- Learn: feedback for custom interviews (C3)
- live_caller.py
- Learn: Context management (what to send, and what it costs)
- Feature: U8b1 — Live token route
- WindowLedger
- Implementation Plan: Context Management for the Interview LLM Calls
- JobRole
- Learn: the interviewer agent that runs a saved interview (U8b2a)
- PageParams
- build_usage_report
- test_guards.py
- test_context_controller.py
- Learn: custom interviews in the backend (C1)
- Feature: AF1 — Question types and the planned mix
- Feature: Résumé-aware interview (Slice 8d)
- AF3 (format breakdown in feedback) vs. the AF0 bars and the baselines
- livekit_protocol_room
- Implementation: U8c2 — Barge-in
- format_parts_v1.md
- Learn: time-based interviews (T1)
- profile_extract_v1.md
- Learn: the Custom Interviewer page (C2)
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- test_llm_fixture.py
- Learn: Résumé upload and the candidate profile (Slice 8c)
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- Call
- C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline
- Clip
- feedback_score_v3.md
- feedback_write_v2.md
- Settings
- pytest
- Implementation Plan: AF3 — Format breakdown in feedback
- test_format_parts.py
- Learn: rubric v2 and follow-up gaps per question type (AF2)
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- AgentAudio
- question_count_for_minutes
- Mic
- QuestionKind
- Learn: Splitting the interviews dependency wiring
- questions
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
- model_validator
- Interviewer
- RecordingClient
- experiments
- test_format_parts_answers.py
- sortable
- FakeSleep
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

## Communities (481 total, 67 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.07
Nodes (48): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, google_protobuf, google_rpc, langchain_core_outputs, langchain_google_genai (+40 more)

### Community 1 - "LLMServerError"
Cohesion: 0.08
Nodes (64): anyio_lowlevel, Any, LLMRateLimitError, LLMServerError, 5xx or a dropped connection: the provider's side failed., parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP… (+56 more)

### Community 2 - "FakeEmbedder"
Cohesion: 0.07
Nodes (68): KnowledgeRepository, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, FakeEmbedder, Deterministic vectors (seeded by each text), or scripted ones per text so a…, ProviderChatModel (+60 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.11
Nodes (64): render_text(), analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http(), emit_start() (+56 more)

### Community 4 - "test_ranking_verdict.py"
Cohesion: 0.11
Nodes (40): group_verdicts(), GroupVariety, _post_judgements(), _print_group_verdicts(), ranking_verdict(), RankingReport, A U5n sheet: the verdict and topic variety of each input case, from the run's…, Post every rank (and rating) to its arm's result; returns the line saying what… (+32 more)

### Community 5 - "ProfileService"
Cohesion: 0.06
Nodes (34): ProfileExtractionFailedError, ProfileNotFoundError, Over the byte, page or unzipped-size limit of a résumé upload., Not a PDF or a Word document by its content (the file name is never trusted)., Encrypted, corrupt, scanned, too little text, or no usable profile in it., The model gave no valid profile after the retry, timed out, or the provider…, ResumeTooLargeError, ResumeUnreadableError (+26 more)

### Community 6 - "Tracer"
Cohesion: 0.03
Nodes (60): Send what is still buffered, then stop the background exporter. Called once at…, Tracer, ChatModel, Approaches Considered, Blockers & Resolutions, Implementation Plan: U3a LangChain foundation + first chains, Overview, Project Rules Applied (+52 more)

### Community 7 - "profile_evals.py"
Cohesion: 0.04
Nodes (84): _evaluation(), final_line(), git_commit(), notes_fingerprint(), pacer(), Any, CompletedProcess, Score (+76 more)

### Community 8 - "Completed Steps"
Cohesion: 0.06
Nodes (52): alembic_config, InterviewSessionChunk, KnowledgeChunk, KnowledgeChunkScope, One (role, level) a chunk applies to. Rows instead of array columns, so the…, A reference note one interview was given at start: the same notes for every…, _eligible(), EligibleChunk (+44 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.07
Nodes (48): wait(), Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary() (+40 more)

### Community 10 - "User"
Cohesion: 0.09
Nodes (32): NotFoundError, verify_password(), User, UUID, A user by id, for callers that already hold a verified id (the live agent: the…, Response, UUID, The interview voice adapter, HTTP side: request -> VoiceService, domain result… (+24 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.13
Nodes (30): answered(), history(), ids_of(), parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Start `n` interviews in a row; returns their ids newest first (each start…, started_ids(), test_a_column_sorts_by_its_stored_value_with_ties_newest_first() (+22 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "interviews_shared_dependencies.py"
Cohesion: 0.06
Nodes (71): get_chat_model(), get_tracer(), get_transcriber(), ChatModel, Request, Request dependencies for the AI services every feature shares, built once at…, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); a disabled tracer when the lifespan… (+63 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.10
Nodes (39): anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+31 more)

### Community 16 - "test_realtime_livekit.py"
Cohesion: 0.09
Nodes (25): AgentDispatchError, Exception, The vendor failed to send the agent into a room. The message is generic: the…, LiveKitAgentDispatcher, LiveKit room tokens, signed locally (no network call). The grant is the least a…, Asks LiveKit to send the named agent into a room (explicit dispatch). A token's…, livekit_api, livekit_protocol_agent_dispatch (+17 more)

### Community 17 - "build_embedder"
Cohesion: 0.09
Nodes (23): build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+15 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.15
Nodes (37): Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, SSRF-safe fetch (Slice 8b). A fake resolver and a recording MockTransport stand…, Answers from a host -> addresses table; `then` gives a different answer on… (+29 more)

### Community 19 - "ChatTrace"
Cohesion: 0.06
Nodes (32): chat_messages(), ChatTrace, Any, BaseMessage, TraceLabels, One traced call: started by the first model run it sees, finished by the call…, A stream closed before it finished (client left, or the turn's deadline ran…, LangChain messages in our own shape, so the trace reads as role + text. (+24 more)

### Community 20 - "Implementation Steps"
Cohesion: 0.06
Nodes (52): _google_chat_model(), BaseChatModel, _DeepgramAdapter, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer(), build_transcriber(), Speech-to-text for voice answers; None without a key. Never traced: audio and…, Text-to-speech for the interviewer's voice; None without a key (the interview… (+44 more)

### Community 26 - "SafeFetcher"
Cohesion: 0.07
Nodes (27): _decode(), FetchedPage, FetchError, BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach…, Scheme, credentials, port and every resolved address. Returns the address to… (+19 more)

### Community 27 - "5. What can go wrong"
Cohesion: 0.12
Nodes (20): 5. What can go wrong, fastapi_testclient, in_temp_dir(), fixture, MonkeyPatch, parametrize, Path, Server startup refuses an unknown or misspelled key in `.env`, naming it (spec… (+12 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.10
Nodes (73): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, The first claim of an interview's feedback. False when another request inserted…, Known Issues, 5. What can go wrong, assert_no_pasted_text() (+65 more)

### Community 29 - "Feature: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.18
Nodes (10): Blockers, Constraints, Edge Cases, Feature: Layered Modules (route -> controller -> service -> repository), Goal, Out of Scope, Problem, Project Conventions (+2 more)

### Community 30 - "require_permissions"
Cohesion: 0.06
Nodes (51): AnswerControllerDep, ForbiddenError, get_current_user(), Depends, Route guard: the caller's DB role must be one of `roles`. Use for coarse gates…, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), check() (+43 more)

### Community 31 - "interviews_evals.py"
Cohesion: 0.06
Nodes (75): anyio_from_thread, _action_and_gap(), _add_usage(), _allowed(), _case_inputs(), CaseResult, dataset_items(), dataset_name() (+67 more)

### Community 32 - "interviews_constants.py"
Cohesion: 0.03
Nodes (127): anyio_to_thread, The text-to-speech contract features code against, next to the speech-to-text…, InterviewerUnavailableError, QuestionNotCurrentError, Every LLM provider failed (or the reply was unusable) before a question could…, bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, log_stream_summary() (+119 more)

### Community 33 - "TracerHandle"
Cohesion: 0.13
Nodes (26): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, A chat model replying `reply`, with the tracer riding on it as the factory…, traced(), extract(), no_retry_waits(), fixture, parametrize (+18 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.06
Nodes (91): NamedTuple, A structured call's outcome: the parsed object, or None with `error` saying why…, Structured, 5. What can go wrong, 5. What can go wrong, 6. Try it yourself, 5. What can go wrong, Affected Files & Patterns (+83 more)

### Community 35 - "Implementation: U8c3 — Fallback to the old voice flow"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8c3 — Fallback to the old voice flow, Known Issues, Links (+7 more)

### Community 36 - "QuestionType"
Cohesion: 0.15
Nodes (33): InvalidReplyError, Exception, build_format_parts_context(), FormatParts, FormatPartsInputs, NamedTuple, parse_format_parts_reply(), QuestionType (+25 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.07
Nodes (59): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+51 more)

### Community 38 - "note_parsing.py"
Cohesion: 0.12
Nodes (21): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), header() (+13 more)

### Community 39 - "test_feedback_contract.py"
Cohesion: 0.10
Nodes (47): assess_evidence(), compute_overall(), parse_score_reply(), The pre-check, before any LLM call: enough main questions have a real answer to…, The score call's closed JSON, checked against the interview it scored. Raises…, The mean of every criterion score of every main question, rounded half up to…, Failures, Langfuse nesting (spec assumption to verify) (+39 more)

### Community 40 - "errors.py"
Cohesion: 0.08
Nodes (47): BadRequestError, ConflictError, ErrorBody, InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError (+39 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (16): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues (+8 more)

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
Cohesion: 0.08
Nodes (29): 5. What can go wrong, Review, test_any_other_speak_request_failure_is_a_server_error_not_a_crash(), test_every_configurable_encoding_has_a_media_type(), test_a_transcription_fills_every_result_field(), test_a_vendor_failure_is_an_llm_error_with_its_attempts(), answered(), assert_hidden() (+21 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.16
Nodes (18): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development(), test_core_holds_only_app_database_and_auth_settings() (+10 more)

### Community 48 - "ChatMessage"
Cohesion: 0.05
Nodes (55): ChatMessage, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, langchain_message(), prompt_template(), Any, BaseMessage, Our message as a LangChain message object (never a `("role", "text")` tuple:… (+47 more)

### Community 49 - "decision"
Cohesion: 0.14
Nodes (32): 5. What can go wrong, Deviations from Plan, decision(), hints_of(), labelled_cases(), mentions(), The hints on one case's result in Langfuse., The trace id the fake gives a case in the given repeat's run (write and stream… (+24 more)

### Community 50 - "FollowUpGap"
Cohesion: 0.09
Nodes (48): parse_decision_reply(), The decide call suggests; the code still applies the follow-up cap and the time…, _RawDecision, FollowUpAction, FollowUpGap, The one clear gap a follow-up targets. Closed, so the write call gets app data,…, What the decide call may answer (a closed list: anything else is an invalid…, allowed_gaps() (+40 more)

### Community 51 - "split_wait_phrase"
Cohesion: 0.20
Nodes (17): A transcript that ends with a wait phrase ("let me think") gives the words…, split_wait_phrase(), test_every_pause_is_in_range_and_a_pause_answer_has_no_wait_phrase(), test_part_b_is_ten_single_sentence_answers_with_no_wait_phrase_or_repeat_request(), test_the_wait_phrases_the_caller_says_are_ones_the_agent_knows(), parametrize, `split_wait_phrase`: a transcript that ends with a wait phrase ("let me think")…, test_a_phrase_at_the_end_is_removed_and_the_words_before_it_are_kept() (+9 more)

### Community 52 - "logging.py"
Cohesion: 0.02
Nodes (116): AgentServer, The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, Which text each route sends: Langfuse's, when it matches a registry version of…, current_request_id(), _default_request_id(), _formatter(), get_logger(), _json_renderer() (+108 more)

### Community 53 - "test_context_strategies.py"
Cohesion: 0.17
Nodes (36): decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap(), test_a_maximum_interview_stays_under_the_limit_and_beats_full_history_once_it_outgrows_the_window() (+28 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.18
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.14
Nodes (37): 5. What can go wrong, Open Questions, fail(), error(), import_url(), _post(), long_posting(), page() (+29 more)

### Community 56 - "Interview Answer Formats Roadmap (Cuewise)"
Cohesion: 0.22
Nodes (8): AFP1: Drill in the live call, AFP2: Progress per format, After the MVP, Build order, Interview Answer Formats Roadmap (Cuewise), Phases, Progress, The rules for this path

### Community 57 - "interviews_report.py"
Cohesion: 0.09
Nodes (53): group_requests(), The events of each request, oldest request first (the id is on every line of…, analyze_interview(), analyze_rollup(), _answer_growth(), _avg(), Bundle, _call_table() (+45 more)

### Community 58 - "QuestionTurn"
Cohesion: 0.04
Nodes (61): _json(), _counts(), _gap_meaning(), An earlier question as the model would have written it. A follow-up was written…, The six AF2 gaps are new to the writer: say what each means (built from the…, App data at the end of the last user message; untrusted parts (questions,…, _status_block(), Empty when the question is untyped, so an untyped interview sends exactly what… (+53 more)

### Community 59 - "test_feedback_turn.py"
Cohesion: 0.13
Nodes (35): The validated scores with their questions' text and category, ready to store…, stored_scores(), FeedbackWriteInputs, Plain values for the write call: the stored scores and evidence, never the…, assert_redacted(), Clock, generations(), generator() (+27 more)

### Community 60 - "retrieval_run_scores"
Cohesion: 0.09
Nodes (35): CaseKind, distractor_outranks(), One retrieval case's outcome: the ranking by meaning and its metrics, the…, The run's averages, as the console prints them: an errored case counts as a…, True when a distractor sits above the best expected note in the full ranking…, retrieval_run_scores(), RetrievalRow, Approaches Considered (+27 more)

### Community 61 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "push"
Cohesion: 0.06
Nodes (29): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD, PromptEntry, promote(), push(), Any (+21 more)

### Community 64 - "test_format_parts_evals.py"
Cohesion: 0.05
Nodes (103): Branch, CaseRun, CaseScore, _dataset_item(), format_parts_run_scores(), format_parts_scores_for(), FormatPartsCase, load_cases() (+95 more)

### Community 65 - "test_retrieval_service.py"
Cohesion: 0.07
Nodes (69): InputCase, StrEnum, How an interview's reference notes were picked: ranked by meaning against the…, Why an interview has no reference notes at all (logged as…, What an interview gives retrieval to rank with (U5n): a job description, a…, RetrievalMode, RetrievalSkip, `top_k_by_input` is how many notes each input case gets (0 = none; default the… (+61 more)

### Community 66 - "interviews_feedback.py"
Cohesion: 0.08
Nodes (47): _check_lengths(), Evidence, _has_markup(), parse_write_reply(), BaseModel, NamedTuple, _question_score(), QuestionScore (+39 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.11
Nodes (58): case_set_problems(), ExtraSetup, _label_problems(), load_postings(), Posting, _posting_case(), posting_cases(), _posting_problems() (+50 more)

### Community 69 - "test_live_summary.py"
Cohesion: 0.07
Nodes (53): _left_out_reason(), lines_since(), LiveSummary, LiveUsage, main(), _models(), _ms(), NamedTuple (+45 more)

### Community 70 - "Permission"
Cohesion: 0.08
Nodes (44): Permission, permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role, AuthController, Request -> service call, domain result -> response schema., get_controller() (+36 more)

### Community 71 - "test_job_url_utils.py"
Cohesion: 0.05
Nodes (92): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, JobTextFormat, Which clipboard copy the client sent: the HTML one when the browser has it (its… (+84 more)

### Community 72 - "test_af2_evals.py"
Cohesion: 0.13
Nodes (27): cases_for_task(), check_decision(), decide_versions(), joined_versions(), The cases a task runs. decide: the labelled ones. write: every case but the…, One label for the prompt versions a mixed run used: `follow_up_decision_v1+v2`., The decide prompt versions of these cases, each through the app's own variant…, The decide reply against the case's label; the injection check reads the raw… (+19 more)

### Community 73 - "tests/conftest.py"
Cohesion: 0.02
Nodes (86): hash_password(), health_check(), Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Error Handling, Known Issues, Links (+78 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.06
Nodes (29): 5. What can go wrong, Affected Files & Patterns, test_a_signing_failure_is_the_realtime_error_without_the_library_text(), FakeAgentDispatcher, FakeRoomTokenIssuer, A room token issuer that signs nothing: records each (room, identity) and…, An agent dispatcher that calls no vendor: records each room, or raises…, _Live (+21 more)

### Community 75 - ".routes"
Cohesion: 0.07
Nodes (29): Every (path, variant) pair, variant None for a single route., Commit suggestions, Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal (+21 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "test_decide.py"
Cohesion: 0.06
Nodes (46): _RawScoreReply, ModelDecision, ModelScore, The decide call's reply (follow_up_decision_v1): `gap` is null for…, The feedback score call's reply (feedback_score_v3), same shape as…, U3b1 baselines (old call layer, before the interview calls move to LangChain), Failures, Scores (+38 more)

### Community 78 - "test_feedback_evals.py"
Cohesion: 0.04
Nodes (111): main(), Band, _band_check(), check_feedback(), criterion_spread(), feedback_dataset_items(), feedback_hints_for(), feedback_run_scores() (+103 more)

### Community 79 - "interviews/conftest.py"
Cohesion: 0.06
Nodes (33): Per-user cap on live-token requests. One limiter instance per process (see…, Per-user caps on paid speech calls. One limiter instance per process: every…, RateLimiter, In-memory fixed-window rate limiting for sensitive endpoints. Per process only:…, Count one request for `key`: None when allowed, else whole seconds until its…, get_live_token_limiter(), Tests swap in a fresh limiter so counts never leak between them., get_speech_limiter() (+25 more)

### Community 80 - "interviews_feedback_service.py"
Cohesion: 0.07
Nodes (44): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, AF3: one part of the question type's format as marked. The wording is built…, The same result with each listed question's breakdown set (by main number);…, StoredPart (+36 more)

### Community 81 - "FakeProvider"
Cohesion: 0.09
Nodes (65): load_cases(), Path, FakeProvider, as_chat(), console_number(), last_line(), long_case(), main() (+57 more)

### Community 82 - "test_decide_typed.py"
Cohesion: 0.14
Nodes (28): EvalSetup, PlannedQuestion, NamedTuple, Implementation Steps, AF2: the decide call applies the thread's type: a gap the type may not name is…, reply(), run(), test_a_gap_the_type_may_not_name_is_retried_and_the_next_valid_one_is_used() (+20 more)

### Community 83 - "failed"
Cohesion: 0.07
Nodes (38): Check, check_reply(), check_streamed_reply(), pause_for(), Rule checks for one reply. Text checks look at the parsed question, or at the…, check_reply for interviewer_v5's streamed format: the CATEGORY line, then the…, The checks on what the candidate would read, whatever the reply format., Seconds to wait between cases: what `--pause-seconds` asked for, else the… (+30 more)

### Community 84 - "topic_order_verdicts"
Cohesion: 0.05
Nodes (53): _grouped_for(), What a grouped arm sends on the stream route, chosen per write as the app does:…, The grouped setups an arm set runs on; empty for the older arms (they keep…, U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), u5n_arm_prompts(), Why a section can't serve as a rubric. Judging an answer needs one Strong and…, _rubric_problems() (+45 more)

### Community 85 - "test_follow_ups.py"
Cohesion: 0.25
Nodes (17): answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries(), test_a_failed_follow_up_write_ends_the_turn_and_saves_nothing() (+9 more)

### Community 86 - "CandidateProfile"
Cohesion: 0.04
Nodes (101): _arm_notes(), _grouped(), GroupedSetup, load_generation_profiles(), load_grouped_setups(), load_profile_eval_data(), ProfileEvalData, Path (+93 more)

### Community 87 - "test_profile_context.py"
Cohesion: 0.16
Nodes (25): estimate_tokens(), Deviations from Plan, default_strategy(), everything(), fingerprint(), golden_inputs(), inputs(), manager_for() (+17 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.10
Nodes (39): `InterviewCall`: the live agent's rules, with fake ports and a hand-advanced…, Rig, test_a_closing_that_cannot_be_spoken_still_ends_the_call_once(), test_a_completing_turn_with_no_closing_text_still_leaves(), test_a_finished_transcript_is_submitted_at_once_when_the_extra_silence_is_zero(), test_a_lost_race_speaks_the_current_question_and_goes_on_from_it(), test_a_phrase_at_the_end_drops_the_phrase_keeps_the_rest_and_submits_after_the_hold(), test_a_question_played_to_the_end_is_spoken_and_not_interrupted() (+31 more)

### Community 89 - "interviews_live_service.py"
Cohesion: 0.08
Nodes (41): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_agent_dispatcher(), get_room_token_issuer(), Built once at startup (app lifespan); None when LiveKit is not configured or…, Built once at startup (app lifespan); None when LiveKit is not configured or…, AgentDispatcher, Protocol (+33 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.14
Nodes (31): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+23 more)

### Community 91 - "build_chat_model"
Cohesion: 0.05
Nodes (59): as_chain(), ChatChain, BaseChatModel, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, Ordered `(provider name, chat model)` pairs; the first is the primary., A bare chat model (tests, a single provider) is a chain of one., build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in… (+51 more)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.15
Nodes (12): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards, Git Rules (STRICT) (+4 more)

### Community 93 - "test_settings_base.py"
Cohesion: 0.07
Nodes (53): check_env_file(), env_names(), load_subgroups(), Any, BaseModel, BaseSettings, Path, Self (+45 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "Implementation Plan: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.17
Nodes (11): Approaches Considered, Blockers & Resolutions, Implementation Plan: U8b2b — Repeat, finish on feedback, measure, Overview, Plan Review, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.12
Nodes (37): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, _embed(), ingest_corpus(), IngestCounts, IngestError, Exception, NamedTuple (+29 more)

### Community 98 - "load_registry"
Cohesion: 0.14
Nodes (29): load_registry(), StrEnum, Status, _entry(), ok(), fixture, The JSON prompt registry: typed lookup and the guards that keep files, hashes,…, Write `<name>.md` files and a registry describing them; `overrides` patches… (+21 more)

### Community 99 - ".build"
Cohesion: 0.27
Nodes (23): FeedbackScore, The score call: every thread whole, nothing droppable. Over its own limit it…, 5. What can go wrong, Step 4 of the feedback plan: what the score and write calls send, through the…, score_inputs(), scored(), test_a_question_that_is_only_a_tag_still_sits_inside_the_fence(), test_an_answer_over_the_cap_is_shortened_and_counted_but_quotes_still_verify() (+15 more)

### Community 100 - "check_prompts"
Cohesion: 0.10
Nodes (36): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 1. Why it exists (+28 more)

### Community 101 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 102 - "test_profile_read_resume.py"
Cohesion: 0.11
Nodes (38): _content(), _escape(), _fill(), Image, make_pdf(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, A PDF with one page per list. `encrypt` adds a standard security handler whose… (+30 more)

### Community 103 - "test_feedback_mark.py"
Cohesion: 0.21
Nodes (20): 5. What can go wrong, _ByQuestion, Clock, generator(), mark(), AF3 step 5: `FeedbackGenerator.mark` marks each typed thread that has an…, Replies by the question in the prompt, and records the thread each call ran on., reply() (+12 more)

### Community 104 - "Implementation: AF3 — Format breakdown in feedback"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: AF3 — Format breakdown in feedback, Links (+8 more)

### Community 105 - "test_create_interview.py"
Cohesion: 0.16
Nodes (21): 5. What can go wrong, parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_different_users_each_keep_their_own_in_progress_session() (+13 more)

### Community 106 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.09
Nodes (28): _json_event(), LogEvent, parse_log(), Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).…, Reads both log formats, so a log that rotated mid-change (`app.log.1` text,…, _split_fields(), _text(), Changes Made (+20 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "audio_container"
Cohesion: 0.28
Nodes (13): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+5 more)

### Community 111 - "InterviewQuestion"
Cohesion: 0.02
Nodes (125): InterviewMessage, InterviewQuestion, InterviewSession, A candidate answer or the interviewer's reaction to one question. The questions…, A question as it was shown: written by the LLM, or (older sessions) stored up…, InterviewsRepository, Any, datetime (+117 more)

### Community 112 - "quote_problem"
Cohesion: 0.05
Nodes (42): format_parts_values(), normalized_quote_text(), quote_problem(), The parts of this question type as a bullet list, with what each means and…, Case and whitespace don't make a quote different; anything else (words,…, Why a quote can't be shown to the candidate (`quote_length` or…, AF0: can the model mark format parts? Results, Cost (+34 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Implementation: Live call in the interview room's UI"
Cohesion: 0.11
Nodes (18): Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Live call in the interview room's UI (+10 more)

### Community 115 - "interviews_knowledge_utils.py"
Cohesion: 0.05
Nodes (63): ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, log_retrieval(), Which reference notes an interview got at start: mode, count, scores, how many…, Why vector mode fell back to filter mode (logged as…, RetrievalDegrade, _degrade_reason(), _log_level() (+55 more)

### Community 116 - "follow_up"
Cohesion: 0.16
Nodes (14): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split) (+6 more)

### Community 117 - "The fundamentals"
Cohesion: 0.05
Nodes (36): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+28 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "Feature: U5d — Focus the questions"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions, Functional, Goal, Non-Functional (+6 more)

### Community 120 - "interviews_rag_evals.py"
Cohesion: 0.04
Nodes (110): interviewer_prompt_version(), The interviewer prompt a write or stream run actually used: `--prompt` for the…, _arm_pins(), _arm_plan(), ArmInterview, ArmSummary, build_sheet(), _check_verdict() (+102 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.15
Nodes (25): embedder(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small…, run(), shipped() (+17 more)

### Community 124 - "test_turn_unavailable.py"
Cohesion: 0.23
Nodes (12): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+4 more)

### Community 125 - "interviews_report_render.py"
Cohesion: 0.15
Nodes (28): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+20 more)

### Community 126 - "interviews_formats.py"
Cohesion: 0.08
Nodes (57): The status lines that carry a planned question's type and variant hint to the…, PartMark, NamedTuple, AF3: the words the feedback shows for a format breakdown. Fixed text: the model…, FormatPart, LensTip, PartSpec, PartState (+49 more)

### Community 127 - "Feature: C1 — Custom interviews in the backend"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Constraints, Edge Cases, Feature: C1 — Custom interviews in the backend, Goal, Non-Functional, Out of Scope, Problem (+4 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "Implementation: C2 — Custom Interviewer page"
Cohesion: 0.11
Nodes (18): Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: C2 — Custom Interviewer page (+10 more)

### Community 131 - "Feature: Follow-up Questions (decide / write split)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: Follow-up Questions (decide / write split), Goal, Non-Functional, Out of Scope, Problem (+4 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.13
Nodes (28): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship(), _hex_lightness() (+20 more)

### Community 134 - "main"
Cohesion: 0.17
Nodes (17): html_target(), main(), Path, UUID, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order., read_log_lines(), add_session() (+9 more)

### Community 135 - "Blind ranking"
Cohesion: 0.05
Nodes (37): Blind ranking, Setup complete-behavioral-junior, Setup long-job-description-frontend-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid (+29 more)

### Community 136 - "Implementation Plan: T1 — Time-based interviews"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: T1 — Time-based interviews, Overview, Plan Review, Project Rules Applied, Ready to Implement (+4 more)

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
Nodes (58): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, _hash(), _listed(), load_corpus() (+50 more)

### Community 142 - "test_reply_contract.py"
Cohesion: 0.31
Nodes (17): parse(), parametrize, reply(), test_a_bad_note_is_dropped_but_the_question_is_kept(), test_a_field_other_than_question_category_and_note_is_still_rejected(), test_a_question_already_asked_is_rejected_ignoring_case_and_spacing(), test_a_single_code_fence_is_accepted(), test_a_valid_note_is_kept_trimmed() (+9 more)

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
Cohesion: 0.03
Nodes (42): Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin (+34 more)

### Community 148 - "Learn: Job URL import and SSRF (Slice 8b)"
Cohesion: 0.17
Nodes (11): is_public_address(), True only for a globally routable unicast address., 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+3 more)

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "test_interviews_reply_attempts.py"
Cohesion: 0.24
Nodes (10): clock_of(), parametrize, The attempt header the four reply loops share (decide, write, write stream,…, `time_left` returning each value in turn., test_a_cancellation_in_the_loop_body_is_not_swallowed(), test_a_retry_with_less_than_the_minimum_time_left_does_not_start(), test_each_attempt_receives_the_time_left_when_it_starts(), test_it_stops_at_the_maximum_number_of_attempts() (+2 more)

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
Nodes (28): embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job…, retrieval_lines() (+20 more)

### Community 156 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.11
Nodes (18): The requests that logged this session, oldest first: the start, then one…, turns_of(), Blockers & Resolutions, 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step (+10 more)

### Community 159 - "AppError"
Cohesion: 0.09
Nodes (36): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+28 more)

### Community 160 - "errored"
Cohesion: 0.05
Nodes (45): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+37 more)

### Community 161 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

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
Cohesion: 0.20
Nodes (21): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+13 more)

### Community 168 - "upload_resume"
Cohesion: 0.20
Nodes (12): delete_profile(), get_profile(), post, ProfileUser, A PDF or Word résumé (multipart part `file`, up to 2 MB and 5 pages) becomes…, The signed-in user's profile; 404 `PROFILE_NOT_FOUND` before the first upload., Remove the signed-in user's profile for good; 204 also when there was none., upload_resume() (+4 more)

### Community 169 - "test_custom_interview.py"
Cohesion: 0.18
Nodes (15): _feedback(), _no_llm_call(), POST /api/v1/interviews/custom: an interview made of the candidate's own pasted…, Answer the current question through the plain or the streamed route:…, _stored(), test_a_custom_start_calls_no_model_and_stores_no_notes(), test_a_custom_start_stores_the_questions_in_order(), test_a_finished_custom_interview_gets_feedback_on_its_pasted_questions() (+7 more)

### Community 170 - "json"
Cohesion: 0.10
Nodes (40): build_sheet(), _labels(), NamedTuple, Namespace, Path, AF1's type adherence eval: a blind sheet of the model's typed questions, and a…, Adherence of the maintainer's labels to the planned types. A blank label is…, `--task type_labels`: score a labelled sheet against its key. Exit 0 when it… (+32 more)

### Community 171 - "Implementation: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.12
Nodes (15): 1. Repeat phrases and the repeat check, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U8b2b — Repeat, finish on feedback, measure, Known Issues (+7 more)

### Community 172 - "test_feedback_format_breakdown.py"
Cohesion: 0.16
Nodes (33): interview(), old_result(), owner(), parts_reply(), fixture, AF3 step 6 end to end: after the score is stored, each typed thread with an…, A completed mixed interview of COUNT questions whose types follow the app's own…, run() (+25 more)

### Community 173 - "RetryPolicy"
Cohesion: 0.03
Nodes (72): Attempted, _Call, _OutOfTime, BaseException, Logger, T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync…, The same rules for an async attempt; waits are awaited, so the event loop stays… (+64 more)

### Community 174 - "Implementation: U4 Prompt Registry"
Cohesion: 0.13
Nodes (14): 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U4 Prompt Registry, Known Issues, Links (+6 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "scrub_contacts"
Cohesion: 0.24
Nodes (13): _phone_or_keep(), The text with email addresses and phone numbers replaced by placeholders;…, scrub_contacts(), Match, parametrize, scrub_contacts: email addresses and phone numbers removed before the résumé…, test_a_plain_email_is_removed(), test_an_email_with_plus_dots_and_subdomains_is_removed() (+5 more)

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
Nodes (58): AbstractContextManager, Any, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,…, Run `task` once per item as one Langfuse experiment run (a dataset run the UI… (+50 more)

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
Cohesion: 0.12
Nodes (16): 7. Live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U8c1 — Turn-taking and timing, Known Issues (+8 more)

### Community 185 - "profile_service.py"
Cohesion: 0.11
Nodes (34): The résumé upload, in separate steps: read -> scrub -> extract (LLM) -> parse…, build_file(), The case as the file a candidate would upload. Hidden lines are white (PDF) or…, make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), _clean(), Exception (+26 more)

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

### Community 190 - "test_speech_contracts.py"
Cohesion: 0.09
Nodes (22): Protocol, `audio` is a whole recording in a container the vendor detects itself (WebM,…, Transcriber, BaseModel, Protocol, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip., SpeechSynthesizer (+14 more)

### Community 191 - "test_write.py"
Cohesion: 0.31
Nodes (16): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried() (+8 more)

### Community 193 - "Implementation Plan: Live call in the interview room's UI"
Cohesion: 0.13
Nodes (14): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Live call in the interview room's UI, Implementation Steps, Overview, Plan Review (+6 more)

### Community 203 - "Feature: U8c2 — Barge-in"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c2 — Barge-in, Goal, Non-Functional, Out of Scope (+4 more)

### Community 207 - "Implementation Plan: U5n — Make the notes help"
Cohesion: 0.17
Nodes (11): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5n — Make the notes help, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 210 - "Implementation: U8b2a — The agent runs a saved interview"
Cohesion: 0.13
Nodes (14): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U8b2a — The agent runs a saved interview, Known Issues, Links, Open Questions (+6 more)

### Community 212 - "Implementation: U8b1 — Live token route"
Cohesion: 0.17
Nodes (11): Baseline Failures, Commit message suggestion, Implementation: U8b1 — Live token route, Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 220 - "Feature: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.18
Nodes (10): Blockers, Constraints, Decided in grilling (2026-12-08, the maintainer), Edge Cases, Feature: U8b2b — Repeat, finish on feedback, measure, Goal, Out of Scope, Problem (+2 more)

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
Cohesion: 0.06
Nodes (33): auth_header(), _header(), Bearer header for a user; pass role to mint a token whose role claim differs…, answer(), _answer(), live_token(), _live_token(), parse_sse() (+25 more)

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

### Community 244 - "Turn"
Cohesion: 0.20
Nodes (7): Call, _int(), NamedTuple, One `llm_call` line, with the size the context builder estimated for its input…, One HTTP request that touched an interview: the start, or one answer., Turn, decide()

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "test_live_turn_service.py"
Cohesion: 0.02
Nodes (180): AgentSessionUsage, InterviewCall, Played, Clock, NamedTuple, Protocol, VoiceEvent, The opening line, then the question as saved. Both can be spoken over; only… (+172 more)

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

### Community 251 - "Implementation Plan: AF0 — Spike: marking format parts"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AF0 — Spike: marking format parts, Overview, Plan Review, Project Rules Applied (+4 more)

### Community 252 - "Feature: U8f — Live call screen"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8f — Live call screen, Functional, Goal, Non-Functional (+6 more)

### Community 253 - "test_prompt_sync.py"
Cohesion: 0.19
Nodes (17): main(), parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing(), test_check_exits_non_zero_on_edited_text_naming_route_and_version_and_writes_nothing() (+9 more)

### Community 255 - "test_layers.py"
Cohesion: 0.06
Nodes (55): ast, 5. What can go wrong, 6. Try it yourself, Testing Strategy, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong (+47 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "Feature: U8c1 — Turn-taking and timing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c1 — Turn-taking and timing, Functional, Goal, Non-Functional (+5 more)

### Community 258 - "plan_questions"
Cohesion: 0.10
Nodes (29): plan_questions(), UUID, One entry per main question. Shuffled blocks that hold every allowed type once…, 1. The plan helper, Baseline Failures, Changes Made, Current Step, Debug Log (+21 more)

### Community 259 - "test_stream_turn.py"
Cohesion: 0.13
Nodes (36): InterviewerFailedError, Exception, The turn could not produce a question: the decide or the write failed (or the…, What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, FakeStream, NamedTuple, A scripted streamed reply: these chunks (each after `delay` seconds), then… (+28 more)

### Community 260 - "PromptRegistry"
Cohesion: 0.08
Nodes (23): placeholders(), PromptRegistry, Path, Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, _read(), PromptSource, Skills Consulted (+15 more)

### Community 261 - "Implementation Plan: Interview Room (backend)"
Cohesion: 0.20
Nodes (9): Approaches Considered, Blockers & Resolutions, Implementation Plan: Interview Room (backend), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Testing Strategy (+1 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "hint_for"
Cohesion: 0.20
Nodes (10): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the…, reason_codes(), test_a_rate_limit_hint_says_it_is_not_a_quality_problem(), test_every_other_failure_has_a_hint() (+2 more)

### Community 264 - "feedback_score_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 265 - "Implementation: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Interview History List (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 266 - "Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.06
Nodes (33): Each active note's roles and levels, by note key: who can be given it (the eval…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding (+25 more)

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

### Community 293 - "5. What can go wrong"
Cohesion: 0.10
Nodes (19): 5. What can go wrong, test_a_blank_answer_submits_nothing_and_the_agent_keeps_listening(), test_a_speech_error_is_the_outage_path_even_when_the_line_cannot_be_spoken(), test_a_turn_that_never_finishes_is_given_up_on_after_the_drain_time(), test_an_outage_speaks_the_fixed_line_then_leaves(), test_leaving_after_submitting_lets_the_turn_finish_and_says_nothing_after(), test_leaving_drops_gathered_speech_and_nothing_is_submitted(), test_leaving_ends_the_job_so_a_rejoin_does_not_find_a_silent_interviewer_in_the_room() (+11 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "5. What can go wrong"
Cohesion: 0.25
Nodes (9): 5. What can go wrong, parametrize, test_a_long_question_names_its_index_never_its_text(), test_a_mixed_list_is_422(), test_a_wrong_type_is_422(), test_an_extra_field_is_422(), test_eleven_questions_are_422_and_ten_are_201(), test_more_than_fifty_raw_items_are_422() (+1 more)

### Community 296 - "summarize_job_description"
Cohesion: 0.08
Nodes (34): ChatModel, NamedTuple, What one summary call gave: the usable summary (None when it can't replace the…, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), SummaryOutcome, 9 -> 10. Stop: user-run comparison evals, Check results (+26 more)

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.06
Nodes (27): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+19 more)

### Community 298 - "parse_profile_reply"
Cohesion: 0.29
Nodes (16): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, parametrize, parse_profile_reply: the model's JSON -> a capped, cleaned CandidateProfile, or…, reply(), test_a_fenced_reply_is_read(), test_a_reply_outside_the_schema_is_invalid(), test_a_reply_that_is_not_one_json_object_is_invalid() (+8 more)

### Community 299 - "Learn: a ticket into one LiveKit room (U8b1 live token route)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: a ticket into one LiveKit room (U8b1 live token route)

### Community 300 - "interviewer_v6.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 301 - "interviewer_v6_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 302 - "interviewer_v7.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 303 - "FeedbackSettings"
Cohesion: 0.14
Nodes (22): check(), One line per routed version that is not in Langfuse or whose text there differs…, FeedbackSettings, End-of-interview feedback: a score call, then a write call, under one budget…, os, Opt-in drift test (U4 AC11): every routed prompt version in Langfuse has the…, test_every_routed_version_in_langfuse_matches_its_repo_file(), env() (+14 more)

### Community 304 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+6 more)

### Community 305 - "Implementation: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U5n — Make the notes help, Links (+6 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.11
Nodes (33): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, TranscriptionResult, Affected Files & Patterns, anyio_backend(), _Broken, code_of(), fixture (+25 more)

### Community 309 - "test_question_types.py"
Cohesion: 0.09
Nodes (40): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+32 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "build_context_manager"
Cohesion: 0.05
Nodes (54): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, PromptStore, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built…, The route's last good Langfuse text, else its routed repo version. Never does… (+46 more)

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

### Community 316 - "Slices in detail"
Cohesion: 0.12
Nodes (15): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, Slices in detail, The rules for this path (+7 more)

### Community 317 - "main.py"
Cohesion: 0.05
Nodes (59): AiSettings, LangfuseSettings, LlmSettings, PromptsSettings, field_validator, model_validator, Path, Self (+51 more)

### Community 318 - "interviews_model_schemas.py"
Cohesion: 0.36
Nodes (7): ModelEvidence, ModelFormatParts, ModelPartMark, ModelQuestionScore, BaseModel, What the model is asked to fill on the LangChain layer's structured calls…, The format-parts call's reply (format_parts_v1): every part of the question's…

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "test_generation_eval.py"
Cohesion: 0.12
Nodes (33): Read your filled-in sheet, print how often each arm ranked first, then post…, run_ranking(), Test Cases, arm_of(), fill(), generated(), posted(), parametrize (+25 more)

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
Cohesion: 0.13
Nodes (24): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+16 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "Learn: Format breakdown in feedback (AF3)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Format breakdown in feedback (AF3)

### Community 330 - "Feature: C2 — Custom Interviewer page"
Cohesion: 0.18
Nodes (10): Blockers, Constraints, Edge Cases, Feature: C2 — Custom Interviewer page, Goal, Out of Scope, Problem, Project Conventions (+2 more)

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
Cohesion: 0.10
Nodes (38): EmbeddingKind, EmbeddingSizeError, StrEnum, The embedding contract features code against, separate from the chat model. An…, A vector of another length than configured. Vectors of different sizes can't be…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, hashlib, langchain_core_embeddings (+30 more)

### Community 336 - "test_keyterms.py"
Cohesion: 0.47
Nodes (5): parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text()

### Community 337 - "interviews_schema.py"
Cohesion: 0.04
Nodes (104): alias, MessageKind, Transcript item kinds: a question comes from interview_questions, the other two…, The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent, answer_out(), AnswerController, _error_event() (+96 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Implementation Plan: C2 — Custom Interviewer page"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: C2 — Custom Interviewer page, Overview, Plan Review, Project Rules Applied (+4 more)

### Community 341 - "Implementation Plan: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Learning Log (`learnings.md`), Overview, Project Rules Applied, Ready to Implement (+3 more)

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
Nodes (35): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Goals and edge cases (stand-in for the spec), Implementation Plan: Three New Interview Roles (designer, qa, devops), Overview, Project Rules Applied, Skills Consulted (+27 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "GoogleEmbedder"
Cohesion: 0.03
Nodes (74): Embedder, EmbeddingResult, BaseModel, Protocol, GoogleEmbedder, BaseTransport, The top-k eligible notes for one query vector that clear the threshold, most…, 8a: Knowledge-base RAG for the question writer (+66 more)

### Community 369 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 370 - "ErrorResponse"
Cohesion: 0.04
Nodes (48): ErrorResponse, BaseModel, Project Conventions, Project Conventions, Acceptance Criteria, Blockers, Constraints, Edge Cases (+40 more)

### Community 371 - "Interview Modes Roadmap (Cuewise)"
Cohesion: 0.22
Nodes (8): After the MVP, Build order, Interview Modes Roadmap (Cuewise), P1: Time cap, P2: Follow-ups in custom interviews, Phases, Progress, The rules for this path

### Community 372 - "Implementation Plan: U8b1 — Live token route"
Cohesion: 0.12
Nodes (16): get_synthesizer(), Built once at startup (app lifespan); None when no Deepgram key is configured…, get_voice_controller(), get_voice_service(), Depends, Affected Files & Patterns, Approaches Considered, Blockers & Resolutions (+8 more)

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

### Community 380 - "5. What can go wrong"
Cohesion: 0.12
Nodes (16): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+8 more)

### Community 381 - "test_get_interview.py"
Cohesion: 0.12
Nodes (8): Findings, fixture, parametrize, An owner with one started 3-question interview; returns (owner, POST response…, started(), test_detail_returns_the_minutes_or_null(), test_interview_routes_document_error_responses(), test_minutes_are_listed_and_a_count_interview_has_none()

### Community 382 - "Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.10
Nodes (18): Approaches Considered, Blockers & Resolutions, Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+10 more)

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "._provider_call"
Cohesion: 0.39
Nodes (4): Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 385 - "Learn: the live call screen (U8f)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 386 - "neutralize_app_tags"
Cohesion: 0.04
Nodes (58): is_typed(), AF2: an interview of typed questions is scored by type (rubric v2); no…, The rubric these threads are scored with, stored on the feedback row., The labelled text the write call is asked for (the parser reads it back…, rubric_version(), BaseModel, T, At most two attempts; a retry only for a reply that came back but broke the… (+50 more)

### Community 387 - "test_topic_order_routing.py"
Cohesion: 0.21
Nodes (15): 5. What can go wrong, inputs(), parametrize, The U5d topic-order interviewer prompts (v11 for a job description, v12 for a…, system_text(), test_a_pinned_plain_version_is_what_a_job_description_only_interview_sends(), test_a_pinned_profile_version_is_what_a_resume_interview_sends_with_or_without_a_job_description(), test_each_new_prompt_changes_only_the_topic_rules_of_its_parent() (+7 more)

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "test_rubric_v2.py"
Cohesion: 0.09
Nodes (36): LevelGroup, Reactions are warmer for people early in their career and briefer for…, The feedback rubric file: ground truth for every score, versioned like a prompt., Rubric, load_rubric(), load_typed_rubric(), Path, Read and validate a feedback rubric file; a bad one fails loudly at startup. (+28 more)

### Community 391 - "test_live_caller.py"
Cohesion: 0.16
Nodes (12): Result, run_scenario(), _Agent, _Mic, The parts of the scripted caller (live_caller.py) that need no room: the WAV…, Stands in for the microphone: nothing is played or waited for, only counted., Speaks (is loud) once the mic has said `after` clips., test_an_agent_that_never_answers_has_no_delay() (+4 more)

### Community 393 - "test_streamed_reply.py"
Cohesion: 0.12
Nodes (26): parse_streamed_reply(), interviewer_v5's finished question text, checked like a v4 reply. It was…, interviewer_v5's `CATEGORY: <value>` first line (next-question mode), read…, split_header(), read(), One streamed-turn event as the dict sse-starlette encodes: the event name, and…, The controller's events as SSE frames. Closing this (a client that left) closes…, sse_frame() (+18 more)

### Community 394 - "LLMResult"
Cohesion: 0.03
Nodes (175): anyio, _finish_reason(), AIMessage, BaseChatModel, The LangChain call layer's public face (U3a): the `ChatModel` type services are…, _result(), LLMResult, The LLM contract every feature codes against: message/result types and typed… (+167 more)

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
Cohesion: 0.14
Nodes (13): AF1 baselines (question types, v17-v19), AF2 baselines (rubric v2, follow-up gaps per type), AF3 baselines (format breakdown, format_parts_v1 on a larger set), Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1) (+5 more)

### Community 400 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.06
Nodes (30): ProviderConfig, BaseModel, One listed provider, resolved from its vendor settings., Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure (+22 more)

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
Cohesion: 0.03
Nodes (108): Response, log_switch(), Logger, One event per hand-over: provider names and the error class only, never text., attempt(), invoke(), LLMBadResponseError, LLMError (+100 more)

### Community 407 - "Feature: AF2 — Rubric v2 and follow-up gaps per type"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Feature: AF2 — Rubric v2 and follow-up gaps per type, Goal, Out of Scope, Problem (+4 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 410 - "follow_up_decision_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 412 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.20
Nodes (9): Architecture & Design, Goals (standing in for the spec), Implementation Plan: Split interviews_dependencies.py by responsibility, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 415 - "test_agent_livekit.py"
Cohesion: 0.03
Nodes (99): AgentSession, attach_events(), on_close(), on_error(), on_participant_left(), spawn(), count_turn_detector_failures(), JobRoom (+91 more)

### Community 417 - "llm"
Cohesion: 0.04
Nodes (95): complete_chat(), complete_structured(), Any, ChatModel, Runnable, T, TraceLabels, `prompt | model.with_structured_output(schema)` (Gemini's native JSON schema).… (+87 more)

### Community 419 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.17
Nodes (11): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+3 more)

### Community 420 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 421 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 422 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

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
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+7 more)

### Community 429 - "WindowLedger"
Cohesion: 0.05
Nodes (59): Task, A main-question write that carries the interview's own data: reference notes…, How many notes and whether the profile went into this write (numbers only, for…, WindowLedger, WithInterviewData, Data, What an interviewer write carries beyond the job description; it picks the…, build_messages() (+51 more)

### Community 431 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 432 - "JobRole"
Cohesion: 0.05
Nodes (101): prompt_registry(), The app's registry, loaded once per process., InterviewType, JobRole, Level, FeedbackEvalSetup, ExtraSetupFields, Gap (+93 more)

### Community 434 - "Learn: the interviewer agent that runs a saved interview (U8b2a)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: the interviewer agent that runs a saved interview (U8b2a), Start the worker

### Community 436 - "PageParams"
Cohesion: 0.06
Nodes (47): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, total() (+39 more)

### Community 438 - "build_usage_report"
Cohesion: 0.07
Nodes (35): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, Affected Files & Patterns, Blockers & Resolutions (+27 more)

### Community 439 - "test_guards.py"
Cohesion: 0.13
Nodes (20): CurrentUserDep, admin_role(), _assert_401(), authenticated(), parametrize, read_and_read_self(), test_bad_tokens_are_token_invalid(), test_expired_token_is_token_expired() (+12 more)

### Community 440 - "test_context_controller.py"
Cohesion: 0.28
Nodes (12): candidate_messages(), noted(), fixture, run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer() (+4 more)

### Community 441 - "Learn: custom interviews in the backend (C1)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: custom interviews in the backend (C1)

### Community 442 - "Feature: AF1 — Question types and the planned mix"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Edge Cases, Feature: AF1 — Question types and the planned mix, Functional, Goal (+6 more)

### Community 443 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal, Known limits (+7 more)

### Community 444 - "AF3 (format breakdown in feedback) vs. the AF0 bars and the baselines"
Cohesion: 0.20
Nodes (9): AF3 (format breakdown in feedback) vs. the AF0 bars and the baselines, Cost and time, Decision, Per type (agreement on required parts), Regression: AF0's 30 cases alone (`--cases af0`), Regression: feedback, Runs (the first attempt, 2026-12-16, is kept as history), The bars (44 cases, the worst of the repeats decides) (+1 more)

### Community 447 - "Implementation: U8c2 — Barge-in"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8c2 — Barge-in, Known Issues (+8 more)

### Community 449 - "format_parts_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 450 - "Learn: time-based interviews (T1)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: time-based interviews (T1)

### Community 453 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

### Community 454 - "Learn: the Custom Interviewer page (C2)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 455 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+5 more)

### Community 457 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 458 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.15
Nodes (11): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+3 more)

### Community 459 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.18
Nodes (15): Baseline Failures, Baseline Failures, Baseline Failures, Baseline Failures, Testing Strategy, Baseline Failures, Test Results, Testing Strategy (+7 more)

### Community 460 - "test_llm_fixture.py"
Cohesion: 0.33
Nodes (9): _ask(), parametrize, The `llm` fixture (U3b1): the chat model the app gets serves every task,…, _streamed(), test_a_scripted_error_reaches_the_chat_model_caller_unchanged(), test_one_write_script_serves_blocking_and_streamed_calls_in_order(), test_the_chat_model_routes_by_system_prompt(), test_the_summary_goes_to_its_own_chat_fake() (+1 more)

### Community 461 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 466 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 467 - "Call"
Cohesion: 0.24
Nodes (6): RemoteParticipant, Call, listen(), Self, One interview: started through the API, joined as its owner, with a microphone…, Track

### Community 468 - "C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline"
Cohesion: 0.29
Nodes (6): C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline, Decision, Failures, Scores, The new cases, What this shows

### Community 470 - "Clip"
Cohesion: 0.22
Nodes (8): Clip, The PCM of an Aura `linear16` WAV. Parsed by hand: a streamed WAV may carry a…, read_wav(), parametrize, A WAV header the way a streamed response writes it (an unknown data length)…, test_read_wav_refuses_what_it_cannot_play(), test_read_wav_takes_the_audio_even_when_the_declared_length_is_wrong(), wav()

### Community 471 - "feedback_score_v3.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 472 - "feedback_write_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 474 - "Settings"
Cohesion: 0.06
Nodes (41): App, database and auth settings. Every other group lives with its owner: the AI…, Settings, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Settings refactor (grouped, owned by their users), Overview (+33 more)

### Community 475 - "pytest"
Cohesion: 0.06
Nodes (19): pytest, _model(), AIMessageChunk, Opt-in spike (U3b1 FR1): how the real Gemini chat model streams through…, _stream(), test_stream_usage_and_finish_reason_match_a_blocking_call(), test_tiny_timeout_fails_before_the_first_chunk(), test_whether_the_timeout_bounds_the_whole_stream() (+11 more)

### Community 478 - "Implementation Plan: AF3 — Format breakdown in feedback"
Cohesion: 0.17
Nodes (11): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AF3 — Format breakdown in feedback, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 479 - "test_format_parts.py"
Cohesion: 0.47
Nodes (9): outcomes(), The format-parts call (AF0 step 6): one question, its type and the answer in;…, run(), story_reply(), test_a_transport_error_gives_no_result_and_returns_the_error(), test_a_valid_reply_gives_the_marked_parts_and_its_usage(), test_an_invalid_first_reply_is_retried_once_and_the_second_is_used(), test_no_answer_or_quote_text_reaches_the_logs() (+1 more)

### Community 480 - "Learn: rubric v2 and follow-up gaps per question type (AF2)"
Cohesion: 0.12
Nodes (14): AF2 (rubric v2 and follow-up gaps per type) vs. the baselines, Case sets, Failures, How the runs were made, Per-call token change, Scores, What this shows, 1. Why it exists (+6 more)

### Community 481 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 482 - "AgentAudio"
Cohesion: 0.22
Nodes (3): AgentAudio, What the agent's audio track did: when it was loud and for how long. Pure, so…, test_agent_audio_counts_only_loud_frames()

### Community 484 - "question_count_for_minutes"
Cohesion: 0.27
Nodes (8): question_count_for_minutes(), Main questions that fit `minutes` at `rate` minutes each (a main question and…, Deviations from Plan, test_an_item_has_only_the_table_fields(), parametrize, test_count_has_a_floor_of_one(), test_count_is_capped_at_the_maximum(), test_default_rate_maps_minutes_to_main_questions()

### Community 486 - "Mic"
Cohesion: 0.38
Nodes (3): Mic, A microphone that never goes silent on the wire: waiting is done by feeding…, Feed silence until `done()` or `timeout` seconds; True when `done()` came first.

### Community 487 - "QuestionKind"
Cohesion: 0.14
Nodes (32): build_threads(), FeedbackThread, One main question with its follow-ups and every answer: what one set of scores…, Stored rows as plain values, one thread per main question in interview order (a…, ThreadTurn, QuestionKind, A main question opens a thread; a follow-up digs into the latest answer of that…, build() (+24 more)

### Community 488 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open, Learn: Splitting the interviews dependency wiring

### Community 489 - "questions"
Cohesion: 0.20
Nodes (10): 4. How it works, Implementation Steps, Acceptance Criteria, Functional, Non-Functional, Requirements, Test Cases, C2: Custom Interviewer page (+2 more)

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

### Community 507 - "Interviewer"
Cohesion: 0.03
Nodes (109): Interviewer, ChatModel, UUID, The same turn as `answer_turn` (same decide, limits and fallbacks), telling the…, The interview's first question; raises `InterviewerFailedError` when none could…, ActionKnown, Delta, PhaseChanged (+101 more)

### Community 508 - "RecordingClient"
Cohesion: 0.22
Nodes (3): Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, recording(), RecordingClient

### Community 509 - "experiments"
Cohesion: 0.33
Nodes (6): case(), experiments(), fixture, A write or stream run writes AF1's type sheets next to `--sheet` (default…, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…, type_sheet_dir()

### Community 514 - "test_format_parts_answers.py"
Cohesion: 0.60
Nodes (5): AF3 step 2: the marking call reads every answer of a thread and obeys a time…, reply(), run(), test_every_answer_of_the_thread_is_inside_the_answer_block_of_the_prompt(), test_the_budget_bounds_the_call_below_the_default_cap()

### Community 516 - "sortable"
Cohesion: 0.40
Nodes (5): fixture, Five sessions stored directly (oldest first), with values that sort differently…, One interview of each status, started in this order: completed, then abandoned,…, sortable(), three_statuses()

## Knowledge Gaps
- **2336 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+2331 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4607 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **67 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `FakeEmbedder`, `test_stream_turn.py`, `Implementation Plan: Interview Room (backend)`, `Completed Steps`, `LLMResult`, `User`, `Feature: U3b1 Interview calls on LangChain`, `ChatTrace`, `Implementation Steps`, `interviews_evals.py`, `AppError`, `llm`, `interviews_constants.py`, `FakeChatModel`, `QuestionType`, `summarize_job_description`, `Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)`, `RetryPolicy`, `test_speech.py`, `test_gateway.py`, `test_speech_contracts.py`, `test_retrieval_service.py`, `Implementation Plan: Langfuse Tracing`, `tests/conftest.py`, `EmbeddingKind`, `interviews_feedback_service.py`, `FakeProvider`, `build_chat_model`, `Cuewise BE — Project Instructions`, `test_knowledge_ingest.py`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `Feature: Langfuse Tracing`, `GoogleEmbedder`, `interviews_knowledge_utils.py`, `interviews_rag_evals.py`, `Interviewer`, `Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `test_layers.py`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Why does `Tracer` connect `Tracer` to `experiments`, `FakeEmbedder`, `PromptRegistry`, `test_ranking_verdict.py`, `profile_evals.py`, `test_summary_evals.py`, `LLMResult`, `interviews_shared_dependencies.py`, `ChatTrace`, `LLMError`, `5. What can go wrong`, `test_feedback_endpoint.py`, `interviews_evals.py`, `interviews_constants.py`, `TracerHandle`, `llm`, `errored`, `FakeChatModel`, `summarize_job_description`, `RetryPolicy`, `ChatMessage`, `decision`, `logging.py`, `Any`, `build_context_manager`, `test_feedback_turn.py`, `main.py`, `test_write.py`, `test_format_parts_evals.py`, `test_retrieval_service.py`, `test_generation_eval.py`, `test_decide.py`, `test_feedback_evals.py`, `interviews_feedback_service.py`, `FakeProvider`, `CandidateProfile`, `test_prompt_store.py`, `build_chat_model`, `pytest`, `test_feedback_mark.py`, `InterviewQuestion`, `interviews_knowledge_utils.py`, `test_live_turn_service.py`, `interviews_rag_evals.py`, `test_retrieval_eval.py`, `RecordingClient`, `test_prompt_sync.py`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Why does `User` connect `User` to `ProfileService`, `Completed Steps`, `interviews_shared_dependencies.py`, `uuid`, `Feature: Layered Modules (route -> controller -> service -> repository)`, `require_permissions`, `interviews_constants.py`, `errors.py`, `PageParams`, `Any`, `profile_service.py`, `interviews_feedback.py`, `Permission`, `test_job_url_utils.py`, `tests/conftest.py`, `interviews_feedback_service.py`, `interviews_schema.py`, `interviews_live_service.py`, `test_create_interview.py`, `InterviewQuestion`, `interviews_knowledge_utils.py`, `Interviewer`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Are the 36 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `Implementation Steps`) actually correct?**
  _`FakeChatModel` has 36 INFERRED edges - model-reasoned connections that need verification._
- **Are the 59 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 59 INFERRED edges - model-reasoned connections that need verification._
- **Are the 109 inferred relationships involving `QuestionType` (e.g. with `FeedbackThread` and `StoredQuestion`) actually correct?**
  _`QuestionType` has 109 INFERRED edges - model-reasoned connections that need verification._
- **Are the 68 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 68 INFERRED edges - model-reasoned connections that need verification._
# Graph Report - cuewise-be  (2026-12-11)

## Corpus Check
- 710 files · ~750,569 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 14 file(s) not represented in the graph (top: .jsonl 5, (none) 4, .example 1)

## Summary
- 10069 nodes · 27529 edges · 472 communities (395 shown, 77 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 5616 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `0cd1fa8f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- test_retry.py
- test_generation_arms.py
- test_interview_report.py
- test_ranking_verdict.py
- errors.py
- WithInterviewData
- interviews_job_url_service.py
- Tracer
- test_summary_evals.py
- ContextManager
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- interviews_rag_evals.py
- test_deepgram.py
- test_interviews_config.py
- test_interview_report_formats.py
- test_safe_fetch.py
- interviews_answer_service.py
- DeepgramSynthesizer
- cuewise-be
- PageParams
- 5. What can go wrong
- test_feedback_endpoint.py
- interviews_feedback.py
- decode_token
- interviews_evals.py
- test_profile_context.py
- interviews_feedback_service.py
- FakeChatModel
- Feature: Settings refactor (grouped, owned by their users)
- Completed Steps
- test_profile_eval_metrics.py
- retrieval_run_scores
- interviews_knowledge_utils.py
- interviews_live_service.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- live_caller.py
- Blind ranking
- llm
- test_transcribe.py
- test_config.py
- FollowUpAction
- get_logger
- build_embedder
- test_context_strategies.py
- .finish_answer
- fake_reply
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- test_context.py
- test_rag_evals.py
- test_live_turn_service.py
- build_chat_model
- Rules
- prompts_sync.py
- test_feedback_contract.py
- FakeEmbedder
- User
- test_profile_routes.py
- test_retrieval_case_set.py
- test_live_summary.py
- auth_dependencies.py
- test_job_url_utils.py
- html_target
- test_chat_stream.py
- test_live_token.py
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- InterviewerInputs
- scrub_contacts
- get_current_user
- build_context_manager
- test_profile_read_resume.py
- FakeProvider
- failed
- topic_order_verdicts
- test_follow_ups.py
- profile_dependencies.py
- Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_agent_call.py
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- Cuewise BE — Project Instructions
- test_settings_base.py
- Langfuse Observability
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- load_registry
- InterviewCall
- interviews_job_url_dependencies.py
- Implementation Plan: Context Management for the Interview LLM Calls
- clean_profile
- typing
- decision
- test_create_interview.py
- Feature: Langfuse Tracing
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- test_tracing.py
- test_answer_stream.py
- InvalidReplyError
- Langfuse
- Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- ReferenceNote
- Project
- The fundamentals
- Langfuse Implementation Notes
- test_stream_turn.py
- test_eval_runs.py
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- KnowledgeRepository
- profile_service.py
- summarize_job_description
- interviews_report_render.py
- Implementation: Settings refactor (grouped, owned by their users)
- Langfuse Dataset Construction
- Langfuse v4 project migration
- split_wait_phrase
- interviews_context.py
- Judge Calibration
- profile_resume_utils.py
- test_feedback_turn.py
- Blind ranking
- test_request_context.py
- Prompt Engineering
- interviews_feedback_controller.py
- Langfuse Implementation Notes
- QuestionTurn
- interviews_knowledge_ingest.py
- check_prompts
- Implementation: T1 — Time-based interviews
- Langfuse v4 project migration
- Judge Calibration
- Feature: SSE Streaming of the Interview Turn (Slice 4)
- Role
- Prompt Engineering
- Implementation: Résumé-aware interview (Slice 8d)
- interviews_retrieve.py
- Implementation: Agentic Workflow v2
- Implementation: U8a — LiveKit spike
- test_start_reference_notes.py
- test_feedback_evals.py
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- test_stream_answer.py
- interviews_job_url_utils.py
- test_chat_contract.py
- Implementation Plan: U8c3 — Fallback to the old voice flow
- Feature: U8c3 — Fallback to the old voice flow
- main.py
- test_transcript.py
- Implementation: LLM as the Interviewer (it asks the questions)
- exception_handlers.py
- Learn: Résumé-aware interview (Slice 8d)
- Learn: Knowledge-base RAG for the question writer (Slice 8a)
- build_usage_report
- test_reply_contract.py
- profile_reply.py
- FakeSpeaker
- Blind ranking
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- Feature: U1 structlog (structured JSON logs)
- Implementation: Follow-up Questions (decide / write split)
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- main
- Implementation: U3b1 Interview calls on LangChain
- Implementation: Langfuse Tracing
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: U8c1 — Turn-taking and timing
- test_prompt_sync.py
- Role
- test_turn_budget.py
- Platform and DevOps practice
- profile_evals.py
- Implementation: Context Management for the Interview LLM Calls
- ProfileService
- users_utils.py
- test_evals.py
- Feature: U8c2 — Barge-in
- How to evaluate an AI feature: from the command to the fix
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
- test_context_controller.py
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- Implementation Plan: U8b2a — The agent runs a saved interview
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- test_turn_unavailable.py
- Implementation: Split interviews_dependencies.py by responsibility
- Feature: U5n — Make the notes help
- Implementation: U4 Prompt Registry
- test_note_rubric_warnings.py
- Feature: AI module restructure (`app/ai/` by capability)
- test_layers.py
- Feature: Job URL (Slice 8b)
- Feature: U8b2a — The agent runs a saved interview
- interviews_schema.py
- prompt_registry
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- test_realtime_livekit.py
- feedback_score_v1.md
- pytest
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- test_reference_note_context.py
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
- InterviewsRepository
- profile_route.py
- FakeSdk
- Implementation: Prompt Registry
- RecordingClient
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- Implementation: Three New Interview Roles (designer, qa, devops)
- Implementation: U8c2 — Barge-in
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- ReplyAttempts
- interviewer_v7_json.md
- test_write.py
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- test_streamed_reply.py
- Feature: U5d — Focus the questions
- Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)
- interviews_agent_call.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- test_generation_eval.py
- Feature: Langfuse experiments for the interviews evals
- Feature: LLM as the Interviewer (it asks the questions)
- audio_container
- Implementation: U1 structlog (structured JSON logs)
- Setup complete-behavioral-junior+resume
- test_start_with_profile.py
- Setup long-job-description-frontend-junior
- InterviewMessage
- ErrorResponse
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- run_decide
- Implementation Plan: Job URL (Slice 8b)
- .routes
- Setup neither-devops-mid
- Setup notes-designer-mid
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- RetryPolicy
- hints_of
- build_live_stt
- interviews_constants.py
- Learn: the fallback to the old voice flow (U8c3)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Learn: counting barge-in (a candidate cutting a question short)
- Setup strong-backend-mid
- GoogleEmbedder
- LLMResult
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- .validate
- Interview Modes Roadmap (Cuewise)
- Implementation Plan: U8b1 — Live token route
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- Langfuse CLI Reference
- interviewer_v10.md
- interviewer_v9.md
- LLMError
- Learn: Turn-taking and timing in a live voice interview (U8c1)
- test_get_interview.py
- tests/conftest.py
- U5n: notes per input case vs the notes-on baseline
- ._provider_call
- Learn: the live call screen (U8f)
- hint_for
- app_logs
- U5d: topic order per input case vs U5n's shipped prompts
- JobRole
- test_create_admin.py
- Implementation Plan: Langfuse Tracing
- Feature: Role-Based Access Control (single JWT)
- Implementation Plan: Split interviews_dependencies.py by responsibility
- uuid
- Learn: Job URL import and SSRF (Slice 8b)
- Feature: U8c1 — Turn-taking and timing
- Implementation Plan: UUID primary keys
- test_list_users.py
- U0 baselines
- test_answer_interview.py
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- Implementation Plan: U4 Prompt Registry
- Slices in detail
- interviewer_v13_json.md
- test_answer_llm.py
- interviews_service.py
- test_log_context.py
- Implementation: U8b2b — Repeat, finish on feedback, measure
- _Live
- ._next
- interviews_agent_main.py
- CandidateProfile
- Implementation: Eval runs in Langfuse (scores + datasets)
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- Learn: Résumé upload and the candidate profile (Slice 8c)
- test_profile_evals.py
- Learn: Splitting the interviews dependency wiring
- sheet_context
- _RoutedChatModel
- interviews/conftest.py
- StreamedTurn
- AI Engineering Upgrade Path (Cuewise)
- TranscriptionResult
- Embedder
- ChatTrace
- Implementation Plan: U5d — Focus the questions
- types.py
- Implementation Plan: Interview Room (backend)
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Learn: Adding interview roles (designer, qa, devops)
- Implementation Plan: Résumé-aware interview (Slice 8d)
- Langfuse CLI Reference
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)
- Learn: Prompt registry (one place for prompt versions and routing)
- Langfuse Prompt Migration
- test_chat_stream_live.py
- Langfuse Prompt Migration
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- livekit_protocol_room
- Feature: U3b1 Interview calls on LangChain
- test_job_description_summary.py
- RubricCriterion
- Langfuse
- test_me.py
- traces
- profile_extract_v1.md
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- Langfuse CI/CD
- Langfuse CI/CD
- 2. Langfuse Documentation
- Clock
- _make
- cuewise-be
- ._generate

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
- `Edge Cases` --references--> `get_chat_model()`  [INFERRED]
  docs/features/ai-module-restructure/spec.md → app/ai/ai_dependencies.py
- `6. Try it yourself` --references--> `get_tracer()`  [INFERRED]
  docs/features/split-interviews-dependencies/learnings.md → app/ai/ai_dependencies.py
- `Acceptance Criteria` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py
- `Functional` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py
- `Assumptions to verify (external system behaviour)` --references--> `run_name()`  [INFERRED]
  docs/features/langfuse-experiments/spec.md → app/ai/evals/evals_runs.py

## Import Cycles
- None detected.

## Communities (472 total, 77 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.06
Nodes (52): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, google_protobuf, google_rpc, StreamOutcome, _fake_stream() (+44 more)

### Community 1 - "test_retry.py"
Cohesion: 0.14
Nodes (42): anyio_lowlevel, parse_retry_after(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, 5. What can go wrong, anyio_backend(), Clock, fields(), make_policy() (+34 more)

### Community 2 - "test_generation_arms.py"
Cohesion: 0.10
Nodes (50): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, ProviderChatModel, `route` is one provider, or a function from the call's system prompt to the…, AlignedEmbedder, backend_notes(), notes_of(), fixture (+42 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.08
Nodes (79): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, render_text(), main(), UUID, add_session(), analysis(), answer() (+71 more)

### Community 4 - "test_ranking_verdict.py"
Cohesion: 0.11
Nodes (44): _check_verdict(), _group_verdict(), group_verdicts(), GroupVariety, GroupVerdict, _print_group_verdicts(), ranking_verdict(), RankingReport (+36 more)

### Community 5 - "errors.py"
Cohesion: 0.06
Nodes (61): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+53 more)

### Community 6 - "WithInterviewData"
Cohesion: 0.08
Nodes (26): A main-question write that carries the interview's own data: reference notes…, How many notes and whether the profile went into this write (numbers only, for…, WithInterviewData, Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: Prompt Registry, Overview (+18 more)

### Community 7 - "interviews_job_url_service.py"
Cohesion: 0.12
Nodes (33): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, JobTextFormat, Which clipboard copy the client sent: the HTML one when the browser has it (its… (+25 more)

### Community 8 - "Tracer"
Cohesion: 0.05
Nodes (44): Send what is still buffered, then stop the background exporter. Called once at…, Tracer, ChatModel, Architecture & Design, Decisions (grilled with the user), Deviations from the first version of this plan (found during /implement), Implementation Plan: Eval runs in Langfuse (scores + datasets), Overview (+36 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (49): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+41 more)

### Community 10 - "ContextManager"
Cohesion: 0.09
Nodes (48): get_chat_model(), get_tracer(), get_transcriber(), ChatModel, Request dependencies for the AI services every feature shares, built once at…, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); a disabled tracer when the lifespan…, Built once at startup (app lifespan); None when no Deepgram key is configured… (+40 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (37): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+29 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "interviews_rag_evals.py"
Cohesion: 0.04
Nodes (105): Local time, as the Langfuse list shows the run's start: the name and the…, run_stamp(), Each active note's roles and levels, by note key: who can be given it (the eval…, ArmInterview, ArmSummary, competencies_of(), distractor_outranks(), ExtraSetup (+97 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.11
Nodes (38): Review, anyio_backend(), audio(), listen_body(), make_synthesizer(), make_transcriber(), ok(), fixture (+30 more)

### Community 16 - "test_interviews_config.py"
Cohesion: 0.14
Nodes (20): os, fixture, `AiSettings` built from the env vars given, on top of a valid default provider;…, settings_with(), _settings(), env(), fixture, MonkeyPatch (+12 more)

### Community 17 - "test_interview_report_formats.py"
Cohesion: 0.17
Nodes (19): log_retrieval(), log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, Which reference notes an interview got at start: mode, count, scores, how many…, Implementation Steps, structlog, _call(), _context_build() (+11 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.09
Nodes (53): _decode(), FetchedPage, FetchError, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach…, Header charset, else a <meta> charset, else UTF-8; never raises (bad bytes…, Refused before connecting, or the network side failed (DNS, timeout,… (+45 more)

### Community 19 - "interviews_answer_service.py"
Cohesion: 0.05
Nodes (88): SessionNotInProgressError, log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, ActionKnown, Delta, PhaseChanged, NamedTuple, The turn's final action, sent only once nothing can change it (a follow-up only… (+80 more)

### Community 20 - "DeepgramSynthesizer"
Cohesion: 0.07
Nodes (38): _google_chat_model(), BaseChatModel, _DeepgramAdapter, T, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer(), build_transcriber(), Speech-to-text for voice answers; None without a key. Never traced: audio and… (+30 more)

### Community 26 - "PageParams"
Cohesion: 0.06
Nodes (50): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, InterviewListOut (+42 more)

### Community 27 - "5. What can go wrong"
Cohesion: 0.12
Nodes (20): 5. What can go wrong, fastapi_testclient, in_temp_dir(), fixture, MonkeyPatch, parametrize, Path, Server startup refuses an unknown or misspelled key in `.env`, naming it (spec… (+12 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.12
Nodes (54): 5. What can go wrong, 8. Check your understanding, fresh_limiter(), happy(), interview(), owner(), post(), fixture (+46 more)

### Community 29 - "interviews_feedback.py"
Cohesion: 0.10
Nodes (36): _check_lengths(), Evidence, FeedbackThread, _has_markup(), _normalized(), parse_score_reply(), BaseModel, NamedTuple (+28 more)

### Community 30 - "decode_token"
Cohesion: 0.12
Nodes (28): TokenExpiredError, TokenInvalidError, create_token(), decode_token(), Any, UUID, UUID, Implementation Steps (+20 more)

### Community 31 - "interviews_evals.py"
Cohesion: 0.05
Nodes (82): anyio_from_thread, parse_interviewer_reply(), _action_and_gap(), _add_usage(), _case_inputs(), CaseResult, Check, check_decision() (+74 more)

### Community 32 - "test_profile_context.py"
Cohesion: 0.09
Nodes (45): ContextReport, estimate_tokens(), _log(), Any, NamedTuple, How many oldest entries may be dropped; everything else is required., Task, manager() (+37 more)

### Community 33 - "interviews_feedback_service.py"
Cohesion: 0.10
Nodes (32): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, FeedbackWriteInputs, Plain values for the write call: the stored scores and evidence, never the…, Who wrote the feedback text: the write call, or the code's template when that… (+24 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.09
Nodes (57): 9. Still open, 5. What can go wrong, call(), chain(), anyio, BaseModel, parametrize, The provider chain (U3c step 1): `complete_chat`, `complete_structured` and… (+49 more)

### Community 35 - "Feature: Settings refactor (grouped, owned by their users)"
Cohesion: 0.07
Nodes (29): Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, SpeechSettings, SttSettings, TtsSettings, 1. Why it exists, 3. When to use it (+21 more)

### Community 36 - "Completed Steps"
Cohesion: 0.04
Nodes (65): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, _eligible(), EligibleChunk, NamedTuple, Active chunks scoped to this role (or every role) and this level. Role and…, The k eligible chunks embedded with `model` that are most similar to the query,…, The notes stored for this interview at start, rank order; none for interviews… (+57 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.09
Nodes (50): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+42 more)

### Community 38 - "retrieval_run_scores"
Cohesion: 0.09
Nodes (34): One retrieval case's outcome: the ranking by meaning and its metrics, the…, The run's averages, as the console prints them: an errored case counts as a…, retrieval_run_scores(), RetrievalRow, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions (+26 more)

### Community 39 - "interviews_knowledge_utils.py"
Cohesion: 0.07
Nodes (59): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, cosine_similarity(), _hash(), _listed() (+51 more)

### Community 40 - "interviews_live_service.py"
Cohesion: 0.08
Nodes (42): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_agent_dispatcher(), get_room_token_issuer(), get_synthesizer(), Request, Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when LiveKit is not configured or… (+34 more)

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

### Community 45 - "llm"
Cohesion: 0.03
Nodes (123): as_chain(), ChatChain, log_switch(), BaseChatModel, Logger, Ordered `(provider name, chat model)` pairs; the first is the primary., A bare chat model (tests, a single provider) is a chain of one., One event per hand-over: provider names and the error class only, never text. (+115 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.16
Nodes (18): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, sys, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development() (+10 more)

### Community 48 - "FollowUpAction"
Cohesion: 0.15
Nodes (30): parse_decision_reply(), The decide call suggests; the code still applies the follow-up cap and the time…, FollowUpAction, FollowUpGap, What the decide call may answer (a closed list: anything else is an invalid…, The one clear gap a follow-up targets. Closed, so the write call gets app data,…, Completed Steps, assert_redacted() (+22 more)

### Community 49 - "get_logger"
Cohesion: 0.07
Nodes (39): _default_request_id(), get_logger(), _merge_request_fields(), Any, Logger, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer (+31 more)

### Community 50 - "build_embedder"
Cohesion: 0.09
Nodes (24): build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+16 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.16
Nodes (38): 5. What can go wrong, decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap() (+30 more)

### Community 52 - ".finish_answer"
Cohesion: 0.05
Nodes (45): QuestionNotCurrentError, _check_question(), _normalized(), parse_streamed_reply(), interviewer_v5's finished question text, checked like a v4 reply. It was…, The rules every written question must pass, whatever format it came in., Save one whole turn in one commit: advance the session, the answer, the…, AnswerOut (+37 more)

### Community 53 - "fake_reply"
Cohesion: 0.10
Nodes (29): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, BaseCallbackHandler, _fake(), fake_reply(), An AIMessage shaped like Gemini's: usage in `usage_metadata` (None = the vendor…, extract(), no_retry_waits() (+21 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.18
Nodes (18): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+10 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.13
Nodes (39): 5. What can go wrong, Open Questions, fail(), error(), import_url(), _post(), long_posting(), page() (+31 more)

### Community 56 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal, Known limits (+7 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.09
Nodes (55): analyze_interview(), analyze_rollup(), _answer_growth(), _avg(), Bundle, _call_table(), Checks, bad_parent() (+47 more)

### Community 58 - "test_context.py"
Cohesion: 0.08
Nodes (36): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, Deviations from Plan, Inputs, manager(), NamedTuple, parametrize (+28 more)

### Community 59 - "test_rag_evals.py"
Cohesion: 0.10
Nodes (37): build_sheet(), filter_baseline(), Collection, Exception, UUID, _ranking(), _rating(), One block per setup with each arm's question set under a neutral label in a… (+29 more)

### Community 60 - "test_live_turn_service.py"
Cohesion: 0.07
Nodes (60): AgentServer, anyio_to_thread, build_server(), entrypoint(), Acknowledge, CallRefused, LiveTurnService, _Marks (+52 more)

### Community 61 - "build_chat_model"
Cohesion: 0.11
Nodes (25): LlmSettings, field_validator, model_validator, Path, Self, Build every group from the environment and `env_file` (`None`: the environment…, build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in… (+17 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.09
Nodes (31): PromptEntry, PromptRegistry, StrEnum, Status, PromptSource, check(), main(), promote() (+23 more)

### Community 64 - "test_feedback_contract.py"
Cohesion: 0.14
Nodes (36): assess_evidence(), compute_overall(), The pre-check, before any LLM call: enough main questions have a real answer to…, The mean of every criterion score of every main question, rounded half up to…, ChatModel, One case through the same pre-check, score call, write call and template…, run_feedback_case(), 6. Try it yourself (+28 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.10
Nodes (50): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, competencies() (+42 more)

### Community 66 - "User"
Cohesion: 0.05
Nodes (80): alias, AnswerControllerDep, Permission, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), User, AnswerController, UUID (+72 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.09
Nodes (58): case_set_problems(), _is_short_items(), What is wrong with the labelled set, one message each (empty = fine). With…, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls (+50 more)

### Community 69 - "test_live_summary.py"
Cohesion: 0.10
Nodes (49): _counts(), _left_out_reason(), lines_since(), LiveSummary, LiveUsage, main(), _models(), _ms() (+41 more)

### Community 70 - "auth_dependencies.py"
Cohesion: 0.09
Nodes (34): AuthController, Request -> service call, domain result -> response schema., get_controller(), get_service(), AuthRepository, login(), me(), post (+26 more)

### Community 71 - "test_job_url_utils.py"
Cohesion: 0.12
Nodes (36): extract_job_text(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, At most `limit` characters, cut at the last whitespace so no word is split;…, truncate_on_word(), jsonld(), page() (+28 more)

### Community 72 - "html_target"
Cohesion: 0.33
Nodes (6): html_target(), Path, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order., read_log_lines(), test_the_script_reads_the_rotated_log_before_the_current_one()

### Community 73 - "test_chat_stream.py"
Cohesion: 0.13
Nodes (32): 5. What can go wrong, 6. Try it yourself, Tests Pending, anyio_backend(), _ClosingStreamClient, fixture, `stream_chat`, the async stream helper of the LangChain call layer (U3b1 step…, The Gemini SDK's async client, streaming slowly and recording when its stream… (+24 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.07
Nodes (30): The vendor failed to build or sign a room token. The message is generic: the…, RoomTokenError, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+22 more)

### Community 75 - "test_speech.py"
Cohesion: 0.09
Nodes (22): answered(), assert_hidden(), code(), fixture, parametrize, GET /interviews/{id}/questions/{qid}/speech and /messages/{mid}/speech: the…, An owner with a started backend interview: (owner, session_id, first question)., The first question answered: (owner, session_id, q1, the reaction, q2). (+14 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "InterviewerInputs"
Cohesion: 0.08
Nodes (57): InterviewerInputs, Plain values for one interviewer or decide call., Decision, HeaderSplit, InterviewerReply, NamedTuple, Interviewer, apply_limits() (+49 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.24
Nodes (13): _phone_or_keep(), The text with email addresses and phone numbers replaced by placeholders;…, scrub_contacts(), Match, parametrize, scrub_contacts: email addresses and phone numbers removed before the résumé…, test_a_plain_email_is_removed(), test_an_email_with_plus_dots_and_subdomains_is_removed() (+5 more)

### Community 79 - "get_current_user"
Cohesion: 0.09
Nodes (22): get_current_user(), Depends, Route guard: the caller's DB role must be one of `roles`. Use for coarse gates…, require_roles(), check(), Create `email` as an admin, or promote it if it exists. Safe to run repeatedly., AuthServiceDep, bearer_scheme (+14 more)

### Community 80 - "build_context_manager"
Cohesion: 0.14
Nodes (27): ChatModel, UUID, At most two attempts. Only a reply that came back but broke the contract is…, write(), build_context_manager(), NamedTuple, The labels of one write call. A write whose prompt carries the candidate…, `prompts` maps a strategy name to a prompt version (the eval runner's --prompt,… (+19 more)

### Community 81 - "test_profile_read_resume.py"
Cohesion: 0.11
Nodes (39): _content(), _escape(), _fill(), Image, make_pdf(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, A PDF with one page per list. `encrypt` adds a standard security handler whose… (+31 more)

### Community 82 - "FakeProvider"
Cohesion: 0.13
Nodes (31): Reply, FakeProvider, long_case(), main(), noted(), reply(), run_case(), test_a_failed_check_is_scored_false_with_its_detail() (+23 more)

### Community 83 - "failed"
Cohesion: 0.16
Nodes (16): pause_for(), Seconds to wait between cases: what `--pause-seconds` asked for, else the…, Slice 6: Feedback and scoring, failed(), labelled(), parametrize, run_decide_case(), test_a_good_reply_passes_every_check() (+8 more)

### Community 84 - "topic_order_verdicts"
Cohesion: 0.06
Nodes (46): _arm_pins(), _pinned_context(), PinnedPrompts, ChatModel, Versions an arm pins on the stream route's variants; None leaves a variant on…, The versions an arm pins; None sends what the registry routes., U5d: which input cases keep the topic-order prompt, from the blind ranking of…, One interview's main questions through the streamed writer's text format (the… (+38 more)

### Community 85 - "test_follow_ups.py"
Cohesion: 0.25
Nodes (17): answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries(), test_a_failed_follow_up_write_ends_the_turn_and_saves_nothing() (+9 more)

### Community 86 - "profile_dependencies.py"
Cohesion: 0.12
Nodes (28): build_live_turn_service(), open_unit(), ChatModel, Builds the live turn service for the agent worker, with no FastAPI request…, LiveUnit, NamedTuple, What one call or turn works with, over one DB session; `close` ends that…, get_profile_clock() (+20 more)

### Community 87 - "Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.09
Nodes (19): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+11 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.06
Nodes (83): 5. What can go wrong, 5. What can go wrong, 7. What surprised me, Let every ready task run (a few loop turns), so a test sees the effect of the…, settle(), parametrize, `InterviewCall`: the live agent's rules, with fake ports and a hand-advanced…, The candidate's text reaches the call `after` seconds after the last question… (+75 more)

### Community 89 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+6 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.15
Nodes (29): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+21 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 93 - "test_settings_base.py"
Cohesion: 0.09
Nodes (41): check_env_file(), load_subgroups(), Any, BaseModel, Path, Self, Build the group from the environment and `env_file`; `None` reads the…, Every field of `model` that is a settings group, loaded from `env_file`, so a… (+33 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.10
Nodes (20): Baseline Failures, Known Issues, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan (+12 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.13
Nodes (36): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, _embed(), ingest_corpus(), IngestCounts, IngestError, Exception, NamedTuple (+28 more)

### Community 98 - "load_registry"
Cohesion: 0.13
Nodes (29): load_registry(), Path, _read(), _entry(), ok(), fixture, The JSON prompt registry: typed lookup and the guards that keep files, hashes,…, Write `<name>.md` files and a registry describing them; `overrides` patches… (+21 more)

### Community 99 - "InterviewCall"
Cohesion: 0.06
Nodes (41): InterviewCall, Played, NamedTuple, VoiceEvent, The opening line, then the question as saved. Both can be spoken over; only…, A final transcript of the candidate's speech (`speech_ended_at`: when it ended,…, While the candidate is speaking the timer waits, so a long answer is never cut…, Numbers for the call's usage line, never what was said: wait phrases heard,… (+33 more)

### Community 100 - "interviews_job_url_dependencies.py"
Cohesion: 0.08
Nodes (23): BaseTransport, Scheme, credentials, port and every resolved address. Returns the address to…, One hop: a page, or the redirect's Location to check next., SafeFetcher, get_job_url_controller(), get_job_url_limiter(), get_job_url_service(), get_page_fetcher() (+15 more)

### Community 101 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 102 - "clean_profile"
Cohesion: 0.08
Nodes (27): NamedTuple, What one summary call gave: the usable summary (None when it can't replace the…, SummaryOutcome, clean_profile(), ModelProfile, A schema-valid reply made safe to store: trimmed and cut to the caps, blanks…, RawProfile, 1. Why it exists (+19 more)

### Community 103 - "typing"
Cohesion: 0.04
Nodes (99): anyio, The embedding contract features code against, separate from the chat model. An…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, The LangChain call layer's public face (U3a): the `ChatModel` type services are…, LLMBadResponseError, The LLM contract every feature codes against: message/result types and typed…, A 200 whose body is unusable (not JSON, no choices, blank text). Not transient,… (+91 more)

### Community 104 - "decision"
Cohesion: 0.20
Nodes (22): decision(), labelled_cases(), last_line(), The console lines but the last, with the measured latencies blanked., run_decide(), same_but_latency(), scores_on(), test_a_failed_decision_shows_the_verdict_the_decision_and_the_expected_one() (+14 more)

### Community 105 - "test_create_interview.py"
Cohesion: 0.16
Nodes (21): 5. What can go wrong, parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_different_users_each_keep_their_own_in_progress_session() (+13 more)

### Community 106 - "Feature: Langfuse Tracing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: Langfuse Tracing, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.11
Nodes (26): Call, group_requests(), _int(), _json_event(), LogEvent, parse_log(), NamedTuple, Reading the app's own log back: what each request did for an interview, from… (+18 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "test_tracing.py"
Cohesion: 0.05
Nodes (27): contextvars, client(), experiment(), propagated(), fixture, parametrize, quiet(), Langfuse tracing: the Tracer (on/off, fail-open: traces, steps, scores,… (+19 more)

### Community 111 - "test_answer_stream.py"
Cohesion: 0.09
Nodes (18): assert_one_terminal(), follow_up_json(), message_count(), fixture, parametrize, POST /interviews/{id}/messages/stream: one answer turn as Server-Sent Events…, An owner with a started 3-question behavioral interview: (owner, session_id,…, started() (+10 more)

### Community 112 - "InvalidReplyError"
Cohesion: 0.17
Nodes (23): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, 7. What surprised me (+15 more)

### Community 113 - "Langfuse"
Cohesion: 0.17
Nodes (12): 1. Langfuse API via CLI, 2. Langfuse Documentation, 2a. Documentation Index (llms.txt), 2b. Fetch Individual Pages as Markdown, 2c. Search Documentation, Core Principles, Credentials, Detailed CLI Reference (+4 more)

### Community 114 - "Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Eval log (+5 more)

### Community 115 - "ReferenceNote"
Cohesion: 0.27
Nodes (16): merge_note_rankings(), A note an interview was given: what the question writer sees (competency and…, The quota merge: job-description notes first, then at most `profile_slots`…, ReferenceNote, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores. (+8 more)

### Community 116 - "Project"
Cohesion: 0.22
Nodes (20): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, Testing Strategy, _profile() (+12 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_stream_turn.py"
Cohesion: 0.16
Nodes (33): What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, FakeStream, NamedTuple, A scripted streamed reply: these chunks (each after `delay` seconds), then…, collect(), collect_failed(), follow_up_json() (+25 more)

### Community 120 - "test_eval_runs.py"
Cohesion: 0.06
Nodes (49): _evaluation(), git_commit(), notes_fingerprint(), Any, CompletedProcess, Score, What every eval task moved onto Langfuse experiments shares (langfuse-…, Run every case once, in order, as one Langfuse experiment run; whatever the run… (+41 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "KnowledgeRepository"
Cohesion: 0.11
Nodes (30): KnowledgeRepository, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, embedder(), labelled(), lf(), fixture, quiet() (+22 more)

### Community 124 - "profile_service.py"
Cohesion: 0.13
Nodes (30): The résumé upload, in separate steps: read -> scrub -> extract (LLM) -> parse…, make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), _clean(), Exception, NamedTuple, Why a file was refused; `reason` is short and machine-readable (logged, never… (+22 more)

### Community 125 - "summarize_job_description"
Cohesion: 0.21
Nodes (16): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), llm_lines(), no_retry_waits(), fixture, parametrize, The job-description summary on the LangChain layer… (+8 more)

### Community 126 - "interviews_report_render.py"
Cohesion: 0.16
Nodes (27): _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card(), _html_metric_row(), _html_table() (+19 more)

### Community 127 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.06
Nodes (30): ProviderConfig, BaseModel, One listed provider, resolved from its vendor settings., Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure (+22 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "split_wait_phrase"
Cohesion: 0.15
Nodes (22): is_repeat_request(), A short text holding a listed repeat phrase as whole words asks to hear the…, A transcript that ends with a wait phrase ("let me think") gives the words…, split_wait_phrase(), test_every_pause_is_in_range_and_a_pause_answer_has_no_wait_phrase(), test_part_b_is_ten_single_sentence_answers_with_no_wait_phrase_or_repeat_request(), test_the_wait_phrases_the_caller_says_are_ones_the_agent_knows(), parametrize (+14 more)

### Community 131 - "interviews_context.py"
Cohesion: 0.06
Nodes (56): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, PromptStore, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built…, The route's last good Langfuse text, else its routed repo version. Never does… (+48 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.13
Nodes (28): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship(), _hex_lightness() (+20 more)

### Community 134 - "test_feedback_turn.py"
Cohesion: 0.17
Nodes (21): Clock, generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, score(), score_json(), SlowFirstCall, test_a_cut_off_reply_is_truncated_even_if_it_parses() (+13 more)

### Community 135 - "Blind ranking"
Cohesion: 0.06
Nodes (33): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid, Setup notes-qa-junior (+25 more)

### Community 136 - "test_request_context.py"
Cohesion: 0.07
Nodes (19): Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, Architecture & Design, fastapi_responses, Receive, Scope, Send (+11 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "interviews_feedback_controller.py"
Cohesion: 0.16
Nodes (17): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, feedback_out(), FeedbackController, UUID, End-of-interview feedback: request -> FeedbackService, stored row ->…, The feedback and True when generated now (201), False when it was already…, What the client sees. Scores and text only once generated, so a half-written or… (+9 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "QuestionTurn"
Cohesion: 0.13
Nodes (27): interviewer_history(), interviewer_input_messages(), job_description_block(), NamedTuple, QuestionTurn, One answered question as the interviewer LLM sees it (reactions are app copy,…, Untrusted text, fenced as data. Tags inside it are neutralised so it can't…, The interview's reference notes, fenced as data like the job description, most… (+19 more)

### Community 142 - "interviews_knowledge_ingest.py"
Cohesion: 0.10
Nodes (28): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), main(), _parser(), ArgumentParser, Ingest the reference notes into the database (knowledge-base RAG). uv run…, Slices in detail (+20 more)

### Community 143 - "check_prompts"
Cohesion: 0.15
Nodes (27): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 4. How it works (+19 more)

### Community 144 - "Implementation: T1 — Time-based interviews"
Cohesion: 0.07
Nodes (25): TranscriptOut, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+17 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "Feature: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: SSE Streaming of the Interview Turn (Slice 4), Goal, Non-Functional, Out of Scope (+3 more)

### Community 148 - "Role"
Cohesion: 0.19
Nodes (20): Role, _appears(), ground_profile(), keep(), _normalized(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, The profile with every short item the source text does not contain dropped, and… (+12 more)

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 151 - "interviews_retrieve.py"
Cohesion: 0.09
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
Cohesion: 0.05
Nodes (84): Band, _band_check(), check_feedback(), criterion_spread(), feedback_dataset_items(), feedback_hints_for(), feedback_scores_for(), feedback_trace_output() (+76 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - "test_stream_answer.py"
Cohesion: 0.11
Nodes (23): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+15 more)

### Community 160 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 161 - "test_chat_contract.py"
Cohesion: 0.17
Nodes (22): Build, _collect(), Profile, AIMessageChunk, BaseException, BaseModel, Exception, parametrize (+14 more)

### Community 162 - "Implementation Plan: U8c3 — Fallback to the old voice flow"
Cohesion: 0.13
Nodes (14): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8c3 — Fallback to the old voice flow, Implementation Steps, Overview, Plan Review (+6 more)

### Community 163 - "Feature: U8c3 — Fallback to the old voice flow"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c3 — Fallback to the old voice flow, Functional, Goal, Non-Functional (+5 more)

### Community 164 - "main.py"
Cohesion: 0.06
Nodes (58): AiSettings, LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., build_prompt_store(), App, database and auth settings. Every other group lives with its owner: the AI…, Settings (+50 more)

### Community 165 - "test_transcript.py"
Cohesion: 0.27
Nodes (11): fixture, shape(), started(), test_a_legacy_answer_without_a_reaction_has_no_item(), test_abandoned_session_stops_where_it_was_left(), test_answered_turns_come_back_in_conversation_order(), test_completed_session_shows_every_question(), test_fresh_session_shows_only_the_first_question() (+3 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "exception_handlers.py"
Cohesion: 0.20
Nodes (21): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+13 more)

### Community 169 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.11
Nodes (16): UUID, The user's stored profile for an interview prompt, read live (never copied onto…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me (+8 more)

### Community 170 - "Learn: Knowledge-base RAG for the question writer (Slice 8a)"
Cohesion: 0.10
Nodes (19): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, Learn: Knowledge-base RAG for the question writer (Slice 8a) (+11 more)

### Community 171 - "build_usage_report"
Cohesion: 0.24
Nodes (14): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, main(), q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums() (+6 more)

### Community 172 - "test_reply_contract.py"
Cohesion: 0.08
Nodes (43): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split), Acceptance Criteria (+35 more)

### Community 173 - "profile_reply.py"
Cohesion: 0.15
Nodes (15): fit(), ModelProject, ModelRole, BaseModel, The contract for the profile-extraction reply, and the check that enforces it.…, Whitespace tidied, then cut to `max_length` on a word boundary (a single over-…, Tidied, blanks dropped, duplicates merged ignoring case (the first spelling…, RawProject (+7 more)

### Community 174 - "FakeSpeaker"
Cohesion: 0.07
Nodes (25): JobContext, Counts LiveKit's end-of-turn model failures for one call. LiveKit exposes them…, TurnDetectorFailures, call_usage_log_fields(), Any, The fields of the call's one `live_call_usage` line: numbers and model names…, log_usage(), Deviations from Plan (+17 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 177 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 178 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 179 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 180 - "main"
Cohesion: 0.04
Nodes (73): AbstractContextManager, final_line(), The console's last line: which Langfuse runs to open, or why nothing was…, ExperimentRun, Any, NamedTuple, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, One trace for one request: everything started inside it (the generations) nests… (+65 more)

### Community 181 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+5 more)

### Community 182 - "Implementation: Langfuse Tracing"
Cohesion: 0.15
Nodes (12): Baseline Failures, Commit message suggestion, Completed Steps, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+4 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "Implementation: U8c1 — Turn-taking and timing"
Cohesion: 0.06
Nodes (33): Stop the line playing now and any queued behind it. True when a line was…, on_user_state(), Interrupt what is playing now and anything queued behind it (LiveKit's…, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8c1 — Turn-taking and timing, Overview (+25 more)

### Community 185 - "test_prompt_sync.py"
Cohesion: 0.17
Nodes (18): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing() (+10 more)

### Community 186 - "Role"
Cohesion: 0.10
Nodes (28): permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role, check(), test_admin_holds_every_user_permission(), test_every_role_has_a_permission_entry(), test_unknown_role_has_no_permissions_and_is_logged() (+20 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.29
Nodes (10): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds(), test_a_write_retry_is_skipped_below_the_retry_minimum() (+2 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "profile_evals.py"
Cohesion: 0.08
Nodes (42): pacer(), wait(), `wait()` sleeps `pause` seconds on every call but the first. Called before each…, The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, build_tracer(), On only when both keys are set. `environment` labels every trace: the caller…, fill_summaries(), main() (+34 more)

### Community 190 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 191 - "ProfileService"
Cohesion: 0.09
Nodes (22): _out(), ProfileController, The signed-in user's résumé profile: request -> ProfileService, stored row ->…, CandidateProfileRow, A user's résumé profile: at most one per user (the unique user_id is the…, ProfileRepository, datetime, UUID (+14 more)

### Community 193 - "test_evals.py"
Cohesion: 0.15
Nodes (26): load_cases(), Path, case(), console_number(), experiments(), fixture, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…, run_stream_case() (+18 more)

### Community 203 - "Feature: U8c2 — Barge-in"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c2 — Barge-in, Functional, Goal, Non-Functional (+5 more)

### Community 207 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.14
Nodes (16): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+8 more)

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

### Community 234 - "url"
Cohesion: 0.04
Nodes (45): Edge Cases, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal (+37 more)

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
Cohesion: 0.12
Nodes (15): 9 -> 10. Stop: user-run comparison evals, Check results, Completed Steps, Current Step, Debug Log, Implementation: U3a LangChain foundation + first chains, Known Issues, Links (+7 more)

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

### Community 244 - "test_context_controller.py"
Cohesion: 0.36
Nodes (10): candidate_messages(), noted(), run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer(), test_notes_never_appear_in_responses_or_logs() (+2 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "Implementation Plan: U8b2a — The agent runs a saved interview"
Cohesion: 0.05
Nodes (35): UUID, A user by id, for callers that already hold a verified id (the live agent: the…, ChatContext, 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+27 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "test_turn_unavailable.py"
Cohesion: 0.23
Nodes (12): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+4 more)

### Community 249 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.05
Nodes (36): 9. Go deeper / Still open, Architecture & Design, Blockers & Resolutions, Goals and edge cases (stand-in for the spec), Implementation Plan: Three New Interview Roles (designer, qa, devops), Implementation Steps, Overview, Project Rules Applied (+28 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "Implementation: U4 Prompt Registry"
Cohesion: 0.13
Nodes (14): 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U4 Prompt Registry, Known Issues, Links (+6 more)

### Community 252 - "test_note_rubric_warnings.py"
Cohesion: 0.25
Nodes (13): header(), parametrize, Rubric checks at ingest (U5d step 1; AC1, EC1-EC3): a section judges an answer…, test_a_section_with_one_strong_and_one_weak_answer_has_no_warning(), test_each_problem_is_its_own_warning_and_the_section_is_still_ingested(), test_lowercase_words_in_a_sentence_are_not_answers(), test_neither_strong_nor_weak_is_one_warning_naming_both(), test_no_strong_answer_is_one_warning() (+5 more)

### Community 253 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 255 - "test_layers.py"
Cohesion: 0.06
Nodes (56): ast, 5. What can go wrong, 6. Try it yourself, Skills Consulted During Implementation, 5. What can go wrong, 1. Why it exists, 2. What it is, 3. When to use it (+48 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional, Out of Scope (+6 more)

### Community 257 - "Feature: U8b2a — The agent runs a saved interview"
Cohesion: 0.15
Nodes (11): Blockers, Constraints, Defaults chosen without asking (overrule at review), Feature: U8b2a — The agent runs a saved interview, Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 258 - "interviews_schema.py"
Cohesion: 0.08
Nodes (34): current_request_id(), The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent, _error_event(), _event(), BaseModel, NamedTuple, QuestionDeltaOut (+26 more)

### Community 259 - "prompt_registry"
Cohesion: 0.09
Nodes (38): prompt_registry(), The app's registry, loaded once per process., Any, What the template sends for `values`, in our message shape: the system text,…, render_messages(), ChatPromptTemplate, 5. What can go wrong, test_every_prompt_has_its_own_role_line() (+30 more)

### Community 260 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 261 - "test_realtime_livekit.py"
Cohesion: 0.07
Nodes (37): AgentDispatchError, Exception, The vendor failed to send the agent into a room. The message is generic: the…, build_agent_dispatcher(), build_room_token_issuer(), Room tokens for live voice; None unless the LiveKit URL, key and secret are all…, Sends the interviewer agent into a room on every join; None unless the LiveKit…, LiveKitAgentDispatcher (+29 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "pytest"
Cohesion: 0.18
Nodes (12): question_count_for_minutes(), Main questions that fit `minutes` at `rate` minutes each (a main question and…, pytest, parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text() (+4 more)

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

### Community 269 - "test_reference_note_context.py"
Cohesion: 0.20
Nodes (18): first_user(), inputs(), _max_note(), anyio, parametrize, Reference notes in the question writer's input (knowledge-base-rag Step 9;…, test_a_follow_up_write_gets_no_notes_and_the_plain_prompt(), test_a_main_question_write_gets_the_notes_after_the_job_description_in_rank_order() (+10 more)

### Community 270 - "Feature: T1 — Time-based interviews"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: T1 — Time-based interviews, Goal, Non-Functional, Out of Scope (+4 more)

### Community 271 - "test_decide.py"
Cohesion: 0.29
Nodes (17): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build() (+9 more)

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions (+6 more)

### Community 273 - "test_ai_config.py"
Cohesion: 0.12
Nodes (50): EmbeddingsSettings, GoogleSettings, Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones…, Reference-note retrieval, through Gemini's native endpoint. The key is…, env(), _google(), _import_ai_config() (+42 more)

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

### Community 295 - "InterviewsRepository"
Cohesion: 0.05
Nodes (41): InterviewQuestion, InterviewSession, A question as it was shown: written by the LLM, or (older sessions) stored up…, _history_filter(), InterviewsRepository, Any, datetime, UUID (+33 more)

### Community 296 - "profile_route.py"
Cohesion: 0.15
Nodes (15): Limits, thresholds and messages of the résumé upload (resume-upload spec)., delete_profile(), get_profile(), post, ProfileUser, A PDF or Word résumé (multipart part `file`, up to 2 MB and 5 pages) becomes…, The signed-in user's profile; 404 `PROFILE_NOT_FOUND` before the first upload., Remove the signed-in user's profile for good; 204 also when there was none. (+7 more)

### Community 297 - "FakeSdk"
Cohesion: 0.19
Nodes (6): Skills Consulted, Testing Strategy, Constraints, FakeSdk, The slice of the Langfuse SDK the sync uses. A label lives on one version of a…, The registry version that carries `label` on this prompt.

### Community 298 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 299 - "RecordingClient"
Cohesion: 0.22
Nodes (3): Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, recording(), RecordingClient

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
Cohesion: 0.17
Nodes (11): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 304 - "Implementation: U8c2 — Barge-in"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8c2 — Barge-in, Known Issues (+8 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.12
Nodes (33): 5. What can go wrong, Affected Files & Patterns, anyio_backend(), _Broken, code_of(), fixture, parametrize, The speech gateway: the generic half of every speech call (checks, vendor… (+25 more)

### Community 309 - "ReplyAttempts"
Cohesion: 0.14
Nodes (17): Iterate to get `(attempt, seconds_left)` for each reply attempt that may start.…, ReplyAttempts, An extra set of runs (not used for the verdict), Failures, Scores, Still to do, U2 (tenacity) vs. the U0 baseline, clock_of() (+9 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "test_write.py"
Cohesion: 0.31
Nodes (16): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried() (+8 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "test_streamed_reply.py"
Cohesion: 0.18
Nodes (17): interviewer_v5's `CATEGORY: <value>` first line (next-question mode), read…, split_header(), read(), parse(), parametrize, interviewer_v5's streamed reply: a `CATEGORY:` header line (next-question mode…, test_a_header_split_across_chunks_is_read_once_its_line_ends(), test_a_long_first_line_is_no_header_without_waiting_for_its_end() (+9 more)

### Community 316 - "Feature: U5d — Focus the questions"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions, Functional, Goal, Non-Functional (+6 more)

### Community 317 - "Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 318 - "interviews_agent_call.py"
Cohesion: 0.08
Nodes (24): _ms(), Clock, Protocol, StrEnum, The live interviewer's rules, with no LiveKit in them (U8b2a): what to say on…, Milliseconds from `start` to `end` (seconds); None when either is unknown., Room, Speaker (+16 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "test_generation_eval.py"
Cohesion: 0.12
Nodes (33): 5. What can go wrong, arm_of(), corpus(), fill(), generated(), lf(), posted(), fixture (+25 more)

### Community 322 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional (+6 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "audio_container"
Cohesion: 0.25
Nodes (14): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, enum (+6 more)

### Community 325 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.12
Nodes (15): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links (+7 more)

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "test_start_with_profile.py"
Cohesion: 0.12
Nodes (29): 5. What can go wrong, opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent() (+21 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "InterviewMessage"
Cohesion: 0.05
Nodes (47): Protocol, Strategy, MessageKind, Transcript item kinds: a question comes from interview_questions, the other two…, InterviewMessage, A candidate answer or the interviewer's reaction to one question. The questions…, One line of the chat as the user saw it. Usage metadata (model, tokens) is…, TranscriptItemOut (+39 more)

### Community 330 - "ErrorResponse"
Cohesion: 0.04
Nodes (56): ErrorResponse, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied, Ready to Implement (+48 more)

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

### Community 335 - "run_decide"
Cohesion: 0.16
Nodes (10): Clock, anyio, parametrize, Fake time: only the retry waits move it, so the HTTP calls themselves are…, run_decide(), test_a_transport_error_stops_the_reply_loop(), test_both_layers_fully_used_never_exceed_the_worst_case(), test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction() (+2 more)

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - ".routes"
Cohesion: 0.12
Nodes (18): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+10 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links (+7 more)

### Community 341 - "RetryPolicy"
Cohesion: 0.03
Nodes (63): BaseTransport, Attempted, _Call, _OutOfTime, BaseException, Logger, T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync… (+55 more)

### Community 344 - "hints_of"
Cohesion: 0.17
Nodes (16): hints_of(), mentions(), The hints on one case's result in Langfuse., The trace id the fake gives a case in the given repeat's run (write and stream…, test_a_passing_case_has_no_hints(), test_a_provider_error_hints_that_it_is_not_a_quality_problem(), down(), test_a_provider_error_scores_the_case_failed_and_errored_with_the_class() (+8 more)

### Community 347 - "build_live_stt"
Cohesion: 0.21
Nodes (13): build_live_stt(), build_live_tts(), The Deepgram plugins the live agent worker plugs into its LiveKit session:…, Streaming transcription for the call; None without a Deepgram key., The interviewer's voice for the call; None without a Deepgram key., livekit_plugins, STT, anyio (+5 more)

### Community 348 - "interviews_constants.py"
Cohesion: 0.10
Nodes (30): build_threads(), Stored rows as plain values, one thread per main question in interview order (a…, ThreadTurn, Data, LevelGroup, MessageRole, StrEnum, QuestionKind (+22 more)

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

### Community 365 - "Learn: counting barge-in (a candidate cutting a question short)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: counting barge-in (a candidate cutting a question short)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "GoogleEmbedder"
Cohesion: 0.04
Nodes (81): EmbeddingKind, EmbeddingResult, EmbeddingSizeError, BaseModel, StrEnum, A vector of another length than configured. Vectors of different sizes can't be…, GoogleEmbedder, Any (+73 more)

### Community 368 - "LLMResult"
Cohesion: 0.05
Nodes (56): ChatMessage, LLMResult, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, langchain_message(), BaseMessage, Our message as a LangChain message object (never a `("role", "text")` tuple:…, _Attempts (+48 more)

### Community 369 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+6 more)

### Community 370 - ".validate"
Cohesion: 0.11
Nodes (13): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me (+5 more)

### Community 371 - "Interview Modes Roadmap (Cuewise)"
Cohesion: 0.15
Nodes (12): After the MVP, Build order, C1: Custom interviews in the backend, C2: Custom Interviewer page, C3: Feedback on custom interviews, Interview Modes Roadmap (Cuewise), P1: Time cap, P2: Follow-ups in custom interviews (+4 more)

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

### Community 376 - "Langfuse CLI Reference"
Cohesion: 0.20
Nodes (7): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "LLMError"
Cohesion: 0.03
Nodes (111): LLMError, LLMRateLimitError, LLMRequestError, LLMServerError, LLMTimeoutError, Exception, Base for every provider failure. `retryable` marks faults that may pass on…, 5xx or a dropped connection: the provider's side failed. (+103 more)

### Community 380 - "Learn: Turn-taking and timing in a live voice interview (U8c1)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Turn-taking and timing in a live voice interview (U8c1)

### Community 381 - "test_get_interview.py"
Cohesion: 0.15
Nodes (5): fixture, parametrize, An owner with one started 3-question interview; returns (owner, POST response…, started(), test_interview_routes_document_error_responses()

### Community 382 - "tests/conftest.py"
Cohesion: 0.05
Nodes (47): _formatter(), _json(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler (+39 more)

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
Cohesion: 0.20
Nodes (10): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the…, reason_codes(), test_a_rate_limit_hint_says_it_is_not_a_quality_problem(), test_every_other_failure_has_a_hint() (+2 more)

### Community 387 - "app_logs"
Cohesion: 0.06
Nodes (34): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Error Handling, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+26 more)

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "JobRole"
Cohesion: 0.07
Nodes (77): FeedbackScoreInputs, Plain values for the score call: the whole interview, read once the interview…, A running note is optional model output about the latest answer; it is sent…, validate_note(), InterviewType, JobRole, Level, The feedback rubric file: ground truth for every score, versioned like a prompt. (+69 more)

### Community 390 - "test_create_admin.py"
Cohesion: 0.11
Nodes (22): hash_password(), verify_password(), main(), Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Known Issues, Links (+14 more)

### Community 391 - "Implementation Plan: Langfuse Tracing"
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 392 - "Feature: Role-Based Access Control (single JWT)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Edge Cases, Feature: Role-Based Access Control (single JWT), Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 393 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.20
Nodes (9): Architecture & Design, Goals (standing in for the spec), Implementation Plan: Split interviews_dependencies.py by responsibility, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 394 - "uuid"
Cohesion: 0.07
Nodes (45): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin, Base (+37 more)

### Community 395 - "Learn: Job URL import and SSRF (Slice 8b)"
Cohesion: 0.20
Nodes (9): is_public_address(), True only for a globally routable unicast address., 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 396 - "Feature: U8c1 — Turn-taking and timing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c1 — Turn-taking and timing, Functional, Goal, Non-Functional (+5 more)

### Community 397 - "Implementation Plan: UUID primary keys"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: UUID primary keys, Overview, Project Rules Applied, Ready to Implement, Requirements (no spec; derived) -> Implementation (+2 more)

### Community 398 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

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

### Community 406 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.25
Nodes (7): Approaches Considered, Blockers & Resolutions, Implementation Plan: U4 Prompt Registry, Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation

### Community 407 - "Slices in detail"
Cohesion: 0.18
Nodes (11): Slice 10: Provider fallback chain, Slice 1: Answer → reply (no streaming), Slice 2: Prompts as data + injection safety, Slice 3: Structured follow-up decisions, Slice 4: SSE streaming, Slice 5: Evals (the habit, made repeatable), Slice 7: Eval maturity (trust the judge, catch regressions), Slice 9: Tool use and agents (+3 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "test_answer_llm.py"
Cohesion: 0.06
Nodes (33): Learning Log (`learnings.md`), 5. What can go wrong, Architecture & Design, Blockers & Resolutions, Implementation Plan: Start an Interview (backend), Known Follow-ups (story 3: Chat with the interviewer), Module Structure & Layer Rules, Overview (+25 more)

### Community 410 - "interviews_service.py"
Cohesion: 0.06
Nodes (67): InterviewerUnavailableError, ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, Every LLM provider failed (or the reply was unusable) before a question could…, interviewer_inputs(), llm_question(), How an answer turn's inputs are built from the session, and how a question the…, A question the LLM wrote; `results` is every call of the turn, so the stored… (+59 more)

### Community 411 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 412 - "Implementation: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.07
Nodes (29): Run each sample-rate conversion a call uses once, before any call starts. On…, warm_up_resamplers(), 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+21 more)

### Community 413 - "_Live"
Cohesion: 0.15
Nodes (8): FakeAgentDispatcher, An agent dispatcher that calls no vendor: records each room, or raises…, _Live, The live-voice seam of a test: a fake room token issuer, a fake agent…, The vendor library fails to build the token., LiveKit refuses to send the agent., No LiveKit configured for dispatching., No LiveKit configured.

### Community 414 - "._next"
Cohesion: 0.22
Nodes (8): FakeChatReply, FakeStreamReply, handler(), AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 415 - "interviews_agent_main.py"
Cohesion: 0.04
Nodes (89): AgentSession, AgentSessionUsage, attach_events(), on_close(), on_error(), on_participant_left(), spawn(), call_usage_fields() (+81 more)

### Community 416 - "CandidateProfile"
Cohesion: 0.17
Nodes (21): CandidateProfile, BaseModel, The candidate profile: what a résumé becomes, what is stored, and what the API…, The multipart upload: exactly one part, `file`. Extra form fields are refused., ResumeUploadIn, ExpectedProfile, _key(), ProfileScore (+13 more)

### Community 417 - "Implementation: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Deviations from Plan, Implementation: Eval runs in Langfuse (scores + datasets), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 418 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.29
Nodes (7): Baseline Failures, Known Issues, Test Results, Baseline Failures, Baseline Failures, result(), test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only()

### Community 419 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 420 - "test_profile_evals.py"
Cohesion: 0.21
Nodes (10): build_file(), The case as the file a candidate would upload. Hidden lines are white (PDF) or…, LabelledModel, Any, The profile eval runner offline: every synthetic case builds into a readable…, Answers each case with its own label, so the scores test the pipeline and the…, test_a_model_that_answers_the_labels_scores_one_everywhere(), test_every_case_builds_into_a_file_whose_visible_text_holds_its_labels() (+2 more)

### Community 421 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

### Community 422 - "sheet_context"
Cohesion: 0.20
Nodes (10): What a ranker judges the questions against: the interview's setup, the full job…, sheet_context(), 7. What surprised me / measurements, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04), Eval log, Fresh sheet (step 8): A vs P, ranked by the maintainer (2026-12-03), Step 7: the new setups, reviewed by the maintainer (2026-12-03) (+2 more)

### Community 423 - "_RoutedChatModel"
Cohesion: 0.29
Nodes (6): Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat()

### Community 424 - "interviews/conftest.py"
Cohesion: 0.04
Nodes (59): Per-user cap on live-token requests. One limiter instance per process (see…, Per-user caps on paid speech calls. One limiter instance per process: every…, RateLimiter, In-memory fixed-window rate limiting for sensitive endpoints. Per process only:…, Count one request for `key`: None when allowed, else whole seconds until its…, get_live_token_limiter(), Tests swap in a fresh limiter so counts never leak between them., get_speech_limiter() (+51 more)

### Community 425 - "StreamedTurn"
Cohesion: 0.18
Nodes (8): Affected Files & Patterns, _next(), NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, Builds a reply in the exact shape the interviewer LLM must produce., _reply_json(), StreamedTurn

### Community 426 - "AI Engineering Upgrade Path (Cuewise)"
Cohesion: 0.22
Nodes (8): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, U5c: Eval-gated changes (moved out of U5 on 2026-12-06), U6: Langfuse evaluators (moved after the MVP on 2026-12-06)

### Community 427 - "TranscriptionResult"
Cohesion: 0.20
Nodes (6): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, attempt(), test_125_s_or_an_unreported_duration_is_accepted()

### Community 428 - "Embedder"
Cohesion: 0.07
Nodes (28): Embedder, Protocol, 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding, Slice 8: Embeddings and RAG (split into 8a to 8e) (+20 more)

### Community 429 - "ChatTrace"
Cohesion: 0.09
Nodes (19): chat_messages(), ChatTrace, Any, BaseMessage, TraceLabels, One traced call: started by the first model run it sees, finished by the call…, A stream closed before it finished (client left, or the turn's deadline ran…, LangChain messages in our own shape, so the trace reads as role + text. (+11 more)

### Community 431 - "Implementation Plan: U5d — Focus the questions"
Cohesion: 0.17
Nodes (11): Approaches Considered, Blockers & Resolutions, Implementation Plan: U5d — Focus the questions, Moved to PM1 (post-MVP; not part of U5d), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 432 - "types.py"
Cohesion: 0.18
Nodes (8): downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, portable_vector(), Column types shared by every module., A fixed-size vector column: pgvector's `vector(size)` on Postgres, a JSON list…, pgvector_sqlalchemy, sqlalchemy_types, TypeEngine

### Community 433 - "Implementation Plan: Interview Room (backend)"
Cohesion: 0.18
Nodes (10): Approaches Considered, Blockers & Resolutions, Implementation Plan: Interview Room (backend), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 434 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 435 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 436 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Ready to Implement, Skills Consulted (+2 more)

### Community 437 - "Langfuse CLI Reference"
Cohesion: 0.20
Nodes (7): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options

### Community 438 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 439 - "Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)"
Cohesion: 0.33
Nodes (5): 1. Why it exists, 2. What it is, 3. When to use it, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)

### Community 440 - "Learn: Prompt registry (one place for prompt versions and routing)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+1 more)

### Community 441 - "Langfuse Prompt Migration"
Cohesion: 0.18
Nodes (9): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), Constraints (+1 more)

### Community 442 - "test_chat_stream_live.py"
Cohesion: 0.29
Nodes (7): _model(), AIMessageChunk, Opt-in spike (U3b1 FR1): how the real Gemini chat model streams through…, _stream(), test_stream_usage_and_finish_reason_match_a_blocking_call(), test_tiny_timeout_fails_before_the_first_chunk(), test_whether_the_timeout_bounds_the_whole_stream()

### Community 443 - "Langfuse Prompt Migration"
Cohesion: 0.33
Nodes (5): 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites

### Community 444 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 447 - "Feature: U3b1 Interview calls on LangChain"
Cohesion: 0.22
Nodes (8): Blockers, Constraints, Feature: U3b1 Interview calls on LangChain, Goal, Non-Functional, Out of Scope, Requirements, User Flow

### Community 448 - "test_job_description_summary.py"
Cohesion: 0.33
Nodes (6): parametrize, stored_session(), test_a_long_job_description_is_summarised_once_and_used_in_every_call(), test_a_short_or_missing_job_description_makes_no_extra_call(), test_an_unusable_summary_keeps_the_original_and_the_interview_starts(), test_summary_usage_is_logged_with_its_own_prompt_version()

### Community 449 - "RubricCriterion"
Cohesion: 0.38
Nodes (4): model_validator, Self, One criterion of the feedback rubric: what it asks, an anchor per score, and…, RubricCriterion

### Community 450 - "Langfuse"
Cohesion: 0.29
Nodes (7): 1. Langfuse API via CLI, Core Principles, Credentials, Detailed CLI Reference, Langfuse, Skill Feedback, Use case specific references

### Community 451 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 452 - "traces"
Cohesion: 0.29
Nodes (3): fixture, RecordingClient, traces()

### Community 453 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

### Community 454 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 455 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 456 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 457 - "2. Langfuse Documentation"
Cohesion: 0.40
Nodes (5): 2. Langfuse Documentation, 2a. Documentation Index (llms.txt), 2b. Fetch Individual Pages as Markdown, 2c. Search Documentation, Documentation Workflow

### Community 459 - "_make"
Cohesion: 0.50
Nodes (3): _make(), _make(), handler()

## Knowledge Gaps
- **1878 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1873 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3983 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **77 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LLMError` connect `LLMError` to `errors.py`, `Implementation Plan: Langfuse Tracing`, `interviews_rag_evals.py`, `test_deepgram.py`, `interviews_answer_service.py`, `DeepgramSynthesizer`, `interviews_service.py`, `interviews_evals.py`, `interviews_feedback_service.py`, `FakeChatModel`, `Completed Steps`, `TranscriptionResult`, `ChatTrace`, `llm`, `Implementation Plan: Interview Room (backend)`, `test_gateway.py`, `test_rag_evals.py`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `FakeEmbedder`, `User`, `InterviewMessage`, `test_chat_stream.py`, `InterviewerInputs`, `build_context_manager`, `FakeProvider`, `topic_order_verdicts`, `RetryPolicy`, `Cuewise BE — Project Instructions`, `test_knowledge_ingest.py`, `clean_profile`, `typing`, `Feature: Langfuse Tracing`, `GoogleEmbedder`, `LLMResult`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `test_stream_turn.py`, `summarize_job_description`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Why does `Tracer` connect `Tracer` to `test_generation_arms.py`, `interviews_context.py`, `test_ranking_verdict.py`, `test_feedback_turn.py`, `test_summary_evals.py`, `ContextManager`, `interviews_rag_evals.py`, `test_decide.py`, `interviews_answer_service.py`, `interviews_service.py`, `5. What can go wrong`, `test_feedback_evals.py`, `test_feedback_endpoint.py`, `interviews_evals.py`, `interviews_feedback_service.py`, `Implementation: Eval runs in Langfuse (scores + datasets)`, `FakeChatModel`, `main.py`, `Completed Steps`, `test_tracing_routes.py`, `test_profile_evals.py`, `RecordingClient`, `ChatTrace`, `llm`, `FollowUpAction`, `main`, `fake_reply`, `Implementation: Langfuse Tracing`, `test_write.py`, `test_prompt_sync.py`, `test_context.py`, `test_live_turn_service.py`, `profile_evals.py`, `build_chat_model`, `prompts_sync.py`, `test_feedback_contract.py`, `test_evals.py`, `Feature: Langfuse experiments for the interviews evals`, `test_generation_eval.py`, `traces`, `test_chat_stream.py`, `InterviewerInputs`, `build_context_manager`, `FakeProvider`, `profile_dependencies.py`, `test_prompt_store.py`, `clean_profile`, `typing`, `decision`, `KnowledgeRepository`, `test_tracing.py`, `LLMResult`, `test_eval_runs.py`, `LLMError`, `summarize_job_description`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Why does `ContextManager` connect `ContextManager` to `interviews_context.py`, `errors.py`, `Tracer`, `test_reference_note_context.py`, `interviews_rag_evals.py`, `interviews_answer_service.py`, `interviews_service.py`, `test_feedback_evals.py`, `test_feedback_endpoint.py`, `interviews_evals.py`, `test_profile_context.py`, `interviews_feedback_service.py`, `Completed Steps`, `FakeSdk`, `test_reply_contract.py`, `llm`, `test_context_strategies.py`, `.finish_answer`, `test_context.py`, `test_feedback_contract.py`, `test_evals.py`, `User`, `InterviewMessage`, `ErrorResponse`, `InterviewerInputs`, `build_context_manager`, `FakeProvider`, `failed`, `topic_order_verdicts`, `profile_dependencies.py`, `Learn: Context management (what to send, and what it costs)`, `typing`, `test_context_controller.py`, `summarize_job_description`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **Are the 57 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 57 INFERRED edges - model-reasoned connections that need verification._
- **Are the 32 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 32 INFERRED edges - model-reasoned connections that need verification._
- **Are the 64 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 64 INFERRED edges - model-reasoned connections that need verification._
- **Are the 100 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 100 INFERRED edges - model-reasoned connections that need verification._
# Graph Report - cuewise-be  (2026-12-09)

## Corpus Check
- 694 files · ~725,150 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 14 file(s) not represented in the graph (top: .jsonl 5, (none) 4, .example 1)

## Summary
- 9837 nodes · 27141 edges · 445 communities (378 shown, 67 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 5503 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `927a4f27`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- test_retry.py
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
- build_context_manager
- test_deepgram.py
- test_interviews_config.py
- get_logger
- test_safe_fetch.py
- Implementation: Layered Modules (route -> controller -> service -> repository)
- Implementation: Prompt Registry
- cuewise-be
- PageParams
- test_env_startup.py
- test_feedback_endpoint.py
- LLMBadResponseError
- test_feedback_contract.py
- interviews_evals.py
- test_reference_note_context.py
- Feature: Context Management for the Interview LLM Calls
- FakeChatModel
- interviews_constants.py
- Completed Steps
- test_profile_eval_metrics.py
- retrieval_run_scores
- interviews_knowledge_utils.py
- setup_logging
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
- test_context_strategies.py
- QuestionCategory
- Implementation Plan: Interview Room (backend)
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- test_ranking_verdict.py
- test_rag_evals.py
- test_tracing_routes.py
- auth_header
- Rules
- prompts_sync.py
- interviews_feedback.py
- FakeEmbedder
- interviews_route.py
- test_profile_routes.py
- test_retrieval_case_set.py
- test_live_summary.py
- auth_dependencies.py
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- interview_report.py
- test_chat_contract.py
- test_live_token.py
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- interviews_answer_service.py
- scrub_contacts
- Langfuse
- test_chat_stream.py
- read_resume
- FakeProvider
- sheet_context
- topic_order_verdicts
- interviews_report_render.py
- fake_reply
- interviews_job_url_utils.py
- test_agent_call.py
- ProfileLLM
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- Cuewise BE — Project Instructions
- AiSettings
- Langfuse Observability
- test_interviewer_messages.py
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- load_registry
- InterviewCall
- Web
- Implementation Plan: Context Management for the Interview LLM Calls
- FakeClient
- typing
- exception_handlers.py
- test_create_interview.py
- test_feedback_evals.py
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- test_tracing.py
- test_answer_stream.py
- InvalidReplyError
- Langfuse
- decision
- ReferenceNote
- profile_schema.py
- The fundamentals
- Langfuse Implementation Notes
- test_stream_turn.py
- Tracer
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- profile_reply.py
- test_realtime_livekit.py
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- FakeTranscriber
- Langfuse Dataset Construction
- Langfuse v4 project migration
- ChatMessage
- PromptStore
- Judge Calibration
- profile_resume_utils.py
- test_feedback_turn.py
- Blind ranking
- test_prompt_sync.py
- Prompt Engineering
- interviews_schema.py
- Langfuse Implementation Notes
- test_tracing_lifespan.py
- Grader
- check_prompts
- note_parsing.py
- Langfuse v4 project migration
- Judge Calibration
- Feature: SSE Streaming of the Interview Turn (Slice 4)
- test_context.py
- Prompt Engineering
- Implementation: Résumé-aware interview (Slice 8d)
- test_decide.py
- Implementation: Agentic Workflow v2
- Implementation: U8a — LiveKit spike
- test_start_reference_notes.py
- FeedbackEvalCase
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- test_live_turn_service.py
- FeedbackCaseResult
- Embedder
- Learn: Résumé-aware interview (Slice 8d)
- StreamedTurn
- audio_container
- Implementation: LLM as the Interviewer (it asks the questions)
- interviews_agent_call.py
- test_start_with_profile.py
- summarize_job_description
- build_usage_report
- test_follow_ups.py
- 4. How it works
- Feature: Interview History List (backend)
- Blind ranking
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- .insert_feedback
- Implementation: Follow-up Questions (decide / write split)
- Implementation: Langfuse experiments for the interviews evals
- hint_for
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- test_chat_factory.py
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: U8c1 — Turn-taking and timing
- app_logs
- tests/conftest.py
- test_turn_budget.py
- Platform and DevOps practice
- InterviewerInputs
- Implementation: Context Management for the Interview LLM Calls
- profile_service.py
- users_utils.py
- test_reply_contract.py
- Implementation: U2 — One tenacity retry policy for the AI call layer
- interviews_feedback_controller.py
- Implementation: U8b2a — The agent runs a saved interview
- run
- QuestionMoved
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
- Implementation Plan: U8b2b — Repeat, finish on feedback, measure
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Feature: U1 structlog (structured JSON logs)
- interviews_job_url_service.py
- Feature: U5n — Make the notes help
- .validate
- test_note_rubric_warnings.py
- Feature: AI module restructure (`app/ai/` by capability)
- test_layers.py
- Feature: Job URL (Slice 8b)
- build_live_stt
- test_log_context.py
- JobRole
- Implementation: AI module restructure
- Implementation: U8b1 — Live token route
- feedback_score_v1.md
- .with_structured_output
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- uuid
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- test_posting_summaries.py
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
- User
- Feature: Follow-up Questions (decide / write split)
- Implementation Plan: U4 Prompt Registry
- run_scenario
- RecordingClient
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- Implementation: Three New Interview Roles (designer, qa, devops)
- Role
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- LLMResult
- interviewer_v7_json.md
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- test_reaction_pick.py
- test_knowledge_ingest_cli.py
- .generate
- test_eval_runs.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- test_generation_eval.py
- How to evaluate an AI feature: from the command to the fix
- Feature: LLM as the Interviewer (it asks the questions)
- split_wait_phrase
- Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Setup complete-behavioral-junior+resume
- test_answer_with_profile.py
- Setup long-job-description-frontend-junior
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- Feature: Settings refactor (grouped, owned by their users)
- Implementation Plan: Job URL (Slice 8b)
- .routes
- Setup neither-devops-mid
- Setup notes-designer-mid
- test_retry_budget.py
- RetryPolicy
- live_caller.py
- test_context_controller.py
- Implementation: U3b2 — Retrieval on LangChain
- Clip
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Feature: Interview Feedback and Scoring (Slice 6)
- Setup strong-backend-mid
- interviews_retrieve.py
- Feature: Start an Interview (backend)
- AgentAudio
- Learn: A prompt registry with Langfuse Prompt Management (U4)
- run_task
- interviews/conftest.py
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- Implementation: U3b1 Interview calls on LangChain
- interviewer_v10.md
- interviewer_v9.md
- LLMError
- Implementation: Error Handling
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- profile_resume_files.py
- U5n: notes per input case vs the notes-on baseline
- Implementation Plan: LLM as the Interviewer (it asks the questions)
- Learn: the live call screen (U8f)
- ._provider_call
- Mic
- U5d: topic order per input case vs U5n's shipped prompts
- Learn: Adding interview roles (designer, qa, devops)
- Call
- Feature: Role-Based Access Control (single JWT)
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- hints_of
- types.py
- safe_fetch.py
- Feature: U8c1 — Turn-taking and timing
- ErrorResponse
- Slices in detail
- U0 baselines
- Implementation Plan: Error Handling
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- test_answer_interview.py
- test_evals.py
- interviewer_v13_json.md
- Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- realtime_livekit.py
- Implementation: Eval runs in Langfuse (scores + datasets)
- Implementation: U8b2b — Repeat, finish on feedback, measure
- Learn: the interviewer agent that runs a saved interview (U8b2a)
- test_list_users.py
- interviews_agent_main.py
- Learn: Turn-taking and timing in a live voice interview (U8c1)
- Implementation Plan: U8b1 — Live token route
- Implementation Plan: Follow-up Questions (decide / write split)
- Implementation Plan: Interview History List (backend)
- profile_evals.py
- Learn: Splitting the interviews dependency wiring
- Implementation Plan: U8b2a — The agent runs a saved interview
- _RoutedChatModel
- _Tts
- test_llm_fixture.py
- Slices in detail
- test_job_description_summary.py
- SynthesisResult
- CandidateProfile
- Learn: Langfuse experiments for the interviews evals
- Learn: a ticket into one LiveKit room (U8b1 live token route)
- pytest
- Learn: Résumé upload and the candidate profile (Slice 8c)
- Implementation: Split interviews_dependencies.py by responsibility
- AppLogs
- LogCapture
- _StderrHandler
- Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)
- Any
- .complete
- lf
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
- `Edge Cases` --references--> `get_chat_model()`  [INFERRED]
  docs/features/ai-module-restructure/spec.md → app/ai/ai_dependencies.py
- `6. Try it yourself` --references--> `get_tracer()`  [INFERRED]
  docs/features/split-interviews-dependencies/learnings.md → app/ai/ai_dependencies.py
- `6. Try it yourself` --references--> `EmbeddingSizeError`  [INFERRED]
  docs/features/u3b2-retrieval/learnings.md → app/ai/embeddings/embeddings_contract.py
- `Skills Consulted During Implementation` --references--> `GoogleEmbedder`  [INFERRED]
  docs/features/u3b2-retrieval/task.md → app/ai/embeddings/embeddings_google.py
- `Assumptions to verify (external system behaviour)` --references--> `run_name()`  [INFERRED]
  docs/features/langfuse-experiments/spec.md → app/ai/evals/evals_runs.py

## Import Cycles
- None detected.

## Communities (445 total, 67 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.05
Nodes (58): ChatGoogleGenerativeAI, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+50 more)

### Community 1 - "test_retry.py"
Cohesion: 0.14
Nodes (42): anyio_lowlevel, parse_retry_after(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, 5. What can go wrong, anyio_backend(), Clock, fields(), make_policy() (+34 more)

### Community 2 - "test_generation_arms.py"
Cohesion: 0.09
Nodes (53): KnowledgeRepository, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, ProviderChatModel, `route` is one provider, or a function from the call's system prompt to the…, AlignedEmbedder (+45 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.12
Nodes (58): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http() (+50 more)

### Community 4 - "interviews_rag_evals.py"
Cohesion: 0.04
Nodes (96): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, presumption_hits(), Indexes of the questions that contain a presumption phrase (case-insensitive…, ArmInterview, ArmSummary, _check_verdict(), competencies_of() (+88 more)

### Community 5 - "errors.py"
Cohesion: 0.07
Nodes (53): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+45 more)

### Community 6 - "Feature: U8b2a — The agent runs a saved interview"
Cohesion: 0.15
Nodes (11): Blockers, Constraints, Defaults chosen without asking (overrule at review), Feature: U8b2a — The agent runs a saved interview, Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (41): extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, How many different job-ad terms the text contains; repeats count once., At most `limit` characters, cut at the last whitespace so no word is split;… (+33 more)

### Community 8 - "InterviewsRepository"
Cohesion: 0.02
Nodes (120): Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin, Base, HistorySortColumn (+112 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (49): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+41 more)

### Community 10 - "test_settings_base.py"
Cohesion: 0.08
Nodes (40): LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., BaseSettings, Base of every settings group. Several groups share one `.env`, so each ignores…, SettingsGroup, _Aggregate (+32 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (36): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+28 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "build_context_manager"
Cohesion: 0.05
Nodes (52): Task, lifespan(), FastAPI, build_context_manager(), FullHistory, A main-question write that carries the interview's own data: reference notes…, `prompts` maps a strategy name to a prompt version (the eval runner's --prompt,…, WindowLedger (+44 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.08
Nodes (45): attempt(), _parse(), Response, The first channel's best transcript (blank for silence) and the reported audio…, anyio_backend(), audio(), Clock, listen_body() (+37 more)

### Community 16 - "test_interviews_config.py"
Cohesion: 0.14
Nodes (20): os, fixture, `AiSettings` built from the env vars given, on top of a valid default provider;…, settings_with(), _settings(), env(), fixture, MonkeyPatch (+12 more)

### Community 17 - "get_logger"
Cohesion: 0.10
Nodes (38): get_logger(), Logger, log_retrieval(), log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, Which reference notes an interview got at start: mode, count, scores, how many…, AsyncBaseTransport, 5. What can go wrong (+30 more)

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
Cohesion: 0.10
Nodes (26): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, InterviewListOut (+18 more)

### Community 27 - "test_env_startup.py"
Cohesion: 0.26
Nodes (12): in_temp_dir(), fixture, MonkeyPatch, parametrize, Path, Server startup refuses an unknown or misspelled key in `.env`, naming it (spec…, The lifespan reads `.env` from the current directory; CI has none, so each test…, test_a_lowercase_spelling_of_a_known_name_passes() (+4 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.13
Nodes (53): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, 5. What can go wrong, 8. Check your understanding, interview(), post() (+45 more)

### Community 29 - "LLMBadResponseError"
Cohesion: 0.11
Nodes (36): EmbeddingKind, EmbeddingSizeError, StrEnum, The embedding contract features code against, separate from the chat model. An…, A vector of another length than configured. Vectors of different sizes can't be…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, LLMBadResponseError, A 200 whose body is unusable (not JSON, no choices, blank text). Not transient,… (+28 more)

### Community 30 - "test_feedback_contract.py"
Cohesion: 0.16
Nodes (36): assess_evidence(), compute_overall(), parse_score_reply(), The pre-check, before any LLM call: enough main questions have a real answer to…, The score call's closed JSON, checked against the interview it scored. Raises…, The mean of every criterion score of every main question, rounded half up to…, 6. Try it yourself, parametrize (+28 more)

### Community 31 - "interviews_evals.py"
Cohesion: 0.10
Nodes (43): anyio_from_thread, ContextManager, _add_usage(), _case_inputs(), CaseResult, Check, check_decision(), DecisionSummary (+35 more)

### Community 32 - "test_reference_note_context.py"
Cohesion: 0.11
Nodes (41): estimate_tokens(), default_strategy(), everything(), fingerprint(), golden_inputs(), inputs(), manager_for(), max_profile() (+33 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.09
Nodes (52): 5. What can go wrong, 9. Still open, 5. What can go wrong, call(), chain(), parametrize, switches(), test_a_request_error_does_not_switch_so_a_bad_key_is_not_hidden() (+44 more)

### Community 35 - "interviews_constants.py"
Cohesion: 0.10
Nodes (35): parse_decision_reply(), The decide call suggests; the code still applies the follow-up cap and the time…, Data, FollowUpAction, FollowUpGap, What an interviewer write carries beyond the job description; it picks the…, What the decide call may answer (a closed list: anything else is an invalid…, The one clear gap a follow-up targets. Closed, so the write call gets app data,… (+27 more)

### Community 36 - "Completed Steps"
Cohesion: 0.05
Nodes (66): One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, Step, log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip (+58 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.09
Nodes (47): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+39 more)

### Community 38 - "retrieval_run_scores"
Cohesion: 0.18
Nodes (22): One retrieval case's outcome: the ranking by meaning and its metrics, the…, The run's averages, as the console prints them: an errored case counts as a…, retrieval_run_scores(), RetrievalRow, case(), CaseKind, parametrize, Profile cases in the retrieval eval (resume-aware-interview Step 9c; seam S5).… (+14 more)

### Community 39 - "interviews_knowledge_utils.py"
Cohesion: 0.07
Nodes (51): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, _hash(), _listed(), load_corpus() (+43 more)

### Community 40 - "setup_logging"
Cohesion: 0.13
Nodes (19): _formatter(), _json(), _json_renderer(), Path, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), Constraints, Affected Files & Patterns (+11 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_live_caller.py"
Cohesion: 0.16
Nodes (12): struct, nearest_rank(), Result, anyio_backend(), fixture, The parts of the scripted caller (live_caller.py) that need no room: the WAV…, Every reading is later than the one before, so "before" and "after" never tie., test_every_pause_is_in_range_and_a_pause_answer_has_no_wait_phrase() (+4 more)

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "llm"
Cohesion: 0.03
Nodes (105): ChatChain, Ordered `(provider name, chat model)` pairs; the first is the primary., complete_chat(), complete_structured(), Any, ChatModel, NamedTuple, Runnable (+97 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.09
Nodes (29): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links (+21 more)

### Community 48 - "test_profile_read_resume.py"
Cohesion: 0.16
Nodes (29): _content(), Image, make_pdf(), A PDF with one page per list. `encrypt` adds a standard security handler whose…, Rect, Text, test_a_long_resume_is_cut_at_the_cap_and_the_log_says_so(), one_column() (+21 more)

### Community 49 - "test_request_context.py"
Cohesion: 0.07
Nodes (19): Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, Architecture & Design, fastapi_responses, Receive, Scope, Send (+11 more)

### Community 50 - "DeepgramSynthesizer"
Cohesion: 0.04
Nodes (66): build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, _google_chat_model(), BaseChatModel, Attempted, What one call returned, plus how many attempts and how long it took (for the…, _DeepgramAdapter, T (+58 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.17
Nodes (37): decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap(), test_a_maximum_interview_stays_under_the_limit_and_beats_full_history_once_it_outgrows_the_window() (+29 more)

### Community 52 - "QuestionCategory"
Cohesion: 0.13
Nodes (34): _check_question(), HeaderSplit, InterviewerReply, _normalized(), parse_interviewer_reply(), parse_streamed_reply(), BaseModel, NamedTuple (+26 more)

### Community 53 - "Implementation Plan: Interview Room (backend)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: Interview Room (backend), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.15
Nodes (36): 5. What can go wrong, Open Questions, fail(), error(), import_url(), long_posting(), page(), paste() (+28 more)

### Community 56 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal, Known limits (+7 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.07
Nodes (66): _Interview, The interview as plain values, read before the claim's commit expires the…, Call, group_requests(), _int(), NamedTuple, The events of each request, oldest request first (the id is on every line of…, One `llm_call` line, with the size the context builder estimated for its input… (+58 more)

### Community 58 - "test_ranking_verdict.py"
Cohesion: 0.12
Nodes (36): GroupVariety, _print_group_verdicts(), ranking_verdict(), RankingReport, A U5n sheet: the verdict and topic variety of each input case, from the run's…, Do the notes help? Shown only when the notes arm (C) was ranked first in…, A group's topic variety: per arm, the mean over its setups of the distinct…, `groups`: setup -> input case; `competencies`: arm -> setup -> each repeat's… (+28 more)

### Community 59 - "test_rag_evals.py"
Cohesion: 0.08
Nodes (44): _non_negative_seconds(), _parser(), _positive(), ArgumentParser, build_sheet(), distractor_outranks(), filter_baseline(), Collection (+36 more)

### Community 60 - "test_tracing_routes.py"
Cohesion: 0.11
Nodes (9): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient (+1 more)

### Community 61 - "auth_header"
Cohesion: 0.08
Nodes (28): auth_header(), _header(), Bearer header for a user; pass role to mint a token whose role claim differs…, answer(), _answer(), anyio_backend(), clock(), live_token() (+20 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.08
Nodes (34): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD, PromptEntry, PromptRegistry, PromptSource, check() (+26 more)

### Community 64 - "interviews_feedback.py"
Cohesion: 0.08
Nodes (53): build_threads(), _check_lengths(), Evidence, FeedbackThread, _has_markup(), _normalized(), BaseModel, NamedTuple (+45 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.08
Nodes (56): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 1. Why it exists, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 8. Check your understanding, 9. Still open (+48 more)

### Community 66 - "interviews_route.py"
Cohesion: 0.06
Nodes (69): alias, AnswerControllerDep, Permission, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), answer_question(), answer_question_stream(), generate_feedback() (+61 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.09
Nodes (66): Each active note's roles and levels, by note key: who can be given it (the eval…, case_set_problems(), ExtraSetup, _label_problems(), load_gaps(), load_postings(), Posting, _posting_case() (+58 more)

### Community 69 - "test_live_summary.py"
Cohesion: 0.10
Nodes (44): _counts(), _left_out_reason(), lines_since(), LiveSummary, LiveUsage, main(), _models(), _ms() (+36 more)

### Community 70 - "auth_dependencies.py"
Cohesion: 0.03
Nodes (119): ConflictError, ForbiddenError, InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, hash_password() (+111 more)

### Community 71 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 72 - "interview_report.py"
Cohesion: 0.11
Nodes (28): render_text(), html_target(), main(), Path, UUID, Print the cost, effectiveness and efficiency of the interviewer. Numbers and…, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order. (+20 more)

### Community 73 - "test_chat_contract.py"
Cohesion: 0.12
Nodes (28): Build, StreamOutcome, _collect(), _fake_stream(), _gemini(), _gemini_stream(), Profile, AIMessageChunk (+20 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.12
Nodes (16): 5. What can go wrong, test_a_signing_failure_is_the_realtime_error_without_the_library_text(), code(), fixture, POST /interviews/{id}/live-token: a short-lived LiveKit token for one…, An owner with a started backend interview: (owner, session_id)., started(), test_404_409_and_429_never_dispatch() (+8 more)

### Community 75 - "test_speech.py"
Cohesion: 0.10
Nodes (22): 5. What can go wrong, test_a_transcription_fills_every_result_field(), answered(), assert_hidden(), code(), fixture, GET /interviews/{id}/questions/{qid}/speech and /messages/{mid}/speech: the…, An owner with a started backend interview: (owner, session_id, first question). (+14 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "interviews_answer_service.py"
Cohesion: 0.03
Nodes (165): anyio_to_thread, InterviewerUnavailableError, ProfileRequiredError, QuestionNotCurrentError, An interview asked to use the candidate's profile, and there is none to use…, Every LLM provider failed (or the reply was unusable) before a question could…, current_request_id(), log_stream_summary() (+157 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.15
Nodes (19): _appears(), keep(), _normalized(), _phone_or_keep(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, The text with email addresses and phone numbers replaced by placeholders;…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, scrub_contacts() (+11 more)

### Community 79 - "Langfuse"
Cohesion: 0.12
Nodes (14): Skill Feedback, Submission options, 1. Langfuse API via CLI, 2. Langfuse Documentation, 2a. Documentation Index (llms.txt), 2b. Fetch Individual Pages as Markdown, 2c. Search Documentation, Core Principles (+6 more)

### Community 80 - "test_chat_stream.py"
Cohesion: 0.10
Nodes (39): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, BaseCallbackHandler, 1. Why it exists, 3. When to use it, 5. What can go wrong, 6. Try it yourself, Learn: the interview calls on LangChain (U3b1) (+31 more)

### Community 81 - "read_resume"
Cohesion: 0.14
Nodes (28): make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), _clean(), Exception, NamedTuple, Why a file was refused; `reason` is short and machine-readable (logged, never…, _read_docx() (+20 more)

### Community 82 - "FakeProvider"
Cohesion: 0.12
Nodes (33): Reply, FakeProvider, last_line(), long_case(), main(), noted(), reply(), run_case() (+25 more)

### Community 83 - "sheet_context"
Cohesion: 0.20
Nodes (10): What a ranker judges the questions against: the interview's setup, the full job…, sheet_context(), 7. What surprised me / measurements, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04), Eval log, Fresh sheet (step 8): A vs P, ranked by the maintainer (2026-12-03), Step 7: the new setups, reviewed by the maintainer (2026-12-03) (+2 more)

### Community 84 - "topic_order_verdicts"
Cohesion: 0.05
Nodes (54): _arm_pins(), _pinned_context(), PinnedPrompts, Versions an arm pins on the stream route's variants; None leaves a variant on…, The versions an arm pins; None sends what the registry routes., U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), Why a section can't serve as a rubric. Judging an answer needs one Strong and… (+46 more)

### Community 85 - "interviews_report_render.py"
Cohesion: 0.14
Nodes (27): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+19 more)

### Community 86 - "fake_reply"
Cohesion: 0.10
Nodes (33): Condense a long job description once, so later calls send less…, extract_profile(), ExtractionFailedError, ChatModel, Exception, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the…, Raises ExtractionFailedError, or EmptyProfileError when a valid reply holds no…, Skills Consulted (+25 more)

### Community 87 - "interviews_job_url_utils.py"
Cohesion: 0.14
Nodes (16): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+8 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.06
Nodes (79): The turn is saved: the saved reaction and the next question, or on completion…, SpeakAfterSave, 5. What can go wrong, 5. What can go wrong, 7. What surprised me, Let every ready task run (a few loop turns), so a test sees the effect of the…, settle(), parametrize (+71 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.15
Nodes (29): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+21 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 93 - "AiSettings"
Cohesion: 0.06
Nodes (66): AiSettings, model_validator, Path, Self, Build every group from the environment and `env_file` (`None`: the environment…, App, database and auth settings. Every other group lives with its owner: the AI…, Settings, check_env_file() (+58 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "test_interviewer_messages.py"
Cohesion: 0.15
Nodes (20): interviewer_input_messages(), job_description_block(), Untrusted text, fenced as data. Tags inside it are neutralised so it can't…, The interview's reference notes, fenced as data like the job description, most…, Everything after the system prompt: the job description as user data (with the…, reference_notes_block(), prompt(), parametrize (+12 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.12
Nodes (36): KnowledgeChunkScope, One (role, level) a chunk applies to. Rows instead of array columns, so the…, Store one chunk with its scopes, retiring the row it replaces, in one commit (a…, _embed(), ingest_corpus(), IngestCounts, IngestError, Exception (+28 more)

### Community 98 - "load_registry"
Cohesion: 0.12
Nodes (31): load_registry(), Path, StrEnum, _read(), Status, _entry(), ok(), fixture (+23 more)

### Community 99 - "InterviewCall"
Cohesion: 0.07
Nodes (32): InterviewCall, VoiceEvent, The opening line, then the question as saved. Both can be spoken over; only…, A final transcript of the candidate's speech (`speech_ended_at`: when it ended,…, While the candidate is speaking the timer waits, so a long answer is never cut…, Numbers for the call's usage line, never what was said: wait phrases heard,…, The candidate left: gathered speech is dropped; a turn already submitted is…, A turn already submitted is given `turn_drain_seconds` to finish saving before… (+24 more)

### Community 100 - "Web"
Cohesion: 0.20
Nodes (5): fixture, Request, Response, The outside world of a test: which names resolve where, what each host serves,…, Web

### Community 101 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 102 - "FakeClient"
Cohesion: 0.09
Nodes (23): The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_with_a_prompt_link_links_its_generation_to_the_prompt(), test_a_call_without_a_link_has_no_prompt_field(), test_a_disabled_tracer_records_nothing(), test_a_failed_call_records_an_error_with_the_error_class(), test_a_langfuse_failure_never_fails_the_call() (+15 more)

### Community 103 - "typing"
Cohesion: 0.05
Nodes (76): anyio, log_switch(), Logger, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, One event per hand-over: provider names and the error class only, never text., _finish_reason(), AIMessage, BaseChatModel (+68 more)

### Community 104 - "exception_handlers.py"
Cohesion: 0.20
Nodes (21): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+13 more)

### Community 105 - "test_create_interview.py"
Cohesion: 0.17
Nodes (18): parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_different_users_each_keep_their_own_in_progress_session(), test_failure_while_saving_questions_rolls_everything_back() (+10 more)

### Community 106 - "test_feedback_evals.py"
Cohesion: 0.18
Nodes (18): main(), Step 8 of the feedback plan: the feedback eval task (`--task feedback`). The…, run_main(), scores_on(), test_a_langfuse_outage_does_not_change_the_run(), test_a_single_run_posts_no_spread(), test_cases_run_in_file_order_so_the_senior_case_finds_its_junior_pair(), test_each_run_carries_both_prompts_and_its_settings() (+10 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.06
Nodes (40): _json_event(), LogEvent, parse_log(), Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).…, The requests that logged this session, oldest first: the start, then one…, Reads both log formats, so a log that rotated mid-change (`app.log.1` text,…, _split_fields() (+32 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "test_tracing.py"
Cohesion: 0.04
Nodes (41): build_tracer(), On only when both keys are set. `environment` labels every trace: the caller…, Baseline Failures, Commit message suggestion, Completed Steps, Implementation: Langfuse Tracing, Known Issues, Links (+33 more)

### Community 111 - "test_answer_stream.py"
Cohesion: 0.04
Nodes (53): Save one whole turn in one commit: advance the session, the answer, the…, Deviations from Plan, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself (+45 more)

### Community 112 - "InvalidReplyError"
Cohesion: 0.17
Nodes (23): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, 7. What surprised me (+15 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "decision"
Cohesion: 0.21
Nodes (22): 5. What can go wrong, Deviations from Plan, decision(), labelled_cases(), The trace id the fake gives a case in the given repeat's run (write and stream…, run_decide(), scores_on(), test_a_failed_decision_shows_the_verdict_the_decision_and_the_expected_one() (+14 more)

### Community 115 - "ReferenceNote"
Cohesion: 0.12
Nodes (27): merge_note_rankings(), A note an interview was given: what the question writer sees (competency and…, The quota merge: job-description notes first, then at most `profile_slots`…, ReferenceNote, Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md) (+19 more)

### Community 116 - "profile_schema.py"
Cohesion: 0.16
Nodes (24): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, BaseModel, The candidate profile: what a résumé becomes, what is stored, and what the API… (+16 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_stream_turn.py"
Cohesion: 0.10
Nodes (43): FakeStream, NamedTuple, A scripted streamed reply: these chunks (each after `delay` seconds), then…, collect(), collect_failed(), follow_up_json(), inputs(), kinds() (+35 more)

### Community 120 - "Tracer"
Cohesion: 0.03
Nodes (100): AbstractContextManager, final_line(), The console's last line: which Langfuse runs to open, or why nothing was…, ExperimentRun, Any, NamedTuple, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a… (+92 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.15
Nodes (27): embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small…, 15 cases with the kinds the label rules require: most expect API design first;… (+19 more)

### Community 124 - "profile_reply.py"
Cohesion: 0.11
Nodes (27): clean_profile(), fit(), ModelProfile, ModelProject, ModelRole, BaseModel, The contract for the profile-extraction reply, and the check that enforces it.…, A schema-valid reply made safe to store: trimmed and cut to the caps, blanks… (+19 more)

### Community 125 - "test_realtime_livekit.py"
Cohesion: 0.14
Nodes (16): decode(), _dispatcher(), _FakeDispatchApi, issuer(), Exception, fixture, The token the issuer signs, decoded with the test secret the way LiveKit would…, Stands in for `LiveKitAPI`: an async context manager whose… (+8 more)

### Community 126 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links (+7 more)

### Community 127 - "FakeTranscriber"
Cohesion: 0.11
Nodes (12): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, FakeTranscriber, Scripted transcripts (text, a full result, or an error), one per call; records…, The speech-to-text seam of a test: a scripted transcriber and a fresh per-test…, LiveKit refuses to send the agent. (+4 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "ChatMessage"
Cohesion: 0.05
Nodes (37): ChatMessage, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, chat_messages(), ChatTrace, Any, BaseMessage, TraceLabels (+29 more)

### Community 131 - "PromptStore"
Cohesion: 0.06
Nodes (42): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, build_prompt_store(), PromptStore, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built… (+34 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.12
Nodes (29): Limits, thresholds and messages of the résumé upload (resume-upload spec)., _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship() (+21 more)

### Community 134 - "test_feedback_turn.py"
Cohesion: 0.16
Nodes (22): Clock, generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, score(), score_inputs(), score_json(), SlowFirstCall (+14 more)

### Community 135 - "Blind ranking"
Cohesion: 0.06
Nodes (33): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid, Setup notes-qa-junior (+25 more)

### Community 136 - "test_prompt_sync.py"
Cohesion: 0.20
Nodes (16): parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing(), test_check_exits_non_zero_on_edited_text_naming_route_and_version_and_writes_nothing(), test_check_reports_a_routed_version_that_was_never_pushed() (+8 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "interviews_schema.py"
Cohesion: 0.09
Nodes (40): JobTextFormat, MessageKind, MessageRole, StrEnum, Transcript item kinds: a question comes from interview_questions, the other two…, Which clipboard copy the client sent: the HTML one when the browser has it (its…, interview_out(), InterviewsController (+32 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "test_tracing_lifespan.py"
Cohesion: 0.20
Nodes (7): fastapi_testclient, The app lifespan runs the prompt check before anything else (prompt-registry…, The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 142 - "Grader"
Cohesion: 0.22
Nodes (17): case(), Grader, A fake provider: scores every criterion `value`, quoting the start of each…, run_feedback_case(), test_a_case_in_its_band_passes_every_check(), test_a_passing_case_has_no_hints(), test_a_provider_error_is_the_cases_error(), test_a_template_text_hint_tells_a_rate_limit_from_a_bad_text() (+9 more)

### Community 143 - "check_prompts"
Cohesion: 0.14
Nodes (28): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 5. What can go wrong (+20 more)

### Community 144 - "note_parsing.py"
Cohesion: 0.14
Nodes (14): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), is_rubric_warning() (+6 more)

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
Cohesion: 0.07
Nodes (42): langchain_message(), prompt_template(), Any, BaseMessage, Our message as a LangChain message object (never a `("role", "text")` tuple:…, What the template sends for `values`, in our message shape: the system text,…, The system message from a prompt's `{{name}}` text, then the history through a…, render_messages() (+34 more)

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 151 - "test_decide.py"
Cohesion: 0.06
Nodes (37): ContextReport, ContextTooLargeError, _log(), Exception, NamedTuple, Even with every droppable entry gone the input is over the strategy's limit., decide(), ChatModel (+29 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: U8a — LiveKit spike"
Cohesion: 0.11
Nodes (18): Baseline Failures, Changes Made, Check results, Completed Steps, Debug Log, Findings, Implementation: U8a — LiveKit spike, Known Issues (+10 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.12
Nodes (29): embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job…, retrieval_lines() (+21 more)

### Community 156 - "FeedbackEvalCase"
Cohesion: 0.11
Nodes (17): Band, feedback_dataset_items(), FeedbackEvalCase, FeedbackEvalQuestion, FeedbackEvalTurn, load_feedback_cases(), Any, BaseModel (+9 more)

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
Cohesion: 0.12
Nodes (38): Acknowledge, CallRefused, The agent can't run this room. `reason`: `bad_room`, `not_found` or…, Spoken at once when an answer is submitted; never saved., Where one turn's time went, in ms (None when the turn never reached that…, TurnStages, candidate_rows(), finish_interview() (+30 more)

### Community 161 - "FeedbackCaseResult"
Cohesion: 0.18
Nodes (18): criterion_spread(), feedback_hints_for(), feedback_scores_for(), feedback_trace_output(), FeedbackCaseResult, level_gap_check(), _print_case(), The pair's check, or None when there is nothing to compare: no pair, or either… (+10 more)

### Community 162 - "Embedder"
Cohesion: 0.06
Nodes (33): Embedder, Protocol, `top_k_by_input` is how many notes each input case gets (0 = none; default the…, 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding (+25 more)

### Community 163 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.11
Nodes (16): UUID, The user's stored profile for an interview prompt, read live (never copied onto…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me (+8 more)

### Community 164 - "StreamedTurn"
Cohesion: 0.14
Nodes (11): Affected Files & Patterns, _next(), parse_sse(), NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, Split a text/event-stream body into (event, data) pairs; returns them and the…, Builds a reply in the exact shape the interviewer LLM must produce. (+3 more)

### Community 165 - "audio_container"
Cohesion: 0.28
Nodes (13): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+5 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "interviews_agent_call.py"
Cohesion: 0.04
Nodes (45): _ms(), Played, Clock, NamedTuple, Protocol, StrEnum, The live interviewer's rules, with no LiveKit in them (U8b2a): what to say on…, How a spoken line went, as far as LiveKit reported it: when its first audio… (+37 more)

### Community 169 - "test_start_with_profile.py"
Cohesion: 0.22
Nodes (17): 5. What can go wrong, embedder(), first_question(), profile_of(), fixture, Starting an interview with the candidate's profile (resume-aware-interview Step…, A synthetic profile whose every free-text field carries `marker`, so a leak…, sent() (+9 more)

### Community 170 - "summarize_job_description"
Cohesion: 0.21
Nodes (16): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), llm_lines(), no_retry_waits(), fixture, parametrize, The job-description summary on the LangChain layer… (+8 more)

### Community 171 - "build_usage_report"
Cohesion: 0.13
Nodes (25): A running note is optional model output about the latest answer; it is sent…, The job-description summary replaces the original on every later call, so it…, validate_note(), validate_summary(), EvalTurn, build_usage_report(), interviewer_history(), Answered questions with their answers (and the model's note on each), in… (+17 more)

### Community 172 - "test_follow_ups.py"
Cohesion: 0.08
Nodes (38): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split) (+30 more)

### Community 173 - "4. How it works"
Cohesion: 0.11
Nodes (20): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+12 more)

### Community 174 - "Feature: Interview History List (backend)"
Cohesion: 0.17
Nodes (15): total(), Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal (+7 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.07
Nodes (28): Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, SpeechSettings, SttSettings, TtsSettings, 6. Try it yourself, 7. What surprised me (+20 more)

### Community 178 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.07
Nodes (26): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+18 more)

### Community 179 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): 13. Phase 2 real runs (yours), Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 180 - "hint_for"
Cohesion: 0.20
Nodes (10): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the…, reason_codes(), test_a_rate_limit_hint_says_it_is_not_a_quality_problem(), test_every_other_failure_has_a_hint() (+2 more)

### Community 181 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 182 - "test_chat_factory.py"
Cohesion: 0.12
Nodes (22): LlmSettings, ProviderConfig, BaseModel, One listed provider, resolved from its vendor settings., Assertion edits for renamed setting paths (AC10), Final results (2026-11-29), field_validator, langchain_google_genai (+14 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "Implementation: U8c1 — Turn-taking and timing"
Cohesion: 0.06
Nodes (24): on_user_state(), JobContext, Interrupt what is playing now and anything queued behind it (LiveKit's…, Counts LiveKit's end-of-turn model failures for one call. LiveKit exposes them…, TurnDetectorFailures, 7. Live run (maintainer), Baseline Failures, Changes Made (+16 more)

### Community 185 - "app_logs"
Cohesion: 0.13
Nodes (15): Completed Steps, Deviations from Plan, Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: U1 structlog (structured JSON logs), Overview, Project Rules Applied (+7 more)

### Community 186 - "tests/conftest.py"
Cohesion: 0.09
Nodes (30): health_check(), CurrentUserDep, sqlalchemy_pool, structlog, tempfile, raise_conflict(), raise_crash(), raise_db_down() (+22 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.26
Nodes (11): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, result(), start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds() (+3 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "InterviewerInputs"
Cohesion: 0.06
Nodes (81): ChatModel, UUID, The streamed write step (interviewer_v5): the question is shown as it is…, One streamed attempt: the question's text chunks (never the CATEGORY line),…, `write` for interviewer_v5, streamed: question text as Deltas, then the Written…, stream_draft(), stream_write(), InterviewerInputs (+73 more)

### Community 190 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.09
Nodes (20): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+12 more)

### Community 191 - "profile_service.py"
Cohesion: 0.05
Nodes (61): get_db(), get_service(), get_answer_controller(), get_answer_service(), ChatModel, Depends, build_live_turn_service(), open_unit() (+53 more)

### Community 193 - "test_reply_contract.py"
Cohesion: 0.23
Nodes (22): follow_up(), parse(), parametrize, reply(), test_a_bad_note_is_dropped_but_the_question_is_kept(), test_a_field_other_than_question_category_and_note_is_still_rejected(), test_a_follow_up_in_a_behavioral_only_interview_keeps_the_behavioral_category(), test_a_follow_up_is_accepted_without_a_category_and_inherits_the_parents() (+14 more)

### Community 203 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.12
Nodes (15): 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U2 — One tenacity retry policy for the AI call layer, Known Issues (+7 more)

### Community 207 - "interviews_feedback_controller.py"
Cohesion: 0.09
Nodes (22): feedback_out(), FeedbackController, UUID, End-of-interview feedback: request -> FeedbackService, stored row ->…, The feedback and True when generated now (201), False when it was already…, What the client sees. Scores and text only once generated, so a half-written or…, get_feedback_controller(), FeedbackEvidenceOut (+14 more)

### Community 210 - "Implementation: U8b2a — The agent runs a saved interview"
Cohesion: 0.13
Nodes (14): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U8b2a — The agent runs a saved interview, Known Issues, Links, Open Questions (+6 more)

### Community 212 - "run"
Cohesion: 0.27
Nodes (15): call_lines(), decision(), outcomes(), run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build(), test_a_reply_that_breaks_the_schema_is_retried() (+7 more)

### Community 220 - "QuestionMoved"
Cohesion: 0.08
Nodes (27): _Marks, Outage, UUID, VoiceEvent, QuestionMoved, The question was answered elsewhere (a lost race): the current question, or the…, The turn failed and nothing was saved. `code` is a stable code, never text from…, Yields `Acknowledge` first, then exactly one closing event; a repeat request… (+19 more)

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
Cohesion: 0.07
Nodes (30): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+22 more)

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
Nodes (15): 9 -> 10. Stop: user-run comparison evals, Baseline Failures, Check results, Completed Steps, Current Step, Debug Log, Implementation: U3a LangChain foundation + first chains, Known Issues (+7 more)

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
Cohesion: 0.31
Nodes (16): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried() (+8 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "Implementation Plan: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.15
Nodes (11): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: U8b2b — Repeat, finish on feedback, measure, Overview, Plan Review, Project Rules Applied, Ready to Implement (+3 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 249 - "interviews_job_url_service.py"
Cohesion: 0.08
Nodes (36): _decode(), Response, Scheme, credentials, port and every resolved address. Returns the address to…, One hop: a page, or the redirect's Location to check next., Header charset, else a <meta> charset, else UTF-8; never raises (bad bytes…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError, SafeFetcher (+28 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - ".validate"
Cohesion: 0.06
Nodes (30): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, Exception, A refusal (exit 2): the message says what to do., SyncError, 15. User-run checks (waiting on the user), Baseline Failures (+22 more)

### Community 252 - "test_note_rubric_warnings.py"
Cohesion: 0.25
Nodes (13): header(), parametrize, Rubric checks at ingest (U5d step 1; AC1, EC1-EC3): a section judges an answer…, test_a_section_with_one_strong_and_one_weak_answer_has_no_warning(), test_each_problem_is_its_own_warning_and_the_section_is_still_ingested(), test_lowercase_words_in_a_sentence_are_not_answers(), test_neither_strong_nor_weak_is_one_warning_naming_both(), test_no_strong_answer_is_one_warning() (+5 more)

### Community 253 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 255 - "test_layers.py"
Cohesion: 0.06
Nodes (60): ast, 1. Why it exists, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+52 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "build_live_stt"
Cohesion: 0.21
Nodes (13): build_live_stt(), build_live_tts(), The Deepgram plugins the live agent worker plugs into its LiveKit session:…, Streaming transcription for the call; None without a Deepgram key., The interviewer's voice for the call; None without a Deepgram key., livekit_plugins, STT, anyio (+5 more)

### Community 258 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 259 - "JobRole"
Cohesion: 0.06
Nodes (81): prompt_registry(), The app's registry, loaded once per process., InterviewType, JobRole, Level, EvalSetup, FeedbackEvalSetup, ExtraSetupFields (+73 more)

### Community 260 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 261 - "Implementation: U8b1 — Live token route"
Cohesion: 0.15
Nodes (12): Baseline Failures, Commit message suggestion, Implementation: U8b1 — Live token route, Links, Open Questions, Review, Skills Consulted During Implementation, Status (+4 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - ".with_structured_output"
Cohesion: 0.17
Nodes (10): Approaches Considered, FakeChatReply, FakeStreamReply, AIMessage, Any, BaseMessage, BaseModel, ChatGenerationChunk (+2 more)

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
Cohesion: 0.08
Nodes (36): alembic_config, KnowledgeChunk, _eligible(), Database access for the reference-note corpus. No business rules: which rows to…, Active chunks scoped to this role (or every role) and this level. Role and…, cosine_similarity(), 1 = same direction (same meaning), 0 = unrelated, -1 = opposite. Length is…, cuewise-be (+28 more)

### Community 270 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+5 more)

### Community 271 - "test_posting_summaries.py"
Cohesion: 0.29
Nodes (13): fill_summaries(), main(), ChatModel, Path, The postings with a summary added where there was none, and one message per…, save_postings(), posting(), The posting-summaries command (U5a): the app's own summary call, once per… (+5 more)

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

### Community 293 - "test_get_interview.py"
Cohesion: 0.15
Nodes (5): fixture, parametrize, An owner with one started 3-question interview; returns (owner, POST response…, started(), test_interview_routes_document_error_responses()

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "User"
Cohesion: 0.08
Nodes (36): NotFoundError, User, UUID, A user by id, for callers that already hold a verified id (the live agent: the…, Response, UUID, The interview voice adapter, HTTP side: request -> VoiceService, domain result…, The clip with the media type the synthesizer reported, never a hardcoded one.… (+28 more)

### Community 296 - "Feature: Follow-up Questions (decide / write split)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Follow-up Questions (decide / write split), Functional, Goal, Non-Functional (+6 more)

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.05
Nodes (30): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+22 more)

### Community 298 - "run_scenario"
Cohesion: 0.22
Nodes (8): run_scenario(), _Agent, _Mic, Stands in for the microphone: nothing is played or waited for, only counted., Speaks (is loud) once the mic has said `after` clips., test_an_agent_that_never_answers_has_no_delay(), test_an_agent_that_speaks_during_the_pause_is_early(), test_an_agent_that_waits_for_the_last_words_is_not_early()

### Community 299 - "RecordingClient"
Cohesion: 0.12
Nodes (10): submit_the_same_answer_elsewhere(), fresh_limiter(), happy(), owner(), fixture, Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, Fake wall clock for the claim token and the stale takeover., recording() (+2 more)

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

### Community 304 - "Role"
Cohesion: 0.32
Nodes (14): Role, ground_profile(), The profile with every short item the source text does not contain dropped, and…, profile(), parametrize, ground_profile: short items the model returned must appear in the text it was…, test_a_profile_whose_items_all_appear_is_unchanged(), test_an_invented_skill_is_dropped_and_counted() (+6 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.14
Nodes (28): anyio_backend(), _Broken, code_of(), fixture, parametrize, The speech gateway: the generic half of every speech call (checks, vendor…, A vendor adapter with a bug: it raises something that isn't an LLMError., stt_lines() (+20 more)

### Community 309 - "LLMResult"
Cohesion: 0.03
Nodes (108): LLMResult, BuiltContext, _usage_details(), FeedbackNotFoundError, InterviewNotCompletedError, _Attempts, CallUsage, FeedbackGenerator (+100 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.17
Nodes (11): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+3 more)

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
Cohesion: 0.23
Nodes (15): LevelGroup, Reactions are warmer for people early in their career and briefer for…, pick_reaction(), Random, A predefined, neutral acknowledgement for the answer just given; never the same…, pick(), parametrize, test_a_one_entry_pool_still_works() (+7 more)

### Community 316 - "test_knowledge_ingest_cli.py"
Cohesion: 0.10
Nodes (27): main(), _parser(), ArgumentParser, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions (+19 more)

### Community 317 - ".generate"
Cohesion: 0.25
Nodes (9): FeedbackInProgressError, _Claim, _Outcome, Any, NamedTuple, UUID, The feedback, generated now (True) or already stored (False). A stored result…, Too little to assess (the code's pre-check, or the model's flag): final, with… (+1 more)

### Community 318 - "test_eval_runs.py"
Cohesion: 0.07
Nodes (47): _evaluation(), git_commit(), notes_fingerprint(), Any, CompletedProcess, Score, What every eval task moved onto Langfuse experiments shares (langfuse-…, Run every case once, in order, as one Langfuse experiment run; whatever the run… (+39 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "test_generation_eval.py"
Cohesion: 0.12
Nodes (35): Read your filled-in sheet, print how often each arm ranked first, then post…, run_ranking(), arm_of(), corpus(), fill(), generated(), lf(), posted() (+27 more)

### Community 322 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.07
Nodes (29): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+21 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "split_wait_phrase"
Cohesion: 0.08
Nodes (38): Stop the line playing now and any queued behind it. True when a line was…, is_repeat_request(), _plain_words(), Lowercase, punctuation (apostrophes too) removed, single spaces: "Didn’t catch…, A short text holding a listed repeat phrase as whole words asks to hear the…, A transcript that ends with a wait phrase ("let me think") gives the words…, split_wait_phrase(), Affected Files & Patterns (+30 more)

### Community 325 - "Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.17
Nodes (11): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 330 - "Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Functional, Goal, Non-Functional, Out of Scope (+4 more)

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

### Community 335 - "Feature: Settings refactor (grouped, owned by their users)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Feature: Settings refactor (grouped, owned by their users), Functional, Goal, Non-Functional, Out of Scope, Problem (+4 more)

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - ".routes"
Cohesion: 0.08
Nodes (28): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+20 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "test_retry_budget.py"
Cohesion: 0.11
Nodes (21): as_chain(), BaseChatModel, A bare chat model (tests, a single provider) is a chain of one., 2. Building the model: `ai/llm/llm_factory.py`, `ai/llm/llm_chain.py`: the provider chain, anyio_backend(), Clock, counting() (+13 more)

### Community 341 - "RetryPolicy"
Cohesion: 0.02
Nodes (98): EmbeddingResult, BaseModel, GoogleEmbedder, Any, BaseTransport, Response, attempt(), invoke() (+90 more)

### Community 344 - "live_caller.py"
Cohesion: 0.38
Nodes (11): build_clips(), clock(), main(), part_a(), part_b(), part_c(), _pause(), _phrase() (+3 more)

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

### Community 365 - "Feature: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: Interview Feedback and Scoring (Slice 6), Functional, Goal, Non-Functional, Out of Scope (+4 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (23): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+15 more)

### Community 368 - "Feature: Start an Interview (backend)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: Start an Interview (backend), Functional, Goal, Non-Functional, Out of Scope (+4 more)

### Community 369 - "AgentAudio"
Cohesion: 0.22
Nodes (3): AgentAudio, What the agent's audio track did: when it was loud and for how long. Pure, so…, test_agent_audio_counts_only_loud_frames()

### Community 370 - "Learn: A prompt registry with Langfuse Prompt Management (U4)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (+1 more)

### Community 371 - "run_task"
Cohesion: 0.27
Nodes (13): console_number(), run_task(), test_a_failed_check_is_scored_false_with_its_detail(), test_a_provider_error_scores_the_case_failed_and_errored_with_the_class(), test_a_write_result_shows_the_reply_and_the_notes_but_no_expected_action(), test_a_write_run_per_repeat_carries_what_produced_it(), test_each_case_shows_what_was_judged(), test_every_check_is_scored_on_each_write_case() (+5 more)

### Community 372 - "interviews/conftest.py"
Cohesion: 0.03
Nodes (132): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_agent_dispatcher(), get_chat_model(), get_room_token_issuer(), get_synthesizer(), get_tracer(), get_transcriber() (+124 more)

### Community 373 - "Setup strong-backend-mid-no-jd+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid-no-jd+resume, X, Y

### Community 374 - "Setup strong-backend-mid+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid+resume, X, Y

### Community 375 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b), Known Issues, Links, Skills Consulted During Implementation, Status (+4 more)

### Community 376 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+6 more)

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "LLMError"
Cohesion: 0.04
Nodes (99): LLMError, LLMRateLimitError, LLMRequestError, LLMServerError, LLMTimeoutError, Exception, Base for every provider failure. `retryable` marks faults that may pass on…, 5xx or a dropped connection: the provider's side failed. (+91 more)

### Community 380 - "Implementation: Error Handling"
Cohesion: 0.17
Nodes (11): Baseline Failures, Implementation: Error Handling, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status, Suggested Commit (+3 more)

### Community 381 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.25
Nodes (8): Baseline Failures, Baseline Failures, Known Issues, Test Results, Baseline Failures, Baseline Failures, Baseline Failures, test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only()

### Community 382 - "profile_resume_files.py"
Cohesion: 0.17
Nodes (11): _escape(), _fill(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, Color, docx, docx_oxml, docx_oxml_ns (+3 more)

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "Implementation Plan: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Learning Log (`learnings.md`), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 385 - "Learn: the live call screen (U8f)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 386 - "._provider_call"
Cohesion: 0.31
Nodes (6): _message(), AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 387 - "Mic"
Cohesion: 0.38
Nodes (3): Mic, A microphone that never goes silent on the wire: waiting is done by feeding…, Feed silence until `done()` or `timeout` seconds; True when `done()` came first.

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 390 - "Call"
Cohesion: 0.24
Nodes (6): RemoteParticipant, Call, listen(), Self, One interview: started through the API, joined as its owner, with a microphone…, Track

### Community 391 - "Feature: Role-Based Access Control (single JWT)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Edge Cases, Feature: Role-Based Access Control (single JWT), Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 392 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 393 - "hints_of"
Cohesion: 0.26
Nodes (12): hints_of(), mentions(), The hints on one case's result in Langfuse., test_a_cut_off_reply_hints_at_max_tokens_before_quality(), test_a_provider_error_hints_that_it_is_not_a_quality_problem(), down(), down(), test_a_reply_that_does_not_parse_hints_at_the_format() (+4 more)

### Community 394 - "types.py"
Cohesion: 0.18
Nodes (8): downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, portable_vector(), Column types shared by every module., A fixed-size vector column: pgvector's `vector(size)` on Postgres, a JSON list…, pgvector_sqlalchemy, sqlalchemy_types, TypeEngine

### Community 395 - "safe_fetch.py"
Cohesion: 0.09
Nodes (17): FetchError, is_public_address(), BaseTransport, Exception, Fetch a web page whose address a user chose, without letting that user reach…, True only for a globally routable unicast address., codecs, 1. Why it exists (+9 more)

### Community 396 - "Feature: U8c1 — Turn-taking and timing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c1 — Turn-taking and timing, Functional, Goal, Non-Functional (+5 more)

### Community 397 - "ErrorResponse"
Cohesion: 0.24
Nodes (11): ErrorResponse, Affected Files & Patterns, Requirements (no spec.md: requirement and edge-case IDs are defined here), Acceptance Criteria, Project Conventions, Project Conventions, Acceptance Criteria, Acceptance Criteria (+3 more)

### Community 398 - "Slices in detail"
Cohesion: 0.18
Nodes (11): Slice 10: Provider fallback chain, Slice 1: Answer → reply (no streaming), Slice 2: Prompts as data + injection safety, Slice 3: Structured follow-up decisions, Slice 4: SSE streaming, Slice 5: Evals (the habit, made repeatable), Slice 7: Eval maturity (trust the judge, catch regressions), Slice 9: Tool use and agents (+3 more)

### Community 399 - "U0 baselines"
Cohesion: 0.18
Nodes (10): Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines, U5a baselines (new retrieval case set; notes vs no notes) (+2 more)

### Community 400 - "Implementation Plan: Error Handling"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Testing Strategy (+2 more)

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

### Community 407 - "test_evals.py"
Cohesion: 0.10
Nodes (35): check_reply(), check_streamed_reply(), load_cases(), pause_for(), Path, Rule checks for one reply. Text checks look at the parsed question, or at the…, check_reply for interviewer_v5's streamed format: the CATEGORY line, then the…, Seconds to wait between cases: what `--pause-seconds` asked for, else the… (+27 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 410 - "realtime_livekit.py"
Cohesion: 0.14
Nodes (18): build_agent_dispatcher(), build_room_token_issuer(), Room tokens for live voice; None unless the LiveKit URL, key and secret are all…, Sends the interviewer agent into a room on every join; None unless the LiveKit…, LiveKitAgentDispatcher, LiveKitTokenIssuer, LiveKit room tokens, signed locally (no network call). The grant is the least a…, Asks LiveKit to send the named agent into a room (explicit dispatch). A token's… (+10 more)

### Community 411 - "Implementation: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Deviations from Plan, Implementation: Eval runs in Langfuse (scores + datasets), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 412 - "Implementation: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.07
Nodes (28): Run each sample-rate conversion a call uses once, before any call starts. On…, warm_up_resamplers(), 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+20 more)

### Community 413 - "Learn: the interviewer agent that runs a saved interview (U8b2a)"
Cohesion: 0.18
Nodes (9): The interview behind a room name. Sync DB read: the agent runs it in a worker…, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: the interviewer agent that runs a saved interview (U8b2a) (+1 more)

### Community 414 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

### Community 415 - "interviews_agent_main.py"
Cohesion: 0.04
Nodes (90): AgentServer, AgentSession, AgentSessionUsage, attach_events(), on_close(), on_error(), on_participant_left(), spawn() (+82 more)

### Community 416 - "Learn: Turn-taking and timing in a live voice interview (U8c1)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Turn-taking and timing in a live voice interview (U8c1)

### Community 417 - "Implementation Plan: U8b1 — Live token route"
Cohesion: 0.18
Nodes (10): Approaches Considered, Blockers & Resolutions, Implementation Plan: U8b1 — Live token route, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 418 - "Implementation Plan: Follow-up Questions (decide / write split)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Follow-up Questions (decide / write split), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 419 - "Implementation Plan: Interview History List (backend)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Interview History List (backend), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 420 - "profile_evals.py"
Cohesion: 0.10
Nodes (30): pacer(), wait(), `wait()` sleeps `pause` seconds on every call but the first. Called before each…, build_file(), case_scores(), CaseResult, EvalCase, load_cases() (+22 more)

### Community 421 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

### Community 422 - "Implementation Plan: U8b2a — The agent runs a saved interview"
Cohesion: 0.20
Nodes (9): Approaches Considered, Architecture & Design, Implementation Plan: U8b2a — The agent runs a saved interview, Overview, Plan Review, Project Rules Applied, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 423 - "_RoutedChatModel"
Cohesion: 0.20
Nodes (9): Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat(), run_stream_case(), test_a_streamed_provider_error_fails_the_case_without_crashing() (+1 more)

### Community 424 - "_Tts"
Cohesion: 0.20
Nodes (5): The text-to-speech seam of a test: a scripted synthesizer and a fresh per-test…, LiveKit refuses to send the agent., No LiveKit configured for dispatching., No synthesizer configured (DEEPGRAM_API_KEY blank)., _Tts

### Community 425 - "test_llm_fixture.py"
Cohesion: 0.33
Nodes (9): _ask(), parametrize, The `llm` fixture (U3b1): the chat model the app gets serves every task,…, _streamed(), test_a_scripted_error_reaches_the_chat_model_caller_unchanged(), test_one_write_script_serves_blocking_and_streamed_calls_in_order(), test_the_chat_model_routes_by_system_prompt(), test_the_summary_goes_to_its_own_chat_fake() (+1 more)

### Community 426 - "Slices in detail"
Cohesion: 0.13
Nodes (14): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, Slices in detail, U0: Baselines (+6 more)

### Community 427 - "test_job_description_summary.py"
Cohesion: 0.33
Nodes (6): parametrize, stored_session(), test_a_long_job_description_is_summarised_once_and_used_in_every_call(), test_a_short_or_missing_job_description_makes_no_extra_call(), test_an_unusable_summary_keeps_the_original_and_the_interview_starts(), test_summary_usage_is_logged_with_its_own_prompt_version()

### Community 428 - "SynthesisResult"
Cohesion: 0.25
Nodes (5): BaseModel, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip., SynthesisResult, test_a_synthesis_fills_every_result_field()

### Community 429 - "CandidateProfile"
Cohesion: 0.16
Nodes (22): CandidateProfile, ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple, Scoring an extracted profile against a hand-labelled synthetic résumé (resume-…, score_profile() (+14 more)

### Community 431 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

### Community 432 - "Learn: a ticket into one LiveKit room (U8b1 live token route)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: a ticket into one LiveKit room (U8b1 live token route)

### Community 433 - "pytest"
Cohesion: 0.18
Nodes (9): pytest, parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions(), parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms() (+1 more)

### Community 434 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 435 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.04
Nodes (45): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Knowledge-base RAG for the question writer (Slice 8a), Architecture & Design (+37 more)

### Community 436 - "AppLogs"
Cohesion: 0.20
Nodes (4): AppLogs, LoggedLine, One JSON line of the log file, read the way older tests read a log record:…, _shown()

### Community 437 - "LogCapture"
Cohesion: 0.29
Nodes (4): StringIO, LogCapture, Path, What the real logging pipeline wrote during a test: the file's JSON lines and…

### Community 438 - "_StderrHandler"
Cohesion: 0.33
Nodes (4): Writes to whatever `sys.stderr` is at the time of the write (test runners and…, _StderrHandler, setter, TextIO

### Community 439 - "Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)"
Cohesion: 0.33
Nodes (5): 1. Why it exists, 2. What it is, 3. When to use it, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)

### Community 442 - "lf"
Cohesion: 0.67
Nodes (3): lf(), fixture, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse…

## Knowledge Gaps
- **1751 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1746 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3836 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **67 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `test_langchain_behaviour.py`, `ChatMessage`, `PromptStore`, `interviews_rag_evals.py`, `test_generation_arms.py`, `test_feedback_turn.py`, `InterviewsRepository`, `test_summary_evals.py`, `test_prompt_sync.py`, `test_tracing_lifespan.py`, `test_decide.py`, `test_evals.py`, `Implementation: Eval runs in Langfuse (scores + datasets)`, `test_feedback_endpoint.py`, `test_env_startup.py`, `interviews_evals.py`, `test_live_turn_service.py`, `Embedder`, `FakeChatModel`, `Completed Steps`, `profile_evals.py`, `summarize_job_description`, `RecordingClient`, `llm`, `LLMResult`, `test_ranking_verdict.py`, `test_tracing_routes.py`, `InterviewerInputs`, `test_eval_runs.py`, `profile_service.py`, `prompts_sync.py`, `test_generation_eval.py`, `How to evaluate an AI feature: from the command to the fix`, `test_retrieval_case_set.py`, `interviews_answer_service.py`, `test_chat_stream.py`, `FakeProvider`, `run`, `RetryPolicy`, `fake_reply`, `ProfileLLM`, `test_prompt_store.py`, `FakeClient`, `typing`, `test_feedback_evals.py`, `test_retrieval_eval.py`, `test_tracing.py`, `decision`, `interviews/conftest.py`, `test_write.py`, `LLMError`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Why does `LLMError` connect `LLMError` to `ChatMessage`, `interviews_rag_evals.py`, `errors.py`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `InterviewsRepository`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `test_decide.py`, `LLMBadResponseError`, `interviews_evals.py`, `FakeChatModel`, `interviews_constants.py`, `Completed Steps`, `User`, `summarize_job_description`, `SynthesisResult`, `llm`, `DeepgramSynthesizer`, `Implementation: Follow-up Questions (decide / write split)`, `QuestionCategory`, `LLMResult`, `test_gateway.py`, `test_rag_evals.py`, `InterviewerInputs`, `FakeEmbedder`, `interviews_route.py`, `interviews_answer_service.py`, `test_chat_stream.py`, `FakeProvider`, `RetryPolicy`, `fake_reply`, `Cuewise BE — Project Instructions`, `test_knowledge_ingest.py`, `typing`, `test_stream_turn.py`, `Implementation: U3b1 Interview calls on LangChain`, `FakeTranscriber`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Why does `User` connect `User` to `interviews_route.py`, `auth_dependencies.py`, `InterviewsRepository`, `tests/conftest.py`, `interviews_schema.py`, `test_create_interview.py`, `interviews_answer_service.py`, `uuid`, `interviews_feedback_controller.py`, `interviews/conftest.py`, `LLMResult`, `interviews_job_url_service.py`, `PageParams`, `.generate`, `profile_service.py`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Are the 57 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 57 INFERRED edges - model-reasoned connections that need verification._
- **Are the 32 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 32 INFERRED edges - model-reasoned connections that need verification._
- **Are the 64 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 64 INFERRED edges - model-reasoned connections that need verification._
- **Are the 100 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 100 INFERRED edges - model-reasoned connections that need verification._
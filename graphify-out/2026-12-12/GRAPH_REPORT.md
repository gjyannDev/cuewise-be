# Graph Report - cuewise-be  (2026-12-12)

## Corpus Check
- 726 files · ~789,411 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 14 file(s) not represented in the graph (top: .jsonl 5, (none) 4, .example 1)

## Summary
- 10360 nodes · 28291 edges · 484 communities (415 shown, 69 thin omitted)
- Extraction: 79% EXTRACTED · 21% INFERRED · 0% AMBIGUOUS · INFERRED: 5896 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9c2bed72`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- test_retry.py
- test_generation_arms.py
- test_interview_report.py
- test_ranking_verdict.py
- errors.py
- FakeClient
- interviews_job_url_service.py
- .build
- test_summary_evals.py
- interviews_feedback_dependencies.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- interviews_rag_evals.py
- test_deepgram.py
- LiveAgentSettings
- RateLimiter
- test_safe_fetch.py
- AnswerService
- AiSettings
- cuewise-be
- pagination.py
- 5. What can go wrong
- test_feedback_endpoint.py
- JobRole
- decode_token
- interviews_evals.py
- ContextManager
- Feature: Layered Modules (route -> controller -> service -> repository)
- FakeChatModel
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- Completed Steps
- test_profile_eval_metrics.py
- RetrievalCase
- QuestionTurn
- Implementation Steps
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- run_scenario
- Blind ranking
- llm
- test_transcribe.py
- Settings
- pytest
- 4. How it works
- build_context_manager
- test_context_strategies.py
- Learn: Layered architecture (route -> controller -> service -> repository)
- EmbeddingKind
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- prompt_template
- read_rankings
- test_live_turn_service.py
- build_chat_model
- Rules
- prompts_sync.py
- interviews_feedback_service.py
- FakeEmbedder
- test_feedback_contract.py
- test_profile_routes.py
- test_retrieval_case_set.py
- test_live_summary.py
- User
- test_job_url_utils.py
- main
- test_chat_stream.py
- test_live_token.py
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- CandidateProfile
- scrub_contacts
- Feature: Start an Interview (backend)
- logging.py
- test_profile_read_resume.py
- FakeProvider
- failed
- topic_order_verdicts
- test_follow_ups.py
- Implementation Steps
- interviews_feedback.py
- test_agent_call.py
- Embedder
- test_prompt_store.py
- test_evals.py
- Cuewise BE — Project Instructions
- test_settings_base.py
- Langfuse Observability
- test_stream_turn.py
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- load_registry
- InterviewCall
- check_prompts
- test_profile_redaction.py
- read_resume
- InterviewerInputs
- decision
- test_create_interview.py
- Implementation: Follow-up Questions (decide / write split)
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- test_tracing.py
- test_answer_stream.py
- Implementation: U3a LangChain foundation + first chains
- Langfuse
- interviews_posting_summaries.py
- ReferenceNote
- Implementation: U5n — Make the notes help
- The fundamentals
- Langfuse Implementation Notes
- FakeSynthesizer
- test_eval_runs.py
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- InputCase
- summarize_job_description
- interviews_report_render.py
- Implementation: AI module restructure
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Implementation: C2 — Custom Interviewer page
- PromptStore
- Judge Calibration
- 4. How it works
- test_feedback_turn.py
- Blind ranking
- get_logger
- Prompt Engineering
- test_live_caller.py
- Langfuse Implementation Notes
- interviews_knowledge_utils.py
- interviews_knowledge_ingest.py
- Feature: Context Management for the Interview LLM Calls
- Implementation: T1 — Time-based interviews
- Langfuse v4 project migration
- Judge Calibration
- SafeFetcher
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
- test_chat_contract.py
- Implementation Plan: U8c3 — Fallback to the old voice flow
- Feature: U8c3 — Fallback to the old voice flow
- Implementation Plan: U8f — Live call screen
- Implementation: Split interviews_dependencies.py by responsibility
- Implementation: LLM as the Interviewer (it asks the questions)
- exception_handlers.py
- test_custom_interview.py
- Implementation Plan: U8c1 — Turn-taking and timing
- Implementation Plan: C2 — Custom Interviewer page
- test_reply_contract.py
- Feature: U8b2a — The agent runs a saved interview
- FakeSpeaker
- Blind ranking
- profile_evals.py
- Feature: U1 structlog (structured JSON logs)
- live_caller.py
- 2. What it is
- Tracer
- DeepgramSynthesizer
- ChatTrace
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: U8c1 — Turn-taking and timing
- test_prompt_sync.py
- LLMServerError
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- Platform and DevOps practice
- Implementation Plan: T1 — Time-based interviews
- Implementation: Context Management for the Interview LLM Calls
- types.py
- users_utils.py
- Implementation Plan: Context Management for the Interview LLM Calls
- Feature: U8c2 — Barge-in
- Feature: U3b1 Interview calls on LangChain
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
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- Design fundamentals
- DevOps fundamentals
- Test strategy and quality leadership
- Quality assurance basics
- Writing a knowledge-base note (guide)
- test_profile_context.py
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- Implementation Plan: U8b2a — The agent runs a saved interview
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Call
- Implementation Plan: Three New Interview Roles (designer, qa, devops)
- Feature: U5n — Make the notes help
- .validate
- test_note_rubric_warnings.py
- Feature: AI module restructure (`app/ai/` by capability)
- test_layers.py
- Feature: Job URL (Slice 8b)
- turn
- interviews_schema.py
- FollowUpAction
- Feature: C1 — Custom interviews in the backend
- test_realtime_livekit.py
- feedback_score_v1.md
- auth_header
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
- Implementation Plan: U4 Prompt Registry
- Implementation: Prompt Registry
- RecordingClient
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- Implementation: Three New Interview Roles (designer, qa, devops)
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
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
- fixture
- Feature: U5d — Focus the questions
- Implementation: Settings refactor (grouped, owned by their users)
- CallOpened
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
- Learn: the interviewer agent that runs a saved interview (U8b2a)
- Learn: the fallback to the old voice flow (U8c3)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Learn: Knowledge-base RAG for the question writer (Slice 8a)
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
- db
- U5n: notes per input case vs the notes-on baseline
- ._provider_call
- Learn: the live call screen (U8f)
- FeedbackGenerator
- bind_log_context
- U5d: topic order per input case vs U5n's shipped prompts
- QuestionCategory
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- log_llm_call
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- test_topic_order_routing.py
- KnowledgeRepository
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
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- Learn: custom interviews in the backend (C1)
- test_log_context.py
- Implementation: U8b2b — Repeat, finish on feedback, measure
- test_answer_with_profile.py
- .with_structured_output
- test_agent_livekit.py
- Project
- LLMResult
- build_usage_report
- Implementation Plan: Error Handling
- ._ordered
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- Learnings: U5n — Make the notes help
- ._generate
- FakeTranscriber
- StreamedTurn
- Feature: Interview Feedback and Scoring (Slice 6)
- test_keyterms.py
- Feature: U8f — Live call screen
- typing
- Feature: C2 — Custom Interviewer page
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- AI Engineering Upgrade Path (Cuewise)
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Learn: Adding interview roles (designer, qa, devops)
- resilience_retry.py
- Implementation: Eval runs in Langfuse (scores + datasets)
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)
- Langfuse CI/CD
- Implementation Plan: Split interviews_dependencies.py by responsibility
- Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- sortable
- Implementation: U3b2 — Retrieval on LangChain
- livekit_protocol_room
- _Usage
- Implementation: Error Handling
- Feature: Role-Based Access Control (single JWT)
- Learn: A prompt registry with Langfuse Prompt Management (U4)
- Implementation Plan: Résumé-aware interview (Slice 8d)
- Learn: Résumé upload and the candidate profile (Slice 8c)
- profile_extract_v1.md
- Feature: SSE Streaming of the Interview Turn (Slice 4)
- .load
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- Langfuse CI/CD
- ErrorResponse
- Implementation Plan: Interview Room (backend)
- Implementation Plan: U3b1 Interview calls on LangChain
- run_task
- test_list_users.py
- question_count_for_minutes
- test_job_description_summary.py
- 5. What can go wrong
- Learn: feedback for custom interviews (C3)
- Learn: Splitting the interviews dependency wiring
- Learn: time-based interviews (T1)
- Learn: counting barge-in (a candidate cutting a question short)
- Learn: Langfuse experiments for the interviews evals
- feedback_score_v3.md
- feedback_write_v2.md
- Learn: The `app/ai/` package (AI code organised by capability)
- Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)
- test_shipped_corpus.py
- get_now
- U3b2 (retrieval on LangChain) vs. the baseline
- U3a (LangChain foundation) vs. the baselines
- LabelledModel
- ._generate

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
- `Affected Files & Patterns` --references--> `build_embedder()`  [INFERRED]
  docs/features/ai-module-restructure/plan.md → app/ai/embeddings/embeddings_factory.py
- `Eval log` --references--> `GoogleEmbedder`  [INFERRED]
  docs/features/u3b2-retrieval/learnings.md → app/ai/embeddings/embeddings_google.py
- `Skills Consulted During Implementation` --references--> `GoogleEmbedder`  [INFERRED]
  docs/features/u3b2-retrieval/task.md → app/ai/embeddings/embeddings_google.py

## Import Cycles
- None detected.

## Communities (484 total, 69 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.08
Nodes (44): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, Any, chunks(), chunks(), _Flaky (+36 more)

### Community 1 - "test_retry.py"
Cohesion: 0.14
Nodes (42): anyio_lowlevel, parse_retry_after(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, 5. What can go wrong, anyio_backend(), Clock, fields(), make_policy() (+34 more)

### Community 2 - "test_generation_arms.py"
Cohesion: 0.10
Nodes (50): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, ProviderChatModel, `route` is one provider, or a function from the call's system prompt to the…, AlignedEmbedder, backend_notes(), notes_of(), fixture (+42 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.10
Nodes (65): analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http(), emit_start(), html_for() (+57 more)

### Community 4 - "test_ranking_verdict.py"
Cohesion: 0.11
Nodes (44): group_verdicts(), GroupVariety, _post_judgements(), _print_group_verdicts(), ranking_verdict(), RankingReport, A U5n sheet: the verdict and topic variety of each input case, from the run's…, Read your filled-in sheet, print how often each arm ranked first, then post… (+36 more)

### Community 5 - "errors.py"
Cohesion: 0.04
Nodes (94): get_synthesizer(), get_transcriber(), Request, Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when no Deepgram key is configured…, _cause(), _check_audio(), _log() (+86 more)

### Community 6 - "FakeClient"
Cohesion: 0.09
Nodes (23): The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_that_never_reached_the_model_still_records_its_failure(), test_a_call_with_a_prompt_link_links_its_generation_to_the_prompt(), test_a_call_without_a_link_has_no_prompt_field(), test_a_disabled_tracer_records_nothing(), test_a_failed_call_records_an_error_with_the_error_class() (+15 more)

### Community 7 - "interviews_job_url_service.py"
Cohesion: 0.11
Nodes (37): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, JobTextFormat, Which clipboard copy the client sent: the HTML one when the browser has it (its… (+29 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.07
Nodes (50): wait(), Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary() (+42 more)

### Community 10 - "interviews_feedback_dependencies.py"
Cohesion: 0.04
Nodes (74): get_chat_model(), get_tracer(), ChatModel, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); a disabled tracer when the lifespan…, get_db(), get_answer_controller(), get_answer_service() (+66 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.13
Nodes (30): answered(), history(), ids_of(), parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Start `n` interviews in a row; returns their ids newest first (each start…, started_ids(), test_a_column_sorts_by_its_stored_value_with_ties_newest_first() (+22 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "interviews_rag_evals.py"
Cohesion: 0.05
Nodes (80): ArmInterview, ArmSummary, _check_verdict(), competencies_of(), distractor_outranks(), filter_baseline(), generation_item(), generation_run_scores() (+72 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.08
Nodes (42): attempt(), anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber() (+34 more)

### Community 16 - "LiveAgentSettings"
Cohesion: 0.09
Nodes (36): FeedbackSettings, LiveAgentSettings, model_validator, Self, End-of-interview feedback: a score call, then a write call, under one budget…, The live interviewer agent (U8b2a). The owner wait is an estimate, not a…, Acceptance Criteria, Blockers (+28 more)

### Community 17 - "RateLimiter"
Cohesion: 0.25
Nodes (8): RateLimiter, Count one request for `key`: None when allowed, else whole seconds until its…, Clock, test_a_new_window_allows_again(), test_allows_the_limit_then_refuses_with_the_seconds_left(), test_each_key_has_its_own_window(), test_refused_hits_do_not_extend_the_window(), test_retry_after_is_at_least_one_second()

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.11
Nodes (45): FetchedPage, Response, Refused before connecting, or the network side failed (DNS, timeout,…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError, UrlUnreachableError, FakeResolver, fetcher() (+37 more)

### Community 19 - "AnswerService"
Cohesion: 0.03
Nodes (129): AnswerControllerDep, QuestionNotCurrentError, current_request_id(), log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, Delta, PhaseChanged, The next chunk of the question being written (shown as it arrives). (+121 more)

### Community 20 - "AiSettings"
Cohesion: 0.08
Nodes (38): AiSettings, ProviderConfig, BaseModel, The speech vendor (Deepgram): one key and base URL serve both directions. No…, One listed provider, resolved from its vendor settings., SpeechSettings, build_synthesizer(), build_transcriber() (+30 more)

### Community 26 - "pagination.py"
Cohesion: 0.11
Nodes (21): Page, page_params(), BaseModel, Query, Offset pagination shared by every list endpoint, so clients see one query…, UsersController, get_controller(), get_service() (+13 more)

### Community 27 - "5. What can go wrong"
Cohesion: 0.20
Nodes (16): 5. What can go wrong, Acceptance criteria trace, _example_names(), test_env_example_lists_exactly_the_variables_the_groups_read(), in_temp_dir(), fixture, MonkeyPatch, parametrize (+8 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.11
Nodes (68): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, Known Issues, 5. What can go wrong, assert_no_pasted_text(), custom_interview(), fresh_limiter(), happy() (+60 more)

### Community 29 - "JobRole"
Cohesion: 0.05
Nodes (86): InterviewType, JobRole, Level, EvalSetup, FeedbackEvalSetup, ExtraSetupFields, Gap, BaseModel (+78 more)

### Community 30 - "decode_token"
Cohesion: 0.07
Nodes (49): InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, create_token(), decode_token(), Any (+41 more)

### Community 31 - "interviews_evals.py"
Cohesion: 0.07
Nodes (66): anyio_from_thread, _action_and_gap(), _add_usage(), _case_inputs(), CaseResult, dataset_items(), dataset_name(), decide_run_scores() (+58 more)

### Community 32 - "ContextManager"
Cohesion: 0.08
Nodes (49): ContextManager, Task, WindowLedger, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong (+41 more)

### Community 33 - "Feature: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.18
Nodes (10): Blockers, Constraints, Edge Cases, Feature: Layered Modules (route -> controller -> service -> repository), Goal, Out of Scope, Problem, Project Conventions (+2 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.06
Nodes (84): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, BaseCallbackHandler, 5. What can go wrong, 5. What can go wrong, call(), chain(), anyio (+76 more)

### Community 35 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.06
Nodes (36): Testing Strategy, 15. Evals, fault check and graph, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan (+28 more)

### Community 36 - "Completed Steps"
Cohesion: 0.08
Nodes (39): One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, Step, Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip, EligibleChunk, NamedTuple (+31 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.08
Nodes (51): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+43 more)

### Community 38 - "RetrievalCase"
Cohesion: 0.09
Nodes (36): ExtraSetup, The run's averages, as the console prints them: an errored case counts as a…, A generation-only setup (not a shared eval case): the injection and mismatch…, retrieval_run_scores(), RetrievalCase, Affected Files & Patterns, Approaches Considered, Architecture & Design (+28 more)

### Community 39 - "QuestionTurn"
Cohesion: 0.08
Nodes (34): An earlier question as the model would have written it. A follow-up was written…, interviewer_input_messages(), job_description_block(), main_numbers(), NamedTuple, QuestionTurn, One answered question as the interviewer LLM sees it (reactions are app copy,…, The main-question number of each turn: a follow-up shares the number of the… (+26 more)

### Community 40 - "Implementation Steps"
Cohesion: 0.09
Nodes (38): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_agent_dispatcher(), get_room_token_issuer(), Built once at startup (app lifespan); None when LiveKit is not configured or…, Built once at startup (app lifespan); None when LiveKit is not configured or…, AgentDispatcher, Protocol (+30 more)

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

### Community 45 - "llm"
Cohesion: 0.11
Nodes (20): Plan Review, Acceptance Criteria, Deviations from Plan, Blockers & Resolutions, Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted, Overview, Project Rules Applied, Ready to Implement (+12 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "Settings"
Cohesion: 0.05
Nodes (45): App, database and auth settings. Every other group lives with its owner: the AI…, Settings, 1. Why it exists, Blockers, Constraints, Edge Cases, Feature: Settings refactor (grouped, owned by their users), Functional (+37 more)

### Community 48 - "pytest"
Cohesion: 0.10
Nodes (27): is_repeat_request(), _plain_words(), Lowercase, punctuation (apostrophes too) removed, single spaces: "Didn’t catch…, A short text holding a listed repeat phrase as whole words asks to hear the…, A transcript that ends with a wait phrase ("let me think") gives the words…, split_wait_phrase(), Affected Files & Patterns, pytest (+19 more)

### Community 49 - "4. How it works"
Cohesion: 0.11
Nodes (20): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+12 more)

### Community 50 - "build_context_manager"
Cohesion: 0.07
Nodes (49): build_context_manager(), A main-question write that carries the interview's own data: reference notes…, `prompts` maps a strategy name to a prompt version (the eval runner's --prompt,…, SummaryInputs, WithInterviewData, Affected Files & Patterns, Approaches Considered, Architecture & Design (+41 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.17
Nodes (36): decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap(), test_a_maximum_interview_stays_under_the_limit_and_beats_full_history_once_it_outgrows_the_window() (+28 more)

### Community 52 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 53 - "EmbeddingKind"
Cohesion: 0.14
Nodes (28): EmbeddingKind, StrEnum, langchain_core_embeddings, Clock, make_embedder(), _make(), handler(), ok() (+20 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.14
Nodes (37): 5. What can go wrong, fail(), error(), import_url(), _post(), long_posting(), page(), paste() (+29 more)

### Community 56 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (16): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal (+8 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.07
Nodes (61): Call, group_requests(), _int(), NamedTuple, The events of each request, oldest request first (the id is on every line of…, One `llm_call` line, with the size the context builder estimated for its input…, One HTTP request that touched an interview: the start, or one answer., Turn (+53 more)

### Community 58 - "prompt_template"
Cohesion: 0.25
Nodes (14): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, ChatPromptTemplate, parametrize, The shared prompt loader (prompt-registry AC9, EC13) and the text -> LangChain…, _system(), test_a_missing_variable_fails_before_any_model_call_naming_it(), test_an_empty_history_adds_no_messages() (+6 more)

### Community 59 - "read_rankings"
Cohesion: 0.16
Nodes (20): build_sheet(), Exception, _ranking(), _rating(), One block per setup with each arm's question set under a neutral label in a…, Every setup of the key must have one complete ranking; anything else, and any…, `fit relevance variety specificity`, whole numbers 1 to 5; relevance may be `-`…, The grading file can't be read; the message starts with the line and gives the… (+12 more)

### Community 60 - "test_live_turn_service.py"
Cohesion: 0.11
Nodes (44): Acknowledge, CallRefused, The agent can't run this room. `reason`: `bad_room`, `not_found` or…, Spoken at once when an answer is submitted; never saved., Where one turn's time went, in ms (None when the turn never reached that…, The turn is saved: the saved reaction and the next question, or on completion…, SpeakAfterSave, TurnStages (+36 more)

### Community 61 - "build_chat_model"
Cohesion: 0.11
Nodes (27): ChatChain, Ordered `(provider name, chat model)` pairs; the first is the primary., build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in…, Changes Made, Architecture & Design, Architecture & Design, langchain_google_genai (+19 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.10
Nodes (27): PromptEntry, PromptRegistry, PromptSource, check(), main(), promote(), push(), Any (+19 more)

### Community 64 - "interviews_feedback_service.py"
Cohesion: 0.10
Nodes (31): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, log_feedback_summary(), How one generation ended (generated, insufficient, failed) and what it cost.…, sum_known() (+23 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.10
Nodes (51): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, test_fake_embedder_is_deterministic_and_records_texts_kinds_and_budgets() (+43 more)

### Community 66 - "test_feedback_contract.py"
Cohesion: 0.13
Nodes (41): assess_evidence(), compute_overall(), parse_score_reply(), The pre-check, before any LLM call: enough main questions have a real answer to…, The score call's closed JSON, checked against the interview it scored. Raises…, The mean of every criterion score of every main question, rounded half up to…, Failures, Langfuse nesting (spec assumption to verify) (+33 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.15
Nodes (43): case_set_problems(), _is_short_items(), _label_problems(), posting_cases(), The raw case of every posting, and the summary case of each posting that has a…, What is wrong with the labelled set, one message each (empty = fine). With…, Every expected and distractor note exists and is eligible for the case's role…, 5. What can go wrong (+35 more)

### Community 69 - "test_live_summary.py"
Cohesion: 0.10
Nodes (49): _counts(), _left_out_reason(), lines_since(), LiveSummary, LiveUsage, main(), _models(), _ms() (+41 more)

### Community 70 - "User"
Cohesion: 0.03
Nodes (146): alias, ForbiddenError, hash_password(), verify_password(), health_check(), Permission, permissions_for(), StrEnum (+138 more)

### Community 71 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (41): extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, How many different job-ad terms the text contains; repeats count once., At most `limit` characters, cut at the last whitespace so no word is split;… (+33 more)

### Community 72 - "main"
Cohesion: 0.17
Nodes (17): html_target(), main(), Path, UUID, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order., read_log_lines(), add_session() (+9 more)

### Community 73 - "test_chat_stream.py"
Cohesion: 0.07
Nodes (46): 5. What can go wrong, 6. Try it yourself, When a client leaves mid-stream (stage 3), Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan (+38 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.05
Nodes (35): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+27 more)

### Community 75 - "test_speech.py"
Cohesion: 0.10
Nodes (23): 5. What can go wrong, test_a_transcription_fills_every_result_field(), answered(), assert_hidden(), code(), fixture, GET /interviews/{id}/questions/{qid}/speech and /messages/{mid}/speech: the…, An owner with a started backend interview: (owner, session_id, first question). (+15 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "CandidateProfile"
Cohesion: 0.12
Nodes (28): CandidateProfile, ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple, Scoring an extracted profile against a hand-labelled synthetic résumé (resume-…, score_profile() (+20 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.24
Nodes (13): _phone_or_keep(), The text with email addresses and phone numbers replaced by placeholders;…, scrub_contacts(), Match, parametrize, scrub_contacts: email addresses and phone numbers removed before the résumé…, test_a_plain_email_is_removed(), test_an_email_with_plus_dots_and_subdomains_is_removed() (+5 more)

### Community 79 - "Feature: Start an Interview (backend)"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: Start an Interview (backend), Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 80 - "logging.py"
Cohesion: 0.03
Nodes (88): AgentServer, Reading a model's JSON reply: one optional ```json fence around one JSON…, prompt_registry(), The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, The app's registry, loaded once per process., build_prompt_store(), Which text each route sends: Langfuse's, when it matches a registry version of…, Per-user cap on live-token requests. One limiter instance per process (see… (+80 more)

### Community 81 - "test_profile_read_resume.py"
Cohesion: 0.12
Nodes (36): _content(), _escape(), _fill(), Image, make_pdf(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, A PDF with one page per list. `encrypt` adds a standard security handler whose… (+28 more)

### Community 82 - "FakeProvider"
Cohesion: 0.15
Nodes (30): FakeProvider, long_case(), main(), noted(), reply(), run_case(), test_a_failed_check_is_scored_false_with_its_detail(), test_a_langfuse_outage_does_not_change_the_write_run() (+22 more)

### Community 83 - "failed"
Cohesion: 0.12
Nodes (22): check_decision(), check_reply(), check_streamed_reply(), pause_for(), Rule checks for one reply. Text checks look at the parsed question, or at the…, check_reply for interviewer_v5's streamed format: the CATEGORY line, then the…, The checks on what the candidate would read, whatever the reply format., The decide reply against the case's label; the injection check reads the raw… (+14 more)

### Community 84 - "topic_order_verdicts"
Cohesion: 0.08
Nodes (37): _arm_pins(), _grouped_for(), _pinned_context(), PinnedPrompts, Versions an arm pins on the stream route's variants; None leaves a variant on…, The versions an arm pins; None sends what the registry routes., The grouped setups an arm set runs on; empty for the older arms (they keep…, U5d: which input cases keep the topic-order prompt, from the blind ranking of… (+29 more)

### Community 85 - "test_follow_ups.py"
Cohesion: 0.25
Nodes (17): answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries(), test_a_failed_follow_up_write_ends_the_turn_and_saves_nothing() (+9 more)

### Community 86 - "Implementation Steps"
Cohesion: 0.09
Nodes (21): Blockers & Resolutions, Deviations Found During Implementation, Implementation Plan: SSE Streaming of the Interview Turn (Slice 4), Implementation Steps, Overview, Phase A: plumbing and progress events, Phase B: streaming the question text, Project Rules Applied (+13 more)

### Community 87 - "interviews_feedback.py"
Cohesion: 0.09
Nodes (57): _check_lengths(), Evidence, FeedbackThread, _has_markup(), _normalized(), parse_write_reply(), BaseModel, NamedTuple (+49 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.05
Nodes (90): Outage, The turn failed and nothing was saved. `code` is a stable code, never text from…, 5. What can go wrong, Deviations from Plan, 5. What can go wrong, 7. What surprised me, Let every ready task run (a few loop turns), so a test sees the effect of the…, settle() (+82 more)

### Community 89 - "Embedder"
Cohesion: 0.06
Nodes (34): Embedder, Protocol, 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding, Slice 8: Embeddings and RAG (split into 8a to 8e) (+26 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.14
Nodes (31): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+23 more)

### Community 91 - "test_evals.py"
Cohesion: 0.13
Nodes (29): load_cases(), Path, as_chat(), case(), experiments(), hints_of(), labelled(), mentions() (+21 more)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 93 - "test_settings_base.py"
Cohesion: 0.05
Nodes (71): LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., check_env_file(), env_names(), load_subgroups(), Any (+63 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "test_stream_turn.py"
Cohesion: 0.14
Nodes (34): InterviewerFailedError, Exception, The turn could not produce a question: the decide or the write failed (or the…, FakeStream, NamedTuple, A scripted streamed reply: these chunks (each after `delay` seconds), then…, collect(), collect_failed() (+26 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.13
Nodes (36): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, _embed(), ingest_corpus(), IngestCounts, IngestError, Exception, NamedTuple (+28 more)

### Community 98 - "load_registry"
Cohesion: 0.12
Nodes (31): load_registry(), Path, StrEnum, _read(), Status, _entry(), ok(), fixture (+23 more)

### Community 99 - "InterviewCall"
Cohesion: 0.07
Nodes (36): InterviewCall, _ms(), VoiceEvent, The opening line, then the question as saved. Both can be spoken over; only…, A final transcript of the candidate's speech (`speech_ended_at`: when it ended,…, While the candidate is speaking the timer waits, so a long answer is never cut…, Numbers for the call's usage line, never what was said: wait phrases heard,…, The candidate left: gathered speech is dropped; a turn already submitted is… (+28 more)

### Community 100 - "check_prompts"
Cohesion: 0.15
Nodes (27): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 4. How it works (+19 more)

### Community 101 - "test_profile_redaction.py"
Cohesion: 0.29
Nodes (15): assert_redacted(), assert_traced_in_full(), generations(), inputs(), anyio, resume-aware-interview Step 5: a write whose prompt carries the profile is…, A chat model replying `reply`, with the tracer riding on it as the factory…, run_stream_write() (+7 more)

### Community 102 - "read_resume"
Cohesion: 0.10
Nodes (40): build_file(), The case as the file a candidate would upload. Hidden lines are white (PDF) or…, make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), _clean(), _has_external_relationship(), Exception (+32 more)

### Community 103 - "InterviewerInputs"
Cohesion: 0.07
Nodes (66): ChatModel, UUID, The blocking write step: the interviewer writes the next question (or a follow-…, At most two attempts. Only a reply that came back but broke the contract is…, ChatModel, UUID, The streamed write step (interviewer_v5): the question is shown as it is…, One streamed attempt: the question's text chunks (never the CATEGORY line),… (+58 more)

### Community 104 - "decision"
Cohesion: 0.17
Nodes (27): 5. What can go wrong, Deviations from Plan, decision(), labelled_cases(), last_line(), The trace id the fake gives a case in the given repeat's run (write and stream…, The console lines but the last, with the measured latencies blanked., run_decide() (+19 more)

### Community 105 - "test_create_interview.py"
Cohesion: 0.16
Nodes (21): 5. What can go wrong, parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_different_users_each_keep_their_own_in_progress_session() (+13 more)

### Community 106 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.07
Nodes (26): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+18 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.08
Nodes (34): _json_event(), LogEvent, parse_log(), Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).…, The requests that logged this session, oldest first: the start, then one…, Reads both log formats, so a log that rotated mid-change (`app.log.1` text,…, _split_fields() (+26 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "test_tracing.py"
Cohesion: 0.04
Nodes (38): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+30 more)

### Community 111 - "test_answer_stream.py"
Cohesion: 0.04
Nodes (60): Save one whole turn in one commit: advance the session, the answer, the…, Affected Files & Patterns, Baseline Failures, Changes Made, Deviations from Plan, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions (+52 more)

### Community 112 - "Implementation: U3a LangChain foundation + first chains"
Cohesion: 0.12
Nodes (15): 9 -> 10. Stop: user-run comparison evals, Check results, Completed Steps, Current Step, Debug Log, Implementation: U3a LangChain foundation + first chains, Known Issues, Links (+7 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "interviews_posting_summaries.py"
Cohesion: 0.15
Nodes (27): fill_summaries(), main(), ChatModel, Path, Saves the summary of each messy posting in `retrieval_eval_postings.json`…, The postings with a summary added where there was none, and one message per…, save_postings(), load_gaps() (+19 more)

### Community 115 - "ReferenceNote"
Cohesion: 0.27
Nodes (16): merge_note_rankings(), A note an interview was given: what the question writer sees (competency and…, The quota merge: job-description notes first, then at most `profile_slots`…, ReferenceNote, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores. (+8 more)

### Community 116 - "Implementation: U5n — Make the notes help"
Cohesion: 0.05
Nodes (38): _arm_notes(), A: no notes. B: filter mode (no job description given to retrieval). C and D:…, 4 (done) → waiting for the maintainer, Baseline Failures, Check results, Current Step, Debug Log, Deviations from Plan (+30 more)

### Community 117 - "The fundamentals"
Cohesion: 0.06
Nodes (35): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+27 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "FakeSynthesizer"
Cohesion: 0.12
Nodes (11): BaseModel, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip., SynthesisResult, FakeSynthesizer, Scripted clips (bytes, a full result, or an error), one per call; records each…, The text-to-speech seam of a test: a scripted synthesizer and a fresh per-test…, LiveKit refuses to send the agent. (+3 more)

### Community 120 - "test_eval_runs.py"
Cohesion: 0.05
Nodes (64): _evaluation(), final_line(), git_commit(), notes_fingerprint(), pacer(), Any, CompletedProcess, Score (+56 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.15
Nodes (26): embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small…, 15 cases with the kinds the label rules require: most expect API design first;… (+18 more)

### Community 124 - "InputCase"
Cohesion: 0.11
Nodes (24): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, `top_k_by_input` is how many notes each input case gets (0 = none; default the…, load_generation_profiles(), load_grouped_setups(), load_profile_eval_data(), Path, The U5n set, sorted by id: the shared and U5a setups (with a job description,… (+16 more)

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

### Community 131 - "PromptStore"
Cohesion: 0.08
Nodes (23): get_prompt_store(), Request dependencies for the AI services every feature shares, built once at…, Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, PromptStore, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built…, The route's last good Langfuse text, else its routed repo version. Never does…, Exactly this registry version's repo file (an eval's `--prompt`, or a test),… (+15 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "4. How it works"
Cohesion: 0.13
Nodes (24): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _hex_lightness(), _in_reading_order() (+16 more)

### Community 134 - "test_feedback_turn.py"
Cohesion: 0.15
Nodes (32): 5. What can go wrong, assert_redacted(), Clock, generations(), generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, A chat model with the tracer riding on it as the factory attaches it, over a… (+24 more)

### Community 135 - "Blind ranking"
Cohesion: 0.06
Nodes (33): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid, Setup notes-qa-junior (+25 more)

### Community 136 - "get_logger"
Cohesion: 0.07
Nodes (31): BaseTransport, get_logger(), Logger, AsyncBaseTransport, datetime, 5. What can go wrong, fastapi_responses, parametrize (+23 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "test_live_caller.py"
Cohesion: 0.15
Nodes (13): struct, nearest_rank(), Result, anyio_backend(), fixture, The parts of the scripted caller (live_caller.py) that need no room: the WAV…, Every reading is later than the one before, so "before" and "after" never tie., test_every_pause_is_in_range_and_a_pause_answer_has_no_wait_phrase() (+5 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "interviews_knowledge_utils.py"
Cohesion: 0.06
Nodes (58): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, _hash(), _listed(), load_corpus() (+50 more)

### Community 142 - "interviews_knowledge_ingest.py"
Cohesion: 0.10
Nodes (28): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), main(), _parser(), ArgumentParser, Ingest the reference notes into the database (knowledge-base RAG). uv run…, Slices in detail (+20 more)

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

### Community 147 - "SafeFetcher"
Cohesion: 0.07
Nodes (23): is_public_address(), Scheme, credentials, port and every resolved address. Returns the address to…, One hop: a page, or the redirect's Location to check next., True only for a globally routable unicast address., SafeFetcher, get_page_fetcher(), Tests swap in a fetcher with a fake resolver and transport: no network., Client (+15 more)

### Community 148 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): 13. Phase 2 real runs (yours), Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 151 - "interviews_retrieve.py"
Cohesion: 0.08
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

### Community 156 - "test_feedback_evals.py"
Cohesion: 0.05
Nodes (93): Who wrote the feedback text: the write call, or the code's template when that…, TextSource, Check, Band, _band_check(), check_feedback(), criterion_spread(), feedback_dataset_items() (+85 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.13
Nodes (14): 9. Review gate (user), Baseline Failures, Changes Made, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links, Open Questions (+6 more)

### Community 159 - ".routes"
Cohesion: 0.08
Nodes (27): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+19 more)

### Community 160 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 161 - "test_chat_contract.py"
Cohesion: 0.12
Nodes (28): Build, StreamOutcome, _collect(), _fake_stream(), _gemini(), _gemini_stream(), Profile, AIMessageChunk (+20 more)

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
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "exception_handlers.py"
Cohesion: 0.19
Nodes (22): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+14 more)

### Community 169 - "test_custom_interview.py"
Cohesion: 0.21
Nodes (12): _feedback(), _no_llm_call(), POST /api/v1/interviews/custom: an interview made of the candidate's own pasted…, _stored(), test_a_custom_start_calls_no_model_and_stores_no_notes(), test_a_custom_start_stores_the_questions_in_order(), test_a_finished_custom_interview_gets_feedback_on_its_pasted_questions(), test_a_one_question_interview_completes_on_its_answer() (+4 more)

### Community 170 - "Implementation Plan: U8c1 — Turn-taking and timing"
Cohesion: 0.08
Nodes (22): Clock, Protocol, Done when the line has been played or interrupted. Raises when speech is not…, Stop the line playing now and any queued behind it. True when a line was…, Room, Speaker, TurnSource, Approaches Considered (+14 more)

### Community 171 - "Implementation Plan: C2 — Custom Interviewer page"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: C2 — Custom Interviewer page, Implementation Steps, Overview, Plan Review (+4 more)

### Community 172 - "test_reply_contract.py"
Cohesion: 0.08
Nodes (46): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+38 more)

### Community 173 - "Feature: U8b2a — The agent runs a saved interview"
Cohesion: 0.14
Nodes (12): Acceptance Criteria, Blockers, Constraints, Defaults chosen without asking (overrule at review), Feature: U8b2a — The agent runs a saved interview, Goal, Non-Functional, Out of Scope (+4 more)

### Community 174 - "FakeSpeaker"
Cohesion: 0.10
Nodes (22): Played, NamedTuple, How a spoken line went, as far as LiveKit reported it: when its first audio…, call_usage_log_fields(), Any, The fields of the call's one `live_call_usage` line: numbers and model names…, log_usage(), Affected Files & Patterns (+14 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "profile_evals.py"
Cohesion: 0.04
Nodes (67): Condense a long job description once, so later calls send less…, extract_profile(), Extraction, ExtractionFailedError, ChatModel, Exception, NamedTuple, The extraction call: scrubbed résumé text in, a validated profile out (resume-… (+59 more)

### Community 177 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 178 - "live_caller.py"
Cohesion: 0.38
Nodes (11): build_clips(), clock(), main(), part_a(), part_b(), part_c(), _pause(), _phrase() (+3 more)

### Community 179 - "2. What it is"
Cohesion: 0.06
Nodes (38): ModelDecision, ModelEvidence, ModelQuestionScore, ModelScore, BaseModel, What the model is asked to fill on the LangChain layer's structured calls…, The decide call's reply (follow_up_decision_v1): `gap` is null for…, The feedback score call's reply (feedback_score_v3), same shape as… (+30 more)

### Community 180 - "Tracer"
Cohesion: 0.05
Nodes (50): AbstractContextManager, Any, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,…, Run `task` once per item as one Langfuse experiment run (a dataset run the UI…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the… (+42 more)

### Community 181 - "DeepgramSynthesizer"
Cohesion: 0.12
Nodes (21): build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, _google_chat_model(), BaseChatModel, _DeepgramAdapter, What both Deepgram adapters share: one authenticated client, the retry policy…, DeepgramSynthesizer, Any (+13 more)

### Community 182 - "ChatTrace"
Cohesion: 0.06
Nodes (29): chat_messages(), ChatTrace, Any, BaseMessage, TraceLabels, One traced call: started by the first model run it sees, finished by the call…, A stream closed before it finished (client left, or the turn's deadline ran…, LangChain messages in our own shape, so the trace reads as role + text. (+21 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "Implementation: U8c1 — Turn-taking and timing"
Cohesion: 0.10
Nodes (19): on_user_state(), Interrupt what is playing now and anything queued behind it (LiveKit's…, 7. Live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log (+11 more)

### Community 185 - "test_prompt_sync.py"
Cohesion: 0.17
Nodes (18): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing() (+10 more)

### Community 186 - "LLMServerError"
Cohesion: 0.07
Nodes (34): LLMRequestError, LLMServerError, 5xx or a dropped connection: the provider's side failed., Other 4xx (bad key, bad request): retrying sends the same broken request again., raise_for_status(), Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is…, Any, Response (+26 more)

### Community 187 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.16
Nodes (18): Baseline Failures, Baseline Failures, Known Issues, Test Results, Baseline Failures, Baseline Failures, budget(), llm_lines() (+10 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "Implementation Plan: T1 — Time-based interviews"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: T1 — Time-based interviews, Overview, Plan Review, Project Rules Applied, Ready to Implement (+4 more)

### Community 190 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 191 - "types.py"
Cohesion: 0.18
Nodes (8): downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, portable_vector(), Column types shared by every module., A fixed-size vector column: pgvector's `vector(size)` on Postgres, a JSON list…, pgvector_sqlalchemy, sqlalchemy_types, TypeEngine

### Community 193 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.20
Nodes (9): Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 203 - "Feature: U8c2 — Barge-in"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c2 — Barge-in, Goal, Non-Functional, Out of Scope (+4 more)

### Community 207 - "Feature: U3b1 Interview calls on LangChain"
Cohesion: 0.22
Nodes (8): Blockers, Constraints, Feature: U3b1 Interview calls on LangChain, Goal, Non-Functional, Out of Scope, Requirements, User Flow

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

### Community 234 - "Feature: U8b1 — Live token route"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+5 more)

### Community 235 - "Communication and priorities"
Cohesion: 0.50
Nodes (3): Communication and priorities, Explaining technical work, Prioritising under pressure

### Community 236 - "Engineering habits"
Cohesion: 0.50
Nodes (3): Code review, Engineering habits, Testing strategy

### Community 237 - "Senior judgement"
Cohesion: 0.50
Nodes (3): Ambiguous problems, Senior judgement, Technical direction

### Community 238 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: a provider fallback chain (U3c, built; real-model runs pending)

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

### Community 244 - "test_profile_context.py"
Cohesion: 0.18
Nodes (23): estimate_tokens(), default_strategy(), everything(), fingerprint(), golden_inputs(), inputs(), manager_for(), max_profile() (+15 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "Implementation Plan: U8b2a — The agent runs a saved interview"
Cohesion: 0.05
Nodes (31): InterviewerAgent, JobRoom, JobContext, Counts LiveKit's end-of-turn model failures for one call. LiveKit exposes them…, `Room` over the job: leaving ends the job, which closes the session and runs…, TurnDetectorFailures, ChatContext, Approaches Considered (+23 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Call"
Cohesion: 0.24
Nodes (6): RemoteParticipant, Call, listen(), Self, One interview: started through the API, joined as its owner, with a microphone…, Track

### Community 249 - "Implementation Plan: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.14
Nodes (12): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Goals and edge cases (stand-in for the spec), Implementation Plan: Three New Interview Roles (designer, qa, devops), Implementation Steps, Overview, Project Rules Applied (+4 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - ".validate"
Cohesion: 0.09
Nodes (19): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log (+11 more)

### Community 252 - "test_note_rubric_warnings.py"
Cohesion: 0.25
Nodes (13): header(), parametrize, Rubric checks at ingest (U5d step 1; AC1, EC1-EC3): a section judges an answer…, test_a_section_with_one_strong_and_one_weak_answer_has_no_warning(), test_each_problem_is_its_own_warning_and_the_section_is_still_ingested(), test_lowercase_words_in_a_sentence_are_not_answers(), test_neither_strong_nor_weak_is_one_warning_naming_both(), test_no_strong_answer_is_one_warning() (+5 more)

### Community 253 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 255 - "test_layers.py"
Cohesion: 0.08
Nodes (50): ast, 5. What can go wrong, 6. Try it yourself, 5. What can go wrong, 5. What can go wrong, Layer test and the note parser (step 7), check_ai(), check_core() (+42 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "turn"
Cohesion: 0.40
Nodes (4): fixture, Answer the current question through the plain or the streamed route:…, test_the_transcript_of_a_finished_custom_interview_shows_every_pasted_question(), turn()

### Community 258 - "interviews_schema.py"
Cohesion: 0.03
Nodes (143): ConflictError, ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, PageParams, NamedTuple, interviewer_inputs(), HistorySortColumn, InterviewMode (+135 more)

### Community 259 - "FollowUpAction"
Cohesion: 0.09
Nodes (43): Decision, parse_decision_reply(), BaseModel, The contract for what the interviewer LLM must reply, and the check that…, The decide call suggests; the code still applies the follow-up cap and the time…, A follow-up carries no category: it inherits its main question's, so the model…, _RawDecision, _RawFollowUp (+35 more)

### Community 260 - "Feature: C1 — Custom interviews in the backend"
Cohesion: 0.08
Nodes (21): Acceptance Criteria, Constraints, Edge Cases, Feature: C1 — Custom interviews in the backend, Goal, Non-Functional, Out of Scope, Problem (+13 more)

### Community 261 - "test_realtime_livekit.py"
Cohesion: 0.07
Nodes (41): AgentDispatchError, Exception, The live-voice contract features code against: a ticket to join one room, and…, The vendor failed to build or sign a room token. The message is generic: the…, The vendor failed to send the agent into a room. The message is generic: the…, RoomTokenError, build_agent_dispatcher(), build_room_token_issuer() (+33 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "auth_header"
Cohesion: 0.09
Nodes (22): auth_header(), _header(), Bearer header for a user; pass role to mint a token whose role claim differs…, live_token(), _live_token(), POST a recording to the transcription endpoint; `audio=None` sends no file part…, POST for a live-voice token of one interview., GET the spoken audio of one transcript line; `route` is "questions" or… (+14 more)

### Community 264 - "feedback_score_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 265 - "Implementation: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Interview History List (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 266 - "Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.06
Nodes (34): Each active note's roles and levels, by note key: who can be given it (the eval…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding (+26 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "Role"
Cohesion: 0.18
Nodes (21): BaseModel, Role, _appears(), ground_profile(), keep(), _normalized(), `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, The profile with every short item the source text does not contain dropped, and… (+13 more)

### Community 270 - "Feature: T1 — Time-based interviews"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: T1 — Time-based interviews, Goal, Non-Functional, Out of Scope (+4 more)

### Community 271 - "test_decide.py"
Cohesion: 0.32
Nodes (16): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), test_a_reply_that_breaks_the_schema_is_retried() (+8 more)

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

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

### Community 293 - "test_tracing_routes.py"
Cohesion: 0.10
Nodes (6): Writes to whatever `sys.stderr` is at the time of the write (test runners and…, _StderrHandler, setter, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, TextIO

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "interviews_constants.py"
Cohesion: 0.03
Nodes (122): Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), anyio_to_thread, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin, Base (+114 more)

### Community 296 - "upload_resume"
Cohesion: 0.20
Nodes (12): delete_profile(), get_profile(), post, ProfileUser, A PDF or Word résumé (multipart part `file`, up to 2 MB and 5 pages) becomes…, The signed-in user's profile; 404 `PROFILE_NOT_FOUND` before the first upload., Remove the signed-in user's profile for good; 204 also when there was none., upload_resume() (+4 more)

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.06
Nodes (25): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 2. Convert templating and decide structure, 3. Present the plan, then create and refactor (+17 more)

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

### Community 304 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.16
Nodes (25): anyio_backend(), _Broken, code_of(), fixture, parametrize, The speech gateway: the generic half of every speech call (checks, vendor…, A vendor adapter with a bug: it raises something that isn't an LLMError., stt_lines() (+17 more)

### Community 309 - "ReplyAttempts"
Cohesion: 0.14
Nodes (17): Iterate to get `(attempt, seconds_left)` for each reply attempt that may start.…, ReplyAttempts, An extra set of runs (not used for the verdict), Failures, Scores, Still to do, U2 (tenacity) vs. the U0 baseline, clock_of() (+9 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "test_write.py"
Cohesion: 0.23
Nodes (20): ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., build(), call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run() (+12 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "fixture"
Cohesion: 0.11
Nodes (17): 7. What surprised me, Eval log (AI features only), answer(), _answer(), anyio_backend(), clock(), _decision_json(), _llm_by_default() (+9 more)

### Community 316 - "Feature: U5d — Focus the questions"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions, Functional, Goal, Non-Functional (+6 more)

### Community 317 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.07
Nodes (27): LlmSettings, field_validator, Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., SttSettings, TtsSettings, 6. Try it yourself, Assertion edits for renamed setting paths (AC10) (+19 more)

### Community 318 - "CallOpened"
Cohesion: 0.14
Nodes (12): CallOpened, The candidate asked to hear the question again: speak `question_text` (the…, The room's interview as the agent needs it: who owns it and the question it is…, RepeatRequested, Event, FakeRoom, FakeSleep, FakeTurns (+4 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "test_generation_eval.py"
Cohesion: 0.12
Nodes (32): arm_of(), corpus(), fill(), generated(), lf(), posted(), fixture, parametrize (+24 more)

### Community 322 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional (+6 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal, Non-Functional (+6 more)

### Community 324 - "audio_container"
Cohesion: 0.28
Nodes (13): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+5 more)

### Community 325 - "InvalidReplyError"
Cohesion: 0.10
Nodes (33): InvalidReplyError, load_object(), Exception, The reply as a JSON object: one optional fence around it, nothing else before…, parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, 7. What surprised me, Affected Files & Patterns (+25 more)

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
Cohesion: 0.04
Nodes (42): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Learning Log (`learnings.md`), Overview, Project Rules Applied, Ready to Implement (+34 more)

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
Cohesion: 0.14
Nodes (17): total(), Spec Requirements -> Implementation, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional (+9 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (16): Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links (+8 more)

### Community 341 - "LLMError"
Cohesion: 0.03
Nodes (113): LLMBadResponseError, LLMError, LLMRateLimitError, LLMTimeoutError, Exception, Base for every provider failure. `retryable` marks faults that may pass on…, A 200 whose body is unusable (not JSON, no choices, blank text). Not transient,…, _from_status() (+105 more)

### Community 344 - "AgentAudio"
Cohesion: 0.22
Nodes (3): AgentAudio, What the agent's audio track did: when it was loud and for how long. Pure, so…, test_agent_audio_counts_only_loud_frames()

### Community 347 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.14
Nodes (16): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+8 more)

### Community 348 - "Learn: the interviewer agent that runs a saved interview (U8b2a)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log, Learn: the interviewer agent that runs a saved interview (U8b2a) (+1 more)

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
Cohesion: 0.07
Nodes (34): EmbeddingResult, EmbeddingSizeError, BaseModel, A vector of another length than configured. Vectors of different sizes can't be…, GoogleEmbedder, Any, Response, The top-k eligible notes for one query vector that clear the threshold, most… (+26 more)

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
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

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
Cohesion: 0.12
Nodes (8): Findings, fixture, parametrize, An owner with one started 3-question interview; returns (owner, POST response…, started(), test_detail_returns_the_minutes_or_null(), test_interview_routes_document_error_responses(), test_minutes_are_listed_and_a_count_interview_has_none()

### Community 382 - "db"
Cohesion: 0.06
Nodes (33): 2. What it is, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Learning Log (`learnings.md`), Overview, Project Rules Applied (+25 more)

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "._provider_call"
Cohesion: 0.31
Nodes (6): _message(), AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 385 - "Learn: the live call screen (U8f)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 386 - "FeedbackGenerator"
Cohesion: 0.06
Nodes (36): The labelled text the write call is asked for (the parser reads it back…, FeedbackGenerator, hint_for(), BaseModel, ChatModel, T, UUID, The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a… (+28 more)

### Community 387 - "bind_log_context"
Cohesion: 0.09
Nodes (33): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, log_retrieval(), log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, Which reference notes an interview got at start: mode, count, scores, how many… (+25 more)

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "QuestionCategory"
Cohesion: 0.09
Nodes (45): _check_question(), HeaderSplit, InterviewerReply, _normalized(), parse_interviewer_reply(), parse_streamed_reply(), NamedTuple, interviewer_v5's finished question text, checked like a v4 reply. It was… (+37 more)

### Community 390 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 391 - "log_llm_call"
Cohesion: 0.13
Nodes (18): decide(), ChatModel, UUID, At most two attempts within the decide cap; any failure means "next_question"…, log_llm_call(), log_result(), Affected Files & Patterns, Architecture & Design (+10 more)

### Community 392 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+6 more)

### Community 393 - "test_topic_order_routing.py"
Cohesion: 0.21
Nodes (15): 5. What can go wrong, inputs(), parametrize, The U5d topic-order interviewer prompts (v11 for a job description, v12 for a…, system_text(), test_a_pinned_plain_version_is_what_a_job_description_only_interview_sends(), test_a_pinned_profile_version_is_what_a_resume_interview_sends_with_or_without_a_job_description(), test_each_new_prompt_changes_only_the_topic_rules_of_its_parent() (+7 more)

### Community 394 - "KnowledgeRepository"
Cohesion: 0.08
Nodes (42): alembic_config, InterviewSessionChunk, KnowledgeChunk, KnowledgeChunkScope, The reference-note corpus (knowledge-base RAG) and the notes each interview was…, One (role, level) a chunk applies to. Rows instead of array columns, so the…, A reference note one interview was given at start: the same notes for every…, _eligible() (+34 more)

### Community 395 - "safe_fetch.py"
Cohesion: 0.14
Nodes (10): _decode(), FetchError, BaseTransport, Exception, Fetch a web page whose address a user chose, without letting that user reach…, Header charset, else a <meta> charset, else UTF-8; never raises (bad bytes…, codecs, ipaddress (+2 more)

### Community 396 - "build_live_stt"
Cohesion: 0.21
Nodes (13): build_live_stt(), build_live_tts(), The Deepgram plugins the live agent worker plugs into its LiveKit session:…, Streaming transcription for the call; None without a Deepgram key., The interviewer's voice for the call; None without a Deepgram key., livekit_plugins, STT, anyio (+5 more)

### Community 397 - "Implementation: C3 — Feedback on custom interviews"
Cohesion: 0.13
Nodes (14): 8. Docs, graph, the maintainer's commands, Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: C3 — Feedback on custom interviews, Links (+6 more)

### Community 398 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.11
Nodes (16): UUID, The user's stored profile for an interview prompt, read live (never copied onto…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me (+8 more)

### Community 399 - "U0 baselines"
Cohesion: 0.17
Nodes (11): Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines, U3b1 baselines (old call layer, before the interview calls move to LangChain) (+3 more)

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
Cohesion: 0.20
Nodes (7): fastapi_testclient, The app lifespan runs the prompt check before anything else (prompt-registry…, The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 407 - "Feature: C3 — Feedback on custom interviews"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: C3 — Feedback on custom interviews, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 410 - "Learn: custom interviews in the backend (C1)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: custom interviews in the backend (C1)

### Community 411 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 412 - "Implementation: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.06
Nodes (33): AgentSessionUsage, call_usage_fields(), What the call used, for the cost per minute: counts and vendor/model names, no…, Run each sample-rate conversion a call uses once, before any call starts. On…, warm_up_resamplers(), 1. Why it exists, 2. What it is, 3. When to use it (+25 more)

### Community 413 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 414 - ".with_structured_output"
Cohesion: 0.17
Nodes (10): Approaches Considered, FakeChatReply, FakeStreamReply, AIMessage, Any, BaseMessage, BaseModel, ChatGenerationChunk (+2 more)

### Community 415 - "test_agent_livekit.py"
Cohesion: 0.05
Nodes (65): AgentSession, attach_events(), on_close(), on_error(), on_participant_left(), spawn(), count_turn_detector_failures(), other_interviewer_present() (+57 more)

### Community 416 - "Project"
Cohesion: 0.22
Nodes (20): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, Testing Strategy, _profile() (+12 more)

### Community 417 - "LLMResult"
Cohesion: 0.04
Nodes (81): as_chain(), log_switch(), BaseChatModel, Logger, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, A bare chat model (tests, a single provider) is a chain of one., One event per hand-over: provider names and the error class only, never text., complete_chat() (+73 more)

### Community 418 - "build_usage_report"
Cohesion: 0.35
Nodes (11): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums(), test_no_percentiles_without_llm_turns() (+3 more)

### Community 419 - "Implementation Plan: Error Handling"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied, Ready to Implement, Requirements (no spec.md: requirement and edge-case IDs are defined here) (+4 more)

### Community 421 - "Implementation Plan: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+4 more)

### Community 422 - "Learnings: U5n — Make the notes help"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04) (+5 more)

### Community 423 - "._generate"
Cohesion: 0.50
Nodes (3): Any, BaseMessage, ChatResult

### Community 424 - "FakeTranscriber"
Cohesion: 0.11
Nodes (12): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, FakeTranscriber, Scripted transcripts (text, a full result, or an error), one per call; records…, The speech-to-text seam of a test: a scripted transcriber and a fresh per-test…, LiveKit refuses to send the agent. (+4 more)

### Community 425 - "StreamedTurn"
Cohesion: 0.17
Nodes (10): _next(), parse_sse(), NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, Split a text/event-stream body into (event, data) pairs; returns them and the…, Builds a reply in the exact shape the interviewer LLM must produce., _reply_json() (+2 more)

### Community 426 - "Feature: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview Feedback and Scoring (Slice 6), Functional, Goal, Non-Functional (+5 more)

### Community 427 - "test_keyterms.py"
Cohesion: 0.47
Nodes (5): parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text()

### Community 428 - "Feature: U8f — Live call screen"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8f — Live call screen, Functional, Goal, Non-Functional (+6 more)

### Community 429 - "typing"
Cohesion: 0.02
Nodes (99): anyio, The embedding contract features code against, separate from the chat model. An…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, ChatMessage, The LLM contract every feature codes against: message/result types and typed…, One turn of the conversation sent to the model. The model keeps no memory:…, BuiltContext, ContextReport (+91 more)

### Community 431 - "Feature: C2 — Custom Interviewer page"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: C2 — Custom Interviewer page, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 432 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 433 - "AI Engineering Upgrade Path (Cuewise)"
Cohesion: 0.22
Nodes (8): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, U5c: Eval-gated changes (moved out of U5 on 2026-12-06), U6: Langfuse evaluators (moved after the MVP on 2026-12-06)

### Community 434 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 435 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 436 - "resilience_retry.py"
Cohesion: 0.07
Nodes (27): Attempted, _Call, _OutOfTime, BaseException, T, Transport retry rules shared by every vendor client in `ai` (the LLM provider,…, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync…, The same rules for an async attempt; waits are awaited, so the event loop stays… (+19 more)

### Community 437 - "Implementation: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Eval runs in Langfuse (scores + datasets), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+4 more)

### Community 438 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (14): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, Affected Files & Patterns, Architecture & Design, Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview (+6 more)

### Community 439 - "Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)

### Community 440 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 441 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Goals (standing in for the spec), Implementation Plan: Split interviews_dependencies.py by responsibility, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 442 - "Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Functional, Goal, Non-Functional, Out of Scope (+4 more)

### Community 443 - "sortable"
Cohesion: 0.40
Nodes (5): fixture, Five sessions stored directly (oldest first), with values that sort differently…, One interview of each status, started in this order: completed, then abandoned,…, sortable(), three_statuses()

### Community 444 - "Implementation: U3b2 — Retrieval on LangChain"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Current Step, Debug Log, Implementation: U3b2 — Retrieval on LangChain, Known Issues, Links, Open Questions (+4 more)

### Community 447 - "_Usage"
Cohesion: 0.67
Nodes (3): The four usage fields of FeedbackCaseResult, so `**_usage(...)` is checked…, _Usage, TypedDict

### Community 448 - "Implementation: Error Handling"
Cohesion: 0.17
Nodes (11): Baseline Failures, Deviations from Plan, Implementation: Error Handling, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 449 - "Feature: Role-Based Access Control (single JWT)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Edge Cases, Feature: Role-Based Access Control (single JWT), Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 450 - "Learn: A prompt registry with Langfuse Prompt Management (U4)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (+1 more)

### Community 451 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Project Rules Applied, Ready to Implement (+3 more)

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
Cohesion: 0.18
Nodes (9): model_validator, Path, Self, Build every group from the environment and `env_file` (`None`: the environment…, fixture, `AiSettings` built from the env vars given, on top of a valid default provider;…, settings_with(), _settings() (+1 more)

### Community 456 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 457 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 458 - "ErrorResponse"
Cohesion: 0.24
Nodes (11): ErrorResponse, BaseModel, Completed Steps, Test Cases, Project Conventions, Project Conventions, Acceptance Criteria, Project Conventions (+3 more)

### Community 459 - "Implementation Plan: Interview Room (backend)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: Interview Room (backend), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 460 - "Implementation Plan: U3b1 Interview calls on LangChain"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: U3b1 Interview calls on LangChain, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 461 - "run_task"
Cohesion: 0.31
Nodes (11): console_number(), run_task(), test_a_write_result_shows_the_reply_and_the_notes_but_no_expected_action(), test_a_write_run_per_repeat_carries_what_produced_it(), test_each_case_shows_what_was_judged(), test_every_check_is_scored_on_each_write_case(), test_stream_shares_the_write_dataset_but_runs_as_its_own_task(), test_streamed_calls_run_inside_their_case() (+3 more)

### Community 462 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

### Community 463 - "question_count_for_minutes"
Cohesion: 0.27
Nodes (8): question_count_for_minutes(), Main questions that fit `minutes` at `rate` minutes each (a main question and…, Deviations from Plan, test_an_item_has_only_the_table_fields(), parametrize, test_count_has_a_floor_of_one(), test_count_is_capped_at_the_maximum(), test_default_rate_maps_minutes_to_main_questions()

### Community 464 - "test_job_description_summary.py"
Cohesion: 0.29
Nodes (7): google_api_core, parametrize, stored_session(), test_a_long_job_description_is_summarised_once_and_used_in_every_call(), test_a_short_or_missing_job_description_makes_no_extra_call(), test_an_unusable_summary_keeps_the_original_and_the_interview_starts(), test_summary_usage_is_logged_with_its_own_prompt_version()

### Community 465 - "5. What can go wrong"
Cohesion: 0.25
Nodes (9): 5. What can go wrong, parametrize, test_a_long_question_names_its_index_never_its_text(), test_a_mixed_list_is_422(), test_a_wrong_type_is_422(), test_an_extra_field_is_422(), test_eleven_questions_are_422_and_ten_are_201(), test_more_than_fifty_raw_items_are_422() (+1 more)

### Community 466 - "Learn: feedback for custom interviews (C3)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: feedback for custom interviews (C3)

### Community 467 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open, Learn: Splitting the interviews dependency wiring

### Community 468 - "Learn: time-based interviews (T1)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: time-based interviews (T1)

### Community 469 - "Learn: counting barge-in (a candidate cutting a question short)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: counting barge-in (a candidate cutting a question short)

### Community 470 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

### Community 471 - "feedback_score_v3.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 472 - "feedback_write_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 473 - "Learn: The `app/ai/` package (AI code organised by capability)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: The `app/ai/` package (AI code organised by capability)

### Community 474 - "Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)"
Cohesion: 0.29
Nodes (6): 1. Where 8a stands, 3. Commands, 4. Environment gotchas, 5. Test baseline to compare against, 7. Reference material, Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)

### Community 475 - "test_shipped_corpus.py"
Cohesion: 0.38
Nodes (6): is_rubric_warning(), parametrize, The shipped reference-note corpus (data/knowledge/): valid, broad enough, and…, test_every_role_and_level_has_enough_notes_for_filter_mode(), test_every_shipped_note_is_valid_and_raises_no_warning(), test_shipped_notes_do_not_add_rubric_problems()

### Community 476 - "get_now"
Cohesion: 0.40
Nodes (6): get_now(), datetime, Wall-clock time for stored timestamps (the feedback claim and its stale…, _utc_now(), Fake wall clock for the claim token and the stale takeover., wall()

### Community 477 - "U3b2 (retrieval on LangChain) vs. the baseline"
Cohesion: 0.33
Nodes (4): Case-by-case check (Langfuse), Scores, Should this be the new baseline?, U3b2 (retrieval on LangChain) vs. the baseline

### Community 478 - "U3a (LangChain foundation) vs. the baselines"
Cohesion: 0.40
Nodes (4): Failures, Scores, U3a (LangChain foundation) vs. the baselines, What this shows

### Community 479 - "LabelledModel"
Cohesion: 0.40
Nodes (4): LabelledModel, Any, Answers each case with its own label, so the scores test the pipeline and the…, test_the_hidden_injection_is_dropped_before_the_model()

## Knowledge Gaps
- **1990 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1985 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4125 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **69 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LLMError` connect `LLMError` to `FeedbackGenerator`, `errors.py`, `log_llm_call`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `interviews_feedback_dependencies.py`, `interviews_rag_evals.py`, `AnswerService`, `JobRole`, `interviews_evals.py`, `LLMResult`, `FakeChatModel`, `Completed Steps`, `interviews_constants.py`, `FakeTranscriber`, `typing`, `llm`, `profile_evals.py`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `2. What it is`, `resilience_retry.py`, `DeepgramSynthesizer`, `ChatTrace`, `LLMServerError`, `interviews_feedback_service.py`, `FakeEmbedder`, `test_chat_stream.py`, `Implementation Plan: U3b1 Interview calls on LangChain`, `logging.py`, `FakeProvider`, `Implementation Steps`, `Embedder`, `Cuewise BE — Project Instructions`, `test_stream_turn.py`, `test_knowledge_ingest.py`, `InterviewerInputs`, `Implementation: Follow-up Questions (decide / write split)`, `GoogleEmbedder`, `FakeSynthesizer`, `summarize_job_description`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **Why does `Tracer` connect `Tracer` to `FeedbackGenerator`, `PromptStore`, `interviews_schema.py`, `test_ranking_verdict.py`, `FakeClient`, `test_feedback_turn.py`, `test_generation_arms.py`, `test_summary_evals.py`, `interviews_feedback_dependencies.py`, `interviews_rag_evals.py`, `test_decide.py`, `AnswerService`, `test_tracing_lifespan.py`, `5. What can go wrong`, `test_feedback_evals.py`, `test_feedback_endpoint.py`, `interviews_evals.py`, `LLMResult`, `FakeChatModel`, `Completed Steps`, `test_tracing_routes.py`, `interviews_constants.py`, `RecordingClient`, `typing`, `profile_evals.py`, `build_context_manager`, `Implementation: Eval runs in Langfuse (scores + datasets)`, `ChatTrace`, `test_write.py`, `test_prompt_sync.py`, `test_live_turn_service.py`, `build_chat_model`, `prompts_sync.py`, `interviews_feedback_service.py`, `test_generation_eval.py`, `Feature: Langfuse experiments for the interviews evals`, `test_chat_stream.py`, `logging.py`, `FakeProvider`, `LLMError`, `test_prompt_store.py`, `test_evals.py`, `test_profile_redaction.py`, `decision`, `test_tracing.py`, `Implementation: U5n — Make the notes help`, `test_eval_runs.py`, `test_retrieval_eval.py`, `InputCase`, `summarize_job_description`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Why does `User` connect `User` to `interviews_feedback_service.py`, `Feature: Layered Modules (route -> controller -> service -> repository)`, `interviews_schema.py`, `errors.py`, `interviews_job_url_service.py`, `interviews_constants.py`, `Implementation Steps`, `interviews_feedback_dependencies.py`, `KnowledgeRepository`, `test_create_interview.py`, `typing`, `profile_evals.py`, `AnswerService`, `pagination.py`, `decode_token`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Are the 58 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 58 INFERRED edges - model-reasoned connections that need verification._
- **Are the 33 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 33 INFERRED edges - model-reasoned connections that need verification._
- **Are the 64 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 64 INFERRED edges - model-reasoned connections that need verification._
- **Are the 59 inferred relationships involving `User` (e.g. with `AuthController` and `get_current_user()`) actually correct?**
  _`User` has 59 INFERRED edges - model-reasoned connections that need verification._
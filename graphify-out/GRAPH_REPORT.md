# Graph Report - cuewise-be  (2026-12-11)

## Corpus Check
- 702 files · ~739,636 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 14 file(s) not represented in the graph (top: .jsonl 5, (none) 4, .example 1)

## Summary
- 9976 nodes · 27371 edges · 454 communities (374 shown, 80 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 5571 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `a9f73862`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- test_generation_arms.py
- test_interview_report.py
- test_ranking_verdict.py
- errors.py
- build_context_manager
- test_job_url_utils.py
- InterviewMessage
- test_summary_evals.py
- interviews_shared_dependencies.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- InputCase
- test_deepgram.py
- FeedbackSettings
- get_logger
- test_safe_fetch.py
- Reset
- Implementation: Prompt Registry
- cuewise-be
- Completed Steps
- 5. What can go wrong
- test_feedback_endpoint.py
- EmbeddingKind
- decode_token
- main
- test_reference_note_context.py
- interviews_feedback_evals.py
- FakeChatModel
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- Completed Steps
- test_profile_eval_metrics.py
- retrieval_run_scores
- parse_note
- owned_session
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- run_scenario
- Blind ranking
- llm
- test_transcribe.py
- test_config.py
- Implementation: U5n — Make the notes help
- test_request_context.py
- main.py
- test_context_strategies.py
- .record_turn
- test_profile_extract.py
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- interviews_feedback.py
- test_rag_evals.py
- Embedder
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
- FollowUpAction
- main
- test_chat_stream.py
- test_live_token.py
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- InterviewerInputs
- scrub_contacts
- get_current_user
- test_chat_contract.py
- test_profile_read_resume.py
- FakeProvider
- U3b1 stage 4 (feedback on LangChain, structured score) vs. the baseline
- topic_order_verdicts
- test_follow_ups.py
- .stream
- Implementation Plan: Start an Interview (backend)
- test_agent_call.py
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- Cuewise BE — Project Instructions
- test_settings_base.py
- Langfuse Observability
- Implementation: U8c3 — Fallback to the old voice flow
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- load_registry
- InterviewCall
- Web
- Implementation Plan: Context Management for the Interview LLM Calls
- Feature: U8f — Live call screen
- interviews_rag_evals.py
- exception_handlers.py
- test_create_interview.py
- Feature: Langfuse Tracing
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- Tracer
- test_answer_stream.py
- profile_reply.py
- Langfuse
- Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- merge_note_rankings
- Role
- The fundamentals
- Langfuse Implementation Notes
- test_stream_turn.py
- test_eval_runs.py
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- extract_profile
- summarize_job_description
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- test_reply_contract.py
- Langfuse Dataset Construction
- Langfuse v4 project migration
- test_live_caller.py
- interviews_context.py
- Judge Calibration
- profile_service.py
- test_feedback_turn.py
- Blind ranking
- test_prompt_sync.py
- Prompt Engineering
- interviews_schema.py
- Langfuse Implementation Notes
- Feature: Context Management for the Interview LLM Calls
- Implementation: U3b2 — Retrieval on LangChain
- check_prompts
- interviews_knowledge_utils.py
- Langfuse v4 project migration
- Judge Calibration
- Feature: SSE Streaming of the Interview Turn (Slice 4)
- test_feedback_context.py
- Prompt Engineering
- Implementation: Résumé-aware interview (Slice 8d)
- interviews_retrieve.py
- Implementation: Agentic Workflow v2
- Implementation: U8a — LiveKit spike
- test_start_reference_notes.py
- test_feedback_evals.py
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- FakeStream
- Feature: U8b2a — The agent runs a saved interview
- Implementation Plan: U8c3 — Fallback to the old voice flow
- Feature: U8c3 — Fallback to the old voice flow
- build_live_stt
- test_transcript.py
- Implementation: LLM as the Interviewer (it asks the questions)
- Implementation Plan: U8f — Live call screen
- test_start_with_profile.py
- Implementation: Langfuse Tracing
- InterviewQuestion
- follow_up
- 4. How it works
- TurnTakingCounts
- Blind ranking
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- Feature: U1 structlog (structured JSON logs)
- Implementation: Follow-up Questions (decide / write split)
- run_rag_task
- hint_for
- Implementation: U3b1 Interview calls on LangChain
- AiSettings
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: U8c1 — Turn-taking and timing
- Implementation Steps
- Role
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- Platform and DevOps practice
- Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- Implementation: Context Management for the Interview LLM Calls
- ProfileService
- users_utils.py
- StreamedTurn
- Feature: U8c2 — Barge-in
- Feature: Settings refactor (grouped, owned by their users)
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
- note_parsing.py
- Feature: AI module restructure (`app/ai/` by capability)
- test_layers.py
- Feature: Job URL (Slice 8b)
- Learn: Job URL import and SSRF (Slice 8b)
- Feature: Layered Modules (route -> controller -> service -> repository)
- interviews_constants.py
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- fakes_clients.py
- feedback_score_v1.md
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- test_knowledge_postgres.py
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
- pytest
- interviewer_v5.md
- InterviewsRepository
- test_reaction_pick.py
- FakeSdk
- Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- RecordingClient
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- Implementation: Three New Interview Roles (designer, qa, devops)
- Implementation: U5d — Focus the questions
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- LLMError
- interviewer_v7_json.md
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- test_streamed_reply.py
- test_knowledge_ingest_cli.py
- Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)
- test_live_turn_service.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- test_generation_eval.py
- run_name
- Feature: LLM as the Interviewer (it asks the questions)
- LiveAgentSettings
- run_retrieval
- Setup complete-behavioral-junior+resume
- test_answer_with_profile.py
- Setup long-job-description-frontend-junior
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- ErrorResponse
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- live_caller.py
- Implementation Plan: Job URL (Slice 8b)
- .routes
- Setup neither-devops-mid
- Setup notes-designer-mid
- test_tracing_lifespan.py
- RetryPolicy
- Implementation: AI module restructure
- Implementation Plan: U8a — LiveKit spike
- Implementation Plan: Résumé-aware interview (Slice 8d)
- Learn: the fallback to the old voice flow (U8c3)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Learn: counting barge-in (a candidate cutting a question short)
- Setup strong-backend-mid
- GoogleEmbedder
- test_llm_fixture.py
- Call
- .validate
- InterviewSession
- interviews_live_service.py
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- Langfuse
- interviewer_v10.md
- interviewer_v9.md
- LLMTimeoutError
- Learn: Turn-taking and timing in a live voice interview (U8c1)
- parse_write_reply
- AppLogs
- U5n: notes per input case vs the notes-on baseline
- ._provider_call
- Learn: the live call screen (U8f)
- types.py
- ._run
- U5d: topic order per input case vs U5n's shipped prompts
- Learn: Adding interview roles (designer, qa, devops)
- Implementation Plan: U3b2 — Retrieval on LangChain
- AgentAudio
- test_answer_llm.py
- Learn: Langfuse experiments for the interviews evals
- uuid
- SafeFetcher
- Feature: U8c1 — Turn-taking and timing
- U0 baselines
- ProfileRepository
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- Implementation Plan: U4 Prompt Registry
- Slices in detail
- interviewer_v13_json.md
- db
- Learn: Layered architecture (route -> controller -> service -> repository)
- Implementation: U8b2b — Repeat, finish on feedback, measure
- test_agent_livekit.py
- profile_extract_v1.md
- Learn: the interviewer agent that runs a saved interview (U8b2a)
- EmbeddingSizeError
- CandidateProfile
- Learn: Splitting the interviews dependency wiring
- Langfuse CI/CD
- ._generate
- interviews/conftest.py
- Langfuse CI/CD
- AI Engineering Upgrade Path (Cuewise)
- Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)
- test_fakes.py
- Mic
- experiments
- Implementation Plan: Three New Interview Roles (designer, qa, devops)
- read_wav
- .__call__
- .insert_feedback
- 5. What can go wrong
- Task
- Langfuse Prompt Migration
- compute_overall
- Langfuse Prompt Migration
- U3b2 (retrieval on LangChain) vs. the baseline
- livekit_protocol_room
- .chat
- Clock
- .__init__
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
- `Affected Files & Patterns` --references--> `build_embedder()`  [INFERRED]
  docs/features/ai-module-restructure/plan.md → app/ai/embeddings/embeddings_factory.py

## Import Cycles
- None detected.

## Communities (454 total, 80 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.07
Nodes (46): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, google_protobuf, google_rpc, Any, chunks() (+38 more)

### Community 1 - "LLMServerError"
Cohesion: 0.13
Nodes (44): anyio_lowlevel, LLMServerError, 5xx or a dropped connection: the provider's side failed., parse_retry_after(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, 5. What can go wrong, anyio_backend(), Clock (+36 more)

### Community 2 - "test_generation_arms.py"
Cohesion: 0.09
Nodes (54): KnowledgeRepository, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, parse_arms(), Every setup written once per selected arm (A no notes, B filter notes, C vector…, `--arms`: comma-separated arm letters (any case), at least two (a ranking…, run_generation(), ProviderChatModel (+46 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.10
Nodes (69): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, analysis(), answer(), emit_answer_turn(), emit_call() (+61 more)

### Community 4 - "test_ranking_verdict.py"
Cohesion: 0.08
Nodes (55): ArmSummary, _check_verdict(), generation_item(), _group_verdict(), group_verdicts(), GroupVariety, GroupVerdict, load_profile_eval_data() (+47 more)

### Community 5 - "errors.py"
Cohesion: 0.07
Nodes (52): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+44 more)

### Community 6 - "build_context_manager"
Cohesion: 0.07
Nodes (39): PromptStore, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built…, The route's last good Langfuse text, else its routed repo version. Never does…, Exactly this registry version's repo file (an eval's `--prompt`, or a test),…, Fetch every served route's label once. A failure or an unmatched text leaves…, repo_prompt_store(), ResolvedPrompt (+31 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.05
Nodes (92): JobTextUnreadableError, JobUrlUnreadableError, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, JobTextFormat, Which clipboard copy the client sent: the HTML one when the browser has it (its…, JobUrlController, Job posting links and pasted pages: request -> JobUrlService, job text ->… (+84 more)

### Community 8 - "InterviewMessage"
Cohesion: 0.08
Nodes (25): InterviewMessage, A candidate answer or the interviewer's reaction to one question. The questions…, message_count(), fixture, parametrize, An owner with a started 3-question interview: (owner, session_id, first…, started(), test_a_future_question_is_not_current_either() (+17 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.07
Nodes (50): wait(), Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary() (+42 more)

### Community 10 - "interviews_shared_dependencies.py"
Cohesion: 0.06
Nodes (73): get_agent_dispatcher(), get_chat_model(), get_prompt_store(), get_room_token_issuer(), get_synthesizer(), get_tracer(), get_transcriber(), ChatModel (+65 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (37): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+29 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "InputCase"
Cohesion: 0.09
Nodes (29): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, `top_k_by_input` is how many notes each input case gets (0 = none; default the…, GroupedSetup, load_generation_profiles(), load_grouped_setups(), _print_retrieval_modes(), The U5n set, sorted by id: the shared and U5a setups (with a job description,… (+21 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.07
Nodes (49): anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+41 more)

### Community 16 - "FeedbackSettings"
Cohesion: 0.22
Nodes (17): FeedbackSettings, End-of-interview feedback: a score call, then a write call, under one budget…, env(), fixture, MonkeyPatch, parametrize, Path, test_a_live_agent_setting_must_be_above_zero() (+9 more)

### Community 17 - "get_logger"
Cohesion: 0.09
Nodes (39): get_logger(), Logger, log_retrieval(), log_stream_summary(), Which reference notes an interview got at start: mode, count, scores, how many…, How a streamed turn felt and ended: time to the first event and to the first…, render_text(), AsyncBaseTransport (+31 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.15
Nodes (37): Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, SSRF-safe fetch (Slice 8b). A fake resolver and a recording MockTransport stand…, Answers from a host -> addresses table; `then` gives a different answer on… (+29 more)

### Community 19 - "Reset"
Cohesion: 0.12
Nodes (30): Delta, The next chunk of the question being written (shown as it arrives)., The question text streamed so far is taken back: that draft failed, another one…, Reset, NamedTuple, The stream's terminal error: a stable code and a generic message (details are…, ReactionChosen, TurnFailed (+22 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 26 - "Completed Steps"
Cohesion: 0.05
Nodes (53): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, HistoryPage (+45 more)

### Community 27 - "5. What can go wrong"
Cohesion: 0.17
Nodes (19): 5. What can go wrong, _import_ai_config(), CompletedProcess, Path, Import the module in a clean process from a directory with no .env (a…, test_ai_settings_load_when_the_module_is_imported(), test_an_invalid_llm_environment_fails_the_import_with_the_same_message(), in_temp_dir() (+11 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.16
Nodes (43): InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, interview(), post(), parametrize, POST and GET /api/v1/interviews/{id}/feedback: the end-to-end seam for the…, Insert a stored interview: one main question per answer, optional follow-ups…, row() (+35 more)

### Community 29 - "EmbeddingKind"
Cohesion: 0.18
Nodes (26): EmbeddingKind, StrEnum, langchain_core_embeddings, make_embedder(), _make(), handler(), ok(), parametrize (+18 more)

### Community 30 - "decode_token"
Cohesion: 0.09
Nodes (35): TokenExpiredError, TokenInvalidError, create_token(), decode_token(), Any, UUID, Testing Strategy, Project Conventions (+27 more)

### Community 31 - "main"
Cohesion: 0.06
Nodes (66): final_line(), The console's last line: which Langfuse runs to open, or why nothing was…, ExperimentRun, NamedTuple, What a recorded experiment run left behind: its name and link, and the trace of…, _action_and_gap(), _add_usage(), _case_inputs() (+58 more)

### Community 32 - "test_reference_note_context.py"
Cohesion: 0.05
Nodes (73): ContextReport, estimate_tokens(), _log(), NamedTuple, A main-question write that carries the interview's own data: reference notes…, How many notes and whether the profile went into this write (numbers only, for…, WithInterviewData, A note an interview was given: what the question writer sees (competency and… (+65 more)

### Community 33 - "interviews_feedback_evals.py"
Cohesion: 0.06
Nodes (56): Who wrote the feedback text: the write call, or the code's template when that…, TextSource, Check, dataset_items(), dataset_name(), The checks on what the candidate would read, whatever the reply format., The stream task reads the same cases as write, so they share one dataset., The cases as Langfuse dataset items. The id is the case id behind the dataset's… (+48 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.05
Nodes (103): NamedTuple, A structured call's outcome: the parsed object, or None with `error` saying why…, Structured, 5. What can go wrong, Approaches Considered, FakeChatReply, FakeStreamReply, call() (+95 more)

### Community 35 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.06
Nodes (35): Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, SpeechSettings, SttSettings, TtsSettings, 1. Why it exists, 2. What it is (+27 more)

### Community 36 - "Completed Steps"
Cohesion: 0.06
Nodes (58): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip, EligibleChunk, NamedTuple (+50 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.05
Nodes (70): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, injection_ignored(), _injection_share(), _mention_share() (+62 more)

### Community 38 - "retrieval_run_scores"
Cohesion: 0.16
Nodes (24): _print_retrieval_row(), One retrieval case's outcome: the ranking by meaning and its metrics, the…, The run's averages, as the console prints them: an errored case counts as a…, retrieval_run_scores(), RetrievalRow, run_one(), case(), CaseKind (+16 more)

### Community 39 - "parse_note"
Cohesion: 0.10
Nodes (35): _check_hidden(), CorpusError, load_corpus(), parse_note(), Exception, Path, One note file -> its chunks. Raises CorpusError naming the file for anything…, Every `*.md` note in the folder, in file-name order; stops at the first invalid… (+27 more)

### Community 40 - "owned_session"
Cohesion: 0.11
Nodes (20): Response, UUID, The interview voice adapter, HTTP side: request -> VoiceService, domain result…, The clip with the media type the synthesizer reported, never a hardcoded one.…, VoiceController, POST /interviews/{id}/transcriptions: what the candidate said, for them to…, TranscriptionOut, UUID (+12 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "run_scenario"
Cohesion: 0.20
Nodes (9): Clip, run_scenario(), _Agent, _Mic, Stands in for the microphone: nothing is played or waited for, only counted., Speaks (is loud) once the mic has said `after` clips., test_an_agent_that_never_answers_has_no_delay(), test_an_agent_that_speaks_during_the_pause_is_early() (+1 more)

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "llm"
Cohesion: 0.03
Nodes (109): as_chain(), ChatChain, log_switch(), BaseChatModel, Logger, Ordered `(provider name, chat model)` pairs; the first is the primary., A bare chat model (tests, a single provider) is a chain of one., One event per hand-over: provider names and the error class only, never text. (+101 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.08
Nodes (28): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+20 more)

### Community 47 - "test_config.py"
Cohesion: 0.15
Nodes (19): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, subprocess, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development() (+11 more)

### Community 48 - "Implementation: U5n — Make the notes help"
Cohesion: 0.06
Nodes (29): What a ranker judges the questions against: the interview's setup, the full job…, sheet_context(), 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open (+21 more)

### Community 49 - "test_request_context.py"
Cohesion: 0.07
Nodes (19): Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, Architecture & Design, fastapi_responses, Receive, Scope, Send (+11 more)

### Community 50 - "main.py"
Cohesion: 0.05
Nodes (69): build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, _google_chat_model(), BaseChatModel, Attempted, What one call returned, plus how many attempts and how long it took (for the…, _DeepgramAdapter, T (+61 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.18
Nodes (35): decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap(), test_a_maximum_interview_stays_under_the_limit_and_beats_full_history_once_it_outgrows_the_window() (+27 more)

### Community 52 - ".record_turn"
Cohesion: 0.06
Nodes (32): Save one whole turn in one commit: advance the session, the answer, the…, Baseline Failures, Changes Made, Deviations from Plan, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation (+24 more)

### Community 53 - "test_profile_extract.py"
Cohesion: 0.16
Nodes (21): extract(), no_retry_waits(), fixture, parametrize, `extract_profile` on the LangChain layer: structured output inside the existing…, The slice of PromptStore extract_profile uses, answering as if Langfuse served…, ServedStore, test_a_fenced_json_reply_is_read() (+13 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.14
Nodes (37): 5. What can go wrong, Open Questions, fail(), error(), import_url(), _post(), long_posting(), page() (+29 more)

### Community 56 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal, Known limits (+7 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.05
Nodes (92): _Interview, The interview as plain values, read before the claim's commit expires the…, Call, group_requests(), _int(), NamedTuple, The events of each request, oldest request first (the id is on every line of…, One `llm_call` line, with the size the context builder estimated for its input… (+84 more)

### Community 58 - "interviews_feedback.py"
Cohesion: 0.14
Nodes (24): _has_markup(), _normalized(), BaseModel, _question_score(), QuestionScore, End-of-interview feedback: what the score and write calls must return, and the…, Case and whitespace don't make a quote different; anything else (words,…, Plain, stiff, always valid: built from the stored scores and the score call's… (+16 more)

### Community 59 - "test_rag_evals.py"
Cohesion: 0.07
Nodes (44): _non_negative_seconds(), _parser(), _positive(), ArgumentParser, ArmInterview, build_sheet(), generation_run_scores(), _generation_scores() (+36 more)

### Community 60 - "Embedder"
Cohesion: 0.09
Nodes (21): Embedder, Protocol, 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding, Slice 8: Embeddings and RAG (split into 8a to 8e) (+13 more)

### Community 61 - "build_chat_model"
Cohesion: 0.11
Nodes (27): LlmSettings, ProviderConfig, BaseModel, model_validator, Self, One listed provider, resolved from its vendor settings., build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in… (+19 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.10
Nodes (29): PromptEntry, PromptRegistry, PromptSource, check(), main(), promote(), push(), Any (+21 more)

### Community 64 - "test_feedback_contract.py"
Cohesion: 0.24
Nodes (27): assess_evidence(), parse_score_reply(), The pre-check, before any LLM call: enough main questions have a real answer to…, The score call's closed JSON, checked against the interview it scored. Raises…, parametrize, question_json(), The feedback contract (interviews_feedback.py): the code pre-check, the score…, reason_of() (+19 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.10
Nodes (50): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, competencies() (+42 more)

### Community 66 - "User"
Cohesion: 0.06
Nodes (86): alias, AnswerControllerDep, ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, Permission, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), User (+78 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.18
Nodes (37): case_set_problems(), _is_short_items(), What is wrong with the labelled set, one message each (empty = fine). With…, case(), cells(), full_set(), hard_negatives(), multi_note() (+29 more)

### Community 69 - "test_live_summary.py"
Cohesion: 0.10
Nodes (47): _counts(), _left_out_reason(), lines_since(), LiveSummary, LiveUsage, main(), _models(), _ms() (+39 more)

### Community 70 - "auth_dependencies.py"
Cohesion: 0.06
Nodes (54): InvalidCredentialsError, hash_password(), verify_password(), AuthController, Request -> service call, domain result -> response schema., get_controller(), get_service(), AuthRepository (+46 more)

### Community 71 - "FollowUpAction"
Cohesion: 0.08
Nodes (48): ModelDecision, ModelEvidence, ModelQuestionScore, BaseModel, What the model is asked to fill on the LangChain layer's structured calls…, The decide call's reply (follow_up_decision_v1): `gap` is null for…, parse_decision_reply(), BaseModel (+40 more)

### Community 72 - "main"
Cohesion: 0.17
Nodes (17): html_target(), main(), Path, UUID, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order., read_log_lines(), add_session() (+9 more)

### Community 73 - "test_chat_stream.py"
Cohesion: 0.13
Nodes (32): 1. Why it exists, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Still open, Learn: the interview calls on LangChain (U3b1), anyio_backend(), _ClosingStreamClient (+24 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.11
Nodes (20): 5. What can go wrong, FakeRoomTokenIssuer, A room token issuer that signs nothing: records each (room, identity) and…, The vendor library fails to build the token., code(), fixture, parametrize, POST /interviews/{id}/live-token: a short-lived LiveKit token for one… (+12 more)

### Community 75 - "test_speech.py"
Cohesion: 0.10
Nodes (21): answered(), assert_hidden(), code(), fixture, GET /interviews/{id}/questions/{qid}/speech and /messages/{mid}/speech: the…, An owner with a started backend interview: (owner, session_id, first question)., The first question answered: (owner, session_id, q1, the reaction, q2)., row() (+13 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "InterviewerInputs"
Cohesion: 0.05
Nodes (96): InterviewerUnavailableError, QuestionNotCurrentError, Every LLM provider failed (or the reply was unusable) before a question could…, InterviewerInputs, Plain values for one interviewer or decide call., Decision, Interviewer, apply_limits() (+88 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.16
Nodes (18): _appears(), keep(), _normalized(), _phone_or_keep(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, The text with email addresses and phone numbers replaced by placeholders;…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, scrub_contacts() (+10 more)

### Community 79 - "get_current_user"
Cohesion: 0.10
Nodes (24): ForbiddenError, get_current_user(), Depends, Route guard: the caller's DB role must be one of `roles`. Use for coarse gates…, check(), require_roles(), check(), AuthServiceDep (+16 more)

### Community 80 - "test_chat_contract.py"
Cohesion: 0.11
Nodes (31): GoogleSettings, Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones…, Build, StreamOutcome, _collect(), _fake_stream(), _gemini() (+23 more)

### Community 81 - "test_profile_read_resume.py"
Cohesion: 0.09
Nodes (59): _content(), _escape(), _fill(), Image, make_docx(), make_pdf(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build… (+51 more)

### Community 82 - "FakeProvider"
Cohesion: 0.06
Nodes (113): check_decision(), check_reply(), check_streamed_reply(), load_cases(), pause_for(), Path, Rule checks for one reply. Text checks look at the parsed question, or at the…, check_reply for interviewer_v5's streamed format: the CATEGORY line, then the… (+105 more)

### Community 83 - "U3b1 stage 4 (feedback on LangChain, structured score) vs. the baseline"
Cohesion: 0.08
Nodes (20): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Failures, Langfuse nesting (spec assumption to verify), Scores (+12 more)

### Community 84 - "topic_order_verdicts"
Cohesion: 0.06
Nodes (46): _arm_pins(), _grouped_for(), PinnedPrompts, Versions an arm pins on the stream route's variants; None leaves a variant on…, The versions an arm pins; None sends what the registry routes., The grouped setups an arm set runs on; empty for the older arms (they keep…, U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts() (+38 more)

### Community 85 - "test_follow_ups.py"
Cohesion: 0.22
Nodes (19): 5. What can go wrong, answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries() (+11 more)

### Community 86 - ".stream"
Cohesion: 0.36
Nodes (3): ReasoningEffort, Reply, A text reply is streamed word by word; a FakeStream as scripted. An LLMError…

### Community 87 - "Implementation Plan: Start an Interview (backend)"
Cohesion: 0.11
Nodes (18): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Start an Interview (backend), Module Structure & Layer Rules, Overview, Project Rules Applied, Ready to Implement (+10 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.05
Nodes (94): asyncio, 5. What can go wrong, 5. What can go wrong, 7. What surprised me, FakeRoom, FakeSleep, FakeTurns, Test doubles for the live agent's ports (U8b2a): a speaker, a room, a scripted… (+86 more)

### Community 89 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+6 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.14
Nodes (31): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+23 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 93 - "test_settings_base.py"
Cohesion: 0.06
Nodes (57): LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., check_env_file(), env_names(), load_subgroups(), Any (+49 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "Implementation: U8c3 — Fallback to the old voice flow"
Cohesion: 0.11
Nodes (18): 1. The offer on the ended screen, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8c3 — Fallback to the old voice flow (+10 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.21
Nodes (23): IngestError, Exception, Ingestion stopped; the message names the chunk (or the setting) and the reason,…, active(), chunks(), corpus(), FailingOn, interview() (+15 more)

### Community 98 - "load_registry"
Cohesion: 0.12
Nodes (30): load_registry(), Path, StrEnum, _read(), Status, _entry(), ok(), fixture (+22 more)

### Community 99 - "InterviewCall"
Cohesion: 0.06
Nodes (41): InterviewCall, _ms(), Played, NamedTuple, VoiceEvent, The opening line, then the question as saved. Both can be spoken over; only…, A final transcript of the candidate's speech (`speech_ended_at`: when it ended,…, While the candidate is speaking the timer waits, so a long answer is never cut… (+33 more)

### Community 100 - "Web"
Cohesion: 0.20
Nodes (5): fixture, Request, Response, The outside world of a test: which names resolve where, what each host serves,…, Web

### Community 101 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 102 - "Feature: U8f — Live call screen"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: U8f — Live call screen, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 103 - "interviews_rag_evals.py"
Cohesion: 0.04
Nodes (91): anyio, anyio_from_thread, The embedding contract features code against, separate from the chat model. An…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, pacer(), What every eval task moved onto Langfuse experiments shares (langfuse-…, Local time, as the Langfuse list shows the run's start: the name and the…, `wait()` sleeps `pause` seconds on every call but the first. Called before each… (+83 more)

### Community 104 - "exception_handlers.py"
Cohesion: 0.19
Nodes (22): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+14 more)

### Community 105 - "test_create_interview.py"
Cohesion: 0.17
Nodes (18): parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_different_users_each_keep_their_own_in_progress_session(), test_failure_while_saving_questions_rolls_everything_back() (+10 more)

### Community 106 - "Feature: Langfuse Tracing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: Langfuse Tracing, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.08
Nodes (33): _json_event(), LogEvent, parse_log(), Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).…, The requests that logged this session, oldest first: the start, then one…, Reads both log formats, so a log that rotated mid-change (`app.log.1` text,…, _split_fields() (+25 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "Tracer"
Cohesion: 0.03
Nodes (63): AbstractContextManager, Any, TraceLabels, build_tracer(), The Langfuse SDK client, for tooling in `ai` that manages prompts (the sync…, Send what is still buffered, then stop the background exporter. Called once at…, On only when both keys are set. `environment` labels every trace: the caller…, Tracer (+55 more)

### Community 111 - "test_answer_stream.py"
Cohesion: 0.07
Nodes (25): 6. Try it yourself, assert_one_terminal(), follow_up_json(), message_count(), anyio, fixture, parametrize, POST /interviews/{id}/messages/stream: one answer turn as Server-Sent Events… (+17 more)

### Community 112 - "profile_reply.py"
Cohesion: 0.06
Nodes (55): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, NamedTuple, What one summary call gave: the usable summary (None when it can't replace the…, SummaryOutcome (+47 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.11
Nodes (16): Each active note's roles and levels, by note key: who can be given it (the eval…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me / measurements (+8 more)

### Community 115 - "merge_note_rankings"
Cohesion: 0.30
Nodes (14): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores., test_a_job_description_fill_note_also_in_the_profile_side_is_kept_once(), test_a_profile_note_the_job_description_already_picked_is_not_repeated() (+6 more)

### Community 116 - "Role"
Cohesion: 0.14
Nodes (35): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, Role, ground_profile() (+27 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_stream_turn.py"
Cohesion: 0.18
Nodes (30): What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, collect(), collect_failed(), follow_up_json(), inputs(), kinds(), make_interviewer() (+22 more)

### Community 120 - "test_eval_runs.py"
Cohesion: 0.09
Nodes (32): _evaluation(), git_commit(), Any, CompletedProcess, Score, Run every case once, in order, as one Langfuse experiment run; whatever the run…, The short commit hash, `-dirty` when the working tree has changes, `unknown`…, What produced a run, as the strings Langfuse stores: the run explains itself… (+24 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.12
Nodes (31): notes_fingerprint(), A short id for the ingested notes: changes when any note changes, not when the…, 6a. Compare experiment runs, test_the_notes_fingerprint_changes_when_one_note_changes_but_not_with_order(), embedder(), labelled(), lf(), fixture (+23 more)

### Community 124 - "extract_profile"
Cohesion: 0.12
Nodes (17): Condense a long job description once, so later calls send less…, extract_profile(), Extraction, ExtractionFailedError, ChatModel, Exception, NamedTuple, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the… (+9 more)

### Community 125 - "summarize_job_description"
Cohesion: 0.20
Nodes (17): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), 5. What can go wrong, llm_lines(), no_retry_waits(), fixture, parametrize (+9 more)

### Community 126 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links, Open Questions (+7 more)

### Community 127 - "test_reply_contract.py"
Cohesion: 0.31
Nodes (17): parse(), parametrize, reply(), test_a_bad_note_is_dropped_but_the_question_is_kept(), test_a_field_other_than_question_category_and_note_is_still_rejected(), test_a_question_already_asked_is_rejected_ignoring_case_and_spacing(), test_a_single_code_fence_is_accepted(), test_a_valid_note_is_kept_trimmed() (+9 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "test_live_caller.py"
Cohesion: 0.14
Nodes (14): struct, nearest_rank(), Result, anyio_backend(), fixture, The parts of the scripted caller (live_caller.py) that need no room: the WAV…, Every reading is later than the one before, so "before" and "after" never tie., test_every_pause_is_in_range_and_a_pause_answer_has_no_wait_phrase() (+6 more)

### Community 131 - "interviews_context.py"
Cohesion: 0.03
Nodes (138): ChatMessage, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, langchain_message(), prompt_template(), Any (+130 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_service.py"
Cohesion: 0.09
Nodes (39): Limits, thresholds and messages of the résumé upload (resume-upload spec)., The résumé upload, in separate steps: read -> scrub -> extract (LLM) -> parse…, _clean(), _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective() (+31 more)

### Community 134 - "test_feedback_turn.py"
Cohesion: 0.16
Nodes (22): Clock, generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, score(), score_inputs(), score_json(), SlowFirstCall (+14 more)

### Community 135 - "Blind ranking"
Cohesion: 0.06
Nodes (33): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid, Setup notes-qa-junior (+25 more)

### Community 136 - "test_prompt_sync.py"
Cohesion: 0.16
Nodes (19): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, registry(), run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash() (+11 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "interviews_schema.py"
Cohesion: 0.05
Nodes (81): current_request_id(), FeedbackStatus, MessageKind, MessageRole, StrEnum, Transcript item kinds: a question comes from interview_questions, the other two…, The SSE event names of a streamed turn: the contract with the client. `done`…, A feedback row's life: `generating` while a request holds it, then `generated`… (+73 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 142 - "Implementation: U3b2 — Retrieval on LangChain"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U3b2 — Retrieval on LangChain, Known Issues, Links (+5 more)

### Community 143 - "check_prompts"
Cohesion: 0.09
Nodes (35): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 2. What it is (+27 more)

### Community 144 - "interviews_knowledge_utils.py"
Cohesion: 0.13
Nodes (22): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _embed(), Corpus, embedding_text(), _hash(), _listed(), NoteChunk (+14 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "Feature: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.18
Nodes (10): Acceptance Criteria, Blockers, Constraints, Feature: SSE Streaming of the Interview Turn (Slice 4), Goal, Non-Functional, Out of Scope, Problem (+2 more)

### Community 148 - "test_feedback_context.py"
Cohesion: 0.24
Nodes (19): Evidence, FeedbackThread, NamedTuple, One main question with its follow-ups and every answer: what one set of scores…, ThreadTurn, Step 4 of the feedback plan: what the score and write calls send, through the…, score_inputs(), scored() (+11 more)

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 151 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (24): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+16 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: U8a — LiveKit spike"
Cohesion: 0.10
Nodes (20): 6. Live runs and learnings (done), Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Findings (+12 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.10
Nodes (34): ingest_corpus(), IngestCounts, NamedTuple, corpus(), embedder(), has_notes(), notes_on_for_every_case(), fixture (+26 more)

### Community 156 - "test_feedback_evals.py"
Cohesion: 0.08
Nodes (51): feedback_dataset_items(), feedback_trace_output(), Any, The cases as dataset items: the interview as input, the bands as the expected…, What came out next to what was wanted: the verdict, the overall against its…, case(), Grader, lf() (+43 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.11
Nodes (17): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues (+9 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.13
Nodes (14): 9. Review gate (user), Baseline Failures, Changes Made, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links, Open Questions (+6 more)

### Community 159 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 160 - "FakeStream"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+5 more)

### Community 161 - "Feature: U8b2a — The agent runs a saved interview"
Cohesion: 0.14
Nodes (13): Blockers, Defaults chosen without asking (overrule at review), Feature: U8b2a — The agent runs a saved interview, Functional, Goal, Non-Functional, Out of Scope, Problem (+5 more)

### Community 162 - "Implementation Plan: U8c3 — Fallback to the old voice flow"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8c3 — Fallback to the old voice flow, Implementation Steps, Overview, Plan Review (+5 more)

### Community 163 - "Feature: U8c3 — Fallback to the old voice flow"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c3 — Fallback to the old voice flow, Functional, Goal, Non-Functional (+5 more)

### Community 164 - "build_live_stt"
Cohesion: 0.21
Nodes (13): build_live_stt(), build_live_tts(), The Deepgram plugins the live agent worker plugs into its LiveKit session:…, Streaming transcription for the call; None without a Deepgram key., The interviewer's voice for the call; None without a Deepgram key., livekit_plugins, STT, anyio (+5 more)

### Community 165 - "test_transcript.py"
Cohesion: 0.27
Nodes (11): fixture, shape(), started(), test_a_legacy_answer_without_a_reaction_has_no_item(), test_abandoned_session_stops_where_it_was_left(), test_answered_turns_come_back_in_conversation_order(), test_completed_session_shows_every_question(), test_fresh_session_shows_only_the_first_question() (+3 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "Implementation Plan: U8f — Live call screen"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8f — Live call screen, Overview, Plan Review, Project Rules Applied (+5 more)

### Community 169 - "test_start_with_profile.py"
Cohesion: 0.08
Nodes (33): UUID, The user's stored profile for an interview prompt, read live (never copied onto…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself (+25 more)

### Community 170 - "Implementation: Langfuse Tracing"
Cohesion: 0.17
Nodes (11): Baseline Failures, Commit message suggestion, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 171 - "InterviewQuestion"
Cohesion: 0.14
Nodes (22): build_threads(), Stored rows as plain values, one thread per main question in interview order (a…, QuestionSource, Who wrote a stored question: the LLM, or (older sessions, whose questions were…, InterviewQuestion, A question as it was shown: written by the LLM, or (older sessions) stored up…, Every stored question, grouped by interview in creation order (UUIDv7), for the…, bad_parent() (+14 more)

### Community 172 - "follow_up"
Cohesion: 0.08
Nodes (27): Slice 3: Structured follow-up decisions, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split) (+19 more)

### Community 173 - "4. How it works"
Cohesion: 0.11
Nodes (20): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+12 more)

### Community 174 - "TurnTakingCounts"
Cohesion: 0.06
Nodes (37): call_usage_log_fields(), Any, The fields of the call's one `live_call_usage` line: numbers and model names…, log_usage(), Summed over the calls that logged `live_call_usage` (U8c1): wait phrases heard,…, TurnTakingCounts, Affected Files & Patterns, Architecture & Design (+29 more)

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

### Community 179 - "run_rag_task"
Cohesion: 0.11
Nodes (19): ChatModel, Namespace, run_rag_task(), _session(), 13. Phase 2 real runs (yours), Baseline Failures, Changes Made, Current Step (+11 more)

### Community 180 - "hint_for"
Cohesion: 0.03
Nodes (71): Any, TraceLabels, The stream was closed before it finished (client left, or the turn's deadline…, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,… (+63 more)

### Community 181 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+8 more)

### Community 182 - "AiSettings"
Cohesion: 0.07
Nodes (41): AiSettings, Path, Build every group from the environment and `env_file` (`None`: the environment…, App, database and auth settings. Every other group lives with its owner: the AI…, Settings, known_env_names(), Every variable some settings group reads: core, AI and the interviews feedback…, Affected Files & Patterns (+33 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "Implementation: U8c1 — Turn-taking and timing"
Cohesion: 0.09
Nodes (21): on_user_state(), Plan Review, Skills Consulted, 7. Live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step (+13 more)

### Community 185 - "Implementation Steps"
Cohesion: 0.05
Nodes (45): _formatter(), _json(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, Makes `fields` (at least `request_id`) part of every log line inside the block., request_log_context() (+37 more)

### Community 186 - "Role"
Cohesion: 0.05
Nodes (42): health_check(), permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role, CurrentUserDep, raise_conflict(), raise_crash() (+34 more)

### Community 187 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.17
Nodes (17): Known Issues, Test Results, Baseline Failures, Baseline Failures, Baseline Failures, budget(), llm_lines(), fixture (+9 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.15
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 190 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 191 - "ProfileService"
Cohesion: 0.10
Nodes (22): ChatModel, _out(), ProfileController, The signed-in user's résumé profile: request -> ProfileService, stored row ->…, delete_profile(), get_profile(), post, ProfileUser (+14 more)

### Community 193 - "StreamedTurn"
Cohesion: 0.17
Nodes (9): Affected Files & Patterns, Step 2: Event contract, _next(), NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, Builds a reply in the exact shape the interviewer LLM must produce., _reply_json() (+1 more)

### Community 203 - "Feature: U8c2 — Barge-in"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c2 — Barge-in, Goal, Non-Functional, Out of Scope (+4 more)

### Community 207 - "Feature: Settings refactor (grouped, owned by their users)"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: Settings refactor (grouped, owned by their users), Functional, Goal, Non-Functional, Out of Scope (+5 more)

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
Cohesion: 0.12
Nodes (18): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+10 more)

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
Cohesion: 0.28
Nodes (12): candidate_messages(), noted(), fixture, run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer() (+4 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "Implementation Plan: U8b2a — The agent runs a saved interview"
Cohesion: 0.07
Nodes (26): UUID, A user by id, for callers that already hold a verified id (the live agent: the…, ChatContext, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8b2a — The agent runs a saved interview, Overview (+18 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "test_turn_unavailable.py"
Cohesion: 0.23
Nodes (12): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+4 more)

### Community 249 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "Implementation: U4 Prompt Registry"
Cohesion: 0.13
Nodes (14): 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U4 Prompt Registry, Known Issues, Links (+6 more)

### Community 252 - "note_parsing.py"
Cohesion: 0.12
Nodes (21): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), header() (+13 more)

### Community 253 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 255 - "test_layers.py"
Cohesion: 0.08
Nodes (49): ast, 5. What can go wrong, 6. Try it yourself, Testing Strategy, 5. What can go wrong, Known Issues, Layer test and the note parser (step 7), check_ai() (+41 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "Learn: Job URL import and SSRF (Slice 8b)"
Cohesion: 0.17
Nodes (11): is_public_address(), True only for a globally routable unicast address., 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+3 more)

### Community 258 - "Feature: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Feature: Layered Modules (route -> controller -> service -> repository), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 259 - "interviews_constants.py"
Cohesion: 0.04
Nodes (117): prompt_registry(), The app's registry, loaded once per process., InterviewType, JobRole, Level, EvalSetup, ExtraSetupFields, Gap (+109 more)

### Community 260 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 261 - "fakes_clients.py"
Cohesion: 0.06
Nodes (46): AgentDispatchError, Exception, The live-voice contract features code against: a ticket to join one room, and…, The vendor failed to build or sign a room token. The message is generic: the…, The vendor failed to send the agent into a room. The message is generic: the…, What a client needs to join: the server URL, a token for one room, the room,…, RoomAccess, RoomTokenError (+38 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "Implementation Plan: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+3 more)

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

### Community 269 - "test_knowledge_postgres.py"
Cohesion: 0.10
Nodes (28): alembic_config, KnowledgeChunk, Store one chunk with its scopes, retiring the row it replaces, in one commit (a…, cosine_similarity(), 1 = same direction (same meaning), 0 = unrelated, -1 = opposite. Length is…, os, cuewise-be, Development database (Postgres 18 + pgvector) (+20 more)

### Community 270 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+5 more)

### Community 271 - "test_posting_summaries.py"
Cohesion: 0.29
Nodes (13): fill_summaries(), main(), ChatModel, Path, The postings with a summary added where there was none, and one message per…, save_postings(), posting(), The posting-summaries command (U5a): the app's own summary call, once per… (+5 more)

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.09
Nodes (20): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions (+12 more)

### Community 273 - "test_ai_config.py"
Cohesion: 0.16
Nodes (41): EmbeddingsSettings, Reference-note retrieval, through Gemini's native endpoint. The key is…, env(), _google(), _load(), fixture, MonkeyPatch, parametrize (+33 more)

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

### Community 293 - "pytest"
Cohesion: 0.05
Nodes (18): pytest, parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions(), parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms() (+10 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "InterviewsRepository"
Cohesion: 0.03
Nodes (53): Protocol, `audio` is a whole recording in a container the vendor detects itself (WebM,…, Transcriber, Protocol, `text` spoken in the configured voice, as one whole clip., SpeechSynthesizer, get_voice_controller(), get_voice_service() (+45 more)

### Community 296 - "test_reaction_pick.py"
Cohesion: 0.10
Nodes (27): LevelGroup, Reactions are warmer for people early in their career and briefer for…, pick_reaction(), Random, A predefined, neutral acknowledgement for the answer just given; never the same…, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions (+19 more)

### Community 297 - "FakeSdk"
Cohesion: 0.19
Nodes (6): Skills Consulted, Testing Strategy, Constraints, FakeSdk, The slice of the Langfuse SDK the sync uses. A label lives on one version of a…, The registry version that carries `label` on this prompt.

### Community 298 - "Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): ExtraSetup, A generation-only setup (not a shared eval case): the injection and mismatch…, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?), Overview (+6 more)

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
Cohesion: 0.17
Nodes (11): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 304 - "Implementation: U5d — Focus the questions"
Cohesion: 0.09
Nodes (22): What a grouped arm sends on the stream route, chosen per write as the app does:…, u5n_arm_prompts(), 4 (done) → waiting for the maintainer, Baseline Failures, Check results, Current Step, Debug Log, Implementation: U5d — Focus the questions (+14 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.06
Nodes (61): BaseModel, The speech-to-text contract features code against, separate from the text-only…, What the vendor heard. `text` may be blank (silence); the caller decides what…, TranscriptionResult, BaseModel, The text-to-speech contract features code against, next to the speech-to-text…, One spoken clip. `content_type` is what the vendor says the audio is: the…, SynthesisResult (+53 more)

### Community 309 - "LLMError"
Cohesion: 0.05
Nodes (82): LLMBadResponseError, LLMError, LLMResult, Exception, Base for every provider failure. `retryable` marks faults that may pass on…, A 200 whose body is unusable (not JSON, no choices, blank text). Not transient,…, ContextManager, ContextTooLargeError (+74 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+1 more)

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
Cohesion: 0.08
Nodes (39): _check_question(), HeaderSplit, InterviewerReply, _normalized(), parse_interviewer_reply(), parse_streamed_reply(), NamedTuple, interviewer_v5's finished question text, checked like a v4 reply. It was… (+31 more)

### Community 316 - "test_knowledge_ingest_cli.py"
Cohesion: 0.08
Nodes (33): main(), _parser(), ArgumentParser, Slices in detail, U0: Baselines, U1: structlog, U4: Prompt templates + Langfuse Prompt Management, U5: Improve the current RAG (targeted) (+25 more)

### Community 317 - "Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request), Functional, Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 318 - "test_live_turn_service.py"
Cohesion: 0.06
Nodes (70): anyio_to_thread, Clock, Protocol, StrEnum, The live interviewer's rules, with no LiveKit in them (U8b2a): what to say on…, Room, Speaker, _State (+62 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "test_generation_eval.py"
Cohesion: 0.10
Nodes (38): _post_judgements(), Read your filled-in sheet, print how often each arm ranked first, then post…, Post every rank (and rating) to its arm's result; returns the line saying what…, run_ranking(), Test Cases, arm_of(), corpus(), fill() (+30 more)

### Community 322 - "run_name"
Cohesion: 0.11
Nodes (18): Unique per command, repeat and arm (Langfuse merges runs that share a name on…, run_name(), Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional (+10 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "LiveAgentSettings"
Cohesion: 0.06
Nodes (56): AgentServer, AgentSessionUsage, Stop the line playing now and any queued behind it. True when a line was…, call_usage_fields(), Interrupt what is playing now and anything queued behind it (LiveKit's…, What the call used, for the cost per minute: counts and vendor/model names, no…, How the session handles turns. LiveKit's end-of-turn model decides when an…, turn_handling_for() (+48 more)

### Community 325 - "run_retrieval"
Cohesion: 0.11
Nodes (31): _label_problems(), load_gaps(), load_postings(), Posting, _posting_case(), posting_cases(), _posting_problems(), Path (+23 more)

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.22
Nodes (8): Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy, Trade-offs & Rationale

### Community 330 - "ErrorResponse"
Cohesion: 0.03
Nodes (80): ErrorResponse, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied, Ready to Implement (+72 more)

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

### Community 335 - "live_caller.py"
Cohesion: 0.38
Nodes (11): build_clips(), clock(), main(), part_a(), part_b(), part_c(), _pause(), _phrase() (+3 more)

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - ".routes"
Cohesion: 0.07
Nodes (28): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+20 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "test_tracing_lifespan.py"
Cohesion: 0.25
Nodes (6): fastapi_testclient, The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 341 - "RetryPolicy"
Cohesion: 0.02
Nodes (102): _Call, _OutOfTime, Logger, T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync…, The same rules for an async attempt; waits are awaited, so the event loop stays…, Log why a stamped error ends the call. Public for the stream, whose failure…, The state of one call (its start, budget, attempt count and event label). Built… (+94 more)

### Community 344 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 347 - "Implementation Plan: U8a — LiveKit spike"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8a — LiveKit spike, Overview, Project Rules Applied, Ready to Implement (+2 more)

### Community 348 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Ready to Implement, Skills Consulted (+2 more)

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
Cohesion: 0.10
Nodes (26): EmbeddingResult, BaseModel, GoogleEmbedder, BaseTransport, The top-k eligible notes for one query vector that clear the threshold, most…, 1. Why it exists, 2. What it is, 3. When to use it (+18 more)

### Community 368 - "test_llm_fixture.py"
Cohesion: 0.33
Nodes (9): _ask(), parametrize, The `llm` fixture (U3b1): the chat model the app gets serves every task,…, _streamed(), test_a_scripted_error_reaches_the_chat_model_caller_unchanged(), test_one_write_script_serves_blocking_and_streamed_calls_in_order(), test_the_chat_model_routes_by_system_prompt(), test_the_summary_goes_to_its_own_chat_fake() (+1 more)

### Community 369 - "Call"
Cohesion: 0.22
Nodes (6): RemoteParticipant, Call, listen(), Self, One interview: started through the API, joined as its owner, with a microphone…, Track

### Community 370 - ".validate"
Cohesion: 0.11
Nodes (13): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me (+5 more)

### Community 371 - "InterviewSession"
Cohesion: 0.16
Nodes (19): InterviewSession, 5. What can go wrong, AnswerController.stream_answer driven directly, for what a test client can't…, saved_answers(), summaries(), test_closing_the_stream_mid_turn_saves_nothing(), test_leaving_while_the_decide_call_runs_saves_nothing(), test_leaving_while_the_question_streams_cancels_the_call_and_saves_nothing() (+11 more)

### Community 372 - "interviews_live_service.py"
Cohesion: 0.06
Nodes (49): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, AgentDispatcher, Protocol, A token that lets `identity` join `room` only. Raises `RoomTokenError` when it…, Ask the vendor to send the interviewer agent into `room`, and wait for the…, RoomTokenIssuer, LiveVoiceUnavailableError (+41 more)

### Community 373 - "Setup strong-backend-mid-no-jd+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid-no-jd+resume, X, Y

### Community 374 - "Setup strong-backend-mid+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid+resume, X, Y

### Community 375 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Changes Made, Implementation: Job URL (Slice 8b), Known Issues, Links, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 376 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "LLMTimeoutError"
Cohesion: 0.04
Nodes (74): attempt(), invoke(), LLMRateLimitError, LLMRequestError, LLMTimeoutError, Other 4xx (bad key, bad request): retrying sends the same broken request again., _from_status(), _google_error() (+66 more)

### Community 380 - "Learn: Turn-taking and timing in a live voice interview (U8c1)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Turn-taking and timing in a live voice interview (U8c1)

### Community 381 - "parse_write_reply"
Cohesion: 0.27
Nodes (9): _check_lengths(), parse_write_reply(), The labelled text the write call is asked for (the parser reads it back…, The write call's text, slot by slot: every section once and in order, list…, _slots(), WriteText, test_a_valid_write_reply_is_parsed_into_slots(), test_blank_lines_and_a_wrapped_summary_are_accepted() (+1 more)

### Community 382 - "AppLogs"
Cohesion: 0.20
Nodes (4): AppLogs, LoggedLine, One JSON line of the log file, read the way older tests read a log record:…, _shown()

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "._provider_call"
Cohesion: 0.31
Nodes (6): _message(), AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 385 - "Learn: the live call screen (U8f)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 386 - "types.py"
Cohesion: 0.18
Nodes (8): downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, portable_vector(), Column types shared by every module., A fixed-size vector column: pgvector's `vector(size)` on Postgres, a JSON list…, pgvector_sqlalchemy, sqlalchemy_types, TypeEngine

### Community 387 - "._run"
Cohesion: 0.39
Nodes (6): _Claim, _Outcome, Any, NamedTuple, Too little to assess (the code's pre-check, or the model's flag): final, with…, How a generation ended, for the trace (metadata only).

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 390 - "Implementation Plan: U3b2 — Retrieval on LangChain"
Cohesion: 0.22
Nodes (8): Approaches Considered, Blockers & Resolutions, Implementation Plan: U3b2 — Retrieval on LangChain, Overview, Project Rules Applied, Skills Consulted, Spec Requirements -> Implementation, Trade-offs & Rationale

### Community 391 - "AgentAudio"
Cohesion: 0.22
Nodes (3): AgentAudio, What the agent's audio track did: when it was loud and for how long. Pure, so…, test_agent_audio_counts_only_loud_frames()

### Community 392 - "test_answer_llm.py"
Cohesion: 0.28
Nodes (4): Answer every question of a started interview; returns the list of answer…, run_interview(), test_reactions_never_repeat_back_to_back_and_survive_a_reload(), test_the_final_answer_closes_without_an_llm_call()

### Community 393 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

### Community 394 - "uuid"
Cohesion: 0.11
Nodes (31): Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin, Base, InterviewSessionChunk (+23 more)

### Community 395 - "SafeFetcher"
Cohesion: 0.08
Nodes (24): _decode(), FetchedPage, FetchError, BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach…, Scheme, credentials, port and every resolved address. Returns the address to… (+16 more)

### Community 396 - "Feature: U8c1 — Turn-taking and timing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c1 — Turn-taking and timing, Functional, Goal, Non-Functional (+5 more)

### Community 399 - "U0 baselines"
Cohesion: 0.18
Nodes (10): Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines, U5a baselines (new retrieval case set; notes vs no notes) (+2 more)

### Community 400 - "ProfileRepository"
Cohesion: 0.21
Nodes (7): ProfileRepository, datetime, UUID, End the read transaction before the slow model call, so no connection sits idle…, The user's one profile, inserted or replaced in one commit. Select-then-write…, Hard delete; a no-op when there is none., Project Rules Applied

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
Nodes (11): Slice 10: Provider fallback chain, Slice 1: Answer → reply (no streaming), Slice 2: Prompts as data + injection safety, Slice 4: SSE streaming, Slice 5: Evals (the habit, made repeatable), Slice 6: Feedback and scoring, Slice 7: Eval maturity (trust the judge, catch regressions), Slice 9: Tool use and agents (+3 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "db"
Cohesion: 0.08
Nodes (25): Learning Log (`learnings.md`), 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+17 more)

### Community 410 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 412 - "Implementation: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.06
Nodes (29): Run each sample-rate conversion a call uses once, before any call starts. On…, warm_up_resamplers(), 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+21 more)

### Community 415 - "test_agent_livekit.py"
Cohesion: 0.04
Nodes (73): AgentSession, attach_events(), on_close(), on_error(), on_participant_left(), spawn(), count_turn_detector_failures(), InterviewerAgent (+65 more)

### Community 416 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

### Community 417 - "Learn: the interviewer agent that runs a saved interview (U8b2a)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: the interviewer agent that runs a saved interview (U8b2a), Start the worker

### Community 418 - "EmbeddingSizeError"
Cohesion: 0.29
Nodes (5): EmbeddingSizeError, A vector of another length than configured. Vectors of different sizes can't be…, Any, Response, 6. Try it yourself

### Community 420 - "CandidateProfile"
Cohesion: 0.08
Nodes (46): CandidateProfile, The candidate profile: what a résumé becomes, what is stored, and what the API…, ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple, Scoring an extracted profile against a hand-labelled synthetic résumé (resume-… (+38 more)

### Community 421 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

### Community 422 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 423 - "._generate"
Cohesion: 0.50
Nodes (3): Any, BaseMessage, ChatResult

### Community 424 - "interviews/conftest.py"
Cohesion: 0.03
Nodes (87): Per-user cap on live-token requests. One limiter instance per process (see…, Per-user caps on paid speech calls. One limiter instance per process: every…, RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., RateLimiter, In-memory fixed-window rate limiting for sensitive endpoints. Per process only:…, Count one request for `key`: None when allowed, else whole seconds until its…, per_user_limit() (+79 more)

### Community 425 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 426 - "AI Engineering Upgrade Path (Cuewise)"
Cohesion: 0.22
Nodes (8): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, U5c: Eval-gated changes (moved out of U5 on 2026-12-06), U6: Langfuse evaluators (moved after the MVP on 2026-12-06)

### Community 428 - "Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)"
Cohesion: 0.29
Nodes (6): 1. Where 8a stands, 3. Commands, 4. Environment gotchas, 5. Test baseline to compare against, 7. Reference material, Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)

### Community 429 - "test_fakes.py"
Cohesion: 0.29
Nodes (6): test_a_slow_fake_embedder_waits_at_most_its_budget_then_times_out(), test_fake_embedder_honors_scripted_vectors_and_errors(), test_fake_embedder_is_deterministic_and_records_texts_kinds_and_budgets(), test_fake_records_the_budget_it_was_given(), test_fake_records_the_reasoning_effort(), test_fake_runs_the_on_call_hook_at_call_time()

### Community 431 - "Mic"
Cohesion: 0.38
Nodes (3): Mic, A microphone that never goes silent on the wire: waiting is done by feeding…, Feed silence until `done()` or `timeout` seconds; True when `done()` came first.

### Community 432 - "experiments"
Cohesion: 0.50
Nodes (4): case(), experiments(), fixture, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…

### Community 435 - "Implementation Plan: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.11
Nodes (17): 9. Go deeper / Still open, Architecture & Design, Blockers & Resolutions, Goals and edge cases (stand-in for the spec), Implementation Plan: Three New Interview Roles (designer, qa, devops), Implementation Steps, Overview, Project Rules Applied (+9 more)

### Community 436 - "read_wav"
Cohesion: 0.29
Nodes (7): The PCM of an Aura `linear16` WAV. Parsed by hand: a streamed WAV may carry a…, read_wav(), parametrize, A WAV header the way a streamed response writes it (an unknown data length)…, test_read_wav_refuses_what_it_cannot_play(), test_read_wav_takes_the_audio_even_when_the_declared_length_is_wrong(), wav()

### Community 439 - "5. What can go wrong"
Cohesion: 0.18
Nodes (12): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 8. Check your understanding, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback), stored_scores_json() (+4 more)

### Community 440 - "Task"
Cohesion: 0.21
Nodes (10): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, Task, Affected Files & Patterns, test_over_the_limit_drops_ledger_entries_first_then_window_turns_never_the_latest(), manager() (+2 more)

### Community 441 - "Langfuse Prompt Migration"
Cohesion: 0.33
Nodes (5): 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites

### Community 442 - "compute_overall"
Cohesion: 0.47
Nodes (6): compute_overall(), The mean of every criterion score of every main question, rounded half up to…, 6. Try it yourself, score(), test_the_overall_is_the_mean_of_every_criterion_score(), test_the_overall_rounds_half_up_to_one_decimal()

### Community 443 - "Langfuse Prompt Migration"
Cohesion: 0.33
Nodes (5): 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites

### Community 444 - "U3b2 (retrieval on LangChain) vs. the baseline"
Cohesion: 0.33
Nodes (4): Case-by-case check (Langfuse), Scores, Should this be the new baseline?, U3b2 (retrieval on LangChain) vs. the baseline

### Community 447 - ".chat"
Cohesion: 0.40
Nodes (4): 1. Inventory every prompt (before writing any code), 1. Inventory every prompt (before writing any code), Constraints, LLMStream

## Knowledge Gaps
- **1834 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1829 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3928 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **80 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `test_generation_arms.py`, `interviews_context.py`, `interviews_constants.py`, `errors.py`, `build_context_manager`, `test_feedback_turn.py`, `test_prompt_sync.py`, `test_summary_evals.py`, `interviews_shared_dependencies.py`, `test_ranking_verdict.py`, `InputCase`, `5. What can go wrong`, `test_feedback_endpoint.py`, `test_feedback_evals.py`, `main`, `interviews_feedback_evals.py`, `FakeChatModel`, `Completed Steps`, `CandidateProfile`, `pytest`, `InterviewsRepository`, `RecordingClient`, `llm`, `experiments`, `run_rag_task`, `hint_for`, `LLMError`, `test_profile_extract.py`, `build_chat_model`, `test_live_turn_service.py`, `ProfileService`, `prompts_sync.py`, `test_generation_eval.py`, `User`, `run_name`, `run_retrieval`, `FollowUpAction`, `test_chat_stream.py`, `InterviewerInputs`, `FakeProvider`, `test_tracing_lifespan.py`, `RetryPolicy`, `test_prompt_store.py`, `interviews_rag_evals.py`, `test_retrieval_eval.py`, `test_eval_runs.py`, `LLMTimeoutError`, `summarize_job_description`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `interviews_constants.py`, `interviews_context.py`, `errors.py`, `Implementation Plan: U3b2 — Retrieval on LangChain`, `fakes_clients.py`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `interviews_knowledge_utils.py`, `Reset`, `main`, `FakeStream`, `FakeChatModel`, `Completed Steps`, `InterviewsRepository`, `owned_session`, `InterviewQuestion`, `llm`, `main.py`, `hint_for`, `test_gateway.py`, `test_streamed_reply.py`, `Embedder`, `Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)`, `FakeEmbedder`, `test_chat_stream.py`, `InterviewerInputs`, `FakeProvider`, `RetryPolicy`, `Cuewise BE — Project Instructions`, `interviews_rag_evals.py`, `Feature: Langfuse Tracing`, `GoogleEmbedder`, `profile_reply.py`, `LLMTimeoutError`, `extract_profile`, `summarize_job_description`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Why does `FakeChatModel` connect `FakeChatModel` to `test_generation_arms.py`, `interviews_constants.py`, `test_feedback_turn.py`, `build_context_manager`, `test_summary_evals.py`, `uuid`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `test_posting_summaries.py`, `FakeStream`, `CandidateProfile`, `interviews/conftest.py`, `Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)`, `llm`, `main.py`, `LLMError`, `test_profile_extract.py`, `Learn: a provider fallback chain (U3c, built; real-model runs pending)`, `Implementation Steps`, `build_chat_model`, `test_live_turn_service.py`, `FollowUpAction`, `test_chat_stream.py`, `InterviewerInputs`, `test_chat_contract.py`, `.routes`, `FakeProvider`, `Implementation: AI module restructure`, `interviews_rag_evals.py`, `Tracer`, `summarize_job_description`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Are the 57 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 57 INFERRED edges - model-reasoned connections that need verification._
- **Are the 32 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 32 INFERRED edges - model-reasoned connections that need verification._
- **Are the 64 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 64 INFERRED edges - model-reasoned connections that need verification._
- **Are the 100 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 100 INFERRED edges - model-reasoned connections that need verification._
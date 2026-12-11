# Graph Report - cuewise-be  (2026-12-11)

## Corpus Check
- 710 files · ~752,321 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 14 file(s) not represented in the graph (top: .jsonl 5, (none) 4, .example 1)

## Summary
- 10074 nodes · 27545 edges · 443 communities (376 shown, 67 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 5622 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `0cd1fa8f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- FakeEmbedder
- test_interview_report.py
- test_ranking_verdict.py
- errors.py
- interviews_feedback_evals.py
- interviews_job_url_service.py
- Tracer
- test_summary_evals.py
- get_context_manager
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- interviews_rag_evals.py
- test_deepgram.py
- LiveAgentSettings
- LLMBadResponseError
- test_safe_fetch.py
- test_stream_turn.py
- main.py
- cuewise-be
- PageParams
- pytest
- test_feedback_endpoint.py
- test_feedback_context.py
- decode_token
- CaseResult
- test_profile_context.py
- interviews_feedback_service.py
- test_chat.py
- Settings
- Completed Steps
- test_profile_eval_metrics.py
- retrieval_run_scores
- interviews_knowledge_utils.py
- interviews/conftest.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- run_scenario
- Blind ranking
- llm
- test_transcribe.py
- test_config.py
- test_speech_contracts.py
- 4. How it works
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- test_context_strategies.py
- Learn: Layered architecture (route -> controller -> service -> repository)
- test_profile_extract.py
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- Task
- test_rag_evals.py
- test_live_turn_service.py
- KnowledgeRepository
- Rules
- tracing_tracer.py
- test_feedback_contract.py
- test_retrieval_service.py
- VoiceService
- test_profile_routes.py
- JobRole
- test_live_summary.py
- Permission
- test_job_url_utils.py
- main
- FakeChatModel
- test_live_token.py
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- Implementation Steps
- scrub_contacts
- require_permissions
- LiveKitAgentDispatcher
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
- Implementation: U8c3 — Fallback to the old voice flow
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- prompts_registry.py
- InterviewCall
- Web
- get_clock
- Learn: LangChain as the call layer, one task at a time (U3a)
- LLMResult
- test_evals.py
- test_create_interview.py
- Feature: Langfuse Tracing
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- test_tracing.py
- test_answer_stream.py
- profile_reply.py
- Langfuse
- Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- ReferenceNote
- Implementation: U5d — Focus the questions
- The fundamentals
- Langfuse Implementation Notes
- Implementation: U5n — Make the notes help
- test_eval_runs.py
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- total
- summarize_job_description
- interviews_report_render.py
- Implementation: AI module restructure
- Langfuse Dataset Construction
- Langfuse v4 project migration
- split_wait_phrase
- build_context_manager
- Judge Calibration
- profile_resume_utils.py
- test_feedback_turn.py
- Blind ranking
- get_logger
- Prompt Engineering
- test_live_caller.py
- Langfuse Implementation Notes
- QuestionTurn
- interviews_knowledge_ingest.py
- Feature: Context Management for the Interview LLM Calls
- Implementation: T1 — Time-based interviews
- Langfuse v4 project migration
- Judge Calibration
- Feature: SSE Streaming of the Interview Turn (Slice 4)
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
- check_sdks
- interviews_job_url_utils.py
- test_chat_contract.py
- Implementation Plan: U8c3 — Fallback to the old voice flow
- Feature: U8c3 — Fallback to the old voice flow
- Implementation Plan: U8f — Live call screen
- Implementation: Split interviews_dependencies.py by responsibility
- Implementation: LLM as the Interviewer (it asks the questions)
- exception_handlers.py
- Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted
- Learnings: U5d — Focus the questions
- test_answer_with_profile.py
- test_reply_contract.py
- Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- TurnTakingCounts
- Blind ranking
- _one
- Feature: U1 structlog (structured JSON logs)
- live_caller.py
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- Implementation Plan: Eval runs in Langfuse (scores + datasets)
- Implementation: U3b1 Interview calls on LangChain
- Implementation: Langfuse Tracing
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: U8c1 — Turn-taking and timing
- test_prompt_sync.py
- test_guards.py
- test_turn_budget.py
- Platform and DevOps practice
- profile_evals.py
- Implementation: Context Management for the Interview LLM Calls
- profile_service.py
- users_utils.py
- experiments
- Feature: U8c2 — Barge-in
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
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
- Implementation Plan: U8b2b — Repeat, finish on feedback, measure
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Call
- Implementation Plan: Three New Interview Roles (designer, qa, devops)
- Feature: U5n — Make the notes help
- prompt_template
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
- test_keyterms.py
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
- get_now
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- Implementation: Three New Interview Roles (designer, qa, devops)
- RequestContextMiddleware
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
- speak_reaction
- Feature: U5d — Focus the questions
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- FakeSleep
- job_description_summary_v1.md
- job_description_summary_v2.md
- test_generation_eval.py
- Feature: Langfuse experiments for the interviews evals
- Feature: LLM as the Interviewer (it asks the questions)
- Implementation Steps
- Speaker
- Setup complete-behavioral-junior+resume
- test_start_with_profile.py
- Setup long-job-description-frontend-junior
- Implementation Plan: T1 — Time-based interviews
- ErrorResponse
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- test_retry_budget.py
- Implementation Plan: Job URL (Slice 8b)
- Learn: time-based interviews (T1)
- Setup neither-devops-mid
- Setup notes-designer-mid
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- LLMError
- AgentAudio
- interviews_agent_main.py
- Learn: the interviewer agent that runs a saved interview (U8b2a)
- Learn: the fallback to the old voice flow (U8c3)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Learn: Knowledge-base RAG for the question writer (Slice 8a)
- Setup strong-backend-mid
- GoogleEmbedder
- ChatMessage
- Mic
- read_wav
- Interview Modes Roadmap (Cuewise)
- Implementation Plan: U8b1 — Live token route
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- Langfuse
- interviewer_v10.md
- interviewer_v9.md
- LLMRateLimitError
- Learn: Turn-taking and timing in a live voice interview (U8c1)
- test_get_interview.py
- tests/conftest.py
- U5n: notes per input case vs the notes-on baseline
- ._provider_call
- Learn: the live call screen (U8f)
- FeedbackGenerator
- bind_log_context
- U5d: topic order per input case vs U5n's shipped prompts
- interviews_constants.py
- test_create_admin.py
- Implementation Plan: Langfuse Tracing
- WriteText
- summarize
- uuid
- safe_fetch.py
- Feature: U8c1 — Turn-taking and timing
- Implementation Plan: UUID primary keys
- test_list_users.py
- LLMTimeoutError
- test_answer_interview.py
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- Implementation Plan: U4 Prompt Registry
- Slices in detail
- interviewer_v13_json.md
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- User
- test_log_context.py
- Implementation: U8b2b — Repeat, finish on feedback, measure
- _Live
- test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction
- test_agent_livekit.py
- CandidateProfile
- .chat
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- Any
- ._ordered
- Learn: The `app/ai/` package (AI code organised by capability)
- Learnings: U5n — Make the notes help
- _RoutedChatModel
- RateLimiter
- auth_header
- pause_for
- .insert_feedback
- llm_chat.py
- Transcriber
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Learn: Adding interview roles (designer, qa, devops)
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)
- Langfuse Prompt Migration
- Langfuse Prompt Migration
- livekit_protocol_room
- Feature: U3b1 Interview calls on LangChain
- fakes_chat.py
- profile_extract_v1.md
- Clock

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
- `6. Try it yourself` --references--> `EmbeddingSizeError`  [INFERRED]
  docs/features/u3b2-retrieval/learnings.md → app/ai/embeddings/embeddings_contract.py
- `Acceptance Criteria` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py
- `Functional` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py
- `Affected Files & Patterns` --references--> `build_embedder()`  [INFERRED]
  docs/features/ai-module-restructure/plan.md → app/ai/embeddings/embeddings_factory.py

## Import Cycles
- None detected.

## Communities (443 total, 67 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.07
Nodes (48): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, StreamOutcome, _gemini_stream(), Any, Stands in for the SDK's async client: `stream_generate_content` is awaited,… (+40 more)

### Community 1 - "LLMServerError"
Cohesion: 0.11
Nodes (51): anyio_lowlevel, LLMServerError, 5xx or a dropped connection: the provider's side failed., parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is…, Any (+43 more)

### Community 2 - "FakeEmbedder"
Cohesion: 0.10
Nodes (47): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, FakeEmbedder, Deterministic vectors (seeded by each text), or scripted ones per text so a…, ProviderChatModel, `route` is one provider, or a function from the call's system prompt to the…, AlignedEmbedder, notes_of() (+39 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.10
Nodes (65): analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http(), emit_start(), html_for() (+57 more)

### Community 4 - "test_ranking_verdict.py"
Cohesion: 0.08
Nodes (52): group_verdicts(), GroupVariety, _print_group_verdicts(), ranking_verdict(), RankingReport, A U5n sheet: the verdict and topic variety of each input case, from the run's…, Do the notes help? Shown only when the notes arm (C) was ranked first in…, A group's topic variety: per arm, the mean over its setups of the distinct… (+44 more)

### Community 5 - "errors.py"
Cohesion: 0.08
Nodes (48): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+40 more)

### Community 6 - "interviews_feedback_evals.py"
Cohesion: 0.07
Nodes (55): Who wrote the feedback text: the write call, or the code's template when that…, TextSource, Check, Band, _band_check(), check_feedback(), criterion_spread(), feedback_dataset_items() (+47 more)

### Community 7 - "interviews_job_url_service.py"
Cohesion: 0.08
Nodes (52): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, _decode(), Response (+44 more)

### Community 8 - "Tracer"
Cohesion: 0.07
Nodes (30): AbstractContextManager, The Langfuse SDK client, for tooling in `ai` that manages prompts (the sync…, Send what is still buffered, then stop the background exporter. Called once at…, Tracer, The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_that_never_reached_the_model_still_records_its_failure() (+22 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (49): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+41 more)

### Community 10 - "get_context_manager"
Cohesion: 0.06
Nodes (49): get_tracer(), Built once at startup (app lifespan); a disabled tracer when the lifespan…, get_answer_controller(), get_answer_service(), ChatModel, Depends, get_feedback_limiter(), get_feedback_service() (+41 more)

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
Nodes (107): final_line(), The console's last line: which Langfuse runs to open, or why nothing was…, Run `task` once per item as one Langfuse experiment run (a dataset run the UI…, InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, decide_run_scores(), The run-level numbers of a decide run, from the same summaries the console…, The run-level numbers of a write or stream run, from the summary the console… (+99 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.10
Nodes (42): Review, anyio_backend(), audio(), listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+34 more)

### Community 16 - "LiveAgentSettings"
Cohesion: 0.11
Nodes (33): FeedbackSettings, LiveAgentSettings, model_validator, Self, End-of-interview feedback: a score call, then a write call, under one budget…, The live interviewer agent (U8b2a). The owner wait is an estimate, not a…, Acceptance criteria trace, env() (+25 more)

### Community 17 - "LLMBadResponseError"
Cohesion: 0.12
Nodes (33): EmbeddingKind, EmbeddingSizeError, StrEnum, A vector of another length than configured. Vectors of different sizes can't be…, Response, LLMBadResponseError, A 200 whose body is unusable (not JSON, no choices, blank text). Not transient,…, langchain_core_embeddings (+25 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (42): FetchedPage, Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request (+34 more)

### Community 19 - "test_stream_turn.py"
Cohesion: 0.04
Nodes (105): Delta, PhaseChanged, NamedTuple, The next chunk of the question being written (shown as it arrives)., The question text streamed so far is taken back: that draft failed, another one…, Reset, Settled, What a streamed answer turn is doing, sent as `status` events so the candidate… (+97 more)

### Community 20 - "main.py"
Cohesion: 0.04
Nodes (88): AiSettings, GoogleSettings, LlmSettings, ProviderConfig, BaseModel, field_validator, model_validator, Self (+80 more)

### Community 26 - "PageParams"
Cohesion: 0.08
Nodes (33): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, UsersController (+25 more)

### Community 27 - "pytest"
Cohesion: 0.09
Nodes (24): 5. What can go wrong, fastapi_testclient, pytest, parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions(), in_temp_dir(), fixture (+16 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.13
Nodes (52): InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, 5. What can go wrong, happy(), interview(), post(), parametrize, POST and GET /api/v1/interviews/{id}/feedback: the end-to-end seam for the… (+44 more)

### Community 29 - "test_feedback_context.py"
Cohesion: 0.13
Nodes (31): Evidence, FeedbackThread, _has_markup(), _normalized(), NamedTuple, _question_score(), QuestionScore, Case and whitespace don't make a quote different; anything else (words,… (+23 more)

### Community 30 - "decode_token"
Cohesion: 0.14
Nodes (27): TokenExpiredError, TokenInvalidError, create_token(), decode_token(), Any, UUID, Implementation Steps, Testing Strategy (+19 more)

### Community 31 - "CaseResult"
Cohesion: 0.11
Nodes (37): _action_and_gap(), _add_usage(), _case_inputs(), CaseResult, dataset_items(), dataset_name(), EvalCase, experiment_scores_for() (+29 more)

### Community 32 - "test_profile_context.py"
Cohesion: 0.20
Nodes (23): estimate_tokens(), default_strategy(), everything(), fingerprint(), golden_inputs(), inputs(), manager_for(), max_profile() (+15 more)

### Community 33 - "interviews_feedback_service.py"
Cohesion: 0.11
Nodes (25): FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, CallUsage, log_feedback_summary(), One call's cost, summed over its attempts (what the feedback row stores)., How one generation ended (generated, insufficient, failed) and what it cost.…, _Claim (+17 more)

### Community 34 - "test_chat.py"
Cohesion: 0.08
Nodes (57): 5. What can go wrong, 5. What can go wrong, call(), chain(), anyio, BaseModel, parametrize, The provider chain (U3c step 1): `complete_chat`, `complete_structured` and… (+49 more)

### Community 35 - "Settings"
Cohesion: 0.03
Nodes (63): Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, SpeechSettings, SttSettings, TtsSettings, Every (path, variant) pair, variant None for a single route., App, database and auth settings. Every other group lives with its owner: the AI… (+55 more)

### Community 36 - "Completed Steps"
Cohesion: 0.08
Nodes (35): Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip, _eligible(), EligibleChunk, NamedTuple, Active chunks scoped to this role (or every role) and this level. Role and… (+27 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.05
Nodes (71): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, injection_ignored(), _injection_share(), _mention_share() (+63 more)

### Community 38 - "retrieval_run_scores"
Cohesion: 0.14
Nodes (26): distractor_outranks(), _print_retrieval_row(), One retrieval case's outcome: the ranking by meaning and its metrics, the…, The run's averages, as the console prints them: an errored case counts as a…, True when a distractor sits above the best expected note in the full ranking…, retrieval_run_scores(), RetrievalRow, run_one() (+18 more)

### Community 39 - "interviews_knowledge_utils.py"
Cohesion: 0.07
Nodes (58): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, cosine_similarity(), _hash(), _listed() (+50 more)

### Community 40 - "interviews/conftest.py"
Cohesion: 0.06
Nodes (52): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_agent_dispatcher(), get_room_token_issuer(), get_synthesizer(), get_transcriber(), Request, Request dependencies for the AI services every feature shares, built once at… (+44 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (16): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues (+8 more)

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
Cohesion: 0.04
Nodes (104): get_chat_model(), ChatModel, The provider chain, built once at startup (app lifespan). Tests override this…, complete_chat(), complete_structured(), Any, ChatModel, Runnable (+96 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.06
Nodes (42): Tests removed or moved in Step 10 (AC10), 12. Measure, tune, document, Baseline Failures, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues (+34 more)

### Community 48 - "test_speech_contracts.py"
Cohesion: 0.08
Nodes (24): BaseModel, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip., SynthesisResult, anyio_backend(), _aura(), _deepgram(), _no_wait() (+16 more)

### Community 49 - "4. How it works"
Cohesion: 0.11
Nodes (20): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+12 more)

### Community 50 - "Implementation Plan: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+4 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.15
Nodes (40): SummaryInputs, 5. What can go wrong, decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i. (+32 more)

### Community 52 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 53 - "test_profile_extract.py"
Cohesion: 0.12
Nodes (25): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, extract(), no_retry_waits(), fixture, parametrize, `extract_profile` on the LangChain layer: structured output inside the existing…, The slice of PromptStore extract_profile uses, answering as if Langfuse served… (+17 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.14
Nodes (37): 5. What can go wrong, Open Questions, fail(), error(), import_url(), _post(), long_posting(), page() (+29 more)

### Community 56 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.11
Nodes (17): _json(), Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional (+9 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.07
Nodes (58): Call, group_requests(), _int(), NamedTuple, The events of each request, oldest request first (the id is on every line of…, One `llm_call` line, with the size the context builder estimated for its input…, One HTTP request that touched an interview: the start, or one answer., Turn (+50 more)

### Community 58 - "Task"
Cohesion: 0.10
Nodes (27): Task, langchain_message(), BaseMessage, Our message as a LangChain message object (never a `("role", "text")` tuple:…, Inputs, manager(), NamedTuple, parametrize (+19 more)

### Community 59 - "test_rag_evals.py"
Cohesion: 0.06
Nodes (59): _non_negative_seconds(), _parser(), _positive(), ArgumentParser, build_sheet(), competencies_of(), filter_baseline(), ChatModel (+51 more)

### Community 60 - "test_live_turn_service.py"
Cohesion: 0.06
Nodes (71): anyio_to_thread, StrEnum, The live interviewer's rules, with no LiveKit in them (U8b2a): what to say on…, _State, TurnSource, Acknowledge, _after_save(), CallOpened (+63 more)

### Community 61 - "KnowledgeRepository"
Cohesion: 0.09
Nodes (27): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, KnowledgeRepository, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, _embed(), ingest_corpus(), IngestCounts (+19 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "tracing_tracer.py"
Cohesion: 0.05
Nodes (48): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD, placeholders(), PromptEntry, PromptRegistry, Every problem, each naming the version or route: files, hashes, variables,… (+40 more)

### Community 64 - "test_feedback_contract.py"
Cohesion: 0.16
Nodes (36): assess_evidence(), compute_overall(), parse_score_reply(), The pre-check, before any LLM call: enough main questions have a real answer to…, The score call's closed JSON, checked against the interview it scored. Raises…, The mean of every criterion score of every main question, rounded half up to…, 6. Try it yourself, parametrize (+28 more)

### Community 65 - "test_retrieval_service.py"
Cohesion: 0.12
Nodes (44): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, NamedTuple, competencies(), embedder_for(), RetrievalService.retrieve with the candidate profile's query (resume-aware-… (+36 more)

### Community 66 - "VoiceService"
Cohesion: 0.08
Nodes (28): attempt(), Response, UUID, The interview voice adapter, HTTP side: request -> VoiceService, domain result…, The clip with the media type the synthesizer reported, never a hardcoded one.…, VoiceController, get_speech_limiter(), get_voice_controller() (+20 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.09
Nodes (35): A Langfuse client stand-in for experiment runs: datasets, `run_experiment` and…, Synthetic résumé data and the scripted model shared by the profile tests (no…, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-… (+27 more)

### Community 68 - "JobRole"
Cohesion: 0.09
Nodes (77): JobRole, Level, _Interview, The interview as plain values, read before the claim's commit expires the…, case_set_problems(), ExtraSetup, ExtraSetupFields, Gap (+69 more)

### Community 69 - "test_live_summary.py"
Cohesion: 0.06
Nodes (68): _counts(), _left_out_reason(), lines_since(), LiveSummary, LiveUsage, main(), _models(), _ms() (+60 more)

### Community 70 - "Permission"
Cohesion: 0.07
Nodes (48): hash_password(), Permission, permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role, AuthController, Request -> service call, domain result -> response schema. (+40 more)

### Community 71 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (41): extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, How many different job-ad terms the text contains; repeats count once., At most `limit` characters, cut at the last whitespace so no word is split;… (+33 more)

### Community 72 - "main"
Cohesion: 0.19
Nodes (15): main(), Path, UUID, The rotated log first, so the lines stay in time order., read_log_lines(), add_session(), test_a_folder_gets_a_file_named_after_the_interview(), test_a_pooled_report_is_named_after_its_size_and_the_newest_interview() (+7 more)

### Community 73 - "FakeChatModel"
Cohesion: 0.13
Nodes (35): 5. What can go wrong, 6. Try it yourself, Tests Pending, _fake_stream(), anyio_backend(), _ClosingStreamClient, fixture, `stream_chat`, the async stream helper of the LangChain call layer (U3b1 step… (+27 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.08
Nodes (26): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+18 more)

### Community 75 - "test_speech.py"
Cohesion: 0.09
Nodes (22): answered(), assert_hidden(), code(), fixture, parametrize, GET /interviews/{id}/questions/{qid}/speech and /messages/{mid}/speech: the…, An owner with a started backend interview: (owner, session_id, first question)., The first question answered: (owner, session_id, q1, the reaction, q2). (+14 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "Implementation Steps"
Cohesion: 0.10
Nodes (20): _usage_details(), The job-description summary replaces the original on every later call, so it…, validate_summary(), Condense a long job description once, so later calls send less…, EmptyProfileError, Exception, No skills and no roles: not a résumé we can use (refused as unreadable, nothing…, Approaches Considered (+12 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.15
Nodes (19): _appears(), keep(), _normalized(), _phone_or_keep(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, The text with email addresses and phone numbers replaced by placeholders;…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, scrub_contacts() (+11 more)

### Community 79 - "require_permissions"
Cohesion: 0.05
Nodes (47): ForbiddenError, get_current_user(), Depends, Route guard: the caller's DB role must be one of `roles`. Use for coarse gates…, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), check(), require_roles() (+39 more)

### Community 80 - "LiveKitAgentDispatcher"
Cohesion: 0.16
Nodes (16): build_agent_dispatcher(), build_room_token_issuer(), Room tokens for live voice; None unless the LiveKit URL, key and secret are all…, Sends the interviewer agent into a room on every join; None unless the LiveKit…, LiveKitAgentDispatcher, LiveKitTokenIssuer, Asks LiveKit to send the named agent into a room (explicit dispatch). A token's…, Changes Made (+8 more)

### Community 81 - "test_profile_read_resume.py"
Cohesion: 0.09
Nodes (64): _content(), _escape(), _fill(), Image, make_docx(), make_pdf(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build… (+56 more)

### Community 82 - "FakeProvider"
Cohesion: 0.12
Nodes (42): FakeProvider, console_number(), long_case(), main(), noted(), parametrize, reply(), run_case() (+34 more)

### Community 83 - "failed"
Cohesion: 0.12
Nodes (21): check_decision(), check_reply(), check_streamed_reply(), Rule checks for one reply. Text checks look at the parsed question, or at the…, check_reply for interviewer_v5's streamed format: the CATEGORY line, then the…, The checks on what the candidate would read, whatever the reply format., The decide reply against the case's label; the injection check reads the raw…, summarize_decisions() (+13 more)

### Community 84 - "topic_order_verdicts"
Cohesion: 0.21
Nodes (16): U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), parametrize, ranked(), U5d: which input cases keep the topic-order prompt, from the blind ranking of…, group -> (setups O is first in, setups S is first in); returns (firsts, groups)., test_a_resume_case_that_is_behind_blocks_the_shared_prompt_even_if_the_pool_is_won(), test_a_tie_or_a_loss_keeps_the_shipped_prompt() (+8 more)

### Community 85 - "test_follow_ups.py"
Cohesion: 0.25
Nodes (17): answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries(), test_a_failed_follow_up_write_ends_the_turn_and_saves_nothing() (+9 more)

### Community 86 - "profile_dependencies.py"
Cohesion: 0.06
Nodes (41): get_db(), get_service(), build_live_turn_service(), open_unit(), ChatModel, LiveUnit, NamedTuple, What one call or turn works with, over one DB session; `close` ends that… (+33 more)

### Community 87 - "Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.11
Nodes (17): 2. What it is, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Learning Log (`learnings.md`), Overview, Project Rules Applied (+9 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.05
Nodes (87): 5. What can go wrong, 5. What can go wrong, 7. What surprised me, Let every ready task run (a few loop turns), so a test sees the effect of the…, settle(), parametrize, `InterviewCall`: the live agent's rules, with fake ports and a hand-advanced…, The candidate's text reaches the call `after` seconds after the last question… (+79 more)

### Community 89 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+6 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.11
Nodes (35): 5. What can go wrong, BlockingClient, client(), LangfusePrompt, fixture, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version. (+27 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 93 - "test_settings_base.py"
Cohesion: 0.05
Nodes (74): LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., check_env_file(), env_names(), load_subgroups(), Any (+66 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "Implementation: U8c3 — Fallback to the old voice flow"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8c3 — Fallback to the old voice flow, Known Issues, Links (+7 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.21
Nodes (23): IngestError, Exception, Ingestion stopped; the message names the chunk (or the setting) and the reason,…, active(), chunks(), corpus(), FailingOn, interview() (+15 more)

### Community 98 - "prompts_registry.py"
Cohesion: 0.06
Nodes (65): load_registry(), Path, StrEnum, The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, _read(), Status, text_sha256() (+57 more)

### Community 99 - "InterviewCall"
Cohesion: 0.06
Nodes (48): InterviewCall, _ms(), VoiceEvent, The opening line, then the question as saved. Both can be spoken over; only…, A final transcript of the candidate's speech (`speech_ended_at`: when it ended,…, While the candidate is speaking the timer waits, so a long answer is never cut…, The candidate left: gathered speech is dropped; a turn already submitted is…, A turn already submitted is given `turn_drain_seconds` to finish saving before… (+40 more)

### Community 100 - "Web"
Cohesion: 0.20
Nodes (5): fixture, Request, Response, The outside world of a test: which names resolve where, what each host serves,…, Web

### Community 101 - "get_clock"
Cohesion: 0.08
Nodes (23): get_clock(), Monotonic clock for the per-turn LLM time budget; tests swap in a fake one., Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied (+15 more)

### Community 102 - "Learn: LangChain as the call layer, one task at a time (U3a)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Decision: who owns retries (spec FR3) (+2 more)

### Community 103 - "LLMResult"
Cohesion: 0.05
Nodes (100): anyio, The embedding contract features code against, separate from the chat model. An…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, LLMResult, The LLM contract every feature codes against: message/result types and typed…, BuiltContext, ContextManager, ContextReport (+92 more)

### Community 104 - "test_evals.py"
Cohesion: 0.12
Nodes (45): load_cases(), Path, 5. What can go wrong, Deviations from Plan, decision(), hints_of(), labelled_cases(), last_line() (+37 more)

### Community 105 - "test_create_interview.py"
Cohesion: 0.11
Nodes (28): question_count_for_minutes(), Main questions that fit `minutes` at `rate` minutes each (a main question and…, 5. What can go wrong, Deviations from Plan, parametrize, _question_count(), _questions(), _sessions() (+20 more)

### Community 106 - "Feature: Langfuse Tracing"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Langfuse Tracing, Functional, Goal, Non-Functional (+6 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.08
Nodes (33): _json_event(), LogEvent, parse_log(), Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).…, The requests that logged this session, oldest first: the start, then one…, Reads both log formats, so a log that rotated mid-change (`app.log.1` text,…, _split_fields() (+25 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "test_tracing.py"
Cohesion: 0.05
Nodes (20): client(), experiment(), propagated(), fixture, parametrize, quiet(), Langfuse tracing: the Tracer (on/off, fail-open: traces, steps, scores,…, Runs `tracer.run_experiment` with a task that echoes the item id, and records… (+12 more)

### Community 111 - "test_answer_stream.py"
Cohesion: 0.04
Nodes (56): Protocol, Strategy, Save one whole turn in one commit: advance the session, the answer, the…, Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Follow-up Questions (decide / write split), Overview, Project Rules Applied (+48 more)

### Community 112 - "profile_reply.py"
Cohesion: 0.07
Nodes (44): InvalidReplyError, load_object(), Exception, The reply as a JSON object: one optional fence around it, nothing else before…, fit(), ModelProject, ModelRole, parse_profile_reply() (+36 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.10
Nodes (19): Each active note's roles and levels, by note key: who can be given it (the eval…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding (+11 more)

### Community 115 - "ReferenceNote"
Cohesion: 0.27
Nodes (16): merge_note_rankings(), A note an interview was given: what the question writer sees (competency and…, The quota merge: job-description notes first, then at most `profile_slots`…, ReferenceNote, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores. (+8 more)

### Community 116 - "Implementation: U5d — Focus the questions"
Cohesion: 0.10
Nodes (19): 4 (done) → waiting for the maintainer, Baseline Failures, Check results, Current Step, Debug Log, Implementation: U5d — Focus the questions, Known Issues, Links (+11 more)

### Community 117 - "The fundamentals"
Cohesion: 0.13
Nodes (15): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+7 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "Implementation: U5n — Make the notes help"
Cohesion: 0.12
Nodes (16): What a ranker judges the questions against: the interview's setup, the full job…, sheet_context(), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan (+8 more)

### Community 120 - "test_eval_runs.py"
Cohesion: 0.05
Nodes (56): _evaluation(), git_commit(), notes_fingerprint(), Any, CompletedProcess, Score, What every eval task moved onto Langfuse experiments shares (langfuse-…, Run every case once, in order, as one Langfuse experiment run; whatever the run… (+48 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.13
Nodes (29): corpus(), embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small… (+21 more)

### Community 124 - "total"
Cohesion: 0.15
Nodes (16): total(), Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal (+8 more)

### Community 125 - "summarize_job_description"
Cohesion: 0.21
Nodes (16): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), llm_lines(), no_retry_waits(), fixture, parametrize, The job-description summary on the LangChain layer… (+8 more)

### Community 126 - "interviews_report_render.py"
Cohesion: 0.15
Nodes (29): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+21 more)

### Community 127 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "split_wait_phrase"
Cohesion: 0.07
Nodes (40): Numbers for the call's usage line, never what was said: wait phrases heard,…, Stop the line playing now and any queued behind it. True when a line was…, Interrupt what is playing now and anything queued behind it (LiveKit's…, is_repeat_request(), _plain_words(), Lowercase, punctuation (apostrophes too) removed, single spaces: "Didn’t catch…, A short text holding a listed repeat phrase as whole words asks to hear the…, A transcript that ends with a wait phrase ("let me think") gives the words… (+32 more)

### Community 131 - "build_context_manager"
Cohesion: 0.03
Nodes (105): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, PromptStore, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built…, The route's last good Langfuse text, else its routed repo version. Never does… (+97 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.12
Nodes (30): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship(), _hex_lightness() (+22 more)

### Community 134 - "test_feedback_turn.py"
Cohesion: 0.16
Nodes (22): Clock, generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, score(), score_inputs(), score_json(), SlowFirstCall (+14 more)

### Community 135 - "Blind ranking"
Cohesion: 0.06
Nodes (33): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid, Setup notes-qa-junior (+25 more)

### Community 136 - "get_logger"
Cohesion: 0.07
Nodes (32): get_logger(), Logger, AsyncBaseTransport, 5. What can go wrong, fastapi_responses, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on…, test_a_key_that_only_contains_a_sensitive_word_is_kept() (+24 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "test_live_caller.py"
Cohesion: 0.14
Nodes (14): struct, nearest_rank(), Result, anyio_backend(), fixture, The parts of the scripted caller (live_caller.py) that need no room: the WAV…, Every reading is later than the one before, so "before" and "after" never tie., test_every_pause_is_in_range_and_a_pause_answer_has_no_wait_phrase() (+6 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "QuestionTurn"
Cohesion: 0.09
Nodes (39): interviewer_history(), interviewer_input_messages(), job_description_block(), NamedTuple, QuestionTurn, One answered question as the interviewer LLM sees it (reactions are app copy,…, Index of the main question whose thread holds turn `index` (default: the latest…, Untrusted text, fenced as data. Tags inside it are neutralised so it can't… (+31 more)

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

### Community 147 - "Feature: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.10
Nodes (18): Scheme, credentials, port and every resolved address. Returns the address to…, One hop: a page, or the redirect's Location to check next., Client, Slice 4: SSE streaming, 9. Go deeper / Still open, Acceptance Criteria, Blockers, Constraints (+10 more)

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

### Community 156 - "test_feedback_evals.py"
Cohesion: 0.10
Nodes (43): case(), Grader, lf(), main(), fixture, parametrize, Step 8 of the feedback plan: the feedback eval task (`--task feedback`). The…, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse… (+35 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.13
Nodes (14): 9. Review gate (user), Baseline Failures, Changes Made, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links, Open Questions (+6 more)

### Community 159 - "check_sdks"
Cohesion: 0.15
Nodes (15): Layer test and the note parser (step 7), Review, check_sdks(), _is_agent_folder(), _is_allowed_in_agent(), _is_llm_library(), parametrize, Every import of LangChain or a vendor SDK in an `app/` file outside `app/ai/`… (+7 more)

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
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c3 — Fallback to the old voice flow, Functional, Goal, Non-Functional (+6 more)

### Community 164 - "Implementation Plan: U8f — Live call screen"
Cohesion: 0.13
Nodes (14): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8f — Live call screen, Implementation Steps, Overview, Plan Review (+6 more)

### Community 165 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "exception_handlers.py"
Cohesion: 0.18
Nodes (23): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+15 more)

### Community 169 - "Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.14
Nodes (12): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+4 more)

### Community 170 - "Learnings: U5d — Focus the questions"
Cohesion: 0.17
Nodes (12): 6. Try it yourself, Edge Cases, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding (+4 more)

### Community 171 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 172 - "test_reply_contract.py"
Cohesion: 0.08
Nodes (42): Slice 3: Structured follow-up decisions, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split) (+34 more)

### Community 173 - "Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?), Overview, Project Rules Applied, Ready to Implement (+4 more)

### Community 174 - "TurnTakingCounts"
Cohesion: 0.06
Nodes (40): Played, NamedTuple, How a spoken line went, as far as LiveKit reported it: when its first audio…, call_usage_log_fields(), Any, The fields of the call's one `live_call_usage` line: numbers and model names…, log_usage(), Summed over the calls that logged `live_call_usage` (U8c1): wait phrases heard,… (+32 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "_one"
Cohesion: 0.21
Nodes (12): 5. What can go wrong, _one(), test_a_feature_importing_another_features_repository_is_reported(), test_a_layer_file_left_at_a_module_root_is_reported(), test_a_service_may_use_the_core_chat_model_alias(), test_an_agent_file_importing_a_repository_is_reported(), test_an_agent_file_importing_a_service_the_livekit_framework_or_core_is_clean(), test_controller_importing_a_repository_the_llm_or_the_db_session_is_reported() (+4 more)

### Community 177 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 178 - "live_caller.py"
Cohesion: 0.38
Nodes (11): build_clips(), clock(), main(), part_a(), part_b(), part_c(), _pause(), _phrase() (+3 more)

### Community 179 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 180 - "Implementation Plan: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.04
Nodes (49): One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,…, Run an SDK call; on any failure log what failed (not why: the message could…, _safe(), decorate(), Affected Files & Patterns (+41 more)

### Community 181 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+6 more)

### Community 182 - "Implementation: Langfuse Tracing"
Cohesion: 0.15
Nodes (12): Baseline Failures, Commit message suggestion, Completed Steps, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+4 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "Implementation: U8c1 — Turn-taking and timing"
Cohesion: 0.07
Nodes (22): on_user_state(), JobContext, Counts LiveKit's end-of-turn model failures for one call. LiveKit exposes them…, TurnDetectorFailures, 7. Live run (maintainer), Baseline Failures, Changes Made, Completed Steps (+14 more)

### Community 185 - "test_prompt_sync.py"
Cohesion: 0.17
Nodes (18): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing() (+10 more)

### Community 186 - "test_guards.py"
Cohesion: 0.18
Nodes (15): _assert_401(), parametrize, test_bad_tokens_are_token_invalid(), test_expired_token_is_token_expired(), test_forged_admin_claim_does_not_grant_access(), test_guards_allow_or_forbid_by_db_role(), test_missing_header_is_token_missing(), test_non_bearer_or_empty_token_is_token_missing() (+7 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.29
Nodes (10): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds(), test_a_write_retry_is_skipped_below_the_retry_minimum() (+2 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "profile_evals.py"
Cohesion: 0.09
Nodes (32): ProfileScore, NamedTuple, build_file(), case_scores(), CaseResult, EvalCase, load_cases(), main() (+24 more)

### Community 190 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 191 - "profile_service.py"
Cohesion: 0.05
Nodes (47): The interview's reference notes, fenced as data like the job description, most…, reference_notes_block(), extract_profile(), Extraction, ExtractionFailedError, ChatModel, Exception, NamedTuple (+39 more)

### Community 193 - "experiments"
Cohesion: 0.50
Nodes (4): case(), experiments(), fixture, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…

### Community 203 - "Feature: U8c2 — Barge-in"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c2 — Barge-in, Functional, Goal, Non-Functional (+5 more)

### Community 207 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 210 - "Implementation: U8b2a — The agent runs a saved interview"
Cohesion: 0.13
Nodes (14): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U8b2a — The agent runs a saved interview, Known Issues, Links, Open Questions (+6 more)

### Community 212 - "Implementation: U8b1 — Live token route"
Cohesion: 0.11
Nodes (16): Response, UUID, `private, no-store`: the body is a credential, so no cache may keep it., Baseline Failures, Commit message suggestion, Deviations from Plan, Implementation: U8b1 — Live token route, Links (+8 more)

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
Cohesion: 0.07
Nodes (28): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+20 more)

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

### Community 246 - "Implementation Plan: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.12
Nodes (14): JobRoom, `Room` over the job: leaving ends the job, which closes the session and runs…, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8b2b — Repeat, finish on feedback, measure, Overview (+6 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Call"
Cohesion: 0.22
Nodes (6): RemoteParticipant, Call, listen(), Self, One interview: started through the API, joined as its owner, with a microphone…, Track

### Community 249 - "Implementation Plan: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.07
Nodes (27): 2. Open work on 8a (yours, in this order), 9. Go deeper / Still open, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Goals and edge cases (stand-in for the spec), Implementation Plan: Three New Interview Roles (designer, qa, devops), Implementation Steps (+19 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "prompt_template"
Cohesion: 0.06
Nodes (38): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me (+30 more)

### Community 252 - "test_note_rubric_warnings.py"
Cohesion: 0.25
Nodes (13): header(), parametrize, Rubric checks at ingest (U5d step 1; AC1, EC1-EC3): a section judges an answer…, test_a_section_with_one_strong_and_one_weak_answer_has_no_warning(), test_each_problem_is_its_own_warning_and_the_section_is_still_ingested(), test_lowercase_words_in_a_sentence_are_not_answers(), test_neither_strong_nor_weak_is_one_warning_naming_both(), test_no_strong_answer_is_one_warning() (+5 more)

### Community 253 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 255 - "test_layers.py"
Cohesion: 0.16
Nodes (18): ast, Skills Consulted During Implementation, check_ai(), check_core(), _imports(), _imports_of(), The layer rules of app/modules (CLAUDE.md, "Architecture"): route -> controller…, <path>: <label> imports <module>" for each import under `package` of a module… (+10 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "Feature: U8b2a — The agent runs a saved interview"
Cohesion: 0.18
Nodes (10): Blockers, Defaults chosen without asking (overrule at review), Feature: U8b2a — The agent runs a saved interview, Goal, Non-Functional, Out of Scope, Problem, Requirements (+2 more)

### Community 258 - "interviews_schema.py"
Cohesion: 0.05
Nodes (91): alias, current_request_id(), HistorySortColumn, The SSE event names of a streamed turn: the contract with the client. `done`…, The history columns GET /interviews sorts by; the values are the response's…, SessionStatus, SortDirection, StreamEvent (+83 more)

### Community 259 - "prompt_registry"
Cohesion: 0.06
Nodes (60): prompt_registry(), The app's registry, loaded once per process., Any, What the template sends for `values`, in our message shape: the system text,…, render_messages(), decision_values(), interviewer_v2_values(), Per-interview constants only, so the text is identical on every call of an… (+52 more)

### Community 260 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 261 - "test_realtime_livekit.py"
Cohesion: 0.10
Nodes (23): AgentDispatchError, Exception, The vendor failed to send the agent into a room. The message is generic: the…, LiveKit room tokens, signed locally (no network call). The grant is the least a…, Constraints, livekit_api, livekit_protocol_agent_dispatch, decode() (+15 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "test_keyterms.py"
Cohesion: 0.47
Nodes (5): parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text()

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

### Community 269 - "test_reference_note_context.py"
Cohesion: 0.19
Nodes (19): first_user(), inputs(), _max_note(), anyio, parametrize, Reference notes in the question writer's input (knowledge-base-rag Step 9;…, test_a_follow_up_write_gets_no_notes_and_the_plain_prompt(), test_a_main_question_write_gets_the_notes_after_the_job_description_in_rank_order() (+11 more)

### Community 270 - "Feature: T1 — Time-based interviews"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: T1 — Time-based interviews, Goal, Non-Functional, Out of Scope (+4 more)

### Community 271 - "test_decide.py"
Cohesion: 0.27
Nodes (18): call_lines(), decision(), inputs(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call() (+10 more)

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions (+6 more)

### Community 273 - "test_ai_config.py"
Cohesion: 0.12
Nodes (51): EmbeddingsSettings, Path, Build every group from the environment and `env_file` (`None`: the environment…, Reference-note retrieval, through Gemini's native endpoint. The key is…, _settings(), env(), _google(), _import_ai_config() (+43 more)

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
Cohesion: 0.14
Nodes (4): fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, traces()

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "InterviewsRepository"
Cohesion: 0.03
Nodes (87): InterviewMessage, InterviewQuestion, InterviewSession, A candidate answer or the interviewer's reaction to one question. The questions…, A question as it was shown: written by the LLM, or (older sessions) stored up…, _history_filter(), _history_order(), InterviewsRepository (+79 more)

### Community 296 - "profile_route.py"
Cohesion: 0.15
Nodes (15): Limits, thresholds and messages of the résumé upload (resume-upload spec)., delete_profile(), get_profile(), post, ProfileUser, A PDF or Word résumé (multipart part `file`, up to 2 MB and 5 pages) becomes…, The signed-in user's profile; 404 `PROFILE_NOT_FOUND` before the first upload., Remove the signed-in user's profile for good; 204 also when there was none. (+7 more)

### Community 297 - "FakeSdk"
Cohesion: 0.19
Nodes (6): Skills Consulted, Testing Strategy, Constraints, FakeSdk, The slice of the Langfuse SDK the sync uses. A label lives on one version of a…, The registry version that carries `label` on this prompt.

### Community 298 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 299 - "get_now"
Cohesion: 0.11
Nodes (14): get_now(), datetime, Wall-clock time for stored timestamps (the feedback claim and its stale…, _utc_now(), stream(), submit_the_same_answer_elsewhere(), fresh_limiter(), owner() (+6 more)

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

### Community 304 - "RequestContextMiddleware"
Cohesion: 0.20
Nodes (7): Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, Architecture & Design, Receive, Scope, Send

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.09
Nodes (39): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, TranscriptionResult, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself (+31 more)

### Community 309 - "ReplyAttempts"
Cohesion: 0.14
Nodes (17): Iterate to get `(attempt, seconds_left)` for each reply attempt that may start.…, ReplyAttempts, An extra set of runs (not used for the verdict), Failures, Scores, Still to do, U2 (tenacity) vs. the U0 baseline, clock_of() (+9 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "test_write.py"
Cohesion: 0.29
Nodes (17): call_lines(), inputs(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category() (+9 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "speak_reaction"
Cohesion: 0.27
Nodes (10): issue_live_token(), Response, A short-lived LiveKit token for the live voice call of an interview in…, A question or follow-up the candidate has already been shown, spoken. Works on…, An interviewer reaction, spoken. A candidate answer is never spoken (404)., speak_question(), speak_reaction(), interviews_answer (+2 more)

### Community 316 - "Feature: U5d — Focus the questions"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions, Functional, Goal, Non-Functional (+6 more)

### Community 317 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+1 more)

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
Cohesion: 0.14
Nodes (31): Read your filled-in sheet, print how often each arm ranked first, then post…, run_ranking(), arm_of(), fill(), generated(), posted(), parametrize, `run_generation` as Langfuse experiment runs (langfuse-experiments Step 11;… (+23 more)

### Community 322 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): Assumptions to verify (external system behaviour), Blockers, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "Implementation Steps"
Cohesion: 0.18
Nodes (18): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, attempt() (+10 more)

### Community 325 - "Speaker"
Cohesion: 0.25
Nodes (6): Clock, Protocol, Done when the line has been played or interrupted. Raises when speech is not…, Room, Speaker, Sleep

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "test_start_with_profile.py"
Cohesion: 0.13
Nodes (24): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+16 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "Implementation Plan: T1 — Time-based interviews"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: T1 — Time-based interviews, Overview, Plan Review, Project Rules Applied, Ready to Implement (+4 more)

### Community 330 - "ErrorResponse"
Cohesion: 0.03
Nodes (71): ErrorResponse, BaseModel, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied (+63 more)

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
Cohesion: 0.18
Nodes (12): anyio_backend(), Clock, counting(), fixture, The worst-case number of HTTP calls one logical call can make, across both…, Fake time: only the retry waits move it, so the HTTP calls themselves are…, A transport handler that answers from `responses` in turn and counts the…, run_decide() (+4 more)

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - "Learn: time-based interviews (T1)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: time-based interviews (T1)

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
Cohesion: 0.02
Nodes (110): wait(), LLMError, Exception, Base for every provider failure. `retryable` marks faults that may pass on…, Attempted, _Call, _OutOfTime, BaseException (+102 more)

### Community 344 - "AgentAudio"
Cohesion: 0.22
Nodes (3): AgentAudio, What the agent's audio track did: when it was loud and for how long. Pure, so…, test_agent_audio_counts_only_loud_frames()

### Community 347 - "interviews_agent_main.py"
Cohesion: 0.08
Nodes (31): AgentServer, build_prompt_store(), build_live_stt(), build_live_tts(), The Deepgram plugins the live agent worker plugs into its LiveKit session:…, Streaming transcription for the call; None without a Deepgram key., The interviewer's voice for the call; None without a Deepgram key., _formatter() (+23 more)

### Community 348 - "Learn: the interviewer agent that runs a saved interview (U8b2a)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: the interviewer agent that runs a saved interview (U8b2a), Start the worker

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
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, Learn: Knowledge-base RAG for the question writer (Slice 8a)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "GoogleEmbedder"
Cohesion: 0.03
Nodes (77): Embedder, EmbeddingResult, BaseModel, Protocol, GoogleEmbedder, Any, BaseTransport, invoke() (+69 more)

### Community 368 - "ChatMessage"
Cohesion: 0.12
Nodes (18): ChatMessage, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, build_messages(), The user message (the system prompt is a template), the fenced text, and…, ReasoningEffort, Reply, test_a_second_task_with_its_own_strategy_leaves_the_first_alone() (+10 more)

### Community 369 - "Mic"
Cohesion: 0.38
Nodes (3): Mic, A microphone that never goes silent on the wire: waiting is done by feeding…, Feed silence until `done()` or `timeout` seconds; True when `done()` came first.

### Community 370 - "read_wav"
Cohesion: 0.29
Nodes (7): The PCM of an Aura `linear16` WAV. Parsed by hand: a streamed WAV may carry a…, read_wav(), parametrize, A WAV header the way a streamed response writes it (an unknown data length)…, test_read_wav_refuses_what_it_cannot_play(), test_read_wav_takes_the_audio_even_when_the_declared_length_is_wrong(), wav()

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

### Community 376 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "LLMRateLimitError"
Cohesion: 0.07
Nodes (47): LLMRateLimitError, LLMRequestError, Other 4xx (bad key, bad request): retrying sends the same broken request again., _from_status(), _google_error(), _mapped(), BaseException, Map what the LangChain/Gemini call layer raises to our LLMError types (spec… (+39 more)

### Community 380 - "Learn: Turn-taking and timing in a live voice interview (U8c1)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Turn-taking and timing in a live voice interview (U8c1)

### Community 381 - "test_get_interview.py"
Cohesion: 0.15
Nodes (6): fixture, parametrize, An owner with one started 3-question interview; returns (owner, POST response…, started(), test_detail_returns_the_minutes_or_null(), test_interview_routes_document_error_responses()

### Community 382 - "tests/conftest.py"
Cohesion: 0.06
Nodes (31): health_check(), CurrentUserDep, sqlalchemy_pool, StringIO, structlog, tempfile, AppLogs, capture_logs() (+23 more)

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
Cohesion: 0.07
Nodes (28): A named step inside the current trace (a Langfuse `chain`): the generations and…, The code's verdict on one reply, as a Langfuse `guardrail` right after the…, FeedbackGenerator, hint_for(), BaseModel, ChatModel, T, UUID (+20 more)

### Community 387 - "bind_log_context"
Cohesion: 0.06
Nodes (47): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, log_retrieval(), log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, Which reference notes an interview got at start: mode, count, scores, how many…, render_text(), Affected Files & Patterns (+39 more)

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "interviews_constants.py"
Cohesion: 0.03
Nodes (156): anyio_from_thread, Reading a model's JSON reply: one optional ```json fence around one JSON…, build_threads(), BaseModel, End-of-interview feedback: what the score and write calls must return, and the…, The scores and evidence from the score call, then the text. Read back through…, The validated scores with their questions' text and category, ready to store…, Stored rows as plain values, one thread per main question in interview order (a… (+148 more)

### Community 390 - "test_create_admin.py"
Cohesion: 0.12
Nodes (21): verify_password(), main(), Baseline Failures, Changes Made, Deviations from Plan, Implementation: Layered Modules (route -> controller -> service -> repository), Known Issues, Links (+13 more)

### Community 391 - "Implementation Plan: Langfuse Tracing"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 392 - "WriteText"
Cohesion: 0.33
Nodes (4): _check_lengths(), The labelled text the write call is asked for (the parser reads it back…, _slots(), WriteText

### Community 393 - "summarize"
Cohesion: 0.33
Nodes (6): The same one-off condensation the app makes at interview start…, summarize(), Testing Strategy, test_finish_length_is_recorded_and_counted(), test_repeats_aggregate_the_pass_rate(), test_summary_averages_the_first_token_over_the_cases_that_had_one()

### Community 394 - "uuid"
Cohesion: 0.03
Nodes (77): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so… (+69 more)

### Community 395 - "safe_fetch.py"
Cohesion: 0.09
Nodes (17): FetchError, is_public_address(), BaseTransport, Exception, Fetch a web page whose address a user chose, without letting that user reach…, True only for a globally routable unicast address., codecs, 1. Why it exists (+9 more)

### Community 396 - "Feature: U8c1 — Turn-taking and timing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c1 — Turn-taking and timing, Functional, Goal, Non-Functional (+5 more)

### Community 397 - "Implementation Plan: UUID primary keys"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: UUID primary keys, Overview, Project Rules Applied, Ready to Implement, Requirements (no spec; derived) -> Implementation (+2 more)

### Community 398 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

### Community 399 - "LLMTimeoutError"
Cohesion: 0.07
Nodes (34): LLMTimeoutError, open_stream(), Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps) (+26 more)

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
Cohesion: 0.10
Nodes (19): AI Engineering Learning Path (Cuewise), Build order: "Chat with the interviewer", Build order: scoring, retrieval and tools, How to make it stick, Later stages (after the core is solid), `learnings.md` template (tutorial style), Progress, Slice 10: Provider fallback chain (+11 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 410 - "User"
Cohesion: 0.04
Nodes (95): AnswerControllerDep, ProfileRequiredError, QuestionNotCurrentError, An interview asked to use the candidate's profile, and there is none to use…, User, InterviewerInputs, Plain values for one interviewer or decide call., How many notes and whether the profile went into this write (numbers only, for… (+87 more)

### Community 411 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 412 - "Implementation: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.06
Nodes (29): Run each sample-rate conversion a call uses once, before any call starts. On…, warm_up_resamplers(), 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+21 more)

### Community 413 - "_Live"
Cohesion: 0.14
Nodes (8): FakeAgentDispatcher, An agent dispatcher that calls no vendor: records each room, or raises…, _Live, The live-voice seam of a test: a fake room token issuer, a fake agent…, The vendor library fails to build the token., LiveKit refuses to send the agent., No LiveKit configured for dispatching., No LiveKit configured.

### Community 414 - "test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction"
Cohesion: 0.15
Nodes (11): FakeChatReply, FakeStreamReply, handler(), anyio, parametrize, test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction(), AIMessage, Any (+3 more)

### Community 415 - "test_agent_livekit.py"
Cohesion: 0.04
Nodes (79): AgentSession, AgentSessionUsage, UUID, A user by id, for callers that already hold a verified id (the live agent: the…, attach_events(), on_close(), on_error(), on_participant_left() (+71 more)

### Community 416 - "CandidateProfile"
Cohesion: 0.09
Nodes (53): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., CandidateProfile, Project, BaseModel (+45 more)

### Community 417 - ".chat"
Cohesion: 0.40
Nodes (4): 1. Inventory every prompt (before writing any code), 1. Inventory every prompt (before writing any code), Constraints, LLMStream

### Community 418 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.18
Nodes (15): Baseline Failures, Baseline Failures, Baseline Failures, Baseline Failures, Testing Strategy, Baseline Failures, Testing Strategy, Baseline Failures (+7 more)

### Community 421 - "Learn: The `app/ai/` package (AI code organised by capability)"
Cohesion: 0.15
Nodes (13): 1. Why it exists, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: The `app/ai/` package (AI code organised by capability) (+5 more)

### Community 422 - "Learnings: U5n — Make the notes help"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04) (+5 more)

### Community 423 - "_RoutedChatModel"
Cohesion: 0.20
Nodes (9): Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat(), run_stream_case(), test_a_streamed_provider_error_fails_the_case_without_crashing() (+1 more)

### Community 424 - "RateLimiter"
Cohesion: 0.07
Nodes (32): RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., RateLimiter, Count one request for `key`: None when allowed, else whole seconds until its…, per_user_limit(), dependency(), A route dependency that charges the signed-in user one hit on `get_limiter()`'s…, get_transcription_limiter() (+24 more)

### Community 425 - "auth_header"
Cohesion: 0.06
Nodes (29): auth_header(), _header(), Bearer header for a user; pass role to mint a token whose role claim differs…, answer(), _answer(), live_token(), _live_token(), parse_sse() (+21 more)

### Community 426 - "pause_for"
Cohesion: 0.67
Nodes (3): pause_for(), Seconds to wait between cases: what `--pause-seconds` asked for, else the…, test_the_pause_defaults_to_the_rag_pause_for_rag_tasks_and_none_for_the_rest()

### Community 429 - "llm_chat.py"
Cohesion: 0.04
Nodes (54): as_chain(), ChatChain, log_switch(), BaseChatModel, Logger, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, Ordered `(provider name, chat model)` pairs; the first is the primary., A bare chat model (tests, a single provider) is a chain of one. (+46 more)

### Community 433 - "Transcriber"
Cohesion: 0.07
Nodes (25): Protocol, `audio` is a whole recording in a container the vendor detects itself (WebM,…, Transcriber, Protocol, SpeechSynthesizer, After the MVP, AI Engineering Upgrade Path (Cuewise), Build order (+17 more)

### Community 434 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 435 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 438 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.22
Nodes (8): Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy, Trade-offs & Rationale

### Community 439 - "Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 8. Check your understanding, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)

### Community 441 - "Langfuse Prompt Migration"
Cohesion: 0.33
Nodes (5): 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites

### Community 443 - "Langfuse Prompt Migration"
Cohesion: 0.33
Nodes (5): 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites

### Community 447 - "Feature: U3b1 Interview calls on LangChain"
Cohesion: 0.20
Nodes (9): Blockers, Constraints, Edge Cases, Feature: U3b1 Interview calls on LangChain, Goal, Non-Functional, Out of Scope, Requirements (+1 more)

### Community 448 - "fakes_chat.py"
Cohesion: 0.11
Nodes (24): fill_summaries(), main(), ChatModel, Path, The postings with a summary added where there was none, and one message per…, save_postings(), google_api_core, langchain_core_output_parsers (+16 more)

### Community 453 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

## Knowledge Gaps
- **1879 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1874 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3983 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **67 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `FeedbackGenerator`, `FakeEmbedder`, `errors.py`, `interviews_constants.py`, `Implementation Plan: Langfuse Tracing`, `interviews_rag_evals.py`, `LLMTimeoutError`, `test_deepgram.py`, `LLMBadResponseError`, `test_stream_turn.py`, `main.py`, `User`, `CaseResult`, `interviews_feedback_service.py`, `test_chat.py`, `Completed Steps`, `RateLimiter`, `Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)`, `Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `interviews/conftest.py`, `llm`, `llm_chat.py`, `test_speech_contracts.py`, `Transcriber`, `test_gateway.py`, `Implementation: U3b1 Interview calls on LangChain`, `test_rag_evals.py`, `KnowledgeRepository`, `profile_service.py`, `tracing_tracer.py`, `Feature: U3b1 Interview calls on LangChain`, `VoiceService`, `Implementation Steps`, `FakeChatModel`, `Implementation Steps`, `FakeProvider`, `Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)`, `Cuewise BE — Project Instructions`, `LLMResult`, `Feature: Langfuse Tracing`, `GoogleEmbedder`, `LLMRateLimitError`, `summarize_job_description`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Why does `Tracer` connect `Tracer` to `FeedbackGenerator`, `build_context_manager`, `FakeEmbedder`, `interviews_constants.py`, `interviews_feedback_evals.py`, `test_feedback_turn.py`, `test_ranking_verdict.py`, `test_summary_evals.py`, `get_context_manager`, `uuid`, `QuestionTurn`, `interviews_rag_evals.py`, `test_decide.py`, `main.py`, `User`, `pytest`, `test_feedback_endpoint.py`, `test_feedback_evals.py`, `CaseResult`, `interviews_feedback_service.py`, `test_chat.py`, `Completed Steps`, `test_tracing_routes.py`, `interviews/conftest.py`, `get_now`, `llm_chat.py`, `llm`, `Implementation Plan: Eval runs in Langfuse (scores + datasets)`, `test_profile_extract.py`, `Implementation: Langfuse Tracing`, `test_write.py`, `test_prompt_sync.py`, `test_live_turn_service.py`, `KnowledgeRepository`, `profile_evals.py`, `tracing_tracer.py`, `test_generation_eval.py`, `Feature: Langfuse experiments for the interviews evals`, `experiments`, `JobRole`, `test_profile_routes.py`, `FakeChatModel`, `Implementation Steps`, `FakeProvider`, `profile_dependencies.py`, `test_prompt_store.py`, `interviews_agent_main.py`, `prompts_registry.py`, `Learn: LangChain as the call layer, one task at a time (U3a)`, `LLMResult`, `test_evals.py`, `test_retrieval_eval.py`, `test_tracing.py`, `ChatMessage`, `test_eval_runs.py`, `prompt_template`, `summarize_job_description`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Why does `JobRole` connect `JobRole` to `FeedbackGenerator`, `interviews_schema.py`, `prompt_registry`, `interviews_constants.py`, `errors.py`, `interviews_feedback_evals.py`, `test_feedback_turn.py`, `build_context_manager`, `test_keyterms.py`, `FakeEmbedder`, `QuestionTurn`, `test_reference_note_context.py`, `interviews_rag_evals.py`, `test_decide.py`, `test_stream_turn.py`, `User`, `test_feedback_context.py`, `test_profile_context.py`, `interviews_feedback_service.py`, `retrieval_run_scores`, `interviews_knowledge_utils.py`, `test_transcribe.py`, `Learn: Adding interview roles (designer, qa, devops)`, `test_context_strategies.py`, `test_write.py`, `test_rag_evals.py`, `VoiceService`, `test_retry_budget.py`, `LLMResult`, `Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)`, `Implementation Plan: Three New Interview Roles (designer, qa, devops)`, `test_retrieval_eval.py`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Are the 57 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 57 INFERRED edges - model-reasoned connections that need verification._
- **Are the 32 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 32 INFERRED edges - model-reasoned connections that need verification._
- **Are the 64 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 64 INFERRED edges - model-reasoned connections that need verification._
- **Are the 100 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 100 INFERRED edges - model-reasoned connections that need verification._
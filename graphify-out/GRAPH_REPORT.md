# Graph Report - cuewise-be  (2026-12-16)

## Corpus Check
- 797 files · ~885,684 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 18 file(s) not represented in the graph (top: (none) 6, .jsonl 5, .example 1)

## Summary
- 11260 nodes · 30854 edges · 501 communities (435 shown, 66 thin omitted)
- Extraction: 79% EXTRACTED · 21% INFERRED · 0% AMBIGUOUS · INFERRED: 6406 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `42a906c7`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- FakeEmbedder
- test_interview_report.py
- test_ranking_verdict.py
- User
- Tracer
- run_generation
- uuid
- test_summary_evals.py
- typing
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- Completed Steps
- test_deepgram.py
- test_realtime_livekit.py
- build_embedder
- test_safe_fetch.py
- LLMError
- test_speech_contracts.py
- cuewise-be
- profile_dependencies.py
- 5. What can go wrong
- test_feedback_endpoint.py
- interviews_answer_controller.py
- read_resume
- interviews_evals.py
- InterviewQuestion
- to_llm_error
- FakeChatModel
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- interviews_format_parts_evals.py
- test_profile_eval_metrics.py
- note_parsing.py
- test_live_turn_service.py
- fakes_clients.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- live_caller.py
- Blind ranking
- test_speech.py
- test_transcribe.py
- test_config.py
- ChatMessage
- ReadableRenderer
- allowed_gaps
- follow_up
- .build
- test_context_strategies.py
- test_start_llm.py
- test_job_url.py
- Slices in detail
- interviews_report.py
- QuestionType
- test_feedback_turn.py
- test_rag_evals.py
- interviews_constants.py
- Rules
- prompts_sync.py
- test_format_parts_evals.py
- test_retrieval_service.py
- test_feedback_contract.py
- test_profile_routes.py
- test_retrieval_case_set.py
- test_live_summary.py
- require_permissions
- test_job_url_utils.py
- interviews_report_render.py
- LLMTimeoutError
- test_live_token.py
- .routes
- Implementation: Résumé upload and candidate profile (Slice 8c)
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- test_feedback_evals.py
- UUIDPrimaryKeyMixin
- interviews_feedback_service.py
- FakeProvider
- decision
- Slices in detail
- topic_order_verdicts
- test_follow_ups.py
- Feature: SSE Streaming of the Interview Turn (Slice 4)
- test_profile_context.py
- test_agent_call.py
- interviews_live_summary.py
- test_prompt_store.py
- test_retry_budget.py
- Cuewise BE — Project Instructions
- test_settings_base.py
- Langfuse Observability
- rubric_version
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- load_registry
- InterviewCall
- check_prompts
- Criterion
- test_profile_read_resume.py
- FakeTranscriber
- test_feedback_typed_context.py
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
- ground_profile
- interviews_rag_evals.py
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- failed
- test_context_controller.py
- Implementation: AF1 — Question types and the planned mix
- Implementation: AI module restructure
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Implementation: C2 — Custom Interviewer page
- Learn: Résumé-aware interview (Slice 8d)
- Judge Calibration
- 4. How it works
- profile_reply.py
- Blind ranking
- get_logger
- Prompt Engineering
- Implementation: C1 — Custom interviews in the backend
- Langfuse Implementation Notes
- interviews_knowledge_utils.py
- test_reply_contract.py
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
- Feature: AI module restructure (`app/ai/` by capability)
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- audio_container
- interviews_job_url_utils.py
- Implementation: Three New Interview Roles (designer, qa, devops)
- Implementation Plan: U8c3 — Fallback to the old voice flow
- Feature: U8c3 — Fallback to the old voice flow
- Implementation Plan: U8f — Live call screen
- interviews_feedback.py
- Implementation: LLM as the Interviewer (it asks the questions)
- exception_handlers.py
- test_custom_interview.py
- json
- Implementation: U8b2b — Repeat, finish on feedback, measure
- test_knowledge_ingest_cli.py
- RetryPolicy
- Implementation: U4 Prompt Registry
- Blind ranking
- scrub_contacts
- Feature: U1 structlog (structured JSON logs)
- total
- test_format_parts.py
- Any
- Feature: AF0 — Spike: marking format parts
- Implementation: U3a LangChain foundation + first chains
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: U8c1 — Turn-taking and timing
- test_prompt_sync.py
- test_chat_contract.py
- test_turn_budget.py
- Platform and DevOps practice
- Implementation: AF0 — Spike: marking format parts
- Implementation: Context Management for the Interview LLM Calls
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- users_utils.py
- Implementation Plan: Live call in the interview room's UI
- Feature: U8c2 — Barge-in
- .with_structured_output
- Implementation: U8b2a — The agent runs a saved interview
- main.py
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
- Implementation Plan: U8b2a — The agent runs a saved interview
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Implementation: AF2 — Rubric v2 and follow-up gaps per type
- Feature: Live call in the interview room's UI
- Feature: U5n — Make the notes help
- .validate
- Feature: U8f — Live call screen
- test_stream_answer.py
- test_layers.py
- Feature: Job URL (Slice 8b)
- Feature: U8c1 — Turn-taking and timing
- test_posting_summaries.py
- InterviewerInputs
- test_answer_llm.py
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- feedback_score_v1.md
- prompt_template
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- split_wait_phrase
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
- Learn: Streaming and latency (Slice 4, SSE)
- interviewer_v5.md
- test_stream_turn.py
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Plan: U4 Prompt Registry
- Implementation: Prompt Registry
- outcome_for
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- pytest
- Implementation: U3b1 Interview calls on LangChain
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- test_question_types.py
- interviewer_v7_json.md
- test_prompt_store_context.py
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- AiSettings
- Feature: U5d — Focus the questions
- Feature: U8b2a — The agent runs a saved interview
- test_list_users.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- test_generation_eval.py
- Feature: Langfuse experiments for the interviews evals
- Feature: LLM as the Interviewer (it asks the questions)
- PromptStore
- parse_profile_reply
- Setup complete-behavioral-junior+resume
- test_start_with_profile.py
- Setup long-job-description-frontend-junior
- Implementation Plan: Context Management for the Interview LLM Calls
- test_turn_unavailable.py
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- EmbeddingKind
- Implementation Plan: Job URL (Slice 8b)
- interviews_schema.py
- Setup neither-devops-mid
- Setup notes-designer-mid
- Implementation Plan: C2 — Custom Interviewer page
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- Implementation: Langfuse Tracing
- How to evaluate an AI feature: from the command to the fix
- Implementation: Layered Modules (route -> controller -> service -> repository)
- Learn: the fallback to the old voice flow (U8c3)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Implementation: Split interviews_dependencies.py by responsibility
- Setup strong-backend-mid
- GoogleEmbedder
- ._run
- Feature: C1 — Custom interviews in the backend
- Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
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
- Feature: Start an Interview (backend)
- U5n: notes per input case vs the notes-on baseline
- ._provider_call
- Learn: the live call screen (U8f)
- interviews_feedback_turn.py
- setup_logging
- U5d: topic order per input case vs U5n's shipped prompts
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- AF2 (rubric v2 and follow-up gaps per type) vs. the baselines
- 5. What can go wrong
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- QuestionCategory
- sqlalchemy
- SafeFetcher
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
- quote_problem
- Feature: C3 — Feedback on custom interviews
- interviewer_v13_json.md
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- follow_up_decision_v2.md
- test_log_context.py
- Feature: C2 — Custom Interviewer page
- test_answer_with_profile.py
- Implementation Plan: Interview Room (backend)
- interviews_agent_main.py
- Role
- llm
- build_usage_report
- test_keyterms.py
- ._ordered
- Learn: Adding interview roles (designer, qa, devops)
- 7. What surprised me / measurements
- hints_of
- Learn: one room UI for Join now and Join live
- _RoutedChatModel
- 7. What surprised me
- Learn: Context management (what to send, and what it costs)
- Feature: U8b1 — Live token route
- ContextManager
- question_count_for_minutes
- JobRole
- Slices in detail
- FakeSynthesizer
- Learn: the Custom Interviewer page (C2)
- pagination.py
- run_main
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- app_logs
- Langfuse CI/CD
- Learn: custom interviews in the backend (C1)
- Feature: AF1 — Question types and the planned mix
- Feature: Résumé-aware interview (Slice 8d)
- Implementation: Résumé-aware interview (Slice 8d)
- livekit_protocol_room
- Implementation: U8c2 — Barge-in
- FakeLangfuse
- format_parts_v1.md
- Learn: time-based interviews (T1)
- test_evals.py
- Learn: a ticket into one LiveKit room (U8b1 live token route)
- profile_extract_v1.md
- test_type_prompts.py
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- test_format_parts_context.py
- Langfuse CI/CD
- custom
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- fakes_chat.py
- Learn: Résumé upload and the candidate profile (Slice 8c)
- compute_overall
- Round 1 (prompts v14-v16)
- 10. Prompts in depth
- experiments
- main
- test_the_streamed_outcome_equals_the_json_turns
- C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline
- Learn: counting barge-in (a candidate cutting a question short)
- test_rubric_v2.py
- feedback_score_v3.md
- feedback_write_v2.md
- Implementation Plan: AF1 — Question types and the planned mix
- Settings
- tracing_tracer.py
- Implementation Plan: AF2 — Rubric v2 and follow-up gaps per type
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- _Usage
- CandidateProfile
- started
- lf
- _reset_request_id
- test_interview_report_formats.py
- Implementation Plan: T1 — Time-based interviews
- Learn: Splitting the interviews dependency wiring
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
- ReplyAttempts
- sortable

## God Nodes (most connected - your core abstractions)
1. `FakeChatModel` - 208 edges
2. `Tracer` - 197 edges
3. `FakeProvider` - 159 edges
4. `JobRole` - 156 edges
5. `LLMError` - 147 edges
6. `User` - 146 edges
7. `QuestionType` - 141 edges
8. `Level` - 138 edges
9. `LLMResult` - 135 edges
10. `InterviewType` - 135 edges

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

## Communities (501 total, 66 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.06
Nodes (54): ChatGoogleGenerativeAI, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+46 more)

### Community 1 - "LLMServerError"
Cohesion: 0.10
Nodes (58): anyio_lowlevel, LLMRateLimitError, LLMServerError, 5xx or a dropped connection: the provider's side failed., parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is… (+50 more)

### Community 2 - "FakeEmbedder"
Cohesion: 0.07
Nodes (68): KnowledgeRepository, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, FakeEmbedder, Deterministic vectors (seeded by each text), or scripted ones per text so a…, ProviderChatModel (+60 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.07
Nodes (91): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, log_retrieval(), log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, Which reference notes an interview got at start: mode, count, scores, how many…, What needs attention comes first (watch, checks), then the sections, then the…, render_html() (+83 more)

### Community 4 - "test_ranking_verdict.py"
Cohesion: 0.12
Nodes (38): group_verdicts(), GroupVariety, _print_group_verdicts(), ranking_verdict(), RankingReport, A U5n sheet: the verdict and topic variety of each input case, from the run's…, Do the notes help? Shown only when the notes arm (C) was ranked first in…, A group's topic variety: per arm, the mean over its setups of the distinct… (+30 more)

### Community 5 - "User"
Cohesion: 0.03
Nodes (111): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+103 more)

### Community 6 - "Tracer"
Cohesion: 0.04
Nodes (45): Send what is still buffered, then stop the background exporter. Called once at…, Tracer, ChatModel, contextlib, The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_that_never_reached_the_model_still_records_its_failure() (+37 more)

### Community 7 - "run_generation"
Cohesion: 0.04
Nodes (111): final_line(), notes_fingerprint(), pacer(), wait(), What every eval task moved onto Langfuse experiments shares (langfuse-…, The console's last line: which Langfuse runs to open, or why nothing was…, What produced a run, as the strings Langfuse stores: the run explains itself…, Unique per command, repeat and arm (Langfuse merges runs that share a name on… (+103 more)

### Community 8 - "uuid"
Cohesion: 0.07
Nodes (43): alembic_config, downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, portable_vector(), Column types shared by every module., A fixed-size vector column: pgvector's `vector(size)` on Postgres, a JSON list…, InterviewSessionChunk, KnowledgeChunk (+35 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (49): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+41 more)

### Community 10 - "typing"
Cohesion: 0.03
Nodes (130): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_agent_dispatcher(), get_chat_model(), get_room_token_issuer(), get_synthesizer(), get_tracer(), get_transcriber() (+122 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.13
Nodes (30): answered(), history(), ids_of(), parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Start `n` interviews in a row; returns their ids newest first (each start…, started_ids(), test_a_column_sorts_by_its_stored_value_with_ties_newest_first() (+22 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "Completed Steps"
Cohesion: 0.04
Nodes (65): One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, Step, Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip, EligibleChunk, NamedTuple (+57 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.06
Nodes (56): 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U2 — One tenacity retry policy for the AI call layer, Known Issues (+48 more)

### Community 16 - "test_realtime_livekit.py"
Cohesion: 0.13
Nodes (17): decode(), _dispatcher(), _FakeDispatchApi, issuer(), Exception, fixture, The token the issuer signs, decoded with the test secret the way LiveKit would…, Stands in for `LiveKitAPI`: an async context manager whose… (+9 more)

### Community 17 - "build_embedder"
Cohesion: 0.09
Nodes (23): build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+15 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.12
Nodes (42): Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request, Response (+34 more)

### Community 19 - "LLMError"
Cohesion: 0.03
Nodes (127): anyio, as_chain(), log_switch(), BaseChatModel, Logger, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, A bare chat model (tests, a single provider) is a chain of one., One event per hand-over: provider names and the error class only, never text. (+119 more)

### Community 20 - "test_speech_contracts.py"
Cohesion: 0.05
Nodes (62): _google_chat_model(), BaseChatModel, _DeepgramAdapter, T, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer(), build_transcriber(), Speech-to-text for voice answers; None without a key. Never traced: audio and… (+54 more)

### Community 26 - "profile_dependencies.py"
Cohesion: 0.06
Nodes (50): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, build_live_turn_service(), open_unit(), ChatModel, Builds the live turn service for the agent worker, with no FastAPI request…, LiveUnit, NamedTuple (+42 more)

### Community 27 - "5. What can go wrong"
Cohesion: 0.12
Nodes (20): 5. What can go wrong, fastapi_testclient, in_temp_dir(), fixture, MonkeyPatch, parametrize, Path, Server startup refuses an unknown or misspelled key in `.env`, naming it (spec… (+12 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.05
Nodes (103): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, Who wrote the feedback text: the write call, or the code's template when that…, TextSource, InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, The first claim of an interview's feedback. False when another request inserted…, 1. Why it exists (+95 more)

### Community 29 - "interviews_answer_controller.py"
Cohesion: 0.11
Nodes (33): current_request_id(), The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent, answer_out(), AnswerController, _error_event(), _event(), _frame() (+25 more)

### Community 30 - "read_resume"
Cohesion: 0.11
Nodes (38): build_file(), The case as the file a candidate would upload. Hidden lines are white (PDF) or…, make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), _clean(), _has_external_relationship(), Exception (+30 more)

### Community 31 - "interviews_evals.py"
Cohesion: 0.05
Nodes (91): anyio_from_thread, ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., _action_and_gap(), _add_usage(), _allowed(), _case_inputs() (+83 more)

### Community 32 - "InterviewQuestion"
Cohesion: 0.02
Nodes (176): InterviewerUnavailableError, QuestionNotCurrentError, Every LLM provider failed (or the reply was unusable) before a question could…, log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, interviewer_inputs(), llm_question(), A question the LLM wrote; `results` is every call of the turn, so the stored… (+168 more)

### Community 33 - "to_llm_error"
Cohesion: 0.11
Nodes (33): LLMRequestError, Other 4xx (bad key, bad request): retrying sends the same broken request again., _from_status(), _google_error(), _mapped(), BaseException, Map what the LangChain/Gemini call layer raises to our LLMError types (spec…, The LLMError for `exc`, with `exc` as its cause. Messages are fixed text: a… (+25 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.07
Nodes (71): 5. What can go wrong, 5. What can go wrong, call(), chain(), anyio, BaseModel, parametrize, The provider chain (U3c step 1): `complete_chat`, `complete_structured` and… (+63 more)

### Community 35 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.09
Nodes (22): Baseline Failures, Testing Strategy, Test Results, Known Issues, Baseline Failures, Changes Made, Completed Steps, Current Step (+14 more)

### Community 36 - "interviews_format_parts_evals.py"
Cohesion: 0.08
Nodes (55): FormatParts, FormatPartsInputs, NamedTuple, FormatPartsResult, parse_format_parts_reply(), PartMark, NamedTuple, The check on the format-parts call's reply (AF0): which parts of the question… (+47 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.08
Nodes (54): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+46 more)

### Community 38 - "note_parsing.py"
Cohesion: 0.12
Nodes (21): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), header() (+13 more)

### Community 39 - "test_live_turn_service.py"
Cohesion: 0.05
Nodes (87): anyio_to_thread, _ms(), StrEnum, VoiceEvent, The live interviewer's rules, with no LiveKit in them (U8b2a): what to say on…, One line per submitted turn: numbers (ms), flags and codes, never what was…, Milliseconds from `start` to `end` (seconds); None when either is unknown., _State (+79 more)

### Community 40 - "fakes_clients.py"
Cohesion: 0.13
Nodes (16): AgentDispatchError, Exception, The live-voice contract features code against: a ticket to join one room, and…, The vendor failed to build or sign a room token. The message is generic: the…, The vendor failed to send the agent into a room. The message is generic: the…, What a client needs to join: the server URL, a token for one room, the room,…, A token that lets `identity` join `room` only. Raises `RoomTokenError` when it…, RoomAccess (+8 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (16): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues (+8 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "live_caller.py"
Cohesion: 0.05
Nodes (51): RemoteParticipant, struct, AgentAudio, build_clips(), Call, Clip, clock(), listen() (+43 more)

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "test_speech.py"
Cohesion: 0.09
Nodes (24): Review, answered(), assert_hidden(), code(), fixture, parametrize, GET /interviews/{id}/questions/{qid}/speech and /messages/{mid}/speech: the…, An owner with a started backend interview: (owner, session_id, first question). (+16 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.16
Nodes (18): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development(), test_core_holds_only_app_database_and_auth_settings() (+10 more)

### Community 48 - "ChatMessage"
Cohesion: 0.05
Nodes (49): ChatMessage, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, langchain_message(), Any, BaseMessage, Our message as a LangChain message object (never a `("role", "text")` tuple:…, What the template sends for `values`, in our message shape: the system text,… (+41 more)

### Community 49 - "ReadableRenderer"
Cohesion: 0.08
Nodes (24): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, Makes `fields` (at least `request_id`) part of every log line inside the block., ReadableRenderer, redact_sensitive() (+16 more)

### Community 50 - "allowed_gaps"
Cohesion: 0.12
Nodes (28): allowed_gaps(), The gaps a follow-up on this question may name. None (an untyped question)…, decision(), parametrize, AF2: the decide parser accepts only the gaps the question's type may name., reason_of(), test_a_gap_of_the_questions_type_is_accepted(), test_a_situation_or_result_gap_on_a_hypothetical_or_opinion_is_invalid() (+20 more)

### Community 51 - "follow_up"
Cohesion: 0.08
Nodes (28): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split) (+20 more)

### Community 52 - ".build"
Cohesion: 0.30
Nodes (21): 5. What can go wrong, Step 4 of the feedback plan: what the score and write calls send, through the…, score_inputs(), scored(), test_a_question_that_is_only_a_tag_still_sits_inside_the_fence(), test_an_answer_over_the_cap_is_shortened_and_counted_but_quotes_still_verify(), test_an_interview_over_the_limit_raises_instead_of_dropping_an_answer(), test_closing_tags_inside_untrusted_text_are_neutralised() (+13 more)

### Community 53 - "test_context_strategies.py"
Cohesion: 0.17
Nodes (37): decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap(), test_a_maximum_interview_stays_under_the_limit_and_beats_full_history_once_it_outgrows_the_window() (+29 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.16
Nodes (21): Deviations from Plan, assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions() (+13 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.15
Nodes (36): 5. What can go wrong, fail(), error(), import_url(), _post(), long_posting(), page(), paste() (+28 more)

### Community 56 - "Slices in detail"
Cohesion: 0.12
Nodes (15): AF0: Spike: marking format parts, AF1: Question types and the planned mix, AF3: Format breakdown in feedback, AF4: Drill mode, AF4a: Drill in the backend, AF4b: Drill page, AFP1: Drill in the live call, AFP2: Progress per format (+7 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.09
Nodes (54): analyze_interview(), analyze_rollup(), _answer_growth(), _avg(), Bundle, _call_table(), Checks, bad_parent() (+46 more)

### Community 58 - "QuestionType"
Cohesion: 0.10
Nodes (49): The status lines that carry a planned question's type and variant hint to the…, StrEnum, QuestionType, VariantHint, EvalSetup, plan_questions(), PlannedQuestion, NamedTuple (+41 more)

### Community 59 - "test_feedback_turn.py"
Cohesion: 0.15
Nodes (31): assert_redacted(), Clock, generations(), generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, A chat model with the tracer riding on it as the factory attaches it, over a…, score() (+23 more)

### Community 60 - "test_rag_evals.py"
Cohesion: 0.06
Nodes (60): _non_negative_seconds(), _parser(), _positive(), ArgumentParser, build_sheet(), competencies_of(), distractor_outranks(), filter_baseline() (+52 more)

### Community 61 - "interviews_constants.py"
Cohesion: 0.03
Nodes (118): `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, _json(), is_typed(), AF2: an interview of typed questions is scored by type (rubric v2); no…, _counts(), FeedbackWrite, FollowUpDecision (+110 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.11
Nodes (27): PromptEntry, PromptRegistry, check(), main(), promote(), push(), Any, Exception (+19 more)

### Community 64 - "test_format_parts_evals.py"
Cohesion: 0.23
Nodes (22): Branch, pick_branch(), verdict(), _print_summary(), _print_verdict(), NamedTuple, The rule on the cautious number: each metric is the worst of the repeats,…, RepeatSummary (+14 more)

### Community 65 - "test_retrieval_service.py"
Cohesion: 0.11
Nodes (48): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, NamedTuple, competencies(), embedder_for(), RetrievalService.retrieve with the candidate profile's query (resume-aware-… (+40 more)

### Community 66 - "test_feedback_contract.py"
Cohesion: 0.20
Nodes (30): assess_evidence(), parse_score_reply(), The pre-check, before any LLM call: enough main questions have a real answer to…, The score call's closed JSON, checked against the interview it scored. Raises…, parametrize, question_json(), The feedback contract (interviews_feedback.py): the code pre-check, the score…, reason_of() (+22 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.09
Nodes (65): case_set_problems(), ExtraSetup, _is_short_items(), _label_problems(), load_gaps(), load_postings(), Posting, _posting_case() (+57 more)

### Community 69 - "test_live_summary.py"
Cohesion: 0.22
Nodes (24): Plain text, like U8a's summary: one `p50 / p90` row per stage, so the two runs…, render(), log_line(), The live run summary (U8b2b Step 5). Seam: `summarize_live(events)` over parsed…, One answer turn with every stage field; each stage is 100 ms unless overridden., summary(), test_a_call_logged_before_the_counts_existed_adds_zeros(), test_a_completed_turn_is_kept_and_marked() (+16 more)

### Community 70 - "require_permissions"
Cohesion: 0.03
Nodes (128): ForbiddenError, InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, hash_password(), verify_password() (+120 more)

### Community 71 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (41): extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, How many different job-ad terms the text contains; repeats count once., At most `limit` characters, cut at the last whitespace so no word is split;… (+33 more)

### Community 72 - "interviews_report_render.py"
Cohesion: 0.16
Nodes (25): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+17 more)

### Community 73 - "LLMTimeoutError"
Cohesion: 0.07
Nodes (51): LLMTimeoutError, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 7. What surprised me, 8. Check your understanding (+43 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.11
Nodes (20): 5. What can go wrong, FakeRoomTokenIssuer, A room token issuer that signs nothing: records each (room, identity) and…, The vendor library fails to build the token., code(), fixture, parametrize, POST /interviews/{id}/live-token: a short-lived LiveKit token for one… (+12 more)

### Community 75 - ".routes"
Cohesion: 0.07
Nodes (29): Every (path, variant) pair, variant None for a single route., Commit suggestions, Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal (+21 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 78 - "test_feedback_evals.py"
Cohesion: 0.04
Nodes (106): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, Band, _band_check(), check_feedback(), criterion_spread(), feedback_dataset_items(), feedback_hints_for() (+98 more)

### Community 79 - "UUIDPrimaryKeyMixin"
Cohesion: 0.04
Nodes (60): ErrorBody, ErrorResponse, BaseModel, Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin, ASGIApp (+52 more)

### Community 80 - "interviews_feedback_service.py"
Cohesion: 0.06
Nodes (42): ConflictError, FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, feedback_out(), FeedbackController (+34 more)

### Community 81 - "FakeProvider"
Cohesion: 0.15
Nodes (27): Reply, FakeProvider, main(), noted(), run_task(), test_a_failed_check_is_scored_false_with_its_detail(), test_a_langfuse_outage_does_not_change_the_write_run(), test_a_negative_pause_is_refused() (+19 more)

### Community 82 - "decision"
Cohesion: 0.16
Nodes (28): 5. What can go wrong, Deviations from Plan, decision(), labelled_cases(), last_line(), The trace id the fake gives a case in the given repeat's run (write and stream…, The console lines but the last, with the measured latencies blanked., run_decide() (+20 more)

### Community 83 - "Slices in detail"
Cohesion: 0.09
Nodes (21): AI Engineering Learning Path (Cuewise), Build order: "Chat with the interviewer", Build order: scoring, retrieval and tools, How to make it stick, Later stages (after the core is solid), `learnings.md` template (tutorial style), Progress, Slice 10: Provider fallback chain (+13 more)

### Community 84 - "topic_order_verdicts"
Cohesion: 0.10
Nodes (29): U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), Why a section can't serve as a rubric. Judging an answer needs one Strong and…, _rubric_problems(), 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works (+21 more)

### Community 85 - "test_follow_ups.py"
Cohesion: 0.25
Nodes (17): answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries(), test_a_failed_follow_up_write_ends_the_turn_and_saves_nothing() (+9 more)

### Community 86 - "Feature: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.18
Nodes (10): Blockers, Constraints, Edge Cases, Feature: SSE Streaming of the Interview Turn (Slice 4), Goal, Non-Functional, Out of Scope, Problem (+2 more)

### Community 87 - "test_profile_context.py"
Cohesion: 0.18
Nodes (23): estimate_tokens(), default_strategy(), everything(), fingerprint(), golden_inputs(), inputs(), manager_for(), max_profile() (+15 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.05
Nodes (90): 5. What can go wrong, 5. What can go wrong, 7. What surprised me, FakeRoom, FakeSleep, A `sleep` that only returns when the test advances time past its deadline., Let every ready task run (a few loop turns), so a test sees the effect of the…, settle() (+82 more)

### Community 89 - "interviews_live_summary.py"
Cohesion: 0.14
Nodes (20): _counts(), _left_out_reason(), LiveSummary, LiveUsage, _models(), _ms(), NamedTuple, Summary of a live interview run: p50 and p90 per stage of the voice turn, and… (+12 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.14
Nodes (31): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+23 more)

### Community 91 - "test_retry_budget.py"
Cohesion: 0.14
Nodes (15): ChatChain, Ordered `(provider name, chat model)` pairs; the first is the primary., decide(), ChatModel, UUID, At most two attempts within the decide cap; any failure means "next_question"…, anyio_backend(), Clock (+7 more)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 93 - "test_settings_base.py"
Cohesion: 0.06
Nodes (59): LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., check_env_file(), env_names(), load_subgroups(), Any (+51 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "rubric_version"
Cohesion: 0.10
Nodes (20): The rubric these threads are scored with, stored on the feedback row., rubric_version(), Spec Requirements -> Implementation, Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Edge Cases (+12 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.11
Nodes (40): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, KnowledgeChunkScope, One (role, level) a chunk applies to. Rows instead of array columns, so the…, Store one chunk with its scopes, retiring the row it replaces, in one commit (a…, _embed(), ingest_corpus(), IngestCounts (+32 more)

### Community 98 - "load_registry"
Cohesion: 0.13
Nodes (28): load_registry(), Path, _read(), _entry(), ok(), fixture, The JSON prompt registry: typed lookup and the guards that keep files, hashes,…, Write `<name>.md` files and a registry describing them; `overrides` patches… (+20 more)

### Community 99 - "InterviewCall"
Cohesion: 0.06
Nodes (38): InterviewCall, Played, NamedTuple, The opening line, then the question as saved. Both can be spoken over; only…, While the candidate is speaking the timer waits, so a long answer is never cut…, The candidate left: gathered speech is dropped; a turn already submitted is…, A turn already submitted is given `turn_drain_seconds` to finish saving before…, Speech (STT or TTS) stopped working. (+30 more)

### Community 100 - "check_prompts"
Cohesion: 0.15
Nodes (27): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 4. How it works (+19 more)

### Community 101 - "Criterion"
Cohesion: 0.15
Nodes (29): build_threads(), Evidence, NamedTuple, QuestionScore, Plain, stiff, always valid: built from the stored scores and the score call's…, Stored rows as plain values, one thread per main question in interview order (a…, _template_note(), template_text() (+21 more)

### Community 102 - "test_profile_read_resume.py"
Cohesion: 0.11
Nodes (38): _content(), _escape(), _fill(), Image, make_pdf(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, A PDF with one page per list. `encrypt` adds a standard security handler whose… (+30 more)

### Community 103 - "FakeTranscriber"
Cohesion: 0.11
Nodes (12): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, FakeTranscriber, Scripted transcripts (text, a full result, or an error), one per call; records…, The speech-to-text seam of a test: a scripted transcriber and a fresh per-test…, LiveKit refuses to send the agent. (+4 more)

### Community 104 - "test_feedback_typed_context.py"
Cohesion: 0.53
Nodes (9): build(), AF2: a typed interview's score call sends feedback_score_v4 with the rubric of…, system_and_user(), test_a_mixed_interview_lists_all_five_types(), test_a_typed_behavioral_interview_sends_v4_with_only_the_behavioral_types(), test_a_typed_technical_interview_lists_only_concept_and_design(), test_an_untyped_interview_still_sends_v3_and_names_the_category(), test_the_candidates_words_never_change_the_system_prompt() (+1 more)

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
Cohesion: 0.10
Nodes (28): Call, group_requests(), _int(), _json_event(), LogEvent, parse_log(), NamedTuple, Reading the app's own log back: what each request did for an interview, from… (+20 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+6 more)

### Community 110 - "run_cases"
Cohesion: 0.07
Nodes (38): _evaluation(), git_commit(), Any, CompletedProcess, Score, Run every case once, in order, as one Langfuse experiment run; whatever the run…, The short commit hash, `-dirty` when the working tree has changes, `unknown`…, run_cases() (+30 more)

### Community 111 - "test_answer_stream.py"
Cohesion: 0.10
Nodes (15): assert_one_terminal(), follow_up_json(), message_count(), fixture, parametrize, POST /interviews/{id}/messages/stream: one answer turn as Server-Sent Events…, An owner with a started 3-question behavioral interview: (owner, session_id,…, started() (+7 more)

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
Cohesion: 0.13
Nodes (26): merge_note_rankings(), A note an interview was given: what the question writer sees (competency and…, The quota merge: job-description notes first, then at most `profile_slots`…, ReferenceNote, Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md) (+18 more)

### Community 116 - "Implementation: U5d — Focus the questions"
Cohesion: 0.09
Nodes (22): What a grouped arm sends on the stream route, chosen per write as the app does:…, u5n_arm_prompts(), 4 (done) → waiting for the maintainer, Baseline Failures, Check results, Current Step, Debug Log, Deviations from Plan (+14 more)

### Community 117 - "The fundamentals"
Cohesion: 0.13
Nodes (15): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+7 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "ground_profile"
Cohesion: 0.19
Nodes (19): _appears(), ground_profile(), keep(), _normalized(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, The profile with every short item the source text does not contain dropped, and…, R6 result (run `20261206-121054`, `--arms S,O,R --repeat 2 --seed 2615`, gemini-3.5-flash-lite, 2026-12-06) (+11 more)

### Community 120 - "interviews_rag_evals.py"
Cohesion: 0.05
Nodes (65): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, _arm_pins(), _arm_plan(), ArmSummary, _check_verdict(), _eval_session_id(), _group_verdict() (+57 more)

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
Cohesion: 0.08
Nodes (30): pause_for(), Seconds to wait between cases: what `--pause-seconds` asked for, else the…, Slice 6: Feedback and scoring, Skills Consulted, Acceptance Criteria, Blockers, Constraints, Edge Cases (+22 more)

### Community 125 - "test_context_controller.py"
Cohesion: 0.36
Nodes (10): candidate_messages(), noted(), run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer(), test_notes_never_appear_in_responses_or_logs() (+2 more)

### Community 126 - "Implementation: AF1 — Question types and the planned mix"
Cohesion: 0.12
Nodes (15): 1. The plan helper, Baseline Failures, Changes Made, Current Step, Debug Log, Implementation: AF1 — Question types and the planned mix, Known Issues, Links (+7 more)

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

### Community 131 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.11
Nodes (16): UUID, The user's stored profile for an interview prompt, read live (never copied onto…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me (+8 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "4. How it works"
Cohesion: 0.13
Nodes (24): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _hex_lightness(), _in_reading_order() (+16 more)

### Community 134 - "profile_reply.py"
Cohesion: 0.12
Nodes (21): clean_profile(), fit(), ModelProject, ModelRole, BaseModel, The contract for the profile-extraction reply, and the check that enforces it.…, A schema-valid reply made safe to store: trimmed and cut to the caps, blanks…, Whitespace tidied, then cut to `max_length` on a word boundary (a single over-… (+13 more)

### Community 135 - "Blind ranking"
Cohesion: 0.05
Nodes (37): Blind ranking, Setup complete-behavioral-junior, Setup long-job-description-frontend-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid (+29 more)

### Community 136 - "get_logger"
Cohesion: 0.06
Nodes (34): BaseTransport, get_logger(), Logger, AsyncBaseTransport, 5. What can go wrong, fastapi_responses, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on… (+26 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "Implementation: C1 — Custom interviews in the backend"
Cohesion: 0.11
Nodes (17): Baseline Failures, Completed Steps, Current Step, Debug Log, Final gate results, Implementation: C1 — Custom interviews in the backend, Known Issues, Links (+9 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "interviews_knowledge_utils.py"
Cohesion: 0.07
Nodes (55): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, _hash(), _listed(), load_corpus() (+47 more)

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

### Community 147 - "Web"
Cohesion: 0.20
Nodes (5): fixture, Request, Response, The outside world of a test: which names resolve where, what each host serves,…, Web

### Community 148 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): 13. Phase 2 real runs (yours), Baseline Failures, Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions (+6 more)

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
Nodes (28): embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job…, retrieval_lines() (+20 more)

### Community 156 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.06
Nodes (27): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, The session wants an LLM object; `InterviewerAgent.on_user_turn_completed`…, _UnusedLLM (+19 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - "audio_container"
Cohesion: 0.28
Nodes (13): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+5 more)

### Community 160 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 161 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.17
Nodes (11): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 162 - "Implementation Plan: U8c3 — Fallback to the old voice flow"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8c3 — Fallback to the old voice flow, Implementation Steps, Overview, Plan Review (+5 more)

### Community 163 - "Feature: U8c3 — Fallback to the old voice flow"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c3 — Fallback to the old voice flow, Functional, Goal, Non-Functional (+7 more)

### Community 164 - "Implementation Plan: U8f — Live call screen"
Cohesion: 0.08
Nodes (21): Clock, Protocol, Done when the line has been played or interrupted. Raises when speech is not…, Room, Speaker, Approaches Considered, Affected Files & Patterns, Approaches Considered (+13 more)

### Community 165 - "interviews_feedback.py"
Cohesion: 0.14
Nodes (20): _check_lengths(), FeedbackThread, _has_markup(), BaseModel, _question_score(), End-of-interview feedback: what the score and write calls must return, and the…, The labelled text the write call is asked for (the parser reads it back…, The scores and evidence from the score call, then the text. Read back through… (+12 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "exception_handlers.py"
Cohesion: 0.19
Nodes (22): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+14 more)

### Community 169 - "test_custom_interview.py"
Cohesion: 0.12
Nodes (25): 5. What can go wrong, _feedback(), _no_llm_call(), fixture, parametrize, POST /api/v1/interviews/custom: an interview made of the candidate's own pasted…, Answer the current question through the plain or the streamed route:…, _stored() (+17 more)

### Community 170 - "json"
Cohesion: 0.10
Nodes (40): build_sheet(), _labels(), NamedTuple, Namespace, Path, AF1's type adherence eval: a blind sheet of the model's typed questions, and a…, Adherence of the maintainer's labels to the planned types. A blank label is…, `--task type_labels`: score a labelled sheet against its key. Exit 0 when it… (+32 more)

### Community 171 - "Implementation: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.07
Nodes (28): Run each sample-rate conversion a call uses once, before any call starts. On…, warm_up_resamplers(), 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+20 more)

### Community 172 - "test_knowledge_ingest_cli.py"
Cohesion: 0.30
Nodes (13): main(), _parser(), ArgumentParser, ingest(), Path, The ingest command: python -m…, test_a_failure_partway_names_the_chunk_and_exits_1(), test_a_section_without_a_weak_answer_is_a_warning_and_still_ingests() (+5 more)

### Community 173 - "RetryPolicy"
Cohesion: 0.04
Nodes (61): _Call, _OutOfTime, Logger, T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync…, Log why a stamped error ends the call. Public for the stream, whose failure…, The state of one call (its start, budget, attempt count and event label). Built…, Stop when the coming wait would end at or past the call's budget. tenacity runs… (+53 more)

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

### Community 178 - "total"
Cohesion: 0.15
Nodes (16): total(), Spec Requirements -> Implementation, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional (+8 more)

### Community 179 - "test_format_parts.py"
Cohesion: 0.47
Nodes (9): outcomes(), The format-parts call (AF0 step 6): one question, its type and the answer in;…, run(), story_reply(), test_a_transport_error_gives_no_result_and_returns_the_error(), test_a_valid_reply_gives_the_marked_parts_and_its_usage(), test_an_invalid_first_reply_is_retried_once_and_the_second_is_used(), test_no_answer_or_quote_text_reaches_the_logs() (+1 more)

### Community 180 - "Any"
Cohesion: 0.04
Nodes (52): AbstractContextManager, Any, The stream was closed before it finished (client left, or the turn's deadline…, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, The Langfuse SDK client, for tooling in `ai` that manages prompts (the sync…, A named step inside the current trace (a Langfuse `chain`): the generations and… (+44 more)

### Community 181 - "Feature: AF0 — Spike: marking format parts"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: AF0 — Spike: marking format parts, Functional, Goal, Non-Functional (+7 more)

### Community 182 - "Implementation: U3a LangChain foundation + first chains"
Cohesion: 0.12
Nodes (16): 9 -> 10. Stop: user-run comparison evals, Baseline Failures, Check results, Completed Steps, Current Step, Debug Log, Implementation: U3a LangChain foundation + first chains, Known Issues (+8 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "Implementation: U8c1 — Turn-taking and timing"
Cohesion: 0.11
Nodes (17): on_user_state(), 7. Live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U8c1 — Turn-taking and timing (+9 more)

### Community 185 - "test_prompt_sync.py"
Cohesion: 0.16
Nodes (19): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, registry(), run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash() (+11 more)

### Community 186 - "test_chat_contract.py"
Cohesion: 0.11
Nodes (30): Build, langchain_core_prompts, StreamOutcome, _collect(), _fake(), _fake_stream(), _gemini(), _gemini_stream() (+22 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.29
Nodes (10): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds(), test_a_write_retry_is_skipped_below_the_retry_minimum() (+2 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "Implementation: AF0 — Spike: marking format parts"
Cohesion: 0.14
Nodes (13): Baseline Failures, Current Step, Debug Log, Implementation: AF0 — Spike: marking format parts, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 190 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 191 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.20
Nodes (9): Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 193 - "Implementation Plan: Live call in the interview room's UI"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Live call in the interview room's UI, Implementation Steps, Overview, Plan Review, Project Rules Applied (+5 more)

### Community 203 - "Feature: U8c2 — Barge-in"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c2 — Barge-in, Goal, Non-Functional, Out of Scope (+5 more)

### Community 207 - ".with_structured_output"
Cohesion: 0.18
Nodes (9): FakeChatReply, FakeStreamReply, AIMessage, Any, BaseMessage, BaseModel, ChatGenerationChunk, ChatResult (+1 more)

### Community 210 - "Implementation: U8b2a — The agent runs a saved interview"
Cohesion: 0.13
Nodes (14): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U8b2a — The agent runs a saved interview, Known Issues, Links, Open Questions (+6 more)

### Community 212 - "main.py"
Cohesion: 0.07
Nodes (33): build_prompt_store(), build_agent_dispatcher(), build_room_token_issuer(), Room tokens for live voice; None unless the LiveKit URL, key and secret are all…, Sends the interviewer agent into a room on every join; None unless the LiveKit…, LiveKitAgentDispatcher, LiveKitTokenIssuer, Asks LiveKit to send the named agent into a room (explicit dispatch). A token's… (+25 more)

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
Nodes (48): Affected Files & Patterns, auth_header(), _header(), make_user(), _make(), Insert a user straight into the test DB; password defaults to 'password123'., Bearer header for a user; pass role to mint a token whose role claim differs…, answer() (+40 more)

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

### Community 246 - "Implementation Plan: U8b2a — The agent runs a saved interview"
Cohesion: 0.05
Nodes (36): A final transcript of the candidate's speech (`speech_ended_at`: when it ended,…, ChatContext, 1. Why it exists, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+28 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Implementation: AF2 — Rubric v2 and follow-up gaps per type"
Cohesion: 0.12
Nodes (15): Changes Made, Check results, Current Step, Debug Log, Done: 11. Real-model runs and comparison, Implementation: AF2 — Rubric v2 and follow-up gaps per type, Known Issues, Links (+7 more)

### Community 249 - "Feature: Live call in the interview room's UI"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Defaults chosen (review these), Edge Cases, Feature: Live call in the interview room's UI, Functional, Goal (+7 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - ".validate"
Cohesion: 0.11
Nodes (14): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, Skills Consulted, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself (+6 more)

### Community 252 - "Feature: U8f — Live call screen"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8f — Live call screen, Functional, Goal, Non-Functional (+6 more)

### Community 253 - "test_stream_answer.py"
Cohesion: 0.23
Nodes (15): 5. What can go wrong, FakeStream, NamedTuple, A scripted streamed reply: these chunks (each after `delay` seconds), then…, AnswerController.stream_answer driven directly, for what a test client can't…, saved_answers(), summaries(), test_closing_the_stream_mid_turn_saves_nothing() (+7 more)

### Community 255 - "test_layers.py"
Cohesion: 0.05
Nodes (65): ast, 5. What can go wrong, 6. Try it yourself, Testing Strategy, Skills Consulted During Implementation, 1. Why it exists, 2. What it is, 3. When to use it (+57 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+6 more)

### Community 257 - "Feature: U8c1 — Turn-taking and timing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c1 — Turn-taking and timing, Functional, Goal, Non-Functional (+5 more)

### Community 258 - "test_posting_summaries.py"
Cohesion: 0.29
Nodes (13): fill_summaries(), main(), ChatModel, Path, The postings with a summary added where there was none, and one message per…, save_postings(), posting(), The posting-summaries command (U5a): the app's own summary call, once per… (+5 more)

### Community 259 - "InterviewerInputs"
Cohesion: 0.04
Nodes (118): ChatModel, UUID, At most two attempts. Only a reply that came back but broke the contract is…, UUID, `write` for interviewer_v5, streamed: question text as Deltas, then the Written…, stream_write(), write(), InterviewerInputs (+110 more)

### Community 260 - "test_answer_llm.py"
Cohesion: 0.07
Nodes (31): Acceptance Criteria, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Learning Log (`learnings.md`), Overview, Project Rules Applied (+23 more)

### Community 261 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links (+7 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "prompt_template"
Cohesion: 0.25
Nodes (14): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, ChatPromptTemplate, parametrize, The shared prompt loader (prompt-registry AC9, EC13) and the text -> LangChain…, _system(), test_a_missing_variable_fails_before_any_model_call_naming_it(), test_an_empty_history_adds_no_messages() (+6 more)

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

### Community 269 - "split_wait_phrase"
Cohesion: 0.07
Nodes (40): Numbers for the call's usage line, never what was said: wait phrases heard,…, Stop the line playing now and any queued behind it. True when a line was…, Interrupt what is playing now and anything queued behind it (LiveKit's…, is_repeat_request(), _plain_words(), Lowercase, punctuation (apostrophes too) removed, single spaces: "Didn’t catch…, A short text holding a listed repeat phrase as whole words asks to hear the…, A transcript that ends with a wait phrase ("let me think") gives the words… (+32 more)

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

### Community 293 - "Learn: Streaming and latency (Slice 4, SSE)"
Cohesion: 0.13
Nodes (12): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Streaming and latency (Slice 4, SSE) (+4 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "test_stream_turn.py"
Cohesion: 0.21
Nodes (26): What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, collect(), collect_failed(), inputs(), kinds(), make_interviewer(), Interviewer.stream_turn: the streamed answer turn yields what it is doing,… (+18 more)

### Community 296 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.11
Nodes (14): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: U4 Prompt Registry, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+6 more)

### Community 298 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 299 - "outcome_for"
Cohesion: 0.21
Nodes (14): _share(), summarize_repeat(), llm_result(), outcome_for(), What the model said for a case: those parts present, the rest missing., The model agrees with every label of the case., right(), test_a_case_is_scored_per_required_part_and_optional_parts_are_reported_apart() (+6 more)

### Community 300 - "interviewer_v6.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 301 - "interviewer_v6_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 302 - "interviewer_v7.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 303 - "pytest"
Cohesion: 0.09
Nodes (38): known_env_names(), Every variable some settings group reads: core, AI and the interviews feedback…, FeedbackSettings, LiveAgentSettings, model_validator, Self, End-of-interview feedback: a score call, then a write call, under one budget…, The live interviewer agent (U8b2a). The owner wait is an estimate, not a… (+30 more)

### Community 304 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+4 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.15
Nodes (27): 5. What can go wrong, anyio_backend(), _Broken, code_of(), fixture, parametrize, The speech gateway: the generic half of every speech call (checks, vendor…, A vendor adapter with a bug: it raises something that isn't an LLMError. (+19 more)

### Community 309 - "test_question_types.py"
Cohesion: 0.14
Nodes (29): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+21 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "test_prompt_store_context.py"
Cohesion: 0.08
Nodes (44): ResolvedPrompt, Langfuse tracing for the LangChain call layer, through our own `Tracer` (U3a,…, Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, Review, fake_reply(), An AIMessage shaped like Gemini's: usage in `usage_metadata` (None = the vendor…, FakeStore (+36 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "AiSettings"
Cohesion: 0.07
Nodes (42): AiSettings, LlmSettings, ProviderConfig, BaseModel, field_validator, model_validator, Path, Self (+34 more)

### Community 316 - "Feature: U5d — Focus the questions"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions, Functional, Goal, Non-Functional (+6 more)

### Community 317 - "Feature: U8b2a — The agent runs a saved interview"
Cohesion: 0.14
Nodes (12): Acceptance Criteria, Blockers, Constraints, Defaults chosen without asking (overrule at review), Feature: U8b2a — The agent runs a saved interview, Goal, Non-Functional, Out of Scope (+4 more)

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
Cohesion: 0.12
Nodes (33): Read your filled-in sheet, print how often each arm ranked first, then post…, run_ranking(), Test Cases, arm_of(), fill(), generated(), posted(), parametrize (+25 more)

### Community 322 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional (+6 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "PromptStore"
Cohesion: 0.06
Nodes (25): StrEnum, The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, Status, PromptStore, PromptSource, Which text each route sends: Langfuse's, when it matches a registry version of…, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built… (+17 more)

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

### Community 329 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.20
Nodes (9): Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 330 - "test_turn_unavailable.py"
Cohesion: 0.23
Nodes (12): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+4 more)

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
Nodes (38): EmbeddingKind, EmbeddingSizeError, StrEnum, The embedding contract features code against, separate from the chat model. An…, A vector of another length than configured. Vectors of different sizes can't be…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, langchain_core_embeddings, Clock (+30 more)

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - "interviews_schema.py"
Cohesion: 0.03
Nodes (139): alias, AnswerControllerDep, ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, PageParams, NamedTuple, HistorySortColumn, InterviewMode (+131 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Implementation Plan: C2 — Custom Interviewer page"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: C2 — Custom Interviewer page, Implementation Steps, Overview, Plan Review (+4 more)

### Community 341 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+5 more)

### Community 344 - "Implementation: Langfuse Tracing"
Cohesion: 0.15
Nodes (12): Baseline Failures, Commit message suggestion, Completed Steps, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+4 more)

### Community 347 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.14
Nodes (16): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+8 more)

### Community 348 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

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
Cohesion: 0.04
Nodes (46): 9. Go deeper / Still open, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Goals and edge cases (stand-in for the spec), Implementation Plan: Three New Interview Roles (designer, qa, devops), Implementation Steps, Overview (+38 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "GoogleEmbedder"
Cohesion: 0.03
Nodes (82): Embedder, EmbeddingResult, BaseModel, Protocol, GoogleEmbedder, Any, Response, The top-k eligible notes for one query vector that clear the threshold, most… (+74 more)

### Community 368 - "._run"
Cohesion: 0.29
Nodes (9): _Claim, _Interview, _Outcome, Any, NamedTuple, Too little to assess (the code's pre-check, or the model's flag): final, with…, The interview as plain values, read before the claim's commit expires the…, How a generation ended, for the trace (metadata only). (+1 more)

### Community 369 - "Feature: C1 — Custom interviews in the backend"
Cohesion: 0.17
Nodes (11): Acceptance Criteria, Constraints, Edge Cases, Feature: C1 — Custom interviews in the backend, Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 370 - "Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Edge Cases, Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Goal, Non-Functional, Out of Scope, Problem (+3 more)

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
Cohesion: 0.10
Nodes (32): CaseKind, StrEnum, The run's averages, as the console prints them: an errored case counts as a…, retrieval_run_scores(), Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?) (+24 more)

### Community 380 - "Learn: Turn-taking and timing in a live voice interview (U8c1)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Turn-taking and timing in a live voice interview (U8c1)

### Community 381 - "test_get_interview.py"
Cohesion: 0.12
Nodes (8): Findings, fixture, parametrize, An owner with one started 3-question interview; returns (owner, POST response…, started(), test_detail_returns_the_minutes_or_null(), test_interview_routes_document_error_responses(), test_minutes_are_listed_and_a_count_interview_has_none()

### Community 382 - "Feature: Start an Interview (backend)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Edge Cases, Feature: Start an Interview (backend), Goal, Non-Functional, Out of Scope, Problem (+3 more)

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
Cohesion: 0.07
Nodes (38): BuiltContext, ContextReport, _log(), NamedTuple, ScoreResult, _Attempts, CallUsage, FeedbackGenerator (+30 more)

### Community 387 - "setup_logging"
Cohesion: 0.05
Nodes (37): _formatter(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler, Affected Files & Patterns (+29 more)

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 390 - "AF2 (rubric v2 and follow-up gaps per type) vs. the baselines"
Cohesion: 0.22
Nodes (7): AF2 (rubric v2 and follow-up gaps per type) vs. the baselines, Case sets, Failures, How the runs were made, Per-call token change, Scores, What this shows

### Community 391 - "5. What can go wrong"
Cohesion: 0.31
Nodes (11): load_format_parts_cases(), Path, 5. What can go wrong, raw_cases(), test_a_kind_that_contradicts_its_labels_fails_naming_the_case(), test_a_label_for_a_part_the_type_does_not_have_fails_naming_the_case(), test_a_missing_required_label_fails_naming_the_case(), test_a_set_with_five_cases_of_one_type_fails() (+3 more)

### Community 392 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 393 - "QuestionCategory"
Cohesion: 0.07
Nodes (59): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, _check_question(), HeaderSplit, InterviewerReply (+51 more)

### Community 394 - "sqlalchemy"
Cohesion: 0.03
Nodes (44): Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), Base, health_check(), main(), Print stored LLM usage per interview: tokens per question position and per… (+36 more)

### Community 395 - "SafeFetcher"
Cohesion: 0.06
Nodes (32): _decode(), FetchedPage, FetchError, is_public_address(), BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach… (+24 more)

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
Cohesion: 0.15
Nodes (12): AF1 baselines (question types, v17-v19), AF2 baselines (rubric v2, follow-up gaps per type), Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps) (+4 more)

### Community 400 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.09
Nodes (22): Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., SttSettings, TtsSettings, 6. Try it yourself, Baseline Failures, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module), Completed Steps (+14 more)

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

### Community 406 - "quote_problem"
Cohesion: 0.27
Nodes (10): normalized_quote_text(), quote_problem(), Case and whitespace don't make a quote different; anything else (words,…, Why a quote can't be shown to the candidate (`quote_length` or…, Changes Made, test_a_quote_from_the_answer_passes_whatever_its_case_and_spacing(), test_a_quote_may_come_from_any_of_the_answers(), test_a_quote_not_in_the_answer_fails_with_quote_not_found() (+2 more)

### Community 407 - "Feature: C3 — Feedback on custom interviews"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: C3 — Feedback on custom interviews, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 410 - "follow_up_decision_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 411 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 412 - "Feature: C2 — Custom Interviewer page"
Cohesion: 0.18
Nodes (10): Blockers, Constraints, Edge Cases, Feature: C2 — Custom Interviewer page, Goal, Out of Scope, Problem, Project Conventions (+2 more)

### Community 413 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 414 - "Implementation Plan: Interview Room (backend)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: Interview Room (backend), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 415 - "interviews_agent_main.py"
Cohesion: 0.03
Nodes (91): AgentServer, AgentSession, AgentSessionUsage, attach_events(), on_close(), on_error(), on_participant_left(), spawn() (+83 more)

### Community 416 - "Role"
Cohesion: 0.20
Nodes (23): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, BaseModel, Role (+15 more)

### Community 417 - "llm"
Cohesion: 0.04
Nodes (87): complete_chat(), complete_structured(), Any, ChatModel, Runnable, T, TraceLabels, `prompt | model.with_structured_output(schema)` (Gemini's native JSON schema).… (+79 more)

### Community 418 - "build_usage_report"
Cohesion: 0.35
Nodes (11): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums(), test_no_percentiles_without_llm_turns() (+3 more)

### Community 419 - "test_keyterms.py"
Cohesion: 0.47
Nodes (5): parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text()

### Community 421 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 422 - "7. What surprised me / measurements"
Cohesion: 0.33
Nodes (6): 7. What surprised me / measurements, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04), Eval log, Fresh sheet (step 8): A vs P, ranked by the maintainer (2026-12-03), test_the_shipped_counts_turn_the_notes_off_wherever_the_interview_has_a_job_description_or_a_resume()

### Community 423 - "hints_of"
Cohesion: 0.29
Nodes (11): hints_of(), mentions(), The hints on one case's result in Langfuse., test_a_cut_off_reply_hints_at_max_tokens_before_quality(), test_a_provider_error_hints_that_it_is_not_a_quality_problem(), down(), test_a_reply_that_does_not_parse_hints_at_the_format(), test_a_right_action_with_a_different_gap_hints_at_an_ambiguous_label() (+3 more)

### Community 424 - "Learn: one room UI for Join now and Join live"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 425 - "_RoutedChatModel"
Cohesion: 0.25
Nodes (7): Plan Review, Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat()

### Community 426 - "7. What surprised me"
Cohesion: 0.50
Nodes (4): 7. What surprised me, Eval log (AI features only), _llm_by_default(), There is no LLM-off mode: every interviews test has the scripted LLM, which…

### Community 427 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 428 - "Feature: U8b1 — Live token route"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+6 more)

### Community 429 - "ContextManager"
Cohesion: 0.03
Nodes (87): ContextManager, Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, Task, build_context_manager(), FeedbackScore (+79 more)

### Community 431 - "question_count_for_minutes"
Cohesion: 0.27
Nodes (8): question_count_for_minutes(), Main questions that fit `minutes` at `rate` minutes each (a main question and…, Deviations from Plan, test_an_item_has_only_the_table_fields(), parametrize, test_count_has_a_floor_of_one(), test_count_is_capped_at_the_maximum(), test_default_rate_maps_minutes_to_main_questions()

### Community 432 - "JobRole"
Cohesion: 0.06
Nodes (83): prompt_registry(), The app's registry, loaded once per process., InterviewType, JobRole, Level, ExtraSetupFields, Gap, The startup prompt check: the registry is consistent, and every routed… (+75 more)

### Community 433 - "Slices in detail"
Cohesion: 0.13
Nodes (14): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, Slices in detail, U0: Baselines (+6 more)

### Community 434 - "FakeSynthesizer"
Cohesion: 0.12
Nodes (11): BaseModel, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip., SynthesisResult, FakeSynthesizer, Scripted clips (bytes, a full result, or an error), one per call; records each…, The text-to-speech seam of a test: a scripted synthesizer and a fresh per-test…, LiveKit refuses to send the agent. (+3 more)

### Community 435 - "Learn: the Custom Interviewer page (C2)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 436 - "pagination.py"
Cohesion: 0.11
Nodes (18): Page, page_params(), BaseModel, Query, Offset pagination shared by every list endpoint, so clients see one query…, UsersController, get_controller(), get_service() (+10 more)

### Community 437 - "run_main"
Cohesion: 0.27
Nodes (10): perfect_model(), perfect_reply(), The reply of a model that agrees with every label, quoting the start of the…, run_main(), test_a_failed_case_is_printed_with_the_part_that_disagrees(), test_a_model_that_keeps_failing_gives_errored_cases_and_a_failed_run(), test_main_posts_one_run_per_repeat_with_case_and_run_scores(), test_main_prints_each_repeats_summary_and_the_verdict() (+2 more)

### Community 438 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 439 - "app_logs"
Cohesion: 0.04
Nodes (40): Baseline Failures, Deviations from Plan, Implementation: Error Handling, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+32 more)

### Community 440 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 441 - "Learn: custom interviews in the backend (C1)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: custom interviews in the backend (C1)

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

### Community 448 - "FakeLangfuse"
Cohesion: 0.04
Nodes (42): Blockers & Resolutions, Implementation Plan: C3 — Feedback on custom interviews, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+34 more)

### Community 449 - "format_parts_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 450 - "Learn: time-based interviews (T1)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: time-based interviews (T1)

### Community 451 - "test_evals.py"
Cohesion: 0.12
Nodes (34): load_cases(), Path, console_number(), long_case(), reply(), run_case(), run_stream_case(), stream_cases() (+26 more)

### Community 452 - "Learn: a ticket into one LiveKit room (U8b1 live token route)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: a ticket into one LiveKit room (U8b1 live token route)

### Community 453 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

### Community 454 - "test_type_prompts.py"
Cohesion: 0.39
Nodes (8): parametrize, The six AF1 interviewer prompts: one shared type-rules section each, and the…, section(), test_a_new_version_is_its_base_plus_the_type_section_and_nothing_else(), test_all_six_carry_the_same_section_and_name_the_five_types_and_the_app_decides(), test_each_live_interviewer_route_sends_its_af1_version(), test_round_two_changes_only_the_type_section(), test_the_section_draws_the_lines_the_round_one_eval_found_crossed()

### Community 455 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+5 more)

### Community 456 - "test_format_parts_context.py"
Cohesion: 0.39
Nodes (7): Check results, build(), parametrize, test_a_fake_closing_tag_in_the_answer_is_neutralized(), test_a_pinned_version_is_the_one_sent(), test_the_question_and_the_answer_are_sent_as_fenced_data_after_the_instructions(), test_the_system_prompt_lists_the_parts_of_the_questions_type_and_no_other()

### Community 457 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 458 - "custom"
Cohesion: 0.25
Nodes (8): Blockers, 2. What it is, Functional, Non-Functional, Requirements, Completed Steps, custom(), An owner with a started custom interview of three questions, as (owner, start…

### Community 459 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.25
Nodes (8): Baseline Failures, Known Issues, Test Results, Baseline Failures, Baseline Failures, Baseline Failures, result(), test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only()

### Community 460 - "fakes_chat.py"
Cohesion: 0.11
Nodes (21): langchain_core_messages, langchain_core_output_parsers, langchain_core_outputs, operator, A LangChain chat model for tests (spec FR6): scripted replies or errors, every…, A chat model served by old-style `FakeProvider`s, for tests while U3b1 moves…, parametrize, stored_session() (+13 more)

### Community 461 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 462 - "compute_overall"
Cohesion: 0.47
Nodes (6): compute_overall(), The mean of every criterion score of every main question, rounded half up to…, 6. Try it yourself, score(), test_the_overall_is_the_mean_of_every_criterion_score(), test_the_overall_rounds_half_up_to_one_decimal()

### Community 463 - "Round 1 (prompts v14-v16)"
Cohesion: 0.14
Nodes (12): AF1 (question types and the planned mix) vs. the baselines, Failures, Left to do, Left to do, Round 1 (prompts v14-v16), Round 2 (prompts v17-v19, sharper type definitions), Scores, Scores (+4 more)

### Community 464 - "10. Prompts in depth"
Cohesion: 0.33
Nodes (6): 10.1 The prompt files: `prompts/*.md` (at `app/prompts/`), 10.2 The registry: `prompts/prompt_registry.json`, 10.4 The template: `ai/prompts/prompts_template.py`, 10.7 Defences built into the prompt path, 10.8 How to add or change a prompt (the project's rule), 10. Prompts in depth

### Community 465 - "experiments"
Cohesion: 0.33
Nodes (6): case(), experiments(), fixture, A write or stream run writes AF1's type sheets next to `--sheet` (default…, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…, type_sheet_dir()

### Community 466 - "main"
Cohesion: 0.40
Nodes (5): lines_since(), main(), JSON log lines stamped at or after `since` (ISO text compares in time order). A…, test_since_keeps_only_the_stamped_lines_at_or_after_the_time(), test_the_command_reads_the_log_files_and_prints_the_summary()

### Community 467 - "test_the_streamed_outcome_equals_the_json_turns"
Cohesion: 0.50
Nodes (4): follow_up_json(), parametrize, test_the_streamed_outcome_equals_the_json_turns(), script()

### Community 468 - "C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline"
Cohesion: 0.29
Nodes (6): C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline, Decision, Failures, Scores, The new cases, What this shows

### Community 469 - "Learn: counting barge-in (a candidate cutting a question short)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 470 - "test_rubric_v2.py"
Cohesion: 0.09
Nodes (39): LevelGroup, Reactions are warmer for people early in their career and briefer for…, The v2 feedback rubric file (AF2): the criteria of each question type, with…, TypedRubric, load_typed_rubric(), Read and validate the per-type feedback rubric (AF2); a bad one fails loudly at…, The anchors of the criteria these question types are scored on, with this level…, render_typed_rubric() (+31 more)

### Community 471 - "feedback_score_v3.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 472 - "feedback_write_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 473 - "Implementation Plan: AF1 — Question types and the planned mix"
Cohesion: 0.17
Nodes (11): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AF1 — Question types and the planned mix, Overview, Plan Review, Project Rules Applied, Skills Consulted (+3 more)

### Community 474 - "Settings"
Cohesion: 0.07
Nodes (32): App, database and auth settings. Every other group lives with its owner: the AI…, Settings, 1. Why it exists, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Settings refactor (grouped, owned by their users) (+24 more)

### Community 475 - "tracing_tracer.py"
Cohesion: 0.09
Nodes (11): Langfuse tracing: nothing outside `ai/` imports the SDK. `Tracer` is the one…, _model(), AIMessageChunk, Opt-in spike (U3b1 FR1): how the real Gemini chat model streams through…, _stream(), test_stream_usage_and_finish_reason_match_a_blocking_call(), test_tiny_timeout_fails_before_the_first_chunk(), test_whether_the_timeout_bounds_the_whole_stream() (+3 more)

### Community 476 - "Implementation Plan: AF2 — Rubric v2 and follow-up gaps per type"
Cohesion: 0.08
Nodes (23): model_validator, Self, The feedback rubric file: ground truth for every score, versioned like a prompt., Rubric, load_rubric(), Path, Read and validate a feedback rubric file; a bad one fails loudly at startup., The anchors of the criteria this interview can be scored on, with this level… (+15 more)

### Community 477 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 478 - "_Usage"
Cohesion: 0.67
Nodes (3): The four usage fields of FeedbackCaseResult, so `**_usage(...)` is checked…, _Usage, TypedDict

### Community 479 - "CandidateProfile"
Cohesion: 0.17
Nodes (20): CandidateProfile, The candidate profile: what a résumé becomes, what is stored, and what the API…, The multipart upload: exactly one part, `file`. Extra form fields are refused., ResumeUploadIn, ExpectedProfile, _key(), ProfileScore, BaseModel (+12 more)

### Community 480 - "started"
Cohesion: 0.67
Nodes (3): fixture, An owner with a started interview of 3 questions: (owner, created response…, started()

### Community 483 - "test_interview_report_formats.py"
Cohesion: 0.11
Nodes (26): log_llm_call(), Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied (+18 more)

### Community 486 - "Implementation Plan: T1 — Time-based interviews"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: T1 — Time-based interviews, Overview, Plan Review, Project Rules Applied, Ready to Implement (+4 more)

### Community 488 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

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

### Community 507 - "ReplyAttempts"
Cohesion: 0.14
Nodes (17): Iterate to get `(attempt, seconds_left)` for each reply attempt that may start.…, ReplyAttempts, An extra set of runs (not used for the verdict), Failures, Scores, Still to do, U2 (tenacity) vs. the U0 baseline, clock_of() (+9 more)

### Community 516 - "sortable"
Cohesion: 0.40
Nodes (5): fixture, Five sessions stored directly (oldest first), with values that sort differently…, One interview of each status, started in this order: completed, then abandoned,…, sortable(), three_statuses()

## Knowledge Gaps
- **2290 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+2285 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4529 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **66 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `interviews_feedback_turn.py`, `InterviewerInputs`, `test_answer_llm.py`, `User`, `FakeEmbedder`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `QuestionCategory`, `typing`, `Completed Steps`, `test_speech_contracts.py`, `interviews_evals.py`, `InterviewQuestion`, `to_llm_error`, `llm`, `FakeChatModel`, `interviews_format_parts_evals.py`, `fakes_clients.py`, `Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)`, `RetryPolicy`, `test_speech.py`, `ChatMessage`, `FakeSynthesizer`, `test_prompt_store_context.py`, `test_rag_evals.py`, `require_permissions`, `LLMTimeoutError`, `FakeProvider`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `test_retry_budget.py`, `Cuewise BE — Project Instructions`, `tracing_tracer.py`, `test_knowledge_ingest.py`, `test_interview_report_formats.py`, `FakeTranscriber`, `Feature: Langfuse Tracing`, `GoogleEmbedder`, `interviews_rag_evals.py`, `test_stream_answer.py`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **Why does `Tracer` connect `Tracer` to `test_langchain_behaviour.py`, `interviews_feedback_turn.py`, `InterviewerInputs`, `FakeEmbedder`, `test_ranking_verdict.py`, `run_generation`, `test_summary_evals.py`, `typing`, `Completed Steps`, `test_decide.py`, `LLMError`, `test_write.py`, `profile_dependencies.py`, `5. What can go wrong`, `test_feedback_endpoint.py`, `interviews_evals.py`, `InterviewQuestion`, `llm`, `FakeChatModel`, `interviews_format_parts_evals.py`, `test_live_turn_service.py`, `ChatMessage`, `Any`, `run_main`, `test_prompt_store_context.py`, `test_prompt_sync.py`, `AiSettings`, `test_feedback_turn.py`, `prompts_sync.py`, `FakeLangfuse`, `test_generation_eval.py`, `Feature: Langfuse experiments for the interviews evals`, `test_evals.py`, `PromptStore`, `test_format_parts_evals.py`, `LLMTimeoutError`, `test_feedback_evals.py`, `interviews_feedback_service.py`, `interviews_schema.py`, `experiments`, `decision`, `main.py`, `FakeProvider`, `Implementation: Langfuse Tracing`, `test_prompt_store.py`, `tracing_tracer.py`, `run_cases`, `GoogleEmbedder`, `interviews_rag_evals.py`, `test_retrieval_eval.py`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Why does `User` connect `User` to `InterviewQuestion`, `require_permissions`, `uuid`, `test_create_interview.py`, `sqlalchemy`, `typing`, `auth_header`, `UUIDPrimaryKeyMixin`, `interviews_feedback_service.py`, `interviews_schema.py`, `pagination.py`, `profile_dependencies.py`, `interviews_answer_controller.py`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Are the 35 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `Implementation Steps`) actually correct?**
  _`FakeChatModel` has 35 INFERRED edges - model-reasoned connections that need verification._
- **Are the 59 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 59 INFERRED edges - model-reasoned connections that need verification._
- **Are the 66 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 66 INFERRED edges - model-reasoned connections that need verification._
- **Are the 98 inferred relationships involving `JobRole` (e.g. with `FeedbackScoreInputs` and `FeedbackWriteInputs`) actually correct?**
  _`JobRole` has 98 INFERRED edges - model-reasoned connections that need verification._
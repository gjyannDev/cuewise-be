# Graph Report - cuewise-be  (2026-11-29)

## Corpus Check
- 590 files · ~553,379 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 4, .example 1, .ini 1)

## Summary
- 8056 nodes · 22834 edges · 362 communities (299 shown, 63 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 4550 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `75f4ebdb`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- test_tracing.py
- test_interview_report.py
- test_interview_report_formats.py
- Role
- TurnContext
- test_job_url_utils.py
- test_speech_contracts.py
- test_summary_evals.py
- test_settings_base.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- FeedbackSettings
- test_deepgram.py
- PageParams
- Settings
- test_safe_fetch.py
- test_knowledge_ingest.py
- Implementation: Prompt Registry
- cuewise-be
- interviews_voice_service.py
- profile_resume_files.py
- test_feedback_endpoint.py
- _LostClaim
- LLMResult
- FakeChatModel
- run_generation
- Feature: Context Management for the Interview LLM Calls
- test_chat.py
- .record_turn
- Tracer
- test_profile_eval_metrics.py
- complete_chat
- interviews_knowledge_utils.py
- test_layers.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_chat_contract.py
- User
- llm
- test_transcribe.py
- test_config.py
- test_profile_read_resume.py
- interviews_job_url_service.py
- test_request_context.py
- test_context_strategies.py
- tests/conftest.py
- test_create_interview.py
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- interviews_rag_evals.py
- decode_token
- test_tracing_routes.py
- interviews_answer_service.py
- Rules
- prompts_sync.py
- Learn: A prompt registry with Langfuse Prompt Management (U4)
- FakeEmbedder
- test_feedback_contract.py
- test_profile_routes.py
- load_registry
- LLMError
- failed
- interviews_job_url_utils.py
- interviews_schema.py
- exception_handlers.py
- interviews_feedback_evals.py
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- CandidateProfile
- scrub_contacts
- Langfuse
- interviews_report_render.py
- typing
- FakeClient
- Embedder
- ProviderChatModel
- test_chat_stream.py
- How to evaluate an AI feature: from the command to the fix
- EmbeddingKind
- test_answer_stream.py
- test_evals.py
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- interviews_evals.py
- test_turn_unavailable.py
- Langfuse Observability
- ._next
- 5. What can go wrong
- RateLimiter
- get_logger
- parse_profile_reply
- test_answer_llm.py
- Implementation: U4 Prompt Registry
- Implementation: Context Management for the Interview LLM Calls
- Implementation Plan: Langfuse Tracing
- score
- prompt_registry
- test_feedback_evals.py
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- interviews_retrieve.py
- Completed Steps
- Feature: Langfuse Tracing
- Langfuse
- Learn: Résumé-aware interview (Slice 8d)
- merge_note_rankings
- Feature: AI module restructure (`app/ai/` by capability)
- The fundamentals
- Langfuse Implementation Notes
- test_guards.py
- profile_reply.py
- case
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- test_generation_eval.py
- Implementation: U1 structlog (structured JSON logs)
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- ReplyAttempts
- Langfuse Dataset Construction
- Langfuse v4 project migration
- ErrorResponse
- Implementation: Interview History List (backend)
- Judge Calibration
- profile_resume_utils.py
- build_usage_report
- Blind ranking
- Langfuse CI/CD
- Prompt Engineering
- Implementation Plan: Job URL (Slice 8b)
- Langfuse Implementation Notes
- InterviewSession
- test_follow_ups.py
- check_prompts
- FeedbackEvalCase
- Langfuse v4 project migration
- Judge Calibration
- setup_logging
- Langfuse CI/CD
- Prompt Engineering
- Project
- .acall
- Implementation: Agentic Workflow v2
- Implementation: Job URL (Slice 8b)
- test_start_reference_notes.py
- Role
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- decision
- U3a (LangChain foundation) vs. the baselines
- audio_container
- interviews_knowledge_ingest.py
- hint_for
- test_start_with_profile.py
- test_prompt_sync.py
- Implementation: LLM as the Interviewer (it asks the questions)
- KnowledgeRepository
- llm_contract.py
- FeedbackCaseResult
- Implementation Plan: Context Management for the Interview LLM Calls
- Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- Implementation: Split interviews_dependencies.py by responsibility
- run
- Implementation: Three New Interview Roles (designer, qa, devops)
- summarize_job_description
- Implementation: Follow-up Questions (decide / write split)
- Implementation: Langfuse experiments for the interviews evals
- test_answer_with_profile.py
- Feature: Interview History List (backend)
- Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)
- InterviewQuestion
- Implementation Plan: Follow-up Questions (decide / write split)
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- Platform and DevOps practice
- Implementation Plan: Three New Interview Roles (designer, qa, devops)
- stream_chat
- Implementation Steps
- users_utils.py
- test_reply_contract.py
- test_reference_note_context.py
- Implementation: Résumé-aware interview (Slice 8d)
- Implementation Plan: Interview Room (backend)
- LLMBadResponseError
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
- types.py
- Communication and priorities
- Engineering habits
- Senior judgement
- Implementation: U3a LangChain foundation + first chains
- Design fundamentals
- DevOps fundamentals
- Test strategy and quality leadership
- Quality assurance basics
- Writing a knowledge-base note (guide)
- pytest
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- Cuewise BE — Project Instructions
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Feature: U1 structlog (structured JSON logs)
- FakeSynthesizer
- test_transcript.py
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- RetryPolicy
- test_tracing_lifespan.py
- Implementation Plan: Split interviews_dependencies.py by responsibility
- Feature: Job URL (Slice 8b)
- .stream
- test_answer_interview.py
- interviews_constants.py
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- hints_of
- feedback_score_v1.md
- Learn: Adding interview roles (designer, qa, devops)
- feedback_score_v2.md
- Web
- request_log_context
- feedback_write_v1.md
- follow_up_decision_v1.md
- errors.py
- Learn: Splitting the interviews dependency wiring
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- Implementation: Start an Interview (backend)
- test_ai_config.py
- Learn: Agentic workflow patterns (reflection, tool use, bounded autonomy)
- Implementation Plan: Agentic Workflow v2
- interviewer_v2.md
- interviewer_v3.md
- build_embedder
- Langfuse Observability
- interviewer_v4.md
- Learn: Knowledge-base RAG for the question writer (Slice 8a)
- interviewer_v5.md
- test_job_description_summary.py
- _RoutedChatModel
- Implementation Plan: U4 Prompt Registry
- main
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- test_get_interview.py
- Slices in detail
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- Implementation: Settings refactor (grouped, owned by their users)
- interviewer_v7_json.md
- TranscriptionResult
- interviewer_v8.md
- interviewer_v8_json.md
- ReadableRenderer
- QuestionCategory
- test_prompt_store_context.py
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- test_eval_runs.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- Learn: Résumé upload and the candidate profile (Slice 8c)
- test_reaction_pick.py
- Feature: LLM as the Interviewer (it asks the questions)
- Learn: structured logging with structlog (U1)
- 4. How it works
- ._covers_every_criterion
- RecordingClient
- test_me.py
- score_json
- Step 2: Event contract
- LLMTimeoutError
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- Implementation: AI module restructure
- SlowFake
- test_keyterms.py
- experiments
- Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)
- U3c (provider chain, question bank removed, old layer deleted) vs. the baseline
- Slices in detail
- _raise_location
- GoogleEmbedder
- SafeFetcher
- test_log_context.py
- interviews_feedback_dependencies.py
- lf
- _reset_request_id

## God Nodes (most connected - your core abstractions)
1. `Tracer` - 182 edges
2. `FakeChatModel` - 176 edges
3. `LLMError` - 142 edges
4. `FakeProvider` - 141 edges
5. `User` - 131 edges
6. `LLMResult` - 125 edges
7. `JobRole` - 115 edges
8. `LLMServerError` - 105 edges
9. `Level` - 100 edges
10. `InterviewQuestion` - 98 edges

## Surprising Connections (you probably didn't know these)
- `Edge Cases` --references--> `get_chat_model()`  [INFERRED]
  docs/features/ai-module-restructure/spec.md → app/ai/ai_dependencies.py
- `6. Try it yourself` --references--> `get_tracer()`  [INFERRED]
  docs/features/split-interviews-dependencies/learnings.md → app/ai/ai_dependencies.py
- `Constraints` --references--> `run_name()`  [INFERRED]
  docs/features/langfuse-experiments/spec.md → app/ai/evals/evals_runs.py
- `10. Adding an eval for a new AI feature` --references--> `run_cases()`  [INFERRED]
  docs/evaluation-guide.md → app/ai/evals/evals_runs.py
- `Problem` --references--> `run_cases()`  [INFERRED]
  docs/features/ai-module-restructure/spec.md → app/ai/evals/evals_runs.py

## Import Cycles
- None detected.

## Communities (362 total, 63 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.08
Nodes (43): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, langchain_google_genai, chunks(), _Flaky, _gemini() (+35 more)

### Community 1 - "LLMServerError"
Cohesion: 0.11
Nodes (52): anyio_lowlevel, LLMRateLimitError, LLMServerError, 5xx or a dropped connection: the provider's side failed., raise_for_status(), Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is…, 7. What surprised me, Eval log (+44 more)

### Community 2 - "test_tracing.py"
Cohesion: 0.04
Nodes (30): 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Eval log (AI features only), Learn: Prompt registry (one place for prompt versions and routing), client() (+22 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.11
Nodes (64): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http() (+56 more)

### Community 4 - "test_interview_report_formats.py"
Cohesion: 0.22
Nodes (15): log_retrieval(), log_stream_summary(), Which reference notes an interview got at start: mode, count, scores, how many…, How a streamed turn felt and ended: time to the first event and to the first…, structlog, _call(), _context_build(), emit_golden_interview() (+7 more)

### Community 5 - "Role"
Cohesion: 0.06
Nodes (52): ConflictError, InvalidCredentialsError, hash_password(), verify_password(), StrEnum, Role, AuthController, Request -> service call, domain result -> response schema. (+44 more)

### Community 6 - "TurnContext"
Cohesion: 0.07
Nodes (35): QuestionNotCurrentError, _elapsed_ms(), AnswerEvent, NamedTuple, False when the session's questions were all stored up front (older sessions):…, For a turn that doesn't use the interviewer: a stored next question never…, The predefined acknowledgement for moving on (or completing). The id is set…, Turn the outcome into rows and save the whole turn in one commit. `reaction` is… (+27 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (41): extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, How many different job-ad terms the text contains; repeats count once., At most `limit` characters, cut at the last whitespace so no word is split;… (+33 more)

### Community 8 - "test_speech_contracts.py"
Cohesion: 0.05
Nodes (58): _google_chat_model(), BaseChatModel, Attempted, What one call returned, plus how many attempts and how long it took (for the…, _DeepgramAdapter, T, What the Deepgram speech-to-text and text-to-speech adapters share.…, What both Deepgram adapters share: one authenticated client, the retry policy… (+50 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (49): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+41 more)

### Community 10 - "test_settings_base.py"
Cohesion: 0.07
Nodes (56): LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., check_env_file(), env_names(), load_subgroups(), Any (+48 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (36): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+28 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "FeedbackSettings"
Cohesion: 0.29
Nodes (12): FeedbackSettings, End-of-interview feedback: a score call, then a write call, under one budget…, env(), fixture, MonkeyPatch, parametrize, Path, test_a_value_out_of_bounds_refuses_to_start() (+4 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.09
Nodes (41): anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+33 more)

### Community 16 - "PageParams"
Cohesion: 0.07
Nodes (35): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, UsersController (+27 more)

### Community 17 - "Settings"
Cohesion: 0.07
Nodes (34): App, database and auth settings. Every other group lives with its owner: the AI…, Settings, InterviewerUnavailableError, Every LLM provider failed (or the reply was unusable) before a question could…, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions (+26 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.12
Nodes (42): Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request, Response (+34 more)

### Community 19 - "test_knowledge_ingest.py"
Cohesion: 0.14
Nodes (34): _embed(), ingest_corpus(), IngestCounts, IngestError, Exception, NamedTuple, Ingestion: turn the validated note chunks into stored rows with their…, Ingestion stopped; the message names the chunk (or the setting) and the reason,… (+26 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 26 - "interviews_voice_service.py"
Cohesion: 0.10
Nodes (23): attempt(), NotFoundError, SessionNotInProgressError, Response, UUID, The interview voice adapter, HTTP side: request -> VoiceService, domain result…, The clip with the media type the synthesizer reported, never a hardcoded one.…, VoiceController (+15 more)

### Community 27 - "profile_resume_files.py"
Cohesion: 0.10
Nodes (34): build_file(), The case as the file a candidate would upload. Hidden lines are white (PDF) or…, _content(), _escape(), _fill(), Image, make_pdf(), plain_zip() (+26 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.15
Nodes (42): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, 5. What can go wrong, interview(), post(), parametrize (+34 more)

### Community 29 - "_LostClaim"
Cohesion: 0.67
Nodes (3): _LostClaim, Exception, Another request took the row over while this one ran: this one's writes are…

### Community 30 - "LLMResult"
Cohesion: 0.06
Nodes (92): LLMResult, decide(), ChatModel, UUID, The decide step of an answer turn: the model suggests following up or moving…, At most two attempts within the decide cap; any failure means "next_question"…, The job-description summary (made once at interview start), on the LangChain…, ChatModel (+84 more)

### Community 31 - "FakeChatModel"
Cohesion: 0.10
Nodes (42): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, BaseCallbackHandler, FakeChatModel, BaseChatModel, Pops one scripted reply per call: text (wrapped by `fake_reply`), a ready…, call_lines(), reply() (+34 more)

### Community 32 - "run_generation"
Cohesion: 0.05
Nodes (83): final_line(), wait(), The console's last line: which Langfuse runs to open, or why nothing was…, ExperimentRun, NamedTuple, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,…, Run `task` once per item as one Langfuse experiment run (a dataset run the UI… (+75 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "test_chat.py"
Cohesion: 0.08
Nodes (58): NamedTuple, A structured call's outcome: the parsed object, or None with `error` saying why…, Structured, 5. What can go wrong, 5. What can go wrong, call(), chain(), anyio (+50 more)

### Community 35 - ".record_turn"
Cohesion: 0.05
Nodes (44): Save one whole turn in one commit: advance the session, the answer, the…, done(), Baseline Failures, Changes Made, Deviations from Plan, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions (+36 more)

### Community 36 - "Tracer"
Cohesion: 0.02
Nodes (88): AbstractContextManager, Generation, Any, TraceLabels, The stream was closed before it finished (client left, or the turn's deadline…, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the… (+80 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.06
Nodes (62): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+54 more)

### Community 38 - "complete_chat"
Cohesion: 0.09
Nodes (30): complete_chat(), complete_structured(), Any, ChatModel, Runnable, T, TraceLabels, `prompt | model.with_structured_output(schema)` (Gemini's native JSON schema).… (+22 more)

### Community 39 - "interviews_knowledge_utils.py"
Cohesion: 0.07
Nodes (54): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, _hash(), _listed(), load_corpus() (+46 more)

### Community 40 - "test_layers.py"
Cohesion: 0.08
Nodes (48): ast, 5. What can go wrong, 6. Try it yourself, Skills Consulted During Implementation, 5. What can go wrong, Known Issues, Layer test and the note parser (step 7), Review (+40 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_chat_contract.py"
Cohesion: 0.09
Nodes (33): GoogleSettings, Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones…, Build, StreamOutcome, _collect(), _fake_stream(), _gemini() (+25 more)

### Community 44 - "User"
Cohesion: 0.07
Nodes (67): alias, AnswerControllerDep, ForbiddenError, Permission, permissions_for(), The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., get_current_user(), Route guard: the caller's DB role must be one of `roles`. Use for coarse gates… (+59 more)

### Community 45 - "llm"
Cohesion: 0.08
Nodes (31): Acceptance Criteria, Functional, Non-Functional, Requirements, Blockers & Resolutions, Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted, Overview, Project Rules Applied (+23 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.08
Nodes (30): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links (+22 more)

### Community 48 - "test_profile_read_resume.py"
Cohesion: 0.14
Nodes (35): make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), Exception, Why a file was refused; `reason` is short and machine-readable (logged, never…, _read_docx(), read_resume(), ResumeRefusal (+27 more)

### Community 49 - "interviews_job_url_service.py"
Cohesion: 0.11
Nodes (33): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError (+25 more)

### Community 50 - "test_request_context.py"
Cohesion: 0.08
Nodes (16): asyncio, 6. Try it yourself, Edge Cases, fastapi_responses, anyio_backend(), _context_app(), plain(), stream() (+8 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.18
Nodes (35): decide(), fu(), full(), inputs(), Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap(), test_a_maximum_interview_stays_under_the_limit_and_beats_full_history_once_it_outgrows_the_window(), max_inputs() (+27 more)

### Community 52 - "tests/conftest.py"
Cohesion: 0.03
Nodes (75): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Error Handling, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+67 more)

### Community 53 - "test_create_interview.py"
Cohesion: 0.17
Nodes (18): parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_different_users_each_keep_their_own_in_progress_session(), test_failure_while_saving_questions_rolls_everything_back() (+10 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.14
Nodes (37): 5. What can go wrong, fail(), error(), import_url(), _post(), long_posting(), page(), paste() (+29 more)

### Community 56 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal, Known limits (+7 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.09
Nodes (55): group_requests(), The events of each request, oldest request first (the id is on every line of…, analyze_interview(), analyze_rollup(), _answer_growth(), _avg(), Bundle, _call_table() (+47 more)

### Community 58 - "interviews_rag_evals.py"
Cohesion: 0.05
Nodes (86): _arm_notes(), ArmSummary, build_sheet(), case_set_problems(), competencies_of(), ExtraSetup, filter_baseline(), _is_short_items() (+78 more)

### Community 59 - "decode_token"
Cohesion: 0.07
Nodes (48): TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, create_token(), decode_token(), Any, UUID (+40 more)

### Community 60 - "test_tracing_routes.py"
Cohesion: 0.14
Nodes (4): fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, traces()

### Community 61 - "interviews_answer_service.py"
Cohesion: 0.10
Nodes (52): ActionKnown, Delta, PhaseChanged, NamedTuple, StrEnum, What one answer turn of the LLM interviewer hands around: its action, its…, What the turn ends with, after the limits: the model can only ask for the first…, The turn's final action, sent only once nothing can change it (a follow-up only… (+44 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.09
Nodes (31): PromptEntry, PromptRegistry, StrEnum, Status, PromptSource, check(), main(), promote() (+23 more)

### Community 64 - "Learn: A prompt registry with Langfuse Prompt Management (U4)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (+2 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.11
Nodes (44): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, competencies(), embedder_for() (+36 more)

### Community 66 - "test_feedback_contract.py"
Cohesion: 0.07
Nodes (52): parse_score_reply(), The score call's closed JSON, checked against the interview it scored. Raises…, Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Failures (+44 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "load_registry"
Cohesion: 0.12
Nodes (30): load_registry(), Path, _read(), hashlib, _entry(), ok(), fixture, The JSON prompt registry: typed lookup and the guards that keep files, hashes,… (+22 more)

### Community 69 - "LLMError"
Cohesion: 0.05
Nodes (40): LLMError, Exception, Base for every provider failure. `retryable` marks faults that may pass on…, EmptyProfileError, Exception, No skills and no roles: not a résumé we can use (refused as unreadable, nothing…, Acceptance Criteria, Blockers (+32 more)

### Community 70 - "failed"
Cohesion: 0.08
Nodes (28): pause_for(), Seconds to wait between cases: what `--pause-seconds` asked for, else the…, Slice 6: Feedback and scoring, Blockers, Constraints, Edge Cases, Feature: Interview Feedback and Scoring (Slice 6), Functional (+20 more)

### Community 71 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 72 - "interviews_schema.py"
Cohesion: 0.05
Nodes (76): current_request_id(), The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent, answer_out(), AnswerController, _error_event(), _event(), _frame() (+68 more)

### Community 73 - "exception_handlers.py"
Cohesion: 0.23
Nodes (19): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, Exception, FastAPI (+11 more)

### Community 74 - "interviews_feedback_evals.py"
Cohesion: 0.03
Nodes (125): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, assess_evidence(), build_threads(), _check_lengths() (+117 more)

### Community 75 - "test_speech.py"
Cohesion: 0.09
Nodes (26): 5. What can go wrong, test_a_transcription_fills_every_result_field(), test_a_vendor_failure_is_an_llm_error_with_its_attempts(), answered(), assert_hidden(), code(), fixture, parametrize (+18 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "CandidateProfile"
Cohesion: 0.07
Nodes (48): Local time, as the Langfuse list shows the run's start: the name and the…, run_stamp(), CandidateProfile, ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple (+40 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.16
Nodes (18): _appears(), keep(), _normalized(), _phone_or_keep(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, The text with email addresses and phone numbers replaced by placeholders;…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, scrub_contacts() (+10 more)

### Community 79 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 80 - "interviews_report_render.py"
Cohesion: 0.14
Nodes (30): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+22 more)

### Community 81 - "typing"
Cohesion: 0.03
Nodes (72): Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), build_prompt_store(), Which text each route sends: Langfuse's, when it matches a registry version of…, Per-user caps on paid speech calls. One limiter instance per process: every…, The speech-to-text contract features code against, separate from the text-only… (+64 more)

### Community 82 - "FakeClient"
Cohesion: 0.09
Nodes (21): The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_with_a_prompt_link_links_its_generation_to_the_prompt(), test_a_call_without_a_link_has_no_prompt_field(), test_a_disabled_tracer_records_nothing(), test_a_failed_call_records_an_error_with_the_error_class(), test_a_langfuse_failure_never_fails_the_call() (+13 more)

### Community 83 - "Embedder"
Cohesion: 0.06
Nodes (29): Embedder, Protocol, 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding, Slice 8: Embeddings and RAG (split into 8a to 8e) (+21 more)

### Community 84 - "ProviderChatModel"
Cohesion: 0.10
Nodes (23): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+15 more)

### Community 85 - "test_chat_stream.py"
Cohesion: 0.13
Nodes (32): 1. Why it exists, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Still open, Learn: the interview calls on LangChain (U3b1), anyio_backend(), _ClosingStreamClient (+24 more)

### Community 86 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.12
Nodes (19): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+11 more)

### Community 87 - "EmbeddingKind"
Cohesion: 0.11
Nodes (35): EmbeddingKind, EmbeddingSizeError, StrEnum, A vector of another length than configured. Vectors of different sizes can't be…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, 6. Try it yourself, langchain_core_embeddings, Clock (+27 more)

### Community 88 - "test_answer_stream.py"
Cohesion: 0.05
Nodes (42): 5. What can go wrong, 6. Try it yourself, Deviations from Plan, FakeStream, NamedTuple, A scripted streamed reply: these chunks (each after `delay` seconds), then…, fixture, AnswerController.stream_answer driven directly, for what a test client can't… (+34 more)

### Community 89 - "test_evals.py"
Cohesion: 0.10
Nodes (57): load_cases(), Path, One run proves little (the same cases scored 5/6, then 6/6): look at the spread…, summarize_runs(), FakeProvider, console_number(), long_case(), main() (+49 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.15
Nodes (30): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+22 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "interviews_evals.py"
Cohesion: 0.05
Nodes (76): anyio_from_thread, ContextManager, ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., Task, _add_usage(), _case_inputs() (+68 more)

### Community 93 - "test_turn_unavailable.py"
Cohesion: 0.26
Nodes (11): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+3 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "._next"
Cohesion: 0.15
Nodes (11): Approaches Considered, FakeChatReply, FakeStreamReply, handler(), AIMessage, Any, BaseMessage, BaseModel (+3 more)

### Community 96 - "5. What can go wrong"
Cohesion: 0.09
Nodes (29): Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, SpeechSettings, SttSettings, TtsSettings, 1. Why it exists, 2. What it is (+21 more)

### Community 97 - "RateLimiter"
Cohesion: 0.07
Nodes (29): RateLimiter, Count one request for `key`: None when allowed, else whole seconds until its…, get_transcription_limiter(), Tests swap in a fresh limiter so counts never leak between them., get_resume_limiter(), limit_resume_uploads(), Depends, ProfileUser (+21 more)

### Community 98 - "get_logger"
Cohesion: 0.15
Nodes (21): BaseTransport, get_logger(), Logger, AsyncBaseTransport, 5. What can go wrong, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on…, test_a_key_that_only_contains_a_sensitive_word_is_kept() (+13 more)

### Community 99 - "parse_profile_reply"
Cohesion: 0.29
Nodes (16): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, parametrize, parse_profile_reply: the model's JSON -> a capped, cleaned CandidateProfile, or…, reply(), test_a_fenced_reply_is_read(), test_a_reply_outside_the_schema_is_invalid(), test_a_reply_that_is_not_one_json_object_is_invalid() (+8 more)

### Community 100 - "test_answer_llm.py"
Cohesion: 0.07
Nodes (29): 2. What it is, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Learning Log (`learnings.md`), Overview, Project Rules Applied (+21 more)

### Community 101 - "Implementation: U4 Prompt Registry"
Cohesion: 0.09
Nodes (19): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log (+11 more)

### Community 102 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 103 - "Implementation Plan: Langfuse Tracing"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 104 - "score"
Cohesion: 0.23
Nodes (13): Uses up the budget on its first call, so a retry would start with less than…, score(), score_json(), SlowFirstCall, test_a_cut_off_reply_is_truncated_even_if_it_parses(), test_a_reply_that_breaks_the_schema_is_retried(), test_a_schema_valid_reply_with_a_made_up_quote_is_rejected_by_the_parser(), test_a_transport_error_is_retried_by_the_call_layer_then_fails() (+5 more)

### Community 105 - "prompt_registry"
Cohesion: 0.08
Nodes (39): prompt_registry(), The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, The app's registry, loaded once per process., enum, functools, test_every_prompt_has_its_own_role_line(), parametrize, test_an_unusable_note_is_rejected_with_a_reason() (+31 more)

### Community 106 - "test_feedback_evals.py"
Cohesion: 0.16
Nodes (19): Grader, main(), Step 8 of the feedback plan: the feedback eval task (`--task feedback`). The…, A fake provider: scores every criterion `value`, quoting the start of each…, _result(), run_main(), scores_on(), test_a_langfuse_outage_does_not_change_the_run() (+11 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.07
Nodes (38): Call, _int(), _json_event(), LogEvent, parse_log(), NamedTuple, Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).… (+30 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+6 more)

### Community 110 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (24): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+16 more)

### Community 111 - "Completed Steps"
Cohesion: 0.13
Nodes (24): One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, Step, log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip (+16 more)

### Community 112 - "Feature: Langfuse Tracing"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Langfuse Tracing, Functional, Goal, Non-Functional (+6 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open, Eval log (+1 more)

### Community 115 - "merge_note_rankings"
Cohesion: 0.13
Nodes (24): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview (+16 more)

### Community 116 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem (+4 more)

### Community 117 - "The fundamentals"
Cohesion: 0.13
Nodes (15): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+7 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_guards.py"
Cohesion: 0.13
Nodes (20): CurrentUserDep, admin_role(), _assert_401(), authenticated(), parametrize, read_and_read_self(), test_bad_tokens_are_token_invalid(), test_expired_token_is_token_expired() (+12 more)

### Community 120 - "profile_reply.py"
Cohesion: 0.14
Nodes (23): NamedTuple, What one summary call gave: the usable summary (None when it can't replace the…, SummaryOutcome, clean_profile(), fit(), ModelProfile, ModelProject, ModelRole (+15 more)

### Community 121 - "case"
Cohesion: 0.17
Nodes (21): feedback_scores_for(), feedback_trace_output(), What came out next to what was wanted: the verdict, the overall against its…, (name, value, comment) per check, plus `valid_reply` and `case_passed`. An…, case(), run_feedback_case(), test_a_case_in_its_band_passes_every_check(), test_a_passing_case_has_no_hints() (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.19
Nodes (21): embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, 15 cases with the kinds the label rules require: most expect API design first;…, run() (+13 more)

### Community 124 - "test_generation_eval.py"
Cohesion: 0.06
Nodes (61): _non_negative_seconds(), _parser(), _positive(), ArgumentParser, load_generation_profiles(), load_profile_eval_data(), parse_arms(), Path (+53 more)

### Community 125 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links (+5 more)

### Community 126 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.13
Nodes (14): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links, Open Questions (+6 more)

### Community 127 - "ReplyAttempts"
Cohesion: 0.14
Nodes (17): Iterate to get `(attempt, seconds_left)` for each reply attempt that may start.…, ReplyAttempts, An extra set of runs (not used for the verdict), Failures, Scores, Still to do, U2 (tenacity) vs. the U0 baseline, clock_of() (+9 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "ErrorResponse"
Cohesion: 0.03
Nodes (64): ErrorResponse, Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Notes (added during /implement) (+56 more)

### Community 131 - "Implementation: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Interview History List (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.11
Nodes (31): _clean(), _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship() (+23 more)

### Community 134 - "build_usage_report"
Cohesion: 0.35
Nodes (11): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums(), test_no_percentiles_without_llm_turns() (+3 more)

### Community 135 - "Blind ranking"
Cohesion: 0.11
Nodes (17): Blind ranking, Setup complete-behavioral-junior, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X, X (+9 more)

### Community 136 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "InterviewSession"
Cohesion: 0.05
Nodes (55): ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, interviewer_inputs(), HistorySortColumn, The history columns GET /interviews sorts by; the values are the response's…, SessionStatus, SortDirection, InterviewSessionChunk (+47 more)

### Community 142 - "test_follow_ups.py"
Cohesion: 0.24
Nodes (18): 5. What can go wrong, answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries() (+10 more)

### Community 143 - "check_prompts"
Cohesion: 0.15
Nodes (27): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 4. How it works (+19 more)

### Community 144 - "FeedbackEvalCase"
Cohesion: 0.13
Nodes (15): check_feedback(), feedback_dataset_items(), FeedbackEvalCase, load_feedback_cases(), Any, model_validator, Path, Self (+7 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "setup_logging"
Cohesion: 0.14
Nodes (14): _formatter(), _json(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler (+6 more)

### Community 148 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "Project"
Cohesion: 0.31
Nodes (15): candidate_profile_block(), The profile fenced as data, like the job description. Summaries and…, Project, _profile(), resume-aware-interview Step 2 (seam S1): the profile as prompt text and as…, test_a_fake_closing_tag_in_free_text_cannot_leave_the_block(), test_full_profile_renders_every_kept_field_in_order(), test_organization_and_period_are_never_sent() (+7 more)

### Community 151 - ".acall"
Cohesion: 0.06
Nodes (31): T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync…, The same rules for an async attempt; waits are awaited, so the event loop stays…, Log why a stamped error ends the call. Public for the stream, whose failure…, once(), 15. Evals, fault check and graph, Baseline Failures, Changes Made (+23 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.14
Nodes (25): embedder(), has_notes(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, retrieval_lines(), session_of(), started() (+17 more)

### Community 156 - "Role"
Cohesion: 0.29
Nodes (15): BaseModel, Role, ground_profile(), The profile with every short item the source text does not contain dropped, and…, profile(), parametrize, ground_profile: short items the model returned must appear in the text it was…, test_a_profile_whose_items_all_appear_is_unchanged() (+7 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.13
Nodes (14): 9. Review gate (user), Baseline Failures, Changes Made, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links, Open Questions (+6 more)

### Community 159 - "decision"
Cohesion: 0.18
Nodes (25): 5. What can go wrong, Deviations from Plan, decision(), labelled_cases(), last_line(), The trace id the fake gives a case in the given repeat's run (write and stream…, The console lines but the last, with the measured latencies blanked., run_decide() (+17 more)

### Community 160 - "U3a (LangChain foundation) vs. the baselines"
Cohesion: 0.40
Nodes (4): Failures, Scores, U3a (LangChain foundation) vs. the baselines, What this shows

### Community 161 - "audio_container"
Cohesion: 0.28
Nodes (13): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+5 more)

### Community 162 - "interviews_knowledge_ingest.py"
Cohesion: 0.12
Nodes (22): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), main(), _parser(), ArgumentParser, Session, Ingest the reference notes into the database (knowledge-base RAG). uv run… (+14 more)

### Community 163 - "hint_for"
Cohesion: 0.20
Nodes (10): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the…, reason_codes(), test_a_rate_limit_hint_says_it_is_not_a_quality_problem(), test_every_other_failure_has_a_hint() (+2 more)

### Community 164 - "test_start_with_profile.py"
Cohesion: 0.22
Nodes (17): 5. What can go wrong, embedder(), first_question(), profile_of(), fixture, Starting an interview with the candidate's profile (resume-aware-interview Step…, A synthetic profile whose every free-text field carries `marker`, so a leak…, sent() (+9 more)

### Community 165 - "test_prompt_sync.py"
Cohesion: 0.17
Nodes (18): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing() (+10 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "KnowledgeRepository"
Cohesion: 0.07
Nodes (38): alembic_config, KnowledgeChunk, KnowledgeChunkScope, One (role, level) a chunk applies to. Rows instead of array columns, so the…, _eligible(), KnowledgeRepository, Session, Database access for the reference-note corpus. No business rules: which rows to… (+30 more)

### Community 169 - "llm_contract.py"
Cohesion: 0.04
Nodes (82): anyio, as_chain(), log_switch(), BaseChatModel, Logger, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, A bare chat model (tests, a single provider) is a chain of one., One event per hand-over: provider names and the error class only, never text. (+74 more)

### Community 170 - "FeedbackCaseResult"
Cohesion: 0.22
Nodes (13): criterion_spread(), feedback_hints_for(), FeedbackCaseResult, level_gap_check(), _print_case(), The pair's check, or None when there is nothing to compare: no pair, or either…, Per case: the largest gap between the highest and lowest score any one…, Where to look first for each failed check (or the error), in the order the… (+5 more)

### Community 171 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.20
Nodes (9): Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 172 - "Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)"
Cohesion: 0.15
Nodes (14): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+6 more)

### Community 173 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 174 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 175 - "run"
Cohesion: 0.27
Nodes (15): call_lines(), decision(), outcomes(), run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build(), test_a_reply_that_breaks_the_schema_is_retried() (+7 more)

### Community 176 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.17
Nodes (11): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 177 - "summarize_job_description"
Cohesion: 0.21
Nodes (16): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), llm_lines(), no_retry_waits(), fixture, parametrize, The job-description summary on the LangChain layer… (+8 more)

### Community 178 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 179 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): 13. Phase 2 real runs (yours), Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 180 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 181 - "Feature: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal, Non-Functional (+5 more)

### Community 182 - "Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)"
Cohesion: 0.17
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (+2 more)

### Community 183 - "InterviewQuestion"
Cohesion: 0.07
Nodes (39): InterviewMessage, InterviewQuestion, A candidate answer or the interviewer's reaction to one question. The questions…, A question as it was shown: written by the LLM, or (older sessions) stored up…, Every stored question, grouped by interview in creation order (UUIDv7), for the…, main(), Session, test_threads_group_follow_ups_under_their_main_question_in_order() (+31 more)

### Community 184 - "Implementation Plan: Follow-up Questions (decide / write split)"
Cohesion: 0.12
Nodes (15): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Follow-up Questions (decide / write split), Overview (+7 more)

### Community 185 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 186 - "Implementation Steps"
Cohesion: 0.23
Nodes (10): Condense a long job description once, so later calls send less…, extract_profile(), ExtractionFailedError, ChatModel, Exception, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the…, Raises ExtractionFailedError, or EmptyProfileError when a valid reply holds no…, Implementation Steps (+2 more)

### Community 187 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.16
Nodes (18): Baseline Failures, Baseline Failures, Test Results, Baseline Failures, Baseline Failures, Testing Strategy, budget(), llm_lines() (+10 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "Implementation Plan: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Goals and edge cases (stand-in for the spec), Implementation Plan: Three New Interview Roles (designer, qa, devops), Implementation Steps, Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 190 - "stream_chat"
Cohesion: 0.11
Nodes (28): Any, ChatModel, Runnable, TraceLabels, `prompt | model` streamed: text chunks, then the LLMResult. Raises an LLMError…, stream_chat(), open_member(), open_stream() (+20 more)

### Community 191 - "Implementation Steps"
Cohesion: 0.17
Nodes (12): Implementation Steps, Phase A: plumbing and progress events, Phase B: streaming the question text, Step 0: Rename the provider to a vendor-neutral name, Step 10: `OpenAICompatibleProvider.stream`, Step 14: The event loop stays free, Step 15: Evals, Step 16: Measure, document, finish (+4 more)

### Community 193 - "test_reply_contract.py"
Cohesion: 0.08
Nodes (43): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split), Acceptance Criteria (+35 more)

### Community 203 - "test_reference_note_context.py"
Cohesion: 0.08
Nodes (62): estimate_tokens(), WindowLedger, parse_decision_reply(), The decide call suggests; the code still applies the follow-up cap and the time…, FollowUpAction, FollowUpGap, What the decide call may answer (a closed list: anything else is an invalid…, The one clear gap a follow-up targets. Closed, so the write call gets app data,… (+54 more)

### Community 207 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 212 - "Implementation Plan: Interview Room (backend)"
Cohesion: 0.20
Nodes (9): Approaches Considered, Blockers & Resolutions, Implementation Plan: Interview Room (backend), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 220 - "LLMBadResponseError"
Cohesion: 0.09
Nodes (37): LLMBadResponseError, LLMRequestError, Other 4xx (bad key, bad request): retrying sends the same broken request again., A 200 whose body is unusable (not JSON, no choices, blank text). Not transient,…, _from_status(), _google_error(), _mapped(), BaseException (+29 more)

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

### Community 234 - "types.py"
Cohesion: 0.18
Nodes (8): downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, portable_vector(), Column types shared by every module., A fixed-size vector column: pgvector's `vector(size)` on Postgres, a JSON list…, pgvector_sqlalchemy, sqlalchemy_types, TypeEngine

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

### Community 244 - "pytest"
Cohesion: 0.05
Nodes (64): AiSettings, ProviderConfig, BaseModel, Path, Build every group from the environment and `env_file` (`None`: the environment…, One listed provider, resolved from its vendor settings., ChatChain, Ordered `(provider name, chat model)` pairs; the first is the primary. (+56 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 249 - "FakeSynthesizer"
Cohesion: 0.22
Nodes (7): BaseModel, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip., SynthesisResult, Affected Files & Patterns, FakeSynthesizer, Scripted clips (bytes, a full result, or an error), one per call; records each…

### Community 250 - "test_transcript.py"
Cohesion: 0.27
Nodes (11): fixture, shape(), started(), test_a_legacy_answer_without_a_reaction_has_no_item(), test_abandoned_session_stops_where_it_was_left(), test_answered_turns_come_back_in_conversation_order(), test_completed_session_shows_every_question(), test_fresh_session_shows_only_the_first_question() (+3 more)

### Community 251 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 252 - "RetryPolicy"
Cohesion: 0.04
Nodes (58): _Call, _OutOfTime, parse_retry_after(), BaseException, Logger, The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, The state of one call (its start, budget, attempt count and event label). Built…, Stop when the coming wait would end at or past the call's budget. tenacity runs… (+50 more)

### Community 253 - "test_tracing_lifespan.py"
Cohesion: 0.20
Nodes (7): fastapi_testclient, The app lifespan runs the prompt check before anything else (prompt-registry…, The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 255 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.12
Nodes (15): 2. Open work on 8a (yours, in this order), Testing Strategy, Baseline Failures, Architecture & Design, Goals (standing in for the spec), Implementation Plan: Split interviews_dependencies.py by responsibility, Overview, Project Rules Applied (+7 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (16): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+8 more)

### Community 257 - ".stream"
Cohesion: 0.27
Nodes (5): Step 11: `FakeProvider.stream`, Tests Pending, ReasoningEffort, Reply, A text reply is streamed word by word; a FakeStream as scripted. An LLMError…

### Community 258 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 259 - "interviews_constants.py"
Cohesion: 0.03
Nodes (141): `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, The route's last good Langfuse text, else its routed repo version. Never does…, _counts(), FeedbackWrite, FollowUpDecision, JobDescriptionSummary, What the interview LLM calls send: the tasks and strategies registered with the… (+133 more)

### Community 260 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.17
Nodes (11): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+3 more)

### Community 261 - "hints_of"
Cohesion: 0.26
Nodes (12): hints_of(), mentions(), The hints on one case's result in Langfuse., test_a_cut_off_reply_hints_at_max_tokens_before_quality(), test_a_passing_case_has_no_hints(), test_a_provider_error_hints_that_it_is_not_a_quality_problem(), down(), test_a_reply_that_does_not_parse_hints_at_the_format() (+4 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 264 - "feedback_score_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 265 - "Web"
Cohesion: 0.20
Nodes (5): fixture, Request, Response, The outside world of a test: which names resolve where, what each host serves,…, Web

### Community 266 - "request_log_context"
Cohesion: 0.22
Nodes (7): Any, Makes `fields` (at least `request_id`) part of every log line inside the block., _redacted(), request_log_context(), Receive, Scope, Send

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "errors.py"
Cohesion: 0.08
Nodes (47): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+39 more)

### Community 270 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

### Community 271 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.22
Nodes (8): Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy, Trade-offs & Rationale

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions (+6 more)

### Community 273 - "test_ai_config.py"
Cohesion: 0.13
Nodes (48): EmbeddingsSettings, Reference-note retrieval, through Gemini's native endpoint. The key is…, env(), _google(), _import_ai_config(), _load(), CompletedProcess, fixture (+40 more)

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

### Community 290 - "build_embedder"
Cohesion: 0.08
Nodes (24): build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+16 more)

### Community 291 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 292 - "interviewer_v4.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 293 - "Learn: Knowledge-base RAG for the question writer (Slice 8a)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Knowledge-base RAG for the question writer (Slice 8a)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "test_job_description_summary.py"
Cohesion: 0.33
Nodes (6): parametrize, stored_session(), test_a_long_job_description_is_summarised_once_and_used_in_every_call(), test_a_short_or_missing_job_description_makes_no_extra_call(), test_an_unusable_summary_keeps_the_original_and_the_interview_starts(), test_summary_usage_is_logged_with_its_own_prompt_version()

### Community 296 - "_RoutedChatModel"
Cohesion: 0.29
Nodes (6): Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat()

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.06
Nodes (26): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+18 more)

### Community 298 - "main"
Cohesion: 0.16
Nodes (18): html_target(), main(), Path, Session, UUID, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order., read_log_lines() (+10 more)

### Community 299 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 300 - "interviewer_v6.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 301 - "interviewer_v6_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 302 - "interviewer_v7.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 303 - "test_get_interview.py"
Cohesion: 0.15
Nodes (5): fixture, parametrize, An owner with one started 3-question interview; returns (owner, POST response…, started(), test_interview_routes_document_error_responses()

### Community 304 - "Slices in detail"
Cohesion: 0.14
Nodes (13): AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, Progress, Slices in detail, U0: Baselines, U1: structlog, U4: Prompt templates + Langfuse Prompt Management (+5 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.14
Nodes (13): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+5 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.16
Nodes (26): anyio_backend(), _Broken, code_of(), fixture, parametrize, The speech gateway: the generic half of every speech call (checks, vendor…, A vendor adapter with a bug: it raises something that isn't an LLMError., stt_lines() (+18 more)

### Community 309 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.08
Nodes (22): LlmSettings, model_validator, Self, 4. How it works, Baseline Failures, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module), Completed Steps, Current Step (+14 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "TranscriptionResult"
Cohesion: 0.25
Nodes (5): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, test_125_s_or_an_unreported_duration_is_accepted()

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "ReadableRenderer"
Cohesion: 0.39
Nodes (3): Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, test_the_readable_console_colours_outcome_by_success()

### Community 315 - "QuestionCategory"
Cohesion: 0.08
Nodes (50): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, _check_question(), HeaderSplit, InterviewerReply (+42 more)

### Community 316 - "test_prompt_store_context.py"
Cohesion: 0.04
Nodes (64): PromptStore, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built…, Exactly this registry version's repo file (an eval's `--prompt`, or a test),…, Fetch every served route's label once. A failure or an unmatched text leaves…, repo_prompt_store(), ResolvedPrompt, The labelled text the write call is asked for (the parser reads it back… (+56 more)

### Community 317 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 318 - "test_eval_runs.py"
Cohesion: 0.05
Nodes (54): _evaluation(), git_commit(), notes_fingerprint(), pacer(), Any, CompletedProcess, Score, What every eval task moved onto Langfuse experiments shares (langfuse-… (+46 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 322 - "test_reaction_pick.py"
Cohesion: 0.10
Nodes (28): LevelGroup, Reactions are warmer for people early in their career and briefer for…, pick_reaction(), Random, A predefined, neutral acknowledgement for the answer just given; never the same…, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions (+20 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal, Non-Functional (+6 more)

### Community 324 - "Learn: structured logging with structlog (U1)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: structured logging with structlog (U1)

### Community 325 - "4. How it works"
Cohesion: 0.43
Nodes (7): _default_request_id(), _merge_request_fields(), Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, redact_sensitive(), 4. How it works, EventDict, WrappedLogger

### Community 327 - "RecordingClient"
Cohesion: 0.22
Nodes (3): Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, recording(), RecordingClient

### Community 328 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 329 - "score_json"
Cohesion: 0.13
Nodes (16): The first claim of an interview's feedback. False when another request inserted…, fresh_limiter(), happy(), owner(), fixture, Fake wall clock for the claim token and the stale takeover., score_json(), test_a_mixed_interview_scores_each_question_on_its_own_categorys_criteria() (+8 more)

### Community 330 - "Step 2: Event contract"
Cohesion: 0.14
Nodes (12): Affected Files & Patterns, Step 2: Event contract, parse_sse(), NamedTuple, Event names with each run of question.delta shown once: the shape of the…, Split a text/event-stream body into (event, data) pairs; returns them and the…, POST an answer to the streaming endpoint and read the whole stream (or the JSON…, stream_answer() (+4 more)

### Community 331 - "LLMTimeoutError"
Cohesion: 0.05
Nodes (41): The embedding contract features code against, separate from the chat model. An…, LLMTimeoutError, Any, Response, One POST that never waits past the total budget; a non-2xx or failed request…, Before relying on this, Cost, Eval baselines (+33 more)

### Community 332 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 333 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 334 - "SlowFake"
Cohesion: 0.50
Nodes (3): Any, Each call takes `cost` seconds on the test clock (the clock is not a pydantic…, SlowFake

### Community 335 - "test_keyterms.py"
Cohesion: 0.47
Nodes (5): parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text()

### Community 336 - "experiments"
Cohesion: 0.50
Nodes (4): case(), experiments(), fixture, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…

### Community 337 - "Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 8. Check your understanding, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback), test_a_stated_total_and_an_injected_answer_cannot_move_the_overall()

### Community 338 - "U3c (provider chain, question bank removed, old layer deleted) vs. the baseline"
Cohesion: 0.40
Nodes (4): Baseline, Failures, Scores, U3c (provider chain, question bank removed, old layer deleted) vs. the baseline

### Community 339 - "Slices in detail"
Cohesion: 0.09
Nodes (21): AI Engineering Learning Path (Cuewise), Build order: "Chat with the interviewer", Build order: scoring, retrieval and tools, How to make it stick, Later stages (after the core is solid), `learnings.md` template (tutorial style), Progress, Slice 10: Provider fallback chain (+13 more)

### Community 340 - "_raise_location"
Cohesion: 0.67
Nodes (3): BaseException, _raise_location(), path/to/file.py:42 func' of the innermost frame, i.e. where the error was…

### Community 341 - "GoogleEmbedder"
Cohesion: 0.04
Nodes (66): EmbeddingResult, BaseModel, GoogleEmbedder, Any, Response, attempt(), invoke(), The top-k eligible notes for one query vector that clear the threshold, most… (+58 more)

### Community 344 - "SafeFetcher"
Cohesion: 0.07
Nodes (29): _decode(), FetchedPage, FetchError, is_public_address(), BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach… (+21 more)

### Community 347 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 348 - "interviews_feedback_dependencies.py"
Cohesion: 0.06
Nodes (70): get_chat_model(), get_prompt_store(), get_synthesizer(), get_tracer(), get_transcriber(), ChatModel, Request, Request dependencies for the AI services every feature shares, built once at… (+62 more)

### Community 354 - "lf"
Cohesion: 0.67
Nodes (3): lf(), fixture, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse…

## Knowledge Gaps
- **1280 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1275 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3045 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **63 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `test_tracing.py`, `interviews_constants.py`, `test_summary_evals.py`, `InterviewSession`, `Settings`, `test_feedback_endpoint.py`, `LLMResult`, `FakeChatModel`, `run_generation`, `decision`, `test_chat.py`, `test_prompt_sync.py`, `complete_chat`, `llm_contract.py`, `run`, `summarize_job_description`, `interviews_rag_evals.py`, `Implementation Steps`, `test_prompt_store_context.py`, `interviews_answer_service.py`, `test_eval_runs.py`, `prompts_sync.py`, `test_tracing_routes.py`, `RecordingClient`, `interviews_feedback_evals.py`, `CandidateProfile`, `experiments`, `typing`, `FakeClient`, `Embedder`, `test_chat_stream.py`, `test_evals.py`, `test_prompt_store.py`, `interviews_evals.py`, `interviews_feedback_dependencies.py`, `5. What can go wrong`, `score`, `prompt_registry`, `test_feedback_evals.py`, `Completed Steps`, `pytest`, `RetryPolicy`, `test_retrieval_eval.py`, `test_generation_eval.py`, `test_tracing_lifespan.py`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `.stream`, `TurnContext`, `test_speech_contracts.py`, `errors.py`, `Settings`, `test_knowledge_ingest.py`, `.acall`, `interviews_voice_service.py`, `LLMResult`, `test_chat.py`, `Tracer`, `complete_chat`, `llm_contract.py`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `llm`, `summarize_job_description`, `test_gateway.py`, `Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)`, `TranscriptionResult`, `interviews_rag_evals.py`, `Implementation Steps`, `interviews_answer_service.py`, `stream_chat`, `Implementation Steps`, `FakeEmbedder`, `test_reaction_pick.py`, `interviews_feedback_evals.py`, `LLMTimeoutError`, `test_reference_note_context.py`, `test_speech.py`, `ProviderChatModel`, `GoogleEmbedder`, `test_chat_stream.py`, `test_answer_stream.py`, `test_evals.py`, `interviews_evals.py`, `LLMBadResponseError`, `interviews_feedback_dependencies.py`, `RateLimiter`, `Implementation Plan: Langfuse Tracing`, `Completed Steps`, `Feature: Langfuse Tracing`, `Cuewise BE — Project Instructions`, `profile_reply.py`, `FakeSynthesizer`, `RetryPolicy`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
- **Why does `LLMServerError` connect `LLMServerError` to `interviews_constants.py`, `test_interview_report_formats.py`, `test_speech_contracts.py`, `test_deepgram.py`, `Settings`, `test_knowledge_ingest.py`, `test_start_reference_notes.py`, `test_feedback_endpoint.py`, `test_chat.py`, `complete_chat`, `llm_contract.py`, `test_chat_contract.py`, `test_transcribe.py`, `test_gateway.py`, `test_start_llm.py`, `Implementation Steps`, `interviews_answer_service.py`, `FakeEmbedder`, `test_profile_routes.py`, `LLMError`, `LLMTimeoutError`, `test_reference_note_context.py`, `test_speech.py`, `FakeClient`, `GoogleEmbedder`, `test_chat_stream.py`, `EmbeddingKind`, `test_evals.py`, `LLMBadResponseError`, `test_turn_unavailable.py`, `test_feedback_evals.py`, `test_retrieval_eval.py`, `RetryPolicy`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 56 INFERRED edges - model-reasoned connections that need verification._
- **Are the 29 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 29 INFERRED edges - model-reasoned connections that need verification._
- **Are the 99 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 99 INFERRED edges - model-reasoned connections that need verification._
- **Are the 58 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 58 INFERRED edges - model-reasoned connections that need verification._
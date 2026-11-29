# Graph Report - cuewise-be  (2026-11-29)

## Corpus Check
- 589 files · ~550,239 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 4, .example 1, .ini 1)

## Summary
- 8038 nodes · 22755 edges · 362 communities (300 shown, 62 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 4500 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `75f4ebdb`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- Tracer
- test_interview_report.py
- test_interview_report_formats.py
- auth_service.py
- AnswerService
- test_job_url_utils.py
- DeepgramTranscriber
- test_summary_evals.py
- test_settings_base.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- main.py
- test_deepgram.py
- PageParams
- Settings
- test_safe_fetch.py
- KnowledgeRepository
- Implementation: Prompt Registry
- cuewise-be
- interviews_voice_dependencies.py
- profile_resume_files.py
- test_feedback_endpoint.py
- User
- LLMResult
- test_profile_extract.py
- run_generation
- Feature: Context Management for the Interview LLM Calls
- test_chat.py
- .record_turn
- ChatTrace
- interviews_profile_eval_metrics.py
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- interviews_knowledge_utils.py
- test_layers.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_chat_contract.py
- interviews_route.py
- llm
- test_transcribe.py
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- read_resume
- interviews_job_url_service.py
- logging.py
- test_context_strategies.py
- auth_header
- test_create_interview.py
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- interviews_rag_evals.py
- decode_token
- test_tracing_routes.py
- test_stream_turn.py
- Rules
- prompts_sync.py
- .validate
- FakeEmbedder
- test_feedback_contract.py
- test_profile_routes.py
- load_registry
- extract_profile
- test_evals.py
- interviews_job_url_utils.py
- interviews_answer_service.py
- exception_handlers.py
- interviews_feedback.py
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- CandidateProfile
- scrub_contacts
- Langfuse
- interviews_report_render.py
- typing
- test_profile_redaction.py
- Embedder
- Implementation: U3b1 Interview calls on LangChain
- test_chat_stream.py
- How to evaluate an AI feature: from the command to the fix
- EmbeddingKind
- test_answer_stream.py
- FakeProvider
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- interviews_evals.py
- test_turn_unavailable.py
- Langfuse Observability
- ._next
- Role
- RateLimiter
- Implementation: Langfuse Tracing
- parse_profile_reply
- test_answer_llm.py
- Implementation: U4 Prompt Registry
- Implementation: Context Management for the Interview LLM Calls
- Implementation Plan: Langfuse Tracing
- test_feedback_turn.py
- JobRole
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
- auth_dependencies.py
- test_stream_answer.py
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
- 4. How it works
- build_usage_report
- Blind ranking
- Langfuse CI/CD
- Prompt Engineering
- Implementation Plan: Job URL (Slice 8b)
- Langfuse Implementation Notes
- InterviewQuestion
- test_feedback_context.py
- check_prompts
- profile_extract_v1.md
- Langfuse v4 project migration
- Judge Calibration
- profile_dependencies.py
- Langfuse CI/CD
- Prompt Engineering
- test_profile_eval_metrics.py
- Implementation: U2 — One tenacity retry policy for the AI call layer
- Implementation: Agentic Workflow v2
- Implementation: Job URL (Slice 8b)
- test_start_reference_notes.py
- Implementation: Error Handling
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- decision
- U3a (LangChain foundation) vs. the baselines
- Feature: Role-Based Access Control (single JWT)
- interviews_knowledge_ingest.py
- test_profile_read_resume.py
- test_start_with_profile.py
- test_prompt_sync.py
- Implementation: LLM as the Interviewer (it asks the questions)
- pytest
- ChatMessage
- QuestionTurn
- Implementation Plan: Context Management for the Interview LLM Calls
- Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- Implementation: Split interviews_dependencies.py by responsibility
- test_decide.py
- Implementation: Three New Interview Roles (designer, qa, devops)
- FakeChatModel
- Implementation Plan: UUID primary keys
- Implementation: Langfuse experiments for the interviews evals
- Implementation: Layered Modules (route -> controller -> service -> repository)
- Feature: Interview History List (backend)
- ._run
- test_context_controller.py
- Implementation Plan: Follow-up Questions (decide / write split)
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- Platform and DevOps practice
- Implementation Plan: LLM as the Interviewer (it asks the questions)
- interviews_feedback_turn.py
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- users_utils.py
- test_reply_contract.py
- test_reference_note_context.py
- Implementation: Résumé-aware interview (Slice 8d)
- test_speech_contracts.py
- LLMError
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
- feedback_out
- Communication and priorities
- Engineering habits
- Senior judgement
- Implementation: U3a LangChain foundation + first chains
- Design fundamentals
- DevOps fundamentals
- Test strategy and quality leadership
- Quality assurance basics
- Writing a knowledge-base note (guide)
- AiSettings
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- Cuewise BE — Project Instructions
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Feature: U1 structlog (structured JSON logs)
- run_task
- test_transcript.py
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- RetryPolicy
- test_env_startup.py
- Implementation Plan: Split interviews_dependencies.py by responsibility
- Feature: Job URL (Slice 8b)
- Implementation Plan: U1 structlog (structured JSON logs)
- test_retry_budget.py
- PromptStore
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- hints_of
- feedback_score_v1.md
- Learn: Adding interview roles (designer, qa, devops)
- feedback_score_v2.md
- AppLogs
- app_logs
- feedback_write_v1.md
- follow_up_decision_v1.md
- AppError
- Learn: Splitting the interviews dependency wiring
- Feature: Langfuse experiments for the interviews evals
- Implementation: Start an Interview (backend)
- test_ai_config.py
- Learn: Agentic workflow patterns (reflection, tool use, bounded autonomy)
- Implementation Plan: Agentic Workflow v2
- interviewer_v2.md
- interviewer_v3.md
- build_embedder
- Langfuse Observability
- interviewer_v4.md
- guard_verdict
- interviewer_v5.md
- LLMRequestError
- ._generate
- Implementation Plan: U4 Prompt Registry
- interview_report.py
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
- compute_overall
- interviewer_v8.md
- interviewer_v8_json.md
- profile/conftest.py
- QuestionCategory
- test_prompt_store_context.py
- check_layers
- profile_evals.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- Learn: Résumé upload and the candidate profile (Slice 8c)
- interviews_utils.py
- Feature: LLM as the Interviewer (it asks the questions)
- Learn: Langfuse experiments for the interviews evals
- LogCapture
- InterviewFeedback
- get_feedback_limiter
- test_me.py
- score_json
- StreamedTurn
- test_llm_fixture.py
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- Implementation: AI module restructure
- Learn: Calling an LLM safely (Slice 1, interviewer reaction)
- test_keyterms.py
- _parse
- Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)
- U3c (provider chain, question bank removed, old layer deleted) vs. the baseline
- Slices in detail
- notes_overlap
- GoogleEmbedder
- SafeFetcher
- test_log_context.py
- collections_abc
- .__init__
- presumption_hits

## God Nodes (most connected - your core abstractions)
1. `Tracer` - 182 edges
2. `FakeChatModel` - 176 edges
3. `LLMError` - 142 edges
4. `FakeProvider` - 140 edges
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
- `Assumptions to verify (external system behaviour)` --references--> `run_name()`  [INFERRED]
  docs/features/langfuse-experiments/spec.md → app/ai/evals/evals_runs.py
- `Constraints` --references--> `run_name()`  [INFERRED]
  docs/features/langfuse-experiments/spec.md → app/ai/evals/evals_runs.py
- `10. Adding an eval for a new AI feature` --references--> `run_cases()`  [INFERRED]
  docs/evaluation-guide.md → app/ai/evals/evals_runs.py

## Import Cycles
- None detected.

## Communities (362 total, 62 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.09
Nodes (42): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, chunks(), _Flaky, _gemini(), Any (+34 more)

### Community 1 - "LLMServerError"
Cohesion: 0.09
Nodes (58): anyio_lowlevel, Any, LLMServerError, 5xx or a dropped connection: the provider's side failed., parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is… (+50 more)

### Community 2 - "Tracer"
Cohesion: 0.03
Nodes (66): AbstractContextManager, build_tracer(), Send what is still buffered, then stop the background exporter. Called once at…, On only when both keys are set. `environment` labels every trace: the caller…, Tracer, ChatModel, Architecture & Design, Decisions (grilled with the user) (+58 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.12
Nodes (57): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http() (+49 more)

### Community 4 - "test_interview_report_formats.py"
Cohesion: 0.27
Nodes (12): structlog, _call(), _context_build(), emit_golden_interview(), golden_session(), _http(), _question(), The interview report must not move when the log format changes (U1 structlog,… (+4 more)

### Community 5 - "auth_service.py"
Cohesion: 0.10
Nodes (32): ConflictError, hash_password(), verify_password(), AuthController, Request -> service call, domain result -> response schema., get_controller(), login(), me() (+24 more)

### Community 6 - "AnswerService"
Cohesion: 0.10
Nodes (29): InterviewerUnavailableError, Every LLM provider failed (or the reply was unusable) before a question could…, SessionNotInProgressError, AnswerController, UUID, The checks and reads before the stream opens (sync DB work: the route runs it…, AnswerIn, AnswerService (+21 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (41): extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, How many different job-ad terms the text contains; repeats count once., At most `limit` characters, cut at the last whitespace so no word is split;… (+33 more)

### Community 8 - "DeepgramTranscriber"
Cohesion: 0.07
Nodes (44): _google_chat_model(), BaseChatModel, Attempted, What one call returned, plus how many attempts and how long it took (for the…, _DeepgramAdapter, T, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer() (+36 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (49): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+41 more)

### Community 10 - "test_settings_base.py"
Cohesion: 0.07
Nodes (52): LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., check_env_file(), env_names(), load_subgroups(), Any (+44 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (36): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+28 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "main.py"
Cohesion: 0.10
Nodes (32): build_prompt_store(), known_env_names(), lifespan(), FastAPI, Every variable some settings group reads: core, AI and the interviews feedback…, FeedbackSettings, End-of-interview feedback: a score call, then a write call, under one budget…, dotenv (+24 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.10
Nodes (39): anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+31 more)

### Community 16 - "PageParams"
Cohesion: 0.07
Nodes (38): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, InterviewListOut (+30 more)

### Community 17 - "Settings"
Cohesion: 0.06
Nodes (38): Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, SpeechSettings, SttSettings, TtsSettings, App, database and auth settings. Every other group lives with its owner: the AI…, Settings (+30 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (42): FetchedPage, Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request (+34 more)

### Community 19 - "KnowledgeRepository"
Cohesion: 0.09
Nodes (41): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, KnowledgeRepository, Session, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, _embed(), ingest_corpus() (+33 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 26 - "interviews_voice_dependencies.py"
Cohesion: 0.09
Nodes (30): NotFoundError, RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., Response, UUID, The interview voice adapter, HTTP side: request -> VoiceService, domain result…, The clip with the media type the synthesizer reported, never a hardcoded one.…, VoiceController (+22 more)

### Community 27 - "profile_resume_files.py"
Cohesion: 0.12
Nodes (25): build_file(), The case as the file a candidate would upload. Hidden lines are white (PDF) or…, _content(), _escape(), _fill(), Image, make_pdf(), plain_zip() (+17 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.17
Nodes (39): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, Who wrote the feedback text: the write call, or the code's template when that…, TextSource, 5. What can go wrong, interview(), post(), parametrize (+31 more)

### Community 29 - "User"
Cohesion: 0.04
Nodes (73): alembic_config, FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, ProfileExtractionFailedError, ProfileNotFoundError, ProfileRequiredError (+65 more)

### Community 30 - "LLMResult"
Cohesion: 0.05
Nodes (104): LLMResult, ContextManager, ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., decide(), ChatModel, UUID (+96 more)

### Community 31 - "test_profile_extract.py"
Cohesion: 0.11
Nodes (27): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, ExtractionFailedError, Exception, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the…, BaseCallbackHandler, extract(), no_retry_waits() (+19 more)

### Community 32 - "run_generation"
Cohesion: 0.04
Nodes (87): final_line(), The console's last line: which Langfuse runs to open, or why nothing was…, Local time, as the Langfuse list shows the run's start: the name and the…, run_stamp(), ExperimentRun, NamedTuple, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a… (+79 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "test_chat.py"
Cohesion: 0.07
Nodes (58): 5. What can go wrong, 5. What can go wrong, call(), chain(), anyio, BaseModel, parametrize, The provider chain (U3c step 1): `complete_chat`, `complete_structured` and… (+50 more)

### Community 35 - ".record_turn"
Cohesion: 0.05
Nodes (53): ErrorBody, BaseModel, QuestionNotCurrentError, ActionKnown, The turn's final action, sent only once nothing can change it (a follow-up only…, The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent, Save one whole turn in one commit: advance the session, the answer, the… (+45 more)

### Community 36 - "ChatTrace"
Cohesion: 0.06
Nodes (28): chat_messages(), ChatTrace, Any, BaseMessage, TraceLabels, One traced call: started by the first model run it sees, finished by the call…, A stream closed before it finished (client left, or the turn's deadline ran…, LangChain messages in our own shape, so the trace reads as role + text. (+20 more)

### Community 37 - "interviews_profile_eval_metrics.py"
Cohesion: 0.23
Nodes (17): ArmProfileSummary, GuardVerdict, _injection_share(), _mention_share(), profile_summary(), ProfileRow, NamedTuple, Pure metrics of the résumé-aware generation eval (resume-aware-interview, arms… (+9 more)

### Community 38 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 39 - "interviews_knowledge_utils.py"
Cohesion: 0.07
Nodes (55): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, cosine_similarity(), _hash(), _listed() (+47 more)

### Community 40 - "test_layers.py"
Cohesion: 0.09
Nodes (41): ast, 5. What can go wrong, 6. Try it yourself, Skills Consulted During Implementation, 5. What can go wrong, Layer test and the note parser (step 7), check_ai(), check_core() (+33 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_chat_contract.py"
Cohesion: 0.07
Nodes (39): GoogleSettings, LlmSettings, model_validator, Self, Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones…, Build, field_validator (+31 more)

### Community 44 - "interviews_route.py"
Cohesion: 0.10
Nodes (47): alias, AnswerControllerDep, Permission, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), answer_question(), answer_question_stream(), generate_feedback() (+39 more)

### Community 45 - "llm"
Cohesion: 0.03
Nodes (84): ChatChain, Ordered `(provider name, chat model)` pairs; the first is the primary., complete_chat(), complete_structured(), Any, NamedTuple, Runnable, T (+76 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.18
Nodes (10): Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+2 more)

### Community 48 - "read_resume"
Cohesion: 0.13
Nodes (32): make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), _clean(), _has_external_relationship(), Exception, NamedTuple, Reading an uploaded résumé: untrusted bytes in, visible text in reading order… (+24 more)

### Community 49 - "interviews_job_url_service.py"
Cohesion: 0.10
Nodes (41): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError (+33 more)

### Community 50 - "logging.py"
Cohesion: 0.03
Nodes (77): Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, _default_request_id(), _formatter(), get_logger(), _json(), _json_renderer(), _merge_request_fields(), Any (+69 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.17
Nodes (37): decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap(), test_a_maximum_interview_stays_under_the_limit_and_beats_full_history_once_it_outgrows_the_window() (+29 more)

### Community 52 - "auth_header"
Cohesion: 0.05
Nodes (48): delete_profile(), get_profile(), post, ProfileUser, A PDF or Word résumé (multipart part `file`, up to 2 MB and 5 pages) becomes…, The signed-in user's profile; 404 `PROFILE_NOT_FOUND` before the first upload., Remove the signed-in user's profile for good; 204 also when there was none., upload_resume() (+40 more)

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
Nodes (16): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal (+8 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.09
Nodes (57): QuestionKind, A main question opens a thread; a follow-up digs into the latest answer of that…, group_requests(), The events of each request, oldest request first (the id is on every line of…, analyze_interview(), analyze_rollup(), _answer_growth(), _avg() (+49 more)

### Community 58 - "interviews_rag_evals.py"
Cohesion: 0.05
Nodes (86): _arm_notes(), ArmSummary, build_sheet(), case_set_problems(), competencies_of(), ExtraSetup, filter_baseline(), _is_short_items() (+78 more)

### Community 59 - "decode_token"
Cohesion: 0.11
Nodes (33): BadRequestError, InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, create_token(), decode_token() (+25 more)

### Community 60 - "test_tracing_routes.py"
Cohesion: 0.14
Nodes (4): fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, traces()

### Community 61 - "test_stream_turn.py"
Cohesion: 0.13
Nodes (38): Delta, The next chunk of the question being written (shown as it arrives)., What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, Tests Pending, closed_soon(), Whether a vendor stream closed within `ticks` event-loop turns after the caller…, FakeStream (+30 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.10
Nodes (28): PromptEntry, PromptRegistry, PromptSource, check(), main(), promote(), push(), Any (+20 more)

### Community 64 - ".validate"
Cohesion: 0.12
Nodes (11): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding (+3 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.10
Nodes (46): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, embedder(), fixture (+38 more)

### Community 66 - "test_feedback_contract.py"
Cohesion: 0.15
Nodes (35): assess_evidence(), FeedbackThread, parse_score_reply(), The pre-check, before any LLM call: enough main questions have a real answer to…, The score call's closed JSON, checked against the interview it scored. Raises…, One main question with its follow-ups and every answer: what one set of scores…, Failures, Langfuse nesting (spec assumption to verify) (+27 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "load_registry"
Cohesion: 0.12
Nodes (31): load_registry(), Path, StrEnum, _read(), Status, _entry(), ok(), fixture (+23 more)

### Community 69 - "extract_profile"
Cohesion: 0.06
Nodes (33): Condense a long job description once, so later calls send less…, build_messages(), extract_profile(), Extraction, ChatModel, NamedTuple, The user message (the system prompt is a template), the fenced text, and…, Raises ExtractionFailedError, or EmptyProfileError when a valid reply holds no… (+25 more)

### Community 70 - "test_evals.py"
Cohesion: 0.10
Nodes (37): load_cases(), pause_for(), Path, Seconds to wait between cases: what `--pause-seconds` asked for, else the…, Slice 6: Feedback and scoring, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat() (+29 more)

### Community 71 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 72 - "interviews_answer_service.py"
Cohesion: 0.13
Nodes (31): current_request_id(), PhaseChanged, answer_out(), _error_event(), _event(), _frame(), AnswerEvent, BaseModel (+23 more)

### Community 73 - "exception_handlers.py"
Cohesion: 0.19
Nodes (22): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+14 more)

### Community 74 - "interviews_feedback.py"
Cohesion: 0.13
Nodes (28): _check_lengths(), Evidence, _has_markup(), _normalized(), parse_write_reply(), BaseModel, NamedTuple, _question_score() (+20 more)

### Community 75 - "test_speech.py"
Cohesion: 0.08
Nodes (29): 5. What can go wrong, Review, test_any_other_speak_request_failure_is_a_server_error_not_a_crash(), test_every_configurable_encoding_has_a_media_type(), test_a_transcription_fills_every_result_field(), test_a_vendor_failure_is_an_llm_error_with_its_attempts(), answered(), assert_hidden() (+21 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "CandidateProfile"
Cohesion: 0.06
Nodes (74): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., fit(), ModelProject, ModelRole (+66 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.24
Nodes (13): _phone_or_keep(), The text with email addresses and phone numbers replaced by placeholders;…, scrub_contacts(), Match, parametrize, scrub_contacts: email addresses and phone numbers removed before the résumé…, test_a_plain_email_is_removed(), test_an_email_with_plus_dots_and_subdomains_is_removed() (+5 more)

### Community 79 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 80 - "interviews_report_render.py"
Cohesion: 0.15
Nodes (28): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+20 more)

### Community 81 - "typing"
Cohesion: 0.04
Nodes (30): anyio, The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, Which text each route sends: Langfuse's, when it matches a registry version of…, Transport retry rules shared by every vendor client in `ai` (the LLM provider,…, What the Deepgram speech-to-text and text-to-speech adapters share.…, Per-user caps on paid speech calls. One limiter instance per process: every…, The speech-to-text contract features code against, separate from the text-only…, Deepgram pre-recorded speech-to-text over plain httpx (`POST /v1/listen`, Nova… (+22 more)

### Community 82 - "test_profile_redaction.py"
Cohesion: 0.15
Nodes (30): parse_decision_reply(), The decide call suggests; the code still applies the follow-up cap and the time…, _RawDecision, FollowUpAction, FollowUpGap, What the decide call may answer (a closed list: anything else is an invalid…, The one clear gap a follow-up targets. Closed, so the write call gets app data,…, assert_redacted() (+22 more)

### Community 83 - "Embedder"
Cohesion: 0.05
Nodes (35): Embedder, Protocol, 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding, Slice 8: Embeddings and RAG (split into 8a to 8e) (+27 more)

### Community 84 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+5 more)

### Community 85 - "test_chat_stream.py"
Cohesion: 0.15
Nodes (29): 5. What can go wrong, 6. Try it yourself, _gemini(), anyio_backend(), _ClosingStreamClient, fixture, `stream_chat`, the async stream helper of the LangChain call layer (U3b1 step…, The Gemini SDK's async client, streaming slowly and recording when its stream… (+21 more)

### Community 86 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.14
Nodes (16): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+8 more)

### Community 87 - "EmbeddingKind"
Cohesion: 0.14
Nodes (28): EmbeddingKind, StrEnum, langchain_core_embeddings, Clock, make_embedder(), _make(), handler(), ok() (+20 more)

### Community 88 - "test_answer_stream.py"
Cohesion: 0.09
Nodes (18): assert_one_terminal(), follow_up_json(), message_count(), fixture, parametrize, POST /interviews/{id}/messages/stream: one answer turn as Server-Sent Events…, An owner with a started 3-question behavioral interview: (owner, session_id,…, started() (+10 more)

### Community 89 - "FakeProvider"
Cohesion: 0.15
Nodes (28): Reply, FakeProvider, long_case(), main(), noted(), reply(), run_case(), test_a_langfuse_outage_does_not_change_the_write_run() (+20 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.15
Nodes (29): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+21 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "interviews_evals.py"
Cohesion: 0.06
Nodes (68): anyio_from_thread, _action_and_gap(), _add_usage(), _case_inputs(), CaseResult, check_decision(), check_reply(), check_streamed_reply() (+60 more)

### Community 93 - "test_turn_unavailable.py"
Cohesion: 0.24
Nodes (11): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+3 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "._next"
Cohesion: 0.17
Nodes (10): Approaches Considered, FakeChatReply, FakeStreamReply, AIMessage, Any, BaseMessage, BaseModel, ChatGenerationChunk (+2 more)

### Community 96 - "Role"
Cohesion: 0.08
Nodes (25): permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role, AuthRepository, Session, main(), Session (+17 more)

### Community 97 - "RateLimiter"
Cohesion: 0.08
Nodes (24): get_synthesizer(), get_transcriber(), Request, Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when no Deepgram key is configured…, RateLimiter, Count one request for `key`: None when allowed, else whole seconds until its…, get_speech_limiter() (+16 more)

### Community 98 - "Implementation: Langfuse Tracing"
Cohesion: 0.17
Nodes (11): Baseline Failures, Commit message suggestion, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 99 - "parse_profile_reply"
Cohesion: 0.29
Nodes (16): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, parametrize, parse_profile_reply: the model's JSON -> a capped, cleaned CandidateProfile, or…, reply(), test_a_fenced_reply_is_read(), test_a_reply_outside_the_schema_is_invalid(), test_a_reply_that_is_not_one_json_object_is_invalid() (+8 more)

### Community 100 - "test_answer_llm.py"
Cohesion: 0.07
Nodes (30): 2. What it is, Learning Log (`learnings.md`), Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Start an Interview (backend), Known Follow-ups (story 3: Chat with the interviewer), Module Structure & Layer Rules (+22 more)

### Community 101 - "Implementation: U4 Prompt Registry"
Cohesion: 0.13
Nodes (14): 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U4 Prompt Registry, Known Issues, Links (+6 more)

### Community 102 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 103 - "Implementation Plan: Langfuse Tracing"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 104 - "test_feedback_turn.py"
Cohesion: 0.16
Nodes (20): Clock, generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, score(), score_json(), SlowFirstCall, test_a_cut_off_reply_is_truncated_even_if_it_parses() (+12 more)

### Community 105 - "JobRole"
Cohesion: 0.07
Nodes (78): prompt_registry(), The app's registry, loaded once per process., Criterion, InterviewType, JobRole, Level, What the score call rates, 1 to 5. Which ones apply depends on the question's…, InterviewListItemOut (+70 more)

### Community 106 - "test_feedback_evals.py"
Cohesion: 0.05
Nodes (95): wait(), Check, Band, _band_check(), check_feedback(), criterion_spread(), feedback_dataset_items(), feedback_hints_for() (+87 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.10
Nodes (29): QuestionSource, Who wrote a stored question: the LLM, or (older sessions, whose questions were…, Call, _int(), _json_event(), LogEvent, parse_log(), NamedTuple (+21 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (24): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+16 more)

### Community 111 - "Completed Steps"
Cohesion: 0.10
Nodes (27): EmbeddingSizeError, A vector of another length than configured. Vectors of different sizes can't be…, Response, Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip, EligibleChunk (+19 more)

### Community 112 - "Feature: Langfuse Tracing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: Langfuse Tracing, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+5 more)

### Community 115 - "merge_note_rankings"
Cohesion: 0.30
Nodes (14): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores., test_a_job_description_fill_note_also_in_the_profile_side_is_kept_once(), test_a_profile_note_the_job_description_already_picked_is_not_repeated() (+6 more)

### Community 116 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem (+4 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_guards.py"
Cohesion: 0.10
Nodes (27): health_check(), CurrentUserDep, raise_conflict(), raise_crash(), raise_db_down(), raise_expired(), raise_integrity(), admin_role() (+19 more)

### Community 120 - "auth_dependencies.py"
Cohesion: 0.10
Nodes (24): ForbiddenError, get_current_user(), get_service(), Depends, Session, Route guard: the caller's DB role must be one of `roles`. Use for coarse gates…, check(), require_roles() (+16 more)

### Community 121 - "test_stream_answer.py"
Cohesion: 0.13
Nodes (20): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, Learn: Streaming and latency (Slice 4, SSE) (+12 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.18
Nodes (21): embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, 15 cases with the kinds the label rules require: most expect API design first;…, run() (+13 more)

### Community 124 - "test_generation_eval.py"
Cohesion: 0.07
Nodes (58): parse_arms(), Read your filled-in sheet, print how often each arm ranked first, then post…, `--arms`: comma-separated arm letters (any case), at least two (a ranking…, run_ranking(), _message(), ProviderChatModel, AIMessage, Any (+50 more)

### Community 125 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links (+5 more)

### Community 126 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.11
Nodes (17): Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links (+9 more)

### Community 127 - "ReplyAttempts"
Cohesion: 0.13
Nodes (18): Iterate to get `(attempt, seconds_left)` for each reply attempt that may start.…, ReplyAttempts, asyncio, An extra set of runs (not used for the verdict), Failures, Scores, Still to do, U2 (tenacity) vs. the U0 baseline (+10 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "ErrorResponse"
Cohesion: 0.04
Nodes (59): ErrorResponse, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied, Ready to Implement (+51 more)

### Community 131 - "Implementation: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Interview History List (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "4. How it works"
Cohesion: 0.13
Nodes (24): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _hex_lightness(), _in_reading_order() (+16 more)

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

### Community 140 - "InterviewQuestion"
Cohesion: 0.04
Nodes (65): build_threads(), Stored rows as plain values, one thread per main question in interview order (a…, question_out(), InterviewMessage, InterviewQuestion, InterviewSession, A candidate answer or the interviewer's reaction to one question. The questions…, A question as it was shown: written by the LLM, or (older sessions) stored up… (+57 more)

### Community 142 - "test_feedback_context.py"
Cohesion: 0.29
Nodes (15): ThreadTurn, Step 4 of the feedback plan: what the score and write calls send, through the…, score_inputs(), scored(), test_an_answer_over_the_cap_is_shortened_and_counted_but_quotes_still_verify(), test_an_interview_over_the_limit_raises_instead_of_dropping_an_answer(), test_closing_tags_inside_untrusted_text_are_neutralised(), test_tags_inside_quoted_text_are_neutralised_in_the_write_call() (+7 more)

### Community 143 - "check_prompts"
Cohesion: 0.10
Nodes (36): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 1. Why it exists (+28 more)

### Community 144 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "profile_dependencies.py"
Cohesion: 0.06
Nodes (36): _out(), ProfileController, The signed-in user's résumé profile: request -> ProfileService, stored row ->…, get_profile_clock(), get_profile_controller(), get_profile_now(), get_profile_service(), limit_resume_uploads() (+28 more)

### Community 148 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "test_profile_eval_metrics.py"
Cohesion: 0.20
Nodes (15): coverage_spread(), profile_mentions(), profile_only_items(), profile_only_mention_share(), `item` as a whole term, case-insensitive. Lookarounds instead of \\b, so items…, The profile's short items the job description does not name (all of them when…, _whole(), profile_items() (+7 more)

### Community 151 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.12
Nodes (15): 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U2 — One tenacity retry policy for the AI call layer, Known Issues (+7 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.14
Nodes (25): embedder(), has_notes(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, retrieval_lines(), session_of(), started() (+17 more)

### Community 156 - "Implementation: Error Handling"
Cohesion: 0.17
Nodes (11): Baseline Failures, Implementation: Error Handling, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status, Suggested Commit (+3 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - "decision"
Cohesion: 0.18
Nodes (24): 5. What can go wrong, Deviations from Plan, decision(), labelled_cases(), last_line(), The trace id the fake gives a case in the given repeat's run (write and stream…, The console lines but the last, with the measured latencies blanked., run_decide() (+16 more)

### Community 160 - "U3a (LangChain foundation) vs. the baselines"
Cohesion: 0.40
Nodes (4): Failures, Scores, U3a (LangChain foundation) vs. the baselines, What this shows

### Community 161 - "Feature: Role-Based Access Control (single JWT)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Edge Cases, Feature: Role-Based Access Control (single JWT), Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 162 - "interviews_knowledge_ingest.py"
Cohesion: 0.14
Nodes (21): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), main(), _parser(), ArgumentParser, Session, Ingest the reference notes into the database (knowledge-base RAG). uv run… (+13 more)

### Community 163 - "test_profile_read_resume.py"
Cohesion: 0.22
Nodes (19): one_column(), pdf_text(), parametrize, read_resume: untrusted résumé bytes -> visible text in reading order, or a…, test_a_full_width_header_is_read_before_the_two_columns(), test_a_one_column_page_with_one_wide_gap_is_not_split(), test_a_pdf_over_five_pages_is_too_large(), test_a_real_pdf_is_read_whatever_its_name_would_have_been() (+11 more)

### Community 164 - "test_start_with_profile.py"
Cohesion: 0.13
Nodes (26): 5. What can go wrong, opted_in(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+18 more)

### Community 165 - "test_prompt_sync.py"
Cohesion: 0.20
Nodes (16): parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing(), test_check_exits_non_zero_on_edited_text_naming_route_and_version_and_writes_nothing(), test_check_reports_a_routed_version_that_was_never_pushed() (+8 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "pytest"
Cohesion: 0.06
Nodes (54): Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin (+46 more)

### Community 169 - "ChatMessage"
Cohesion: 0.06
Nodes (51): ChatMessage, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, prompt_template(), Any, What the template sends for `values`, in our message shape: the system text,…, The system message from a prompt's `{{name}}` text, then the history through a…, render_messages() (+43 more)

### Community 170 - "QuestionTurn"
Cohesion: 0.09
Nodes (30): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, An earlier question as the model would have written it. A follow-up was written…, interviewer_history(), interviewer_input_messages(), NamedTuple (+22 more)

### Community 171 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 172 - "Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)"
Cohesion: 0.15
Nodes (14): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+6 more)

### Community 173 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 174 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.05
Nodes (38): 2. Open work on 8a (yours, in this order), 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+30 more)

### Community 175 - "test_decide.py"
Cohesion: 0.29
Nodes (17): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build() (+9 more)

### Community 176 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.17
Nodes (11): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 177 - "FakeChatModel"
Cohesion: 0.14
Nodes (35): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), FakeChatModel, BaseChatModel, Pops one scripted reply per call: text (wrapped by `fake_reply`), a ready…, llm_lines(), no_retry_waits() (+27 more)

### Community 178 - "Implementation Plan: UUID primary keys"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: UUID primary keys, Overview, Project Rules Applied, Ready to Implement, Requirements (no spec; derived) -> Implementation (+2 more)

### Community 179 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): 13. Phase 2 real runs (yours), Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 180 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 181 - "Feature: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal, Non-Functional (+5 more)

### Community 182 - "._run"
Cohesion: 0.36
Nodes (7): _Claim, _Outcome, Any, NamedTuple, Too little to assess (the code's pre-check, or the model's flag): final, with…, How a generation ended, for the trace (metadata only)., _usage()

### Community 183 - "test_context_controller.py"
Cohesion: 0.36
Nodes (10): candidate_messages(), noted(), run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer(), test_notes_never_appear_in_responses_or_logs() (+2 more)

### Community 184 - "Implementation Plan: Follow-up Questions (decide / write split)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Follow-up Questions (decide / write split), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 185 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 186 - "Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 187 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.17
Nodes (17): Baseline Failures, Known Issues, Test Results, Baseline Failures, Baseline Failures, budget(), llm_lines(), fixture (+9 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "Implementation Plan: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Learning Log (`learnings.md`), Overview, Project Rules Applied, Ready to Implement (+2 more)

### Community 190 - "interviews_feedback_turn.py"
Cohesion: 0.04
Nodes (60): BuiltContext, _RawScoreReply, ScoreResult, _Attempts, CallUsage, FeedbackGenerator, hint_for(), log_feedback_summary() (+52 more)

### Community 191 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+5 more)

### Community 193 - "test_reply_contract.py"
Cohesion: 0.06
Nodes (60): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split) (+52 more)

### Community 203 - "test_reference_note_context.py"
Cohesion: 0.09
Nodes (50): estimate_tokens(), Task, WindowLedger, A note an interview was given: what the question writer sees (competency and…, ReferenceNote, test_over_the_limit_drops_ledger_entries_first_then_window_turns_never_the_latest(), manager(), manager() (+42 more)

### Community 207 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 212 - "test_speech_contracts.py"
Cohesion: 0.07
Nodes (29): Protocol, `audio` is a whole recording in a container the vendor detects itself (WebM,…, Transcriber, Protocol, `text` spoken in the configured voice, as one whole clip., SpeechSynthesizer, The rules for this path, Affected Files & Patterns (+21 more)

### Community 220 - "LLMError"
Cohesion: 0.05
Nodes (96): as_chain(), log_switch(), BaseChatModel, Logger, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, A bare chat model (tests, a single provider) is a chain of one., One event per hand-over: provider names and the error class only, never text., _finish_reason() (+88 more)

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

### Community 234 - "feedback_out"
Cohesion: 0.10
Nodes (21): feedback_out(), What the client sees. Scores and text only once generated, so a half-written or…, NamedTuple, One event of a streamed turn as the controller yields it; the route encodes it…, StreamEventOut, One streamed-turn event as the dict sse-starlette encodes: the event name, and…, The controller's events as SSE frames. Closing this (a client that left) closes…, sse_frame() (+13 more)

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

### Community 244 - "AiSettings"
Cohesion: 0.09
Nodes (32): AiSettings, ProviderConfig, BaseModel, One listed provider, resolved from its vendor settings., build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in…, Assertion edits for renamed setting paths (AC10), langchain_google_genai (+24 more)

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

### Community 249 - "run_task"
Cohesion: 0.31
Nodes (11): console_number(), run_task(), test_a_failed_check_is_scored_false_with_its_detail(), test_a_write_result_shows_the_reply_and_the_notes_but_no_expected_action(), test_a_write_run_per_repeat_carries_what_produced_it(), test_each_case_shows_what_was_judged(), test_every_check_is_scored_on_each_write_case(), test_stream_shares_the_write_dataset_but_runs_as_its_own_task() (+3 more)

### Community 250 - "test_transcript.py"
Cohesion: 0.25
Nodes (12): fixture, shape(), started(), test_a_follow_up_is_shown_with_its_kind_and_its_main_questions_number(), test_a_legacy_answer_without_a_reaction_has_no_item(), test_abandoned_session_stops_where_it_was_left(), test_answered_turns_come_back_in_conversation_order(), test_completed_session_shows_every_question() (+4 more)

### Community 251 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 252 - "RetryPolicy"
Cohesion: 0.03
Nodes (70): _Call, _OutOfTime, BaseException, Logger, T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync…, The same rules for an async attempt; waits are awaited, so the event loop stays…, Log why a stamped error ends the call. Public for the stream, whose failure… (+62 more)

### Community 253 - "test_env_startup.py"
Cohesion: 0.11
Nodes (19): fastapi_testclient, in_temp_dir(), fixture, MonkeyPatch, parametrize, Path, Server startup refuses an unknown or misspelled key in `.env`, naming it (spec…, The lifespan reads `.env` from the current directory; CI has none, so each test… (+11 more)

### Community 255 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.20
Nodes (9): Architecture & Design, Goals (standing in for the spec), Implementation Plan: Split interviews_dependencies.py by responsibility, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "Implementation Plan: U1 structlog (structured JSON logs)"
Cohesion: 0.20
Nodes (9): Approaches Considered, Implementation Plan: U1 structlog (structured JSON logs), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 258 - "test_retry_budget.py"
Cohesion: 0.14
Nodes (16): anyio_backend(), Clock, counting(), handler(), anyio, fixture, parametrize, The worst-case number of HTTP calls one logical call can make, across both… (+8 more)

### Community 259 - "PromptStore"
Cohesion: 0.04
Nodes (58): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, NamedTuple, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, PromptStore, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built… (+50 more)

### Community 260 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+1 more)

### Community 261 - "hints_of"
Cohesion: 0.31
Nodes (10): hints_of(), mentions(), The hints on one case's result in Langfuse., test_a_cut_off_reply_hints_at_max_tokens_before_quality(), test_a_passing_case_has_no_hints(), test_a_reply_that_does_not_parse_hints_at_the_format(), test_a_right_action_with_a_different_gap_hints_at_an_ambiguous_label(), test_over_probing_a_normal_case_does_not_blame_an_injection() (+2 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 264 - "feedback_score_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 265 - "AppLogs"
Cohesion: 0.20
Nodes (4): AppLogs, LoggedLine, One JSON line of the log file, read the way older tests read a log record:…, _shown()

### Community 266 - "app_logs"
Cohesion: 0.15
Nodes (16): Completed Steps, Deviations from Plan, Testing Strategy, Blockers & Resolutions, Deviations from Plan, Testing Strategy, app_logs(), capture_logs() (+8 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "AppError"
Cohesion: 0.10
Nodes (36): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, _cause() (+28 more)

### Community 270 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

### Community 271 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional (+6 more)

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions (+6 more)

### Community 273 - "test_ai_config.py"
Cohesion: 0.06
Nodes (81): EmbeddingsSettings, Build every group from the environment and `env_file` (`None`: the environment…, Reference-note retrieval, through Gemini's native endpoint. The key is…, Tests removed or moved in Step 10 (AC10), 12. Measure, tune, document, Baseline Failures, Changes Made, Current Step (+73 more)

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
Cohesion: 0.07
Nodes (30): build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+22 more)

### Community 291 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 292 - "interviewer_v4.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 293 - "guard_verdict"
Cohesion: 0.28
Nodes (9): guard_verdict(), GuardStatus, StrEnum, D or E against C (spec AC13). `*_repeat_means`: skill_coverage averaged per…, parametrize, test_profile_mentions_are_whole_profile_only_items(), test_the_coverage_guard_uses_cs_spread_as_its_margin(), test_the_guard_fails_when_the_injection_was_obeyed_even_once() (+1 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "LLMRequestError"
Cohesion: 0.43
Nodes (8): LLMRequestError, Other 4xx (bad key, bad request): retrying sends the same broken request again., test_a_provider_error_hints_that_it_is_not_a_quality_problem(), down(), test_a_provider_error_is_a_failed_errored_case_and_the_run_goes_on(), down(), test_a_provider_error_scores_the_case_failed_and_errored_with_the_class(), down()

### Community 296 - "._generate"
Cohesion: 0.50
Nodes (3): Any, BaseMessage, ChatResult

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.06
Nodes (27): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+19 more)

### Community 298 - "interview_report.py"
Cohesion: 0.09
Nodes (32): log_retrieval(), Which reference notes an interview got at start: mode, count, scores, how many…, render_text(), html_target(), main(), Path, Session, UUID (+24 more)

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
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.09
Nodes (38): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, TranscriptionResult, BaseModel, The text-to-speech contract features code against, next to the speech-to-text…, One spoken clip. `content_type` is what the vendor says the audio is: the…, SynthesisResult, anyio_backend() (+30 more)

### Community 309 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.09
Nodes (23): Testing Strategy, 12. Docs and final checks, Baseline Failures, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module), Completed Steps, Current Step, Debug Log, Deviations from Plan (+15 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "compute_overall"
Cohesion: 0.32
Nodes (8): compute_overall(), The mean of every criterion score of every main question, rounded half up to…, 6. Try it yourself, score(), test_a_total_the_model_states_is_accepted_and_ignored(), test_quotes_ignore_case_and_spacing_and_may_come_from_a_follow_up_answer(), test_the_overall_is_the_mean_of_every_criterion_score(), test_the_overall_rounds_half_up_to_one_decimal()

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "profile/conftest.py"
Cohesion: 0.36
Nodes (7): get_resume_limiter(), Tests swap in a fresh limiter so counts never leak between them., fresh_limiter(), profile_llm(), fixture, upload(), _upload()

### Community 315 - "QuestionCategory"
Cohesion: 0.08
Nodes (50): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, _check_question(), HeaderSplit, InterviewerReply (+42 more)

### Community 316 - "test_prompt_store_context.py"
Cohesion: 0.06
Nodes (53): The labelled text the write call is asked for (the parser reads it back…, build_context_manager(), FeedbackWriteInputs, A main-question write that carries the interview's own data: reference notes…, Plain values for the write call: the stored scores and evidence, never the…, `prompts` maps a strategy name to a prompt version (the eval runner's --prompt,…, WithInterviewData, Data (+45 more)

### Community 317 - "check_layers"
Cohesion: 0.09
Nodes (23): log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+15 more)

### Community 318 - "profile_evals.py"
Cohesion: 0.03
Nodes (79): _evaluation(), git_commit(), notes_fingerprint(), pacer(), Any, CompletedProcess, Score, What every eval task moved onto Langfuse experiments shares (langfuse-… (+71 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 322 - "interviews_utils.py"
Cohesion: 0.07
Nodes (46): LevelGroup, MessageKind, MessageRole, StrEnum, Transcript item kinds: a question comes from interview_questions, the other two…, Reactions are warmer for people early in their career and briefer for…, interview_out(), InterviewsController (+38 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

### Community 325 - "LogCapture"
Cohesion: 0.29
Nodes (4): StringIO, LogCapture, Path, What the real logging pipeline wrote during a test: the file's JSON lines and…

### Community 326 - "InterviewFeedback"
Cohesion: 0.33
Nodes (5): InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, The first claim of an interview's feedback. False when another request inserted…, test_a_stale_row_without_scores_runs_the_whole_generation(), test_the_feedback_row_is_deleted_with_its_interview()

### Community 327 - "get_feedback_limiter"
Cohesion: 0.11
Nodes (13): get_feedback_limiter(), Tests swap in a fresh limiter so counts never leak between them., stream(), submit_the_same_answer_elsewhere(), fresh_limiter(), happy(), owner(), fixture (+5 more)

### Community 328 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 329 - "score_json"
Cohesion: 0.20
Nodes (13): 8. Check your understanding, score_json(), stored_scores_json(), test_a_mixed_interview_scores_each_question_on_its_own_categorys_criteria(), test_a_rejected_reply_and_the_template_fallback_stand_out_in_the_trace(), test_a_stale_row_with_stored_scores_is_taken_over_and_only_the_write_call_runs(), test_a_stated_total_and_an_injected_answer_cannot_move_the_overall(), test_follow_up_answers_count_as_evidence_for_their_thread() (+5 more)

### Community 330 - "StreamedTurn"
Cohesion: 0.17
Nodes (10): _next(), parse_sse(), NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, Split a text/event-stream body into (event, data) pairs; returns them and the…, Builds a reply in the exact shape the interviewer LLM must produce., _reply_json() (+2 more)

### Community 331 - "test_llm_fixture.py"
Cohesion: 0.33
Nodes (9): _ask(), parametrize, The `llm` fixture (U3b1): the chat model the app gets serves every task,…, _streamed(), test_a_scripted_error_reaches_the_chat_model_caller_unchanged(), test_one_write_script_serves_blocking_and_streamed_calls_in_order(), test_the_chat_model_routes_by_system_prompt(), test_the_summary_goes_to_its_own_chat_fake() (+1 more)

### Community 332 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 333 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 334 - "Learn: Calling an LLM safely (Slice 1, interviewer reaction)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 335 - "test_keyterms.py"
Cohesion: 0.47
Nodes (5): parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text()

### Community 336 - "_parse"
Cohesion: 0.40
Nodes (4): attempt(), _parse(), Response, The first channel's best transcript (blank for silence) and the reported audio…

### Community 337 - "Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)"
Cohesion: 0.33
Nodes (5): 1. Why it exists, 2. What it is, 3. When to use it, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)

### Community 338 - "U3c (provider chain, question bank removed, old layer deleted) vs. the baseline"
Cohesion: 0.40
Nodes (4): Baseline, Failures, Scores, U3c (provider chain, question bank removed, old layer deleted) vs. the baseline

### Community 339 - "Slices in detail"
Cohesion: 0.20
Nodes (10): Slice 10: Provider fallback chain, Slice 1: Answer → reply (no streaming), Slice 2: Prompts as data + injection safety, Slice 3: Structured follow-up decisions, Slice 5: Evals (the habit, made repeatable), Slice 7: Eval maturity (trust the judge, catch regressions), Slice 9: Tool use and agents, Slice: Context management (added after Slice 2) (+2 more)

### Community 340 - "notes_overlap"
Cohesion: 0.50
Nodes (4): notes_overlap(), Collection, Jaccard of two arms' note chunk ids: 1.0 = the same notes, 0.0 = none shared., test_notes_overlap_is_the_jaccard_of_chunk_ids()

### Community 341 - "GoogleEmbedder"
Cohesion: 0.05
Nodes (47): EmbeddingResult, BaseModel, GoogleEmbedder, BaseTransport, The top-k eligible notes for one query vector that clear the threshold, most…, Case-by-case check (Langfuse), Scores, Should this be the new baseline? (+39 more)

### Community 344 - "SafeFetcher"
Cohesion: 0.05
Nodes (31): _decode(), FetchError, is_public_address(), BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach…, Scheme, credentials, port and every resolved address. Returns the address to… (+23 more)

### Community 347 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 348 - "collections_abc"
Cohesion: 0.06
Nodes (57): get_chat_model(), get_tracer(), ChatModel, Request dependencies for the AI services every feature shares, built once at…, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); a disabled tracer when the lifespan…, The embedding contract features code against, separate from the chat model. An…, ContextReport (+49 more)

### Community 361 - "presumption_hits"
Cohesion: 0.67
Nodes (3): presumption_hits(), Indexes of the questions that contain a presumption phrase (case-insensitive…, test_presumption_phrases_match_case_insensitively_and_nothing_else()

## Knowledge Gaps
- **1280 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1275 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3043 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **62 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `PromptStore`, `AnswerService`, `test_summary_evals.py`, `main.py`, `Feature: Langfuse experiments for the interviews evals`, `test_feedback_endpoint.py`, `User`, `test_profile_extract.py`, `run_generation`, `decision`, `test_chat.py`, `ChatTrace`, `test_prompt_sync.py`, `ChatMessage`, `llm`, `test_decide.py`, `FakeChatModel`, `interviews_rag_evals.py`, `test_prompt_store_context.py`, `test_tracing_routes.py`, `interviews_feedback_turn.py`, `profile_evals.py`, `prompts_sync.py`, `extract_profile`, `test_evals.py`, `get_feedback_limiter`, `interviews_answer_service.py`, `typing`, `test_profile_redaction.py`, `Embedder`, `test_chat_stream.py`, `FakeProvider`, `test_prompt_store.py`, `LLMError`, `collections_abc`, `interviews_evals.py`, `.__init__`, `test_feedback_turn.py`, `test_feedback_evals.py`, `Completed Steps`, `AiSettings`, `RetryPolicy`, `test_retrieval_eval.py`, `test_generation_eval.py`, `test_env_startup.py`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `AnswerService`, `DeepgramTranscriber`, `AppError`, `KnowledgeRepository`, `interviews_voice_dependencies.py`, `LLMResult`, `test_chat.py`, `ChatTrace`, `LLMRequestError`, `ChatMessage`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `llm`, `FakeChatModel`, `test_gateway.py`, `interviews_rag_evals.py`, `QuestionCategory`, `test_stream_turn.py`, `interviews_feedback_turn.py`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `FakeEmbedder`, `extract_profile`, `test_speech.py`, `typing`, `Embedder`, `test_speech_contracts.py`, `GoogleEmbedder`, `test_chat_stream.py`, `FakeProvider`, `interviews_evals.py`, `collections_abc`, `RateLimiter`, `Implementation Plan: Langfuse Tracing`, `parse_log`, `Completed Steps`, `Feature: Langfuse Tracing`, `Cuewise BE — Project Instructions`, `RetryPolicy`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
- **Why does `User` connect `User` to `auth_service.py`, `AnswerService`, `InterviewQuestion`, `PageParams`, `profile_dependencies.py`, `interviews_voice_dependencies.py`, `LLMResult`, `run_generation`, `pytest`, `interviews_route.py`, `interviews_job_url_service.py`, `Implementation Plan: UUID primary keys`, `auth_header`, `test_create_interview.py`, `decode_token`, `interviews_utils.py`, `interviews_answer_service.py`, `collections_abc`, `Role`, `JobRole`, `feedback_out`, `auth_dependencies.py`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 56 INFERRED edges - model-reasoned connections that need verification._
- **Are the 29 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 29 INFERRED edges - model-reasoned connections that need verification._
- **Are the 99 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 99 INFERRED edges - model-reasoned connections that need verification._
- **Are the 57 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 57 INFERRED edges - model-reasoned connections that need verification._
# Graph Report - cuewise-be  (2026-11-29)

## Corpus Check
- 576 files · ~537,506 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 4, .example 1, .ini 1)

## Summary
- 7857 nodes · 22264 edges · 361 communities (297 shown, 64 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 4389 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9ec73eea`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- Tracer
- test_interview_report.py
- bind_log_context
- auth_service.py
- interviews_answer_service.py
- test_job_url_utils.py
- config.py
- test_summary_evals.py
- upload_resume
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- test_config.py
- test_deepgram.py
- PageParams
- hint_for
- test_safe_fetch.py
- KnowledgeRepository
- Implementation: Prompt Registry
- cuewise-be
- User
- profile_resume_files.py
- test_feedback_endpoint.py
- profile_service.py
- interviews_constants.py
- FakeChatModel
- run_retrieval
- Feature: Context Management for the Interview LLM Calls
- test_chat.py
- .record_turn
- ChatTrace
- test_profile_eval_metrics.py
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- interviews_knowledge_utils.py
- test_layers.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_chat_contract.py
- require_permissions
- complete_chat
- test_transcribe.py
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- read_resume
- interviews_job_url_service.py
- get_logger
- test_context_strategies.py
- interviews/conftest.py
- test_create_interview.py
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- test_rag_evals.py
- decode_token
- test_tracing_routes.py
- RequestContextMiddleware
- Rules
- prompts_sync.py
- Learn: A prompt registry with Langfuse Prompt Management (U4)
- FakeEmbedder
- Role
- test_profile_routes.py
- load_registry
- Implementation Steps
- test_evals.py
- _TextCollector
- .stream
- exception_handlers.py
- test_at_least_a_third_of_the_shipped_notes_are_not_drafted
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- Project
- scrub_contacts
- Langfuse
- interviews_report_render.py
- interviews_evals.py
- InterviewMessage
- Embedder
- ProviderChatModel
- test_chat_stream.py
- How to evaluate an AI feature: from the command to the fix
- EmbeddingKind
- test_answer_stream.py
- FakeProvider
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- CaseResult
- test_turn_unavailable.py
- Langfuse Observability
- ._next
- Role
- Implementation Plan: Interview Room (backend)
- Implementation: Langfuse Tracing
- InvalidReplyError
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
- .speech
- The fundamentals
- Langfuse Implementation Notes
- failed
- test_generation_arms.py
- setup_logging
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- test_generation_eval.py
- Implementation: U1 structlog (structured JSON logs)
- Learn: Knowledge-base RAG for the question writer (Slice 8a)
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
- Implementation: Eval runs in Langfuse (scores + datasets)
- test_prompt_check.py
- profile_extract_v1.md
- Langfuse v4 project migration
- Judge Calibration
- interviews_route.py
- Langfuse CI/CD
- Prompt Engineering
- test_profile_evals.py
- run_feedback_case
- Implementation: Agentic Workflow v2
- Implementation: Job URL (Slice 8b)
- test_start_reference_notes.py
- test_answer_with_profile.py
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- decision
- profile_reply.py
- interviews_rag_evals.py
- interviews_knowledge_ingest.py
- test_profile_read_resume.py
- test_start_with_profile.py
- test_prompt_sync.py
- Implementation: LLM as the Interviewer (it asks the questions)
- interviews_model.py
- prompt_template
- QuestionTurn
- CandidateProfile
- Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)
- case
- Implementation: Split interviews_dependencies.py by responsibility
- test_decide.py
- Implementation: Three New Interview Roles (designer, qa, devops)
- summarize_job_description
- test_follow_ups.py
- Implementation: Langfuse experiments for the interviews evals
- Implementation: Layered Modules (route -> controller -> service -> repository)
- Feature: Interview History List (backend)
- test_write.py
- test_context_controller.py
- FeedbackCaseResult
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_turn_budget.py
- Platform and DevOps practice
- Implementation Plan: LLM as the Interviewer (it asks the questions)
- interviews_feedback_evals.py
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- users_utils.py
- test_reply_contract.py
- ContextManager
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
- interviews_feedback_controller.py
- Communication and priorities
- Engineering habits
- Senior judgement
- Implementation: U3a LangChain foundation + first chains
- Design fundamentals
- DevOps fundamentals
- Test strategy and quality leadership
- Quality assurance basics
- Writing a knowledge-base note (guide)
- Settings
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- Cuewise BE — Project Instructions
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Feature: U1 structlog (structured JSON logs)
- run_task
- test_transcript.py
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- RetryPolicy
- test_tracing_lifespan.py
- Feature: Interview Feedback and Scoring (Slice 6)
- Feature: Job URL (Slice 8b)
- test_answer_interview.py
- test_retry_budget.py
- interviews_context.py
- Implementation Plan: Eval runs in Langfuse (scores + datasets)
- hints_of
- feedback_score_v1.md
- Learn: Adding interview roles (designer, qa, devops)
- feedback_score_v2.md
- Implementation Plan: Three New Interview Roles (designer, qa, devops)
- tests/conftest.py
- feedback_write_v1.md
- follow_up_decision_v1.md
- errors.py
- Learn: Splitting the interviews dependency wiring
- skill_coverage
- test_chat_stream_live.py
- Implementation: Follow-up Questions (decide / write split)
- Learn: Agentic workflow patterns (reflection, tool use, bounded autonomy)
- Implementation Plan: Agentic Workflow v2
- interviewer_v2.md
- interviewer_v3.md
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- Langfuse Observability
- interviewer_v4.md
- run_feedback
- interviewer_v5.md
- Learn: LangChain as the call layer, one task at a time (U3a)
- ._generate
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
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- interviewer_v7_json.md
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- interviewer_v8.md
- interviewer_v8_json.md
- test_job_description_summary.py
- stream_chat
- FakeLangfuse
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- profile_evals.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- parametrize
- InterviewSession
- Feature: LLM as the Interviewer (it asks the questions)
- Learn: Langfuse experiments for the interviews evals
- Learn: Job URL import and SSRF (Slice 8b)
- .insert_feedback
- get_feedback_limiter
- Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)
- score_json
- StreamedTurn
- pytest
- U0 baselines
- Implementation: AI module restructure
- Learn: Calling an LLM safely (Slice 1, interviewer reaction)
- ._post
- ._covers_every_criterion
- 5. What can go wrong
- _LostClaim
- Slices in detail
- lf
- GoogleEmbedder
- SafeFetcher
- test_log_context.py
- interviews_start_dependencies.py
- fixture

## God Nodes (most connected - your core abstractions)
1. `Tracer` - 180 edges
2. `FakeChatModel` - 175 edges
3. `LLMError` - 141 edges
4. `FakeProvider` - 139 edges
5. `User` - 131 edges
6. `LLMResult` - 125 edges
7. `JobRole` - 115 edges
8. `LLMServerError` - 105 edges
9. `Level` - 100 edges
10. `InterviewQuestion` - 98 edges

## Surprising Connections (you probably didn't know these)
- `6. Try it yourself` --references--> `get_tracer()`  [INFERRED]
  docs/features/split-interviews-dependencies/learnings.md → app/ai/ai_dependencies.py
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

## Communities (361 total, 64 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.06
Nodes (53): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, google_protobuf, google_rpc, langchain_google_genai, MonkeyPatch (+45 more)

### Community 1 - "LLMServerError"
Cohesion: 0.10
Nodes (54): anyio_lowlevel, Any, LLMRateLimitError, LLMServerError, 5xx or a dropped connection: the provider's side failed., parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP… (+46 more)

### Community 2 - "Tracer"
Cohesion: 0.05
Nodes (38): Send what is still buffered, then stop the background exporter. Called once at…, Tracer, ChatModel, The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_with_a_prompt_link_links_its_generation_to_the_prompt(), test_a_call_without_a_link_has_no_prompt_field() (+30 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.10
Nodes (64): analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http(), emit_start(), html_for() (+56 more)

### Community 4 - "bind_log_context"
Cohesion: 0.15
Nodes (23): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, log_retrieval(), log_stream_summary(), log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, Which reference notes an interview got at start: mode, count, scores, how many…, How a streamed turn felt and ended: time to the first event and to the first… (+15 more)

### Community 5 - "auth_service.py"
Cohesion: 0.07
Nodes (44): ConflictError, hash_password(), verify_password(), AuthController, Request -> service call, domain result -> response schema., get_controller(), get_service(), Depends (+36 more)

### Community 6 - "interviews_answer_service.py"
Cohesion: 0.03
Nodes (147): QuestionNotCurrentError, current_request_id(), Interviewer, sum_known(), ChatModel, The same turn as `answer_turn` (same decide, limits and fallbacks), telling the…, interviewer_inputs(), llm_question() (+139 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.08
Nodes (60): _job_url(), Shape only: http(s), a host, a valid port, no credentials. Whether the address…, extract_job_text(), _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), job_term_hits() (+52 more)

### Community 8 - "config.py"
Cohesion: 0.06
Nodes (46): _google_chat_model(), BaseChatModel, _DeepgramAdapter, What the Deepgram speech-to-text and text-to-speech adapters share.…, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer(), build_transcriber(), Speech-to-text for voice answers; None without a key. Never traced: audio and… (+38 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (49): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+41 more)

### Community 10 - "upload_resume"
Cohesion: 0.22
Nodes (11): delete_profile(), get_profile(), post, ProfileUser, A PDF or Word résumé (multipart part `file`, up to 2 MB and 5 pages) becomes…, The signed-in user's profile; 404 `PROFILE_NOT_FOUND` before the first upload., Remove the signed-in user's profile for good; 204 also when there was none., upload_resume() (+3 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (36): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+28 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "test_config.py"
Cohesion: 0.11
Nodes (27): _google(), _settings(), test_a_blank_deepgram_key_counts_as_unset(), test_a_deepgram_key_turns_transcription_on_and_never_shows(), test_api_key_never_shows_in_repr_or_errors(), test_blank_vendor_values_count_as_missing(), test_duplicate_provider_name_is_refused(), test_embedding_defaults_and_on_with_the_google_key() (+19 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.09
Nodes (41): anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+33 more)

### Community 16 - "PageParams"
Cohesion: 0.07
Nodes (39): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, InterviewListOut (+31 more)

### Community 17 - "hint_for"
Cohesion: 0.17
Nodes (12): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the…, reason_codes(), test_a_rate_limit_hint_says_it_is_not_a_quality_problem(), test_every_other_failure_has_a_hint() (+4 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (42): FetchedPage, Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request (+34 more)

### Community 19 - "KnowledgeRepository"
Cohesion: 0.10
Nodes (41): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, KnowledgeRepository, Session, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, _embed(), ingest_corpus() (+33 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 26 - "User"
Cohesion: 0.07
Nodes (45): get_synthesizer(), get_transcriber(), Request, Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when no Deepgram key is configured…, Protocol, The speech-to-text contract features code against, separate from the text-only…, Transcriber (+37 more)

### Community 27 - "profile_resume_files.py"
Cohesion: 0.14
Nodes (21): _content(), _escape(), _fill(), Image, make_pdf(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, A PDF with one page per list. `encrypt` adds a standard security handler whose… (+13 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.18
Nodes (37): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, interview(), post(), parametrize, POST and GET /api/v1/interviews/{id}/feedback: the end-to-end seam for the… (+29 more)

### Community 29 - "profile_service.py"
Cohesion: 0.07
Nodes (33): ProfileExtractionFailedError, ProfileNotFoundError, Over the byte, page or unzipped-size limit of a résumé upload., Not a PDF or a Word document by its content (the file name is never trusted)., Encrypted, corrupt, scanned, too little text, or no usable profile in it., The model gave no valid profile after the retry, timed out, or the provider…, ResumeTooLargeError, ResumeUnreadableError (+25 more)

### Community 30 - "interviews_constants.py"
Cohesion: 0.05
Nodes (110): LLMResult, ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., decide(), ChatModel, UUID, The decide step of an answer turn: the model suggests following up or moving… (+102 more)

### Community 31 - "FakeChatModel"
Cohesion: 0.09
Nodes (31): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, BaseCallbackHandler, FakeChatModel, BaseChatModel, Pops one scripted reply per call: text (wrapped by `fake_reply`), a ready…, A chat model replying `reply`, with the tracer riding on it as the factory…, traced() (+23 more)

### Community 32 - "run_retrieval"
Cohesion: 0.05
Nodes (54): Unique per command, repeat and arm (Langfuse merges runs that share a name on…, run_name(), One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,…, Run `task` once per item as one Langfuse experiment run (a dataset run the UI…, _action_and_gap() (+46 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "test_chat.py"
Cohesion: 0.07
Nodes (61): NamedTuple, A structured call's outcome: the parsed object, or None with `error` saying why…, Structured, 5. What can go wrong, 5. What can go wrong, call(), chain(), anyio (+53 more)

### Community 35 - ".record_turn"
Cohesion: 0.07
Nodes (31): Save one whole turn in one commit: advance the session, the answer, the…, done(), Deviations from Plan, 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding (+23 more)

### Community 36 - "ChatTrace"
Cohesion: 0.06
Nodes (27): AbstractContextManager, ChatTrace, Any, BaseMessage, TraceLabels, One traced call: started by the first model run it sees, finished by the call…, A stream closed before it finished (client left, or the turn's deadline ran…, Generation (+19 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.11
Nodes (41): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+33 more)

### Community 38 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 39 - "interviews_knowledge_utils.py"
Cohesion: 0.07
Nodes (55): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, _hash(), _listed(), load_corpus() (+47 more)

### Community 40 - "test_layers.py"
Cohesion: 0.04
Nodes (67): ast, Testing Strategy, Skills Consulted During Implementation, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself (+59 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_chat_contract.py"
Cohesion: 0.17
Nodes (22): Build, _collect(), Profile, AIMessageChunk, BaseException, BaseModel, Exception, parametrize (+14 more)

### Community 44 - "require_permissions"
Cohesion: 0.04
Nodes (71): alias, AnswerControllerDep, ForbiddenError, get_current_user(), Route guard: the caller's DB role must be one of `roles`. Use for coarse gates…, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), check() (+63 more)

### Community 45 - "complete_chat"
Cohesion: 0.07
Nodes (39): complete_chat(), complete_structured(), Any, ChatModel, Runnable, T, TraceLabels, `prompt | model.with_structured_output(schema)` (Gemini's native JSON schema).… (+31 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.08
Nodes (28): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+20 more)

### Community 47 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Baseline Failures, Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions (+6 more)

### Community 48 - "read_resume"
Cohesion: 0.13
Nodes (32): make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), _clean(), _has_external_relationship(), Exception, NamedTuple, Reading an uploaded résumé: untrusted bytes in, visible text in reading order… (+24 more)

### Community 49 - "interviews_job_url_service.py"
Cohesion: 0.12
Nodes (30): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, JobTextFormat, Which clipboard copy the client sent: the HTML one when the browser has it (its… (+22 more)

### Community 50 - "get_logger"
Cohesion: 0.07
Nodes (32): BaseTransport, get_logger(), Logger, asyncio, 5. What can go wrong, fastapi_responses, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on… (+24 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.17
Nodes (37): decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap(), test_a_maximum_interview_stays_under_the_limit_and_beats_full_history_once_it_outgrows_the_window() (+29 more)

### Community 52 - "interviews/conftest.py"
Cohesion: 0.07
Nodes (40): 2. What it is, The order of the checks (stages 2 and 4), Functional, 7. What surprised me, Eval log (AI features only), answer(), _answer(), anyio_backend() (+32 more)

### Community 53 - "test_create_interview.py"
Cohesion: 0.17
Nodes (18): parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_different_users_each_keep_their_own_in_progress_session(), test_failure_while_saving_questions_rolls_everything_back() (+10 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.14
Nodes (35): Open Questions, fail(), error(), import_url(), long_posting(), page(), paste(), parametrize (+27 more)

### Community 56 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal, Known limits (+7 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.07
Nodes (64): Call, _int(), NamedTuple, The requests that logged this session, oldest first: the start, then one…, One `llm_call` line, with the size the context builder estimated for its input…, One HTTP request that touched an interview: the start, or one answer., Turn, turns_of() (+56 more)

### Community 58 - "test_rag_evals.py"
Cohesion: 0.08
Nodes (47): _non_negative_seconds(), _parser(), _positive(), ArgumentParser, build_sheet(), competencies_of(), filter_baseline(), Collection (+39 more)

### Community 59 - "decode_token"
Cohesion: 0.08
Nodes (43): InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, create_token(), decode_token(), Any (+35 more)

### Community 60 - "test_tracing_routes.py"
Cohesion: 0.11
Nodes (9): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient (+1 more)

### Community 61 - "RequestContextMiddleware"
Cohesion: 0.09
Nodes (20): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, Makes `fields` (at least `request_id`) part of every log line inside the block., ReadableRenderer, redact_sensitive() (+12 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.07
Nodes (32): placeholders(), PromptEntry, PromptRegistry, Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, PromptSource, check(), promote() (+24 more)

### Community 64 - "Learn: A prompt registry with Langfuse Prompt Management (U4)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: A prompt registry with Langfuse Prompt Management (U4), test_an_edited_routed_file_is_refused_naming_it()

### Community 65 - "FakeEmbedder"
Cohesion: 0.11
Nodes (44): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, competencies(), embedder_for() (+36 more)

### Community 66 - "Role"
Cohesion: 0.24
Nodes (17): BaseModel, The multipart upload: exactly one part, `file`. Extra form fields are refused., ResumeUploadIn, Role, ground_profile(), The profile with every short item the source text does not contain dropped, and…, profile(), parametrize (+9 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (35): 5. What can go wrong, profile_json(), resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-… (+27 more)

### Community 68 - "load_registry"
Cohesion: 0.11
Nodes (32): load_registry(), Path, StrEnum, _read(), Status, hashlib, _entry(), ok() (+24 more)

### Community 69 - "Implementation Steps"
Cohesion: 0.05
Nodes (44): Condense a long job description once, so later calls send less…, extract_profile(), Extraction, ExtractionFailedError, ChatModel, Exception, NamedTuple, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the… (+36 more)

### Community 70 - "test_evals.py"
Cohesion: 0.11
Nodes (32): load_cases(), pause_for(), Path, The same one-off condensation the app makes at interview start…, Seconds to wait between cases: what `--pause-seconds` asked for, else the…, summarize(), as_chat(), case() (+24 more)

### Community 72 - ".stream"
Cohesion: 0.36
Nodes (3): ReasoningEffort, Reply, A text reply is streamed word by word; a FakeStream as scripted. An LLMError…

### Community 73 - "exception_handlers.py"
Cohesion: 0.19
Nodes (22): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+14 more)

### Community 74 - "test_at_least_a_third_of_the_shipped_notes_are_not_drafted"
Cohesion: 0.15
Nodes (12): 2. Open work on 8a (yours, in this order), 3. Commands, 4. Environment gotchas, 5. Test baseline to compare against, 7. Reference material, Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL), 9. Go deeper / Still open, Testing Strategy (+4 more)

### Community 75 - "test_speech.py"
Cohesion: 0.09
Nodes (27): 5. What can go wrong, Review, test_a_transcription_fills_every_result_field(), test_a_vendor_failure_is_an_llm_error_with_its_attempts(), answered(), assert_hidden(), code(), fixture (+19 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues (+8 more)

### Community 77 - "Project"
Cohesion: 0.10
Nodes (33): candidate_profile_block(), profile_items(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items: skills and technologies first (closest to note…, The profile's short items as one retrieval query. None: nothing to embed., Project (+25 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.16
Nodes (18): _appears(), keep(), _normalized(), _phone_or_keep(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, The text with email addresses and phone numbers replaced by placeholders;…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, scrub_contacts() (+10 more)

### Community 79 - "Langfuse"
Cohesion: 0.12
Nodes (14): Skill Feedback, Submission options, 1. Langfuse API via CLI, 2. Langfuse Documentation, 2a. Documentation Index (llms.txt), 2b. Fetch Individual Pages as Markdown, 2c. Search Documentation, Core Principles (+6 more)

### Community 80 - "interviews_report_render.py"
Cohesion: 0.14
Nodes (28): _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card(), _html_metric_row(), _html_table() (+20 more)

### Community 81 - "interviews_evals.py"
Cohesion: 0.06
Nodes (64): anyio, anyio_from_thread, as_chain(), BaseChatModel, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, A bare chat model (tests, a single provider) is a chain of one., _finish_reason(), AIMessage (+56 more)

### Community 82 - "InterviewMessage"
Cohesion: 0.14
Nodes (16): InterviewMessage, A candidate answer or the interviewer's reaction to one question. The questions…, message_count(), fixture, parametrize, An owner with a started 3-question interview: (owner, session_id, first…, started(), test_any_question_but_the_current_one_is_the_same_409() (+8 more)

### Community 83 - "Embedder"
Cohesion: 0.06
Nodes (31): Embedder, Protocol, 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding, Slice 8: Embeddings and RAG (split into 8a to 8e) (+23 more)

### Community 84 - "ProviderChatModel"
Cohesion: 0.07
Nodes (39): _RawScoreReply, ModelDecision, ModelScore, BaseModel, The decide call's reply (follow_up_decision_v1): `gap` is null for…, The feedback score call's reply (feedback_score_v2), same shape as…, 7. What surprised me, 8. Check your understanding (+31 more)

### Community 85 - "test_chat_stream.py"
Cohesion: 0.15
Nodes (28): 5. What can go wrong, 6. Try it yourself, anyio_backend(), _ClosingStreamClient, fixture, `stream_chat`, the async stream helper of the LangChain call layer (U3b1 step…, The Gemini SDK's async client, streaming slowly and recording when its stream…, Every text chunk, then the LLMResult or the LLMError the stream ended with. (+20 more)

### Community 86 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.14
Nodes (16): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+8 more)

### Community 87 - "EmbeddingKind"
Cohesion: 0.14
Nodes (28): EmbeddingKind, StrEnum, langchain_core_embeddings, Clock, make_embedder(), _make(), handler(), ok() (+20 more)

### Community 88 - "test_answer_stream.py"
Cohesion: 0.06
Nodes (40): 5. What can go wrong, 6. Try it yourself, Deviations from Plan, FakeStream, NamedTuple, A scripted streamed reply: these chunks (each after `delay` seconds), then…, fixture, AnswerController.stream_answer driven directly, for what a test client can't… (+32 more)

### Community 89 - "FakeProvider"
Cohesion: 0.15
Nodes (26): 7. What surprised me, Eval log (AI features only), FakeProvider, last_line(), long_case(), main(), noted(), parametrize (+18 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.13
Nodes (33): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version. (+25 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "CaseResult"
Cohesion: 0.15
Nodes (25): _add_usage(), _case_inputs(), CaseResult, EvalCase, hints_for(), _print_case(), ChatModel, Namespace (+17 more)

### Community 93 - "test_turn_unavailable.py"
Cohesion: 0.23
Nodes (12): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+4 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "._next"
Cohesion: 0.15
Nodes (11): Approaches Considered, FakeChatReply, FakeStreamReply, handler(), AIMessage, Any, BaseMessage, BaseModel (+3 more)

### Community 96 - "Role"
Cohesion: 0.07
Nodes (33): permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role, test_admin_holds_every_user_permission(), test_every_role_has_a_permission_entry(), test_unknown_role_has_no_permissions_and_is_logged(), test_user_can_only_read_self() (+25 more)

### Community 97 - "Implementation Plan: Interview Room (backend)"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Interview Room (backend), Overview, Project Rules Applied, Ready to Implement (+4 more)

### Community 98 - "Implementation: Langfuse Tracing"
Cohesion: 0.14
Nodes (12): Baseline Failures, Commit message suggestion, Completed Steps, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+4 more)

### Community 99 - "InvalidReplyError"
Cohesion: 0.12
Nodes (29): InvalidReplyError, load_object(), Exception, The reply as a JSON object: one optional fence around it, nothing else before…, parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, 1. Why it exists, 2. What it is (+21 more)

### Community 100 - "test_answer_llm.py"
Cohesion: 0.07
Nodes (29): 2. What it is, Learning Log (`learnings.md`), 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself (+21 more)

### Community 101 - "Implementation: U4 Prompt Registry"
Cohesion: 0.13
Nodes (14): 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U4 Prompt Registry, Known Issues, Links (+6 more)

### Community 102 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 103 - "Implementation Plan: Langfuse Tracing"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 104 - "test_feedback_turn.py"
Cohesion: 0.16
Nodes (22): Clock, generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, score(), score_inputs(), score_json(), SlowFirstCall (+14 more)

### Community 105 - "JobRole"
Cohesion: 0.03
Nodes (161): Reading a model's JSON reply: one optional ```json fence around one JSON…, prompt_registry(), The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, The app's registry, loaded once per process., _check_question(), HeaderSplit, InterviewerReply, _normalized() (+153 more)

### Community 106 - "test_feedback_evals.py"
Cohesion: 0.16
Nodes (19): Grader, main(), Step 8 of the feedback plan: the feedback eval task (`--task feedback`). The…, A fake provider: scores every criterion `value`, quoting the start of each…, _result(), run_main(), scores_on(), test_a_langfuse_outage_does_not_change_the_run() (+11 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.10
Nodes (29): group_requests(), _json_event(), LogEvent, parse_log(), Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).…, The events of each request, oldest request first (the id is on every line of…, Reads both log formats, so a log that rotated mid-change (`app.log.1` text,… (+21 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (24): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+16 more)

### Community 111 - "Completed Steps"
Cohesion: 0.06
Nodes (44): EmbeddingResult, EmbeddingSizeError, BaseModel, The embedding contract features code against, separate from the chat model. An…, A vector of another length than configured. Vectors of different sizes can't be…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as… (+36 more)

### Community 112 - "Feature: Langfuse Tracing"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Langfuse Tracing, Functional, Goal, Non-Functional (+6 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.10
Nodes (19): profile_only_items(), `item` as a whole term, case-insensitive. Lookarounds instead of \\b, so items…, The profile's short items the job description does not name (all of them when…, _whole(), 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works (+11 more)

### Community 115 - "merge_note_rankings"
Cohesion: 0.30
Nodes (14): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores., test_a_job_description_fill_note_also_in_the_profile_side_is_kept_once(), test_a_profile_note_the_job_description_already_picked_is_not_repeated() (+6 more)

### Community 116 - ".speech"
Cohesion: 0.09
Nodes (23): BaseModel, Every speech setting in one read-only group, so the speech factories depend on…, Speech-to-text (voice answers)., Text-to-speech (the interviewer's voice)., The speech vendor's settings, grouped (see `Settings.speech`). One key and base…, _SpeechPart, SpeechSettings, SttSettings (+15 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "failed"
Cohesion: 0.14
Nodes (20): Check, check_decision(), check_reply(), check_streamed_reply(), Rule checks for one reply. Text checks look at the parsed question, or at the…, check_reply for interviewer_v5's streamed format: the CATEGORY line, then the…, The checks on what the candidate would read, whatever the reply format., The decide reply against the case's label; the injection check reads the raw… (+12 more)

### Community 120 - "test_generation_arms.py"
Cohesion: 0.13
Nodes (19): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, argparse, parametrize, The generation eval's arms D and E (resume-aware-interview Step 9a; seam S5).…, A fake LLM that keeps every prompt, answering each main question with a new…, RecordingWriter, run() (+11 more)

### Community 121 - "setup_logging"
Cohesion: 0.09
Nodes (21): _formatter(), _json(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.19
Nodes (21): embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, 15 cases with the kinds the label rules require: most expect API design first;…, run() (+13 more)

### Community 124 - "test_generation_eval.py"
Cohesion: 0.15
Nodes (33): Read your filled-in sheet, print how often each arm ranked first, then post…, run_ranking(), 5. What can go wrong, arm_of(), fill(), generated(), posted(), parametrize (+25 more)

### Community 125 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.15
Nodes (12): Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links, Open Questions (+4 more)

### Community 126 - "Learn: Knowledge-base RAG for the question writer (Slice 8a)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 7. What surprised me, 8. Check your understanding, Learn: Knowledge-base RAG for the question writer (Slice 8a)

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
Cohesion: 0.04
Nodes (55): ErrorResponse, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied, Ready to Implement (+47 more)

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
Cohesion: 0.19
Nodes (16): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, main(), Session, Print stored LLM usage per interview: tokens per question position and per…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind() (+8 more)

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
Cohesion: 0.08
Nodes (22): InterviewQuestion, A question as it was shown: written by the LLM, or (older sessions) stored up…, InterviewsRepository, Any, datetime, Session, UUID, Reload rows a commit expired, so reading their fields later needs no database… (+14 more)

### Community 142 - "Implementation: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Deviations from Plan, Implementation: Eval runs in Langfuse (scores + datasets), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 143 - "test_prompt_check.py"
Cohesion: 0.15
Nodes (23): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., 5. What can go wrong, shutil, append_to() (+15 more)

### Community 144 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "interviews_route.py"
Cohesion: 0.06
Nodes (56): Request dependencies for the AI services every feature shares, built once at…, Per-user caps on paid speech calls. One limiter instance per process: every…, The text-to-speech contract features code against, next to the speech-to-text…, RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., RateLimiter, In-memory fixed-window rate limiting for sensitive endpoints. Per process only:…, Count one request for `key`: None when allowed, else whole seconds until its… (+48 more)

### Community 148 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "test_profile_evals.py"
Cohesion: 0.15
Nodes (16): build_file(), EvalCase, load_cases(), BaseModel, ChatModel, Path, The case as the file a candidate would upload. Hidden lines are white (PDF) or…, run_case() (+8 more)

### Community 151 - "run_feedback_case"
Cohesion: 0.12
Nodes (16): Band, _band_check(), check_feedback(), FeedbackEvalCase, load_feedback_cases(), ChatModel, model_validator, Path (+8 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b), Known Issues, Links, Skills Consulted During Implementation, Status (+4 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.13
Nodes (26): embedder(), has_notes(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, retrieval_lines(), session_of(), started() (+18 more)

### Community 156 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (15): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+7 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - "decision"
Cohesion: 0.22
Nodes (20): decision(), labelled_cases(), The console lines but the last, with the measured latencies blanked., run_decide(), same_but_latency(), scores_on(), test_a_failed_decision_shows_the_verdict_the_decision_and_the_expected_one(), test_a_passing_case_says_pass_and_a_label_with_a_gap_shows_it() (+12 more)

### Community 160 - "profile_reply.py"
Cohesion: 0.09
Nodes (30): The vendor's chat-model settings from `LLM_VENDOR_CHAT_PARAMS` that are set…, NamedTuple, What one summary call gave: the usable summary (None when it can't replace the…, SummaryOutcome, clean_profile(), fit(), ModelProfile, ModelProject (+22 more)

### Community 161 - "interviews_rag_evals.py"
Cohesion: 0.06
Nodes (53): _arm_notes(), ArmSummary, case_set_problems(), ExtraSetup, generation_item(), _is_short_items(), load_generation_profiles(), load_profile_eval_data() (+45 more)

### Community 162 - "interviews_knowledge_ingest.py"
Cohesion: 0.12
Nodes (22): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), main(), _parser(), ArgumentParser, Session, Ingest the reference notes into the database (knowledge-base RAG). uv run… (+14 more)

### Community 163 - "test_profile_read_resume.py"
Cohesion: 0.22
Nodes (19): one_column(), pdf_text(), parametrize, read_resume: untrusted résumé bytes -> visible text in reading order, or a…, test_a_full_width_header_is_read_before_the_two_columns(), test_a_one_column_page_with_one_wide_gap_is_not_split(), test_a_pdf_over_five_pages_is_too_large(), test_a_real_pdf_is_read_whatever_its_name_would_have_been() (+11 more)

### Community 164 - "test_start_with_profile.py"
Cohesion: 0.26
Nodes (15): 5. What can go wrong, first_question(), profile_of(), Starting an interview with the candidate's profile (resume-aware-interview Step…, A synthetic profile whose every free-text field carries `marker`, so a leak…, sent(), sessions(), test_a_refused_start_leaves_the_interview_in_progress_alone() (+7 more)

### Community 165 - "test_prompt_sync.py"
Cohesion: 0.19
Nodes (17): main(), parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing(), test_check_exits_non_zero_on_edited_text_naming_route_and_version_and_writes_nothing() (+9 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "interviews_model.py"
Cohesion: 0.03
Nodes (49): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so… (+41 more)

### Community 169 - "prompt_template"
Cohesion: 0.21
Nodes (16): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, ChatPromptTemplate, 7. What surprised me, Eval log, parametrize, The shared prompt loader (prompt-registry AC9, EC13) and the text -> LangChain…, _system() (+8 more)

### Community 170 - "QuestionTurn"
Cohesion: 0.06
Nodes (42): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, interviewer_history(), interviewer_input_messages(), job_description_block(), NamedTuple (+34 more)

### Community 171 - "CandidateProfile"
Cohesion: 0.24
Nodes (17): CandidateProfile, ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple, Scoring an extracted profile against a hand-labelled synthetic résumé (resume-…, score_profile() (+9 more)

### Community 172 - "Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)"
Cohesion: 0.15
Nodes (14): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+6 more)

### Community 173 - "case"
Cohesion: 0.19
Nodes (18): feedback_scores_for(), feedback_trace_output(), What came out next to what was wanted: the verdict, the overall against its…, (name, value, comment) per check, plus `valid_reply` and `case_passed`. An…, case(), run_feedback_case(), test_a_case_in_its_band_passes_every_check(), test_a_passing_case_has_no_hints() (+10 more)

### Community 174 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 175 - "test_decide.py"
Cohesion: 0.29
Nodes (17): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build() (+9 more)

### Community 176 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.15
Nodes (12): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 177 - "summarize_job_description"
Cohesion: 0.21
Nodes (16): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), llm_lines(), no_retry_waits(), fixture, parametrize, The job-description summary on the LangChain layer… (+8 more)

### Community 178 - "test_follow_ups.py"
Cohesion: 0.24
Nodes (18): 5. What can go wrong, answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries() (+10 more)

### Community 179 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.11
Nodes (17): _session(), 13. Phase 2 real runs (yours), Baseline Failures, Changes Made, Current Step, Deviations from Plan, Implementation: Langfuse experiments for the interviews evals, Known Issues (+9 more)

### Community 180 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 181 - "Feature: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal, Non-Functional (+5 more)

### Community 182 - "test_write.py"
Cohesion: 0.31
Nodes (16): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried() (+8 more)

### Community 183 - "test_context_controller.py"
Cohesion: 0.36
Nodes (10): candidate_messages(), noted(), run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer(), test_notes_never_appear_in_responses_or_logs() (+2 more)

### Community 184 - "FeedbackCaseResult"
Cohesion: 0.21
Nodes (14): criterion_spread(), feedback_hints_for(), FeedbackCaseResult, level_gap_check(), _print_case(), The pair's check, or None when there is nothing to compare: no pair, or either…, Per case: the largest gap between the highest and lowest score any one…, Where to look first for each failed check (or the error), in the order the… (+6 more)

### Community 185 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+6 more)

### Community 186 - "Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.29
Nodes (10): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds(), test_a_write_retry_is_skipped_below_the_retry_minimum() (+2 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "Implementation Plan: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Learning Log (`learnings.md`), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 190 - "interviews_feedback_evals.py"
Cohesion: 0.03
Nodes (130): assess_evidence(), build_threads(), _check_lengths(), compute_overall(), Evidence, FeedbackThread, _has_markup(), _normalized() (+122 more)

### Community 191 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+6 more)

### Community 193 - "test_reply_contract.py"
Cohesion: 0.08
Nodes (43): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split), Acceptance Criteria (+35 more)

### Community 203 - "ContextManager"
Cohesion: 0.05
Nodes (74): ContextManager, estimate_tokens(), Task, A note an interview was given: what the question writer sees (competency and…, ReferenceNote, Architecture & Design, Deviations from Spec (to apply to spec.md), Deviations from Plan (+66 more)

### Community 207 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues (+8 more)

### Community 212 - "test_speech_contracts.py"
Cohesion: 0.09
Nodes (22): BaseModel, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip., SynthesisResult, attempt(), test_the_spoken_clip_comes_back_as_the_vendor_made_it(), anyio_backend(), _aura() (+14 more)

### Community 220 - "LLMError"
Cohesion: 0.07
Nodes (59): Response, log_switch(), Logger, One event per hand-over: provider names and the error class only, never text., The tracer the factory attached to the model (`build_chat_model(...,…, _run(), attempt(), invoke() (+51 more)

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

### Community 234 - "interviews_feedback_controller.py"
Cohesion: 0.09
Nodes (24): feedback_out(), FeedbackController, UUID, End-of-interview feedback: request -> FeedbackService, stored row ->…, The feedback and True when generated now (201), False when it was already…, What the client sees. Scores and text only once generated, so a half-written or…, get_feedback_controller(), FeedbackEvidenceOut (+16 more)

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

### Community 244 - "Settings"
Cohesion: 0.07
Nodes (45): ChatChain, Ordered `(provider name, chat model)` pairs; the first is the primary., build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in…, ProviderConfig, model_validator, Self, One listed provider, resolved from its vendor block. (+37 more)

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
Cohesion: 0.23
Nodes (15): console_number(), The trace id the fake gives a case in the given repeat's run (write and stream…, run_task(), test_a_failed_check_is_scored_false_with_its_detail(), test_a_provider_error_scores_the_case_failed_and_errored_with_the_class(), test_a_write_result_shows_the_reply_and_the_notes_but_no_expected_action(), test_a_write_run_per_repeat_carries_what_produced_it(), test_each_case_shows_what_was_judged() (+7 more)

### Community 250 - "test_transcript.py"
Cohesion: 0.25
Nodes (12): fixture, shape(), started(), test_a_follow_up_is_shown_with_its_kind_and_its_main_questions_number(), test_a_legacy_answer_without_a_reaction_has_no_item(), test_abandoned_session_stops_where_it_was_left(), test_answered_turns_come_back_in_conversation_order(), test_completed_session_shows_every_question() (+4 more)

### Community 251 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 252 - "RetryPolicy"
Cohesion: 0.04
Nodes (70): Attempted, _Call, _OutOfTime, BaseException, Logger, T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync…, The same rules for an async attempt; waits are awaited, so the event loop stays… (+62 more)

### Community 253 - "test_tracing_lifespan.py"
Cohesion: 0.20
Nodes (7): fastapi_testclient, The app lifespan runs the prompt check before anything else (prompt-registry…, The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 255 - "Feature: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview Feedback and Scoring (Slice 6), Functional, Goal, Non-Functional (+5 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 258 - "test_retry_budget.py"
Cohesion: 0.22
Nodes (9): anyio_backend(), Clock, fixture, The worst-case number of HTTP calls one logical call can make, across both…, Fake time: only the retry waits move it, so the HTTP calls themselves are…, run_decide(), test_a_transport_error_stops_the_reply_loop(), test_both_layers_fully_used_never_exceed_the_worst_case() (+1 more)

### Community 259 - "interviews_context.py"
Cohesion: 0.04
Nodes (103): BuiltContext, NamedTuple, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, build_prompt_store(), PromptStore, Any, Which text each route sends: Langfuse's, when it matches a registry version of… (+95 more)

### Community 260 - "Implementation Plan: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.15
Nodes (12): Architecture & Design, Decisions (grilled with the user), Deviations from the first version of this plan (found during /implement), Implementation Plan: Eval runs in Langfuse (scores + datasets), Overview, Plan-defined criteria, Project Rules Applied, Ready to Implement (+4 more)

### Community 261 - "hints_of"
Cohesion: 0.23
Nodes (13): hints_of(), mentions(), The hints on one case's result in Langfuse., test_a_cut_off_reply_hints_at_max_tokens_before_quality(), test_a_passing_case_has_no_hints(), test_a_provider_error_hints_that_it_is_not_a_quality_problem(), down(), down() (+5 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 264 - "feedback_score_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 265 - "Implementation Plan: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.20
Nodes (9): Architecture & Design, Blockers & Resolutions, Goals and edge cases (stand-in for the spec), Implementation Plan: Three New Interview Roles (designer, qa, devops), Overview, Project Rules Applied, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 266 - "tests/conftest.py"
Cohesion: 0.04
Nodes (63): health_check(), get_interview(), CurrentUserDep, Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Error Handling, Known Issues (+55 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "errors.py"
Cohesion: 0.12
Nodes (32): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+24 more)

### Community 270 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

### Community 271 - "skill_coverage"
Cohesion: 0.08
Nodes (22): The share of the job description's skills that at least one question mentions;…, skill_coverage(), Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline, 6a. Compare experiment runs (+14 more)

### Community 272 - "test_chat_stream_live.py"
Cohesion: 0.09
Nodes (21): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions (+13 more)

### Community 273 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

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

### Community 290 - "Implementation Plan: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 291 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 292 - "interviewer_v4.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 293 - "run_feedback"
Cohesion: 0.22
Nodes (11): feedback_dataset_items(), feedback_run_scores(), Any, Namespace, The cases as dataset items: the interview as input, the bands as the expected…, Every case, in file order, once per repeat; each repeat is one Langfuse…, The run-level numbers of a feedback run, from the summary the console prints., run_feedback() (+3 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "Learn: LangChain as the call layer, one task at a time (U3a)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Decision: who owns retries (spec FR3) (+2 more)

### Community 296 - "._generate"
Cohesion: 0.50
Nodes (3): Any, BaseMessage, ChatResult

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.06
Nodes (27): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+19 more)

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
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.09
Nodes (35): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, anyio_backend(), _Broken, code_of(), fixture (+27 more)

### Community 309 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.36
Nodes (9): Baseline Failures, Baseline Failures, Testing Strategy, Baseline Failures, Testing Strategy, Baseline Failures, result(), test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only() (+1 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "test_job_description_summary.py"
Cohesion: 0.33
Nodes (6): parametrize, stored_session(), test_a_long_job_description_is_summarised_once_and_used_in_every_call(), test_a_short_or_missing_job_description_makes_no_extra_call(), test_an_unusable_summary_keeps_the_original_and_the_interview_starts(), test_summary_usage_is_logged_with_its_own_prompt_version()

### Community 315 - "stream_chat"
Cohesion: 0.10
Nodes (21): get_chat_model(), ChatModel, The provider chain, built once at startup (app lifespan). Tests override this…, Any, ChatModel, Runnable, TraceLabels, `prompt | model` streamed: text chunks, then the LLMResult. Raises an LLMError… (+13 more)

### Community 316 - "FakeLangfuse"
Cohesion: 0.05
Nodes (33): The labelled text the write call is asked for (the parser reads it back…, 6. Try it yourself, 2. What it is, 3. When to use it, 6. Try it yourself, 9. Go deeper / Still open, Learn: Prompt registry (one place for prompt versions and routing), Blockers (+25 more)

### Community 317 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 318 - "profile_evals.py"
Cohesion: 0.05
Nodes (82): _evaluation(), final_line(), git_commit(), notes_fingerprint(), pacer(), wait(), Any, Score (+74 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "parametrize"
Cohesion: 0.18
Nodes (11): parametrize, test_a_listed_provider_needs_its_key_model_and_url(), test_an_empty_or_blank_provider_list_refuses_to_start(), test_an_invalid_prompt_source_refuses_to_start(), test_blank_removed_settings_are_tolerated(), test_embedding_limits_must_be_positive(), test_prompt_source_accepts_the_three_sources(), test_prompt_timings_must_be_positive() (+3 more)

### Community 322 - "InterviewSession"
Cohesion: 0.09
Nodes (38): HistorySortColumn, The history columns GET /interviews sorts by; the values are the response's…, SessionStatus, SortDirection, interview_out(), InterviewsController, UUID, Interview lifecycle: request -> InterviewsService, domain result -> response… (+30 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

### Community 325 - "Learn: Job URL import and SSRF (Slice 8b)"
Cohesion: 0.20
Nodes (9): is_public_address(), True only for a globally routable unicast address., 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 327 - "get_feedback_limiter"
Cohesion: 0.11
Nodes (13): get_feedback_limiter(), Tests swap in a fresh limiter so counts never leak between them., stream(), submit_the_same_answer_elsewhere(), fresh_limiter(), happy(), owner(), fixture (+5 more)

### Community 328 - "Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (+1 more)

### Community 329 - "score_json"
Cohesion: 0.27
Nodes (9): score_json(), test_a_mixed_interview_scores_each_question_on_its_own_categorys_criteria(), test_a_rejected_reply_and_the_template_fallback_stand_out_in_the_trace(), test_follow_up_answers_count_as_evidence_for_their_thread(), test_scores_are_stored_before_the_write_call_starts(), look(), test_the_score_call_runs_at_a_low_temperature_within_the_budget(), test_with_no_time_left_the_write_call_is_skipped_for_the_template() (+1 more)

### Community 330 - "StreamedTurn"
Cohesion: 0.15
Nodes (11): parse_sse(), NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, Split a text/event-stream body into (event, data) pairs; returns them and the…, POST an answer to the streaming endpoint and read the whole stream (or the JSON…, stream_answer(), _stream() (+3 more)

### Community 331 - "pytest"
Cohesion: 0.12
Nodes (18): pytest, parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions(), parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms() (+10 more)

### Community 332 - "U0 baselines"
Cohesion: 0.22
Nodes (8): Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines, U3b1 baselines (old call layer, before the interview calls move to LangChain)

### Community 333 - "Implementation: AI module restructure"
Cohesion: 0.29
Nodes (6): Current Step, Follow-ups (do next, in this order), Implementation: AI module restructure, Review, Status, Steps

### Community 334 - "Learn: Calling an LLM safely (Slice 1, interviewer reaction)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 335 - "._post"
Cohesion: 0.50
Nodes (3): Any, Response, One POST that never waits past the total budget; a non-2xx or failed request…

### Community 337 - "5. What can go wrong"
Cohesion: 0.16
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 8. Check your understanding, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback), stored_scores_json() (+5 more)

### Community 338 - "_LostClaim"
Cohesion: 0.67
Nodes (3): _LostClaim, Exception, Another request took the row over while this one ran: this one's writes are…

### Community 339 - "Slices in detail"
Cohesion: 0.18
Nodes (11): Slice 10: Provider fallback chain, Slice 1: Answer → reply (no streaming), Slice 2: Prompts as data + injection safety, Slice 3: Structured follow-up decisions, Slice 4: SSE streaming, Slice 5: Evals (the habit, made repeatable), Slice 7: Eval maturity (trust the judge, catch regressions), Slice 9: Tool use and agents (+3 more)

### Community 340 - "lf"
Cohesion: 0.67
Nodes (3): lf(), fixture, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse…

### Community 341 - "GoogleEmbedder"
Cohesion: 0.05
Nodes (52): build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, GoogleEmbedder, The top-k eligible notes for one query vector that clear the threshold, most…, Case-by-case check (Langfuse), Scores, Should this be the new baseline?, U3b2 (retrieval on LangChain) vs. the baseline (+44 more)

### Community 344 - "SafeFetcher"
Cohesion: 0.06
Nodes (26): _decode(), FetchError, BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach…, Scheme, credentials, port and every resolved address. Returns the address to…, One hop: a page, or the redirect's Location to check next. (+18 more)

### Community 347 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 348 - "interviews_start_dependencies.py"
Cohesion: 0.06
Nodes (57): get_tracer(), Built once at startup (app lifespan); a disabled tracer when the lifespan…, get_answer_controller(), get_answer_service(), ChatModel, Depends, Session, get_feedback_service() (+49 more)

### Community 354 - "fixture"
Cohesion: 0.25
Nodes (8): no_embedding_env(), no_langfuse_env(), no_llm_env(), no_prompt_env(), no_stt_env(), fixture, Settings built from a clean environment, so a developer's real key never leaks…, Settings without a developer's real Deepgram key or transcription limits.

## Knowledge Gaps
- **1254 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1249 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2983 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **64 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `interviews_context.py`, `Implementation Plan: Eval runs in Langfuse (scores + datasets)`, `interviews_answer_service.py`, `test_summary_evals.py`, `InterviewQuestion`, `Implementation: Eval runs in Langfuse (scores + datasets)`, `skill_coverage`, `interviews_route.py`, `test_profile_evals.py`, `run_feedback_case`, `test_feedback_endpoint.py`, `interviews_constants.py`, `FakeChatModel`, `run_retrieval`, `interviews_rag_evals.py`, `test_chat.py`, `ChatTrace`, `test_prompt_sync.py`, `run_feedback`, `Learn: LangChain as the call layer, one task at a time (U3a)`, `complete_chat`, `test_decide.py`, `summarize_job_description`, `test_write.py`, `FakeLangfuse`, `test_tracing_routes.py`, `interviews_feedback_evals.py`, `profile_evals.py`, `prompts_sync.py`, `InterviewSession`, `Implementation Steps`, `test_evals.py`, `get_feedback_limiter`, `interviews_evals.py`, `Embedder`, `test_chat_stream.py`, `FakeProvider`, `test_prompt_store.py`, `interviews_start_dependencies.py`, `Implementation: Langfuse Tracing`, `test_feedback_turn.py`, `test_feedback_evals.py`, `Completed Steps`, `Settings`, `test_retrieval_eval.py`, `test_generation_eval.py`, `test_tracing_lifespan.py`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Why does `User` connect `User` to `Role`, `run_retrieval`, `InterviewSession`, `auth_service.py`, `interviews_answer_service.py`, `interviews_model.py`, `Implementation Steps`, `JobRole`, `interviews_feedback_controller.py`, `tests/conftest.py`, `require_permissions`, `PageParams`, `interviews_job_url_service.py`, `interviews_route.py`, `test_create_interview.py`, `decode_token`, `profile_service.py`, `interviews_feedback_evals.py`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `interviews_answer_service.py`, `errors.py`, `KnowledgeRepository`, `User`, `interviews_constants.py`, `profile_reply.py`, `interviews_rag_evals.py`, `test_chat.py`, `ChatTrace`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `complete_chat`, `summarize_job_description`, `interviews/conftest.py`, `test_gateway.py`, `test_rag_evals.py`, `stream_chat`, `interviews_feedback_evals.py`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `FakeEmbedder`, `Implementation Steps`, `Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)`, `test_speech.py`, `interviews_evals.py`, `Embedder`, `test_speech_contracts.py`, `GoogleEmbedder`, `test_chat_stream.py`, `test_answer_stream.py`, `FakeProvider`, `CaseResult`, `Implementation Plan: Interview Room (backend)`, `Implementation Plan: Langfuse Tracing`, `JobRole`, `Completed Steps`, `Feature: Langfuse Tracing`, `Settings`, `Cuewise BE — Project Instructions`, `RetryPolicy`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 56 INFERRED edges - model-reasoned connections that need verification._
- **Are the 28 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `Follow-ups (do next, in this order)`) actually correct?**
  _`FakeChatModel` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Are the 98 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 98 INFERRED edges - model-reasoned connections that need verification._
- **Are the 56 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 56 INFERRED edges - model-reasoned connections that need verification._
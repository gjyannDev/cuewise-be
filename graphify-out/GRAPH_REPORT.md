# Graph Report - cuewise-be  (2026-11-29)

## Corpus Check
- 551 files · ~528,941 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 4, .example 1, .ini 1)

## Summary
- 7781 nodes · 22124 edges · 346 communities (300 shown, 46 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 4320 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ad5920b1`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- test_retry.py
- test_profile_eval_metrics.py
- build_chat_model
- test_interview_report.py
- User
- interviews_schema.py
- test_job_url_utils.py
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- test_summary_evals.py
- profile_controller.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- test_config.py
- test_deepgram.py
- pagination.py
- test_feedback_evals.py
- test_safe_fetch.py
- test_knowledge_ingest.py
- Implementation: Prompt Registry
- cuewise-be
- interviews_voice_dependencies.py
- profile_resume_files.py
- test_feedback_endpoint.py
- test_context_strategies.py
- InterviewerInputs
- fake_reply
- Tracer
- Feature: Context Management for the Interview LLM Calls
- test_chat.py
- done
- prompt_template
- test_gateway.py
- test_feedback_contract.py
- interviews_knowledge_utils.py
- test_layers.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_chat_contract.py
- interviews_route.py
- FakeChatModel
- test_transcribe.py
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- test_profile_read_resume.py
- interviews_job_url_service.py
- test_request_context.py
- QuestionCategory
- FollowUpAction
- test_create_interview.py
- test_start_llm.py
- test_job_url.py
- setup_logging
- interviews_report.py
- test_rag_evals.py
- decode_token
- test_tracing_routes.py
- 4. How it works
- Rules
- prompt_registry
- .validate
- FakeEmbedder
- CandidateProfile
- test_profile_routes.py
- PromptStore
- RetryPolicy
- load_registry
- interviews_job_url_utils.py
- FakeProvider
- exception_handlers.py
- Learn: Knowledge-base RAG for the question writer (Slice 8a)
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- test_profile_utils.py
- scrub_contacts
- Langfuse
- interviews_report_render.py
- interviews_evals.py
- InterviewMessage
- Embedder
- Implementation: U3b1 Interview calls on LangChain
- test_generation_eval.py
- Implementation Steps
- EmbeddingKind
- test_answer_stream.py
- FakeClient
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- test_evals.py
- LLMServerError
- Langfuse Observability
- ._next
- test_guards.py
- Implementation Steps
- Implementation: Langfuse Tracing
- parse_profile_reply
- test_answer_llm.py
- Implementation: U4 Prompt Registry
- Implementation: Context Management for the Interview LLM Calls
- LLMResult
- test_reply_contract.py
- interviews_constants.py
- test_stream_turn.py
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- interviews_retrieve.py
- Completed Steps
- Feature: Langfuse Tracing
- Langfuse
- Learn: Résumé-aware interview (Slice 8d)
- ReferenceNote
- test_feedback_turn.py
- The fundamentals
- Langfuse Implementation Notes
- EvalCase
- summarize_job_description
- test_write.py
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- BaseModel
- decision
- Implementation: U1 structlog (structured JSON logs)
- QuestionTurn
- test_profile_redaction.py
- Langfuse Dataset Construction
- Langfuse v4 project migration
- ErrorResponse
- Implementation: Interview History List (backend)
- Judge Calibration
- 4. How it works
- InterviewQuestion
- Blind ranking
- Langfuse CI/CD
- Prompt Engineering
- Implementation Plan: Job URL (Slice 8b)
- Langfuse Implementation Notes
- InterviewsRepository
- Implementation: Eval runs in Langfuse (scores + datasets)
- check_prompts
- profile_extract_v1.md
- Langfuse v4 project migration
- Judge Calibration
- RateLimiter
- Langfuse CI/CD
- Prompt Engineering
- profile_evals.py
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- Implementation: Agentic Workflow v2
- Implementation: Job URL (Slice 8b)
- test_start_reference_notes.py
- test_answer_with_profile.py
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- interviews_context.py
- clean_profile
- interviews_rag_evals.py
- interviews_knowledge_ingest.py
- KnowledgeRepository
- test_start_with_profile.py
- get_logger
- Implementation: LLM as the Interviewer (it asks the questions)
- interviews_model.py
- test_context.py
- test_interviewer_messages.py
- InterviewSession
- Settings
- test_llm_fixture.py
- Implementation: Split interviews_dependencies.py by responsibility
- test_prompt_sync.py
- Implementation: Three New Interview Roles (designer, qa, devops)
- test_decide.py
- test_follow_ups.py
- Implementation: Langfuse experiments for the interviews evals
- Implementation: Layered Modules (route -> controller -> service -> repository)
- Feature: Interview History List (backend)
- get_current_user
- test_context_controller.py
- test_chat_stream_live.py
- Implementation: U2 — One tenacity retry policy for the AI call layer
- Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_turn_budget.py
- Platform and DevOps practice
- Implementation Plan: LLM as the Interviewer (it asks the questions)
- interviews_feedback_service.py
- audio_container
- users_utils.py
- Feature: Follow-up Questions (decide / write split)
- .record_turn
- Implementation: Résumé-aware interview (Slice 8d)
- test_retrieval_eval.py
- test_speech_contracts.py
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
- Feature: Layered Modules (route -> controller -> service -> repository)
- Communication and priorities
- Engineering habits
- Senior judgement
- Implementation: U3a LangChain foundation + first chains
- Design fundamentals
- DevOps fundamentals
- Test strategy and quality leadership
- Quality assurance basics
- Writing a knowledge-base note (guide)
- interviews_answer_service.py
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- Cuewise BE — Project Instructions
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Feature: U1 structlog (structured JSON logs)
- Implementation Plan: Context Management for the Interview LLM Calls
- test_transcript.py
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- LLMError
- test_tracing_lifespan.py
- Implementation Plan: Split interviews_dependencies.py by responsibility
- Feature: Job URL (Slice 8b)
- test_answer_interview.py
- extract_profile
- WindowLedger
- Learn: Résumé upload and the candidate profile (Slice 8c)
- test_list_users.py
- feedback_score_v1.md
- Learn: Adding interview roles (designer, qa, devops)
- feedback_score_v2.md
- Implementation Plan: Three New Interview Roles (designer, qa, devops)
- tests/conftest.py
- feedback_write_v1.md
- follow_up_decision_v1.md
- errors.py
- Learn: Splitting the interviews dependency wiring
- Feature: Langfuse experiments for the interviews evals
- Implementation: Start an Interview (backend)
- Implementation: Follow-up Questions (decide / write split)
- Learn: Agentic workflow patterns (reflection, tool use, bounded autonomy)
- Implementation Plan: Agentic Workflow v2
- interviewer_v2.md
- interviewer_v3.md
- hints_of
- Langfuse Observability
- interviewer_v4.md
- test_reaction_pick.py
- interviewer_v5.md
- Web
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
- _Stt
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- interviewer_v7_json.md
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- interviewer_v8.md
- interviewer_v8_json.md
- chat_fake.py
- deepgram.py
- test_tracing.py
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- test_eval_runs.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- ResumeRefusal
- Learn: Layered architecture (route -> controller -> service -> repository)
- Feature: LLM as the Interviewer (it asks the questions)
- Learn: Langfuse experiments for the interviews evals
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- InterviewFeedback
- RecordingClient
- ChatTrace
- test_a_langfuse_failure_still_runs_every_case_once_and_exits_0
- StreamedTurn
- pytest
- fixture
- 7. What surprised me
- provider.py
- Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)
- ChatMessage
- Slices in detail
- GoogleEmbedder
- safe_fetch.py
- json
- test_log_context.py
- typing
- fixture
- experiments

## God Nodes (most connected - your core abstractions)
1. `Tracer` - 180 edges
2. `FakeChatModel` - 174 edges
3. `LLMError` - 141 edges
4. `FakeProvider` - 137 edges
5. `User` - 131 edges
6. `LLMResult` - 125 edges
7. `JobRole` - 115 edges
8. `LLMServerError` - 105 edges
9. `Level` - 100 edges
10. `InterviewQuestion` - 98 edges

## Surprising Connections (you probably didn't know these)
- `2. What it is` --references--> `ChatChain`  [INFERRED]
  docs/features/u3c-fallback-chain/learnings.md → app/core/ai/chat_chain.py
- `Completed Steps` --references--> `to_llm_error()`  [INFERRED]
  docs/features/u3a-langchain-foundation/task.md → app/core/ai/chat_errors.py
- `Out of Scope` --references--> `FakeChatModel`  [INFERRED]
  docs/features/u4-prompt-registry/spec.md → app/core/ai/chat_fake.py
- `2. What it is` --references--> `ContextManager`  [INFERRED]
  docs/features/context-management/learnings.md → app/core/ai/context.py
- `Trade-offs & Rationale` --references--> `ContextManager`  [INFERRED]
  docs/features/follow-up-questions/plan.md → app/core/ai/context.py

## Import Cycles
- None detected.

## Communities (346 total, 46 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.06
Nodes (53): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, langchain_google_genai, MonkeyPatch, StreamOutcome, _fake_stream() (+45 more)

### Community 1 - "test_retry.py"
Cohesion: 0.14
Nodes (41): anyio_lowlevel, parse_retry_after(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, 5. What can go wrong, anyio_backend(), Clock, make_policy(), anyio (+33 more)

### Community 2 - "test_profile_eval_metrics.py"
Cohesion: 0.09
Nodes (50): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+42 more)

### Community 3 - "build_chat_model"
Cohesion: 0.22
Nodes (18): build_chat_model(), _google_chat_model(), BaseChatModel, The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in…, ProviderConfig, One listed provider, resolved from its vendor block., primary(), fixture (+10 more)

### Community 4 - "test_interview_report.py"
Cohesion: 0.10
Nodes (66): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http() (+58 more)

### Community 5 - "User"
Cohesion: 0.06
Nodes (53): ConflictError, hash_password(), verify_password(), permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role, AuthController (+45 more)

### Community 6 - "interviews_schema.py"
Cohesion: 0.04
Nodes (91): current_request_id(), PageParams, NamedTuple, The SSE event names of a streamed turn: the contract with the client. `done`…, SessionStatus, StreamEvent, answer_out(), AnswerController (+83 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.12
Nodes (37): extract_job_text(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, At most `limit` characters, cut at the last whitespace so no word is split;…, truncate_on_word(), jsonld(), page() (+29 more)

### Community 8 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.09
Nodes (46): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+38 more)

### Community 10 - "profile_controller.py"
Cohesion: 0.14
Nodes (16): _out(), ProfileController, The signed-in user's résumé profile: request -> ProfileService, stored row ->…, delete_profile(), get_profile(), post, ProfileUser, A PDF or Word résumé (multipart part `file`, up to 2 MB and 5 pages) becomes… (+8 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (37): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+29 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "test_config.py"
Cohesion: 0.10
Nodes (38): _google(), parametrize, _settings(), test_a_blank_deepgram_key_counts_as_unset(), test_a_deepgram_key_turns_transcription_on_and_never_shows(), test_a_listed_provider_needs_its_key_model_and_url(), test_an_empty_or_blank_provider_list_refuses_to_start(), test_an_invalid_prompt_source_refuses_to_start() (+30 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.10
Nodes (39): anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+31 more)

### Community 16 - "pagination.py"
Cohesion: 0.11
Nodes (21): Page, page_params(), BaseModel, Query, Offset pagination shared by every list endpoint, so clients see one query…, UsersController, get_controller(), get_service() (+13 more)

### Community 17 - "test_feedback_evals.py"
Cohesion: 0.05
Nodes (74): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, criterion_spread(), feedback_dataset_items(), feedback_hints_for(), feedback_scores_for(), feedback_trace_output(), FeedbackCaseResult (+66 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (42): FetchedPage, Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request (+34 more)

### Community 19 - "test_knowledge_ingest.py"
Cohesion: 0.21
Nodes (23): IngestError, Exception, Ingestion stopped; the message names the chunk (or the setting) and the reason,…, active(), chunks(), corpus(), FailingOn, interview() (+15 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 26 - "interviews_voice_dependencies.py"
Cohesion: 0.09
Nodes (31): NotFoundError, RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., Response, UUID, The interview voice adapter, HTTP side: request -> VoiceService, domain result…, The clip with the media type the synthesizer reported, never a hardcoded one.…, VoiceController (+23 more)

### Community 27 - "profile_resume_files.py"
Cohesion: 0.12
Nodes (30): _content(), _escape(), _fill(), Image, make_pdf(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, A PDF with one page per list. `encrypt` adds a standard security handler whose… (+22 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.18
Nodes (37): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, 5. What can go wrong, happy(), interview(), post(), parametrize, POST and GET /api/v1/interviews/{id}/feedback: the end-to-end seam for the… (+29 more)

### Community 29 - "test_context_strategies.py"
Cohesion: 0.15
Nodes (40): Task, decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap() (+32 more)

### Community 30 - "InterviewerInputs"
Cohesion: 0.07
Nodes (59): InterviewerInputs, Plain values for one interviewer or decide call., Decision, Interviewer, apply_limits(), Deadline, _decision_label(), fail_undecided() (+51 more)

### Community 31 - "fake_reply"
Cohesion: 0.10
Nodes (32): fake_reply(), An AIMessage shaped like Gemini's: usage in `usage_metadata` (None = the vendor…, Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, test_the_provider_that_answered_is_in_the_result_and_the_trace(), _fake(), test_a_structured_reply_is_parsed_into_the_schema_with_usage(), test_a_case_runs_the_apps_summary_call_and_records_its_usage() (+24 more)

### Community 32 - "Tracer"
Cohesion: 0.04
Nodes (53): AbstractContextManager, PromptSource, Generation, Any, TraceLabels, The stream was closed before it finished (client left, or the turn's deadline…, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a… (+45 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "test_chat.py"
Cohesion: 0.07
Nodes (56): NamedTuple, A structured call's outcome: the parsed object, or None with `error` saying why…, Structured, 5. What can go wrong, 5. What can go wrong, call(), chain(), anyio (+48 more)

### Community 35 - "done"
Cohesion: 0.07
Nodes (26): Response, Scheme, credentials, port and every resolved address. Returns the address to…, One hop: a page, or the redirect's Location to check next., done(), Client, Deviations from Plan, 1. Why it exists, 2. What it is (+18 more)

### Community 36 - "prompt_template"
Cohesion: 0.23
Nodes (15): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, test_a_second_task_with_its_own_strategy_leaves_the_first_alone(), build(), parametrize, The shared prompt loader (prompt-registry AC9, EC13) and the text -> LangChain…, _system(), test_a_missing_variable_fails_before_any_model_call_naming_it() (+7 more)

### Community 37 - "test_gateway.py"
Cohesion: 0.13
Nodes (30): FakeTranscriber, Scripted transcripts (text, a full result, or an error), one per call; records…, BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, TranscriptionResult, anyio_backend(), _Broken, code_of() (+22 more)

### Community 38 - "test_feedback_contract.py"
Cohesion: 0.07
Nodes (52): parse_score_reply(), The score call's closed JSON, checked against the interview it scored. Raises…, Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Failures (+44 more)

### Community 39 - "interviews_knowledge_utils.py"
Cohesion: 0.07
Nodes (55): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, _hash(), _listed(), load_corpus() (+47 more)

### Community 40 - "test_layers.py"
Cohesion: 0.09
Nodes (39): ast, 5. What can go wrong, Known Issues, 5. What can go wrong, Layer test and the note parser (step 7), Review, check_core(), check_layers() (+31 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_chat_contract.py"
Cohesion: 0.16
Nodes (23): asyncio, Build, _collect(), Profile, AIMessageChunk, BaseException, BaseModel, Exception (+15 more)

### Community 44 - "interviews_route.py"
Cohesion: 0.09
Nodes (48): alias, AnswerControllerDep, Permission, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), answer_question(), answer_question_stream(), generate_feedback() (+40 more)

### Community 45 - "FakeChatModel"
Cohesion: 0.14
Nodes (33): fake_chunks(), FakeChatModel, BaseChatModel, BaseException, A streamed reply: one chunk per text part, an exception raised where it stands…, Pops one scripted reply per call: text (wrapped by `fake_reply`), a ready…, 1. Why it exists, 5. What can go wrong (+25 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Baseline Failures, Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions (+6 more)

### Community 48 - "test_profile_read_resume.py"
Cohesion: 0.14
Nodes (37): make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), _clean(), NamedTuple, Reading an uploaded résumé: untrusted bytes in, visible text in reading order…, _read_docx(), _read_pdf() (+29 more)

### Community 49 - "interviews_job_url_service.py"
Cohesion: 0.10
Nodes (43): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError (+35 more)

### Community 50 - "test_request_context.py"
Cohesion: 0.07
Nodes (19): Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, Architecture & Design, fastapi_responses, Receive, Scope, Send (+11 more)

### Community 51 - "QuestionCategory"
Cohesion: 0.08
Nodes (48): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, _check_question(), HeaderSplit, InterviewerReply (+40 more)

### Community 52 - "FollowUpAction"
Cohesion: 0.05
Nodes (82): complete_chat(), complete_structured(), Any, Runnable, T, TraceLabels, `prompt | model.with_structured_output(schema)` (Gemini's native JSON schema).…, Run `prompt | model` once under the rules above; raises an LLMError when no… (+74 more)

### Community 53 - "test_create_interview.py"
Cohesion: 0.17
Nodes (18): parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_different_users_each_keep_their_own_in_progress_session(), test_failure_while_saving_questions_rolls_everything_back() (+10 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.18
Nodes (18): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+10 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.15
Nodes (36): 5. What can go wrong, fail(), error(), import_url(), _post(), long_posting(), page(), paste() (+28 more)

### Community 56 - "setup_logging"
Cohesion: 0.05
Nodes (35): _formatter(), _json(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler (+27 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.09
Nodes (55): analyze_interview(), analyze_rollup(), _answer_growth(), _avg(), Bundle, _call_table(), Checks, bad_parent() (+47 more)

### Community 58 - "test_rag_evals.py"
Cohesion: 0.11
Nodes (34): ArmSummary, build_sheet(), competencies_of(), Exception, _ranking(), _rating(), The grading file can't be read; the message starts with the line and gives the…, One interview's keyword scores, for its Langfuse trace: the same rules the arm… (+26 more)

### Community 59 - "decode_token"
Cohesion: 0.09
Nodes (41): InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, create_token(), decode_token(), Any (+33 more)

### Community 60 - "test_tracing_routes.py"
Cohesion: 0.14
Nodes (4): fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, traces()

### Community 61 - "4. How it works"
Cohesion: 0.10
Nodes (22): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, Makes `fields` (at least `request_id`) part of every log line inside the block., ReadableRenderer, redact_sensitive() (+14 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompt_registry"
Cohesion: 0.09
Nodes (36): prompt_registry(), PromptEntry, PromptRegistry, Path, The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, The app's registry, loaded once per process., _read(), check() (+28 more)

### Community 64 - ".validate"
Cohesion: 0.11
Nodes (14): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me (+6 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.12
Nodes (40): EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, competencies(), embedder_for() (+32 more)

### Community 66 - "CandidateProfile"
Cohesion: 0.10
Nodes (41): The contract for the profile-extraction reply, and the check that enforces it.…, CandidateProfile, Project, BaseModel, The candidate profile: what a résumé becomes, what is stored, and what the API…, The multipart upload: exactly one part, `file`. Extra form fields are refused., ResumeUploadIn, Role (+33 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "PromptStore"
Cohesion: 0.13
Nodes (8): PromptStore, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built…, Exactly this registry version's repo file (an eval's `--prompt`, or a test),…, Fetch every served route's label once. A failure or an unmatched text leaves…, repo_prompt_store(), ResolvedPrompt, Review

### Community 69 - "RetryPolicy"
Cohesion: 0.03
Nodes (67): ChatChain, Ordered `(provider name, chat model)` pairs; the first is the primary., BaseModel, Runnable, BaseTransport, Logger, The transport retry rules for one vendor adapter, on tenacity. It holds…, RetryPolicy (+59 more)

### Community 70 - "load_registry"
Cohesion: 0.14
Nodes (29): load_registry(), StrEnum, Status, _entry(), ok(), fixture, The JSON prompt registry: typed lookup and the guards that keep files, hashes,…, Write `<name>.md` files and a registry describing them; `overrides` patches… (+21 more)

### Community 71 - "interviews_job_url_utils.py"
Cohesion: 0.12
Nodes (19): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), job_term_hits(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure… (+11 more)

### Community 72 - "FakeProvider"
Cohesion: 0.13
Nodes (30): Reply, long_case(), main(), noted(), reply(), run_case(), test_a_negative_pause_is_refused(), test_a_passing_case_has_no_hints() (+22 more)

### Community 73 - "exception_handlers.py"
Cohesion: 0.19
Nodes (22): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+14 more)

### Community 74 - "Learn: Knowledge-base RAG for the question writer (Slice 8a)"
Cohesion: 0.14
Nodes (13): 2. Open work on 8a (yours, in this order), 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Knowledge-base RAG for the question writer (Slice 8a) (+5 more)

### Community 75 - "test_speech.py"
Cohesion: 0.08
Nodes (29): 5. What can go wrong, Review, test_any_other_speak_request_failure_is_a_server_error_not_a_crash(), test_every_configurable_encoding_has_a_media_type(), test_a_transcription_fills_every_result_field(), test_a_vendor_failure_is_an_llm_error_with_its_attempts(), answered(), assert_hidden() (+21 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues (+8 more)

### Community 77 - "test_profile_utils.py"
Cohesion: 0.21
Nodes (19): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Testing Strategy, _profile(), resume-aware-interview Step 2 (seam S1): the profile as prompt text and as… (+11 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.24
Nodes (13): _phone_or_keep(), The text with email addresses and phone numbers replaced by placeholders;…, scrub_contacts(), Match, parametrize, scrub_contacts: email addresses and phone numbers removed before the résumé…, test_a_plain_email_is_removed(), test_an_email_with_plus_dots_and_subdomains_is_removed() (+5 more)

### Community 79 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 80 - "interviews_report_render.py"
Cohesion: 0.14
Nodes (27): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+19 more)

### Community 81 - "interviews_evals.py"
Cohesion: 0.04
Nodes (113): anyio_from_thread, ExperimentRun, NamedTuple, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,…, Run `task` once per item as one Langfuse experiment run (a dataset run the UI…, What a recorded experiment run left behind: its name and link, and the trace of…, Run an SDK call; on any failure log what failed (not why: the message could… (+105 more)

### Community 82 - "InterviewMessage"
Cohesion: 0.13
Nodes (17): InterviewMessage, A candidate answer or the interviewer's reaction to one question. The questions…, message_count(), fixture, parametrize, An owner with a started 3-question interview: (owner, session_id, first…, started(), test_any_question_but_the_current_one_is_the_same_409() (+9 more)

### Community 83 - "Embedder"
Cohesion: 0.05
Nodes (40): Embedder, Protocol, The embedding contract features code against, separate from the chat model. An…, 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding (+32 more)

### Community 84 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+5 more)

### Community 85 - "test_generation_eval.py"
Cohesion: 0.08
Nodes (51): parse_arms(), Read your filled-in sheet, print how often each arm ranked first, then post…, `--arms`: comma-separated arm letters (any case), at least two (a ranking…, run_ranking(), parametrize, The generation eval's arms D and E (resume-aware-interview Step 9a; seam S5).…, A fake LLM that keeps every prompt, answering each main question with a new…, RecordingWriter (+43 more)

### Community 86 - "Implementation Steps"
Cohesion: 0.06
Nodes (36): injection_ignored(), The share of the job description's skills that at least one question mentions;…, skill_coverage(), Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline (+28 more)

### Community 87 - "EmbeddingKind"
Cohesion: 0.11
Nodes (34): EmbeddingKind, EmbeddingSizeError, StrEnum, A vector of another length than configured. Vectors of different sizes can't be…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, _degrade_reason(), 5. What can go wrong, 6. Try it yourself (+26 more)

### Community 88 - "test_answer_stream.py"
Cohesion: 0.07
Nodes (23): 6. Try it yourself, assert_one_terminal(), follow_up_json(), message_count(), anyio, fixture, parametrize, POST /interviews/{id}/messages/stream: one answer turn as Server-Sent Events… (+15 more)

### Community 89 - "FakeClient"
Cohesion: 0.09
Nodes (21): The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_with_a_prompt_link_links_its_generation_to_the_prompt(), test_a_call_without_a_link_has_no_prompt_field(), test_a_disabled_tracer_records_nothing(), test_a_failed_call_records_an_error_with_the_error_class(), test_a_langfuse_failure_never_fails_the_call() (+13 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.14
Nodes (31): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+23 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "test_evals.py"
Cohesion: 0.16
Nodes (27): load_cases(), Path, console_number(), The trace id the fake gives a case in the given repeat's run (write and stream…, run_stream_case(), run_task(), test_a_failed_check_is_scored_false_with_its_detail(), test_a_good_streamed_reply_passes_every_check() (+19 more)

### Community 93 - "LLMServerError"
Cohesion: 0.18
Nodes (17): LLMServerError, 5xx or a dropped connection: the provider's side failed., 7. What surprised me, Eval log, assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves… (+9 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "._next"
Cohesion: 0.18
Nodes (10): AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult, FakeChatReply, FakeStreamReply, counting() (+2 more)

### Community 96 - "test_guards.py"
Cohesion: 0.13
Nodes (20): CurrentUserDep, admin_role(), _assert_401(), authenticated(), parametrize, read_and_read_self(), test_bad_tokens_are_token_invalid(), test_expired_token_is_token_expired() (+12 more)

### Community 97 - "Implementation Steps"
Cohesion: 0.06
Nodes (42): DeepgramSynthesizer, DeepgramTranscriber, attempt(), Any, Aura text-to-speech: the text goes in a JSON body, the voice (`model`) and…, build_synthesizer(), build_transcriber(), Speech-to-text for voice answers; None without a key. Never traced: audio and… (+34 more)

### Community 98 - "Implementation: Langfuse Tracing"
Cohesion: 0.17
Nodes (11): Baseline Failures, Commit message suggestion, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 99 - "parse_profile_reply"
Cohesion: 0.29
Nodes (16): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, parametrize, parse_profile_reply: the model's JSON -> a capped, cleaned CandidateProfile, or…, reply(), test_a_fenced_reply_is_read(), test_a_reply_outside_the_schema_is_invalid(), test_a_reply_that_is_not_one_json_object_is_invalid() (+8 more)

### Community 100 - "test_answer_llm.py"
Cohesion: 0.12
Nodes (18): Learning Log (`learnings.md`), 5. What can go wrong, Known Follow-ups (story 3: Chat with the interviewer), Trade-offs & Rationale, itertools, messages(), questions(), Answer every question of a started interview; returns the list of answer… (+10 more)

### Community 101 - "Implementation: U4 Prompt Registry"
Cohesion: 0.11
Nodes (16): The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U4 Prompt Registry (+8 more)

### Community 102 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 103 - "LLMResult"
Cohesion: 0.04
Nodes (81): ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., LLMResult, The labels of one write call. A write whose prompt carries the candidate…, write_trace_labels(), decide(), ChatModel (+73 more)

### Community 104 - "test_reply_contract.py"
Cohesion: 0.22
Nodes (21): parse(), parametrize, reply(), test_a_bad_note_is_dropped_but_the_question_is_kept(), test_a_field_other_than_question_category_and_note_is_still_rejected(), test_a_follow_up_in_a_behavioral_only_interview_keeps_the_behavioral_category(), test_a_follow_up_is_accepted_without_a_category_and_inherits_the_parents(), test_a_follow_up_still_asks_one_question_only() (+13 more)

### Community 105 - "interviews_constants.py"
Cohesion: 0.05
Nodes (93): InterviewType, JobRole, Level, MessageKind, MessageRole, StrEnum, Transcript item kinds: a question comes from interview_questions, the other two…, One line of the chat as the user saw it. Usage metadata (model, tokens) is… (+85 more)

### Community 106 - "test_stream_turn.py"
Cohesion: 0.10
Nodes (49): ActionKnown, Delta, PhaseChanged, NamedTuple, What one answer turn of the LLM interviewer hands around: its action, its…, The turn's final action, sent only once nothing can change it (a follow-up only…, The next chunk of the question being written (shown as it arrives)., The question text streamed so far is taken back: that draft failed, another one… (+41 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.07
Nodes (39): Call, group_requests(), _int(), _json_event(), LogEvent, parse_log(), NamedTuple, Reading the app's own log back: what each request did for an interview, from… (+31 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (24): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+16 more)

### Community 111 - "Completed Steps"
Cohesion: 0.11
Nodes (25): One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, Step, Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip, EligibleChunk, NamedTuple (+17 more)

### Community 112 - "Feature: Langfuse Tracing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: Langfuse Tracing, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+5 more)

### Community 115 - "ReferenceNote"
Cohesion: 0.27
Nodes (16): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, A note an interview was given: what the question writer sees (competency and…, ReferenceNote, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores. (+8 more)

### Community 116 - "test_feedback_turn.py"
Cohesion: 0.16
Nodes (22): Clock, generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, score(), score_inputs(), score_json(), SlowFirstCall (+14 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "EvalCase"
Cohesion: 0.13
Nodes (23): check_decision(), check_reply(), check_streamed_reply(), EvalCase, Rule checks for one reply. Text checks look at the parsed question, or at the…, check_reply for interviewer_v5's streamed format: the CATEGORY line, then the…, The checks on what the candidate would read, whatever the reply format., The decide reply against the case's label; the injection check reads the raw… (+15 more)

### Community 120 - "summarize_job_description"
Cohesion: 0.21
Nodes (16): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), llm_lines(), no_retry_waits(), fixture, parametrize, The job-description summary on the LangChain layer… (+8 more)

### Community 121 - "test_write.py"
Cohesion: 0.31
Nodes (16): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried() (+8 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "BaseModel"
Cohesion: 0.20
Nodes (7): Band, FeedbackEvalQuestion, FeedbackEvalTurn, BaseModel, model_validator, Self, One main question with its follow-ups, as the score call sees a thread.

### Community 124 - "decision"
Cohesion: 0.19
Nodes (23): 5. What can go wrong, Deviations from Plan, decision(), labelled_cases(), The console lines but the last, with the measured latencies blanked., run_decide(), same_but_latency(), scores_on() (+15 more)

### Community 125 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links, Open Questions (+5 more)

### Community 126 - "QuestionTurn"
Cohesion: 0.08
Nodes (50): ContextReport, estimate_tokens(), _log(), interviewer_history(), NamedTuple, QuestionTurn, One answered question as the interviewer LLM sees it (reactions are app copy,…, Answered questions with their answers (and the model's note on each), in… (+42 more)

### Community 127 - "test_profile_redaction.py"
Cohesion: 0.29
Nodes (15): assert_redacted(), assert_traced_in_full(), generations(), inputs(), anyio, resume-aware-interview Step 5: a write whose prompt carries the profile is…, A chat model replying `reply`, with the tracer riding on it as the factory…, run_stream_write() (+7 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "ErrorResponse"
Cohesion: 0.03
Nodes (68): ErrorResponse, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied, Ready to Implement (+60 more)

### Community 131 - "Implementation: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Interview History List (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "4. How it works"
Cohesion: 0.11
Nodes (26): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship(), _hex_lightness() (+18 more)

### Community 134 - "InterviewQuestion"
Cohesion: 0.12
Nodes (26): QuestionSource, Who wrote a stored question: the LLM, or (older sessions, whose questions were…, InterviewQuestion, A question as it was shown: written by the LLM, or (older sessions) stored up…, Every stored question, grouped by interview in creation order (UUIDv7), for the…, build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, main() (+18 more)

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

### Community 140 - "InterviewsRepository"
Cohesion: 0.08
Nodes (24): HistorySortColumn, The history columns GET /interviews sorts by; the values are the response's…, SortDirection, _history_order(), InterviewsRepository, Any, datetime, Session (+16 more)

### Community 142 - "Implementation: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Deviations from Plan, Implementation: Eval runs in Langfuse (scores + datasets), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 143 - "check_prompts"
Cohesion: 0.15
Nodes (26): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 5. What can go wrong (+18 more)

### Community 144 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "RateLimiter"
Cohesion: 0.15
Nodes (16): RateLimiter, Count one request for `key`: None when allowed, else whole seconds until its…, get_resume_limiter(), limit_resume_uploads(), ProfileUser, Tests swap in a fresh limiter so counts never leak between them., Checked before the body is read: every upload is a parse and a model call., Clock (+8 more)

### Community 148 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "profile_evals.py"
Cohesion: 0.09
Nodes (33): pacer(), wait(), `wait()` sleeps `pause` seconds on every call but the first. Called before each…, ProfileScore, NamedTuple, build_file(), case_scores(), CaseResult (+25 more)

### Community 151 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links (+7 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.14
Nodes (25): embedder(), has_notes(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, retrieval_lines(), session_of(), started() (+17 more)

### Community 156 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.08
Nodes (26): BaseModel, Every speech setting in one read-only group, so the speech factories depend on…, Speech-to-text (voice answers)., Text-to-speech (the interviewer's voice)., The speech vendor's settings, grouped (see `Settings.speech`). One key and base…, _SpeechPart, SpeechSettings, SttSettings (+18 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.13
Nodes (14): 9. Review gate (user), Baseline Failures, Changes Made, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links, Open Questions (+6 more)

### Community 159 - "interviews_context.py"
Cohesion: 0.08
Nodes (40): BuiltContext, NamedTuple, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, The route's last good Langfuse text, else its routed repo version. Never does…, _counts(), FeedbackScore, FeedbackWrite (+32 more)

### Community 160 - "clean_profile"
Cohesion: 0.10
Nodes (25): NamedTuple, What one summary call gave: the usable summary (None when it can't replace the…, SummaryOutcome, clean_profile(), fit(), ModelProfile, ModelProject, ModelRole (+17 more)

### Community 161 - "interviews_rag_evals.py"
Cohesion: 0.05
Nodes (75): notes_fingerprint(), A short id for the ingested notes: changes when any note changes, not when the…, _arm_notes(), ArmInterview, case_set_problems(), ExtraSetup, filter_baseline(), generation_item() (+67 more)

### Community 162 - "interviews_knowledge_ingest.py"
Cohesion: 0.10
Nodes (27): build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), main(), _parser(), ArgumentParser (+19 more)

### Community 163 - "KnowledgeRepository"
Cohesion: 0.07
Nodes (33): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, KnowledgeRepository, Session, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, Store one chunk with its scopes, retiring the row it replaces, in one commit (a…, _embed() (+25 more)

### Community 164 - "test_start_with_profile.py"
Cohesion: 0.22
Nodes (17): 5. What can go wrong, embedder(), first_question(), profile_of(), fixture, Starting an interview with the candidate's profile (resume-aware-interview Step…, A synthetic profile whose every free-text field carries `marker`, so a leak…, sent() (+9 more)

### Community 165 - "get_logger"
Cohesion: 0.12
Nodes (32): get_logger(), Logger, render_text(), 5. What can go wrong, structlog, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on…, test_a_key_that_only_contains_a_sensitive_word_is_kept() (+24 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "interviews_model.py"
Cohesion: 0.03
Nodes (69): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so… (+61 more)

### Community 169 - "test_context.py"
Cohesion: 0.10
Nodes (28): langchain_message(), Any, BaseMessage, Our message as a LangChain message object (never a `("role", "text")` tuple:…, What the template sends for `values`, in our message shape: the system text,…, render_messages(), ChatPromptTemplate, Inputs (+20 more)

### Community 170 - "test_interviewer_messages.py"
Cohesion: 0.15
Nodes (20): interviewer_input_messages(), job_description_block(), Untrusted text, fenced as data. Tags inside it are neutralised so it can't…, The interview's reference notes, fenced as data like the job description, most…, Everything after the system prompt: the job description as user data (with the…, reference_notes_block(), Affected Files & Patterns, prompt() (+12 more)

### Community 171 - "InterviewSession"
Cohesion: 0.17
Nodes (17): InterviewSession, Abandon the user's active session and save the new one with its questions and…, 5. What can go wrong, fixture, AnswerController.stream_answer driven directly, for what a test client can't…, A started interview and a controller wired like the app's: returns (controller,…, saved_answers(), summaries() (+9 more)

### Community 172 - "Settings"
Cohesion: 0.08
Nodes (21): Every (path, variant) pair, variant None for a single route., model_validator, Self, The vendor's chat-model settings from `LLM_VENDOR_CHAT_PARAMS` that are set…, Settings, BaseSettings, Acceptance Criteria, Blockers (+13 more)

### Community 173 - "test_llm_fixture.py"
Cohesion: 0.33
Nodes (9): _ask(), parametrize, The `llm` fixture (U3b1): the chat model the app gets serves every task,…, _streamed(), test_a_scripted_error_reaches_the_chat_model_caller_unchanged(), test_one_write_script_serves_blocking_and_streamed_calls_in_order(), test_the_chat_model_routes_by_system_prompt(), test_the_summary_goes_to_its_own_chat_fake() (+1 more)

### Community 174 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 175 - "test_prompt_sync.py"
Cohesion: 0.21
Nodes (15): parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing(), test_check_exits_non_zero_on_edited_text_naming_route_and_version_and_writes_nothing(), test_check_reports_a_routed_version_that_was_never_pushed() (+7 more)

### Community 176 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.15
Nodes (12): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 177 - "test_decide.py"
Cohesion: 0.29
Nodes (17): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build() (+9 more)

### Community 178 - "test_follow_ups.py"
Cohesion: 0.25
Nodes (17): answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries(), test_a_failed_follow_up_write_ends_the_turn_and_saves_nothing() (+9 more)

### Community 179 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): 13. Phase 2 real runs (yours), Baseline Failures, Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions (+6 more)

### Community 180 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 181 - "Feature: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal, Non-Functional (+5 more)

### Community 182 - "get_current_user"
Cohesion: 0.10
Nodes (24): ForbiddenError, get_current_user(), Depends, Route guard: the caller's DB role must be one of `roles`. Use for coarse gates…, check(), require_roles(), check(), AuthServiceDep (+16 more)

### Community 183 - "test_context_controller.py"
Cohesion: 0.36
Nodes (10): candidate_messages(), noted(), run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer(), test_notes_never_appear_in_responses_or_logs() (+2 more)

### Community 184 - "test_chat_stream_live.py"
Cohesion: 0.29
Nodes (7): _model(), AIMessageChunk, Opt-in spike (U3b1 FR1): how the real Gemini chat model streams through…, _stream(), test_stream_usage_and_finish_reason_match_a_blocking_call(), test_tiny_timeout_fails_before_the_first_chunk(), test_whether_the_timeout_bounds_the_whole_stream()

### Community 185 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.12
Nodes (16): 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U2 — One tenacity retry policy for the AI call layer, Known Issues (+8 more)

### Community 186 - "Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.17
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.26
Nodes (11): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, result(), start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds() (+3 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "Implementation Plan: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Learning Log (`learnings.md`), Overview, Project Rules Applied, Ready to Implement (+2 more)

### Community 190 - "interviews_feedback_service.py"
Cohesion: 0.05
Nodes (102): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, FeedbackScoreInputs, FeedbackWriteInputs, NamedTuple (+94 more)

### Community 191 - "audio_container"
Cohesion: 0.28
Nodes (13): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+5 more)

### Community 193 - "Feature: Follow-up Questions (decide / write split)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Follow-up Questions (decide / write split), Functional, Goal, Non-Functional (+6 more)

### Community 203 - ".record_turn"
Cohesion: 0.05
Nodes (41): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, Save one whole turn in one commit: advance the session, the answer, the…, Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Follow-up Questions (decide / write split) (+33 more)

### Community 207 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues (+8 more)

### Community 211 - "test_retrieval_eval.py"
Cohesion: 0.18
Nodes (21): embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, 15 cases with the kinds the label rules require: most expect API design first;…, run() (+13 more)

### Community 212 - "test_speech_contracts.py"
Cohesion: 0.06
Nodes (35): get_synthesizer(), Built once at startup (app lifespan); None when no Deepgram key is configured…, FakeSynthesizer, Scripted clips (bytes, a full result, or an error), one per call; records each…, BaseModel, Protocol, The text-to-speech contract features code against, next to the speech-to-text…, One spoken clip. `content_type` is what the vendor says the audio is: the… (+27 more)

### Community 220 - "LLMBadResponseError"
Cohesion: 0.07
Nodes (51): _from_status(), _google_error(), _mapped(), BaseException, Map what the LangChain/Gemini call layer raises to our LLMError types (spec…, The LLMError for `exc`, with `exc` as its cause. Messages are fixed text: a…, Seconds from the error's `google.rpc.RetryInfo` detail (Google's Retry-After);…, _retry_after() (+43 more)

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

### Community 234 - "Feature: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: Layered Modules (route -> controller -> service -> repository), Goal, Non-Functional, Out of Scope, Problem (+4 more)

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

### Community 244 - "interviews_answer_service.py"
Cohesion: 0.08
Nodes (47): InterviewerUnavailableError, QuestionNotCurrentError, Every LLM provider failed (or the reply was unusable) before a question could…, SessionNotInProgressError, log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, interviewer_inputs(), llm_question() (+39 more)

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

### Community 249 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 250 - "test_transcript.py"
Cohesion: 0.25
Nodes (12): fixture, shape(), started(), test_a_follow_up_is_shown_with_its_kind_and_its_main_questions_number(), test_a_legacy_answer_without_a_reaction_has_no_item(), test_abandoned_session_stops_where_it_was_left(), test_answered_turns_come_back_in_conversation_order(), test_completed_session_shows_every_question() (+4 more)

### Community 251 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 252 - "LLMError"
Cohesion: 0.05
Nodes (47): LLMError, Exception, Base for every provider failure. `retryable` marks faults that may pass on…, _Call, _OutOfTime, BaseException, Transport retry rules shared by every vendor client in `core/ai` (the LLM…, The state of one call (its start, budget, attempt count and event label). Built… (+39 more)

### Community 253 - "test_tracing_lifespan.py"
Cohesion: 0.20
Nodes (7): fastapi_testclient, The app lifespan runs the prompt check before anything else (prompt-registry…, The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 255 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.20
Nodes (9): Architecture & Design, Goals (standing in for the spec), Implementation Plan: Split interviews_dependencies.py by responsibility, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.11
Nodes (18): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+10 more)

### Community 257 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 258 - "extract_profile"
Cohesion: 0.18
Nodes (11): Condense a long job description once, so later calls send less…, extract_profile(), Extraction, ExtractionFailedError, ChatModel, Exception, NamedTuple, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the… (+3 more)

### Community 259 - "WindowLedger"
Cohesion: 0.05
Nodes (50): lifespan(), FastAPI, build_context_manager(), An earlier question as the model would have written it. A follow-up was written…, A main-question write that carries the interview's own data: reference notes…, How many notes and whether the profile went into this write (numbers only, for…, `prompts` maps a strategy name to a prompt version (the eval runner's --prompt,…, WindowLedger (+42 more)

### Community 260 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 261 - "test_list_users.py"
Cohesion: 0.14
Nodes (7): test_me_returns_the_uuid7_id(), test_registered_user_gets_a_uuid7_id(), test_users_list_ids_are_uuid7_in_creation_order(), _uuid7(), parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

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
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Goals and edge cases (stand-in for the spec), Implementation Plan: Three New Interview Roles (designer, qa, devops), Implementation Steps, Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 266 - "tests/conftest.py"
Cohesion: 0.03
Nodes (71): health_check(), Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Error Handling, Known Issues, Links, Open Questions (+63 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "errors.py"
Cohesion: 0.09
Nodes (41): AppError, AudioTooLargeError, AudioTooLongError, BadRequestError, ErrorBody, NoSpeechError, ProfileExtractionFailedError, ProfileNotFoundError (+33 more)

### Community 270 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open, Learn: Splitting the interviews dependency wiring

### Community 271 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Goal, Non-Functional, Out of Scope (+5 more)

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions (+6 more)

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

### Community 290 - "hints_of"
Cohesion: 0.29
Nodes (11): hints_of(), mentions(), The hints on one case's result in Langfuse., test_a_cut_off_reply_hints_at_max_tokens_before_quality(), test_a_provider_error_hints_that_it_is_not_a_quality_problem(), down(), test_a_reply_that_does_not_parse_hints_at_the_format(), test_a_right_action_with_a_different_gap_hints_at_an_ambiguous_label() (+3 more)

### Community 291 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 292 - "interviewer_v4.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 293 - "test_reaction_pick.py"
Cohesion: 0.19
Nodes (17): LevelGroup, Reactions are warmer for people early in their career and briefer for…, pick_reaction(), Random, A predefined, neutral acknowledgement for the answer just given; never the same…, Testing Strategy, test_the_rubric_anchors_five_levels_for_every_criterion_and_both_level_groups(), pick() (+9 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "Web"
Cohesion: 0.20
Nodes (5): fixture, Request, Response, The outside world of a test: which names resolve where, what each host serves,…, Web

### Community 296 - "_RoutedChatModel"
Cohesion: 0.29
Nodes (6): Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat()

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

### Community 308 - "_Stt"
Cohesion: 0.25
Nodes (5): get_transcriber(), Built once at startup (app lifespan); None when no Deepgram key is configured…, The speech-to-text seam of a test: a scripted transcriber and a fresh per-test…, No transcriber configured (DEEPGRAM_API_KEY blank)., _Stt

### Community 309 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.43
Nodes (8): Baseline Failures, Baseline Failures, Testing Strategy, Baseline Failures, Testing Strategy, Baseline Failures, test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only(), test_a_valid_docx_gives_its_paragraphs_then_its_table()

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.22
Nodes (8): Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy, Trade-offs & Rationale

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "chat_fake.py"
Cohesion: 0.17
Nodes (11): A LangChain chat model for tests (spec FR6): scripted replies or errors, every…, langchain_core_output_parsers, langchain_core_outputs, langchain_core_runnables, operator, parametrize, stored_session(), test_a_long_job_description_is_summarised_once_and_used_in_every_call() (+3 more)

### Community 315 - "deepgram.py"
Cohesion: 0.05
Nodes (37): _DeepgramAdapter, attempt(), _parse(), Response, T, Deepgram over plain httpx: pre-recorded speech-to-text (`POST /v1/listen`, Nova…, The first channel's best transcript (blank for silence) and the reported audio…, What both Deepgram adapters share: one authenticated client, the retry policy… (+29 more)

### Community 316 - "test_tracing.py"
Cohesion: 0.04
Nodes (35): 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only), Learn: Prompt registry (one place for prompt versions and routing) (+27 more)

### Community 317 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 318 - "test_eval_runs.py"
Cohesion: 0.08
Nodes (34): _evaluation(), git_commit(), Any, Score, Run every case once, in order, as one Langfuse experiment run; whatever the run…, The short commit hash, `-dirty` when the working tree has changes, `unknown`…, run_cases(), item_scores() (+26 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "ResumeRefusal"
Cohesion: 0.50
Nodes (3): Exception, Why a file was refused; `reason` is short and machine-readable (logged, never…, ResumeRefusal

### Community 322 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.14
Nodes (11): InterviewState, NamedTuple, UUID, Transcript, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself (+3 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

### Community 325 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: a provider fallback chain (U3c, built; real-model runs pending)

### Community 326 - "InterviewFeedback"
Cohesion: 0.18
Nodes (13): InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, The first claim of an interview's feedback. False when another request inserted…, rows(), rows_of(), test_a_fresh_generating_row_answers_409(), test_a_second_post_returns_the_stored_feedback_with_no_llm_call(), test_a_stale_row_without_scores_runs_the_whole_generation() (+5 more)

### Community 327 - "RecordingClient"
Cohesion: 0.17
Nodes (5): fields(), A step (chain) or span opened inside a task: recorded with the item it belongs…, A check (guardrail) or generation started inside a task., Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, RecordingClient

### Community 328 - "ChatTrace"
Cohesion: 0.17
Nodes (10): chat_messages(), ChatTrace, Any, BaseMessage, TraceLabels, One traced call: started by the first model run it sees, finished by the call…, A stream closed before it finished (client left, or the turn's deadline ran…, LangChain messages in our own shape, so the trace reads as role + text. (+2 more)

### Community 329 - "test_a_langfuse_failure_still_runs_every_case_once_and_exits_0"
Cohesion: 0.33
Nodes (7): pause_for(), Seconds to wait between cases: what `--pause-seconds` asked for, else the…, last_line(), parametrize, test_a_langfuse_failure_still_runs_every_case_once_and_exits_0(), test_a_langfuse_outage_does_not_change_the_write_run(), test_the_pause_defaults_to_the_rag_pause_for_rag_tasks_and_none_for_the_rest()

### Community 330 - "StreamedTurn"
Cohesion: 0.18
Nodes (9): parse_sse(), NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, Split a text/event-stream body into (event, data) pairs; returns them and the…, POST an answer to the streaming endpoint and read the whole stream (or the JSON…, stream_answer(), _stream() (+1 more)

### Community 331 - "pytest"
Cohesion: 0.18
Nodes (9): pytest, parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions(), parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms() (+1 more)

### Community 332 - "fixture"
Cohesion: 0.40
Nodes (5): fresh_limiter(), owner(), fixture, Fake wall clock for the claim token and the stale takeover., wall()

### Community 333 - "7. What surprised me"
Cohesion: 0.50
Nodes (4): 7. What surprised me, Eval log (AI features only), _llm_by_default(), There is no LLM-off mode: every interviews test has the scripted LLM, which…

### Community 334 - "provider.py"
Cohesion: 0.05
Nodes (53): as_chain(), log_switch(), BaseChatModel, Logger, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, A bare chat model (tests, a single provider) is a chain of one., One event per hand-over: provider names and the error class only, never text., _finish_reason() (+45 more)

### Community 337 - "Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 8. Check your understanding, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback), stored_scores_json(), test_a_stale_row_with_stored_scores_is_taken_over_and_only_the_write_call_runs()

### Community 338 - "ChatMessage"
Cohesion: 0.09
Nodes (25): anyio, ChatMessage, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, Step 11: `FakeProvider.stream`, Tests Pending, ReasoningEffort, test_a_slow_fake_embedder_waits_at_most_its_budget_then_times_out() (+17 more)

### Community 339 - "Slices in detail"
Cohesion: 0.18
Nodes (11): Slice 10: Provider fallback chain, Slice 1: Answer → reply (no streaming), Slice 2: Prompts as data + injection safety, Slice 3: Structured follow-up decisions, Slice 4: SSE streaming, Slice 5: Evals (the habit, made repeatable), Slice 7: Eval maturity (trust the judge, catch regressions), Slice 9: Tool use and agents (+3 more)

### Community 341 - "GoogleEmbedder"
Cohesion: 0.05
Nodes (52): invoke(), EmbeddingResult, BaseModel, GoogleEmbedder, Any, Response, Case-by-case check (Langfuse), Scores (+44 more)

### Community 344 - "safe_fetch.py"
Cohesion: 0.08
Nodes (20): _decode(), FetchError, is_public_address(), BaseTransport, Exception, Fetch a web page whose address a user chose, without letting that user reach…, Header charset, else a <meta> charset, else UTF-8; never raises (bad bytes…, True only for a globally routable unicast address. (+12 more)

### Community 345 - "json"
Cohesion: 0.20
Nodes (10): json, anyio_backend(), Clock, fixture, The worst-case number of HTTP calls one logical call can make, across both…, Fake time: only the retry waits move it, so the HTTP calls themselves are…, run_decide(), test_a_transport_error_stops_the_reply_loop() (+2 more)

### Community 347 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 348 - "typing"
Cohesion: 0.04
Nodes (109): The LangChain call layer's public face (U3a): the `ChatModel` type services are…, Langfuse tracing for the LangChain call layer, through our own `Tracer` (U3a,…, ContextManager, Context management: the one place that decides what each LLM call sends. The…, get_chat_model(), get_prompt_store(), get_tracer(), ChatModel (+101 more)

### Community 354 - "fixture"
Cohesion: 0.25
Nodes (8): no_embedding_env(), no_langfuse_env(), no_llm_env(), no_prompt_env(), no_stt_env(), fixture, Settings built from a clean environment, so a developer's real key never leaks…, Settings without a developer's real Deepgram key or transcription limits.

### Community 359 - "experiments"
Cohesion: 0.50
Nodes (4): case(), experiments(), fixture, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…

## Knowledge Gaps
- **1235 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1230 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2936 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **46 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `build_chat_model`, `test_summary_evals.py`, `InterviewsRepository`, `Implementation: Eval runs in Langfuse (scores + datasets)`, `Feature: Langfuse experiments for the interviews evals`, `test_feedback_evals.py`, `profile_evals.py`, `test_feedback_endpoint.py`, `fake_reply`, `interviews_rag_evals.py`, `test_chat.py`, `FakeChatModel`, `test_prompt_sync.py`, `test_decide.py`, `FollowUpAction`, `deepgram.py`, `test_tracing.py`, `test_tracing_routes.py`, `test_eval_runs.py`, `prompt_registry`, `interviews_feedback_service.py`, `PromptStore`, `RetryPolicy`, `ChatTrace`, `test_a_langfuse_failure_still_runs_every_case_once_and_exits_0`, `interviews_evals.py`, `ChatMessage`, `Embedder`, `test_retrieval_eval.py`, `test_generation_eval.py`, `FakeClient`, `test_prompt_store.py`, `typing`, `LLMBadResponseError`, `test_evals.py`, `Implementation: U4 Prompt Registry`, `experiments`, `interviews_constants.py`, `Completed Steps`, `interviews_answer_service.py`, `test_feedback_turn.py`, `summarize_job_description`, `test_write.py`, `test_tracing_lifespan.py`, `test_profile_redaction.py`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Why does `LLMError` connect `LLMError` to `extract_profile`, `InterviewQuestion`, `errors.py`, `interviews_voice_dependencies.py`, `InterviewerInputs`, `Tracer`, `clean_profile`, `interviews_rag_evals.py`, `KnowledgeRepository`, `test_chat.py`, `test_gateway.py`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `FakeChatModel`, `FollowUpAction`, `deepgram.py`, `interviews_feedback_service.py`, `FakeEmbedder`, `RetryPolicy`, `ChatTrace`, `FakeProvider`, `test_speech.py`, `.record_turn`, `provider.py`, `interviews_evals.py`, `ChatMessage`, `test_speech_contracts.py`, `GoogleEmbedder`, `EmbeddingKind`, `typing`, `LLMBadResponseError`, `LLMServerError`, `Implementation Steps`, `LLMResult`, `interviews_constants.py`, `test_stream_turn.py`, `Completed Steps`, `Feature: Langfuse Tracing`, `interviews_answer_service.py`, `Cuewise BE — Project Instructions`, `EvalCase`, `summarize_job_description`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Why does `FakeEmbedder` connect `FakeEmbedder` to `interviews_knowledge_ingest.py`, `KnowledgeRepository`, `test_start_with_profile.py`, `provider.py`, `Completed Steps`, `interviews_evals.py`, `ChatMessage`, `Embedder`, `test_knowledge_ingest.py`, `GoogleEmbedder`, `EmbeddingKind`, `typing`, `Implementation Steps`, `test_generation_eval.py`, `test_retrieval_eval.py`, `test_start_reference_notes.py`, `LLMError`, `InterviewerInputs`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `Tracer` (e.g. with `ChatTrace` and `TracerHandle`) actually correct?**
  _`Tracer` has 56 INFERRED edges - model-reasoned connections that need verification._
- **Are the 27 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `2. What it is`) actually correct?**
  _`FakeChatModel` has 27 INFERRED edges - model-reasoned connections that need verification._
- **Are the 98 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_from_status()`) actually correct?**
  _`LLMError` has 98 INFERRED edges - model-reasoned connections that need verification._
- **Are the 54 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 54 INFERRED edges - model-reasoned connections that need verification._
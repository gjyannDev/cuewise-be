# Graph Report - cuewise-be  (2026-12-02)

## Corpus Check
- 590 files · ~553,637 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 4, .example 1, .ini 1)

## Summary
- 8055 nodes · 22833 edges · 373 communities (310 shown, 63 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 4550 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7b4a5f29`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- test_tracing.py
- question
- profile_dependencies.py
- User
- AnswerService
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
- Feature: Settings refactor (grouped, owned by their users)
- test_safe_fetch.py
- interviews_rag_evals.py
- Implementation: Prompt Registry
- cuewise-be
- Implementation Steps
- profile_resume_files.py
- test_feedback_endpoint.py
- interviews_utils.py
- interviews_context.py
- fake_reply
- main
- Feature: Context Management for the Interview LLM Calls
- FakeChatModel
- .finish_answer
- Implementation Plan: Eval runs in Langfuse (scores + datasets)
- test_profile_eval_metrics.py
- LLMResult
- interviews_knowledge_utils.py
- test_layers.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_chat_contract.py
- main.py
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
- test_rag_evals.py
- decode_token
- test_tracing_routes.py
- test_stream_turn.py
- Rules
- prompts_sync.py
- Learn: A prompt registry with Langfuse Prompt Management (U4)
- FakeEmbedder
- test_feedback_contract.py
- test_profile_routes.py
- interviews_answer_controller.py
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- failed
- interviews_job_url_utils.py
- interviews_schema.py
- exception_handlers.py
- interviews_constants.py
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- CandidateProfile
- scrub_contacts
- Langfuse
- test_evals.py
- sqlalchemy
- Tracer
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation: U3b1 Interview calls on LangChain
- test_chat_stream.py
- How to evaluate an AI feature: from the command to the fix
- EmbeddingKind
- test_stream_answer.py
- FakeProvider
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- interviews_evals.py
- test_turn_unavailable.py
- Langfuse Observability
- Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted
- 5. What can go wrong
- interviews/conftest.py
- get_logger
- parse_profile_reply
- test_answer_llm.py
- Implementation: U4 Prompt Registry
- Implementation: Context Management for the Interview LLM Calls
- test_prompt_store_context.py
- test_reference_note_context.py
- ChatMessage
- test_feedback_evals.py
- Langfuse Dataset Construction
- test_interview_report_formats.py
- Feature: Résumé upload and candidate profile (Slice 8c)
- interviews_retrieve.py
- Completed Steps
- Feature: Langfuse Tracing
- Langfuse
- Learn: Résumé-aware interview (Slice 8d)
- ReferenceNote
- Any
- The fundamentals
- Langfuse Implementation Notes
- test_guards.py
- ModelProfile
- Grader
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
- InterviewQuestion
- test_follow_ups.py
- load_registry
- test_a_badly_labelled_case_is_rejected
- Langfuse v4 project migration
- Judge Calibration
- test_retrieval_profile_cases.py
- Langfuse CI/CD
- Prompt Engineering
- test_profile_utils.py
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- Implementation: Agentic Workflow v2
- Implementation: Job URL (Slice 8b)
- test_start_reference_notes.py
- Role
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- decision
- test_profile_evals.py
- audio_container
- U3: Migrate to LangChain + provider fallback chain
- hint_for
- test_start_with_profile.py
- test_prompt_sync.py
- Implementation: LLM as the Interviewer (it asks the questions)
- KnowledgeRepository
- LLMError
- FeedbackCaseResult
- build_chat_model
- Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- Implementation: Split interviews_dependencies.py by responsibility
- test_decide.py
- Implementation: Three New Interview Roles (designer, qa, devops)
- pytest
- Implementation: Follow-up Questions (decide / write split)
- Implementation: Langfuse experiments for the interviews evals
- test_answer_with_profile.py
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- PromptStore
- test_context_controller.py
- Implementation Plan: Follow-up Questions (decide / write split)
- build_synthesizer
- .load
- test_turn_budget.py
- Platform and DevOps practice
- Implementation Plan: Three New Interview Roles (designer, qa, devops)
- stream_chat
- QuestionKind
- users_utils.py
- test_reply_contract.py
- test_profile_context.py
- Implementation: Résumé-aware interview (Slice 8d)
- test_write.py
- LLMTimeoutError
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
- AiSettings
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- Cuewise BE — Project Instructions
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Feature: U1 structlog (structured JSON logs)
- Reset
- test_transcript.py
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- RetryPolicy
- test_tracing_lifespan.py
- Implementation Plan: Split interviews_dependencies.py by responsibility
- Feature: Job URL (Slice 8b)
- .stream
- test_answer_interview.py
- JobRole
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- hints_of
- feedback_score_v1.md
- Learn: Adding interview roles (designer, qa, devops)
- feedback_score_v2.md
- Web
- .__call__
- feedback_write_v1.md
- follow_up_decision_v1.md
- errors.py
- Learn: Splitting the interviews dependency wiring
- test_feedback_context.py
- Implementation: Start an Interview (backend)
- test_ai_config.py
- Learn: Agentic workflow patterns (reflection, tool use, bounded autonomy)
- Implementation Plan: Agentic Workflow v2
- interviewer_v2.md
- interviewer_v3.md
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- Langfuse Observability
- interviewer_v4.md
- Learn: Knowledge-base RAG for the question writer (Slice 8a)
- interviewer_v5.md
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- summarize_decisions
- Implementation Plan: U4 Prompt Registry
- test_interview_report.py
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- test_get_interview.py
- Feature: Langfuse experiments for the interviews evals
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- Implementation: Settings refactor (grouped, owned by their users)
- interviewer_v7_json.md
- Feature: Start an Interview (backend)
- interviewer_v8.md
- interviewer_v8_json.md
- ReadableRenderer
- QuestionCategory
- WithInterviewData
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- test_eval_runs.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- Learn: Résumé upload and the candidate profile (Slice 8c)
- test_reaction_pick.py
- Feature: LLM as the Interviewer (it asks the questions)
- bind_log_context
- run_decide
- test_profile_redaction.py
- RecordingClient
- test_at_least_a_third_of_the_shipped_notes_are_not_drafted
- InterviewFeedback
- StreamedTurn
- U0 baselines
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- Implementation: AI module restructure
- note_parsing.py
- test_keyterms.py
- experiments
- 5. What can go wrong
- Implementation: Langfuse Tracing
- Feature: Layered Modules (route -> controller -> service -> repository)
- Implementation: Layered Modules (route -> controller -> service -> repository)
- GoogleEmbedder
- SafeFetcher
- test_log_context.py
- interviews_feedback_dependencies.py
- Implementation Plan: Résumé-aware interview (Slice 8d)
- Implementation Plan: U1 structlog (structured JSON logs)
- ProviderChatModel
- clock
- FeedbackService
- load_subgroups
- Learn: Streaming and latency (Slice 4, SSE)
- Learn: Layered architecture (route -> controller -> service -> repository)
- profile_extract_v1.md
- ProfileLLM
- test_shipped_corpus.py
- Any
- test_stream_write_makes_no_call_once_the_deadline_has_passed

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
- `6. Try it yourself` --references--> `EmbeddingSizeError`  [INFERRED]
  docs/features/u3b2-retrieval/learnings.md → app/ai/embeddings/embeddings_contract.py
- `Acceptance Criteria` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py
- `Functional` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py

## Import Cycles
- None detected.

## Communities (373 total, 63 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.08
Nodes (45): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, langchain_core_outputs, Any, chunks(), chunks() (+37 more)

### Community 1 - "LLMServerError"
Cohesion: 0.10
Nodes (57): anyio_lowlevel, Any, LLMRateLimitError, LLMServerError, 5xx or a dropped connection: the provider's side failed., parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP… (+49 more)

### Community 2 - "test_tracing.py"
Cohesion: 0.04
Nodes (40): build_tracer(), On only when both keys are set. `environment` labels every trace: the caller…, Completed Steps, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me (+32 more)

### Community 3 - "question"
Cohesion: 0.12
Nodes (43): answer(), emit_answer_turn(), emit_follow_up_turn(), emit_http(), emit_start(), html_for(), parametrize, question() (+35 more)

### Community 4 - "profile_dependencies.py"
Cohesion: 0.06
Nodes (42): ChatModel, _out(), ProfileController, The signed-in user's résumé profile: request -> ProfileService, stored row ->…, get_profile_clock(), get_profile_controller(), get_profile_now(), get_profile_service() (+34 more)

### Community 5 - "User"
Cohesion: 0.05
Nodes (71): ConflictError, InvalidCredentialsError, hash_password(), verify_password(), AuthController, Request -> service call, domain result -> response schema., get_controller(), get_current_user() (+63 more)

### Community 6 - "AnswerService"
Cohesion: 0.09
Nodes (32): InterviewerUnavailableError, Every LLM provider failed (or the reply was unusable) before a question could…, log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, AnswerController, UUID, The checks and reads before the stream opens (sync DB work: the route runs it…, AnswerIn (+24 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (41): extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, How many different job-ad terms the text contains; repeats count once., At most `limit` characters, cut at the last whitespace so no word is split;… (+33 more)

### Community 8 - "test_speech_contracts.py"
Cohesion: 0.06
Nodes (34): _DeepgramAdapter, What both Deepgram adapters share: one authenticated client, the retry policy…, DeepgramTranscriber, attempt(), Any, BaseModel, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip. (+26 more)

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

### Community 14 - "FeedbackSettings"
Cohesion: 0.20
Nodes (14): FeedbackSettings, End-of-interview feedback: a score call, then a write call, under one budget…, dotenv, pydantic_settings, env(), fixture, MonkeyPatch, parametrize (+6 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.11
Nodes (36): anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), make_transcriber(), ok(), fixture (+28 more)

### Community 16 - "PageParams"
Cohesion: 0.06
Nodes (42): page_params(), PageParams, NamedTuple, Query, UsersController, get_controller(), get_service(), Depends (+34 more)

### Community 17 - "Feature: Settings refactor (grouped, owned by their users)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Feature: Settings refactor (grouped, owned by their users), Functional, Goal, Non-Functional, Out of Scope, Problem (+4 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (42): FetchedPage, Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request (+34 more)

### Community 19 - "interviews_rag_evals.py"
Cohesion: 0.07
Nodes (47): Local time, as the Langfuse list shows the run's start: the name and the…, run_stamp(), ArmInterview, ArmSummary, competencies_of(), generation_run_scores(), _generation_scores(), load_generation_profiles() (+39 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 26 - "Implementation Steps"
Cohesion: 0.05
Nodes (56): get_synthesizer(), get_transcriber(), Request, Request dependencies for the AI services every feature shares, built once at…, Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when no Deepgram key is configured…, Protocol, Transcriber (+48 more)

### Community 27 - "profile_resume_files.py"
Cohesion: 0.14
Nodes (21): _content(), _escape(), _fill(), Image, make_pdf(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, A PDF with one page per list. `encrypt` adds a standard security handler whose… (+13 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.15
Nodes (43): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, interview(), post(), parametrize, POST and GET /api/v1/interviews/{id}/feedback: the end-to-end seam for the…, Insert a stored interview: one main question per answer, optional follow-ups…, row() (+35 more)

### Community 29 - "interviews_utils.py"
Cohesion: 0.10
Nodes (34): App data at the end of the last user message; untrusted parts (questions,…, _status_block(), answered_main_questions(), interviewer_history(), interviewer_input_messages(), job_description_block(), main_numbers(), neutralize_app_tags() (+26 more)

### Community 30 - "interviews_context.py"
Cohesion: 0.06
Nodes (83): BuiltContext, ContextManager, ContextReport, ContextTooLargeError, _log(), Exception, NamedTuple, Context management: the one place that decides what each LLM call sends. The… (+75 more)

### Community 31 - "fake_reply"
Cohesion: 0.09
Nodes (41): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, ExtractionFailedError, Exception, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the…, fake_reply(), An AIMessage shaped like Gemini's: usage in `usage_metadata` (None = the vendor…, Uses up the budget on its first call, so a retry would start with less than… (+33 more)

### Community 32 - "main"
Cohesion: 0.07
Nodes (54): final_line(), The console's last line: which Langfuse runs to open, or why nothing was…, ExperimentRun, NamedTuple, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Run `task` once per item as one Langfuse experiment run (a dataset run the UI…, What a recorded experiment run left behind: its name and link, and the trace of… (+46 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.08
Nodes (61): NamedTuple, A structured call's outcome: the parsed object, or None with `error` saying why…, Structured, 5. What can go wrong, 5. What can go wrong, call(), chain(), anyio (+53 more)

### Community 35 - ".finish_answer"
Cohesion: 0.06
Nodes (44): QuestionNotCurrentError, AnswerOut, Turn the outcome into rows and save the whole turn in one commit. `reaction` is…, done(), Deviations from Plan, Affected Files & Patterns, Architecture & Design, Deviations Found During Implementation (+36 more)

### Community 36 - "Implementation Plan: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.07
Nodes (30): One trace for one request: everything started inside it (the generations) nests…, Create the dataset if needed and upsert its items (each carries its own `id`,…, Affected Files & Patterns, Architecture & Design, Decisions (grilled with the user), Deviations from the first version of this plan (found during /implement), Implementation Plan: Eval runs in Langfuse (scores + datasets), Implementation Steps (+22 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.08
Nodes (51): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+43 more)

### Community 38 - "LLMResult"
Cohesion: 0.04
Nodes (58): LLMResult, chat_messages(), ChatTrace, Any, BaseMessage, TraceLabels, One traced call: started by the first model run it sees, finished by the call…, A stream closed before it finished (client left, or the turn's deadline ran… (+50 more)

### Community 39 - "interviews_knowledge_utils.py"
Cohesion: 0.07
Nodes (52): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, _hash(), _listed(), load_corpus() (+44 more)

### Community 40 - "test_layers.py"
Cohesion: 0.06
Nodes (61): _google_chat_model(), BaseChatModel, ast, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong (+53 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_chat_contract.py"
Cohesion: 0.11
Nodes (29): Build, langchain_core_prompts, StreamOutcome, _collect(), _fake(), _fake_stream(), _gemini_stream(), Profile (+21 more)

### Community 44 - "main.py"
Cohesion: 0.04
Nodes (75): alias, AnswerControllerDep, ForbiddenError, Page, BaseModel, Offset pagination shared by every list endpoint, so clients see one query…, Permission, permissions_for() (+67 more)

### Community 45 - "llm"
Cohesion: 0.06
Nodes (55): complete_chat(), complete_structured(), Any, ChatModel, Runnable, T, TraceLabels, `prompt | model.with_structured_output(schema)` (Gemini's native JSON schema).… (+47 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.11
Nodes (16): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_125_s_or_an_unreported_duration_is_accepted(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415() (+8 more)

### Community 47 - "test_config.py"
Cohesion: 0.15
Nodes (19): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, subprocess, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development() (+11 more)

### Community 48 - "test_profile_read_resume.py"
Cohesion: 0.13
Nodes (44): make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), _clean(), NamedTuple, _read_docx(), _read_pdf(), read_resume() (+36 more)

### Community 49 - "interviews_job_url_service.py"
Cohesion: 0.11
Nodes (33): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError (+25 more)

### Community 50 - "test_request_context.py"
Cohesion: 0.09
Nodes (13): asyncio, fastapi_responses, anyio_backend(), _context_app(), stream(), anyio, fixture, parametrize (+5 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.16
Nodes (38): 5. What can go wrong, decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap() (+30 more)

### Community 52 - "tests/conftest.py"
Cohesion: 0.03
Nodes (72): Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler, health_check(), list_users(), PageDep (+64 more)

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
Cohesion: 0.09
Nodes (21): _formatter(), _json(), _json_renderer(), Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases (+13 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.06
Nodes (87): group_requests(), The events of each request, oldest request first (the id is on every line of…, analyze_interview(), analyze_rollup(), _answer_growth(), _avg(), Bundle, _call_table() (+79 more)

### Community 58 - "test_rag_evals.py"
Cohesion: 0.11
Nodes (35): _non_negative_seconds(), _parser(), _positive(), ArgumentParser, build_sheet(), filter_baseline(), Collection, Exception (+27 more)

### Community 59 - "decode_token"
Cohesion: 0.07
Nodes (46): TokenExpiredError, TokenInvalidError, create_token(), decode_token(), Any, UUID, datetime, Affected Files & Patterns (+38 more)

### Community 60 - "test_tracing_routes.py"
Cohesion: 0.14
Nodes (4): fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, traces()

### Community 61 - "test_stream_turn.py"
Cohesion: 0.15
Nodes (34): Delta, The next chunk of the question being written (shown as it arrives)., What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, closed_soon(), Whether a vendor stream closed within `ticks` event-loop turns after the caller…, collect(), collect_failed() (+26 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.08
Nodes (33): placeholders(), PromptEntry, PromptRegistry, Path, Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, _read(), check() (+25 more)

### Community 64 - "Learn: A prompt registry with Langfuse Prompt Management (U4)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: A prompt registry with Langfuse Prompt Management (U4)

### Community 65 - "FakeEmbedder"
Cohesion: 0.11
Nodes (44): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, competencies(), embedder_for() (+36 more)

### Community 66 - "test_feedback_contract.py"
Cohesion: 0.07
Nodes (74): InterviewNotCompletedError, assess_evidence(), _check_lengths(), compute_overall(), Evidence, _has_markup(), _normalized(), parse_score_reply() (+66 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "interviews_answer_controller.py"
Cohesion: 0.14
Nodes (27): current_request_id(), The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent, answer_out(), _error_event(), _event(), _frame(), AnswerEvent (+19 more)

### Community 69 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+5 more)

### Community 70 - "failed"
Cohesion: 0.06
Nodes (34): Slice 10: Provider fallback chain, Slice 1: Answer → reply (no streaming), Slice 2: Prompts as data + injection safety, Slice 3: Structured follow-up decisions, Slice 4: SSE streaming, Slice 5: Evals (the habit, made repeatable), Slice 6: Feedback and scoring, Slice 7: Eval maturity (trust the judge, catch regressions) (+26 more)

### Community 71 - "interviews_job_url_utils.py"
Cohesion: 0.14
Nodes (16): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+8 more)

### Community 72 - "interviews_schema.py"
Cohesion: 0.11
Nodes (31): SessionStatus, InterviewsController, UUID, Interview lifecycle: request -> InterviewsService, domain result -> response…, FeedbackEvidenceOut, FeedbackQuestionOut, InterviewCreateIn, InterviewListItemOut (+23 more)

### Community 73 - "exception_handlers.py"
Cohesion: 0.16
Nodes (25): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+17 more)

### Community 74 - "interviews_constants.py"
Cohesion: 0.04
Nodes (71): FeedbackThread, NamedTuple, The validated scores with their questions' text and category, ready to store…, One main question with its follow-ups and every answer: what one set of scores…, ScoreResult, stored_scores(), ThreadTurn, FeedbackGenerator (+63 more)

### Community 75 - "test_speech.py"
Cohesion: 0.08
Nodes (29): 5. What can go wrong, Review, test_any_other_speak_request_failure_is_a_server_error_not_a_crash(), test_every_configurable_encoding_has_a_media_type(), test_a_transcription_fills_every_result_field(), test_a_vendor_failure_is_an_llm_error_with_its_attempts(), answered(), assert_hidden() (+21 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues (+8 more)

### Community 77 - "CandidateProfile"
Cohesion: 0.22
Nodes (18): CandidateProfile, ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple, Scoring an extracted profile against a hand-labelled synthetic résumé (resume-…, score_profile() (+10 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.24
Nodes (13): _phone_or_keep(), The text with email addresses and phone numbers replaced by placeholders;…, scrub_contacts(), Match, parametrize, scrub_contacts: email addresses and phone numbers removed before the résumé…, test_a_plain_email_is_removed(), test_an_email_with_plus_dots_and_subdomains_is_removed() (+5 more)

### Community 79 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 80 - "test_evals.py"
Cohesion: 0.14
Nodes (28): load_cases(), pause_for(), Path, The same one-off condensation the app makes at interview start…, Seconds to wait between cases: what `--pause-seconds` asked for, else the…, summarize(), long_case(), reply() (+20 more)

### Community 81 - "sqlalchemy"
Cohesion: 0.05
Nodes (10): Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), Base, Print stored LLM usage per interview: tokens per question position and per…, DeclarativeBase, logging_config (+2 more)

### Community 82 - "Tracer"
Cohesion: 0.06
Nodes (36): Send what is still buffered, then stop the background exporter. Called once at…, Tracer, ChatModel, ChatModel, Random, Approaches Considered, Blockers & Resolutions, Implementation Plan: U3a LangChain foundation + first chains (+28 more)

### Community 83 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+6 more)

### Community 84 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+6 more)

### Community 85 - "test_chat_stream.py"
Cohesion: 0.12
Nodes (32): 5. What can go wrong, 6. Try it yourself, langchain_core_output_parsers, operator, _gemini(), anyio_backend(), _ClosingStreamClient, fixture (+24 more)

### Community 86 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.14
Nodes (16): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+8 more)

### Community 87 - "EmbeddingKind"
Cohesion: 0.12
Nodes (31): EmbeddingKind, EmbeddingSizeError, StrEnum, A vector of another length than configured. Vectors of different sizes can't be…, Response, langchain_core_embeddings, Clock, make_embedder() (+23 more)

### Community 88 - "test_stream_answer.py"
Cohesion: 0.21
Nodes (16): 5. What can go wrong, FakeStream, NamedTuple, A scripted streamed reply: these chunks (each after `delay` seconds), then…, anyio, test_a_reset_retry_in_a_stream_reuses_the_same_notes(), AnswerController.stream_answer driven directly, for what a test client can't…, saved_answers() (+8 more)

### Community 89 - "FakeProvider"
Cohesion: 0.15
Nodes (29): FakeProvider, console_number(), main(), noted(), run_task(), test_a_failed_check_is_scored_false_with_its_detail(), test_a_langfuse_outage_does_not_change_the_write_run(), test_a_negative_pause_is_refused() (+21 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.13
Nodes (33): 5. What can go wrong, BlockingClient, client(), LangfusePrompt, fixture, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version. (+25 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "interviews_evals.py"
Cohesion: 0.07
Nodes (62): anyio_from_thread, _action_and_gap(), _add_usage(), _case_inputs(), CaseResult, Check, check_decision(), check_reply() (+54 more)

### Community 93 - "test_turn_unavailable.py"
Cohesion: 0.26
Nodes (11): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+3 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.09
Nodes (19): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+11 more)

### Community 96 - "5. What can go wrong"
Cohesion: 0.13
Nodes (22): Text-to-speech (the interviewer's voice)., TtsSettings, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+14 more)

### Community 97 - "interviews/conftest.py"
Cohesion: 0.05
Nodes (56): Per-user caps on paid speech calls. One limiter instance per process: every…, RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., RateLimiter, In-memory fixed-window rate limiting for sensitive endpoints. Per process only:…, Count one request for `key`: None when allowed, else whole seconds until its…, get_job_url_limiter(), limit_job_imports() (+48 more)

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
Cohesion: 0.13
Nodes (14): 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U4 Prompt Registry, Known Issues, Links (+6 more)

### Community 102 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 103 - "test_prompt_store_context.py"
Cohesion: 0.16
Nodes (21): ResolvedPrompt, build_context_manager(), `prompts` maps a strategy name to a prompt version (the eval runner's --prompt,…, SummaryInputs, test_the_summary_task_sends_the_job_description_as_data(), FakeStore, inputs(), The interviewer strategies send what the prompt store resolves (U4 Step 7):… (+13 more)

### Community 104 - "test_reference_note_context.py"
Cohesion: 0.13
Nodes (23): An earlier question as the model would have written it. A follow-up was written…, WindowLedger, Data, What an interviewer write carries beyond the job description; it picks the…, 4. How it works, manager(), manager(), first_user() (+15 more)

### Community 105 - "ChatMessage"
Cohesion: 0.06
Nodes (55): ChatMessage, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, langchain_message(), prompt_template(), Any, BaseMessage, The conversion of a prompt's text (`prompts_registry.py` reads the files) into… (+47 more)

### Community 106 - "test_feedback_evals.py"
Cohesion: 0.12
Nodes (25): feedback_dataset_items(), Any, The cases as dataset items: the interview as input, the bands as the expected…, lf(), main(), fixture, Step 8 of the feedback plan: the feedback eval task (`--task feedback`). The…, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse… (+17 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "test_interview_report_formats.py"
Cohesion: 0.09
Nodes (37): Call, _int(), _json_event(), LogEvent, parse_log(), NamedTuple, Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).… (+29 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (23): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+15 more)

### Community 111 - "Completed Steps"
Cohesion: 0.10
Nodes (33): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip, _eligible(), EligibleChunk (+25 more)

### Community 112 - "Feature: Langfuse Tracing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: Langfuse Tracing, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.11
Nodes (16): UUID, The user's stored profile for an interview prompt, read live (never copied onto…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me (+8 more)

### Community 115 - "ReferenceNote"
Cohesion: 0.27
Nodes (16): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, A note an interview was given: what the question writer sees (competency and…, ReferenceNote, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores. (+8 more)

### Community 116 - "Any"
Cohesion: 0.10
Nodes (16): AbstractContextManager, Any, TraceLabels, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, The Langfuse SDK client, for tooling in `ai` that manages prompts (the sync…, A named step inside the current trace (a Langfuse `chain`): the generations and…, The code's verdict on one reply, as a Langfuse `guardrail` right after the… (+8 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_guards.py"
Cohesion: 0.13
Nodes (19): CurrentUserDep, _assert_401(), authenticated(), parametrize, read_and_read_self(), test_bad_tokens_are_token_invalid(), test_expired_token_is_token_expired(), test_forged_admin_claim_does_not_grant_access() (+11 more)

### Community 120 - "ModelProfile"
Cohesion: 0.09
Nodes (23): ModelProfile, ModelProject, ModelRole, BaseModel, RawProject, RawRole, Failures, Scores (+15 more)

### Community 121 - "Grader"
Cohesion: 0.19
Nodes (17): case(), Grader, A fake provider: scores every criterion `value`, quoting the start of each…, _result(), run_feedback_case(), test_a_case_in_its_band_passes_every_check(), test_a_passing_case_has_no_hints(), test_a_provider_error_is_the_cases_error() (+9 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.18
Nodes (21): embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, 15 cases with the kinds the label rules require: most expect API design first;…, run() (+13 more)

### Community 124 - "test_generation_eval.py"
Cohesion: 0.08
Nodes (50): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, parametrize, The generation eval's arms D and E (resume-aware-interview Step 9a; seam S5).…, A fake LLM that keeps every prompt, answering each main question with a new…, RecordingWriter, run(), test_a_ranking_must_name_every_label_of_its_setup() (+42 more)

### Community 125 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links, Open Questions (+6 more)

### Community 126 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links (+7 more)

### Community 127 - "ReplyAttempts"
Cohesion: 0.19
Nodes (13): The attempt header the four reply loops share: decide, write, write stream and…, Iterate to get `(attempt, seconds_left)` for each reply attempt that may start.…, ReplyAttempts, clock_of(), parametrize, The attempt header the four reply loops share (decide, write, write stream,…, `time_left` returning each value in turn., test_a_cancellation_in_the_loop_body_is_not_swallowed() (+5 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "ErrorResponse"
Cohesion: 0.04
Nodes (49): ErrorResponse, Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Notes (added during /implement) (+41 more)

### Community 131 - "Implementation: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Interview History List (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.13
Nodes (27): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship(), _hex_lightness() (+19 more)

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
Cohesion: 0.03
Nodes (88): Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin, HistorySortColumn, The history columns GET /interviews sorts by; the values are the response's…, SortDirection, The reference-note corpus (knowledge-base RAG) and the notes each interview was…, InterviewMessage, InterviewQuestion (+80 more)

### Community 142 - "test_follow_ups.py"
Cohesion: 0.25
Nodes (17): answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries(), test_a_failed_follow_up_write_ends_the_turn_and_saves_nothing() (+9 more)

### Community 143 - "load_registry"
Cohesion: 0.08
Nodes (52): load_registry(), StrEnum, The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, Status, text_sha256(), check_prompts(), PromptCheckError, Exception (+44 more)

### Community 144 - "test_a_badly_labelled_case_is_rejected"
Cohesion: 0.67
Nodes (3): parametrize, test_a_badly_labelled_case_is_rejected(), test_a_pair_must_name_an_earlier_case()

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "test_retrieval_profile_cases.py"
Cohesion: 0.14
Nodes (25): case_set_problems(), ExtraSetup, _is_short_items(), _print_retrieval_row(), BaseModel, A generation-only setup, run with arm D or E: the injection and the mismatch…, One retrieval case's outcome: the ranking by meaning and its metrics, the…, The run's averages, as the console prints them: an errored case counts as a… (+17 more)

### Community 148 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "test_profile_utils.py"
Cohesion: 0.18
Nodes (21): _arm_notes(), A: no notes. B: filter mode (no job description given to retrieval). C and D:…, candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Testing Strategy (+13 more)

### Community 151 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.36
Nodes (9): Baseline Failures, Baseline Failures, Testing Strategy, Baseline Failures, Testing Strategy, Baseline Failures, result(), test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only() (+1 more)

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
Cohesion: 0.14
Nodes (28): clean_profile(), fit(), A schema-valid reply made safe to store: trimmed and cut to the caps, blanks…, Whitespace tidied, then cut to `max_length` on a word boundary (a single over-…, Tidied, blanks dropped, duplicates merged ignoring case (the first spelling…, _unique(), Project, BaseModel (+20 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - "decision"
Cohesion: 0.17
Nodes (27): 5. What can go wrong, Deviations from Plan, decision(), labelled_cases(), last_line(), The trace id the fake gives a case in the given repeat's run (write and stream…, The console lines but the last, with the measured latencies blanked., run_decide() (+19 more)

### Community 160 - "test_profile_evals.py"
Cohesion: 0.11
Nodes (21): build_file(), EvalCase, load_cases(), run_one(), _print_case(), BaseModel, ChatModel, Path (+13 more)

### Community 161 - "audio_container"
Cohesion: 0.28
Nodes (13): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+5 more)

### Community 162 - "U3: Migrate to LangChain + provider fallback chain"
Cohesion: 0.10
Nodes (26): main(), _parser(), ArgumentParser, Session, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, Progress (+18 more)

### Community 163 - "hint_for"
Cohesion: 0.20
Nodes (10): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the…, reason_codes(), test_a_rate_limit_hint_says_it_is_not_a_quality_problem(), test_every_other_failure_has_a_hint() (+2 more)

### Community 164 - "test_start_with_profile.py"
Cohesion: 0.22
Nodes (17): 5. What can go wrong, embedder(), first_question(), profile_of(), fixture, Starting an interview with the candidate's profile (resume-aware-interview Step…, A synthetic profile whose every free-text field carries `marker`, so a leak…, sent() (+9 more)

### Community 165 - "test_prompt_sync.py"
Cohesion: 0.15
Nodes (20): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, registry(), run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash() (+12 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "KnowledgeRepository"
Cohesion: 0.06
Nodes (70): alembic_config, InterviewSessionChunk, KnowledgeChunk, KnowledgeChunkScope, One (role, level) a chunk applies to. Rows instead of array columns, so the…, A reference note one interview was given at start: the same notes for every…, KnowledgeRepository, Session (+62 more)

### Community 169 - "LLMError"
Cohesion: 0.04
Nodes (97): anyio, The embedding contract features code against, separate from the chat model. An…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, pacer(), What every eval task moved onto Langfuse experiments shares (langfuse-…, `wait()` sleeps `pause` seconds on every call but the first. Called before each…, as_chain(), BaseChatModel (+89 more)

### Community 170 - "FeedbackCaseResult"
Cohesion: 0.15
Nodes (21): criterion_spread(), feedback_hints_for(), feedback_scores_for(), feedback_trace_output(), FeedbackCaseResult, level_gap_check(), _print_case(), The pair's check, or None when there is nothing to compare: no pair, or either… (+13 more)

### Community 171 - "build_chat_model"
Cohesion: 0.20
Nodes (18): ChatChain, Ordered `(provider name, chat model)` pairs; the first is the primary., build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in…, Architecture & Design, langchain_google_genai, primary(), fixture (+10 more)

### Community 172 - "Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)"
Cohesion: 0.15
Nodes (14): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+6 more)

### Community 173 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 174 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 175 - "test_decide.py"
Cohesion: 0.29
Nodes (17): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build() (+9 more)

### Community 176 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.15
Nodes (12): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 177 - "pytest"
Cohesion: 0.10
Nodes (28): ChatModel, NamedTuple, What one summary call gave: the usable summary (None when it can't replace the…, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), SummaryOutcome, Deviations from Plan, google_api_core (+20 more)

### Community 178 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 179 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): 13. Phase 2 real runs (yours), Baseline Failures, Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions (+6 more)

### Community 180 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 181 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 182 - "PromptStore"
Cohesion: 0.07
Nodes (35): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, wait(), `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, PromptStore, PromptSource, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in… (+27 more)

### Community 183 - "test_context_controller.py"
Cohesion: 0.28
Nodes (12): candidate_messages(), noted(), fixture, run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer() (+4 more)

### Community 184 - "Implementation Plan: Follow-up Questions (decide / write split)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Follow-up Questions (decide / write split), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 185 - "build_synthesizer"
Cohesion: 0.09
Nodes (25): build_synthesizer(), build_transcriber(), Speech-to-text for voice answers; None without a key. Never traced: audio and…, Text-to-speech for the interviewer's voice; None without a key (the interview…, Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview (+17 more)

### Community 186 - ".load"
Cohesion: 0.13
Nodes (15): Path, Build every group from the environment and `env_file` (`None`: the environment…, os, fixture, `AiSettings` built from the env vars given, on top of a valid default provider;…, settings_with(), _settings(), _settings() (+7 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.29
Nodes (10): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds(), test_a_write_retry_is_skipped_below_the_retry_minimum() (+2 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "Implementation Plan: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Goals and edge cases (stand-in for the spec), Implementation Plan: Three New Interview Roles (designer, qa, devops), Implementation Steps, Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 190 - "stream_chat"
Cohesion: 0.15
Nodes (15): log_switch(), Logger, One event per hand-over: provider names and the error class only, never text., attempt(), Any, ChatModel, Runnable, TraceLabels (+7 more)

### Community 191 - "QuestionKind"
Cohesion: 0.18
Nodes (17): build_threads(), Stored rows as plain values, one thread per main question in interview order (a…, MessageKind, MessageRole, StrEnum, QuestionKind, QuestionSource, Transcript item kinds: a question comes from interview_questions, the other two… (+9 more)

### Community 193 - "test_reply_contract.py"
Cohesion: 0.08
Nodes (43): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split), Acceptance Criteria (+35 more)

### Community 203 - "test_profile_context.py"
Cohesion: 0.20
Nodes (23): estimate_tokens(), default_strategy(), everything(), fingerprint(), golden_inputs(), inputs(), manager_for(), max_profile() (+15 more)

### Community 207 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues (+8 more)

### Community 212 - "test_write.py"
Cohesion: 0.31
Nodes (16): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried() (+8 more)

### Community 220 - "LLMTimeoutError"
Cohesion: 0.05
Nodes (60): LLMRequestError, LLMTimeoutError, Other 4xx (bad key, bad request): retrying sends the same broken request again., _from_status(), _google_error(), _mapped(), BaseException, The LLMError for `exc`, with `exc` as its cause. Messages are fixed text: a… (+52 more)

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
Cohesion: 0.07
Nodes (50): AiSettings, build_prompt_store(), App, database and auth settings. Every other group lives with its owner: the AI…, Settings, check_env_file(), env_names(), The environment variable names a settings group reads: the field's alias, or…, Fail naming every key of the `.env` file that no settings group reads (a… (+42 more)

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

### Community 249 - "Reset"
Cohesion: 0.19
Nodes (15): The same turn as `answer_turn` (same decide, limits and fallbacks), telling the…, ActionKnown, PhaseChanged, NamedTuple, The turn's final action, sent only once nothing can change it (a follow-up only…, The question text streamed so far is taken back: that draft failed, another one…, Reset, Settled (+7 more)

### Community 250 - "test_transcript.py"
Cohesion: 0.28
Nodes (10): fixture, shape(), started(), test_abandoned_session_stops_where_it_was_left(), test_answered_turns_come_back_in_conversation_order(), test_completed_session_shows_every_question(), test_fresh_session_shows_only_the_first_question(), test_missing_and_foreign_sessions_are_the_same_404() (+2 more)

### Community 251 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 252 - "RetryPolicy"
Cohesion: 0.02
Nodes (92): _Call, _OutOfTime, Logger, T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync…, The same rules for an async attempt; waits are awaited, so the event loop stays…, Log why a stamped error ends the call. Public for the stream, whose failure…, The state of one call (its start, budget, attempt count and event label). Built… (+84 more)

### Community 253 - "test_tracing_lifespan.py"
Cohesion: 0.20
Nodes (7): fastapi_testclient, The app lifespan runs the prompt check before anything else (prompt-registry…, The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 255 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.20
Nodes (9): Architecture & Design, Goals (standing in for the spec), Implementation Plan: Split interviews_dependencies.py by responsibility, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - ".stream"
Cohesion: 0.36
Nodes (3): ReasoningEffort, Reply, A text reply is streamed word by word; a FakeStream as scripted. An LLMError…

### Community 258 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 259 - "JobRole"
Cohesion: 0.06
Nodes (85): prompt_registry(), The app's registry, loaded once per process., InterviewType, JobRole, Level, EvalSetup, FeedbackEvalSetup, ExtraSetupFields (+77 more)

### Community 260 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Layer test and the note parser (step 7), Learn: a provider fallback chain (U3c, built; real-model runs pending)

### Community 261 - "hints_of"
Cohesion: 0.33
Nodes (10): hints_of(), mentions(), The hints on one case's result in Langfuse., test_a_cut_off_reply_hints_at_max_tokens_before_quality(), test_a_provider_error_hints_that_it_is_not_a_quality_problem(), test_a_reply_that_does_not_parse_hints_at_the_format(), test_a_right_action_with_a_different_gap_hints_at_an_ambiguous_label(), test_over_probing_a_normal_case_does_not_blame_an_injection() (+2 more)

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

### Community 266 - ".__call__"
Cohesion: 0.40
Nodes (3): Receive, Scope, Send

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

### Community 271 - "test_feedback_context.py"
Cohesion: 0.11
Nodes (31): Protocol, Strategy, Task, FeedbackScore, The score call: every thread whole, nothing droppable. Over its own limit it…, Save one whole turn in one commit: advance the session, the answer, the…, Affected Files & Patterns, Affected Files & Patterns (+23 more)

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.10
Nodes (17): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions (+9 more)

### Community 273 - "test_ai_config.py"
Cohesion: 0.14
Nodes (44): EmbeddingsSettings, GoogleSettings, Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones…, Reference-note retrieval, through Gemini's native endpoint. The key is…, env(), _google(), _load() (+36 more)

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

### Community 293 - "Learn: Knowledge-base RAG for the question writer (Slice 8a)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 7. What surprised me, 8. Check your understanding, Learn: Knowledge-base RAG for the question writer (Slice 8a)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.13
Nodes (15): One streamed-turn event as the dict sse-starlette encodes: the event name, and…, The controller's events as SSE frames. Closing this (a client that left) closes…, sse_frame(), sse_frames(), Changes Made, Completed Steps, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4) (+7 more)

### Community 296 - "summarize_decisions"
Cohesion: 0.13
Nodes (13): summarize_decisions(), Architecture & Design, Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat() (+5 more)

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.06
Nodes (25): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+17 more)

### Community 298 - "test_interview_report.py"
Cohesion: 0.10
Nodes (39): log_retrieval(), Which reference notes an interview got at start: mode, count, scores, how many…, render_text(), html_target(), main(), Path, Session, UUID (+31 more)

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

### Community 304 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): Assumptions to verify (external system behaviour), Blockers, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.10
Nodes (33): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, anyio_backend(), _Broken, code_of(), fixture (+25 more)

### Community 309 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.06
Nodes (31): LlmSettings, ProviderConfig, BaseModel, model_validator, Self, Speech-to-text (voice answers). The names do not share a prefix, so each field…, The speech vendor (Deepgram): one key and base URL serve both directions. No…, One listed provider, resolved from its vendor settings. (+23 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "Feature: Start an Interview (backend)"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: Start an Interview (backend), Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "ReadableRenderer"
Cohesion: 0.19
Nodes (11): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+3 more)

### Community 315 - "QuestionCategory"
Cohesion: 0.06
Nodes (75): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, ModelDecision, The decide call's reply (follow_up_decision_v1): `gap` is null for…, _check_question() (+67 more)

### Community 316 - "WithInterviewData"
Cohesion: 0.08
Nodes (29): The labelled text the write call is asked for (the parser reads it back…, A main-question write that carries the interview's own data: reference notes…, How many notes and whether the profile went into this write (numbers only, for…, WithInterviewData, 6. Try it yourself, Approaches Considered, Blockers & Resolutions, Implementation Plan: Prompt Registry (+21 more)

### Community 317 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 318 - "test_eval_runs.py"
Cohesion: 0.04
Nodes (64): _evaluation(), git_commit(), notes_fingerprint(), Any, CompletedProcess, Score, Run every case once, in order, as one Langfuse experiment run; whatever the run…, The short commit hash, `-dirty` when the working tree has changes, `unknown`… (+56 more)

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
Nodes (27): LevelGroup, Reactions are warmer for people early in their career and briefer for…, pick_reaction(), Random, A predefined, neutral acknowledgement for the answer just given; never the same…, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions (+19 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "bind_log_context"
Cohesion: 0.15
Nodes (15): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me (+7 more)

### Community 325 - "run_decide"
Cohesion: 0.18
Nodes (10): Clock, counting(), handler(), Fake time: only the retry waits move it, so the HTTP calls themselves are…, A transport handler that answers from `responses` in turn and counts the…, run_decide(), test_a_transport_error_stops_the_reply_loop(), test_both_layers_fully_used_never_exceed_the_worst_case() (+2 more)

### Community 326 - "test_profile_redaction.py"
Cohesion: 0.34
Nodes (13): assert_redacted(), assert_traced_in_full(), generations(), inputs(), anyio, resume-aware-interview Step 5: a write whose prompt carries the profile is…, run_stream_write(), run_write() (+5 more)

### Community 327 - "RecordingClient"
Cohesion: 0.12
Nodes (11): stream(), submit_the_same_answer_elsewhere(), fresh_limiter(), happy(), owner(), fixture, Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, Fake wall clock for the claim token and the stale takeover. (+3 more)

### Community 328 - "test_at_least_a_third_of_the_shipped_notes_are_not_drafted"
Cohesion: 0.15
Nodes (12): 2. Open work on 8a (yours, in this order), 3. Commands, 4. Environment gotchas, 5. Test baseline to compare against, 7. Reference material, Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL), 9. Go deeper / Still open, Testing Strategy (+4 more)

### Community 329 - "InterviewFeedback"
Cohesion: 0.40
Nodes (4): InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, The first claim of an interview's feedback. False when another request inserted…, test_the_feedback_row_is_deleted_with_its_interview()

### Community 330 - "StreamedTurn"
Cohesion: 0.33
Nodes (4): NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, StreamedTurn

### Community 331 - "U0 baselines"
Cohesion: 0.22
Nodes (8): Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines, U3b1 baselines (old call layer, before the interview calls move to LangChain)

### Community 332 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 333 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 334 - "note_parsing.py"
Cohesion: 0.23
Nodes (8): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), `parse_note` and `load_corpus` with the real section splitter, for tests that…

### Community 335 - "test_keyterms.py"
Cohesion: 0.47
Nodes (5): parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text()

### Community 336 - "experiments"
Cohesion: 0.50
Nodes (4): case(), experiments(), fixture, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…

### Community 337 - "5. What can go wrong"
Cohesion: 0.20
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 8. Check your understanding, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback), stored_scores_json() (+5 more)

### Community 338 - "Implementation: Langfuse Tracing"
Cohesion: 0.17
Nodes (11): Baseline Failures, Commit message suggestion, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 339 - "Feature: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Feature: Layered Modules (route -> controller -> service -> repository), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 340 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 341 - "GoogleEmbedder"
Cohesion: 0.03
Nodes (78): Embedder, EmbeddingResult, BaseModel, Protocol, build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, GoogleEmbedder, invoke() (+70 more)

### Community 344 - "SafeFetcher"
Cohesion: 0.07
Nodes (28): _decode(), FetchError, is_public_address(), BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach…, Scheme, credentials, port and every resolved address. Returns the address to… (+20 more)

### Community 347 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 348 - "interviews_feedback_dependencies.py"
Cohesion: 0.07
Nodes (57): get_chat_model(), get_tracer(), ChatModel, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); a disabled tracer when the lifespan…, get_db(), Session, get_answer_controller() (+49 more)

### Community 354 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 361 - "Implementation Plan: U1 structlog (structured JSON logs)"
Cohesion: 0.17
Nodes (11): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U1 structlog (structured JSON logs), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 362 - "ProviderChatModel"
Cohesion: 0.29
Nodes (8): _message(), ProviderChatModel, AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult, `route` is one provider, or a function from the call's system prompt to the…

### Community 363 - "clock"
Cohesion: 0.20
Nodes (8): Known Issues, 7. What surprised me, Eval log, _make(), _make(), handler(), clock(), Fake monotonic clock for the per-turn LLM budget; tests advance it (e.g. inside…

### Community 364 - "FeedbackService"
Cohesion: 0.36
Nodes (6): FeedbackFailedError, FeedbackInProgressError, The LLM could not produce valid scores in time: nothing partial is returned;…, FeedbackService, UUID, The feedback, generated now (True) or already stored (False). A stored result…

### Community 365 - "load_subgroups"
Cohesion: 0.25
Nodes (8): load_subgroups(), Any, BaseModel, Path, Self, Build the group from the environment and `env_file`; `None` reads the…, Every field of `model` that is a settings group, loaded from `env_file`, so a…, 8. Check your understanding

### Community 366 - "Learn: Streaming and latency (Slice 4, SSE)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Streaming and latency (Slice 4, SSE)

### Community 367 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 368 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

### Community 370 - "test_shipped_corpus.py"
Cohesion: 0.40
Nodes (3): parametrize, The shipped reference-note corpus (data/knowledge/): valid, broad enough, and…, test_every_role_and_level_has_enough_notes_for_filter_mode()

### Community 372 - "test_stream_write_makes_no_call_once_the_deadline_has_passed"
Cohesion: 0.50
Nodes (4): expired(), anyio, test_stream_write_makes_no_call_once_the_deadline_has_passed(), test_write_makes_no_call_once_the_deadline_has_passed()

## Knowledge Gaps
- **1280 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1275 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3045 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **63 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `test_tracing.py`, `profile_dependencies.py`, `AnswerService`, `test_summary_evals.py`, `interviews_rag_evals.py`, `test_profile_utils.py`, `Implementation Steps`, `test_feedback_endpoint.py`, `interviews_context.py`, `fake_reply`, `main`, `decision`, `U3: Migrate to LangChain + provider fallback chain`, `FakeChatModel`, `Implementation Plan: Eval runs in Langfuse (scores + datasets)`, `test_prompt_sync.py`, `LLMResult`, `test_profile_evals.py`, `summarize_decisions`, `LLMError`, `build_chat_model`, `llm`, `test_decide.py`, `Feature: Langfuse experiments for the interviews evals`, `pytest`, `PromptStore`, `test_tracing_routes.py`, `test_eval_runs.py`, `prompts_sync.py`, `test_profile_redaction.py`, `RecordingClient`, `interviews_constants.py`, `test_evals.py`, `experiments`, `test_write.py`, `GoogleEmbedder`, `test_chat_stream.py`, `FakeProvider`, `test_prompt_store.py`, `interviews_feedback_dependencies.py`, `interviews_evals.py`, `5. What can go wrong`, `test_prompt_store_context.py`, `ChatMessage`, `test_feedback_evals.py`, `FeedbackService`, `Completed Steps`, `test_generation_eval.py`, `ProfileLLM`, `AiSettings`, `Any`, `test_retrieval_eval.py`, `RetryPolicy`, `test_tracing_lifespan.py`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `AnswerService`, `test_speech_contracts.py`, `errors.py`, `interviews_rag_evals.py`, `test_retrieval_profile_cases.py`, `Implementation Steps`, `interviews_context.py`, `U3: Migrate to LangChain + provider fallback chain`, `.finish_answer`, `FakeChatModel`, `LLMResult`, `KnowledgeRepository`, `test_layers.py`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `llm`, `pytest`, `test_gateway.py`, `QuestionCategory`, `stream_chat`, `QuestionKind`, `FakeEmbedder`, `test_feedback_contract.py`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `interviews_constants.py`, `test_speech.py`, `GoogleEmbedder`, `test_chat_stream.py`, `test_stream_answer.py`, `FakeProvider`, `interviews_evals.py`, `LLMTimeoutError`, `Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `Completed Steps`, `Feature: Langfuse Tracing`, `Cuewise BE — Project Instructions`, `ModelProfile`, `Reset`, `RetryPolicy`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
- **Why does `LLMServerError` connect `LLMServerError` to `AnswerService`, `test_speech_contracts.py`, `test_deepgram.py`, `test_start_reference_notes.py`, `test_feedback_endpoint.py`, `FakeChatModel`, `LLMResult`, `KnowledgeRepository`, `summarize_decisions`, `LLMError`, `test_chat_contract.py`, `test_transcribe.py`, `test_gateway.py`, `test_start_llm.py`, `test_stream_turn.py`, `FakeEmbedder`, `test_profile_routes.py`, `run_decide`, `test_speech.py`, `test_evals.py`, `Tracer`, `GoogleEmbedder`, `test_chat_stream.py`, `EmbeddingKind`, `test_stream_answer.py`, `LLMTimeoutError`, `test_turn_unavailable.py`, `test_reference_note_context.py`, `test_feedback_evals.py`, `test_interview_report_formats.py`, `Grader`, `test_retrieval_eval.py`, `RetryPolicy`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 56 INFERRED edges - model-reasoned connections that need verification._
- **Are the 29 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 29 INFERRED edges - model-reasoned connections that need verification._
- **Are the 99 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 99 INFERRED edges - model-reasoned connections that need verification._
- **Are the 58 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 58 INFERRED edges - model-reasoned connections that need verification._
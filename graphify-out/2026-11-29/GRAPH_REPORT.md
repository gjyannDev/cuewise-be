# Graph Report - cuewise-be  (2026-11-29)

## Corpus Check
- 551 files · ~528,846 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 4, .example 1, .ini 1)

## Summary
- 7780 nodes · 22115 edges · 343 communities (294 shown, 49 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 4317 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ad5920b1`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- test_retry.py
- test_profile_eval_metrics.py
- Settings
- test_interview_report.py
- auth_service.py
- interviews_schema.py
- test_job_url_utils.py
- messages
- test_summary_evals.py
- upload_resume
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- test_config.py
- test_deepgram.py
- pydantic
- test_feedback_evals.py
- test_safe_fetch.py
- Completed Steps
- Implementation: Prompt Registry
- cuewise-be
- parse_write_reply
- profile_resume_files.py
- test_feedback_endpoint.py
- test_context_strategies.py
- LLMResult
- test_retrieval_profile_cases.py
- Generation
- Feature: Context Management for the Interview LLM Calls
- FakeChatModel
- done
- prompt_template
- check_sdks
- test_feedback_contract.py
- interviews_knowledge_utils.py
- test_layers.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_chat_contract.py
- User
- test_chat_stream.py
- test_transcribe.py
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- test_profile_read_resume.py
- interviews_job_url_service.py
- get_logger
- QuestionTurn
- llm
- test_create_interview.py
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- test_rag_evals.py
- Implementation Plan: UUID primary keys
- test_tracing_routes.py
- 4. How it works
- Rules
- prompt_sync.py
- .validate
- FakeEmbedder
- ground_profile
- test_profile_routes.py
- PromptStore
- RetryPolicy
- load_registry
- interviews_job_url_utils.py
- test_evals.py
- exception_handlers.py
- Learn: Knowledge-base RAG for the question writer (Slice 8a)
- test_gateway.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- Role
- scrub_contacts
- Langfuse
- interviews_report_render.py
- interviews_evals.py
- test_answer_guards.py
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation: U3b1 Interview calls on LangChain
- test_generation_eval.py
- How to evaluate an AI feature: from the command to the fix
- LLMBadResponseError
- InterviewQuestion
- pytest
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- FeedbackCaseResult
- test_turn_unavailable.py
- Langfuse Observability
- Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted
- CandidateProfile
- Implementation Plan: Interview Room (backend)
- Implementation: Langfuse Tracing
- parse_profile_reply
- case
- Implementation: U4 Prompt Registry
- Implementation: Context Management for the Interview LLM Calls
- ReplyAttempts
- test_reply_contract.py
- interviews_constants.py
- test_stream_turn.py
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- Implementation: U3b2 — Retrieval on LangChain
- interviews_retrieval_service.py
- Feature: Langfuse Tracing
- Langfuse
- Learn: Résumé-aware interview (Slice 8d)
- merge_note_rankings
- test_feedback_turn.py
- The fundamentals
- Langfuse Implementation Notes
- test_feedback_context.py
- summarize_job_description
- test_write.py
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- FeedbackEvalCase
- compute_overall
- Implementation: U1 structlog (structured JSON logs)
- ContextManager
- test_profile_redaction.py
- Langfuse Dataset Construction
- Langfuse v4 project migration
- UUIDPrimaryKeyMixin
- Implementation: Interview History List (backend)
- Judge Calibration
- profile_resume_utils.py
- build_usage_report
- Blind ranking
- Langfuse CI/CD
- Prompt Engineering
- Implementation Plan: Job URL (Slice 8b)
- Langfuse Implementation Notes
- test_a_request_whose_row_was_taken_over_stores_nothing
- Implementation: Eval runs in Langfuse (scores + datasets)
- check_prompts
- Feature: Interview Feedback and Scoring (Slice 6)
- Langfuse v4 project migration
- Judge Calibration
- Implementation Plan: Follow-up Questions (decide / write split)
- Langfuse CI/CD
- Prompt Engineering
- test_profile_evals.py
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- Implementation: Agentic Workflow v2
- Implementation: Job URL (Slice 8b)
- test_start_reference_notes.py
- test_answer_with_profile.py
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- StrategyOutput
- profile_reply.py
- run_generation
- interviews_knowledge_ingest.py
- test_factory.py
- test_start_with_profile.py
- test_interview_report_formats.py
- Implementation: LLM as the Interviewer (it asks the questions)
- typing
- ChatMessage
- Implementation Plan: Langfuse Tracing
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)
- test_llm_fixture.py
- Implementation: Split interviews_dependencies.py by responsibility
- test_prompt_sync.py
- Implementation: Three New Interview Roles (designer, qa, devops)
- score_json
- Feature: Start an Interview (backend)
- Implementation: Langfuse experiments for the interviews evals
- Implementation: Layered Modules (route -> controller -> service -> repository)
- Feature: Interview History List (backend)
- Implementation Plan: U1 structlog (structured JSON logs)
- test_context_controller.py
- test_chat_stream_live.py
- hint_for
- Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- Platform and DevOps practice
- Implementation Plan: LLM as the Interviewer (it asks the questions)
- interviews_feedback_service.py
- parametrize
- users_utils.py
- KnowledgeRepository
- Implementation Steps
- Implementation: Résumé-aware interview (Slice 8d)
- test_retrieval_eval.py
- interviews/conftest.py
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
- collections_abc
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- Cuewise BE — Project Instructions
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- check_core
- Implementation Plan: Context Management for the Interview LLM Calls
- .__init__
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- test_tracing_lifespan.py
- Implementation Plan: Split interviews_dependencies.py by responsibility
- Feature: Job URL (Slice 8b)
- test_answer_interview.py
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- build_context_manager
- Learn: Résumé upload and the candidate profile (Slice 8c)
- Role
- feedback_score_v1.md
- Learn: Adding interview roles (designer, qa, devops)
- feedback_score_v2.md
- Implementation Plan: Résumé-aware interview (Slice 8d)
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
- ._covers_every_criterion
- Langfuse Observability
- interviewer_v4.md
- test_reaction_pick.py
- interviewer_v5.md
- parse_arms
- ._generate
- Implementation Plan: U4 Prompt Registry
- main
- U2 (tenacity) vs. the U0 baseline
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- test_get_interview.py
- Slices in detail
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- lf
- test_deepgram_aura_live.py
- interviewer_v7_json.md
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- interviewer_v8.md
- interviewer_v8_json.md
- test_job_description_summary.py
- attempt
- Tracer
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- interviews_rag_evals.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- ResumeRefusal
- Learn: Layered architecture (route -> controller -> service -> repository)
- Feature: LLM as the Interviewer (it asks the questions)
- _LostClaim
- started
- .insert_feedback
- RecordingClient
- complete_chat
- Step 2: Event contract
- test_keyterms.py
- U0 baselines
- 5. What can go wrong
- ProviderChatModel
- Slices in detail
- GoogleEmbedder
- SafeFetcher
- chat.py
- test_log_context.py
- profile_service.py
- fixture
- experiments

## God Nodes (most connected - your core abstractions)
1. `Tracer` - 178 edges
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
- `Completed Steps` --references--> `to_llm_error()`  [INFERRED]
  docs/features/u3a-langchain-foundation/task.md → app/core/ai/chat_errors.py
- `Out of Scope` --references--> `FakeChatModel`  [INFERRED]
  docs/features/u4-prompt-registry/spec.md → app/core/ai/chat_fake.py
- `2. What it is` --references--> `ContextManager`  [INFERRED]
  docs/features/context-management/learnings.md → app/core/ai/context.py
- `Trade-offs & Rationale` --references--> `ContextManager`  [INFERRED]
  docs/features/follow-up-questions/plan.md → app/core/ai/context.py
- `1. Why it exists` --references--> `DeepgramTranscriber`  [INFERRED]
  docs/features/interview-room/learnings.md → app/core/ai/deepgram.py

## Import Cycles
- None detected.

## Communities (343 total, 49 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.07
Nodes (47): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, langchain_google_genai, MonkeyPatch, Any, chunks() (+39 more)

### Community 1 - "test_retry.py"
Cohesion: 0.14
Nodes (42): anyio_lowlevel, parse_retry_after(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, 5. What can go wrong, anyio_backend(), Clock, fields(), make_policy() (+34 more)

### Community 2 - "test_profile_eval_metrics.py"
Cohesion: 0.09
Nodes (49): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+41 more)

### Community 3 - "Settings"
Cohesion: 0.06
Nodes (41): ChatChain, Ordered `(provider name, chat model)` pairs; the first is the primary., build_chat_model(), _google_chat_model(), BaseChatModel, The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in…, ProviderConfig, model_validator (+33 more)

### Community 4 - "test_interview_report.py"
Cohesion: 0.10
Nodes (69): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, log_retrieval(), Which reference notes an interview got at start: mode, count, scores, how many…, render_text(), analysis(), answer(), emit_answer_turn() (+61 more)

### Community 5 - "auth_service.py"
Cohesion: 0.04
Nodes (78): InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, hash_password(), create_token(), decode_token() (+70 more)

### Community 6 - "interviews_schema.py"
Cohesion: 0.06
Nodes (59): HistorySortColumn, MessageKind, StrEnum, Transcript item kinds: a question comes from interview_questions, the other two…, The history columns GET /interviews sorts by; the values are the response's…, SessionStatus, SortDirection, interview_out() (+51 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.12
Nodes (36): extract_job_text(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, At most `limit` characters, cut at the last whitespace so no word is split;…, truncate_on_word(), jsonld(), page() (+28 more)

### Community 8 - "messages"
Cohesion: 0.11
Nodes (17): 2. What it is, Learning Log (`learnings.md`), 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself (+9 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (49): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+41 more)

### Community 10 - "upload_resume"
Cohesion: 0.20
Nodes (12): delete_profile(), get_profile(), post, ProfileUser, A PDF or Word résumé (multipart part `file`, up to 2 MB and 5 pages) becomes…, The signed-in user's profile; 404 `PROFILE_NOT_FOUND` before the first upload., Remove the signed-in user's profile for good; 204 also when there was none., upload_resume() (+4 more)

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

### Community 16 - "pydantic"
Cohesion: 0.07
Nodes (36): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, UsersController (+28 more)

### Community 17 - "test_feedback_evals.py"
Cohesion: 0.15
Nodes (22): Grader, main(), Step 8 of the feedback plan: the feedback eval task (`--task feedback`). The…, A fake provider: scores every criterion `value`, quoting the start of each…, _result(), run_main(), scores_on(), test_a_case_in_its_band_passes_every_check() (+14 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (42): FetchedPage, Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request (+34 more)

### Community 19 - "Completed Steps"
Cohesion: 0.12
Nodes (40): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, KnowledgeChunkScope, One (role, level) a chunk applies to. Rows instead of array columns, so the…, Store one chunk with its scopes, retiring the row it replaces, in one commit (a…, _embed(), ingest_corpus(), IngestCounts (+32 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 26 - "parse_write_reply"
Cohesion: 0.13
Nodes (17): _check_lengths(), _has_markup(), _normalized(), parse_write_reply(), _question_score(), Case and whitespace don't make a quote different; anything else (words,…, The write call's text, slot by slot: every section once and in order, list…, _slots() (+9 more)

### Community 27 - "profile_resume_files.py"
Cohesion: 0.12
Nodes (29): _content(), _escape(), _fill(), Image, make_pdf(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, A PDF with one page per list. `encrypt` adds a standard security handler whose… (+21 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.19
Nodes (34): InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, interview(), post(), parametrize, POST and GET /api/v1/interviews/{id}/feedback: the end-to-end seam for the…, Insert a stored interview: one main question per answer, optional follow-ups…, row() (+26 more)

### Community 29 - "test_context_strategies.py"
Cohesion: 0.17
Nodes (36): decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap(), test_a_maximum_interview_stays_under_the_limit_and_beats_full_history_once_it_outgrows_the_window() (+28 more)

### Community 30 - "LLMResult"
Cohesion: 0.03
Nodes (150): BuiltContext, ContextReport, ContextTooLargeError, _log(), Exception, NamedTuple, Context management: the one place that decides what each LLM call sends. The…, Even with every droppable entry gone the input is over the strategy's limit. (+142 more)

### Community 31 - "test_retrieval_profile_cases.py"
Cohesion: 0.14
Nodes (25): case_set_problems(), ExtraSetup, _is_short_items(), _print_retrieval_row(), BaseModel, A generation-only setup, run with arm D or E: the injection and the mismatch…, One retrieval case's outcome: the ranking by meaning and its metrics, the…, The run's averages, as the console prints them: an errored case counts as a… (+17 more)

### Community 32 - "Generation"
Cohesion: 0.06
Nodes (32): AbstractContextManager, Generation, Any, TraceLabels, The stream was closed before it finished (client left, or the turn's deadline…, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, The Langfuse SDK client, for tooling in `core/ai` that manages prompts (the…, A named step inside the current trace (a Langfuse `chain`): the generations and… (+24 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.05
Nodes (93): fake_reply(), FakeChatModel, BaseChatModel, An AIMessage shaped like Gemini's: usage in `usage_metadata` (None = the vendor…, Pops one scripted reply per call: text (wrapped by `fake_reply`), a ready…, NamedTuple, A structured call's outcome: the parsed object, or None with `error` saying why…, Structured (+85 more)

### Community 35 - "done"
Cohesion: 0.07
Nodes (30): done(), Progress, 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+22 more)

### Community 36 - "prompt_template"
Cohesion: 0.14
Nodes (22): chat_messages(), LangChain messages in our own shape, so the trace reads as role + text., prompt_template(), Any, The conversion of a prompt's text (`prompt_registry.py` reads the files) into a…, What the template sends for `values`, in our message shape: the system text,…, The system message from a prompt's `{{name}}` text, then the history through a…, render_messages() (+14 more)

### Community 37 - "check_sdks"
Cohesion: 0.21
Nodes (12): Layer test and the note parser (step 7), Review, check_sdks(), _is_llm_library(), _may_import_llm_libraries(), parametrize, app/core/ai/** and app/modules/<feature>/ai/**., Every import of LangChain or a vendor SDK in an `app/` file outside… (+4 more)

### Community 38 - "test_feedback_contract.py"
Cohesion: 0.24
Nodes (27): assess_evidence(), parse_score_reply(), The score call's closed JSON, checked against the interview it scored. Raises…, The pre-check, before any LLM call: enough main questions have a real answer to…, parametrize, question_json(), The feedback contract (interviews_feedback.py): the code pre-check, the score…, reason_of() (+19 more)

### Community 39 - "interviews_knowledge_utils.py"
Cohesion: 0.06
Nodes (60): invoke(), NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, _hash(), _listed() (+52 more)

### Community 40 - "test_layers.py"
Cohesion: 0.18
Nodes (20): ast, 5. What can go wrong, Blockers & Resolutions, Known Issues, check_layers(), _one(), The layer rules of app/modules (CLAUDE.md, "Architecture"): route -> controller…, Every layer-rule violation in `files` (repo-relative path -> source), as… (+12 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_chat_contract.py"
Cohesion: 0.11
Nodes (30): Build, langchain_core_prompts, StreamOutcome, _collect(), _fake(), _fake_stream(), _gemini(), _gemini_stream() (+22 more)

### Community 44 - "User"
Cohesion: 0.07
Nodes (67): alias, AnswerControllerDep, ForbiddenError, RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., Permission, Route guard: the caller's DB role must be one of `roles`. Use for coarse gates…, Route guard: the caller's DB role must grant every permission in `perms`. (+59 more)

### Community 45 - "test_chat_stream.py"
Cohesion: 0.15
Nodes (29): fake_chunks(), BaseException, A streamed reply: one chunk per text part, an exception raised where it stands…, 1. Why it exists, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Still open (+21 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.08
Nodes (28): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+20 more)

### Community 47 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Baseline Failures, Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions (+6 more)

### Community 48 - "test_profile_read_resume.py"
Cohesion: 0.15
Nodes (36): make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), _clean(), NamedTuple, _read_docx(), _read_pdf(), read_resume() (+28 more)

### Community 49 - "interviews_job_url_service.py"
Cohesion: 0.10
Nodes (38): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError (+30 more)

### Community 50 - "get_logger"
Cohesion: 0.07
Nodes (33): BaseTransport, get_logger(), Logger, AsyncBaseTransport, 5. What can go wrong, fastapi_responses, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on… (+25 more)

### Community 51 - "QuestionTurn"
Cohesion: 0.09
Nodes (28): App data at the end of the last user message; untrusted parts (questions,…, _status_block(), A running note is optional model output about the latest answer; it is sent…, The job-description summary replaces the original on every later call, so it…, validate_note(), validate_summary(), Every stored question, grouped by interview in creation order (UUIDv7), for the…, interviewer_history() (+20 more)

### Community 52 - "llm"
Cohesion: 0.12
Nodes (22): Acceptance Criteria, Functional, Non-Functional, Requirements, anyio_backend(), as_v5_text(), _decision_json(), llm() (+14 more)

### Community 53 - "test_create_interview.py"
Cohesion: 0.15
Nodes (20): parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_database_rejects_two_in_progress_sessions_for_one_user(), session_for() (+12 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.13
Nodes (39): 5. What can go wrong, Open Questions, fail(), error(), import_url(), _post(), long_posting(), page() (+31 more)

### Community 56 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.09
Nodes (21): _formatter(), _json(), _json_renderer(), Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases (+13 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.09
Nodes (56): group_requests(), The events of each request, oldest request first (the id is on every line of…, analyze_interview(), analyze_rollup(), _answer_growth(), _avg(), Bundle, _call_table() (+48 more)

### Community 58 - "test_rag_evals.py"
Cohesion: 0.08
Nodes (46): ArmSummary, build_sheet(), competencies_of(), filter_baseline(), _post_judgements(), _profile_scores(), Collection, Exception (+38 more)

### Community 59 - "Implementation Plan: UUID primary keys"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: UUID primary keys, Overview, Project Rules Applied, Ready to Implement, Requirements (no spec; derived) -> Implementation (+2 more)

### Community 60 - "test_tracing_routes.py"
Cohesion: 0.14
Nodes (4): fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, traces()

### Community 61 - "4. How it works"
Cohesion: 0.11
Nodes (20): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+12 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompt_sync.py"
Cohesion: 0.10
Nodes (30): PromptEntry, PromptRegistry, check(), main(), promote(), push(), Any, Exception (+22 more)

### Community 64 - ".validate"
Cohesion: 0.12
Nodes (11): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding (+3 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.10
Nodes (47): EmbedCall, FakeEmbedder, NamedTuple, Test doubles for the Transcriber, SpeechSynthesizer and Embedder: scripted…, Deterministic vectors (seeded by each text), or scripted ones per text so a…, How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, hashlib (+39 more)

### Community 66 - "ground_profile"
Cohesion: 0.21
Nodes (18): _appears(), ground_profile(), keep(), _normalized(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, The profile with every short item the source text does not contain dropped, and…, profile() (+10 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "PromptStore"
Cohesion: 0.07
Nodes (26): build_prompt_store(), PromptStore, Any, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built…, The route's last good Langfuse text, else its routed repo version. Never does…, Exactly this registry version's repo file (an eval's `--prompt`, or a test),…, Fetch every served route's label once. A failure or an unmatched text leaves… (+18 more)

### Community 69 - "RetryPolicy"
Cohesion: 0.02
Nodes (97): _OutOfTime, BaseException, Logger, T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync…, The same rules for an async attempt; waits are awaited, so the event loop stays…, Log why a stamped error ends the call. Public for the stream, whose failure…, Stop when the coming wait would end at or past the call's budget. tenacity runs… (+89 more)

### Community 70 - "load_registry"
Cohesion: 0.14
Nodes (29): load_registry(), StrEnum, Status, _entry(), ok(), fixture, The JSON prompt registry: typed lookup and the guards that keep files, hashes,…, Write `<name>.md` files and a registry describing them; `overrides` patches… (+21 more)

### Community 71 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 72 - "test_evals.py"
Cohesion: 0.07
Nodes (103): load_cases(), Path, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat(), console_number(), decision(), failed() (+95 more)

### Community 73 - "exception_handlers.py"
Cohesion: 0.12
Nodes (28): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+20 more)

### Community 74 - "Learn: Knowledge-base RAG for the question writer (Slice 8a)"
Cohesion: 0.10
Nodes (18): 2. Open work on 8a (yours, in this order), 3. Commands, 4. Environment gotchas, 5. Test baseline to compare against, 7. Reference material, Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL), 1. Why it exists, 2. What it is (+10 more)

### Community 75 - "test_gateway.py"
Cohesion: 0.05
Nodes (56): FakeTranscriber, Scripted transcripts (text, a full result, or an error), one per call; records…, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+48 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues (+8 more)

### Community 77 - "Role"
Cohesion: 0.20
Nodes (23): candidate_profile_block(), profile_query_text(), The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, BaseModel, The multipart upload: exactly one part, `file`. Extra form fields are refused., ResumeUploadIn (+15 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.24
Nodes (13): _phone_or_keep(), The text with email addresses and phone numbers replaced by placeholders;…, scrub_contacts(), Match, parametrize, scrub_contacts: email addresses and phone numbers removed before the résumé…, test_a_plain_email_is_removed(), test_an_email_with_plus_dots_and_subdomains_is_removed() (+5 more)

### Community 79 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 80 - "interviews_report_render.py"
Cohesion: 0.15
Nodes (26): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+18 more)

### Community 81 - "interviews_evals.py"
Cohesion: 0.06
Nodes (80): anyio_from_thread, _action_and_gap(), _add_usage(), _case_inputs(), CaseResult, Check, check_decision(), check_reply() (+72 more)

### Community 82 - "test_answer_guards.py"
Cohesion: 0.14
Nodes (13): message_count(), fixture, parametrize, An owner with a started 3-question interview: (owner, session_id, first…, started(), test_any_question_but_the_current_one_is_the_same_409(), test_database_failure_while_saving_the_answer_persists_nothing(), failing_commit() (+5 more)

### Community 83 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+5 more)

### Community 84 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.12
Nodes (15): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+7 more)

### Community 85 - "test_generation_eval.py"
Cohesion: 0.16
Nodes (33): Read your filled-in sheet, print how often each arm ranked first, then post…, run_ranking(), 5. What can go wrong, arm_of(), fill(), generated(), posted(), parametrize (+25 more)

### Community 86 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.14
Nodes (16): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+8 more)

### Community 87 - "LLMBadResponseError"
Cohesion: 0.10
Nodes (37): EmbeddingKind, EmbeddingSizeError, StrEnum, The embedding contract features code against, separate from the chat model. An…, A vector of another length than configured. Vectors of different sizes can't be…, Response, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, LLMBadResponseError (+29 more)

### Community 88 - "InterviewQuestion"
Cohesion: 0.03
Nodes (82): build_threads(), Stored rows as plain values, one thread per main question in interview order (a…, MessageRole, InterviewMessage, InterviewQuestion, InterviewSession, A candidate answer or the interviewer's reaction to one question. The questions…, A question as it was shown: written by the LLM, or (older sessions) stored up… (+74 more)

### Community 89 - "pytest"
Cohesion: 0.12
Nodes (17): pytest, The generation eval's arms D and E (resume-aware-interview Step 9a; seam S5).…, A fake LLM that keeps every prompt, answering each main question with a new…, RecordingWriter, run(), test_arms_c_d_e_are_one_run_each_with_their_prompt_and_profile(), test_every_arm_including_c_is_scored_against_the_setups_profile(), test_profile_arms_add_the_injection_and_mismatch_setups() (+9 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.15
Nodes (30): 5. What can go wrong, BlockingClient, LangfusePrompt, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served(), store() (+22 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "FeedbackCaseResult"
Cohesion: 0.17
Nodes (17): criterion_spread(), feedback_hints_for(), FeedbackCaseResult, level_gap_check(), _print_case(), ChatModel, The pair's check, or None when there is nothing to compare: no pair, or either…, One case through the same pre-check, score call, write call and template… (+9 more)

### Community 93 - "test_turn_unavailable.py"
Cohesion: 0.23
Nodes (12): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+4 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.08
Nodes (23): AIMessage, Any, BaseMessage, BaseModel, ChatGenerationChunk, ChatResult, Runnable, Affected Files & Patterns (+15 more)

### Community 96 - "CandidateProfile"
Cohesion: 0.13
Nodes (28): CandidateProfile, ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple, Scoring an extracted profile against a hand-labelled synthetic résumé (resume-…, score_profile() (+20 more)

### Community 97 - "Implementation Plan: Interview Room (backend)"
Cohesion: 0.10
Nodes (20): BaseModel, Every speech setting in one read-only group, so the speech factories depend on…, Speech-to-text (voice answers)., Text-to-speech (the interviewer's voice)., The speech vendor's settings, grouped (see `Settings.speech`). One key and base…, _SpeechPart, SpeechSettings, SttSettings (+12 more)

### Community 98 - "Implementation: Langfuse Tracing"
Cohesion: 0.17
Nodes (11): Baseline Failures, Commit message suggestion, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 99 - "parse_profile_reply"
Cohesion: 0.29
Nodes (16): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, parametrize, parse_profile_reply: the model's JSON -> a capped, cleaned CandidateProfile, or…, reply(), test_a_fenced_reply_is_read(), test_a_reply_outside_the_schema_is_invalid(), test_a_reply_that_is_not_one_json_object_is_invalid() (+8 more)

### Community 100 - "case"
Cohesion: 0.21
Nodes (16): feedback_scores_for(), feedback_trace_output(), What came out next to what was wanted: the verdict, the overall against its…, (name, value, comment) per check, plus `valid_reply` and `case_passed`. An…, case(), run_feedback_case(), test_a_passing_case_has_no_hints(), test_a_provider_error_is_the_cases_error() (+8 more)

### Community 101 - "Implementation: U4 Prompt Registry"
Cohesion: 0.11
Nodes (16): The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U4 Prompt Registry (+8 more)

### Community 102 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 103 - "ReplyAttempts"
Cohesion: 0.22
Nodes (12): Iterate to get `(attempt, seconds_left)` for each reply attempt that may start.…, ReplyAttempts, clock_of(), parametrize, The attempt header the four reply loops share (decide, write, write stream,…, `time_left` returning each value in turn., test_a_cancellation_in_the_loop_body_is_not_swallowed(), test_a_retry_with_less_than_the_minimum_time_left_does_not_start() (+4 more)

### Community 104 - "test_reply_contract.py"
Cohesion: 0.06
Nodes (61): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split) (+53 more)

### Community 105 - "interviews_constants.py"
Cohesion: 0.03
Nodes (165): prompt_registry(), The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, The app's registry, loaded once per process., Which text each route sends: Langfuse's, when it matches a registry version of…, FeedbackScoreInputs, FeedbackWriteInputs, NamedTuple, What the interview LLM calls send: the tasks and strategies registered with the… (+157 more)

### Community 106 - "test_stream_turn.py"
Cohesion: 0.11
Nodes (46): ActionKnown, Delta, PhaseChanged, NamedTuple, The turn's final action, sent only once nothing can change it (a follow-up only…, The next chunk of the question being written (shown as it arrives)., The question text streamed so far is taken back: that draft failed, another one…, Reset (+38 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.10
Nodes (27): Call, _int(), _json_event(), LogEvent, parse_log(), NamedTuple, Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).… (+19 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "Implementation: U3b2 — Retrieval on LangChain"
Cohesion: 0.06
Nodes (36): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+28 more)

### Community 111 - "interviews_retrieval_service.py"
Cohesion: 0.11
Nodes (27): Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip, EligibleChunk, NamedTuple, _degrade_reason(), _log_level() (+19 more)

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

### Community 116 - "test_feedback_turn.py"
Cohesion: 0.07
Nodes (39): Any, ChatModel, Runnable, TraceLabels, `prompt | model` streamed: text chunks, then the LLMResult. Raises an LLMError…, stream_chat(), ModelDecision, ModelEvidence (+31 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (24): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+16 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_feedback_context.py"
Cohesion: 0.24
Nodes (19): Evidence, FeedbackThread, NamedTuple, One main question with its follow-ups and every answer: what one set of scores…, ThreadTurn, Step 4 of the feedback plan: what the score and write calls send, through the…, score_inputs(), scored() (+11 more)

### Community 120 - "summarize_job_description"
Cohesion: 0.17
Nodes (19): ChatModel, NamedTuple, What one summary call gave: the usable summary (None when it can't replace the…, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), SummaryOutcome, llm_lines(), no_retry_waits() (+11 more)

### Community 121 - "test_write.py"
Cohesion: 0.31
Nodes (16): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried() (+8 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "FeedbackEvalCase"
Cohesion: 0.11
Nodes (17): Band, _band_check(), check_feedback(), feedback_dataset_items(), FeedbackEvalCase, load_feedback_cases(), Any, model_validator (+9 more)

### Community 124 - "compute_overall"
Cohesion: 0.22
Nodes (12): compute_overall(), QuestionScore, The mean of every criterion score of every main question, rounded half up to…, Plain, stiff, always valid: built from the stored scores and the score call's…, _template_note(), template_text(), 6. Try it yourself, score() (+4 more)

### Community 125 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.15
Nodes (12): Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links, Open Questions (+4 more)

### Community 126 - "ContextManager"
Cohesion: 0.20
Nodes (17): ContextManager, Task, An earlier question as the model would have written it. A follow-up was written…, WindowLedger, test_over_the_limit_drops_ledger_entries_first_then_window_turns_never_the_latest(), manager(), test_the_guard_never_drops_the_current_thread(), manager() (+9 more)

### Community 127 - "test_profile_redaction.py"
Cohesion: 0.16
Nodes (26): parse_decision_reply(), The decide call suggests; the code still applies the follow-up cap and the time…, FollowUpAction, What the decide call may answer (a closed list: anything else is an invalid…, Completed Steps, decision(), parametrize, The decide call's contract: {action, gap, note}, closed lists, gap present… (+18 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "UUIDPrimaryKeyMixin"
Cohesion: 0.04
Nodes (62): ErrorResponse, Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin, ASGIApp, Affected Files & Patterns, Architecture & Design (+54 more)

### Community 131 - "Implementation: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Interview History List (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.13
Nodes (28): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship(), _hex_lightness() (+20 more)

### Community 134 - "build_usage_report"
Cohesion: 0.22
Nodes (15): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, main(), Session, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately() (+7 more)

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

### Community 140 - "test_a_request_whose_row_was_taken_over_stores_nothing"
Cohesion: 0.14
Nodes (7): Any, datetime, Take over a `failed` row, or a `generating` one whose request died (started…, Write to the row only while this request still holds its claim (still…, FakeObservation, test_a_request_whose_row_was_taken_over_stores_nothing(), taken_over()

### Community 142 - "Implementation: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Deviations from Plan, Implementation: Eval runs in Langfuse (scores + datasets), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 143 - "check_prompts"
Cohesion: 0.14
Nodes (28): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 5. What can go wrong (+20 more)

### Community 144 - "Feature: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.09
Nodes (19): summary(), Constraints, Input, Output, Role, Task, Acceptance Criteria, Blockers (+11 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "Implementation Plan: Follow-up Questions (decide / write split)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Follow-up Questions (decide / write split), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 148 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "test_profile_evals.py"
Cohesion: 0.17
Nodes (12): build_file(), load_cases(), Path, The case as the file a candidate would upload. Hidden lines are white (PDF) or…, LabelledModel, Any, The profile eval runner offline: every synthetic case builds into a readable…, Answers each case with its own label, so the scores test the pipeline and the… (+4 more)

### Community 151 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links (+7 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b), Known Issues, Links, Skills Consulted During Implementation, Status (+4 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.11
Nodes (30): get_embedder(), Request, Built once at startup (app lifespan); None without the Google key or when the…, embedder(), has_notes(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,… (+22 more)

### Community 156 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.06
Nodes (28): 9. Review gate (user), Baseline Failures, Changes Made, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links, Open Questions (+20 more)

### Community 159 - "StrategyOutput"
Cohesion: 0.14
Nodes (22): `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, _counts(), The text this build sends: a pinned version's repo file, else what the store…, The system prompt as a template with this interview's values bound; the history…, _resolve(), _templated(), interviewer_input_messages() (+14 more)

### Community 160 - "profile_reply.py"
Cohesion: 0.11
Nodes (22): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, fit(), ModelProject, ModelRole (+14 more)

### Community 161 - "run_generation"
Cohesion: 0.05
Nodes (70): One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,…, Run `task` once per item as one Langfuse experiment run (a dataset run the UI…, interviewer_prompt_version(), The interviewer prompt a write or stream run actually used: `--prompt` for the…, feedback_run_scores() (+62 more)

### Community 162 - "interviews_knowledge_ingest.py"
Cohesion: 0.12
Nodes (22): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), main(), _parser(), ArgumentParser, Session, Ingest the reference notes into the database (knowledge-base RAG). uv run… (+14 more)

### Community 163 - "test_factory.py"
Cohesion: 0.08
Nodes (35): build_embedder(), build_transcriber(), Speech-to-text for voice answers; None without a key. Never traced: audio and…, Embeddings for reference-note retrieval; None without the Google key (notes are…, 1. Where 8a stands, Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a) (+27 more)

### Community 164 - "test_start_with_profile.py"
Cohesion: 0.26
Nodes (15): 5. What can go wrong, first_question(), profile_of(), Starting an interview with the candidate's profile (resume-aware-interview Step…, A synthetic profile whose every free-text field carries `marker`, so a leak…, sent(), sessions(), test_a_refused_start_leaves_the_interview_in_progress_alone() (+7 more)

### Community 165 - "test_interview_report_formats.py"
Cohesion: 0.27
Nodes (12): structlog, _call(), _context_build(), emit_golden_interview(), golden_session(), _http(), _question(), The interview report must not move when the log format changes (U1 structlog,… (+4 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "typing"
Cohesion: 0.03
Nodes (67): Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), Base, get_db(), Session, get_answer_controller() (+59 more)

### Community 169 - "ChatMessage"
Cohesion: 0.08
Nodes (35): estimate_tokens(), langchain_message(), BaseMessage, Our message as a LangChain message object (never a `("role", "text")` tuple:…, ChatMessage, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, Step 11: `FakeProvider.stream` (+27 more)

### Community 170 - "Implementation Plan: Langfuse Tracing"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 171 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 172 - "Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)"
Cohesion: 0.15
Nodes (14): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+6 more)

### Community 173 - "test_llm_fixture.py"
Cohesion: 0.33
Nodes (9): _ask(), parametrize, The `llm` fixture (U3b1): the chat model the app gets serves every task,…, _streamed(), test_a_scripted_error_reaches_the_chat_model_caller_unchanged(), test_one_write_script_serves_blocking_and_streamed_calls_in_order(), test_the_chat_model_routes_by_system_prompt(), test_the_summary_goes_to_its_own_chat_fake() (+1 more)

### Community 174 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 175 - "test_prompt_sync.py"
Cohesion: 0.17
Nodes (18): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing() (+10 more)

### Community 176 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.15
Nodes (12): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 177 - "score_json"
Cohesion: 0.26
Nodes (12): happy(), score_json(), test_a_mixed_interview_scores_each_question_on_its_own_categorys_criteria(), test_a_second_post_during_generation_gets_409_and_one_row_exists(), test_a_stated_total_and_an_injected_answer_cannot_move_the_overall(), test_after_a_failure_post_again_regenerates_on_the_same_row(), test_an_invalid_score_reply_is_retried_once_and_a_valid_retry_is_used(), test_follow_up_answers_count_as_evidence_for_their_thread() (+4 more)

### Community 178 - "Feature: Start an Interview (backend)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: Start an Interview (backend), Functional, Goal, Non-Functional, Out of Scope (+4 more)

### Community 179 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): 13. Phase 2 real runs (yours), Baseline Failures, Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions (+6 more)

### Community 180 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 181 - "Feature: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal, Non-Functional (+5 more)

### Community 182 - "Implementation Plan: U1 structlog (structured JSON logs)"
Cohesion: 0.17
Nodes (11): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U1 structlog (structured JSON logs), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 183 - "test_context_controller.py"
Cohesion: 0.36
Nodes (10): candidate_messages(), noted(), run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer(), test_notes_never_appear_in_responses_or_logs() (+2 more)

### Community 184 - "test_chat_stream_live.py"
Cohesion: 0.23
Nodes (9): asyncio, Changes Made, _model(), AIMessageChunk, Opt-in spike (U3b1 FR1): how the real Gemini chat model streams through…, _stream(), test_stream_usage_and_finish_reason_match_a_blocking_call(), test_tiny_timeout_fails_before_the_first_chunk() (+1 more)

### Community 185 - "hint_for"
Cohesion: 0.18
Nodes (12): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the…, reason_codes(), test_a_rate_limit_hint_says_it_is_not_a_quality_problem(), test_every_other_failure_has_a_hint() (+4 more)

### Community 186 - "Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 187 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.17
Nodes (19): Baseline Failures, Baseline Failures, Testing Strategy, Baseline Failures, Testing Strategy, Baseline Failures, budget(), llm_lines() (+11 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "Implementation Plan: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Learning Log (`learnings.md`), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 190 - "interviews_feedback_service.py"
Cohesion: 0.08
Nodes (48): FeedbackFailedError, FeedbackInProgressError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, BaseModel, End-of-interview feedback: what the score and write calls must return, and the…, The scores and evidence from the score call, then the text. Read back through…, The validated scores with their questions' text and category, ready to store… (+40 more)

### Community 191 - "parametrize"
Cohesion: 0.18
Nodes (11): parametrize, test_a_listed_provider_needs_its_key_model_and_url(), test_an_empty_or_blank_provider_list_refuses_to_start(), test_an_invalid_prompt_source_refuses_to_start(), test_blank_removed_settings_are_tolerated(), test_embedding_limits_must_be_positive(), test_prompt_source_accepts_the_three_sources(), test_prompt_timings_must_be_positive() (+3 more)

### Community 193 - "KnowledgeRepository"
Cohesion: 0.06
Nodes (46): alembic_config, downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, portable_vector(), Column types shared by every module., A fixed-size vector column: pgvector's `vector(size)` on Postgres, a JSON list…, InterviewSessionChunk, KnowledgeChunk (+38 more)

### Community 203 - "Implementation Steps"
Cohesion: 0.17
Nodes (12): Implementation Steps, Phase A: plumbing and progress events, Phase B: streaming the question text, Step 0: Rename the provider to a vendor-neutral name, Step 10: `OpenAICompatibleProvider.stream`, Step 14: The event loop stays free, Step 15: Evals, Step 16: Measure, document, finish (+4 more)

### Community 207 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues (+8 more)

### Community 211 - "test_retrieval_eval.py"
Cohesion: 0.19
Nodes (21): embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, 15 cases with the kinds the label rules require: most expect API design first;…, run() (+13 more)

### Community 212 - "interviews/conftest.py"
Cohesion: 0.03
Nodes (120): _DeepgramAdapter, DeepgramSynthesizer, DeepgramTranscriber, attempt(), _parse(), Response, T, Deepgram over plain httpx: pre-recorded speech-to-text (`POST /v1/listen`, Nova… (+112 more)

### Community 220 - "LLMError"
Cohesion: 0.05
Nodes (80): _from_status(), _google_error(), _mapped(), BaseException, Map what the LangChain/Gemini call layer raises to our LLMError types (spec…, The LLMError for `exc`, with `exc` as its cause. Messages are fixed text: a…, Seconds from the error's `google.rpc.RetryInfo` detail (Google's Retry-After);…, _retry_after() (+72 more)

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
Cohesion: 0.18
Nodes (10): Blockers, Constraints, Feature: Layered Modules (route -> controller -> service -> repository), Goal, Non-Functional, Out of Scope, Problem, Requirements (+2 more)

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

### Community 244 - "collections_abc"
Cohesion: 0.04
Nodes (98): Langfuse tracing: nothing outside `core/ai/` imports the SDK. `Tracer` is the…, _usage_details(), InterviewerUnavailableError, QuestionNotCurrentError, Every LLM provider failed (or the reply was unusable) before a question could…, current_request_id(), The app's logging: structlog on top of the standard library's `logging`. Every…, log_stream_summary() (+90 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "check_core"
Cohesion: 0.25
Nodes (8): Skills Consulted During Implementation, check_core(), _imports(), Every `app/core` import of a feature module (`app.modules...`): core is shared…, (absolute module, imported names) per import statement; relative imports…, test_a_core_file_importing_a_feature_module_is_reported(), test_a_core_file_importing_only_core_and_libraries_is_clean(), test_the_real_core_imports_no_feature_module()

### Community 249 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.20
Nodes (9): Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 251 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 252 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+6 more)

### Community 253 - "test_tracing_lifespan.py"
Cohesion: 0.20
Nodes (7): fastapi_testclient, The app lifespan runs the prompt check before anything else (prompt-registry…, The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 255 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.20
Nodes (9): Architecture & Design, Goals (standing in for the spec), Implementation Plan: Split interviews_dependencies.py by responsibility, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 258 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 259 - "build_context_manager"
Cohesion: 0.06
Nodes (47): lifespan(), FastAPI, build_context_manager(), FullHistory, A main-question write that carries the interview's own data: reference notes…, `prompts` maps a strategy name to a prompt version (the eval runner's --prompt,…, WithInterviewData, The labelled text the write call is asked for (the parser reads it back… (+39 more)

### Community 260 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 261 - "Role"
Cohesion: 0.08
Nodes (27): verify_password(), permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role, main(), Session, test_admin_holds_every_user_permission() (+19 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 264 - "feedback_score_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 265 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Ready to Implement, Skills Consulted (+2 more)

### Community 266 - "tests/conftest.py"
Cohesion: 0.02
Nodes (103): Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler, health_check(), CurrentUserDep, Baseline Failures (+95 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "errors.py"
Cohesion: 0.11
Nodes (32): AppError, AudioTooLargeError, AudioTooLongError, BadRequestError, ConflictError, ErrorBody, FeedbackNotFoundError, NoSpeechError (+24 more)

### Community 270 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

### Community 271 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional (+6 more)

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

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

### Community 291 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 292 - "interviewer_v4.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 293 - "test_reaction_pick.py"
Cohesion: 0.26
Nodes (13): LevelGroup, Reactions are warmer for people early in their career and briefer for…, test_the_rubric_anchors_five_levels_for_every_criterion_and_both_level_groups(), pick(), parametrize, test_a_one_entry_pool_still_works(), test_every_category_and_level_group_has_a_pool(), test_final_answer_uses_the_closing_pool() (+5 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "parse_arms"
Cohesion: 0.40
Nodes (6): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, parametrize, test_arms_are_parsed_case_insensitively_in_a_fixed_order(), test_the_sheet_labels_every_selected_arm_once_and_keeps_the_key_apart(), test_unknown_repeated_or_single_arms_are_refused()

### Community 296 - "._generate"
Cohesion: 0.50
Nodes (3): Any, BaseMessage, ChatResult

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.06
Nodes (25): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+17 more)

### Community 298 - "main"
Cohesion: 0.16
Nodes (18): html_target(), main(), Path, Session, UUID, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order., read_log_lines() (+10 more)

### Community 299 - "U2 (tenacity) vs. the U0 baseline"
Cohesion: 0.33
Nodes (5): An extra set of runs (not used for the verdict), Failures, Scores, Still to do, U2 (tenacity) vs. the U0 baseline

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

### Community 308 - "lf"
Cohesion: 0.67
Nodes (3): lf(), fixture, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse…

### Community 309 - "test_deepgram_aura_live.py"
Cohesion: 0.40
Nodes (5): anyio_backend(), _lines(), fixture, Opt-in: real calls to Deepgram Aura text-to-speech (interview-room Phase 0…, test_aura_speaks_each_kind_of_line_in_the_configured_format()

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.13
Nodes (13): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, Affected Files & Patterns, Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied (+5 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "test_job_description_summary.py"
Cohesion: 0.33
Nodes (6): parametrize, stored_session(), test_a_long_job_description_is_summarised_once_and_used_in_every_call(), test_a_short_or_missing_job_description_makes_no_extra_call(), test_an_unusable_summary_keeps_the_original_and_the_interview_starts(), test_summary_usage_is_logged_with_its_own_prompt_version()

### Community 315 - "attempt"
Cohesion: 0.50
Nodes (3): attempt(), Path, _read()

### Community 316 - "Tracer"
Cohesion: 0.03
Nodes (79): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, Send what is still buffered, then stop the background exporter. Called once at…, Tracer, ChatModel, The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage() (+71 more)

### Community 317 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.20
Nodes (9): Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 318 - "interviews_rag_evals.py"
Cohesion: 0.04
Nodes (84): build_tracer(), ExperimentRun, NamedTuple, What a recorded experiment run left behind: its name and link, and the trace of…, On only when both keys are set. `environment` overrides APP_ENV (the eval…, _evaluation(), final_line(), git_commit() (+76 more)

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
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal, Non-Functional (+6 more)

### Community 324 - "_LostClaim"
Cohesion: 0.67
Nodes (3): _LostClaim, Exception, Another request took the row over while this one ran: this one's writes are…

### Community 325 - "started"
Cohesion: 0.67
Nodes (3): fixture, An owner with a started 3-question behavioral interview: (owner, session_id,…, started()

### Community 327 - "RecordingClient"
Cohesion: 0.12
Nodes (10): stream(), submit_the_same_answer_elsewhere(), fresh_limiter(), owner(), fixture, Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, Fake wall clock for the claim token and the stale takeover., recording() (+2 more)

### Community 328 - "complete_chat"
Cohesion: 0.04
Nodes (71): log_switch(), Logger, One event per hand-over: provider names and the error class only, never text., complete_chat(), complete_structured(), Any, ChatModel, Runnable (+63 more)

### Community 330 - "Step 2: Event contract"
Cohesion: 0.22
Nodes (6): Affected Files & Patterns, Step 2: Event contract, NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, StreamedTurn

### Community 331 - "test_keyterms.py"
Cohesion: 0.47
Nodes (5): parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text()

### Community 334 - "U0 baselines"
Cohesion: 0.22
Nodes (8): Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines, U3b1 baselines (old call layer, before the interview calls move to LangChain)

### Community 337 - "5. What can go wrong"
Cohesion: 0.18
Nodes (11): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 8. Check your understanding, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback), stored_scores_json() (+3 more)

### Community 338 - "ProviderChatModel"
Cohesion: 0.29
Nodes (8): _message(), ProviderChatModel, AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult, `route` is one provider, or a function from the call's system prompt to the…

### Community 339 - "Slices in detail"
Cohesion: 0.17
Nodes (12): Slice 10: Provider fallback chain, Slice 1: Answer → reply (no streaming), Slice 2: Prompts as data + injection safety, Slice 3: Structured follow-up decisions, Slice 4: SSE streaming, Slice 5: Evals (the habit, made repeatable), Slice 6: Feedback and scoring, Slice 7: Eval maturity (trust the judge, catch regressions) (+4 more)

### Community 341 - "GoogleEmbedder"
Cohesion: 0.04
Nodes (59): Embedder, EmbeddingResult, BaseModel, Protocol, GoogleEmbedder, The k eligible chunks embedded with `model` that are most similar to the query,…, The top-k eligible notes for one query vector that clear the threshold, most…, 8a: Knowledge-base RAG for the question writer (+51 more)

### Community 344 - "SafeFetcher"
Cohesion: 0.05
Nodes (31): _decode(), FetchError, is_public_address(), BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach…, Scheme, credentials, port and every resolved address. Returns the address to… (+23 more)

### Community 345 - "chat.py"
Cohesion: 0.07
Nodes (36): anyio, as_chain(), BaseChatModel, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, A bare chat model (tests, a single provider) is a chain of one., A LangChain chat model for tests (spec FR6): scripted replies or errors, every…, _finish_reason(), AIMessage (+28 more)

### Community 347 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 348 - "profile_service.py"
Cohesion: 0.08
Nodes (31): ProfileExtractionFailedError, ProfileNotFoundError, Over the byte, page or unzipped-size limit of a résumé upload., Not a PDF or a Word document by its content (the file name is never trusted)., Encrypted, corrupt, scanned, too little text, or no usable profile in it., The model gave no valid profile after the retry, timed out, or the provider…, ResumeTooLargeError, ResumeUnreadableError (+23 more)

### Community 354 - "fixture"
Cohesion: 0.25
Nodes (8): no_embedding_env(), no_langfuse_env(), no_llm_env(), no_prompt_env(), no_stt_env(), fixture, Settings built from a clean environment, so a developer's real key never leaks…, Settings without a developer's real Deepgram key or transcription limits.

### Community 359 - "experiments"
Cohesion: 0.50
Nodes (4): case(), experiments(), fixture, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…

## Knowledge Gaps
- **1235 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1230 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2936 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **49 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `Settings`, `interviews_schema.py`, `test_summary_evals.py`, `Implementation: Eval runs in Langfuse (scores + datasets)`, `Feature: Langfuse experiments for the interviews evals`, `test_feedback_evals.py`, `test_profile_evals.py`, `test_feedback_endpoint.py`, `LLMResult`, `Generation`, `run_generation`, `FakeChatModel`, `typing`, `ChatMessage`, `test_chat_stream.py`, `test_prompt_sync.py`, `test_rag_evals.py`, `test_tracing_routes.py`, `interviews_feedback_service.py`, `interviews_rag_evals.py`, `prompt_sync.py`, `PromptStore`, `RetryPolicy`, `RecordingClient`, `complete_chat`, `test_evals.py`, `interviews_evals.py`, `test_retrieval_eval.py`, `interviews/conftest.py`, `GoogleEmbedder`, `test_generation_eval.py`, `chat.py`, `test_prompt_store.py`, `FeedbackCaseResult`, `LLMError`, `Implementation: U4 Prompt Registry`, `experiments`, `interviews_constants.py`, `interviews_retrieval_service.py`, `collections_abc`, `test_feedback_turn.py`, `summarize_job_description`, `test_write.py`, `test_tracing_lifespan.py`, `test_profile_redaction.py`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Why does `LLMError` connect `LLMError` to `Settings`, `interviews_schema.py`, `errors.py`, `Completed Steps`, `LLMResult`, `test_retrieval_profile_cases.py`, `Generation`, `FakeChatModel`, `interviews_knowledge_utils.py`, `ChatMessage`, `Implementation Plan: Langfuse Tracing`, `test_chat_stream.py`, `llm`, `Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)`, `interviews_rag_evals.py`, `interviews_feedback_service.py`, `FakeEmbedder`, `RetryPolicy`, `complete_chat`, `test_evals.py`, `test_gateway.py`, `Implementation Steps`, `interviews_evals.py`, `interviews/conftest.py`, `Implementation: U3b1 Interview calls on LangChain`, `GoogleEmbedder`, `LLMBadResponseError`, `chat.py`, `Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `Implementation Plan: Interview Room (backend)`, `interviews_constants.py`, `test_stream_turn.py`, `interviews_retrieval_service.py`, `Feature: Langfuse Tracing`, `test_feedback_turn.py`, `collections_abc`, `Cuewise BE — Project Instructions`, `summarize_job_description`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Why does `LLMServerError` connect `LLMError` to `test_retry.py`, `test_deepgram.py`, `test_feedback_evals.py`, `Completed Steps`, `test_start_reference_notes.py`, `test_feedback_endpoint.py`, `LLMResult`, `FakeChatModel`, `test_interview_report_formats.py`, `interviews_knowledge_utils.py`, `test_chat_contract.py`, `test_chat_stream.py`, `test_transcribe.py`, `test_start_llm.py`, `Tracer`, `FakeEmbedder`, `test_profile_routes.py`, `test_evals.py`, `test_gateway.py`, `test_retrieval_eval.py`, `interviews/conftest.py`, `GoogleEmbedder`, `LLMBadResponseError`, `chat.py`, `test_turn_unavailable.py`, `Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `interviews_constants.py`, `test_stream_turn.py`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Are the 55 inferred relationships involving `Tracer` (e.g. with `ChatTrace` and `TracerHandle`) actually correct?**
  _`Tracer` has 55 INFERRED edges - model-reasoned connections that need verification._
- **Are the 27 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `2. What it is`) actually correct?**
  _`FakeChatModel` has 27 INFERRED edges - model-reasoned connections that need verification._
- **Are the 98 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_from_status()`) actually correct?**
  _`LLMError` has 98 INFERRED edges - model-reasoned connections that need verification._
- **Are the 54 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 54 INFERRED edges - model-reasoned connections that need verification._
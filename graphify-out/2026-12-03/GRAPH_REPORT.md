# Graph Report - cuewise-be  (2026-12-03)

## Corpus Check
- 608 files · ~592,257 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 4, .example 1, .ini 1)

## Summary
- 8417 nodes · 23867 edges · 394 communities (327 shown, 67 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 4758 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `959b1e48`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- FakeEmbedder
- test_interview_report.py
- profile_dependencies.py
- interviews_route.py
- interviews_schema.py
- test_job_url_utils.py
- ai_config.py
- test_summary_evals.py
- test_settings_base.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- test_answer_llm.py
- test_deepgram.py
- PageParams
- bind_log_context
- test_safe_fetch.py
- test_guards.py
- Implementation: Prompt Registry
- cuewise-be
- User
- test_profile_read_resume.py
- test_feedback_endpoint.py
- .acall
- LLMResult
- fake_reply
- test_ranking_verdict.py
- Feature: Context Management for the Interview LLM Calls
- test_chat.py
- EmbeddingKind
- Tracer
- CandidateProfile
- test_reply_contract.py
- interviews_knowledge_utils.py
- FakeChatModel
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_chat_contract.py
- test_list_users.py
- llm
- test_transcribe.py
- test_config.py
- read_resume
- RetrievalCase
- test_speech_contracts.py
- test_context_strategies.py
- interviews_job_url_service.py
- test_create_interview.py
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- interviews_rag_evals.py
- Permission
- test_tracing_routes.py
- test_feedback_contract.py
- Rules
- prompts_sync.py
- Learn: A prompt registry with Langfuse Prompt Management (U4)
- test_retrieval_service.py
- interviews_feedback.py
- test_profile_routes.py
- test_retrieval_case_set.py
- typing
- ErrorResponse
- lf
- test_tracing.py
- exception_handlers.py
- FeedbackService
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- summary
- scrub_contacts
- Langfuse
- load_registry
- test_knowledge_ingest.py
- FakeLangfuse
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- test_job_description_summary.py
- How to evaluate an AI feature: from the command to the fix
- load_cases
- test_answer_stream.py
- FakeProvider
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- EvalCase
- test_turn_unavailable.py
- Langfuse Observability
- ChatChain
- 5. What can go wrong
- test_follow_ups.py
- test_request_context.py
- parse_profile_reply
- interviews_report_render.py
- Implementation: U4 Prompt Registry
- Implementation: Context Management for the Interview LLM Calls
- test_posting_summaries.py
- test_feedback_turn.py
- QuestionTurn
- test_feedback_evals.py
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- interviews_retrieve.py
- InterviewerInputs
- Feature: Langfuse Tracing
- Langfuse
- Implementation Plan: Résumé-aware interview (Slice 8d)
- merge_note_rankings
- FeedbackCaseResult
- The fundamentals
- Langfuse Implementation Notes
- test_start_with_profile.py
- stream_chat
- get_logger
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- KnowledgeRepository
- interviews_job_url_utils.py
- auth_header
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- .load
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Implementation: U5n — Make the notes help
- ChatTrace
- Judge Calibration
- profile_resume_utils.py
- build_usage_report
- Blind ranking
- Langfuse CI/CD
- Prompt Engineering
- test_profile_redaction.py
- Langfuse Implementation Notes
- InterviewQuestion
- setup_logging
- test_prompt_check.py
- Feature: Langfuse experiments for the interviews evals
- Langfuse v4 project migration
- Judge Calibration
- Slices in detail
- Langfuse CI/CD
- Prompt Engineering
- Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: Agentic Workflow v2
- Implementation: Job URL (Slice 8b)
- test_start_reference_notes.py
- Role
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- decision
- ._generate
- prompt_template
- Slices in detail
- hint_for
- Completed Steps
- test_prompt_sync.py
- Implementation: LLM as the Interviewer (it asks the questions)
- interviews_model.py
- EmptyProfileError
- check_feedback
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- Settings
- 4. How it works
- test_feedback_context.py
- test_decide.py
- Implementation: Three New Interview Roles (designer, qa, devops)
- summarize_job_description
- Implementation: Follow-up Questions (decide / write split)
- Implementation: Langfuse experiments for the interviews evals
- test_retrieval_profile.py
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- interviews_context.py
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- 2. What it is
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Cuewise BE — Project Instructions
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- Platform and DevOps practice
- Implementation: Split interviews_dependencies.py by responsibility
- audio_container
- Implementation Plan: Start an Interview (backend)
- users_utils.py
- follow_up
- test_reference_note_context.py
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
- Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Communication and priorities
- Engineering habits
- Senior judgement
- Implementation: U3a LangChain foundation + first chains
- Design fundamentals
- DevOps fundamentals
- Test strategy and quality leadership
- Quality assurance basics
- Writing a knowledge-base note (guide)
- main.py
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- SettingsGroup
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Feature: U1 structlog (structured JSON logs)
- Implementation: U3b1 Interview calls on LangChain
- Feature: U5n — Make the notes help
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- Implementation Plan: U3a LangChain foundation + first chains
- Feature: Interview History List (backend)
- test_layers.py
- Feature: Job URL (Slice 8b)
- Reply
- InterviewMessage
- JobRole
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- InterviewFeedback
- feedback_score_v1.md
- Learn: Adding interview roles (designer, qa, devops)
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- errors.py
- Learn: Splitting the interviews dependency wiring
- Implementation: U3b2 — Retrieval on LangChain
- Implementation: Start an Interview (backend)
- test_ai_config.py
- Learn: Agentic workflow patterns (reflection, tool use, bounded autonomy)
- Implementation Plan: Agentic Workflow v2
- interviewer_v2.md
- interviewer_v3.md
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- Langfuse Observability
- interviewer_v4.md
- LLMError
- interviewer_v5.md
- Learn: Résumé-aware interview (Slice 8d)
- _RoutedChatModel
- Implementation Plan: U4 Prompt Registry
- main
- Feature: AI module restructure (`app/ai/` by capability)
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- test_get_interview.py
- test_transcript.py
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- Implementation: Settings refactor (grouped, owned by their users)
- interviewer_v7_json.md
- decode_token
- interviewer_v8.md
- interviewer_v8_json.md
- app_logs
- Feature: U3b2 — Retrieval on LangChain
- LLMBadResponseError
- interviews_feedback_controller.py
- run_generation
- job_description_summary_v1.md
- job_description_summary_v2.md
- RateLimiter
- LLMRequestError
- Feature: LLM as the Interviewer (it asks the questions)
- Implementation Plan: Interview Room (backend)
- test_retry_budget.py
- profile_resume_files.py
- RecordingClient
- Implementation: Eval runs in Langfuse (scores + datasets)
- Implementation Plan: Three New Interview Roles (designer, qa, devops)
- StreamedTurn
- U0 baselines
- Implementation: Langfuse Tracing
- Implementation: AI module restructure
- Feature: Interview Feedback and Scoring (Slice 6)
- test_context_controller.py
- Implementation Plan: Job URL (Slice 8b)
- Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)
- Learn: Résumé upload and the candidate profile (Slice 8c)
- pytest
- Implementation: Layered Modules (route -> controller -> service -> repository)
- GoogleEmbedder
- SafeFetcher
- test_log_context.py
- interviews_feedback_dependencies.py
- test_me.py
- types.py
- ._provider_call
- Implementation Plan: Langfuse Tracing
- Learn: Langfuse experiments for the interviews evals
- build_embedder
- Learnings: U5n — Make the notes help
- .record_turn
- Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)
- test_knowledge_ingest_cli.py
- Feature: U3b1 Interview calls on LangChain
- done
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- Implementation Plan: U3b2 — Retrieval on LangChain
- test_a_case_with_no_notes_skips_before_the_database_and_the_embedder
- Learn: Layered architecture (route -> controller -> service -> repository)
- CandidateProfileRow
- interviewer_v10.md
- interviewer_v9.md
- RetryPolicy
- test_fakes.py
- U3a (LangChain foundation) vs. the baselines
- U3c (provider chain, question bank removed, old layer deleted) vs. the baseline
- U3b2 (retrieval on LangChain) vs. the baseline
- experiments
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- LoggedLine
- _parse
- Clock
- ._covers_every_criterion
- ResumeRefusal
- 7. What surprised me
- .__init__

## God Nodes (most connected - your core abstractions)
1. `Tracer` - 186 edges
2. `FakeChatModel` - 183 edges
3. `FakeProvider` - 147 edges
4. `LLMError` - 142 edges
5. `JobRole` - 138 edges
6. `User` - 131 edges
7. `LLMResult` - 125 edges
8. `Level` - 117 edges
9. `LLMServerError` - 105 edges
10. `InterviewQuestion` - 98 edges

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

## Communities (394 total, 67 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.08
Nodes (44): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, Any, chunks(), chunks(), _Flaky (+36 more)

### Community 1 - "LLMServerError"
Cohesion: 0.09
Nodes (60): anyio_lowlevel, LLMRateLimitError, LLMServerError, 5xx or a dropped connection: the provider's side failed., parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is… (+52 more)

### Community 2 - "FakeEmbedder"
Cohesion: 0.06
Nodes (75): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, FakeEmbedder, Deterministic vectors (seeded by each text), or scripted ones per text so a…, ProviderChatModel, `route` is one provider, or a function from the call's system prompt to the…, AlignedEmbedder, backend_notes() (+67 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.10
Nodes (65): analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http(), emit_start(), html_for() (+57 more)

### Community 4 - "profile_dependencies.py"
Cohesion: 0.09
Nodes (30): get_db(), Session, _out(), ProfileController, The signed-in user's résumé profile: request -> ProfileService, stored row ->…, get_profile_clock(), get_profile_controller(), get_profile_now() (+22 more)

### Community 5 - "interviews_route.py"
Cohesion: 0.08
Nodes (53): alias, AnswerControllerDep, ForbiddenError, get_current_user(), Route guard: the caller's DB role must be one of `roles`. Use for coarse gates…, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), check() (+45 more)

### Community 6 - "interviews_schema.py"
Cohesion: 0.04
Nodes (102): QuestionNotCurrentError, current_request_id(), log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, interviewer_inputs(), How an answer turn's inputs are built from the session, and how a question the…, The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent (+94 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (41): extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, How many different job-ad terms the text contains; repeats count once., At most `limit` characters, cut at the last whitespace so no word is split;… (+33 more)

### Community 8 - "ai_config.py"
Cohesion: 0.08
Nodes (36): GoogleSettings, LlmSettings, ProviderConfig, BaseModel, One listed provider, resolved from its vendor settings., Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones…, build_chat_model() (+28 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.11
Nodes (33): Check, check_summary(), _has_fact(), load_summary_cases(), BaseModel, ChatModel, model_validator, Path (+25 more)

### Community 10 - "test_settings_base.py"
Cohesion: 0.11
Nodes (37): check_env_file(), env_names(), The environment variable names a settings group reads: the field's alias, or…, Fail naming every key of the `.env` file that no settings group reads (a…, Review, test_embeddings_have_no_secret_of_their_own(), test_env_names_cover_every_group_including_the_unprefixed_ones(), _Aggregate (+29 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (36): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+28 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "test_answer_llm.py"
Cohesion: 0.05
Nodes (40): 2. What it is, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Learning Log (`learnings.md`), Overview, Project Rules Applied (+32 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.09
Nodes (41): anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+33 more)

### Community 16 - "PageParams"
Cohesion: 0.07
Nodes (37): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, UsersController (+29 more)

### Community 17 - "bind_log_context"
Cohesion: 0.12
Nodes (29): bind_log_context(), Any, Makes `fields` (at least `request_id`) part of every log line inside the block., Adds fields to every later log line of the current request (or, outside a…, _redacted(), request_log_context(), log_retrieval(), log_turn_summary() (+21 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (42): FetchedPage, Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request (+34 more)

### Community 19 - "test_guards.py"
Cohesion: 0.10
Nodes (27): health_check(), CurrentUserDep, raise_conflict(), raise_crash(), raise_db_down(), raise_expired(), raise_integrity(), admin_role() (+19 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 26 - "User"
Cohesion: 0.07
Nodes (47): get_synthesizer(), get_transcriber(), Request, Request dependencies for the AI services every feature shares, built once at…, Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when no Deepgram key is configured…, Protocol, The speech-to-text contract features code against, separate from the text-only… (+39 more)

### Community 27 - "test_profile_read_resume.py"
Cohesion: 0.17
Nodes (28): _content(), Image, make_pdf(), A PDF with one page per list. `encrypt` adds a standard security handler whose…, Rect, Text, ResumeUnreadableRefusal, test_a_long_resume_is_cut_at_the_cap_and_the_log_says_so() (+20 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.18
Nodes (37): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, 5. What can go wrong, happy(), interview(), post(), parametrize, POST and GET /api/v1/interviews/{id}/feedback: the end-to-end seam for the… (+29 more)

### Community 29 - ".acall"
Cohesion: 0.11
Nodes (17): T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync…, The same rules for an async attempt; waits are awaited, so the event loop stays…, Log why a stamped error ends the call. Public for the stream, whose failure…, once(), Review, Test Cases, Affected Files & Patterns (+9 more)

### Community 30 - "LLMResult"
Cohesion: 0.04
Nodes (93): LLMResult, BaseModel, BuiltContext, ContextManager, ContextReport, ContextTooLargeError, _log(), Exception (+85 more)

### Community 31 - "fake_reply"
Cohesion: 0.10
Nodes (30): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, ExtractionFailedError, Exception, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the…, fake_reply(), An AIMessage shaped like Gemini's: usage in `usage_metadata` (None = the vendor…, extract() (+22 more)

### Community 32 - "test_ranking_verdict.py"
Cohesion: 0.15
Nodes (32): group_verdicts(), GroupVariety, A group's topic variety: per arm, the mean over its setups of the distinct…, `groups`: setup -> input case; `competencies`: arm -> setup -> each repeat's…, One verdict per input case for a sheet of A against one notes arm; `firsts`…, variety_summary(), 5. What can go wrong, comps() (+24 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "test_chat.py"
Cohesion: 0.10
Nodes (37): NamedTuple, A structured call's outcome: the parsed object, or None with `error` saying why…, Structured, 5. What can go wrong, call(), Any, BaseModel, RetryInfo (+29 more)

### Community 35 - "EmbeddingKind"
Cohesion: 0.19
Nodes (25): EmbeddingKind, StrEnum, make_embedder(), _make(), handler(), ok(), parametrize, Response (+17 more)

### Community 36 - "Tracer"
Cohesion: 0.03
Nodes (136): AbstractContextManager, anyio_from_thread, build_tracer(), Generation, Any, TraceLabels, The stream was closed before it finished (client left, or the turn's deadline…, One trace for one request: everything started inside it (the generations) nests… (+128 more)

### Community 37 - "CandidateProfile"
Cohesion: 0.06
Nodes (76): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, injection_ignored(), _injection_share(), _mention_share() (+68 more)

### Community 38 - "test_reply_contract.py"
Cohesion: 0.31
Nodes (17): parse(), parametrize, reply(), test_a_bad_note_is_dropped_but_the_question_is_kept(), test_a_field_other_than_question_category_and_note_is_still_rejected(), test_a_question_already_asked_is_rejected_ignoring_case_and_spacing(), test_a_single_code_fence_is_accepted(), test_a_valid_note_is_kept_trimmed() (+9 more)

### Community 39 - "interviews_knowledge_utils.py"
Cohesion: 0.07
Nodes (55): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, cosine_similarity(), _hash(), _listed() (+47 more)

### Community 40 - "FakeChatModel"
Cohesion: 0.08
Nodes (61): 1. Why it exists, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Still open, Learn: the interview calls on LangChain (U3b1), Tests Pending, 5. What can go wrong (+53 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_chat_contract.py"
Cohesion: 0.12
Nodes (28): Build, langchain_core_prompts, StreamOutcome, _collect(), _fake(), _gemini_stream(), Profile, AIMessageChunk (+20 more)

### Community 44 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

### Community 45 - "llm"
Cohesion: 0.09
Nodes (38): as_chain(), BaseChatModel, A bare chat model (tests, a single provider) is a chain of one., complete_chat(), complete_structured(), Any, ChatModel, Runnable (+30 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.19
Nodes (16): Tests removed or moved in Step 10 (AC10), _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development(), test_core_holds_only_app_database_and_auth_settings(), test_core_imports_without_any_llm_variable_set(), test_env_example_lists_every_embedding_setting() (+8 more)

### Community 48 - "read_resume"
Cohesion: 0.12
Nodes (31): build_file(), ChatModel, The case as the file a candidate would upload. Hidden lines are white (PDF) or…, run_case(), make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), read_resume() (+23 more)

### Community 49 - "RetrievalCase"
Cohesion: 0.07
Nodes (55): Each active note's roles and levels, by note key: who can be given it (the eval…, ExtraSetup, Gap, _label_problems(), load_gaps(), load_postings(), Posting, _posting_case() (+47 more)

### Community 50 - "test_speech_contracts.py"
Cohesion: 0.06
Nodes (48): _google_chat_model(), BaseChatModel, Attempted, What one call returned, plus how many attempts and how long it took (for the…, _DeepgramAdapter, T, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer() (+40 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.17
Nodes (36): decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap(), test_a_maximum_interview_stays_under_the_limit_and_beats_full_history_once_it_outgrows_the_window() (+28 more)

### Community 52 - "interviews_job_url_service.py"
Cohesion: 0.11
Nodes (34): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError (+26 more)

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
Cohesion: 0.07
Nodes (66): Call, group_requests(), _int(), NamedTuple, The events of each request, oldest request first (the id is on every line of…, The requests that logged this session, oldest first: the start, then one…, One `llm_call` line, with the size the context builder estimated for its input…, One HTTP request that touched an interview: the start, or one answer. (+58 more)

### Community 58 - "interviews_rag_evals.py"
Cohesion: 0.03
Nodes (113): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, ArmInterview, ArmSummary, build_sheet(), _check_verdict(), competencies_of(), distractor_outranks() (+105 more)

### Community 59 - "Permission"
Cohesion: 0.06
Nodes (54): hash_password(), verify_password(), Permission, permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role, AuthController (+46 more)

### Community 60 - "test_tracing_routes.py"
Cohesion: 0.13
Nodes (5): Tips, fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, traces()

### Community 61 - "test_feedback_contract.py"
Cohesion: 0.18
Nodes (32): assess_evidence(), parse_score_reply(), The pre-check, before any LLM call: enough main questions have a real answer to…, The score call's closed JSON, checked against the interview it scored. Raises…, Failures, Langfuse nesting (spec assumption to verify), Scores, U3b1 stage 4 (feedback on LangChain, structured score) vs. the baseline (+24 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.09
Nodes (31): PromptEntry, PromptRegistry, StrEnum, Status, PromptSource, check(), main(), promote() (+23 more)

### Community 64 - "Learn: A prompt registry with Langfuse Prompt Management (U4)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (+1 more)

### Community 65 - "test_retrieval_service.py"
Cohesion: 0.22
Nodes (26): competencies(), counts(), note_text(), parametrize, RetrievalService.retrieve: the vector / filter / skip ladder (knowledge-base-…, retrieve(), service(), test_a_database_error_skips_and_the_interview_goes_on() (+18 more)

### Community 66 - "interviews_feedback.py"
Cohesion: 0.10
Nodes (32): build_threads(), _check_lengths(), FeedbackThread, _has_markup(), _normalized(), parse_write_reply(), BaseModel, NamedTuple (+24 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.16
Nodes (40): case_set_problems(), _is_short_items(), What is wrong with the labelled set, one message each (empty = fine). With…, NotePools, case(), cells(), full_set(), hard_negatives() (+32 more)

### Community 69 - "typing"
Cohesion: 0.04
Nodes (99): anyio, The embedding contract features code against, separate from the chat model. An…, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, _finish_reason(), AIMessage, BaseChatModel, The LangChain call layer's public face (U3a): the `ChatModel` type services are…, _result() (+91 more)

### Community 70 - "ErrorResponse"
Cohesion: 0.04
Nodes (59): ErrorBody, ErrorResponse, BaseModel, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview (+51 more)

### Community 71 - "lf"
Cohesion: 0.67
Nodes (3): lf(), fixture, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse…

### Community 72 - "test_tracing.py"
Cohesion: 0.04
Nodes (42): get_context_manager(), Request, Decides what each LLM call sends: the one the app's lifespan built on its…, The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_with_a_prompt_link_links_its_generation_to_the_prompt(), test_a_call_without_a_link_has_no_prompt_field() (+34 more)

### Community 73 - "exception_handlers.py"
Cohesion: 0.19
Nodes (22): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+14 more)

### Community 74 - "FeedbackService"
Cohesion: 0.17
Nodes (15): FeedbackInProgressError, FeedbackNotFoundError, Who wrote the feedback text: the write call, or the code's template when that…, TextSource, _Claim, FeedbackService, _Outcome, Any (+7 more)

### Community 75 - "test_speech.py"
Cohesion: 0.10
Nodes (21): answered(), assert_hidden(), code(), fixture, GET /interviews/{id}/questions/{qid}/speech and /messages/{mid}/speech: the…, An owner with a started backend interview: (owner, session_id, first question)., The first question answered: (owner, session_id, q1, the reaction, q2)., row() (+13 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "summary"
Cohesion: 0.22
Nodes (7): summary(), Constraints, Input, Output, Role, Task, Functional

### Community 78 - "scrub_contacts"
Cohesion: 0.24
Nodes (13): _phone_or_keep(), The text with email addresses and phone numbers replaced by placeholders;…, scrub_contacts(), Match, parametrize, scrub_contacts: email addresses and phone numbers removed before the résumé…, test_a_plain_email_is_removed(), test_an_email_with_plus_dots_and_subdomains_is_removed() (+5 more)

### Community 79 - "Langfuse"
Cohesion: 0.10
Nodes (18): Credentials, Discovery, Install, Langfuse CLI Reference, Skill Feedback, Submission options, 1. Langfuse API via CLI, 2. Langfuse Documentation (+10 more)

### Community 80 - "load_registry"
Cohesion: 0.13
Nodes (29): load_registry(), Path, _read(), _entry(), ok(), fixture, The JSON prompt registry: typed lookup and the guards that keep files, hashes,…, Write `<name>.md` files and a registry describing them; `overrides` patches… (+21 more)

### Community 81 - "test_knowledge_ingest.py"
Cohesion: 0.24
Nodes (20): active(), chunks(), corpus(), FailingOn, interview(), ingest_corpus: idempotent ingestion of the reference notes (knowledge-base-rag…, Fails on the n-th embed call (1-based), then works again., rows() (+12 more)

### Community 82 - "FakeLangfuse"
Cohesion: 0.07
Nodes (22): 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Eval log (AI features only), Learn: Prompt registry (one place for prompt versions and routing), experiment() (+14 more)

### Community 83 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+6 more)

### Community 84 - "Implementation Steps"
Cohesion: 0.12
Nodes (24): compute_overall(), QuestionScore, The mean of every criterion score of every main question, rounded half up to…, Plain, stiff, always valid: built from the stored scores and the score call's…, _template_note(), template_text(), Criterion, What the score call rates, 1 to 5. Which ones apply depends on the question's… (+16 more)

### Community 85 - "test_job_description_summary.py"
Cohesion: 0.33
Nodes (6): parametrize, stored_session(), test_a_long_job_description_is_summarised_once_and_used_in_every_call(), test_a_short_or_missing_job_description_makes_no_extra_call(), test_an_unusable_summary_keeps_the_original_and_the_interview_starts(), test_summary_usage_is_logged_with_its_own_prompt_version()

### Community 86 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.13
Nodes (14): 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse, 7. Fix: the smallest change in the right place (+6 more)

### Community 87 - "load_cases"
Cohesion: 0.33
Nodes (6): load_cases(), Path, test_at_least_ten_shipped_cases_are_labelled_with_both_injections(), test_shipped_cases_include_long_histories_and_a_long_job_description(), test_shipped_cases_load_and_cover_every_kind(), test_the_at_cap_case_carries_a_thread_with_two_follow_ups()

### Community 88 - "test_answer_stream.py"
Cohesion: 0.06
Nodes (34): 5. What can go wrong, 6. Try it yourself, AnswerController.stream_answer driven directly, for what a test client can't…, saved_answers(), summaries(), test_closing_the_stream_mid_turn_saves_nothing(), test_leaving_while_the_decide_call_runs_saves_nothing(), test_leaving_while_the_question_streams_cancels_the_call_and_saves_nothing() (+26 more)

### Community 89 - "FakeProvider"
Cohesion: 0.13
Nodes (48): FakeProvider, as_chat(), console_number(), long_case(), main(), noted(), reply(), run_case() (+40 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.14
Nodes (31): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+23 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "EvalCase"
Cohesion: 0.09
Nodes (39): _add_usage(), _case_inputs(), Check, check_decision(), check_reply(), check_streamed_reply(), EvalCase, pause_for() (+31 more)

### Community 93 - "test_turn_unavailable.py"
Cohesion: 0.23
Nodes (12): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+4 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "ChatChain"
Cohesion: 0.08
Nodes (21): ChatChain, Ordered `(provider name, chat model)` pairs; the first is the primary., Approaches Considered, Blockers & Resolutions, Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted, Overview, Project Rules Applied, Ready to Implement (+13 more)

### Community 96 - "5. What can go wrong"
Cohesion: 0.12
Nodes (20): 5. What can go wrong, fastapi_testclient, in_temp_dir(), fixture, MonkeyPatch, parametrize, Path, Server startup refuses an unknown or misspelled key in `.env`, naming it (spec… (+12 more)

### Community 97 - "test_follow_ups.py"
Cohesion: 0.25
Nodes (17): answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries(), test_a_failed_follow_up_write_ends_the_turn_and_saves_nothing() (+9 more)

### Community 98 - "test_request_context.py"
Cohesion: 0.05
Nodes (30): Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, asyncio, Architecture & Design, 1. Why it exists, 2. What it is, 3. When to use it (+22 more)

### Community 99 - "parse_profile_reply"
Cohesion: 0.29
Nodes (16): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, parametrize, parse_profile_reply: the model's JSON -> a capped, cleaned CandidateProfile, or…, reply(), test_a_fenced_reply_is_read(), test_a_reply_outside_the_schema_is_invalid(), test_a_reply_that_is_not_one_json_object_is_invalid() (+8 more)

### Community 100 - "interviews_report_render.py"
Cohesion: 0.15
Nodes (26): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+18 more)

### Community 101 - "Implementation: U4 Prompt Registry"
Cohesion: 0.08
Nodes (20): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step (+12 more)

### Community 102 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 103 - "test_posting_summaries.py"
Cohesion: 0.29
Nodes (13): fill_summaries(), main(), ChatModel, Path, The postings with a summary added where there was none, and one message per…, save_postings(), posting(), The posting-summaries command (U5a): the app's own summary call, once per… (+5 more)

### Community 104 - "test_feedback_turn.py"
Cohesion: 0.16
Nodes (22): Clock, generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, score(), score_inputs(), score_json(), SlowFirstCall (+14 more)

### Community 105 - "QuestionTurn"
Cohesion: 0.07
Nodes (47): MessageRole, One line of the chat as the user saw it. Usage metadata (model, tokens) is…, TranscriptItemOut, EvalTurn, build_transcript(), interviewer_history(), interviewer_input_messages(), job_description_block() (+39 more)

### Community 106 - "test_feedback_evals.py"
Cohesion: 0.09
Nodes (51): feedback_dataset_items(), feedback_scores_for(), feedback_trace_output(), load_feedback_cases(), Any, Path, The cases as dataset items: the interview as input, the bands as the expected…, What came out next to what was wanted: the verdict, the overall against its… (+43 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.10
Nodes (29): _json_event(), LogEvent, parse_log(), Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).…, Reads both log formats, so a log that rotated mid-change (`app.log.1` text,…, _split_fields(), _text() (+21 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (23): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+15 more)

### Community 111 - "InterviewerInputs"
Cohesion: 0.05
Nodes (112): ChatModel, One streamed attempt: the question's text chunks (never the CATEGORY line),…, `write` for interviewer_v5, streamed: question text as Deltas, then the Written…, stream_draft(), stream_write(), InterviewerInputs, Plain values for one interviewer or decide call., Decision (+104 more)

### Community 112 - "Feature: Langfuse Tracing"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Langfuse Tracing, Functional, Goal, Non-Functional (+6 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Ready to Implement, Skills Consulted (+2 more)

### Community 115 - "merge_note_rankings"
Cohesion: 0.30
Nodes (14): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores., test_a_job_description_fill_note_also_in_the_profile_side_is_kept_once(), test_a_profile_note_the_job_description_already_picked_is_not_repeated() (+6 more)

### Community 116 - "FeedbackCaseResult"
Cohesion: 0.11
Nodes (24): criterion_spread(), feedback_hints_for(), feedback_run_scores(), FeedbackCaseResult, FeedbackEvalQuestion, FeedbackEvalTurn, FeedbackSummary, level_gap_check() (+16 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_start_with_profile.py"
Cohesion: 0.13
Nodes (27): 5. What can go wrong, opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent() (+19 more)

### Community 120 - "stream_chat"
Cohesion: 0.10
Nodes (21): log_switch(), Logger, One event per hand-over: provider names and the error class only, never text., attempt(), invoke(), Any, ChatModel, Runnable (+13 more)

### Community 121 - "get_logger"
Cohesion: 0.13
Nodes (22): get_logger(), Logger, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, 5. What can go wrong, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on…, test_a_key_that_only_contains_a_sensitive_word_is_kept() (+14 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "KnowledgeRepository"
Cohesion: 0.05
Nodes (65): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), KnowledgeRepository, Session, Database access for the reference-note corpus. No business rules: which rows to…, Store one chunk with its scopes, retiring the row it replaces, in one commit (a…, Remove retired rows no interview points at (with their scopes); returns how… (+57 more)

### Community 124 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 125 - "auth_header"
Cohesion: 0.10
Nodes (22): auth_header(), _header(), Bearer header for a user; pass role to mint a token whose role claim differs…, answer(), _answer(), anyio_backend(), _next(), fixture (+14 more)

### Community 126 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (16): Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links (+8 more)

### Community 127 - ".load"
Cohesion: 0.25
Nodes (6): model_validator, Path, Self, Build every group from the environment and `env_file` (`None`: the environment…, _settings(), _settings()

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "Implementation: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): 7. Maintainer review of the new setups (handoff), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U5n — Make the notes help, Links (+6 more)

### Community 131 - "ChatTrace"
Cohesion: 0.17
Nodes (10): chat_messages(), ChatTrace, Any, BaseMessage, TraceLabels, One traced call: started by the first model run it sees, finished by the call…, A stream closed before it finished (client left, or the turn's deadline ran…, LangChain messages in our own shape, so the trace reads as role + text. (+2 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.11
Nodes (34): _clean(), _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship() (+26 more)

### Community 134 - "build_usage_report"
Cohesion: 0.22
Nodes (15): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, main(), Session, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately() (+7 more)

### Community 135 - "Blind ranking"
Cohesion: 0.06
Nodes (33): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid, Setup notes-qa-junior (+25 more)

### Community 136 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "test_profile_redaction.py"
Cohesion: 0.29
Nodes (15): assert_redacted(), assert_traced_in_full(), generations(), inputs(), anyio, resume-aware-interview Step 5: a write whose prompt carries the profile is…, A chat model replying `reply`, with the tracer riding on it as the factory…, run_stream_write() (+7 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "InterviewQuestion"
Cohesion: 0.05
Nodes (62): InterviewerUnavailableError, Every LLM provider failed (or the reply was unusable) before a question could…, llm_question(), A question the LLM wrote; `results` is every call of the turn, so the stored…, HistorySortColumn, QuestionSource, The history columns GET /interviews sorts by; the values are the response's…, Who wrote a stored question: the LLM, or (older sessions, whose questions were… (+54 more)

### Community 142 - "setup_logging"
Cohesion: 0.06
Nodes (26): _formatter(), _json(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler (+18 more)

### Community 143 - "test_prompt_check.py"
Cohesion: 0.14
Nodes (24): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., 5. What can go wrong, shutil, append_to() (+16 more)

### Community 144 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Goal, Non-Functional, Out of Scope (+5 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "Slices in detail"
Cohesion: 0.12
Nodes (17): 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding, Slice 10: Provider fallback chain, Slice 1: Answer → reply (no streaming), Slice 2: Prompts as data + injection safety (+9 more)

### Community 148 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)"
Cohesion: 0.15
Nodes (14): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+6 more)

### Community 151 - "Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?), Links, Open Questions (+6 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.11
Nodes (31): get_embedder(), Built once at startup (app lifespan); None without the Google key or when the…, Implementation Steps, embedder(), has_notes(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,… (+23 more)

### Community 156 - "Role"
Cohesion: 0.13
Nodes (36): candidate_profile_block(), The profile fenced as data, like the job description. Summaries and…, Project, BaseModel, The multipart upload: exactly one part, `file`. Extra form fields are refused., ResumeUploadIn, Role, _appears() (+28 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - "decision"
Cohesion: 0.18
Nodes (25): 5. What can go wrong, Deviations from Plan, decision(), labelled_cases(), last_line(), The trace id the fake gives a case in the given repeat's run (write and stream…, The console lines but the last, with the measured latencies blanked., run_decide() (+17 more)

### Community 161 - "prompt_template"
Cohesion: 0.25
Nodes (14): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, ChatPromptTemplate, parametrize, The shared prompt loader (prompt-registry AC9, EC13) and the text -> LangChain…, _system(), test_a_missing_variable_fails_before_any_model_call_naming_it(), test_an_empty_history_adds_no_messages() (+6 more)

### Community 162 - "Slices in detail"
Cohesion: 0.15
Nodes (12): AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, Progress, Slices in detail, U0: Baselines, U1: structlog, U4: Prompt templates + Langfuse Prompt Management (+4 more)

### Community 163 - "hint_for"
Cohesion: 0.20
Nodes (10): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the…, reason_codes(), test_a_rate_limit_hint_says_it_is_not_a_quality_problem(), test_every_other_failure_has_a_hint() (+2 more)

### Community 164 - "Completed Steps"
Cohesion: 0.05
Nodes (63): Embedder, EmbeddingResult, BaseModel, Protocol, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, Step, log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the… (+55 more)

### Community 165 - "test_prompt_sync.py"
Cohesion: 0.17
Nodes (18): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing() (+10 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "interviews_model.py"
Cohesion: 0.04
Nodes (49): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin, Base (+41 more)

### Community 169 - "EmptyProfileError"
Cohesion: 0.10
Nodes (19): Condense a long job description once, so later calls send less…, EmptyProfileError, Exception, No skills and no roles: not a résumé we can use (refused as unreadable, nothing…, Skills Consulted, Acceptance Criteria, Blockers, Constraints (+11 more)

### Community 170 - "check_feedback"
Cohesion: 0.22
Nodes (6): Band, _band_check(), check_feedback(), model_validator, Self, The case's labels against what came out. Check names stay stable: Langfuse…

### Community 171 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.08
Nodes (24): Testing Strategy, Baseline Failures, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module), Baseline Failures, 15. Evals, fault check and graph, Baseline Failures, Changes Made, Completed Steps (+16 more)

### Community 172 - "Settings"
Cohesion: 0.06
Nodes (35): App, database and auth settings. Every other group lives with its owner: the AI…, Settings, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Settings refactor (grouped, owned by their users), Overview (+27 more)

### Community 173 - "4. How it works"
Cohesion: 0.16
Nodes (15): _default_request_id(), _merge_request_fields(), Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, redact_sensitive(), 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works (+7 more)

### Community 174 - "test_feedback_context.py"
Cohesion: 0.33
Nodes (15): Evidence, Step 4 of the feedback plan: what the score and write calls send, through the…, score_inputs(), scored(), test_an_answer_over_the_cap_is_shortened_and_counted_but_quotes_still_verify(), test_an_interview_over_the_limit_raises_instead_of_dropping_an_answer(), test_closing_tags_inside_untrusted_text_are_neutralised(), test_tags_inside_quoted_text_are_neutralised_in_the_write_call() (+7 more)

### Community 175 - "test_decide.py"
Cohesion: 0.29
Nodes (17): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build() (+9 more)

### Community 176 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.17
Nodes (11): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 177 - "summarize_job_description"
Cohesion: 0.21
Nodes (16): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), llm_lines(), no_retry_waits(), fixture, parametrize, The job-description summary on the LangChain layer… (+8 more)

### Community 178 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.13
Nodes (14): 12. Measure, tune, document, Baseline Failures, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links (+6 more)

### Community 179 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): 13. Phase 2 real runs (yours), Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 180 - "test_retrieval_profile.py"
Cohesion: 0.33
Nodes (15): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, EmbedCall, NamedTuple, competencies(), embedder_for(), RetrievalService.retrieve with the candidate profile's query (resume-aware-…, retrieve() (+7 more)

### Community 181 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 182 - "interviews_context.py"
Cohesion: 0.03
Nodes (123): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, ChatMessage, One turn of the conversation sent to the model. The model keeps no memory:…, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, PromptStore, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in… (+115 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "2. What it is"
Cohesion: 0.14
Nodes (20): _RawScoreReply, ModelDecision, ModelEvidence, ModelQuestionScore, ModelScore, BaseModel, What the model is asked to fill on the LangChain layer's structured calls…, The decide call's reply (follow_up_decision_v1): `gap` is null for… (+12 more)

### Community 185 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.20
Nodes (9): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 186 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 187 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.18
Nodes (16): Baseline Failures, Test Results, Baseline Failures, Baseline Failures, budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,… (+8 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 190 - "audio_container"
Cohesion: 0.28
Nodes (13): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+5 more)

### Community 191 - "Implementation Plan: Start an Interview (backend)"
Cohesion: 0.12
Nodes (15): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Start an Interview (backend), Module Structure & Layer Rules, Overview, Project Rules Applied, Ready to Implement (+7 more)

### Community 193 - "follow_up"
Cohesion: 0.08
Nodes (27): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open (+19 more)

### Community 203 - "test_reference_note_context.py"
Cohesion: 0.08
Nodes (57): estimate_tokens(), parse_decision_reply(), The decide call suggests; the code still applies the follow-up cap and the time…, FollowUpAction, FollowUpGap, What the decide call may answer (a closed list: anything else is an invalid…, The one clear gap a follow-up targets. Closed, so the write call gets app data,…, Expect (+49 more)

### Community 207 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 212 - "test_write.py"
Cohesion: 0.31
Nodes (16): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried() (+8 more)

### Community 220 - "LLMTimeoutError"
Cohesion: 0.07
Nodes (44): LLMTimeoutError, _from_status(), _google_error(), _mapped(), BaseException, Map what the LangChain/Gemini call layer raises to our LLMError types (spec…, The LLMError for `exc`, with `exc` as its cause. Messages are fixed text: a…, Seconds from the error's `google.rpc.RetryInfo` detail (Google's Retry-After);… (+36 more)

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

### Community 234 - "Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.18
Nodes (10): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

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

### Community 244 - "main.py"
Cohesion: 0.08
Nodes (39): AiSettings, build_prompt_store(), known_env_names(), lifespan(), FastAPI, Every variable some settings group reads: core, AI and the interviews feedback…, FeedbackSettings, End-of-interview feedback: a score call, then a write call, under one budget… (+31 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "SettingsGroup"
Cohesion: 0.07
Nodes (31): EmbeddingsSettings, LangfuseSettings, PromptsSettings, Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off. (+23 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 249 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+5 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 252 - "Implementation Plan: U3a LangChain foundation + first chains"
Cohesion: 0.10
Nodes (17): _OutOfTime, BaseException, Stop when the coming wait would end at or past the call's budget. tenacity runs…, _transient(), _wait(), 4. How it works, Affected Files & Patterns, Approaches Considered (+9 more)

### Community 253 - "Feature: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal, Non-Functional (+5 more)

### Community 255 - "test_layers.py"
Cohesion: 0.07
Nodes (50): ast, 5. What can go wrong, Testing Strategy, Skills Consulted During Implementation, 5. What can go wrong, Known Issues, 5. What can go wrong, Layer test and the note parser (step 7) (+42 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional, Out of Scope (+6 more)

### Community 258 - "InterviewMessage"
Cohesion: 0.09
Nodes (23): InterviewMessage, A candidate answer or the interviewer's reaction to one question. The questions…, message_count(), fixture, parametrize, An owner with a started 3-question interview: (owner, session_id, first…, started(), test_any_question_but_the_current_one_is_the_same_409() (+15 more)

### Community 259 - "JobRole"
Cohesion: 0.03
Nodes (153): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, prompt_registry(), The app's registry, loaded once per process., _check_question() (+145 more)

### Community 260 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: a provider fallback chain (U3c, built; real-model runs pending)

### Community 261 - "InterviewFeedback"
Cohesion: 0.14
Nodes (17): InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, The first claim of an interview's feedback. False when another request inserted…, Edge Cases, rows(), rows_of(), test_a_fresh_generating_row_answers_409(), test_a_second_post_returns_the_stored_feedback_with_no_llm_call() (+9 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 264 - "feedback_score_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 265 - "Implementation: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Interview History List (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 266 - "Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open (+6 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "errors.py"
Cohesion: 0.08
Nodes (43): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+35 more)

### Community 270 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open, Learn: Splitting the interviews dependency wiring

### Community 271 - "Implementation: U3b2 — Retrieval on LangChain"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U3b2 — Retrieval on LangChain, Known Issues, Links (+5 more)

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 273 - "test_ai_config.py"
Cohesion: 0.15
Nodes (43): env(), _google(), _import_ai_config(), _load(), CompletedProcess, fixture, MonkeyPatch, parametrize (+35 more)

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
Cohesion: 0.08
Nodes (21): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+13 more)

### Community 291 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 292 - "interviewer_v4.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 293 - "LLMError"
Cohesion: 0.07
Nodes (30): LLMError, Exception, Base for every provider failure. `retryable` marks faults that may pass on…, _Call, The state of one call (its start, budget, attempt count and event label). Built…, Trade-offs & Rationale, Deviations from Plan, Blockers (+22 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.15
Nodes (12): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+4 more)

### Community 296 - "_RoutedChatModel"
Cohesion: 0.33
Nodes (5): Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.06
Nodes (25): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+17 more)

### Community 298 - "main"
Cohesion: 0.16
Nodes (18): html_target(), main(), Path, Session, UUID, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order., read_log_lines() (+10 more)

### Community 299 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem (+4 more)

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

### Community 304 - "test_transcript.py"
Cohesion: 0.27
Nodes (11): fixture, shape(), started(), test_a_legacy_answer_without_a_reaction_has_no_item(), test_abandoned_session_stops_where_it_was_left(), test_answered_turns_come_back_in_conversation_order(), test_completed_session_shows_every_question(), test_fresh_session_shows_only_the_first_question() (+3 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.12
Nodes (15): The notes stored for this interview at start, rank order; none for interviews…, 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links (+7 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.10
Nodes (37): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, 5. What can go wrong, Affected Files & Patterns, anyio_backend(), _Broken (+29 more)

### Community 309 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.09
Nodes (21): load_subgroups(), Any, BaseModel, Path, Self, Build the group from the environment and `env_file`; `None` reads the…, Every field of `model` that is a settings group, loaded from `env_file`, so a…, Completed Steps (+13 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "decode_token"
Cohesion: 0.07
Nodes (49): InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, create_token(), decode_token(), Any (+41 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "app_logs"
Cohesion: 0.04
Nodes (46): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+38 more)

### Community 315 - "Feature: U3b2 — Retrieval on LangChain"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3b2 — Retrieval on LangChain, Goal, Non-Functional, Out of Scope (+4 more)

### Community 316 - "LLMBadResponseError"
Cohesion: 0.20
Nodes (10): EmbeddingSizeError, A vector of another length than configured. Vectors of different sizes can't be…, Response, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, LLMBadResponseError, A 200 whose body is unusable (not JSON, no choices, blank text). Not transient,…, attempt(), 6. Try it yourself (+2 more)

### Community 317 - "interviews_feedback_controller.py"
Cohesion: 0.10
Nodes (23): feedback_out(), FeedbackController, UUID, End-of-interview feedback: request -> FeedbackService, stored row ->…, The feedback and True when generated now (201), False when it was already…, What the client sees. Scores and text only once generated, so a half-written or…, get_feedback_controller(), FeedbackEvidenceOut (+15 more)

### Community 318 - "run_generation"
Cohesion: 0.05
Nodes (81): _evaluation(), final_line(), git_commit(), notes_fingerprint(), pacer(), wait(), Any, CompletedProcess (+73 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "RateLimiter"
Cohesion: 0.06
Nodes (37): Per-user caps on paid speech calls. One limiter instance per process: every…, RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., RateLimiter, In-memory fixed-window rate limiting for sensitive endpoints. Per process only:…, Count one request for `key`: None when allowed, else whole seconds until its…, get_job_url_limiter(), limit_job_imports() (+29 more)

### Community 322 - "LLMRequestError"
Cohesion: 0.18
Nodes (16): LLMRequestError, Other 4xx (bad key, bad request): retrying sends the same broken request again., hints_of(), mentions(), The hints on one case's result in Langfuse., test_a_cut_off_reply_hints_at_max_tokens_before_quality(), test_a_provider_error_hints_that_it_is_not_a_quality_problem(), down() (+8 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "Implementation Plan: Interview Room (backend)"
Cohesion: 0.20
Nodes (9): Approaches Considered, Blockers & Resolutions, Implementation Plan: Interview Room (backend), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 325 - "test_retry_budget.py"
Cohesion: 0.18
Nodes (12): anyio_backend(), Clock, counting(), fixture, The worst-case number of HTTP calls one logical call can make, across both…, Fake time: only the retry waits move it, so the HTTP calls themselves are…, A transport handler that answers from `responses` in turn and counts the…, run_decide() (+4 more)

### Community 326 - "profile_resume_files.py"
Cohesion: 0.17
Nodes (11): _escape(), _fill(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, Color, docx, docx_oxml, docx_oxml_ns (+3 more)

### Community 327 - "RecordingClient"
Cohesion: 0.12
Nodes (10): stream(), submit_the_same_answer_elsewhere(), fresh_limiter(), owner(), fixture, Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, Fake wall clock for the claim token and the stale takeover., recording() (+2 more)

### Community 328 - "Implementation: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Deviations from Plan, Implementation: Eval runs in Langfuse (scores + datasets), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 329 - "Implementation Plan: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.12
Nodes (15): 9. Go deeper / Still open, Architecture & Design, Blockers & Resolutions, Goals and edge cases (stand-in for the spec), Implementation Plan: Three New Interview Roles (designer, qa, devops), Overview, Project Rules Applied, Skills Consulted (+7 more)

### Community 330 - "StreamedTurn"
Cohesion: 0.13
Nodes (12): Affected Files & Patterns, parse_sse(), NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, Split a text/event-stream body into (event, data) pairs; returns them and the…, POST an answer to the streaming endpoint and read the whole stream (or the JSON…, stream_answer() (+4 more)

### Community 331 - "U0 baselines"
Cohesion: 0.20
Nodes (9): Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines, U3b1 baselines (old call layer, before the interview calls move to LangChain) (+1 more)

### Community 332 - "Implementation: Langfuse Tracing"
Cohesion: 0.17
Nodes (11): Baseline Failures, Commit message suggestion, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 333 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 334 - "Feature: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Feature: Interview Feedback and Scoring (Slice 6), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 335 - "test_context_controller.py"
Cohesion: 0.36
Nodes (10): candidate_messages(), noted(), run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer(), test_notes_never_appear_in_responses_or_logs() (+2 more)

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - "Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 8. Check your understanding, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback), stored_scores_json(), test_a_stale_row_with_stored_scores_is_taken_over_and_only_the_write_call_runs()

### Community 338 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 339 - "pytest"
Cohesion: 0.12
Nodes (20): pytest, anyio_backend(), _lines(), fixture, Opt-in: real calls to Deepgram Aura text-to-speech (interview-room Phase 0…, test_aura_speaks_each_kind_of_line_in_the_configured_format(), parametrize, test_each_role_list_includes_the_shared_terms_once() (+12 more)

### Community 340 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 341 - "GoogleEmbedder"
Cohesion: 0.13
Nodes (17): GoogleEmbedder, Any, BaseTransport, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 7. What surprised me (+9 more)

### Community 344 - "SafeFetcher"
Cohesion: 0.05
Nodes (31): _decode(), FetchError, is_public_address(), BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach…, Scheme, credentials, port and every resolved address. Returns the address to… (+23 more)

### Community 347 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 348 - "interviews_feedback_dependencies.py"
Cohesion: 0.07
Nodes (45): get_chat_model(), get_tracer(), ChatModel, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); a disabled tracer when the lifespan…, get_feedback_limiter(), get_feedback_service(), limit_feedback() (+37 more)

### Community 354 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 361 - "types.py"
Cohesion: 0.18
Nodes (8): downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, portable_vector(), Column types shared by every module., A fixed-size vector column: pgvector's `vector(size)` on Postgres, a JSON list…, pgvector_sqlalchemy, sqlalchemy_types, TypeEngine

### Community 362 - "._provider_call"
Cohesion: 0.31
Nodes (6): _message(), AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 363 - "Implementation Plan: Langfuse Tracing"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 364 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

### Community 365 - "build_embedder"
Cohesion: 0.17
Nodes (13): build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+5 more)

### Community 366 - "Learnings: U5n — Make the notes help"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 3. When to use it, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Change runs (step 9): pending, Eval log, Fresh sheet (step 8): pending (+2 more)

### Community 367 - ".record_turn"
Cohesion: 0.05
Nodes (36): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, Save one whole turn in one commit: advance the session, the answer, the…, Affected Files & Patterns, Architecture & Design, 6. Try it yourself (+28 more)

### Community 368 - "Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (+1 more)

### Community 369 - "test_knowledge_ingest_cli.py"
Cohesion: 0.42
Nodes (9): ingest(), Path, The ingest command: python -m…, test_a_failure_partway_names_the_chunk_and_exits_1(), test_an_invalid_note_names_the_file_writes_nothing_and_exits_1(), test_it_prints_the_counts_and_exits_0(), test_warnings_are_printed_without_note_text(), test_without_the_google_key_it_says_what_to_set_and_exits_1() (+1 more)

### Community 370 - "Feature: U3b1 Interview calls on LangChain"
Cohesion: 0.20
Nodes (9): Blockers, Constraints, Edge Cases, Feature: U3b1 Interview calls on LangChain, Goal, Non-Functional, Out of Scope, Requirements (+1 more)

### Community 371 - "done"
Cohesion: 0.06
Nodes (33): done(), 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Streaming and latency (Slice 4, SSE) (+25 more)

### Community 372 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 373 - "Implementation Plan: U3b2 — Retrieval on LangChain"
Cohesion: 0.22
Nodes (8): Approaches Considered, Blockers & Resolutions, Implementation Plan: U3b2 — Retrieval on LangChain, Overview, Project Rules Applied, Skills Consulted, Spec Requirements -> Implementation, Trade-offs & Rationale

### Community 374 - "test_a_case_with_no_notes_skips_before_the_database_and_the_embedder"
Cohesion: 0.22
Nodes (5): 6. Try it yourself, A stand-in tracer that records each step's metadata and output., Steps, test_a_case_with_no_notes_skips_before_the_database_and_the_embedder(), broken()

### Community 375 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 376 - "CandidateProfileRow"
Cohesion: 0.13
Nodes (15): CandidateProfileRow, A user's résumé profile: at most one per user (the unique user_id is the…, ProfileRepository, datetime, Session, UUID, End the read transaction before the slow model call, so no connection sits idle…, The user's one profile, inserted or replaced in one commit. Select-then-write… (+7 more)

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "RetryPolicy"
Cohesion: 0.07
Nodes (31): Logger, The transport retry rules for one vendor adapter, on tenacity. It holds…, RetryPolicy, AsyncBaseTransport, An extra set of runs (not used for the verdict), Failures, Scores, Still to do (+23 more)

### Community 380 - "test_fakes.py"
Cohesion: 0.29
Nodes (6): test_a_slow_fake_embedder_waits_at_most_its_budget_then_times_out(), test_fake_embedder_honors_scripted_vectors_and_errors(), test_fake_embedder_is_deterministic_and_records_texts_kinds_and_budgets(), test_fake_records_the_budget_it_was_given(), test_fake_records_the_reasoning_effort(), test_fake_runs_the_on_call_hook_at_call_time()

### Community 381 - "U3a (LangChain foundation) vs. the baselines"
Cohesion: 0.40
Nodes (4): Failures, Scores, U3a (LangChain foundation) vs. the baselines, What this shows

### Community 382 - "U3c (provider chain, question bank removed, old layer deleted) vs. the baseline"
Cohesion: 0.40
Nodes (4): Baseline, Failures, Scores, U3c (provider chain, question bank removed, old layer deleted) vs. the baseline

### Community 383 - "U3b2 (retrieval on LangChain) vs. the baseline"
Cohesion: 0.33
Nodes (4): Case-by-case check (Langfuse), Scores, Should this be the new baseline?, U3b2 (retrieval on LangChain) vs. the baseline

### Community 384 - "experiments"
Cohesion: 0.50
Nodes (4): case(), experiments(), fixture, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…

### Community 385 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 386 - "LoggedLine"
Cohesion: 0.33
Nodes (3): LoggedLine, One JSON line of the log file, read the way older tests read a log record:…, _shown()

### Community 387 - "_parse"
Cohesion: 0.40
Nodes (4): attempt(), _parse(), Response, The first channel's best transcript (blank for silence) and the reported audio…

### Community 391 - "ResumeRefusal"
Cohesion: 0.50
Nodes (3): Exception, Why a file was refused; `reason` is short and machine-readable (logged, never…, ResumeRefusal

### Community 392 - "7. What surprised me"
Cohesion: 0.50
Nodes (4): 7. What surprised me, Eval log (AI features only), _llm_by_default(), There is no LLM-off mode: every interviews test has the scripted LLM, which…

## Knowledge Gaps
- **1384 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1379 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3204 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **67 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `FakeEmbedder`, `ChatTrace`, `JobRole`, `InterviewQuestion`, `errors.py`, `User`, `test_start_reference_notes.py`, `.acall`, `LLMResult`, `test_chat.py`, `Tracer`, `Completed Steps`, `FakeChatModel`, `EmptyProfileError`, `llm`, `summarize_job_description`, `test_speech_contracts.py`, `test_gateway.py`, `interviews_context.py`, `interviews_rag_evals.py`, `Cuewise BE — Project Instructions`, `LLMBadResponseError`, `Feature: U3b2 — Retrieval on LangChain`, `LLMRequestError`, `typing`, `Implementation Steps`, `FakeProvider`, `LLMTimeoutError`, `EvalCase`, `interviews_feedback_dependencies.py`, `ChatChain`, `QuestionTurn`, `Implementation Plan: Langfuse Tracing`, `InterviewerInputs`, `Feature: Langfuse Tracing`, `.record_turn`, `Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)`, `RetryPolicy`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `Feature: U3b1 Interview calls on LangChain`, `Implementation Plan: U3b2 — Retrieval on LangChain`, `stream_chat`, `Implementation: U3b1 Interview calls on LangChain`, `KnowledgeRepository`, `Implementation Plan: U3a LangChain foundation + first chains`, `test_layers.py`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **Why does `Tracer` connect `Tracer` to `experiments`, `LLMServerError`, `FakeEmbedder`, `ChatTrace`, `interviews_schema.py`, `ai_config.py`, `test_summary_evals.py`, `test_profile_redaction.py`, `InterviewQuestion`, `Feature: Langfuse experiments for the interviews evals`, `User`, `test_feedback_endpoint.py`, `LLMResult`, `fake_reply`, `decision`, `test_ranking_verdict.py`, `test_chat.py`, `Completed Steps`, `test_prompt_sync.py`, `FakeChatModel`, `llm`, `test_decide.py`, `read_resume`, `summarize_job_description`, `interviews_context.py`, `interviews_rag_evals.py`, `test_tracing_routes.py`, `run_generation`, `prompts_sync.py`, `typing`, `RecordingClient`, `Implementation: Eval runs in Langfuse (scores + datasets)`, `test_tracing.py`, `FeedbackService`, `FakeLangfuse`, `test_write.py`, `FakeProvider`, `test_prompt_store.py`, `interviews_feedback_dependencies.py`, `5. What can go wrong`, `Implementation: U4 Prompt Registry`, `test_feedback_turn.py`, `test_feedback_evals.py`, `KnowledgeRepository`, `InterviewerInputs`, `main.py`, `FeedbackCaseResult`, `RetryPolicy`, `Implementation Plan: U3a LangChain foundation + first chains`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Why does `User` connect `User` to `JobRole`, `profile_dependencies.py`, `interviews_route.py`, `interviews_schema.py`, `InterviewQuestion`, `errors.py`, `PageParams`, `LLMResult`, `Tracer`, `interviews_model.py`, `interviews_job_url_service.py`, `test_create_interview.py`, `decode_token`, `Permission`, `interviews_feedback_controller.py`, `Implementation Plan: Start an Interview (backend)`, `RateLimiter`, `typing`, `FeedbackService`, `interviews_feedback_dependencies.py`, `InterviewerInputs`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 56 INFERRED edges - model-reasoned connections that need verification._
- **Are the 30 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Are the 62 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 62 INFERRED edges - model-reasoned connections that need verification._
- **Are the 99 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 99 INFERRED edges - model-reasoned connections that need verification._
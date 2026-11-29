# Graph Report - cuewise-be  (2026-11-28)

## Corpus Check
- 549 files · ~523,471 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 4, .example 1, .ini 1)

## Summary
- 7757 nodes · 22045 edges · 354 communities (303 shown, 51 thin omitted)
- Extraction: 81% EXTRACTED · 19% INFERRED · 0% AMBIGUOUS · INFERRED: 4270 edges (avg confidence: 0.94)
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
- User
- interviews_constants.py
- test_job_url_utils.py
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- test_summary_evals.py
- upload_resume
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- test_config.py
- test_deepgram.py
- test_profile_extract.py
- test_feedback_evals.py
- test_safe_fetch.py
- test_knowledge_ingest.py
- Implementation: Prompt Registry
- cuewise-be
- test_feedback_contract.py
- test_feedback_turn.py
- interview
- test_context_strategies.py
- LLMResult
- test_retrieval_profile_cases.py
- complete_chat
- Feature: Context Management for the Interview LLM Calls
- FakeChatModel
- test_answer_stream.py
- run_generation
- check_sdks
- test_profile_evals.py
- interviews_knowledge_utils.py
- test_layers.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_chat_contract.py
- get_chat_model
- test_chat_stream.py
- test_transcribe.py
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- test_profile_read_resume.py
- interviews_job_url_service.py
- get_logger
- profile_resume_files.py
- Interviewer
- test_create_interview.py
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- interviews_rag_evals.py
- decode_token
- test_tracing_routes.py
- 4. How it works
- Rules
- prompt_sync.py
- run_task
- FakeEmbedder
- audio_container
- test_profile_routes.py
- Deadline
- .acall
- load_registry
- interviews_job_url_utils.py
- test_evals.py
- exception_handlers.py
- test_guards.py
- test_gateway.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- profile_schema.py
- scrub_contacts
- Langfuse
- interviews_report_render.py
- interviews_evals.py
- SafeFetcher
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- stream_chat
- decision
- RetryPolicy
- EmbeddingKind
- InterviewQuestion
- test_generation_arms.py
- test_prompt_store.py
- ContextManager
- interviews_feedback_evals.py
- LLMServerError
- Langfuse Observability
- PromptStore
- CandidateProfile
- Implementation Plan: Interview Room (backend)
- Implementation: Langfuse Tracing
- Implementation: Split interviews_dependencies.py by responsibility
- FakeTranscriber
- Implementation: U4 Prompt Registry
- Implementation: Context Management for the Interview LLM Calls
- test_speech.py
- test_follow_ups.py
- JobRole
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
- test_decide.py
- The fundamentals
- Langfuse Implementation Notes
- test_feedback_context.py
- PageParams
- test_write.py
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_reply_contract.py
- How to evaluate an AI feature: from the command to the fix
- parse_profile_reply
- test_profile_context.py
- FollowUpAction
- Langfuse Dataset Construction
- Langfuse v4 project migration
- test_chat_stream_live.py
- Implementation: Interview History List (backend)
- Judge Calibration
- profile_resume_utils.py
- build_usage_report
- Blind ranking
- Langfuse CI/CD
- Prompt Engineering
- Implementation Plan: Job URL (Slice 8b)
- Langfuse Implementation Notes
- test_streamed_reply.py
- bind_log_context
- check_prompts
- test_reference_note_context.py
- Langfuse v4 project migration
- Judge Calibration
- Implementation: U2 — One tenacity retry policy for the AI call layer
- Langfuse CI/CD
- Prompt Engineering
- follow_up
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- Implementation: Agentic Workflow v2
- Implementation: Job URL (Slice 8b)
- test_start_reference_notes.py
- interviews_reply.py
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- interviews_context.py
- profile_reply.py
- build_tracer
- interviews_knowledge_ingest.py
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- test_start_with_profile.py
- FakeSynthesizer
- Implementation: LLM as the Interviewer (it asks the questions)
- provider.py
- ChatMessage
- failed
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)
- test_llm_fixture.py
- Implementation Plan: Split interviews_dependencies.py by responsibility
- test_prompt_sync.py
- Implementation: Three New Interview Roles (designer, qa, devops)
- require_permissions
- Feature: Start an Interview (backend)
- Implementation: Langfuse experiments for the interviews evals
- Implementation: Layered Modules (route -> controller -> service -> repository)
- Feature: Interview History List (backend)
- extract_profile
- _Flaky
- raise_for_status
- hint_for
- test_answer_with_profile.py
- test_turn_budget.py
- Platform and DevOps practice
- .speech
- Feature: Layered Modules (route -> controller -> service -> repository)
- parametrize
- users_utils.py
- InterviewMessage
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- Implementation: Résumé-aware interview (Slice 8d)
- KnowledgeRepository
- RateLimiter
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
- Learn: Calling an LLM safely (Slice 1, interviewer reaction)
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
- check_core
- Learn: Knowledge-base RAG for the question writer (Slice 8a)
- _DeepgramAdapter
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- test_tracing_lifespan.py
- Feature: U1 structlog (structured JSON logs)
- Feature: Job URL (Slice 8b)
- test_generation_eval.py
- Role
- WindowLedger
- Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_list_users.py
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
- FakeProvider
- Langfuse Observability
- interviewer_v4.md
- QuestionCategory
- interviewer_v5.md
- app_logs
- Implementation Plan: LLM as the Interviewer (it asks the questions)
- Implementation Plan: U4 Prompt Registry
- interview_report.py
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- test_get_interview.py
- Slices in detail
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- types.py
- Implementation Plan: Context Management for the Interview LLM Calls
- interviewer_v7_json.md
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- interviewer_v8.md
- interviewer_v8_json.md
- pytest
- FakeLangfuse
- Tracer
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- test_eval_runs.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)
- Learn: Layered architecture (route -> controller -> service -> repository)
- Feature: LLM as the Interviewer (it asks the questions)
- RecordingClient
- async_attempt
- build_chat_model
- test_feedback_endpoint.py
- llm
- test_deepgram_aura_live.py
- StreamedTurn
- test_keyterms.py
- profile_extract_v1.md
- _ClosingStreamClient
- U0 baselines
- test_user_ids.py
- test_speech_contracts.py
- Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)
- ProviderChatModel
- Slices in detail
- .__init__
- GoogleEmbedder
- Learn: Résumé upload and the candidate profile (Slice 8c)
- Clock
- safe_fetch.py
- test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction
- ._providers_are_complete
- test_log_context.py
- profile_service.py
- FeedbackWrite
- fixture
- check_layers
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
- `2. What it is` --references--> `ChatChain`  [INFERRED]
  docs/features/u3c-fallback-chain/learnings.md → app/core/ai/chat_chain.py
- `Completed Steps` --references--> `to_llm_error()`  [INFERRED]
  docs/features/u3a-langchain-foundation/task.md → app/core/ai/chat_errors.py
- `Out of Scope` --references--> `FakeChatModel`  [INFERRED]
  docs/features/u4-prompt-registry/spec.md → app/core/ai/chat_fake.py
- `1. Why it exists` --references--> `DeepgramTranscriber`  [INFERRED]
  docs/features/interview-room/learnings.md → app/core/ai/deepgram.py
- `6. Try it yourself` --references--> `get_tracer()`  [INFERRED]
  docs/features/split-interviews-dependencies/learnings.md → app/core/ai/dependencies.py

## Import Cycles
- None detected.

## Communities (354 total, 51 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.14
Nodes (30): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, MonkeyPatch, _gemini(), BaseModel, Exception (+22 more)

### Community 1 - "test_retry.py"
Cohesion: 0.21
Nodes (30): anyio_lowlevel, 5. What can go wrong, anyio_backend(), Clock, fields(), make_policy(), anyio, fixture (+22 more)

### Community 2 - "test_profile_eval_metrics.py"
Cohesion: 0.09
Nodes (48): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+40 more)

### Community 3 - "Settings"
Cohesion: 0.11
Nodes (31): DeepgramSynthesizer, DeepgramTranscriber, Aura text-to-speech: the text goes in a JSON body, the voice (`model`) and…, build_embedder(), build_synthesizer(), build_transcriber(), _google_chat_model(), BaseChatModel (+23 more)

### Community 4 - "test_interview_report.py"
Cohesion: 0.10
Nodes (64): analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http(), emit_start(), html_for() (+56 more)

### Community 5 - "User"
Cohesion: 0.05
Nodes (76): RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., In-memory fixed-window rate limiting for sensitive endpoints. Per process only:…, hash_password(), verify_password(), Per-user caps on paid speech calls. One limiter instance per process: every…, get_db(), Session (+68 more)

### Community 6 - "interviews_constants.py"
Cohesion: 0.07
Nodes (66): ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, Data, FeedbackStatus, HistorySortColumn, MessageKind, MessageRole, StrEnum (+58 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (41): extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, How many different job-ad terms the text contains; repeats count once., At most `limit` characters, cut at the last whitespace so no word is split;… (+33 more)

### Community 8 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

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
Cohesion: 0.10
Nodes (42): Review, anyio_backend(), audio(), listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+34 more)

### Community 16 - "test_profile_extract.py"
Cohesion: 0.08
Nodes (44): Langfuse tracing for the LangChain call layer, through our own `Tracer` (U3a,…, Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), ExtractionFailedError, Exception (+36 more)

### Community 17 - "test_feedback_evals.py"
Cohesion: 0.07
Nodes (63): criterion_spread(), feedback_dataset_items(), feedback_hints_for(), feedback_scores_for(), feedback_trace_output(), FeedbackCaseResult, level_gap_check(), load_feedback_cases() (+55 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.11
Nodes (45): FetchedPage, Response, Refused before connecting, or the network side failed (DNS, timeout,…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError, UrlUnreachableError, FakeResolver, fetcher() (+37 more)

### Community 19 - "test_knowledge_ingest.py"
Cohesion: 0.21
Nodes (23): IngestError, Exception, Ingestion stopped; the message names the chunk (or the setting) and the reason,…, active(), chunks(), corpus(), FailingOn, interview() (+15 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 26 - "test_feedback_contract.py"
Cohesion: 0.08
Nodes (54): build_threads(), _has_markup(), _normalized(), BaseModel, _question_score(), QuestionScore, End-of-interview feedback: what the score and write calls must return, and the…, Case and whitespace don't make a quote different; anything else (words,… (+46 more)

### Community 27 - "test_feedback_turn.py"
Cohesion: 0.16
Nodes (22): Clock, generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, score(), score_inputs(), score_json(), SlowFirstCall (+14 more)

### Community 28 - "interview"
Cohesion: 0.14
Nodes (35): InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, The first claim of an interview's feedback. False when another request inserted…, 5. What can go wrong, interview(), post(), parametrize, Insert a stored interview: one main question per answer, optional follow-ups… (+27 more)

### Community 29 - "test_context_strategies.py"
Cohesion: 0.17
Nodes (37): decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap(), test_a_maximum_interview_stays_under_the_limit_and_beats_full_history_once_it_outgrows_the_window() (+29 more)

### Community 30 - "LLMResult"
Cohesion: 0.04
Nodes (70): LLMResult, Generation, The stream was closed before it finished (client left, or the turn's deadline…, One LLM call as Langfuse sees it. Ends exactly once; every method is safe to…, _usage_details(), decide(), ChatModel, UUID (+62 more)

### Community 31 - "test_retrieval_profile_cases.py"
Cohesion: 0.14
Nodes (23): case_set_problems(), ExtraSetup, _is_short_items(), _print_retrieval_row(), BaseModel, A generation-only setup, run with arm D or E: the injection and the mismatch…, One retrieval case's outcome: the ranking by meaning and its metrics, the…, The run's averages, as the console prints them: an errored case counts as a… (+15 more)

### Community 32 - "complete_chat"
Cohesion: 0.06
Nodes (47): as_chain(), BaseChatModel, A bare chat model (tests, a single provider) is a chain of one., complete_chat(), complete_structured(), Any, ChatModel, Runnable (+39 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.06
Nodes (76): fake_reply(), FakeChatModel, AIMessage, Any, BaseChatModel, BaseMessage, BaseModel, ChatGenerationChunk (+68 more)

### Community 35 - "test_answer_stream.py"
Cohesion: 0.04
Nodes (59): Save one whole turn in one commit: advance the session, the answer, the…, done(), Deviations from Plan, Affected Files & Patterns, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong (+51 more)

### Community 36 - "run_generation"
Cohesion: 0.07
Nodes (53): Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Run `task` once per item as one Langfuse experiment run (a dataset run the UI…, final_line(), The console's last line: which Langfuse runs to open, or why nothing was…, Local time, as the Langfuse list shows the run's start: the name and the…, run_stamp(), interviewer_prompt_version(), main() (+45 more)

### Community 37 - "check_sdks"
Cohesion: 0.21
Nodes (12): Layer test and the note parser (step 7), Review, check_sdks(), _is_llm_library(), _may_import_llm_libraries(), parametrize, app/core/ai/** and app/modules/<feature>/ai/**., Every import of LangChain or a vendor SDK in an `app/` file outside… (+4 more)

### Community 38 - "test_profile_evals.py"
Cohesion: 0.21
Nodes (10): build_file(), The case as the file a candidate would upload. Hidden lines are white (PDF) or…, LabelledModel, Any, The profile eval runner offline: every synthetic case builds into a readable…, Answers each case with its own label, so the scores test the pipeline and the…, test_a_model_that_answers_the_labels_scores_one_everywhere(), test_every_case_builds_into_a_file_whose_visible_text_holds_its_labels() (+2 more)

### Community 39 - "interviews_knowledge_utils.py"
Cohesion: 0.07
Nodes (55): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, _hash(), _listed(), load_corpus() (+47 more)

### Community 40 - "test_layers.py"
Cohesion: 0.27
Nodes (13): ast, 5. What can go wrong, _one(), The layer rules of app/modules (CLAUDE.md, "Architecture"): route -> controller…, test_a_feature_importing_another_features_repository_is_reported(), test_a_layer_file_left_at_a_module_root_is_reported(), test_a_service_may_use_the_core_chat_model_alias(), test_controller_importing_a_repository_the_llm_or_the_db_session_is_reported() (+5 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (16): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues (+8 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_chat_contract.py"
Cohesion: 0.11
Nodes (30): Build, StreamOutcome, _collect(), _fake_stream(), _gemini(), _gemini_stream(), Profile, AIMessageChunk (+22 more)

### Community 44 - "get_chat_model"
Cohesion: 0.07
Nodes (46): get_chat_model(), get_synthesizer(), get_tracer(), get_transcriber(), ChatModel, Request, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); a disabled tracer when the lifespan… (+38 more)

### Community 45 - "test_chat_stream.py"
Cohesion: 0.18
Nodes (25): fake_chunks(), BaseException, A streamed reply: one chunk per text part, an exception raised where it stands…, 5. What can go wrong, 6. Try it yourself, anyio_backend(), fixture, `stream_chat`, the async stream helper of the LangChain call layer (U3b1 step… (+17 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Baseline Failures, Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions (+6 more)

### Community 48 - "test_profile_read_resume.py"
Cohesion: 0.13
Nodes (38): make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), _clean(), Exception, NamedTuple, Why a file was refused; `reason` is short and machine-readable (logged, never…, _read_docx() (+30 more)

### Community 49 - "interviews_job_url_service.py"
Cohesion: 0.13
Nodes (29): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, JobTextFormat, Which clipboard copy the client sent: the HTML one when the browser has it (its… (+21 more)

### Community 50 - "get_logger"
Cohesion: 0.08
Nodes (31): get_logger(), Logger, asyncio, 5. What can go wrong, fastapi_responses, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on…, test_a_key_that_only_contains_a_sensitive_word_is_kept() (+23 more)

### Community 51 - "profile_resume_files.py"
Cohesion: 0.12
Nodes (30): _content(), _escape(), _fill(), Image, make_pdf(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, A PDF with one page per list. `encrypt` adds a standard security handler whose… (+22 more)

### Community 52 - "Interviewer"
Cohesion: 0.07
Nodes (38): Interviewer, ChatModel, UUID, The interview's first question; raises `InterviewerFailedError` when none could…, Written, Deviations from Spec (to apply to spec.md), Deviations from Plan, Affected Files & Patterns (+30 more)

### Community 53 - "test_create_interview.py"
Cohesion: 0.17
Nodes (18): parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_different_users_each_keep_their_own_in_progress_session(), test_failure_while_saving_questions_rolls_everything_back() (+10 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.13
Nodes (38): 5. What can go wrong, Open Questions, fail(), error(), import_url(), _post(), long_posting(), page() (+30 more)

### Community 56 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (16): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal (+8 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.07
Nodes (65): Call, group_requests(), _int(), NamedTuple, The events of each request, oldest request first (the id is on every line of…, The requests that logged this session, oldest first: the start, then one…, One `llm_call` line, with the size the context builder estimated for its input…, One HTTP request that touched an interview: the start, or one answer. (+57 more)

### Community 58 - "interviews_rag_evals.py"
Cohesion: 0.07
Nodes (67): _arm_notes(), ArmSummary, build_sheet(), competencies_of(), filter_baseline(), load_generation_profiles(), load_profile_eval_data(), _post_judgements() (+59 more)

### Community 59 - "decode_token"
Cohesion: 0.09
Nodes (39): TokenExpiredError, TokenInvalidError, create_token(), decode_token(), Any, UUID, BaseModel, UserAdminOut (+31 more)

### Community 60 - "test_tracing_routes.py"
Cohesion: 0.13
Nodes (5): Tips, fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, traces()

### Community 61 - "4. How it works"
Cohesion: 0.11
Nodes (20): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+12 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompt_sync.py"
Cohesion: 0.09
Nodes (30): PromptEntry, PromptRegistry, check(), main(), promote(), push(), Any, Exception (+22 more)

### Community 64 - "run_task"
Cohesion: 0.23
Nodes (14): console_number(), run_task(), test_a_failed_check_is_scored_false_with_its_detail(), test_a_good_streamed_reply_passes_every_check(), test_a_write_result_shows_the_reply_and_the_notes_but_no_expected_action(), test_a_write_run_per_repeat_carries_what_produced_it(), test_each_case_shows_what_was_judged(), test_every_check_is_scored_on_each_write_case() (+6 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.10
Nodes (47): EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, test_a_slow_fake_embedder_waits_at_most_its_budget_then_times_out(), test_fake_embedder_honors_scripted_vectors_and_errors() (+39 more)

### Community 66 - "audio_container"
Cohesion: 0.28
Nodes (13): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+5 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "Deadline"
Cohesion: 0.12
Nodes (26): The route's last good Langfuse text, else its routed repo version. Never does…, Exactly this registry version's repo file (an eval's `--prompt`, or a test),…, ResolvedPrompt, build_context_manager(), `prompts` maps a strategy name to a prompt version (the eval runner's --prompt,…, SummaryInputs, Deadline, The turn's LLM time budget, set once and asked by every call (an injectable… (+18 more)

### Community 69 - ".acall"
Cohesion: 0.07
Nodes (28): _Call, _OutOfTime, BaseException, T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync…, The same rules for an async attempt; waits are awaited, so the event loop stays…, Log why a stamped error ends the call. Public for the stream, whose failure…, The state of one call (its start, budget, attempt count and event label). Built… (+20 more)

### Community 70 - "load_registry"
Cohesion: 0.12
Nodes (31): load_registry(), Path, StrEnum, _read(), Status, _entry(), ok(), fixture (+23 more)

### Community 71 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 72 - "test_evals.py"
Cohesion: 0.13
Nodes (36): load_cases(), Path, as_chat(), long_case(), main(), noted(), reply(), run_case() (+28 more)

### Community 73 - "exception_handlers.py"
Cohesion: 0.13
Nodes (27): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+19 more)

### Community 74 - "test_guards.py"
Cohesion: 0.13
Nodes (20): CurrentUserDep, admin_role(), _assert_401(), authenticated(), parametrize, read_and_read_self(), test_bad_tokens_are_token_invalid(), test_expired_token_is_token_expired() (+12 more)

### Community 75 - "test_gateway.py"
Cohesion: 0.17
Nodes (24): anyio_backend(), _Broken, code_of(), fixture, parametrize, The speech gateway: the generic half of every speech call (checks, vendor…, A vendor adapter with a bug: it raises something that isn't an LLMError., stt_lines() (+16 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues (+8 more)

### Community 77 - "profile_schema.py"
Cohesion: 0.16
Nodes (24): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, BaseModel, The candidate profile: what a résumé becomes, what is stored, and what the API… (+16 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.24
Nodes (13): _phone_or_keep(), The text with email addresses and phone numbers replaced by placeholders;…, scrub_contacts(), Match, parametrize, scrub_contacts: email addresses and phone numbers removed before the résumé…, test_a_plain_email_is_removed(), test_an_email_with_plus_dots_and_subdomains_is_removed() (+5 more)

### Community 79 - "Langfuse"
Cohesion: 0.10
Nodes (18): Credentials, Discovery, Install, Langfuse CLI Reference, Skill Feedback, Submission options, 1. Langfuse API via CLI, 2. Langfuse Documentation (+10 more)

### Community 80 - "interviews_report_render.py"
Cohesion: 0.15
Nodes (26): _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card(), _html_metric_row(), _html_table() (+18 more)

### Community 81 - "interviews_evals.py"
Cohesion: 0.06
Nodes (73): anyio_from_thread, ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., _action_and_gap(), _add_usage(), _case_inputs(), CaseResult (+65 more)

### Community 82 - "SafeFetcher"
Cohesion: 0.11
Nodes (15): Scheme, credentials, port and every resolved address. Returns the address to…, One hop: a page, or the redirect's Location to check next., SafeFetcher, get_job_url_controller(), get_job_url_service(), get_page_fetcher(), Depends, Tests swap in a fetcher with a fake resolver and transport: no network. (+7 more)

### Community 83 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+5 more)

### Community 84 - "stream_chat"
Cohesion: 0.05
Nodes (68): _finish_reason(), AIMessage, BaseChatModel, _result(), Any, ChatModel, Runnable, TraceLabels (+60 more)

### Community 85 - "decision"
Cohesion: 0.16
Nodes (28): 5. What can go wrong, Deviations from Plan, decision(), labelled_cases(), last_line(), The trace id the fake gives a case in the given repeat's run (write and stream…, The console lines but the last, with the measured latencies blanked., run_decide() (+20 more)

### Community 86 - "RetryPolicy"
Cohesion: 0.05
Nodes (50): Logger, The transport retry rules for one vendor adapter, on tenacity. It holds…, RetryPolicy, The question text streamed so far is taken back: that draft failed, another one…, Reset, Step 13: The streamed write step in `stream_turn`, 1. Why it exists, 2. What it is (+42 more)

### Community 87 - "EmbeddingKind"
Cohesion: 0.11
Nodes (34): EmbeddingKind, EmbeddingSizeError, StrEnum, A vector of another length than configured. Vectors of different sizes can't be…, 5. What can go wrong, langchain_core_embeddings, Clock, make_embedder() (+26 more)

### Community 88 - "InterviewQuestion"
Cohesion: 0.04
Nodes (62): QuestionSource, Who wrote a stored question: the LLM, or (older sessions, whose questions were…, InterviewQuestion, InterviewSession, A question as it was shown: written by the LLM, or (older sessions) stored up…, _history_filter(), InterviewsRepository, Any (+54 more)

### Community 89 - "test_generation_arms.py"
Cohesion: 0.09
Nodes (26): _non_negative_seconds(), _parser(), _positive(), ArgumentParser, parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, argparse, parametrize (+18 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.15
Nodes (29): BlockingClient, LangfusePrompt, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served(), store(), test_a_failed_refresh_keeps_the_last_good_text() (+21 more)

### Community 91 - "ContextManager"
Cohesion: 0.07
Nodes (25): ContextManager, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+17 more)

### Community 92 - "interviews_feedback_evals.py"
Cohesion: 0.05
Nodes (72): InterviewNotCompletedError, FeedbackScoreInputs, FeedbackWriteInputs, NamedTuple, Plain values for the score call: the whole interview, read once the interview…, Plain values for the write call: the stored scores and evidence, never the…, assess_evidence(), compute_overall() (+64 more)

### Community 93 - "LLMServerError"
Cohesion: 0.22
Nodes (14): LLMServerError, 5xx or a dropped connection: the provider's side failed., assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write() (+6 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "PromptStore"
Cohesion: 0.11
Nodes (17): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, PromptStore, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built…, Fetch every served route's label once. A failure or an unmatched text leaves…, repo_prompt_store(), get_profile_clock() (+9 more)

### Community 96 - "CandidateProfile"
Cohesion: 0.11
Nodes (34): CandidateProfile, ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple, Scoring an extracted profile against a hand-labelled synthetic résumé (resume-…, score_profile() (+26 more)

### Community 97 - "Implementation Plan: Interview Room (backend)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: Interview Room (backend), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 98 - "Implementation: Langfuse Tracing"
Cohesion: 0.14
Nodes (12): Baseline Failures, Commit message suggestion, Completed Steps, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+4 more)

### Community 99 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 100 - "FakeTranscriber"
Cohesion: 0.09
Nodes (18): FakeTranscriber, Scripted transcripts (text, a full result, or an error), one per call; records…, BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, 1. Why it exists, 2. What it is (+10 more)

### Community 101 - "Implementation: U4 Prompt Registry"
Cohesion: 0.09
Nodes (17): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, 13. Opt-in drift test (next), Baseline Failures, Completed Steps, Current Step, Debug Log (+9 more)

### Community 102 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 103 - "test_speech.py"
Cohesion: 0.10
Nodes (23): 5. What can go wrong, answered(), assert_hidden(), code(), fixture, parametrize, GET /interviews/{id}/questions/{qid}/speech and /messages/{mid}/speech: the…, An owner with a started backend interview: (owner, session_id, first question). (+15 more)

### Community 104 - "test_follow_ups.py"
Cohesion: 0.23
Nodes (19): 5. What can go wrong, 8. Check your understanding, answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end() (+11 more)

### Community 105 - "JobRole"
Cohesion: 0.06
Nodes (83): prompt_registry(), The app's registry, loaded once per process., InterviewType, JobRole, Level, FeedbackEvalSetup, ExtraSetupFields, The startup prompt check: the registry is consistent, and every routed… (+75 more)

### Community 106 - "test_stream_turn.py"
Cohesion: 0.16
Nodes (33): What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, collect(), collect_failed(), follow_up_json(), inputs(), kinds(), make_interviewer() (+25 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.06
Nodes (40): _json_event(), LogEvent, parse_log(), Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).…, Reads both log formats, so a log that rotated mid-change (`app.log.1` text,…, _split_fields(), _text() (+32 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "Implementation: U3b2 — Retrieval on LangChain"
Cohesion: 0.05
Nodes (37): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+29 more)

### Community 111 - "interviews_retrieval_service.py"
Cohesion: 0.08
Nodes (35): One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, A named step inside the current trace (a Langfuse `chain`): the generations and…, Step, Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip, _eligible() (+27 more)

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

### Community 116 - "test_decide.py"
Cohesion: 0.20
Nodes (21): ModelEvidence, ModelQuestionScore, BaseModel, What the model is asked to fill on the LangChain layer's structured calls…, call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step… (+13 more)

### Community 117 - "The fundamentals"
Cohesion: 0.13
Nodes (15): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+7 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_feedback_context.py"
Cohesion: 0.26
Nodes (17): FeedbackScore, The score call: every thread whole, nothing droppable. Over its own limit it…, Evidence, Step 4 of the feedback plan: what the score and write calls send, through the…, score_inputs(), scored(), test_an_answer_over_the_cap_is_shortened_and_counted_but_quotes_still_verify(), test_an_interview_over_the_limit_raises_instead_of_dropping_an_answer() (+9 more)

### Community 120 - "PageParams"
Cohesion: 0.08
Nodes (33): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, UsersController (+25 more)

### Community 121 - "test_write.py"
Cohesion: 0.22
Nodes (19): contextvars, A Langfuse client stand-in for experiment runs: datasets, `run_experiment` and…, call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build() (+11 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_reply_contract.py"
Cohesion: 0.31
Nodes (17): parse(), parametrize, reply(), test_a_bad_note_is_dropped_but_the_question_is_kept(), test_a_field_other_than_question_category_and_note_is_still_rejected(), test_a_question_already_asked_is_rejected_ignoring_case_and_spacing(), test_a_single_code_fence_is_accepted(), test_a_valid_note_is_kept_trimmed() (+9 more)

### Community 124 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.14
Nodes (16): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+8 more)

### Community 125 - "parse_profile_reply"
Cohesion: 0.29
Nodes (16): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, parametrize, parse_profile_reply: the model's JSON -> a capped, cleaned CandidateProfile, or…, reply(), test_a_fenced_reply_is_read(), test_a_reply_outside_the_schema_is_invalid(), test_a_reply_that_is_not_one_json_object_is_invalid() (+8 more)

### Community 126 - "test_profile_context.py"
Cohesion: 0.17
Nodes (26): ContextReport, estimate_tokens(), _log(), NamedTuple, default_strategy(), everything(), fingerprint(), golden_inputs() (+18 more)

### Community 127 - "FollowUpAction"
Cohesion: 0.25
Nodes (16): parse_decision_reply(), The decide call suggests; the code still applies the follow-up cap and the time…, _RawDecision, FollowUpAction, FollowUpGap, What the decide call may answer (a closed list: anything else is an invalid…, The one clear gap a follow-up targets. Closed, so the write call gets app data,…, Completed Steps (+8 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "test_chat_stream_live.py"
Cohesion: 0.29
Nodes (7): _model(), AIMessageChunk, Opt-in spike (U3b1 FR1): how the real Gemini chat model streams through…, _stream(), test_stream_usage_and_finish_reason_match_a_blocking_call(), test_tiny_timeout_fails_before_the_first_chunk(), test_whether_the_timeout_bounds_the_whole_stream()

### Community 131 - "Implementation: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Interview History List (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.11
Nodes (28): Limits, thresholds and messages of the résumé upload (resume-upload spec)., _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship() (+20 more)

### Community 134 - "build_usage_report"
Cohesion: 0.20
Nodes (16): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, main(), Session, Print stored LLM usage per interview: tokens per question position and per…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind() (+8 more)

### Community 135 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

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

### Community 140 - "test_streamed_reply.py"
Cohesion: 0.20
Nodes (16): interviewer_v5's `CATEGORY: <value>` first line (next-question mode), read…, split_header(), read(), parse(), parametrize, interviewer_v5's streamed reply: a `CATEGORY:` header line (next-question mode…, test_a_header_split_across_chunks_is_read_once_its_line_ends(), test_a_long_first_line_is_no_header_without_waiting_for_its_end() (+8 more)

### Community 142 - "bind_log_context"
Cohesion: 0.16
Nodes (22): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, log_retrieval(), log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, Which reference notes an interview got at start: mode, count, scores, how many…, render_text(), Implementation Steps (+14 more)

### Community 143 - "check_prompts"
Cohesion: 0.12
Nodes (27): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 5. What can go wrong (+19 more)

### Community 144 - "test_reference_note_context.py"
Cohesion: 0.19
Nodes (20): Task, 5. What can go wrong, first_user(), inputs(), _max_note(), anyio, parametrize, Reference notes in the question writer's input (knowledge-base-rag Step 9;… (+12 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.12
Nodes (16): 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U2 — One tenacity retry policy for the AI call layer, Known Issues (+8 more)

### Community 148 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "follow_up"
Cohesion: 0.08
Nodes (26): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split) (+18 more)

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
Cohesion: 0.12
Nodes (29): get_embedder(), Request, Built once at startup (app lifespan); None without the Google key or when the…, embedder(), has_notes(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,… (+21 more)

### Community 156 - "interviews_reply.py"
Cohesion: 0.11
Nodes (27): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, _check_lengths(), _check_question(), HeaderSplit (+19 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (15): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+7 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - "interviews_context.py"
Cohesion: 0.06
Nodes (58): `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, _counts(), FollowUpDecision, InterviewerInputs, What the interview LLM calls send: the tasks and strategies registered with the…, An earlier question as the model would have written it. A follow-up was written…, How many notes and whether the profile went into this write (numbers only, for… (+50 more)

### Community 160 - "profile_reply.py"
Cohesion: 0.13
Nodes (23): clean_profile(), fit(), ModelProfile, ModelProject, ModelRole, BaseModel, The contract for the profile-extraction reply, and the check that enforces it.…, A schema-valid reply made safe to store: trimmed and cut to the caps, blanks… (+15 more)

### Community 161 - "build_tracer"
Cohesion: 0.03
Nodes (61): AbstractContextManager, build_tracer(), Any, TraceLabels, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Create the dataset if needed and upsert its items (each carries its own `id`,…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the… (+53 more)

### Community 162 - "interviews_knowledge_ingest.py"
Cohesion: 0.11
Nodes (24): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), main(), _parser(), ArgumentParser, Session, Ingest the reference notes into the database (knowledge-base RAG). uv run… (+16 more)

### Community 163 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 164 - "test_start_with_profile.py"
Cohesion: 0.22
Nodes (17): 5. What can go wrong, embedder(), first_question(), profile_of(), fixture, Starting an interview with the candidate's profile (resume-aware-interview Step…, A synthetic profile whose every free-text field carries `marker`, so a leak…, sent() (+9 more)

### Community 165 - "FakeSynthesizer"
Cohesion: 0.16
Nodes (9): FakeSynthesizer, Scripted clips (bytes, a full result, or an error), one per call; records each…, BaseModel, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip., SynthesisResult, The text-to-speech seam of a test: a scripted synthesizer and a fresh per-test…, No synthesizer configured (DEEPGRAM_API_KEY blank). (+1 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "provider.py"
Cohesion: 0.04
Nodes (64): anyio, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, A LangChain chat model for tests (spec FR6): scripted replies or errors, every…, The LangChain call layer's public face (U3a): the `ChatModel` type services are…, The streamed call of the LangChain call layer (U3b1): `astream()` under the…, Context management: the one place that decides what each LLM call sends. The…, Deepgram over plain httpx: pre-recorded speech-to-text (`POST /v1/listen`, Nova…, Request dependencies for the AI services every feature shares, built once at… (+56 more)

### Community 169 - "ChatMessage"
Cohesion: 0.06
Nodes (50): langchain_message(), prompt_template(), Any, BaseMessage, Our message as a LangChain message object (never a `("role", "text")` tuple:…, What the template sends for `values`, in our message shape: the system text,…, The system message from a prompt's `{{name}}` text, then the history through a…, render_messages() (+42 more)

### Community 170 - "failed"
Cohesion: 0.19
Nodes (14): Slice 6: Feedback and scoring, failed(), labelled(), parametrize, run_decide_case(), test_an_injected_marker_in_the_decision_fails_the_case(), test_bad_flags_exit_with_the_valid_choices(), test_check_decision_compares_against_the_label() (+6 more)

### Community 171 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 172 - "Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)"
Cohesion: 0.15
Nodes (14): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+6 more)

### Community 173 - "test_llm_fixture.py"
Cohesion: 0.33
Nodes (9): _ask(), parametrize, The `llm` fixture (U3b1): the chat model the app gets serves every task,…, _streamed(), test_a_scripted_error_reaches_the_chat_model_caller_unchanged(), test_one_write_script_serves_blocking_and_streamed_calls_in_order(), test_the_chat_model_routes_by_system_prompt(), test_the_summary_goes_to_its_own_chat_fake() (+1 more)

### Community 174 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.12
Nodes (15): 2. Open work on 8a (yours, in this order), Testing Strategy, Baseline Failures, Architecture & Design, Goals (standing in for the spec), Implementation Plan: Split interviews_dependencies.py by responsibility, Overview, Project Rules Applied (+7 more)

### Community 175 - "test_prompt_sync.py"
Cohesion: 0.22
Nodes (15): parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing(), test_check_exits_non_zero_on_edited_text_naming_route_and_version_and_writes_nothing(), test_check_reports_a_routed_version_that_was_never_pushed(), test_check_reports_nothing_after_a_seed_and_writes_nothing() (+7 more)

### Community 176 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 177 - "require_permissions"
Cohesion: 0.04
Nodes (65): ErrorResponse, ForbiddenError, BaseModel, get_current_user(), Depends, Route guard: the caller's DB role must be one of `roles`. Use for coarse gates…, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions() (+57 more)

### Community 178 - "Feature: Start an Interview (backend)"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: Start an Interview (backend), Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 179 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): 13. Phase 2 real runs (yours), Baseline Failures, Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions (+6 more)

### Community 180 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 181 - "Feature: Interview History List (backend)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal, Non-Functional (+6 more)

### Community 182 - "extract_profile"
Cohesion: 0.07
Nodes (27): The job-description summary replaces the original on every later call, so it…, validate_summary(), Condense a long job description once, so later calls send less…, extract_profile(), Extraction, ChatModel, NamedTuple, Raises ExtractionFailedError, or EmptyProfileError when a valid reply holds no… (+19 more)

### Community 183 - "_Flaky"
Cohesion: 0.16
Nodes (11): _Flaky, Any, BaseChatModel, BaseMessage, ChatGenerationChunk, ChatResult, Fails its first `failures` calls; `fail_after_first_chunk` makes a stream fail…, test_a_human_message_list_is_accepted_as_model_input() (+3 more)

### Community 184 - "raise_for_status"
Cohesion: 0.20
Nodes (11): One POST that never waits past the total budget; a non-2xx or failed request…, parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is…, parametrize, test_a_rejected_request_is_not_retried_whatever_the_header_says(), test_a_transient_error_carries_the_wait_the_vendor_asked_for() (+3 more)

### Community 185 - "hint_for"
Cohesion: 0.15
Nodes (13): The code's verdict on one reply, as a Langfuse `guardrail` right after the…, hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, 4. How it works, Deviations from Plan, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the… (+5 more)

### Community 186 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.29
Nodes (10): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds(), test_a_write_retry_is_skipped_below_the_retry_minimum() (+2 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - ".speech"
Cohesion: 0.22
Nodes (10): BaseModel, Every speech setting in one read-only group, so the speech factories depend on…, Speech-to-text (voice answers)., Text-to-speech (the interviewer's voice)., The speech vendor's settings, grouped (see `Settings.speech`). One key and base…, _SpeechPart, SpeechSettings, SttSettings (+2 more)

### Community 190 - "Feature: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.18
Nodes (10): Blockers, Constraints, Feature: Layered Modules (route -> controller -> service -> repository), Goal, Non-Functional, Out of Scope, Problem, Requirements (+2 more)

### Community 191 - "parametrize"
Cohesion: 0.18
Nodes (11): parametrize, test_a_listed_provider_needs_its_key_model_and_url(), test_an_empty_or_blank_provider_list_refuses_to_start(), test_an_invalid_prompt_source_refuses_to_start(), test_blank_removed_settings_are_tolerated(), test_embedding_limits_must_be_positive(), test_prompt_source_accepts_the_three_sources(), test_prompt_timings_must_be_positive() (+3 more)

### Community 193 - "InterviewMessage"
Cohesion: 0.04
Nodes (74): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin, Base (+66 more)

### Community 203 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.36
Nodes (9): Baseline Failures, Baseline Failures, Testing Strategy, Baseline Failures, Testing Strategy, Baseline Failures, result(), test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only() (+1 more)

### Community 207 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues (+8 more)

### Community 211 - "KnowledgeRepository"
Cohesion: 0.08
Nodes (39): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, KnowledgeRepository, Session, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, _embed(), ingest_corpus() (+31 more)

### Community 212 - "RateLimiter"
Cohesion: 0.11
Nodes (21): RateLimiter, Count one request for `key`: None when allowed, else whole seconds until its…, get_speech_limiter(), Tests swap in a fresh limiter so counts never leak between them., get_resume_limiter(), limit_resume_uploads(), ProfileUser, Tests swap in a fresh limiter so counts never leak between them. (+13 more)

### Community 220 - "LLMError"
Cohesion: 0.07
Nodes (64): log_switch(), Logger, One event per hand-over: provider names and the error class only, never text., _from_status(), _google_error(), _mapped(), BaseException, Map what the LangChain/Gemini call layer raises to our LLMError types (spec… (+56 more)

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

### Community 234 - "Learn: Calling an LLM safely (Slice 1, interviewer reaction)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Calling an LLM safely (Slice 1, interviewer reaction)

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
Cohesion: 0.13
Nodes (14): 9 -> 10. Stop: user-run comparison evals, Check results, Completed Steps, Current Step, Debug Log, Implementation: U3a LangChain foundation + first chains, Known Issues, Links (+6 more)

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
Cohesion: 0.04
Nodes (121): InterviewerUnavailableError, QuestionNotCurrentError, Every LLM provider failed (or the reply was unusable) before a question could…, Decision, apply_limits(), _decision_label(), fail_undecided(), plan_write() (+113 more)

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

### Community 249 - "Learn: Knowledge-base RAG for the question writer (Slice 8a)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Knowledge-base RAG for the question writer (Slice 8a)

### Community 250 - "_DeepgramAdapter"
Cohesion: 0.33
Nodes (3): _DeepgramAdapter, What both Deepgram adapters share: one authenticated client, the retry policy…, AsyncBaseTransport

### Community 251 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 252 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+6 more)

### Community 253 - "test_tracing_lifespan.py"
Cohesion: 0.33
Nodes (5): The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 255 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (17): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+9 more)

### Community 257 - "test_generation_eval.py"
Cohesion: 0.09
Nodes (45): Read your filled-in sheet, print how often each arm ranked first, then post…, run_ranking(), Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview Feedback and Scoring (Slice 6), Functional (+37 more)

### Community 258 - "Role"
Cohesion: 0.21
Nodes (19): Role, _appears(), ground_profile(), keep(), _normalized(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, The profile with every short item the source text does not contain dropped, and… (+11 more)

### Community 259 - "WindowLedger"
Cohesion: 0.06
Nodes (39): FullHistory, A main-question write that carries the interview's own data: reference notes…, WindowLedger, WithInterviewData, The labelled text the write call is asked for (the parser reads it back…, build_messages(), The user message (the system prompt is a template), the fenced text, and…, 6. Try it yourself (+31 more)

### Community 260 - "Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 261 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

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
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 266 - "tests/conftest.py"
Cohesion: 0.04
Nodes (82): alias, AnswerControllerDep, answer_question(), answer_question_stream(), generate_feedback(), get_feedback(), get_interview(), get_transcript() (+74 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "errors.py"
Cohesion: 0.03
Nodes (94): attempt(), attempt(), _parse(), Response, T, The first channel's best transcript (blank for silence) and the reported audio…, Protocol, SpeechSynthesizer (+86 more)

### Community 270 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+2 more)

### Community 271 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional (+6 more)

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

### Community 290 - "FakeProvider"
Cohesion: 0.21
Nodes (14): 9. Still open, Reply, hints_of(), mentions(), The hints on one case's result in Langfuse., test_a_cut_off_reply_hints_at_max_tokens_before_quality(), test_a_passing_case_has_no_hints(), test_a_provider_error_hints_that_it_is_not_a_quality_problem() (+6 more)

### Community 291 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 292 - "interviewer_v4.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 293 - "QuestionCategory"
Cohesion: 0.10
Nodes (36): LevelGroup, QuestionCategory, Reactions are warmer for people early in their career and briefer for…, model_validator, Self, One criterion of the feedback rubric: what it asks, an anchor per score, and…, RubricCriterion, pick_reaction() (+28 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "app_logs"
Cohesion: 0.04
Nodes (43): current_request_id(), _formatter(), _json(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging() (+35 more)

### Community 296 - "Implementation Plan: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Learning Log (`learnings.md`), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.06
Nodes (28): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+20 more)

### Community 298 - "interview_report.py"
Cohesion: 0.15
Nodes (19): html_target(), main(), Path, Session, UUID, Print the cost, effectiveness and efficiency of the interviewer. Numbers and…, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order. (+11 more)

### Community 299 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.17
Nodes (11): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+3 more)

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
Cohesion: 0.13
Nodes (14): AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, Progress, Slices in detail, The rules for this path, U0: Baselines, U1: structlog (+6 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.14
Nodes (13): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+5 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "types.py"
Cohesion: 0.18
Nodes (8): downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, portable_vector(), Column types shared by every module., A fixed-size vector column: pgvector's `vector(size)` on Postgres, a JSON list…, pgvector_sqlalchemy, sqlalchemy_types, TypeEngine

### Community 309 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.20
Nodes (9): Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Interview Feedback and Scoring (Slice 6) (+7 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "pytest"
Cohesion: 0.15
Nodes (10): pytest, parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions(), parametrize, stored_session(), test_a_long_job_description_is_summarised_once_and_used_in_every_call(), test_a_short_or_missing_job_description_makes_no_extra_call() (+2 more)

### Community 315 - "FakeLangfuse"
Cohesion: 0.06
Nodes (29): 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+21 more)

### Community 316 - "Tracer"
Cohesion: 0.05
Nodes (34): Send what is still buffered, then stop the background exporter. Called once at…, Tracer, ChatModel, The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_that_never_reached_the_model_still_records_its_failure(), test_a_call_with_a_prompt_link_links_its_generation_to_the_prompt() (+26 more)

### Community 317 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.20
Nodes (9): Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 318 - "test_eval_runs.py"
Cohesion: 0.05
Nodes (58): ExperimentRun, NamedTuple, What a recorded experiment run left behind: its name and link, and the trace of…, _evaluation(), git_commit(), notes_fingerprint(), pacer(), Any (+50 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)"
Cohesion: 0.29
Nodes (6): 1. Where 8a stands, 3. Commands, 4. Environment gotchas, 5. Test baseline to compare against, 7. Reference material, Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)

### Community 322 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 325 - "async_attempt"
Cohesion: 0.40
Nodes (6): _run(), async_attempt(), attempt(), async_attempt(), go(), async_attempt()

### Community 326 - "build_chat_model"
Cohesion: 0.18
Nodes (20): ChatChain, Ordered `(provider name, chat model)` pairs; the first is the primary., build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in…, ProviderConfig, One listed provider, resolved from its vendor block., langchain_google_genai, primary() (+12 more)

### Community 327 - "test_feedback_endpoint.py"
Cohesion: 0.13
Nodes (24): 8. Check your understanding, fresh_limiter(), happy(), owner(), fixture, POST and GET /api/v1/interviews/{id}/feedback: the end-to-end seam for the…, Fake wall clock for the claim token and the stale takeover., recording() (+16 more)

### Community 328 - "llm"
Cohesion: 0.07
Nodes (35): Blockers, Constraints, Feature: U3b1 Interview calls on LangChain, Functional, Goal, Non-Functional, Out of Scope, Requirements (+27 more)

### Community 329 - "test_deepgram_aura_live.py"
Cohesion: 0.40
Nodes (5): anyio_backend(), _lines(), fixture, Opt-in: real calls to Deepgram Aura text-to-speech (interview-room Phase 0…, test_aura_speaks_each_kind_of_line_in_the_configured_format()

### Community 330 - "StreamedTurn"
Cohesion: 0.33
Nodes (4): NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, StreamedTurn

### Community 331 - "test_keyterms.py"
Cohesion: 0.47
Nodes (5): parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text()

### Community 332 - "profile_extract_v1.md"
Cohesion: 0.40
Nodes (4): Constraints, Input, Role, Task

### Community 333 - "_ClosingStreamClient"
Cohesion: 0.40
Nodes (3): _ClosingStreamClient, chunks(), The Gemini SDK's async client, streaming slowly and recording when its stream…

### Community 334 - "U0 baselines"
Cohesion: 0.25
Nodes (7): Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines

### Community 335 - "test_user_ids.py"
Cohesion: 0.70
Nodes (4): test_me_returns_the_uuid7_id(), test_registered_user_gets_a_uuid7_id(), test_users_list_ids_are_uuid7_in_creation_order(), _uuid7()

### Community 336 - "test_speech_contracts.py"
Cohesion: 0.20
Nodes (13): anyio_backend(), _aura(), _deepgram(), _no_wait(), fixture, Response, One contract per speech protocol, run against the fake AND the real adapter (on…, synthesizers() (+5 more)

### Community 337 - "Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Eval log, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)

### Community 338 - "ProviderChatModel"
Cohesion: 0.16
Nodes (13): Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, _message(), ProviderChatModel, AIMessage (+5 more)

### Community 339 - "Slices in detail"
Cohesion: 0.09
Nodes (21): AI Engineering Learning Path (Cuewise), Build order: "Chat with the interviewer", Build order: scoring, retrieval and tools, How to make it stick, Later stages (after the core is solid), `learnings.md` template (tutorial style), Progress, Slice 10: Provider fallback chain (+13 more)

### Community 341 - "GoogleEmbedder"
Cohesion: 0.04
Nodes (61): Embedder, EmbeddingResult, BaseModel, Protocol, GoogleEmbedder, Any, BaseTransport, Response (+53 more)

### Community 342 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 344 - "safe_fetch.py"
Cohesion: 0.08
Nodes (19): _decode(), FetchError, is_public_address(), BaseTransport, Exception, Fetch a web page whose address a user chose, without letting that user reach…, Header charset, else a <meta> charset, else UTF-8; never raises (bad bytes…, True only for a globally routable unicast address. (+11 more)

### Community 345 - "test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction"
Cohesion: 0.50
Nodes (3): anyio, parametrize, test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction()

### Community 347 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 348 - "profile_service.py"
Cohesion: 0.07
Nodes (33): ProfileExtractionFailedError, ProfileNotFoundError, Over the byte, page or unzipped-size limit of a résumé upload., Not a PDF or a Word document by its content (the file name is never trusted)., Encrypted, corrupt, scanned, too little text, or no usable profile in it., The model gave no valid profile after the retry, timed out, or the provider…, ResumeTooLargeError, ResumeUnreadableError (+25 more)

### Community 354 - "fixture"
Cohesion: 0.25
Nodes (8): no_embedding_env(), no_langfuse_env(), no_llm_env(), no_prompt_env(), no_stt_env(), fixture, Settings built from a clean environment, so a developer's real key never leaks…, Settings without a developer's real Deepgram key or transcription limits.

### Community 357 - "check_layers"
Cohesion: 0.33
Nodes (6): Blockers & Resolutions, Known Issues, check_layers(), Every layer-rule violation in `files` (repo-relative path -> source), as…, test_clean_layer_imports_have_no_violations(), _violation()

### Community 359 - "experiments"
Cohesion: 0.50
Nodes (4): case(), experiments(), fixture, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…

## Knowledge Gaps
- **1225 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1220 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2924 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **51 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `test_generation_eval.py`, `Settings`, `User`, `interviews_constants.py`, `test_summary_evals.py`, `errors.py`, `Feature: Langfuse experiments for the interviews evals`, `test_profile_extract.py`, `test_feedback_evals.py`, `test_feedback_turn.py`, `LLMResult`, `complete_chat`, `build_tracer`, `FakeChatModel`, `run_generation`, `QuestionCategory`, `test_profile_evals.py`, `provider.py`, `ChatMessage`, `get_chat_model`, `test_chat_stream.py`, `test_prompt_sync.py`, `hint_for`, `interviews_rag_evals.py`, `FakeLangfuse`, `test_tracing_routes.py`, `test_eval_runs.py`, `prompt_sync.py`, `Deadline`, `build_chat_model`, `test_feedback_endpoint.py`, `test_evals.py`, `interviews_evals.py`, `KnowledgeRepository`, `GoogleEmbedder`, `RetryPolicy`, `decision`, `InterviewQuestion`, `test_prompt_store.py`, `interviews_feedback_evals.py`, `LLMError`, `PromptStore`, `CandidateProfile`, `Implementation: Langfuse Tracing`, `experiments`, `interviews_retrieval_service.py`, `interviews_answer_service.py`, `test_decide.py`, `test_write.py`, `test_tracing_lifespan.py`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Why does `LLMError` connect `LLMError` to `Settings`, `Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)`, `interviews_constants.py`, `errors.py`, `test_deepgram.py`, `test_profile_extract.py`, `LLMResult`, `complete_chat`, `FakeChatModel`, `FakeProvider`, `FakeSynthesizer`, `provider.py`, `Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)`, `get_chat_model`, `test_chat_stream.py`, `Interviewer`, `extract_profile`, `interviews_rag_evals.py`, `FakeEmbedder`, `.acall`, `llm`, `test_speech_contracts.py`, `interviews_evals.py`, `KnowledgeRepository`, `stream_chat`, `GoogleEmbedder`, `RetryPolicy`, `InterviewQuestion`, `interviews_feedback_evals.py`, `LLMServerError`, `FakeTranscriber`, `test_stream_turn.py`, `interviews_retrieval_service.py`, `Feature: Langfuse Tracing`, `interviews_answer_service.py`, `Cuewise BE — Project Instructions`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Why does `ContextManager` connect `ContextManager` to `WindowLedger`, `User`, `interviews_constants.py`, `errors.py`, `test_profile_extract.py`, `test_reference_note_context.py`, `follow_up`, `interview`, `test_context_strategies.py`, `LLMResult`, `interviews_context.py`, `QuestionCategory`, `provider.py`, `Implementation Plan: U4 Prompt Registry`, `failed`, `ChatMessage`, `get_chat_model`, `require_permissions`, `Interviewer`, `Implementation Plan: Interview Feedback and Scoring (Slice 6)`, `interviews_rag_evals.py`, `InterviewMessage`, `Deadline`, `test_feedback_endpoint.py`, `test_evals.py`, `interviews_evals.py`, `stream_chat`, `interviews_feedback_evals.py`, `interviews_answer_service.py`, `test_feedback_context.py`, `test_profile_context.py`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **Are the 55 inferred relationships involving `Tracer` (e.g. with `ChatTrace` and `TracerHandle`) actually correct?**
  _`Tracer` has 55 INFERRED edges - model-reasoned connections that need verification._
- **Are the 27 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `2. What it is`) actually correct?**
  _`FakeChatModel` has 27 INFERRED edges - model-reasoned connections that need verification._
- **Are the 98 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_from_status()`) actually correct?**
  _`LLMError` has 98 INFERRED edges - model-reasoned connections that need verification._
- **Are the 54 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 54 INFERRED edges - model-reasoned connections that need verification._
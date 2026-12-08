# Graph Report - cuewise-be  (2026-12-07)

## Corpus Check
- 679 files · ~683,102 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 15 file(s) not represented in the graph (top: .jsonl 5, (none) 4, .log 2)

## Summary
- 9406 nodes · 26082 edges · 432 communities (363 shown, 69 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 5266 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7a30f271`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- FakeEmbedder
- test_interview_report.py
- errors.py
- summarize_job_description
- interviews_answer_service.py
- test_job_url_utils.py
- pytest
- test_summary_evals.py
- test_settings_base.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- build_context_manager
- test_deepgram.py
- Settings
- get_logger
- test_safe_fetch.py
- interviews_constants.py
- Implementation: Prompt Registry
- cuewise-be
- PageParams
- 5. What can go wrong
- test_feedback_endpoint.py
- EmbeddingKind
- test_feedback_contract.py
- interviews_evals.py
- test_reference_note_context.py
- Feature: Context Management for the Interview LLM Calls
- test_chat.py
- interviews_rag_evals.py
- interviews_retrieval_service.py
- test_profile_eval_metrics.py
- run_retrieval
- interviews_knowledge_utils.py
- decode_token
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_chat_contract.py
- Blind ranking
- llm
- test_transcribe.py
- test_config.py
- profile_service.py
- test_stream_answer.py
- DeepgramTranscriber
- test_context_strategies.py
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- .latency_ms
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- test_ranking_verdict.py
- test_feedback_turn.py
- test_tracing_routes.py
- auth_header
- Rules
- prompts_sync.py
- test_feedback_context.py
- test_retrieval_service.py
- test_generation_eval.py
- test_profile_routes.py
- test_retrieval_case_set.py
- interviews_job_url_service.py
- ErrorResponse
- InterviewerInputs
- FakeChatModel
- LiveKitAgentDispatcher
- test_live_token.py
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- AuthService
- scrub_contacts
- Langfuse
- interviews_report_render.py
- Implementation Plan: U8b2a — The agent runs a saved interview
- Tracer
- Implementation: U5n — Make the notes help
- build_live_stt
- AuthController
- CandidateProfile
- lifespan
- test_agent_call.py
- FakeProvider
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- Cuewise BE — Project Instructions
- done
- Langfuse Observability
- QuestionTurn
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- load_registry
- InterviewCall
- Step 2: Event contract
- typing
- test_tracing.py
- Feature: U8b2a — The agent runs a saved interview
- exception_handlers.py
- run_decide
- test_feedback_evals.py
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- upload_resume
- json
- Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)
- Langfuse
- tests/conftest.py
- ReferenceNote
- Any
- The fundamentals
- Langfuse Implementation Notes
- test_stream_turn.py
- Implementation Steps
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- Role
- Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- ._next
- Langfuse Dataset Construction
- Langfuse v4 project migration
- How to evaluate an AI feature: from the command to the fix
- FollowUpAction
- Judge Calibration
- profile_resume_utils.py
- profile_reply.py
- Blind ranking
- setup_logging
- Prompt Engineering
- Implementation: Split interviews_dependencies.py by responsibility
- Langfuse Implementation Notes
- Learn: Splitting the interviews dependency wiring
- app_logs
- check_prompts
- InterviewsRepository
- Langfuse v4 project migration
- Judge Calibration
- Slices in detail
- Langfuse CI/CD
- Prompt Engineering
- Implementation: Résumé-aware interview (Slice 8d)
- Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: Agentic Workflow v2
- Implementation: U8a — LiveKit spike
- test_start_reference_notes.py
- Learn: LangChain as the call layer, one task at a time (U3a)
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- Implementation: U2 — One tenacity retry policy for the AI call layer
- test_live_turn_service.py
- Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- GoogleEmbedder
- test_answer_with_profile.py
- fakes_chat.py
- audio_container
- Implementation: LLM as the Interviewer (it asks the questions)
- Implementation Plan: U8f — Live call screen
- test_start_with_profile.py
- topic_order_verdicts
- test_prompt_sync.py
- AiSettings
- Implementation: U1 structlog (structured JSON logs)
- Implementation Plan: Interview Room (backend)
- Blind ranking
- Implementation Plan: U8b1 — Live token route
- parse_profile_reply
- Implementation: Follow-up Questions (decide / write split)
- Implementation: Langfuse experiments for the interviews evals
- hint_for
- U3b1 stage 4 (feedback on LangChain, structured score) vs. the baseline
- WithInterviewData
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- test_reaction_pick.py
- test_realtime_livekit.py
- Feature: Interview History List (backend)
- test_turn_budget.py
- Platform and DevOps practice
- LLMResult
- Implementation: Context Management for the Interview LLM Calls
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- users_utils.py
- test_reply_contract.py
- test_write.py
- test_list_users.py
- Implementation: U5d — Focus the questions
- test_decide.py
- Feature: U3b1 Interview calls on LangChain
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
- Role
- Communication and priorities
- Engineering habits
- Senior judgement
- Implementation: U3a LangChain foundation + first chains
- Design fundamentals
- DevOps fundamentals
- Test strategy and quality leadership
- Quality assurance basics
- Writing a knowledge-base note (guide)
- KnowledgeRepository
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Feature: U1 structlog (structured JSON logs)
- User
- Feature: U5n — Make the notes help
- Learn: a ticket into one LiveKit room (U8b1 live token route)
- note_parsing.py
- test_env_contract.py
- test_layers.py
- Feature: Job URL (Slice 8b)
- test_job_description_summary.py
- test_log_context.py
- prompt_registry
- Implementation: AI module restructure
- Implementation: U8b1 — Live token route
- feedback_score_v1.md
- Learn: Adding interview roles (designer, qa, devops)
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- uuid
- TranscriptionResult
- Implementation: U4 Prompt Registry
- Implementation: Start an Interview (backend)
- test_ai_config.py
- Learn: Agentic workflow patterns (reflection, tool use, bounded autonomy)
- Implementation Plan: Agentic Workflow v2
- interviewer_v2.md
- interviewer_v3.md
- Blind ranking
- Langfuse Observability
- interviewer_v4.md
- test_get_interview.py
- interviewer_v5.md
- U2 (tenacity) vs. the U0 baseline
- ._generate
- Implementation Plan: U4 Prompt Registry
- main
- RecordingClient
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- Implementation: Three New Interview Roles (designer, qa, devops)
- test_deepgram_aura_live.py
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- test_turn_unavailable.py
- interviewer_v7_json.md
- EmptyProfileError
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- build_usage_report
- Feature: U5d — Focus the questions
- _parse
- test_eval_runs.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- Implementation Plan: Context Management for the Interview LLM Calls
- Feature: Langfuse experiments for the interviews evals
- Feature: LLM as the Interviewer (it asks the questions)
- ._ordered
- Implementation: U3b1 Interview calls on LangChain
- Setup complete-behavioral-junior+resume
- Learnings: U5n — Make the notes help
- Setup long-job-description-frontend-junior
- SlowFake
- .record_turn
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- FakeSynthesizer
- Implementation Plan: Job URL (Slice 8b)
- Implementation Plan: U5d — Focus the questions
- Setup neither-devops-mid
- Setup notes-designer-mid
- Implementation: U8b2a — The agent runs a saved interview
- RetryPolicy
- test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction
- Clock
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- Feature: AI module restructure (`app/ai/` by capability)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- Setup strong-backend-mid
- interviews_retrieve.py
- _aura
- Slices in detail
- PromptRegistry
- LLMError
- interviews/conftest.py
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- test_answer_interview.py
- interviewer_v10.md
- interviewer_v9.md
- LLMRequestError
- ._covers_every_criterion
- Implementation Steps
- url
- U5n: notes per input case vs the notes-on baseline
- .__init__
- Learn: the live call screen (U8f)
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- .__init__
- U5d: topic order per input case vs U5n's shipped prompts
- .insert_feedback
- Implementation Plan: UUID primary keys
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- Learn: the interviewer agent that runs a saved interview (U8b2a)
- SafeFetcher
- ._provider_call
- Learn: Layered architecture (route -> controller -> service -> repository)
- prompt_template
- test_context_controller.py
- interviews_feedback_controller.py
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- Implementation Steps
- interviewer_v13_json.md
- Langfuse CI/CD
- Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)
- asyncio
- Implementation Plan: Follow-up Questions (decide / write split)
- interviews_agent_main.py
- test_knowledge_ingest_cli.py
- get_current_user
- ProfileService
- profile_evals.py
- _Stt
- build_embedder
- LLMTimeoutError
- ChatMessage
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- test_me.py
- Langfuse Prompt Migration
- test_llm_fixture.py
- test_rag_evals.py
- test_keyterms.py
- test_request_context.py
- experiments
- livekit_protocol_room
- _Usage
- lf

## God Nodes (most connected - your core abstractions)
1. `Tracer` - 190 edges
2. `FakeChatModel` - 185 edges
3. `FakeProvider` - 149 edges
4. `User` - 143 edges
5. `LLMError` - 142 edges
6. `JobRole` - 140 edges
7. `LLMResult` - 125 edges
8. `Level` - 119 edges
9. `LLMServerError` - 106 edges
10. `InterviewsRepository` - 101 edges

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

## Communities (432 total, 69 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.09
Nodes (42): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, chunks(), _Flaky, _gemini(), Any (+34 more)

### Community 1 - "LLMServerError"
Cohesion: 0.13
Nodes (44): anyio_lowlevel, LLMServerError, 5xx or a dropped connection: the provider's side failed., 5. What can go wrong, anyio_backend(), Clock, fields(), make_policy() (+36 more)

### Community 2 - "FakeEmbedder"
Cohesion: 0.10
Nodes (47): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, FakeEmbedder, Deterministic vectors (seeded by each text), or scripted ones per text so a…, ProviderChatModel, `route` is one provider, or a function from the call's system prompt to the…, AlignedEmbedder, notes_of() (+39 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.10
Nodes (65): analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http(), emit_start(), html_for() (+57 more)

### Community 4 - "errors.py"
Cohesion: 0.05
Nodes (66): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+58 more)

### Community 5 - "summarize_job_description"
Cohesion: 0.16
Nodes (20): ChatModel, NamedTuple, What one summary call gave: the usable summary (None when it can't replace the…, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), SummaryOutcome, Deviations from Plan, llm_lines() (+12 more)

### Community 6 - "interviews_answer_service.py"
Cohesion: 0.04
Nodes (108): InterviewerUnavailableError, QuestionNotCurrentError, Every LLM provider failed (or the reply was unusable) before a question could…, current_request_id(), log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent (+100 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.07
Nodes (60): _job_url(), Shape only: http(s), a host, a valid port, no credentials. Whether the address…, extract_job_text(), _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), job_term_hits() (+52 more)

### Community 8 - "pytest"
Cohesion: 0.11
Nodes (29): ProviderConfig, One listed provider, resolved from its vendor settings., ChatChain, Ordered `(provider name, chat model)` pairs; the first is the primary., build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in…, Architecture & Design, langchain_google_genai (+21 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (50): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+42 more)

### Community 10 - "test_settings_base.py"
Cohesion: 0.06
Nodes (58): LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., check_env_file(), env_names(), load_subgroups(), Any (+50 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (36): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+28 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "build_context_manager"
Cohesion: 0.09
Nodes (31): PromptStore, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built…, Exactly this registry version's repo file (an eval's `--prompt`, or a test),…, Fetch every served route's label once. A failure or an unmatched text leaves…, repo_prompt_store(), ResolvedPrompt, build_context_manager() (+23 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.10
Nodes (42): Review, anyio_backend(), audio(), listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+34 more)

### Community 16 - "Settings"
Cohesion: 0.05
Nodes (38): App, database and auth settings. Every other group lives with its owner: the AI…, Settings, 1. Why it exists, Affected Files & Patterns, Approaches Considered, Implementation Plan: Settings refactor (grouped, owned by their users), Implementation Steps, Overview (+30 more)

### Community 17 - "get_logger"
Cohesion: 0.09
Nodes (41): bind_log_context(), get_logger(), Logger, Adds fields to every later log line of the current request (or, outside a…, log_retrieval(), Which reference notes an interview got at start: mode, count, scores, how many…, 5. What can go wrong, parametrize (+33 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (42): FetchedPage, Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request (+34 more)

### Community 19 - "interviews_constants.py"
Cohesion: 0.04
Nodes (144): ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, End-of-interview feedback: what the score and write calls must return, and the…, FeedbackWriteInputs, What the interview LLM calls send: the tasks and strategies registered with the…, Plain values for the write call: the stored scores and evidence, never the…, interviewer_inputs(), llm_question() (+136 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 26 - "PageParams"
Cohesion: 0.09
Nodes (31): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, InterviewListOut (+23 more)

### Community 27 - "5. What can go wrong"
Cohesion: 0.12
Nodes (20): 5. What can go wrong, fastapi_testclient, in_temp_dir(), fixture, MonkeyPatch, parametrize, Path, Server startup refuses an unknown or misspelled key in `.env`, naming it (spec… (+12 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.14
Nodes (50): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, 5. What can go wrong, happy(), interview(), post() (+42 more)

### Community 29 - "EmbeddingKind"
Cohesion: 0.13
Nodes (30): EmbeddingKind, EmbeddingSizeError, StrEnum, A vector of another length than configured. Vectors of different sizes can't be…, langchain_core_embeddings, Clock, make_embedder(), _make() (+22 more)

### Community 30 - "test_feedback_contract.py"
Cohesion: 0.05
Nodes (81): assess_evidence(), compute_overall(), FeedbackThread, _has_markup(), _normalized(), parse_score_reply(), BaseModel, _question_score() (+73 more)

### Community 31 - "interviews_evals.py"
Cohesion: 0.06
Nodes (81): anyio_from_thread, pacer(), wait(), Local time, as the Langfuse list shows the run's start: the name and the…, `wait()` sleeps `pause` seconds on every call but the first. Called before each…, run_stamp(), _action_and_gap(), _add_usage() (+73 more)

### Community 32 - "test_reference_note_context.py"
Cohesion: 0.09
Nodes (49): ContextReport, estimate_tokens(), _log(), NamedTuple, Task, WindowLedger, test_over_the_limit_drops_ledger_entries_first_then_window_turns_never_the_latest(), manager() (+41 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "test_chat.py"
Cohesion: 0.11
Nodes (37): NamedTuple, A structured call's outcome: the parsed object, or None with `error` saying why…, Structured, 5. What can go wrong, call(), _fake(), BaseModel, RetryInfo (+29 more)

### Community 35 - "interviews_rag_evals.py"
Cohesion: 0.05
Nodes (81): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, _arm_pins(), ArmInterview, _check_verdict(), generation_item(), generation_run_scores(), _generation_scores() (+73 more)

### Community 36 - "interviews_retrieval_service.py"
Cohesion: 0.08
Nodes (40): Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip, EligibleChunk, NamedTuple, The notes stored for this interview at start, rank order; none for interviews…, _degrade_reason() (+32 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.07
Nodes (56): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+48 more)

### Community 38 - "run_retrieval"
Cohesion: 0.07
Nodes (57): Each active note's roles and levels, by note key: who can be given it (the eval…, distractor_outranks(), ExtraSetup, load_gaps(), load_postings(), Posting, _posting_case(), posting_cases() (+49 more)

### Community 39 - "interviews_knowledge_utils.py"
Cohesion: 0.05
Nodes (70): invoke(), NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, _hash(), _listed() (+62 more)

### Community 40 - "decode_token"
Cohesion: 0.12
Nodes (30): InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, create_token(), decode_token(), Any (+22 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (16): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues (+8 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_chat_contract.py"
Cohesion: 0.11
Nodes (30): Build, StreamOutcome, _collect(), _fake_stream(), _gemini(), _gemini_stream(), Profile, AIMessageChunk (+22 more)

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "llm"
Cohesion: 0.03
Nodes (109): log_switch(), Logger, One event per hand-over: provider names and the error class only, never text., complete_chat(), complete_structured(), Any, ChatModel, Runnable (+101 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.08
Nodes (30): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links (+22 more)

### Community 48 - "profile_service.py"
Cohesion: 0.08
Nodes (64): The résumé upload, in separate steps: read -> scrub -> extract (LLM) -> parse…, _content(), _escape(), _fill(), Image, make_docx(), make_pdf(), plain_zip() (+56 more)

### Community 49 - "test_stream_answer.py"
Cohesion: 0.09
Nodes (35): get_service(), build_live_turn_service(), open_unit(), ChatModel, Builds the live turn service for the agent worker, with no FastAPI request…, LiveUnit, NamedTuple, Random (+27 more)

### Community 50 - "DeepgramTranscriber"
Cohesion: 0.11
Nodes (34): _google_chat_model(), BaseChatModel, _DeepgramAdapter, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer(), build_transcriber(), Speech-to-text for voice answers; None without a key. Never traced: audio and…, Text-to-speech for the interviewer's voice; None without a key (the interview… (+26 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.17
Nodes (37): 5. What can go wrong, decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap() (+29 more)

### Community 52 - "Implementation Plan: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 53 - ".latency_ms"
Cohesion: 0.11
Nodes (16): _Call, _OutOfTime, BaseException, T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync…, Log why a stamped error ends the call. Public for the stream, whose failure…, The state of one call (its start, budget, attempt count and event label). Built…, Stop when the coming wait would end at or past the call's budget. tenacity runs… (+8 more)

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
Nodes (57): group_requests(), The events of each request, oldest request first (the id is on every line of…, analyze_interview(), analyze_rollup(), _answer_growth(), _avg(), Bundle, _call_table() (+49 more)

### Community 58 - "test_ranking_verdict.py"
Cohesion: 0.12
Nodes (39): group_verdicts(), GroupVariety, _print_group_verdicts(), ranking_verdict(), RankingReport, A U5n sheet: the verdict and topic variety of each input case, from the run's…, Do the notes help? Shown only when the notes arm (C) was ranked first in…, A group's topic variety: per arm, the mean over its setups of the distinct… (+31 more)

### Community 59 - "test_feedback_turn.py"
Cohesion: 0.16
Nodes (22): Clock, generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, score(), score_inputs(), score_json(), SlowFirstCall (+14 more)

### Community 60 - "test_tracing_routes.py"
Cohesion: 0.14
Nodes (4): fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, traces()

### Community 61 - "auth_header"
Cohesion: 0.09
Nodes (22): auth_header(), _header(), Bearer header for a user; pass role to mint a token whose role claim differs…, answer(), _answer(), live_token(), _live_token(), POST a recording to the transcription endpoint; `audio=None` sends no file part… (+14 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.10
Nodes (28): PromptEntry, check(), main(), promote(), push(), Any, Exception, NamedTuple (+20 more)

### Community 64 - "test_feedback_context.py"
Cohesion: 0.22
Nodes (19): Evidence, NamedTuple, ThreadTurn, FeedbackScore, The score call: every thread whole, nothing droppable. Over its own limit it…, Step 4 of the feedback plan: what the score and write calls send, through the…, score_inputs(), scored() (+11 more)

### Community 65 - "test_retrieval_service.py"
Cohesion: 0.12
Nodes (44): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, NamedTuple, competencies(), embedder_for(), RetrievalService.retrieve with the candidate profile's query (resume-aware-… (+36 more)

### Community 66 - "test_generation_eval.py"
Cohesion: 0.08
Nodes (46): Read your filled-in sheet, print how often each arm ranked first, then post…, run_ranking(), Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview Feedback and Scoring (Slice 6), Functional (+38 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.16
Nodes (40): case_set_problems(), _label_problems(), What is wrong with the labelled set, one message each (empty = fine). With…, Every expected and distractor note exists and is eligible for the case's role…, 5. What can go wrong, NotePools, case(), cells() (+32 more)

### Community 69 - "interviews_job_url_service.py"
Cohesion: 0.11
Nodes (34): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError (+26 more)

### Community 70 - "ErrorResponse"
Cohesion: 0.04
Nodes (56): ErrorResponse, BaseModel, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied (+48 more)

### Community 71 - "InterviewerInputs"
Cohesion: 0.06
Nodes (80): ContextManager, ChatModel, UUID, The blocking write step: the interviewer writes the next question (or a follow-…, At most two attempts. Only a reply that came back but broke the contract is…, UUID, The streamed write step (interviewer_v5): the question is shown as it is…, `write` for interviewer_v5, streamed: question text as Deltas, then the Written… (+72 more)

### Community 72 - "FakeChatModel"
Cohesion: 0.09
Nodes (52): 5. What can go wrong, 6. Try it yourself, 5. What can go wrong, chain(), anyio, BaseModel, parametrize, The provider chain (U3c step 1): `complete_chat`, `complete_structured` and… (+44 more)

### Community 73 - "LiveKitAgentDispatcher"
Cohesion: 0.17
Nodes (15): build_agent_dispatcher(), build_room_token_issuer(), Room tokens for live voice; None unless the LiveKit URL, key and secret are all…, Sends the interviewer agent into a room on every join; None unless the LiveKit…, LiveKitAgentDispatcher, LiveKitTokenIssuer, Asks LiveKit to send the named agent into a room (explicit dispatch). A token's…, LiveKitAPI (+7 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.12
Nodes (16): 5. What can go wrong, test_a_signing_failure_is_the_realtime_error_without_the_library_text(), code(), fixture, POST /interviews/{id}/live-token: a short-lived LiveKit token for one…, An owner with a started backend interview: (owner, session_id)., started(), test_404_409_and_429_never_dispatch() (+8 more)

### Community 75 - "test_speech.py"
Cohesion: 0.10
Nodes (23): 5. What can go wrong, test_a_transcription_fills_every_result_field(), test_a_vendor_failure_is_an_llm_error_with_its_attempts(), answered(), assert_hidden(), code(), fixture, GET /interviews/{id}/questions/{qid}/speech and /messages/{mid}/speech: the… (+15 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "AuthService"
Cohesion: 0.09
Nodes (26): hash_password(), verify_password(), get_controller(), AuthRepository, UUID, AuthService, Registration, login, token checks and admin bootstrap. Returns the domain…, Create `email` as an admin, or promote it if it exists. Safe to run repeatedly. (+18 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.16
Nodes (18): _appears(), keep(), _normalized(), _phone_or_keep(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, The text with email addresses and phone numbers replaced by placeholders;…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, scrub_contacts() (+10 more)

### Community 79 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 80 - "interviews_report_render.py"
Cohesion: 0.14
Nodes (27): _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card(), _html_metric_row(), _html_table() (+19 more)

### Community 81 - "Implementation Plan: U8b2a — The agent runs a saved interview"
Cohesion: 0.12
Nodes (14): UUID, A user by id, for callers that already hold a verified id (the live agent: the…, ChatContext, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8b2a — The agent runs a saved interview, Overview (+6 more)

### Community 82 - "Tracer"
Cohesion: 0.06
Nodes (36): Send what is still buffered, then stop the background exporter. Called once at…, Tracer, ChatModel, Approaches Considered, Blockers & Resolutions, Implementation Plan: U3a LangChain foundation + first chains, Overview, Project Rules Applied (+28 more)

### Community 83 - "Implementation: U5n — Make the notes help"
Cohesion: 0.11
Nodes (17): What a ranker judges the questions against: the interview's setup, the full job…, sheet_context(), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan (+9 more)

### Community 84 - "build_live_stt"
Cohesion: 0.21
Nodes (13): build_live_stt(), build_live_tts(), The Deepgram plugins the live agent worker plugs into its LiveKit session:…, Streaming transcription for the call; None without a Deepgram key., The interviewer's voice for the call; None without a Deepgram key., livekit_plugins, STT, anyio (+5 more)

### Community 85 - "AuthController"
Cohesion: 0.22
Nodes (17): AuthController, Request -> service call, domain result -> response schema., login(), me(), post, register(), LoginIn, MeOut (+9 more)

### Community 86 - "CandidateProfile"
Cohesion: 0.08
Nodes (36): Over the byte, page or unzipped-size limit of a résumé upload., Not a PDF or a Word document by its content (the file name is never trusted)., ResumeTooLargeError, ResumeUnsupportedError, CandidateProfile, ExpectedProfile, _key(), BaseModel (+28 more)

### Community 87 - "lifespan"
Cohesion: 0.13
Nodes (14): lifespan(), FastAPI, build_messages(), The user message (the system prompt is a template), the fenced text, and…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works (+6 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.14
Nodes (33): 5. What can go wrong, Let every ready task run (a few loop turns), so a test sees the effect of the…, settle(), `InterviewCall`: the live agent's rules, with fake ports and a hand-advanced…, The candidate's text reaches the call `after` seconds after the last question…, Rig, test_a_blank_answer_submits_nothing_and_the_agent_keeps_listening(), test_a_long_answer_is_not_cut_while_the_candidate_is_still_speaking() (+25 more)

### Community 89 - "FakeProvider"
Cohesion: 0.06
Nodes (106): load_cases(), Path, 5. What can go wrong, Deviations from Plan, FakeProvider, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat() (+98 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.13
Nodes (32): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version. (+24 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 93 - "done"
Cohesion: 0.05
Nodes (41): done(), Slice 4: SSE streaming, Baseline Failures, Changes Made, Deviations from Plan, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions (+33 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "QuestionTurn"
Cohesion: 0.07
Nodes (34): Any, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, How many oldest entries may be dropped; everything else is required., StrategyOutput, The route's last good Langfuse text, else its routed repo version. Never does…, _counts(), FeedbackWrite, JobDescriptionSummary (+26 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.24
Nodes (20): active(), chunks(), corpus(), FailingOn, interview(), ingest_corpus: idempotent ingestion of the reference notes (knowledge-base-rag…, Fails on the n-th embed call (1-based), then works again., rows() (+12 more)

### Community 98 - "load_registry"
Cohesion: 0.14
Nodes (29): load_registry(), StrEnum, Status, _entry(), ok(), fixture, The JSON prompt registry: typed lookup and the guards that keep files, hashes,…, Write `<name>.md` files and a registry describing them; `overrides` patches… (+21 more)

### Community 99 - "InterviewCall"
Cohesion: 0.15
Nodes (13): InterviewCall, VoiceEvent, A final transcript of the candidate's speech. Speech that began before the…, While the candidate is speaking the silence timer waits, so a long answer is…, The candidate left: gathered speech is dropped; a turn already submitted is…, Speech (STT or TTS) stopped working., Say the fixed line if speech still works, then leave. Once only; the interview…, End the job, once. An agent left in the room after its session closed would… (+5 more)

### Community 100 - "Step 2: Event contract"
Cohesion: 0.14
Nodes (11): Affected Files & Patterns, Step 2: Event contract, parse_sse(), NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, Split a text/event-stream body into (event, data) pairs; returns them and the…, POST an answer to the streaming endpoint and read the whole stream (or the JSON… (+3 more)

### Community 101 - "typing"
Cohesion: 0.04
Nodes (76): anyio, anyio_to_thread, The embedding contract features code against, separate from the chat model. An…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, What every eval task moved onto Langfuse experiments shares (langfuse-…, as_chain(), BaseChatModel, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which… (+68 more)

### Community 102 - "test_tracing.py"
Cohesion: 0.05
Nodes (33): build_tracer(), On only when both keys are set. `environment` labels every trace: the caller…, contextvars, Ready to Implement, client(), experiment(), propagated(), fixture (+25 more)

### Community 103 - "Feature: U8b2a — The agent runs a saved interview"
Cohesion: 0.14
Nodes (12): Acceptance Criteria, Blockers, Constraints, Defaults chosen without asking (overrule at review), Feature: U8b2a — The agent runs a saved interview, Goal, Non-Functional, Out of Scope (+4 more)

### Community 104 - "exception_handlers.py"
Cohesion: 0.17
Nodes (24): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+16 more)

### Community 105 - "run_decide"
Cohesion: 0.19
Nodes (9): Clock, counting(), Fake time: only the retry waits move it, so the HTTP calls themselves are…, A transport handler that answers from `responses` in turn and counts the…, run_decide(), test_a_transport_error_stops_the_reply_loop(), test_both_layers_fully_used_never_exceed_the_worst_case(), test_the_chain_multiplies_the_worst_case_by_the_provider_count_and_no_more() (+1 more)

### Community 106 - "test_feedback_evals.py"
Cohesion: 0.05
Nodes (93): Unique per command, repeat and arm (Langfuse merges runs that share a name on…, run_name(), Who wrote the feedback text: the write call, or the code's template when that…, TextSource, Band, _band_check(), check_feedback(), criterion_spread() (+85 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.12
Nodes (23): Call, _int(), _json_event(), LogEvent, parse_log(), NamedTuple, Reading the app's own log back: what each request did for an interview, from…, The requests that logged this session, oldest first: the start, then one… (+15 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "upload_resume"
Cohesion: 0.20
Nodes (12): delete_profile(), get_profile(), post, ProfileUser, A PDF or Word résumé (multipart part `file`, up to 2 MB and 5 pages) becomes…, The signed-in user's profile; 404 `PROFILE_NOT_FOUND` before the first upload., Remove the signed-in user's profile for good; 204 also when there was none., upload_resume() (+4 more)

### Community 111 - "json"
Cohesion: 0.08
Nodes (40): Langfuse tracing for the LangChain call layer, through our own `Tracer` (U3a,…, Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, extract_profile(), Extraction, ExtractionFailedError, ChatModel, Exception (+32 more)

### Community 112 - "Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "tests/conftest.py"
Cohesion: 0.07
Nodes (26): health_check(), list_users(), PageDep, CurrentUserDep, sqlalchemy_pool, StringIO, structlog, tempfile (+18 more)

### Community 115 - "ReferenceNote"
Cohesion: 0.27
Nodes (16): merge_note_rankings(), A note an interview was given: what the question writer sees (competency and…, The quota merge: job-description notes first, then at most `profile_slots`…, ReferenceNote, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores. (+8 more)

### Community 116 - "Any"
Cohesion: 0.11
Nodes (15): AbstractContextManager, Any, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, The Langfuse SDK client, for tooling in `ai` that manages prompts (the sync…, A named step inside the current trace (a Langfuse `chain`): the generations and…, The code's verdict on one reply, as a Langfuse `guardrail` right after the…, Run an SDK call; on any failure log what failed (not why: the message could… (+7 more)

### Community 117 - "The fundamentals"
Cohesion: 0.13
Nodes (15): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+7 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_stream_turn.py"
Cohesion: 0.09
Nodes (54): ActionKnown, Delta, PhaseChanged, NamedTuple, The turn's final action, sent only once nothing can change it (a follow-up only…, The next chunk of the question being written (shown as it arrives)., The question text streamed so far is taken back: that draft failed, another one…, Reset (+46 more)

### Community 120 - "Implementation Steps"
Cohesion: 0.06
Nodes (38): One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,…, Run `task` once per item as one Langfuse experiment run (a dataset run the UI…, dataset_items(), dataset_name(), The stream task reads the same cases as write, so they share one dataset. (+30 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.15
Nodes (27): embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small…, 15 cases with the kinds the label rules require: most expect API design first;… (+19 more)

### Community 124 - "Role"
Cohesion: 0.13
Nodes (37): candidate_profile_block(), profile_query_text(), The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., clean_profile(), A schema-valid reply made safe to store: trimmed and cut to the caps, blanks…, Project, BaseModel (+29 more)

### Community 125 - "Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 126 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links (+7 more)

### Community 127 - "._next"
Cohesion: 0.15
Nodes (11): Approaches Considered, FakeChatReply, FakeStreamReply, handler(), AIMessage, Any, BaseMessage, BaseModel (+3 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.11
Nodes (20): notes_fingerprint(), A short id for the ingested notes: changes when any note changes, not when the…, injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output (+12 more)

### Community 131 - "FollowUpAction"
Cohesion: 0.05
Nodes (86): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, _check_question(), Decision, HeaderSplit (+78 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.11
Nodes (33): _clean(), _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship() (+25 more)

### Community 134 - "profile_reply.py"
Cohesion: 0.13
Nodes (16): fit(), ModelProject, ModelRole, BaseModel, The contract for the profile-extraction reply, and the check that enforces it.…, Whitespace tidied, then cut to `max_length` on a word boundary (a single over-…, Tidied, blanks dropped, duplicates merged ignoring case (the first spelling…, RawProject (+8 more)

### Community 135 - "Blind ranking"
Cohesion: 0.06
Nodes (33): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid, Setup notes-qa-junior (+25 more)

### Community 136 - "setup_logging"
Cohesion: 0.08
Nodes (24): _formatter(), _json(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler (+16 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.04
Nodes (52): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Knowledge-base RAG for the question writer (Slice 8a) (+44 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

### Community 142 - "app_logs"
Cohesion: 0.04
Nodes (50): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Error Handling, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+42 more)

### Community 143 - "check_prompts"
Cohesion: 0.14
Nodes (28): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 5. What can go wrong (+20 more)

### Community 144 - "InterviewsRepository"
Cohesion: 0.02
Nodes (111): build_threads(), Stored rows as plain values, one thread per main question in interview order (a…, InterviewMessage, InterviewQuestion, InterviewSession, A candidate answer or the interviewer's reaction to one question. The questions…, A question as it was shown: written by the LLM, or (older sessions) stored up…, InterviewsRepository (+103 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "Slices in detail"
Cohesion: 0.09
Nodes (21): AI Engineering Learning Path (Cuewise), Build order: "Chat with the interviewer", Build order: scoring, retrieval and tools, How to make it stick, Later stages (after the core is solid), `learnings.md` template (tutorial style), Progress, Slice 10: Provider fallback chain (+13 more)

### Community 148 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 151 - "Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?), Overview, Project Rules Applied, Ready to Implement (+4 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: U8a — LiveKit spike"
Cohesion: 0.11
Nodes (18): Baseline Failures, Changes Made, Check results, Completed Steps, Debug Log, Findings, Implementation: U8a — LiveKit spike, Known Issues (+10 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.12
Nodes (28): embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job…, retrieval_lines() (+20 more)

### Community 156 - "Learn: LangChain as the call layer, one task at a time (U3a)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Decision: who owns retries (spec FR3) (+2 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.13
Nodes (14): 9. Review gate (user), Baseline Failures, Changes Made, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links, Open Questions (+6 more)

### Community 159 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.12
Nodes (15): 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U2 — One tenacity retry policy for the AI call layer, Known Issues (+7 more)

### Community 160 - "test_live_turn_service.py"
Cohesion: 0.15
Nodes (28): Acknowledge, CallRefused, The agent can't run this room. `reason`: `bad_room`, `not_found` or…, Spoken at once when an answer is submitted; never saved., The turn is saved: the saved reaction and the next question, or on completion…, SpeakAfterSave, candidate_rows(), opened() (+20 more)

### Community 161 - "Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Eval log (+5 more)

### Community 162 - "GoogleEmbedder"
Cohesion: 0.06
Nodes (40): EmbeddingResult, BaseModel, GoogleEmbedder, Any, BaseTransport, Response, Case-by-case check (Langfuse), Scores (+32 more)

### Community 163 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 164 - "fakes_chat.py"
Cohesion: 0.20
Nodes (16): fill_summaries(), main(), ChatModel, Path, The postings with a summary added where there was none, and one message per…, save_postings(), langchain_core_output_parsers, operator (+8 more)

### Community 165 - "audio_container"
Cohesion: 0.28
Nodes (13): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+5 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links (+7 more)

### Community 167 - "Implementation Plan: U8f — Live call screen"
Cohesion: 0.09
Nodes (21): Clock, Protocol, Done when the line has been played or interrupted. Raises when speech is not…, Room, Speaker, TurnSource, Affected Files & Patterns, Approaches Considered (+13 more)

### Community 169 - "test_start_with_profile.py"
Cohesion: 0.11
Nodes (26): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+18 more)

### Community 170 - "topic_order_verdicts"
Cohesion: 0.10
Nodes (28): U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), Why a section can't serve as a rubric. Judging an answer needs one Strong and…, _rubric_problems(), 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works (+20 more)

### Community 171 - "test_prompt_sync.py"
Cohesion: 0.21
Nodes (15): parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing(), test_check_exits_non_zero_on_edited_text_naming_route_and_version_and_writes_nothing(), test_check_reports_a_routed_version_that_was_never_pushed() (+7 more)

### Community 172 - "AiSettings"
Cohesion: 0.04
Nodes (55): AiSettings, LlmSettings, BaseModel, model_validator, Path, Self, Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice). (+47 more)

### Community 173 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.06
Nodes (36): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+28 more)

### Community 174 - "Implementation Plan: Interview Room (backend)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: Interview Room (backend), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "Implementation Plan: U8b1 — Live token route"
Cohesion: 0.18
Nodes (10): Approaches Considered, Blockers & Resolutions, Implementation Plan: U8b1 — Live token route, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 177 - "parse_profile_reply"
Cohesion: 0.16
Nodes (23): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+15 more)

### Community 178 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 179 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): 13. Phase 2 real runs (yours), Baseline Failures, Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions (+6 more)

### Community 180 - "hint_for"
Cohesion: 0.20
Nodes (10): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the…, reason_codes(), test_a_rate_limit_hint_says_it_is_not_a_quality_problem(), test_every_other_failure_has_a_hint() (+2 more)

### Community 181 - "U3b1 stage 4 (feedback on LangChain, structured score) vs. the baseline"
Cohesion: 0.08
Nodes (20): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Failures, Langfuse nesting (spec assumption to verify), Scores (+12 more)

### Community 182 - "WithInterviewData"
Cohesion: 0.07
Nodes (31): The labelled text the write call is asked for (the parser reads it back…, A main-question write that carries the interview's own data: reference notes…, WithInterviewData, 6. Try it yourself, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Prompt Registry (+23 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "test_reaction_pick.py"
Cohesion: 0.33
Nodes (10): pick(), parametrize, test_a_one_entry_pool_still_works(), test_every_category_and_level_group_has_a_pool(), test_final_answer_uses_the_closing_pool(), test_never_repeats_the_previous_reaction(), test_pool_follows_category_and_level_group(), test_pool_follows_the_neutral_reaction_rules() (+2 more)

### Community 185 - "test_realtime_livekit.py"
Cohesion: 0.13
Nodes (17): livekit_api, decode(), _dispatcher(), _FakeDispatchApi, issuer(), Exception, fixture, The token the issuer signs, decoded with the test secret the way LiveKit would… (+9 more)

### Community 186 - "Feature: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal, Non-Functional (+5 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.29
Nodes (10): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds(), test_a_write_retry_is_skipped_below_the_retry_minimum() (+2 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "LLMResult"
Cohesion: 0.07
Nodes (45): AIMessage, BaseChatModel, _result(), LLMResult, _check_lengths(), parse_write_reply(), The write call's text, slot by slot: every section once and in order, list…, ScoreResult (+37 more)

### Community 190 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 191 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.25
Nodes (8): Baseline Failures, Test Results, Baseline Failures, Baseline Failures, Baseline Failures, Baseline Failures, result(), test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only()

### Community 193 - "test_reply_contract.py"
Cohesion: 0.08
Nodes (45): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+37 more)

### Community 203 - "test_write.py"
Cohesion: 0.29
Nodes (17): call_lines(), inputs(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category() (+9 more)

### Community 207 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

### Community 210 - "Implementation: U5d — Focus the questions"
Cohesion: 0.10
Nodes (20): 4 (done) → waiting for the maintainer, Baseline Failures, Check results, Current Step, Debug Log, Implementation: U5d — Focus the questions, Known Issues, Links (+12 more)

### Community 212 - "test_decide.py"
Cohesion: 0.27
Nodes (18): call_lines(), decision(), inputs(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call() (+10 more)

### Community 220 - "Feature: U3b1 Interview calls on LangChain"
Cohesion: 0.20
Nodes (9): Blockers, Constraints, Edge Cases, Feature: U3b1 Interview calls on LangChain, Goal, Non-Functional, Out of Scope, Requirements (+1 more)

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

### Community 234 - "Role"
Cohesion: 0.10
Nodes (27): permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role, test_admin_holds_every_user_permission(), test_every_role_has_a_permission_entry(), test_unknown_role_has_no_permissions_and_is_logged(), test_user_can_only_read_self() (+19 more)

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

### Community 244 - "KnowledgeRepository"
Cohesion: 0.05
Nodes (56): Embedder, Protocol, log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, KnowledgeRepository, Store one chunk with its scopes, retiring the row it replaces, in one commit (a…, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection… (+48 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.20
Nodes (9): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 249 - "User"
Cohesion: 0.04
Nodes (117): alias, AnswerControllerDep, get_chat_model(), get_tracer(), get_transcriber(), ChatModel, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); a disabled tracer when the lifespan… (+109 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "Learn: a ticket into one LiveKit room (U8b1 live token route)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: a ticket into one LiveKit room (U8b1 live token route)

### Community 252 - "note_parsing.py"
Cohesion: 0.12
Nodes (21): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), header() (+13 more)

### Community 253 - "test_env_contract.py"
Cohesion: 0.10
Nodes (35): known_env_names(), Every variable some settings group reads: core, AI and the interviews feedback…, FeedbackSettings, LiveAgentSettings, The live interviewer agent (U8b2a). The silence and the owner wait are…, End-of-interview feedback: a score call, then a write call, under one budget…, Blockers & Resolutions, Acceptance criteria trace (+27 more)

### Community 255 - "test_layers.py"
Cohesion: 0.08
Nodes (47): ast, 5. What can go wrong, 6. Try it yourself, Testing Strategy, 5. What can go wrong, Blockers & Resolutions, Known Issues, Review (+39 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+6 more)

### Community 257 - "test_job_description_summary.py"
Cohesion: 0.33
Nodes (6): parametrize, stored_session(), test_a_long_job_description_is_summarised_once_and_used_in_every_call(), test_a_short_or_missing_job_description_makes_no_extra_call(), test_an_unusable_summary_keeps_the_original_and_the_interview_starts(), test_summary_usage_is_logged_with_its_own_prompt_version()

### Community 258 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 259 - "prompt_registry"
Cohesion: 0.10
Nodes (33): prompt_registry(), The app's registry, loaded once per process., 5. What can go wrong, test_every_prompt_has_its_own_role_line(), test_v1_is_unchanged_and_still_the_reference(), test_v3_is_shorter_than_v2(), parametrize, resume-aware-interview Step 3: the interviewer_v8 prompts render fully and… (+25 more)

### Community 260 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 261 - "Implementation: U8b1 — Live token route"
Cohesion: 0.15
Nodes (12): Baseline Failures, Commit message suggestion, Implementation: U8b1 — Live token route, Links, Open Questions, Review, Skills Consulted During Implementation, Status (+4 more)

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

### Community 266 - "Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.11
Nodes (19): Baseline Failures, Changes Made, Check results, Current Step, Debug Log, Deviations from Plan, Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?), Known Issues (+11 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "uuid"
Cohesion: 0.03
Nodes (60): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so… (+52 more)

### Community 270 - "TranscriptionResult"
Cohesion: 0.25
Nodes (5): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, test_125_s_or_an_unreported_duration_is_accepted()

### Community 271 - "Implementation: U4 Prompt Registry"
Cohesion: 0.12
Nodes (15): 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U4 Prompt Registry, Known Issues, Links (+7 more)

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

### Community 293 - "test_get_interview.py"
Cohesion: 0.15
Nodes (5): fixture, parametrize, An owner with one started 3-question interview; returns (owner, POST response…, started(), test_interview_routes_document_error_responses()

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "U2 (tenacity) vs. the U0 baseline"
Cohesion: 0.33
Nodes (5): An extra set of runs (not used for the verdict), Failures, Scores, Still to do, U2 (tenacity) vs. the U0 baseline

### Community 296 - "._generate"
Cohesion: 0.50
Nodes (3): Any, BaseMessage, ChatResult

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.10
Nodes (15): Approaches Considered, Blockers & Resolutions, Implementation Plan: U4 Prompt Registry, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+7 more)

### Community 298 - "main"
Cohesion: 0.17
Nodes (17): html_target(), main(), Path, UUID, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order., read_log_lines(), add_session() (+9 more)

### Community 299 - "RecordingClient"
Cohesion: 0.14
Nodes (8): fresh_limiter(), owner(), fixture, Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, Fake wall clock for the claim token and the stale takeover., recording(), RecordingClient, wall()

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
Cohesion: 0.17
Nodes (11): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 304 - "test_deepgram_aura_live.py"
Cohesion: 0.40
Nodes (5): anyio_backend(), _lines(), fixture, Opt-in: real calls to Deepgram Aura text-to-speech (interview-room Phase 0…, test_aura_speaks_each_kind_of_line_in_the_configured_format()

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.15
Nodes (27): anyio_backend(), _Broken, code_of(), fixture, parametrize, The speech gateway: the generic half of every speech call (checks, vendor…, A vendor adapter with a bug: it raises something that isn't an LLMError., stt_lines() (+19 more)

### Community 309 - "test_turn_unavailable.py"
Cohesion: 0.26
Nodes (11): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+3 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "EmptyProfileError"
Cohesion: 0.14
Nodes (13): EmptyProfileError, Exception, No skills and no roles: not a résumé we can use (refused as unreadable, nothing…, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me (+5 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "build_usage_report"
Cohesion: 0.35
Nodes (11): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums(), test_no_percentiles_without_llm_turns() (+3 more)

### Community 316 - "Feature: U5d — Focus the questions"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions, Functional, Goal, Non-Functional (+6 more)

### Community 317 - "_parse"
Cohesion: 0.40
Nodes (4): attempt(), _parse(), Response, The first channel's best transcript (blank for silence) and the reported audio…

### Community 318 - "test_eval_runs.py"
Cohesion: 0.06
Nodes (48): _evaluation(), final_line(), git_commit(), Any, CompletedProcess, Score, Run every case once, in order, as one Langfuse experiment run; whatever the run…, The console's last line: which Langfuse runs to open, or why nothing was… (+40 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 322 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional (+6 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 325 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+6 more)

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "Learnings: U5n — Make the notes help"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04) (+5 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "SlowFake"
Cohesion: 0.50
Nodes (3): Any, Each call takes `cost` seconds on the test clock (the clock is not a pydantic…, SlowFake

### Community 330 - ".record_turn"
Cohesion: 0.08
Nodes (22): Protocol, Strategy, Save one whole turn in one commit: advance the session, the answer, the…, Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied (+14 more)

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

### Community 335 - "FakeSynthesizer"
Cohesion: 0.14
Nodes (8): test_the_spoken_clip_comes_back_as_the_vendor_made_it(), FakeSynthesizer, Scripted clips (bytes, a full result, or an error), one per call; records each…, The text-to-speech seam of a test: a scripted synthesizer and a fresh per-test…, LiveKit refuses to send the agent., No LiveKit configured for dispatching., No synthesizer configured (DEEPGRAM_API_KEY blank)., _Tts

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - "Implementation Plan: U5d — Focus the questions"
Cohesion: 0.07
Nodes (29): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+21 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Implementation: U8b2a — The agent runs a saved interview"
Cohesion: 0.12
Nodes (15): 9. Live run and learnings (maintainer; learnings.md written with the results pending), Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U8b2a — The agent runs a saved interview, Known Issues, Links (+7 more)

### Community 341 - "RetryPolicy"
Cohesion: 0.04
Nodes (62): LLMRateLimitError, parse_retry_after(), Logger, raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is…, The transport retry rules for one vendor adapter, on tenacity. It holds…, RetryPolicy (+54 more)

### Community 344 - "test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction"
Cohesion: 0.50
Nodes (3): anyio, parametrize, test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction()

### Community 348 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.20
Nodes (9): Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 354 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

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

### Community 365 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (24): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+16 more)

### Community 368 - "_aura"
Cohesion: 0.67
Nodes (4): _aura(), _deepgram(), _no_wait(), Response

### Community 369 - "Slices in detail"
Cohesion: 0.13
Nodes (14): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, Slices in detail, U0: Baselines (+6 more)

### Community 370 - "PromptRegistry"
Cohesion: 0.10
Nodes (14): placeholders(), PromptRegistry, Path, Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, _read(), PromptSource, 1. Why it exists (+6 more)

### Community 371 - "LLMError"
Cohesion: 0.04
Nodes (76): LLMBadResponseError, LLMError, Exception, Base for every provider failure. `retryable` marks faults that may pass on…, A 200 whose body is unusable (not JSON, no choices, blank text). Not transient,…, ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit. (+68 more)

### Community 372 - "interviews/conftest.py"
Cohesion: 0.03
Nodes (92): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_agent_dispatcher(), get_room_token_issuer(), get_synthesizer(), Request, Request dependencies for the AI services every feature shares, built once at…, Built once at startup (app lifespan); None when no Deepgram key is configured… (+84 more)

### Community 373 - "Setup strong-backend-mid-no-jd+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid-no-jd+resume, X, Y

### Community 374 - "Setup strong-backend-mid+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid+resume, X, Y

### Community 375 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 376 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "LLMRequestError"
Cohesion: 0.10
Nodes (36): LLMRequestError, Other 4xx (bad key, bad request): retrying sends the same broken request again., _from_status(), _google_error(), _mapped(), BaseException, Map what the LangChain/Gemini call layer raises to our LLMError types (spec…, The LLMError for `exc`, with `exc` as its cause. Messages are fixed text: a… (+28 more)

### Community 381 - "Implementation Steps"
Cohesion: 0.06
Nodes (30): Generation, TraceLabels, The stream was closed before it finished (client left, or the turn's deadline…, One LLM call as Langfuse sees it. Ends exactly once; every method is safe to…, _usage_details(), Baseline Failures, Changes Made, Deviations from Plan (+22 more)

### Community 382 - "url"
Cohesion: 0.07
Nodes (30): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+22 more)

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 385 - "Learn: the live call screen (U8f)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 386 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+6 more)

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 391 - "Implementation Plan: UUID primary keys"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: UUID primary keys, Overview, Project Rules Applied, Ready to Implement, Requirements (no spec; derived) -> Implementation (+2 more)

### Community 392 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 394 - "Learn: the interviewer agent that runs a saved interview (U8b2a)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log, Learn: the interviewer agent that runs a saved interview (U8b2a) (+1 more)

### Community 395 - "SafeFetcher"
Cohesion: 0.05
Nodes (39): _decode(), FetchError, is_public_address(), BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach…, Scheme, credentials, port and every resolved address. Returns the address to… (+31 more)

### Community 396 - "._provider_call"
Cohesion: 0.31
Nodes (6): _message(), AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 397 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 398 - "prompt_template"
Cohesion: 0.23
Nodes (15): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, 7. What surprised me, Eval log, parametrize, The shared prompt loader (prompt-registry AC9, EC13) and the text -> LangChain…, _system(), test_a_missing_variable_fails_before_any_model_call_naming_it() (+7 more)

### Community 399 - "test_context_controller.py"
Cohesion: 0.28
Nodes (12): candidate_messages(), noted(), fixture, run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer() (+4 more)

### Community 400 - "interviews_feedback_controller.py"
Cohesion: 0.10
Nodes (24): feedback_out(), FeedbackController, UUID, End-of-interview feedback: request -> FeedbackService, stored row ->…, The feedback and True when generated now (201), False when it was already…, What the client sees. Scores and text only once generated, so a half-written or…, get_feedback_controller(), FeedbackEvidenceOut (+16 more)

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

### Community 407 - "Implementation Steps"
Cohesion: 0.19
Nodes (13): _after_save(), LiveTurnService, Outage, UUID, VoiceEvent, QuestionMoved, The interview behind a room name. Sync DB read: the agent runs it in a worker…, Yields `Acknowledge` first, then exactly one closing event. Never raises: a… (+5 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 410 - "Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 8. Check your understanding, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback), stored_scores_json() (+1 more)

### Community 412 - "asyncio"
Cohesion: 0.09
Nodes (11): asyncio, Event, FakeRoom, FakeSleep, FakeSpeaker, FakeTurns, VoiceEvent, Test doubles for the live agent's ports (U8b2a): a speaker, a room, a scripted… (+3 more)

### Community 413 - "Implementation Plan: Follow-up Questions (decide / write split)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Follow-up Questions (decide / write split), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 415 - "interviews_agent_main.py"
Cohesion: 0.05
Nodes (56): Agent, AgentServer, AgentSession, build_prompt_store(), attach_events(), on_close(), on_error(), spawn() (+48 more)

### Community 416 - "test_knowledge_ingest_cli.py"
Cohesion: 0.40
Nodes (10): ingest(), Path, The ingest command: python -m…, test_a_failure_partway_names_the_chunk_and_exits_1(), test_a_section_without_a_weak_answer_is_a_warning_and_still_ingests(), test_an_invalid_note_names_the_file_writes_nothing_and_exits_1(), test_it_prints_the_counts_and_exits_0(), test_warnings_are_printed_without_note_text() (+2 more)

### Community 417 - "get_current_user"
Cohesion: 0.10
Nodes (24): ForbiddenError, get_current_user(), Depends, Route guard: the caller's DB role must be one of `roles`. Use for coarse gates…, check(), require_roles(), check(), AuthServiceDep (+16 more)

### Community 418 - "ProfileService"
Cohesion: 0.05
Nodes (33): ProfileExtractionFailedError, ProfileNotFoundError, Encrypted, corrupt, scanned, too little text, or no usable profile in it., The model gave no valid profile after the retry, timed out, or the provider…, ResumeUnreadableError, _out(), ProfileController, The signed-in user's résumé profile: request -> ProfileService, stored row ->… (+25 more)

### Community 420 - "profile_evals.py"
Cohesion: 0.11
Nodes (29): ProfileScore, NamedTuple, build_file(), case_scores(), CaseResult, EvalCase, load_cases(), main() (+21 more)

### Community 421 - "_Stt"
Cohesion: 0.20
Nodes (5): The speech-to-text seam of a test: a scripted transcriber and a fresh per-test…, LiveKit refuses to send the agent., No LiveKit configured for dispatching., No transcriber configured (DEEPGRAM_API_KEY blank)., _Stt

### Community 422 - "build_embedder"
Cohesion: 0.19
Nodes (12): build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+4 more)

### Community 424 - "LLMTimeoutError"
Cohesion: 0.07
Nodes (27): LLMTimeoutError, Any, Response, One POST that never waits past the total budget; a non-2xx or failed request…, Before relying on this, Cost, Eval baselines, How to use this file (+19 more)

### Community 425 - "ChatMessage"
Cohesion: 0.06
Nodes (43): ChatMessage, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, langchain_message(), Any, BaseMessage, Our message as a LangChain message object (never a `("role", "text")` tuple:…, What the template sends for `values`, in our message shape: the system text,… (+35 more)

### Community 426 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 428 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 429 - "Langfuse Prompt Migration"
Cohesion: 0.12
Nodes (14): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+6 more)

### Community 431 - "test_llm_fixture.py"
Cohesion: 0.33
Nodes (9): _ask(), parametrize, The `llm` fixture (U3b1): the chat model the app gets serves every task,…, _streamed(), test_a_scripted_error_reaches_the_chat_model_caller_unchanged(), test_one_write_script_serves_blocking_and_streamed_calls_in_order(), test_the_chat_model_routes_by_system_prompt(), test_the_summary_goes_to_its_own_chat_fake() (+1 more)

### Community 435 - "test_rag_evals.py"
Cohesion: 0.07
Nodes (52): ArmSummary, build_sheet(), competencies_of(), filter_baseline(), Collection, Exception, UUID, _ranking() (+44 more)

### Community 436 - "test_keyterms.py"
Cohesion: 0.47
Nodes (5): parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text()

### Community 438 - "test_request_context.py"
Cohesion: 0.08
Nodes (14): Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, Architecture & Design, fastapi_responses, Receive, Scope, Send (+6 more)

### Community 443 - "experiments"
Cohesion: 0.50
Nodes (4): case(), experiments(), fixture, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…

### Community 447 - "_Usage"
Cohesion: 0.67
Nodes (3): The four usage fields of FeedbackCaseResult, so `**_usage(...)` is checked…, _Usage, TypedDict

### Community 449 - "lf"
Cohesion: 0.67
Nodes (3): lf(), fixture, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse…

## Knowledge Gaps
- **1685 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1680 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3683 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **69 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `FakeEmbedder`, `errors.py`, `summarize_job_description`, `interviews_answer_service.py`, `pytest`, `test_summary_evals.py`, `build_context_manager`, `InterviewsRepository`, `interviews_constants.py`, `5. What can go wrong`, `Learn: LangChain as the call layer, one task at a time (U3a)`, `test_feedback_endpoint.py`, `interviews_agent_main.py`, `interviews_evals.py`, `test_live_turn_service.py`, `test_chat.py`, `interviews_rag_evals.py`, `interviews_retrieval_service.py`, `profile_evals.py`, `run_retrieval`, `ChatMessage`, `test_prompt_sync.py`, `RecordingClient`, `llm`, `test_stream_answer.py`, `test_ranking_verdict.py`, `test_feedback_turn.py`, `test_tracing_routes.py`, `LLMResult`, `test_eval_runs.py`, `prompts_sync.py`, `experiments`, `test_generation_eval.py`, `Feature: Langfuse experiments for the interviews evals`, `InterviewerInputs`, `FakeChatModel`, `test_write.py`, `test_decide.py`, `FakeProvider`, `test_prompt_store.py`, `typing`, `test_tracing.py`, `test_feedback_evals.py`, `json`, `PromptRegistry`, `interviews/conftest.py`, `Any`, `KnowledgeRepository`, `Implementation Steps`, `User`, `test_retrieval_eval.py`, `Implementation Steps`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `FakeEmbedder`, `FollowUpAction`, `errors.py`, `summarize_job_description`, `interviews_answer_service.py`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `TranscriptionResult`, `test_deepgram.py`, `interviews_evals.py`, `test_chat.py`, `interviews_rag_evals.py`, `interviews_retrieval_service.py`, `GoogleEmbedder`, `LLMTimeoutError`, `Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)`, `llm`, `DeepgramTranscriber`, `test_rag_evals.py`, `test_gateway.py`, `.latency_ms`, `LLMResult`, `InterviewerInputs`, `FakeChatModel`, `test_speech.py`, `FakeSynthesizer`, `RetryPolicy`, `FakeProvider`, `Cuewise BE — Project Instructions`, `Feature: U3b1 Interview calls on LangChain`, `typing`, `json`, `KnowledgeRepository`, `Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)`, `Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `test_stream_turn.py`, `interviews/conftest.py`, `User`, `LLMRequestError`, `Implementation Steps`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Why does `bind_log_context()` connect `get_logger` to `LLMServerError`, `test_interview_report.py`, `errors.py`, `interviews_answer_service.py`, `setup_logging`, `interviews_constants.py`, `Implementation Steps`, `interviews_agent_main.py`, `get_current_user`, `interviews_retrieval_service.py`, `Implementation: U1 structlog (structured JSON logs)`, `test_request_context.py`, `WithInterviewData`, `InterviewerInputs`, `typing`, `test_feedback_evals.py`, `LLMError`, `interviews/conftest.py`, `User`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **Are the 57 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 57 INFERRED edges - model-reasoned connections that need verification._
- **Are the 32 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 32 INFERRED edges - model-reasoned connections that need verification._
- **Are the 64 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 64 INFERRED edges - model-reasoned connections that need verification._
- **Are the 58 inferred relationships involving `User` (e.g. with `AuthController` and `get_current_user()`) actually correct?**
  _`User` has 58 INFERRED edges - model-reasoned connections that need verification._
# Graph Report - cuewise-be  (2026-12-07)

## Corpus Check
- 671 files · ~663,532 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 12 file(s) not represented in the graph (top: (none) 5, .example 2, .ini 1)

## Summary
- 9124 nodes · 25212 edges · 439 communities (370 shown, 69 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 5036 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6bf17360`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- FakeEmbedder
- test_interview_report.py
- errors.py
- test_feedback_turn.py
- Reset
- test_job_url_utils.py
- build_chat_model
- test_summary_evals.py
- test_settings_base.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- test_deepgram.py
- Settings
- get_logger
- test_safe_fetch.py
- PageParams
- Implementation: Prompt Registry
- cuewise-be
- decode_token
- 5. What can go wrong
- test_feedback_endpoint.py
- Feature: Interview History List (backend)
- test_feedback_contract.py
- interviews_evals.py
- test_reference_note_context.py
- Feature: Context Management for the Interview LLM Calls
- test_chat.py
- EmbeddingKind
- Completed Steps
- test_profile_eval_metrics.py
- interviews_rag_evals.py
- interviews_knowledge_utils.py
- JobRole
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- FakeChatModel
- Blind ranking
- llm
- test_transcribe.py
- test_config.py
- test_profile_read_resume.py
- retrieval_run_scores
- DeepgramTranscriber
- test_context_strategies.py
- test_generation_eval.py
- test_create_interview.py
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- test_ranking_verdict.py
- User
- test_tracing_routes.py
- bind_log_context
- Rules
- prompts_sync.py
- test_write.py
- test_retrieval_service.py
- test_rag_evals.py
- test_profile_routes.py
- test_retrieval_case_set.py
- interviews_job_url_service.py
- Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- LLMResult
- Tracer
- json
- test_live_token.py
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- CandidateProfile
- scrub_contacts
- Langfuse
- interviews_report_render.py
- interviews/conftest.py
- FakeLangfuse
- _frame
- test_evals.py
- hints_of
- How to evaluate an AI feature: from the command to the fix
- QuestionTurn
- test_request_context.py
- FakeProvider
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- profile_evals.py
- .record_turn
- Langfuse Observability
- AnswerService
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- load_registry
- Feature: Role-Based Access Control (single JWT)
- interviews_job_url_utils.py
- llm_contract.py
- Implementation: Context Management for the Interview LLM Calls
- pytest
- exception_handlers.py
- read_resume
- test_feedback_evals.py
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- interviews_retrieve.py
- test_profile_extract.py
- Feature: Langfuse Tracing
- Langfuse
- summarize_job_description
- merge_note_rankings
- profile_service.py
- The fundamentals
- Langfuse Implementation Notes
- test_stream_turn.py
- run_generation
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- profile_schema.py
- Implementation: Error Handling
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- Implementation Plan: Context Management for the Interview LLM Calls
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Learnings: U5n — Make the notes help
- interviews_constants.py
- Judge Calibration
- profile_resume_utils.py
- Implementation Plan: U1 structlog (structured JSON logs)
- Blind ranking
- Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)
- Prompt Engineering
- Implementation: Split interviews_dependencies.py by responsibility
- Langfuse Implementation Notes
- ._next
- logging.py
- check_prompts
- InterviewQuestion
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
- ground_profile
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- decision
- test_follow_ups.py
- test_answer_with_profile.py
- GoogleEmbedder
- Implementation Steps
- interviews_posting_summaries.py
- audio_container
- Implementation: LLM as the Interviewer (it asks the questions)
- Implementation Plan: U8f — Live call screen
- test_start_with_profile.py
- topic_order_verdicts
- test_prompt_sync.py
- .routes
- ReadableRenderer
- .load
- Blind ranking
- Implementation: Three New Interview Roles (designer, qa, devops)
- profile_extract.py
- Implementation: Follow-up Questions (decide / write split)
- Implementation: Langfuse experiments for the interviews evals
- hint_for
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- interviews_context.py
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- test_chat_contract.py
- test_realtime_livekit.py
- _parse
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- Platform and DevOps practice
- interviews_feedback_evals.py
- test_tracing_lifespan.py
- Feature: Interview Feedback and Scoring (Slice 6)
- users_utils.py
- test_reply_contract.py
- build_context_manager
- LlmSettings
- parse_profile_reply
- test_decide.py
- test_turn_unavailable.py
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
- Feature: Start an Interview (backend)
- Communication and priorities
- Engineering habits
- Senior judgement
- Implementation: U3a LangChain foundation + first chains
- Design fundamentals
- DevOps fundamentals
- Test strategy and quality leadership
- Quality assurance basics
- Writing a knowledge-base note (guide)
- test_speech_contracts.py
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- Implementation: Settings refactor (grouped, owned by their users)
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Feature: U1 structlog (structured JSON logs)
- typing
- Feature: U5n — Make the notes help
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- test_note_rubric_warnings.py
- FeedbackSettings
- test_layers.py
- Feature: Job URL (Slice 8b)
- failed
- test_log_context.py
- interviews_schema.py
- Implementation: AI module restructure
- Implementation: U8b1 — Live token route
- feedback_score_v1.md
- Learn: Adding interview roles (designer, qa, devops)
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- test_knowledge_postgres.py
- Learn: Splitting the interviews dependency wiring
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
- Learn: Résumé-aware interview (Slice 8d)
- ._generate
- FakeSdk
- main
- Feature: AI module restructure (`app/ai/` by capability)
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- run_task
- Implementation: Layered Modules (route -> controller -> service -> repository)
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- profile_resume_files.py
- interviewer_v7_json.md
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- Implementation Plan: Eval runs in Langfuse (scores + datasets)
- Feature: U5d — Focus the questions
- test_retry_budget.py
- test_eval_runs.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- Implementation: Eval runs in Langfuse (scores + datasets)
- Feature: Langfuse experiments for the interviews evals
- Feature: LLM as the Interviewer (it asks the questions)
- Implementation: U3b1 Interview calls on LangChain
- u8a_summary.py
- Setup complete-behavioral-junior+resume
- get_feedback_limiter
- Setup long-job-description-frontend-junior
- InputCase
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- test_answer_interview.py
- Implementation Plan: Job URL (Slice 8b)
- Implementation Plan: U5d — Focus the questions
- Setup neither-devops-mid
- Setup notes-designer-mid
- Feature: Follow-up Questions (decide / write split)
- LLMError
- SafeFetcher
- Learn: Résumé upload and the candidate profile (Slice 8c)
- ProviderChatModel
- Langfuse Prompt Migration
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- Setup strong-backend-mid
- Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- Implementation Plan: Three New Interview Roles (designer, qa, devops)
- AI Engineering Upgrade Path (Cuewise)
- done
- .reply
- Implementation Plan: U8b1 — Live token route
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- test_list_users.py
- interviewer_v10.md
- interviewer_v9.md
- LLMTimeoutError
- Cuewise BE — Project Instructions
- Implementation: Langfuse Tracing
- url
- U5n: notes per input case vs the notes-on baseline
- Implementation: U1 structlog (structured JSON logs)
- Learn: the live call screen (U8f)
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- U8a spike: LiveKit voice latency
- U5d: topic order per input case vs U5n's shipped prompts
- build_usage_report
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- StreamedTurn
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- Web
- .stream
- interviews_knowledge_ingest.py
- prompt_template
- Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)
- uuid
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- Implementation Plan: LLM as the Interviewer (it asks the questions)
- Learn: a ticket into one LiveKit room (U8b1 live token route)
- interviewer_v13_json.md
- Langfuse CI/CD
- Implementation Plan: Langfuse Tracing
- Implementation: U5d — Focus the questions
- Implementation Plan: UUID primary keys
- test_context_controller.py
- Implementation Plan: Split interviews_dependencies.py by responsibility
- TurnRecord
- Implementation Plan: U3a LangChain foundation + first chains
- test_job_description_summary.py
- Implementation Plan: U8a — LiveKit spike
- Review
- profile_extract_v1.md
- Learn: A prompt registry with Langfuse Prompt Management (U4)
- Learn: Langfuse experiments for the interviews evals
- Learn: Layered architecture (route -> controller -> service -> repository)
- Implementation Plan: U4 Prompt Registry
- admin
- Langfuse Prompt Migration
- test_at_least_a_third_of_the_shipped_notes_are_not_drafted
- ._prepare
- 9b4e2d7c1a35_add_knowledge_chunks.py
- test_user_ids.py
- ._covers_every_criterion
- ResumeRefusal
- .__init__
- .insert_feedback

## God Nodes (most connected - your core abstractions)
1. `Tracer` - 186 edges
2. `FakeChatModel` - 183 edges
3. `FakeProvider` - 149 edges
4. `LLMError` - 144 edges
5. `User` - 140 edges
6. `JobRole` - 140 edges
7. `LLMResult` - 127 edges
8. `Level` - 119 edges
9. `LLMServerError` - 106 edges
10. `InterviewType` - 98 edges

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

## Communities (439 total, 69 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.06
Nodes (53): ChatGoogleGenerativeAI, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+45 more)

### Community 1 - "LLMServerError"
Cohesion: 0.10
Nodes (57): anyio_lowlevel, Any, LLMRateLimitError, LLMServerError, 5xx or a dropped connection: the provider's side failed., parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP… (+49 more)

### Community 2 - "FakeEmbedder"
Cohesion: 0.08
Nodes (57): KnowledgeRepository, Session, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, FakeEmbedder, Deterministic vectors (seeded by each text), or scripted ones per text so a… (+49 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.11
Nodes (60): log_retrieval(), log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, Which reference notes an interview got at start: mode, count, scores, how many…, analysis(), answer(), emit_answer_turn(), emit_call() (+52 more)

### Community 4 - "errors.py"
Cohesion: 0.04
Nodes (77): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+69 more)

### Community 5 - "test_feedback_turn.py"
Cohesion: 0.16
Nodes (22): Clock, generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, score(), score_inputs(), score_json(), SlowFirstCall (+14 more)

### Community 6 - "Reset"
Cohesion: 0.15
Nodes (31): Delta, PhaseChanged, NamedTuple, The next chunk of the question being written (shown as it arrives)., The question text streamed so far is taken back: that draft failed, another one…, Reset, Settled, NamedTuple (+23 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (41): extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, How many different job-ad terms the text contains; repeats count once., At most `limit` characters, cut at the last whitespace so no word is split;… (+33 more)

### Community 8 - "build_chat_model"
Cohesion: 0.10
Nodes (28): ChatChain, Ordered `(provider name, chat model)` pairs; the first is the primary., build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in…, Approaches Considered, Changes Made, langchain_google_genai, primary() (+20 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.09
Nodes (47): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+39 more)

### Community 10 - "test_settings_base.py"
Cohesion: 0.06
Nodes (59): EmbeddingsSettings, LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., Reference-note retrieval, through Gemini's native endpoint. The key is…, check_env_file(), env_names() (+51 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (36): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+28 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.10
Nodes (38): anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+30 more)

### Community 16 - "Settings"
Cohesion: 0.06
Nodes (36): App, database and auth settings. Every other group lives with its owner: the AI…, Settings, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Settings refactor (grouped, owned by their users), Overview (+28 more)

### Community 17 - "get_logger"
Cohesion: 0.10
Nodes (36): BaseTransport, get_logger(), Logger, log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, AsyncBaseTransport, 5. What can go wrong, parametrize (+28 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (41): Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request, Response (+33 more)

### Community 19 - "PageParams"
Cohesion: 0.08
Nodes (29): page_params(), PageParams, NamedTuple, Query, UsersController, get_controller(), get_service(), Depends (+21 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 26 - "decode_token"
Cohesion: 0.09
Nodes (37): TokenExpiredError, TokenInvalidError, create_token(), decode_token(), Any, UUID, UUID, datetime (+29 more)

### Community 27 - "5. What can go wrong"
Cohesion: 0.13
Nodes (22): Text-to-speech (the interviewer's voice)., TtsSettings, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 8. Check your understanding (+14 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.13
Nodes (52): InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, 5. What can go wrong, 8. Check your understanding, happy(), interview(), post(), parametrize (+44 more)

### Community 29 - "Feature: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal, Non-Functional (+5 more)

### Community 30 - "test_feedback_contract.py"
Cohesion: 0.06
Nodes (94): assess_evidence(), build_threads(), _check_lengths(), compute_overall(), Evidence, FeedbackThread, _has_markup(), _normalized() (+86 more)

### Community 31 - "interviews_evals.py"
Cohesion: 0.08
Nodes (54): anyio_from_thread, ContextManager, _action_and_gap(), _add_usage(), _case_inputs(), CaseResult, dataset_items(), dataset_name() (+46 more)

### Community 32 - "test_reference_note_context.py"
Cohesion: 0.06
Nodes (69): estimate_tokens(), Task, A main-question write that carries the interview's own data: reference notes…, How many notes and whether the profile went into this write (numbers only, for…, WindowLedger, WithInterviewData, Data, What an interviewer write carries beyond the job description; it picks the… (+61 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "test_chat.py"
Cohesion: 0.07
Nodes (59): NamedTuple, A structured call's outcome: the parsed object, or None with `error` saying why…, Structured, 5. What can go wrong, call(), chain(), anyio, BaseModel (+51 more)

### Community 35 - "EmbeddingKind"
Cohesion: 0.09
Nodes (39): EmbeddingKind, EmbeddingSizeError, StrEnum, The embedding contract features code against, separate from the chat model. An…, A vector of another length than configured. Vectors of different sizes can't be…, Response, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, langchain_core_embeddings (+31 more)

### Community 36 - "Completed Steps"
Cohesion: 0.04
Nodes (71): Embedder, Protocol, log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip (+63 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.08
Nodes (53): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+45 more)

### Community 38 - "interviews_rag_evals.py"
Cohesion: 0.06
Nodes (62): _arm_pins(), ArmInterview, ArmSummary, distractor_outranks(), ExtraSetup, ExtraSetupFields, filter_baseline(), Gap (+54 more)

### Community 39 - "interviews_knowledge_utils.py"
Cohesion: 0.07
Nodes (54): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, _hash(), _listed(), load_corpus() (+46 more)

### Community 40 - "JobRole"
Cohesion: 0.05
Nodes (104): prompt_registry(), The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, The app's registry, loaded once per process., InterviewType, JobRole, Level, StrEnum, The feedback rubric file: ground truth for every score, versioned like a prompt. (+96 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "FakeChatModel"
Cohesion: 0.14
Nodes (33): 1. Why it exists, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Still open, Learn: the interview calls on LangChain (U3b1), _fake_stream(), anyio_backend() (+25 more)

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "llm"
Cohesion: 0.05
Nodes (58): complete_chat(), complete_structured(), Any, ChatModel, Runnable, T, TraceLabels, `prompt | model.with_structured_output(schema)` (Gemini's native JSON schema).… (+50 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.17
Nodes (17): Tests removed or moved in Step 10 (AC10), Baseline Failures, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development(), test_core_holds_only_app_database_and_auth_settings(), test_core_imports_without_any_llm_variable_set() (+9 more)

### Community 48 - "test_profile_read_resume.py"
Cohesion: 0.17
Nodes (28): _content(), Image, make_pdf(), A PDF with one page per list. `encrypt` adds a standard security handler whose…, Rect, Text, ResumeUnreadableRefusal, test_a_long_resume_is_cut_at_the_cap_and_the_log_says_so() (+20 more)

### Community 49 - "retrieval_run_scores"
Cohesion: 0.18
Nodes (22): One retrieval case's outcome: the ranking by meaning and its metrics, the…, The run's averages, as the console prints them: an errored case counts as a…, retrieval_run_scores(), RetrievalRow, case(), CaseKind, parametrize, Profile cases in the retrieval eval (resume-aware-interview Step 9c; seam S5).… (+14 more)

### Community 50 - "DeepgramTranscriber"
Cohesion: 0.07
Nodes (46): _google_chat_model(), BaseChatModel, Attempted, What one call returned, plus how many attempts and how long it took (for the…, _DeepgramAdapter, T, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer() (+38 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.10
Nodes (52): ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself (+44 more)

### Community 52 - "test_generation_eval.py"
Cohesion: 0.13
Nodes (29): arm_of(), fill(), generated(), posted(), parametrize, `run_generation` as Langfuse experiment runs (langfuse-experiments Step 11;…, The console with each arm row's start_ms (wall-clock time) dropped, and without…, A recorded generation run: its sheet, key and traces file in tmp_path. (+21 more)

### Community 53 - "test_create_interview.py"
Cohesion: 0.17
Nodes (18): parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_different_users_each_keep_their_own_in_progress_session(), test_failure_while_saving_questions_rolls_everything_back() (+10 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.15
Nodes (36): 5. What can go wrong, fail(), error(), import_url(), _post(), long_posting(), page(), paste() (+28 more)

### Community 56 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (16): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal (+8 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.09
Nodes (54): group_requests(), The events of each request, oldest request first (the id is on every line of…, analyze_interview(), analyze_rollup(), _answer_growth(), _avg(), Bundle, _call_table() (+46 more)

### Community 58 - "test_ranking_verdict.py"
Cohesion: 0.09
Nodes (49): _check_verdict(), _group_verdict(), group_verdicts(), GroupVariety, GroupVerdict, _post_judgements(), _print_group_verdicts(), ranking_verdict() (+41 more)

### Community 59 - "User"
Cohesion: 0.03
Nodes (129): alias, AnswerControllerDep, The text-to-speech contract features code against, next to the speech-to-text…, ForbiddenError, Page, BaseModel, Offset pagination shared by every list endpoint, so clients see one query…, hash_password() (+121 more)

### Community 60 - "test_tracing_routes.py"
Cohesion: 0.14
Nodes (4): fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, traces()

### Community 61 - "bind_log_context"
Cohesion: 0.04
Nodes (64): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_room_token_issuer(), Built once at startup (app lifespan); None when LiveKit is not configured or…, Exception, Protocol, The live-voice contract features code against: a ticket to join one room, and…, The vendor failed to build or sign a room token. The message is generic: the… (+56 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.11
Nodes (26): PromptEntry, PromptRegistry, check(), main(), promote(), push(), Any, Exception (+18 more)

### Community 64 - "test_write.py"
Cohesion: 0.22
Nodes (19): contextvars, A Langfuse client stand-in for experiment runs: datasets, `run_experiment` and…, call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build() (+11 more)

### Community 65 - "test_retrieval_service.py"
Cohesion: 0.11
Nodes (48): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, NamedTuple, competencies(), embedder_for(), RetrievalService.retrieve with the candidate profile's query (resume-aware-… (+40 more)

### Community 66 - "test_rag_evals.py"
Cohesion: 0.07
Nodes (46): _non_negative_seconds(), _parser(), _positive(), ArgumentParser, build_sheet(), competencies_of(), Exception, _ranking() (+38 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (35): 5. What can go wrong, Synthetic résumé data and the scripted model shared by the profile tests (no…, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-… (+27 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.15
Nodes (43): case_set_problems(), _label_problems(), What is wrong with the labelled set, one message each (empty = fine). With…, Every expected and distractor note exists and is eligible for the case's role…, 5. What can go wrong, NotePools, case(), cells() (+35 more)

### Community 69 - "interviews_job_url_service.py"
Cohesion: 0.10
Nodes (35): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError (+27 more)

### Community 70 - "Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 71 - "LLMResult"
Cohesion: 0.05
Nodes (112): LLMResult, decide(), ChatModel, UUID, The decide step of an answer turn: the model suggests following up or moving…, At most two attempts within the decide cap; any failure means "next_question"…, The job-description summary (made once at interview start), on the LangChain…, ChatModel (+104 more)

### Community 72 - "Tracer"
Cohesion: 0.04
Nodes (48): AbstractContextManager, PromptSource, The Langfuse SDK client, for tooling in `ai` that manages prompts (the sync…, Send what is still buffered, then stop the background exporter. Called once at…, Tracer, ChatModel, ChatModel, Random (+40 more)

### Community 73 - "json"
Cohesion: 0.06
Nodes (63): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, ModelDecision, ModelEvidence, ModelQuestionScore (+55 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.16
Nodes (15): 5. What can go wrong, code(), fixture, parametrize, POST /interviews/{id}/live-token: a short-lived LiveKit token for one…, An owner with a started backend interview: (owner, session_id)., started(), test_a_foreign_and_a_missing_interview_are_the_same_404() (+7 more)

### Community 75 - "test_speech.py"
Cohesion: 0.08
Nodes (30): NamedTuple, The prepared line as one audio clip., SpokenLine, 5. What can go wrong, Review, test_any_other_speak_request_failure_is_a_server_error_not_a_crash(), test_every_configurable_encoding_has_a_media_type(), answered() (+22 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "CandidateProfile"
Cohesion: 0.19
Nodes (19): CandidateProfile, UUID, The user's stored profile for an interview prompt, read live (never copied onto…, ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple (+11 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.24
Nodes (13): _phone_or_keep(), The text with email addresses and phone numbers replaced by placeholders;…, scrub_contacts(), Match, parametrize, scrub_contacts: email addresses and phone numbers removed before the résumé…, test_a_plain_email_is_removed(), test_an_email_with_plus_dots_and_subdomains_is_removed() (+5 more)

### Community 79 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 80 - "interviews_report_render.py"
Cohesion: 0.15
Nodes (29): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+21 more)

### Community 81 - "interviews/conftest.py"
Cohesion: 0.03
Nodes (70): Per-user cap on live-token requests. One limiter instance per process (see…, Per-user caps on paid speech calls. One limiter instance per process: every…, BaseModel, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip., SynthesisResult, RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`. (+62 more)

### Community 82 - "FakeLangfuse"
Cohesion: 0.07
Nodes (24): 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Eval log (AI features only), Learn: Prompt registry (one place for prompt versions and routing), experiment() (+16 more)

### Community 83 - "_frame"
Cohesion: 0.10
Nodes (27): The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent, _error_event(), _event(), _frame(), AnswerEvent, BaseModel, NamedTuple (+19 more)

### Community 84 - "test_evals.py"
Cohesion: 0.08
Nodes (40): check_decision(), DecisionSummary, load_cases(), main(), pause_for(), _print_decisions(), Path, Correct = the labelled action (and the gap, when one is labelled). Over-probing… (+32 more)

### Community 85 - "hints_of"
Cohesion: 0.23
Nodes (13): hints_of(), mentions(), The hints on one case's result in Langfuse., test_a_cut_off_reply_hints_at_max_tokens_before_quality(), test_a_passing_case_has_no_hints(), test_a_provider_error_hints_that_it_is_not_a_quality_problem(), down(), down() (+5 more)

### Community 86 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.14
Nodes (16): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+8 more)

### Community 87 - "QuestionTurn"
Cohesion: 0.06
Nodes (44): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, An earlier question as the model would have written it. A follow-up was written…, MessageRole, interviewer_history(), interviewer_input_messages() (+36 more)

### Community 88 - "test_request_context.py"
Cohesion: 0.11
Nodes (10): asyncio, fastapi_responses, anyio_backend(), anyio, fixture, parametrize, test_a_log_line_after_the_request_is_outside_it(), test_concurrent_requests_and_streams_keep_their_own_context() (+2 more)

### Community 89 - "FakeProvider"
Cohesion: 0.15
Nodes (30): FakeProvider, long_case(), main(), noted(), parametrize, reply(), run_case(), test_a_langfuse_outage_does_not_change_the_write_run() (+22 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.14
Nodes (31): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+23 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "profile_evals.py"
Cohesion: 0.11
Nodes (27): pacer(), Local time, as the Langfuse list shows the run's start: the name and the…, `wait()` sleeps `pause` seconds on every call but the first. Called before each…, run_stamp(), case_scores(), CaseResult, EvalCase, load_cases() (+19 more)

### Community 93 - ".record_turn"
Cohesion: 0.08
Nodes (30): QuestionNotCurrentError, ActionKnown, The turn's final action, sent only once nothing can change it (a follow-up only…, Save one whole turn in one commit: advance the session, the answer, the…, Turn the outcome into rows and save the whole turn in one commit. `reaction` is…, Deviations from Plan, 4. How it works, Architecture & Design (+22 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "AnswerService"
Cohesion: 0.16
Nodes (15): InterviewerUnavailableError, Every LLM provider failed (or the reply was unusable) before a question could…, AnswerService, _elapsed_ms(), AnswerEvent, False when the session's questions were all stored up front (older sessions):…, For a turn that doesn't use the interviewer: a stored next question never…, The predefined acknowledgement for moving on (or completing). The id is set… (+7 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.09
Nodes (44): _embed(), ingest_corpus(), IngestCounts, IngestError, Exception, NamedTuple, Ingestion: turn the validated note chunks into stored rows with their…, Ingestion stopped; the message names the chunk (or the setting) and the reason,… (+36 more)

### Community 98 - "load_registry"
Cohesion: 0.12
Nodes (31): load_registry(), Path, StrEnum, _read(), Status, _entry(), ok(), fixture (+23 more)

### Community 99 - "Feature: Role-Based Access Control (single JWT)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Edge Cases, Feature: Role-Based Access Control (single JWT), Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 100 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 101 - "llm_contract.py"
Cohesion: 0.08
Nodes (38): anyio, as_chain(), log_switch(), BaseChatModel, Logger, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, A bare chat model (tests, a single provider) is a chain of one., One event per hand-over: provider names and the error class only, never text. (+30 more)

### Community 102 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 103 - "pytest"
Cohesion: 0.18
Nodes (9): pytest, parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions(), parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms() (+1 more)

### Community 104 - "exception_handlers.py"
Cohesion: 0.19
Nodes (22): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+14 more)

### Community 105 - "read_resume"
Cohesion: 0.16
Nodes (24): build_file(), The case as the file a candidate would upload. Hidden lines are white (PDF) or…, make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), read_resume(), ResumeUnsupportedRefusal, Run (+16 more)

### Community 106 - "test_feedback_evals.py"
Cohesion: 0.05
Nodes (76): wait(), Band, _band_check(), check_feedback(), criterion_spread(), feedback_dataset_items(), feedback_hints_for(), feedback_scores_for() (+68 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.11
Nodes (27): Call, _int(), _json_event(), LogEvent, parse_log(), NamedTuple, Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).… (+19 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+6 more)

### Community 110 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (24): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+16 more)

### Community 111 - "test_profile_extract.py"
Cohesion: 0.08
Nodes (35): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, Condense a long job description once, so later calls send less…, extract_profile(), ExtractionFailedError, ChatModel, Exception, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the… (+27 more)

### Community 112 - "Feature: Langfuse Tracing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: Langfuse Tracing, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "summarize_job_description"
Cohesion: 0.21
Nodes (16): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), llm_lines(), no_retry_waits(), fixture, parametrize, The job-description summary on the LangChain layer… (+8 more)

### Community 115 - "merge_note_rankings"
Cohesion: 0.13
Nodes (24): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview (+16 more)

### Community 116 - "profile_service.py"
Cohesion: 0.06
Nodes (45): ProfileExtractionFailedError, ProfileNotFoundError, Over the byte, page or unzipped-size limit of a résumé upload., Not a PDF or a Word document by its content (the file name is never trusted)., Encrypted, corrupt, scanned, too little text, or no usable profile in it., The model gave no valid profile after the retry, timed out, or the provider…, ResumeTooLargeError, ResumeUnreadableError (+37 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_stream_turn.py"
Cohesion: 0.16
Nodes (33): What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, FakeStream, NamedTuple, A scripted streamed reply: these chunks (each after `delay` seconds), then…, collect(), collect_failed(), follow_up_json() (+25 more)

### Community 120 - "run_generation"
Cohesion: 0.05
Nodes (64): final_line(), The console's last line: which Langfuse runs to open, or why nothing was…, ExperimentRun, NamedTuple, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,… (+56 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.15
Nodes (27): embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small…, 15 cases with the kinds the label rules require: most expect API design first;… (+19 more)

### Community 124 - "profile_schema.py"
Cohesion: 0.16
Nodes (26): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, BaseModel, The candidate profile: what a résumé becomes, what is stored, and what the API… (+18 more)

### Community 125 - "Implementation: Error Handling"
Cohesion: 0.17
Nodes (11): Baseline Failures, Implementation: Error Handling, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status, Suggested Commit (+3 more)

### Community 126 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links (+7 more)

### Community 127 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.20
Nodes (9): Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "Learnings: U5n — Make the notes help"
Cohesion: 0.15
Nodes (12): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04) (+4 more)

### Community 131 - "interviews_constants.py"
Cohesion: 0.09
Nodes (41): HeaderSplit, InterviewerReply, parse_streamed_reply(), NamedTuple, interviewer_v5's finished question text, checked like a v4 reply. It was…, interviewer_v5's `CATEGORY: <value>` first line (next-question mode), read…, split_header(), LevelGroup (+33 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.11
Nodes (34): _clean(), _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship() (+26 more)

### Community 134 - "Implementation Plan: U1 structlog (structured JSON logs)"
Cohesion: 0.17
Nodes (11): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U1 structlog (structured JSON logs), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 135 - "Blind ranking"
Cohesion: 0.06
Nodes (33): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid, Setup notes-qa-junior (+25 more)

### Community 136 - "Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)"
Cohesion: 0.33
Nodes (5): 1. Why it exists, 2. What it is, 3. When to use it, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "._next"
Cohesion: 0.22
Nodes (8): FakeChatReply, FakeStreamReply, handler(), AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 142 - "logging.py"
Cohesion: 0.02
Nodes (104): current_request_id(), _formatter(), _json(), _json_renderer(), Any, Path, The app's logging: structlog on top of the standard library's `logging`. Every…, Writes to whatever `sys.stderr` is at the time of the write (test runners and… (+96 more)

### Community 143 - "check_prompts"
Cohesion: 0.15
Nodes (27): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 4. How it works (+19 more)

### Community 144 - "InterviewQuestion"
Cohesion: 0.02
Nodes (146): ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, HistorySortColumn, The history columns GET /interviews sorts by; the values are the response's…, SessionStatus, SortDirection, InterviewMessage, InterviewQuestion (+138 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "Slices in detail"
Cohesion: 0.18
Nodes (11): Slice 10: Provider fallback chain, Slice 1: Answer → reply (no streaming), Slice 2: Prompts as data + injection safety, Slice 3: Structured follow-up decisions, Slice 4: SSE streaming, Slice 5: Evals (the habit, made repeatable), Slice 7: Eval maturity (trust the judge, catch regressions), Slice 9: Tool use and agents (+3 more)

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
Cohesion: 0.17
Nodes (11): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: U8a — LiveKit spike"
Cohesion: 0.11
Nodes (17): Baseline Failures, Changes Made, Check results, Completed Steps, Debug Log, Findings, Implementation: U8a — LiveKit spike, Links (+9 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.12
Nodes (28): embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job…, retrieval_lines() (+20 more)

### Community 156 - "ground_profile"
Cohesion: 0.19
Nodes (19): _appears(), ground_profile(), keep(), _normalized(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, The profile with every short item the source text does not contain dropped, and…, R6 result (run `20261206-121054`, `--arms S,O,R --repeat 2 --seed 2615`, gemini-3.5-flash-lite, 2026-12-06) (+11 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.13
Nodes (14): 9. Review gate (user), Baseline Failures, Changes Made, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links, Open Questions (+6 more)

### Community 159 - "decision"
Cohesion: 0.17
Nodes (26): 5. What can go wrong, Deviations from Plan, decision(), labelled_cases(), last_line(), The trace id the fake gives a case in the given repeat's run (write and stream…, The console lines but the last, with the measured latencies blanked., run_decide() (+18 more)

### Community 160 - "test_follow_ups.py"
Cohesion: 0.25
Nodes (17): answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries(), test_a_failed_follow_up_write_ends_the_turn_and_saves_nothing() (+9 more)

### Community 161 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 162 - "GoogleEmbedder"
Cohesion: 0.04
Nodes (71): EmbeddingResult, BaseModel, build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, GoogleEmbedder, The top-k eligible notes for one query vector that clear the threshold, most…, Case-by-case check (Langfuse), Scores (+63 more)

### Community 163 - "Implementation Steps"
Cohesion: 0.08
Nodes (23): Generation, Any, TraceLabels, The stream was closed before it finished (client left, or the turn's deadline…, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, A named step inside the current trace (a Langfuse `chain`): the generations and…, The code's verdict on one reply, as a Langfuse `guardrail` right after the…, One LLM call as Langfuse sees it. Ends exactly once; every method is safe to… (+15 more)

### Community 164 - "interviews_posting_summaries.py"
Cohesion: 0.19
Nodes (21): fill_summaries(), main(), ChatModel, Path, Saves the summary of each messy posting in `retrieval_eval_postings.json`…, The postings with a summary added where there was none, and one message per…, save_postings(), load_postings() (+13 more)

### Community 165 - "audio_container"
Cohesion: 0.28
Nodes (13): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+5 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "Implementation Plan: U8f — Live call screen"
Cohesion: 0.13
Nodes (14): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8f — Live call screen, Implementation Steps, Overview, Plan Review (+6 more)

### Community 169 - "test_start_with_profile.py"
Cohesion: 0.22
Nodes (17): 5. What can go wrong, embedder(), first_question(), profile_of(), fixture, Starting an interview with the candidate's profile (resume-aware-interview Step…, A synthetic profile whose every free-text field carries `marker`, so a leak…, sent() (+9 more)

### Community 170 - "topic_order_verdicts"
Cohesion: 0.21
Nodes (16): U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), parametrize, ranked(), U5d: which input cases keep the topic-order prompt, from the blind ranking of…, group -> (setups O is first in, setups S is first in); returns (firsts, groups)., test_a_resume_case_that_is_behind_blocks_the_shared_prompt_even_if_the_pool_is_won(), test_a_tie_or_a_loss_keeps_the_shipped_prompt() (+8 more)

### Community 171 - "test_prompt_sync.py"
Cohesion: 0.17
Nodes (18): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing() (+10 more)

### Community 172 - ".routes"
Cohesion: 0.12
Nodes (18): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+10 more)

### Community 173 - "ReadableRenderer"
Cohesion: 0.11
Nodes (17): _default_request_id(), _merge_request_fields(), Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), 1. Why it exists, 2. What it is (+9 more)

### Community 174 - ".load"
Cohesion: 0.15
Nodes (14): Path, Build every group from the environment and `env_file` (`None`: the environment…, fixture, `AiSettings` built from the env vars given, on top of a valid default provider;…, settings_with(), _settings(), _settings(), _import_ai_config() (+6 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.17
Nodes (11): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 177 - "profile_extract.py"
Cohesion: 0.09
Nodes (31): NamedTuple, What one summary call gave: the usable summary (None when it can't replace the…, SummaryOutcome, Extraction, NamedTuple, The extraction call: scrubbed résumé text in, a validated profile out (resume-…, clean_profile(), fit() (+23 more)

### Community 178 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.13
Nodes (14): 12. Measure, tune, document, Baseline Failures, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links (+6 more)

### Community 179 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): 13. Phase 2 real runs (yours), Baseline Failures, Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions (+6 more)

### Community 180 - "hint_for"
Cohesion: 0.20
Nodes (10): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the…, reason_codes(), test_a_rate_limit_hint_says_it_is_not_a_quality_problem(), test_every_other_failure_has_a_hint() (+2 more)

### Community 181 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 182 - "interviews_context.py"
Cohesion: 0.04
Nodes (84): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, ChatMessage, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, BuiltContext, ContextReport, _log() (+76 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "test_chat_contract.py"
Cohesion: 0.10
Nodes (32): GoogleSettings, Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones…, Build, StreamOutcome, _collect(), _gemini(), _gemini_stream() (+24 more)

### Community 185 - "test_realtime_livekit.py"
Cohesion: 0.20
Nodes (10): decode(), issuer(), fixture, The token the issuer signs, decoded with the test secret the way LiveKit would…, test_a_signing_failure_is_the_realtime_error_without_the_library_text(), test_identity_is_the_given_uuid_with_no_name_or_metadata(), test_no_create_list_admin_or_record_rights(), test_publishing_is_the_microphone_only_and_data_is_off() (+2 more)

### Community 186 - "_parse"
Cohesion: 0.40
Nodes (4): attempt(), _parse(), Response, The first channel's best transcript (blank for silence) and the reported audio…

### Community 187 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.17
Nodes (17): Baseline Failures, Test Results, Baseline Failures, Baseline Failures, Baseline Failures, budget(), llm_lines(), fixture (+9 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "interviews_feedback_evals.py"
Cohesion: 0.04
Nodes (67): ScoreResult, _Attempts, CallUsage, FeedbackGenerator, log_feedback_summary(), BaseModel, NamedTuple, T (+59 more)

### Community 190 - "test_tracing_lifespan.py"
Cohesion: 0.21
Nodes (6): The app lifespan runs the prompt check before anything else (prompt-registry…, The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 191 - "Feature: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview Feedback and Scoring (Slice 6), Functional, Goal, Non-Functional (+5 more)

### Community 193 - "test_reply_contract.py"
Cohesion: 0.26
Nodes (19): parse(), parametrize, reply(), test_a_bad_note_is_dropped_but_the_question_is_kept(), test_a_field_other_than_question_category_and_note_is_still_rejected(), test_a_follow_up_still_asks_one_question_only(), test_a_follow_up_that_repeats_an_earlier_follow_up_is_rejected(), test_a_question_already_asked_is_rejected_ignoring_case_and_spacing() (+11 more)

### Community 203 - "build_context_manager"
Cohesion: 0.10
Nodes (34): The labelled text the write call is asked for (the parser reads it back…, build_context_manager(), `prompts` maps a strategy name to a prompt version (the eval runner's --prompt,…, _pinned_context(), 8. Check your understanding, Acceptance Criteria, Blockers, Constraints (+26 more)

### Community 207 - "LlmSettings"
Cohesion: 0.24
Nodes (7): LlmSettings, model_validator, Self, 4. How it works, Final results (2026-11-29), field_validator, test_every_listed_vendor_is_a_typed_attribute_with_a_key_and_a_model()

### Community 210 - "parse_profile_reply"
Cohesion: 0.29
Nodes (16): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, parametrize, parse_profile_reply: the model's JSON -> a capped, cleaned CandidateProfile, or…, reply(), test_a_fenced_reply_is_read(), test_a_reply_outside_the_schema_is_invalid(), test_a_reply_that_is_not_one_json_object_is_invalid() (+8 more)

### Community 212 - "test_decide.py"
Cohesion: 0.29
Nodes (17): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build() (+9 more)

### Community 220 - "test_turn_unavailable.py"
Cohesion: 0.23
Nodes (12): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+4 more)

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

### Community 234 - "Feature: Start an Interview (backend)"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: Start an Interview (backend), Functional, Goal, Non-Functional, Out of Scope (+5 more)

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
Nodes (16): 9 -> 10. Stop: user-run comparison evals, Baseline Failures, Check results, Completed Steps, Current Step, Debug Log, Implementation: U3a LangChain foundation + first chains, Known Issues (+8 more)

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

### Community 244 - "test_speech_contracts.py"
Cohesion: 0.20
Nodes (13): anyio_backend(), _aura(), _deepgram(), _no_wait(), fixture, Response, One contract per speech protocol, run against the fake AND the real adapter (on…, synthesizers() (+5 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.07
Nodes (31): ProviderConfig, BaseModel, Speech-to-text (voice answers). The names do not share a prefix, so each field…, The speech vendor (Deepgram): one key and base URL serve both directions. No…, One listed provider, resolved from its vendor settings., SpeechSettings, SttSettings, 9. Go deeper / Still open (+23 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 249 - "typing"
Cohesion: 0.03
Nodes (123): anyio_to_thread, AiSettings, get_chat_model(), get_synthesizer(), get_tracer(), get_transcriber(), ChatModel, Request (+115 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 252 - "test_note_rubric_warnings.py"
Cohesion: 0.25
Nodes (13): header(), parametrize, Rubric checks at ingest (U5d step 1; AC1, EC1-EC3): a section judges an answer…, test_a_section_with_one_strong_and_one_weak_answer_has_no_warning(), test_each_problem_is_its_own_warning_and_the_section_is_still_ingested(), test_lowercase_words_in_a_sentence_are_not_answers(), test_neither_strong_nor_weak_is_one_warning_naming_both(), test_no_strong_answer_is_one_warning() (+5 more)

### Community 253 - "FeedbackSettings"
Cohesion: 0.29
Nodes (12): FeedbackSettings, End-of-interview feedback: a score call, then a write call, under one budget…, env(), fixture, MonkeyPatch, parametrize, Path, test_a_value_out_of_bounds_refuses_to_start() (+4 more)

### Community 255 - "test_layers.py"
Cohesion: 0.06
Nodes (53): ast, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+45 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+6 more)

### Community 257 - "failed"
Cohesion: 0.22
Nodes (13): Check, check_reply(), check_streamed_reply(), Rule checks for one reply. Text checks look at the parsed question, or at the…, check_reply for interviewer_v5's streamed format: the CATEGORY line, then the…, The checks on what the candidate would read, whatever the reply format., _text_checks(), Slice 6: Feedback and scoring (+5 more)

### Community 258 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 259 - "interviews_schema.py"
Cohesion: 0.05
Nodes (72): FeedbackStatus, MessageKind, Transcript item kinds: a question comes from interview_questions, the other two…, A feedback row's life: `generating` while a request holds it, then `generated`…, answer_out(), AnswerController, UUID, Answer turns: request -> AnswerService, domain result -> AnswerOut, and the… (+64 more)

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
Cohesion: 0.06
Nodes (33): Each active note's roles and levels, by note key: who can be given it (the eval…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding (+25 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "test_knowledge_postgres.py"
Cohesion: 0.07
Nodes (41): alembic_config, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin, InterviewSessionChunk, KnowledgeChunk, KnowledgeChunkScope, One (role, level) a chunk applies to. Rows instead of array columns, so the…, A reference note one interview was given at start: the same notes for every… (+33 more)

### Community 270 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

### Community 271 - "Implementation: U4 Prompt Registry"
Cohesion: 0.08
Nodes (20): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step (+12 more)

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions (+6 more)

### Community 273 - "test_ai_config.py"
Cohesion: 0.19
Nodes (37): env(), _google(), _load(), fixture, MonkeyPatch, parametrize, A clean AI environment, so a developer's real keys (shell or .env) never leak…, test_a_blank_deepgram_key_counts_as_unset() (+29 more)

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

### Community 295 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+5 more)

### Community 296 - "._generate"
Cohesion: 0.50
Nodes (3): Any, BaseMessage, ChatResult

### Community 297 - "FakeSdk"
Cohesion: 0.19
Nodes (6): Skills Consulted, Testing Strategy, Constraints, FakeSdk, The slice of the Langfuse SDK the sync uses. A label lives on one version of a…, The registry version that carries `label` on this prompt.

### Community 298 - "main"
Cohesion: 0.10
Nodes (28): render_text(), html_target(), main(), Path, Session, UUID, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order. (+20 more)

### Community 299 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 300 - "interviewer_v6.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 301 - "interviewer_v6_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 302 - "interviewer_v7.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 303 - "run_task"
Cohesion: 0.27
Nodes (13): console_number(), run_task(), test_a_failed_check_is_scored_false_with_its_detail(), test_a_provider_error_scores_the_case_failed_and_errored_with_the_class(), test_a_write_result_shows_the_reply_and_the_notes_but_no_expected_action(), test_a_write_run_per_repeat_carries_what_produced_it(), test_each_case_shows_what_was_judged(), test_every_check_is_scored_on_each_write_case() (+5 more)

### Community 304 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.09
Nodes (36): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, anyio_backend(), _Broken, code_of(), fixture (+28 more)

### Community 309 - "profile_resume_files.py"
Cohesion: 0.17
Nodes (11): _escape(), _fill(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, Color, docx, docx_oxml, docx_oxml_ns (+3 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.17
Nodes (11): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+3 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "Implementation Plan: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.17
Nodes (11): Architecture & Design, Decisions (grilled with the user), Implementation Plan: Eval runs in Langfuse (scores + datasets), Overview, Plan-defined criteria, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 316 - "Feature: U5d — Focus the questions"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions, Functional, Goal, Non-Functional (+6 more)

### Community 317 - "test_retry_budget.py"
Cohesion: 0.22
Nodes (9): anyio_backend(), Clock, fixture, The worst-case number of HTTP calls one logical call can make, across both…, Fake time: only the retry waits move it, so the HTTP calls themselves are…, run_decide(), test_a_transport_error_stops_the_reply_loop(), test_both_layers_fully_used_never_exceed_the_worst_case() (+1 more)

### Community 318 - "test_eval_runs.py"
Cohesion: 0.07
Nodes (44): _evaluation(), git_commit(), notes_fingerprint(), Any, CompletedProcess, Score, What every eval task moved onto Langfuse experiments shares (langfuse-…, Run every case once, in order, as one Langfuse experiment run; whatever the run… (+36 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "Implementation: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Deviations from Plan, Implementation: Eval runs in Langfuse (scores + datasets), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 322 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): Assumptions to verify (external system behaviour), Blockers, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.05
Nodes (34): Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines, U3b1 baselines (old call layer, before the interview calls move to LangChain) (+26 more)

### Community 325 - "u8a_summary.py"
Cohesion: 0.36
Nodes (7): main(), _p50(), _p90(), Path, Per-stage p50/p90 of one or more run files, measured turns only (saved and not…, summarize(), statistics

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "get_feedback_limiter"
Cohesion: 0.12
Nodes (10): get_feedback_limiter(), Tests swap in a fresh limiter so counts never leak between them., fresh_limiter(), owner(), fixture, Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, Fake wall clock for the claim token and the stale takeover., recording() (+2 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "InputCase"
Cohesion: 0.05
Nodes (47): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, _grouped(), _grouped_for(), GroupedSetup, load_grouped_setups(), _print_retrieval_modes(), The U5n set, sorted by id: the shared and U5a setups (with a job description,… (+39 more)

### Community 330 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.22
Nodes (8): Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy, Trade-offs & Rationale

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

### Community 335 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - "Implementation Plan: U5d — Focus the questions"
Cohesion: 0.17
Nodes (11): Approaches Considered, Blockers & Resolutions, Implementation Plan: U5d — Focus the questions, Moved to PM1 (post-MVP; not part of U5d), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Feature: Follow-up Questions (decide / write split)"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Follow-up Questions (decide / write split), Goal, Non-Functional, Out of Scope (+4 more)

### Community 341 - "LLMError"
Cohesion: 0.02
Nodes (110): LLMError, Exception, Base for every provider failure. `retryable` marks faults that may pass on…, _Call, _OutOfTime, BaseException, Logger, T (+102 more)

### Community 344 - "SafeFetcher"
Cohesion: 0.07
Nodes (30): _decode(), FetchedPage, FetchError, is_public_address(), BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach… (+22 more)

### Community 347 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 348 - "ProviderChatModel"
Cohesion: 0.29
Nodes (8): _message(), ProviderChatModel, AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult, `route` is one provider, or a function from the call's system prompt to the…

### Community 354 - "Langfuse Prompt Migration"
Cohesion: 0.18
Nodes (9): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), Constraints (+1 more)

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

### Community 365 - "Implementation Plan: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 368 - "Implementation Plan: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Goals and edge cases (stand-in for the spec), Implementation Plan: Three New Interview Roles (designer, qa, devops), Implementation Steps, Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 369 - "AI Engineering Upgrade Path (Cuewise)"
Cohesion: 0.22
Nodes (8): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, U5c: Eval-gated changes (moved out of U5 on 2026-12-06), U6: Langfuse evaluators (moved after the MVP on 2026-12-06)

### Community 370 - "done"
Cohesion: 0.05
Nodes (37): ErrorBody, BaseModel, done(), Affected Files & Patterns, 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me (+29 more)

### Community 371 - ".reply"
Cohesion: 0.18
Nodes (8): 6. Live runs and learnings (done), Current Step, _ms(), Exception, The stream ended without TurnSaved; `code` is TurnFailed's stable code (never…, The saved reaction, then the next question (or the closing line when the answer…, _spoken(), _TurnEndedBadly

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
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 376 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "LLMTimeoutError"
Cohesion: 0.07
Nodes (57): attempt(), invoke(), LLMBadResponseError, LLMRequestError, LLMTimeoutError, Other 4xx (bad key, bad request): retrying sends the same broken request again., A 200 whose body is unusable (not JSON, no choices, blank text). Not transient,…, _from_status() (+49 more)

### Community 380 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 381 - "Implementation: Langfuse Tracing"
Cohesion: 0.17
Nodes (11): Baseline Failures, Commit message suggestion, Completed Steps, Implementation: Langfuse Tracing, Known Issues, Links, Skills Consulted During Implementation, Status (+3 more)

### Community 382 - "url"
Cohesion: 0.07
Nodes (29): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+21 more)

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links (+6 more)

### Community 385 - "Learn: the live call screen (U8f)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 386 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+5 more)

### Community 387 - "U8a spike: LiveKit voice latency"
Cohesion: 0.40
Nodes (4): Runs, Setup (once), Summary, U8a spike: LiveKit voice latency

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "build_usage_report"
Cohesion: 0.35
Nodes (11): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums(), test_no_percentiles_without_llm_turns() (+3 more)

### Community 390 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.20
Nodes (9): Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 391 - "StreamedTurn"
Cohesion: 0.22
Nodes (7): parse_sse(), NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, Split a text/event-stream body into (event, data) pairs; returns them and the…, _stream(), StreamedTurn

### Community 392 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 395 - "Web"
Cohesion: 0.20
Nodes (5): fixture, Request, Response, The outside world of a test: which names resolve where, what each host serves,…, Web

### Community 396 - ".stream"
Cohesion: 0.31
Nodes (4): Step 11: `FakeProvider.stream`, ReasoningEffort, Reply, A text reply is streamed word by word; a FakeStream as scripted. An LLMError…

### Community 397 - "interviews_knowledge_ingest.py"
Cohesion: 0.08
Nodes (35): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), main(), _parser(), ArgumentParser, Session, Ingest the reference notes into the database (knowledge-base RAG). uv run… (+27 more)

### Community 398 - "prompt_template"
Cohesion: 0.25
Nodes (14): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, ChatPromptTemplate, parametrize, The shared prompt loader (prompt-registry AC9, EC13) and the text -> LangChain…, _system(), test_a_missing_variable_fails_before_any_model_call_naming_it(), test_an_empty_history_adds_no_messages() (+6 more)

### Community 399 - "Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 400 - "uuid"
Cohesion: 0.05
Nodes (15): Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), Base, portable_vector(), Column types shared by every module., A fixed-size vector column: pgvector's `vector(size)` on Postgres, a JSON list… (+7 more)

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

### Community 406 - "Implementation Plan: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Learning Log (`learnings.md`), Overview, Project Rules Applied, Ready to Implement (+2 more)

### Community 407 - "Learn: a ticket into one LiveKit room (U8b1 live token route)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: a ticket into one LiveKit room (U8b1 live token route)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 410 - "Implementation Plan: Langfuse Tracing"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 411 - "Implementation: U5d — Focus the questions"
Cohesion: 0.14
Nodes (13): 4 (done) → waiting for the maintainer, Baseline Failures, Current Step, Debug Log, Implementation: U5d — Focus the questions, Known Issues, Links, Open Questions (+5 more)

### Community 412 - "Implementation Plan: UUID primary keys"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: UUID primary keys, Overview, Project Rules Applied, Ready to Implement, Requirements (no spec; derived) -> Implementation (+2 more)

### Community 413 - "test_context_controller.py"
Cohesion: 0.36
Nodes (10): candidate_messages(), noted(), run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer(), test_notes_never_appear_in_responses_or_logs() (+2 more)

### Community 414 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.20
Nodes (9): Architecture & Design, Goals (standing in for the spec), Implementation Plan: Split interviews_dependencies.py by responsibility, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 415 - "TurnRecord"
Cohesion: 0.08
Nodes (22): Agent, AgentServer, ChatContext, ConversationItemAddedEvent, ModelSettings, _build_server(), entrypoint(), FloorTurns (+14 more)

### Community 416 - "Implementation Plan: U3a LangChain foundation + first chains"
Cohesion: 0.22
Nodes (8): Approaches Considered, Blockers & Resolutions, Implementation Plan: U3a LangChain foundation + first chains, Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation, Testing Strategy

### Community 417 - "test_job_description_summary.py"
Cohesion: 0.33
Nodes (6): parametrize, stored_session(), test_a_long_job_description_is_summarised_once_and_used_in_every_call(), test_a_short_or_missing_job_description_makes_no_extra_call(), test_an_unusable_summary_keeps_the_original_and_the_interview_starts(), test_summary_usage_is_logged_with_its_own_prompt_version()

### Community 418 - "Implementation Plan: U8a — LiveKit spike"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8a — LiveKit spike, Overview, Project Rules Applied, Ready to Implement (+2 more)

### Community 419 - "Review"
Cohesion: 0.25
Nodes (8): What a grouped arm sends on the stream route, chosen per write as the app does:…, u5n_arm_prompts(), Check results, Open findings: commands for you (R1, R2), R2 result (run `20261206-105258`, `--arms C,D --blocking --repeat 2 --seed 2614`, gemini-3.5-flash-lite, 2026-12-06), R6 plan (decided with the maintainer on 2026-12-06: tighten the rule in a v13 and re-test), Review, Traceability

### Community 420 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

### Community 421 - "Learn: A prompt registry with Langfuse Prompt Management (U4)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (+1 more)

### Community 422 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

### Community 423 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 424 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.25
Nodes (7): Approaches Considered, Blockers & Resolutions, Implementation Plan: U4 Prompt Registry, Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation

### Community 425 - "admin"
Cohesion: 0.29
Nodes (7): Project Conventions, Project Conventions, Acceptance Criteria, Acceptance Criteria, Acceptance Criteria, admin(), fixture

### Community 426 - "Langfuse Prompt Migration"
Cohesion: 0.33
Nodes (5): 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites

### Community 427 - "test_at_least_a_third_of_the_shipped_notes_are_not_drafted"
Cohesion: 0.33
Nodes (6): 9. Go deeper / Still open, Testing Strategy, Baseline Failures, Testing Strategy, Baseline Failures, test_at_least_a_third_of_the_shipped_notes_are_not_drafted()

### Community 428 - "._prepare"
Cohesion: 0.33
Nodes (5): LookupError, _NoInterview, Session, The test user has no in-progress interview (EC4: the last one just completed):…, Blocking (sync SQLAlchemy): runs in a worker thread. The session is closed here…

### Community 429 - "9b4e2d7c1a35_add_knowledge_chunks.py"
Cohesion: 0.40
Nodes (3): downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, pgvector_sqlalchemy

### Community 431 - "test_user_ids.py"
Cohesion: 0.70
Nodes (4): test_me_returns_the_uuid7_id(), test_registered_user_gets_a_uuid7_id(), test_users_list_ids_are_uuid7_in_creation_order(), _uuid7()

### Community 433 - "ResumeRefusal"
Cohesion: 0.50
Nodes (3): Exception, Why a file was refused; `reason` is short and machine-readable (logged, never…, ResumeRefusal

## Knowledge Gaps
- **1665 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1660 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3603 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **69 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `test_langchain_behaviour.py`, `FakeEmbedder`, `errors.py`, `test_feedback_turn.py`, `build_chat_model`, `test_summary_evals.py`, `Implementation: U4 Prompt Registry`, `InterviewQuestion`, `5. What can go wrong`, `test_feedback_endpoint.py`, `interviews_evals.py`, `Implementation Plan: U3a LangChain foundation + first chains`, `decision`, `test_chat.py`, `Implementation Steps`, `Completed Steps`, `interviews_rag_evals.py`, `FakeChatModel`, `test_prompt_sync.py`, `llm`, `test_generation_eval.py`, `interviews_context.py`, `test_ranking_verdict.py`, `Implementation Plan: Eval runs in Langfuse (scores + datasets)`, `test_tracing_routes.py`, `interviews_feedback_evals.py`, `test_eval_runs.py`, `prompts_sync.py`, `test_write.py`, `Implementation: Eval runs in Langfuse (scores + datasets)`, `Feature: Langfuse experiments for the interviews evals`, `test_profile_routes.py`, `test_tracing_lifespan.py`, `LLMResult`, `get_feedback_limiter`, `build_context_manager`, `FakeLangfuse`, `test_evals.py`, `test_decide.py`, `FakeProvider`, `test_prompt_store.py`, `profile_evals.py`, `AnswerService`, `llm_contract.py`, `test_feedback_evals.py`, `test_retrieval_eval.py`, `test_profile_extract.py`, `summarize_job_description`, `run_generation`, `typing`, `LLMTimeoutError`, `Implementation: Langfuse Tracing`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **Why does `AnswerService` connect `AnswerService` to `interviews_schema.py`, `interviews_constants.py`, `Reset`, `logging.py`, `InterviewQuestion`, `test_feedback_contract.py`, `interviews_evals.py`, `Implementation Plan: U8a — LiveKit spike`, `Learn: Layered architecture (route -> controller -> service -> repository)`, `JobRole`, `._prepare`, `User`, `bind_log_context`, `Implementation: U3b1 Interview calls on LangChain`, `LLMResult`, `Tracer`, `json`, `QuestionTurn`, `.record_turn`, `profile_service.py`, `test_stream_turn.py`, `typing`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Why does `InterviewSession` connect `InterviewQuestion` to `interviews_schema.py`, `test_interview_report.py`, `test_list_interviews.py`, `test_knowledge_postgres.py`, `uuid`, `get_logger`, `test_feedback_endpoint.py`, `test_follow_ups.py`, `test_job_description_summary.py`, `test_start_with_profile.py`, `main`, `test_transcribe.py`, `test_create_interview.py`, `test_start_llm.py`, `interviews_report.py`, `LLMResult`, `json`, `test_live_token.py`, `test_speech.py`, `test_answer_interview.py`, `test_turn_unavailable.py`, `AnswerService`, `test_knowledge_ingest.py`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 56 INFERRED edges - model-reasoned connections that need verification._
- **Are the 30 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Are the 64 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 64 INFERRED edges - model-reasoned connections that need verification._
- **Are the 100 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 100 INFERRED edges - model-reasoned connections that need verification._
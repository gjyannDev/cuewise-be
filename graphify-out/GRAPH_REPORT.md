# Graph Report - cuewise-be  (2026-12-06)

## Corpus Check
- 634 files · ~629,573 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 4, .example 1, .ini 1)

## Summary
- 8728 nodes · 24377 edges · 425 communities (355 shown, 70 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 4826 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1af74568`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- test_retry.py
- test_generation_arms.py
- test_interview_report.py
- errors.py
- User
- AnswerService
- test_job_url_utils.py
- build_chat_model
- test_summary_evals.py
- test_settings_base.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- test_answer_llm.py
- test_deepgram.py
- Learn: Settings in groups, owned by the code that uses them
- get_logger
- test_safe_fetch.py
- pagination.py
- Implementation: Prompt Registry
- cuewise-be
- decode_token
- test_profile_read_resume.py
- test_feedback_endpoint.py
- Feature: Interview History List (backend)
- _LostClaim
- test_profile_extract.py
- test_speech_contracts.py
- Feature: Context Management for the Interview LLM Calls
- FakeChatModel
- LLMBadResponseError
- RetrievalService
- test_profile_eval_metrics.py
- interviews_rag_evals.py
- parse_note
- test_chat_stream.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_chat_contract.py
- Blind ranking
- llm
- test_transcribe.py
- test_config.py
- profile_resume_files.py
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
- auth_model.py
- test_tracing_routes.py
- interviews_feedback_evals.py
- Rules
- prompts_sync.py
- interviews_voice_service.py
- FakeEmbedder
- Completed Steps
- test_profile_routes.py
- test_retrieval_case_set.py
- interviews_job_url_service.py
- ErrorResponse
- interviews_answer_service.py
- Tracer
- .acall
- InterviewSession
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- CandidateProfile
- scrub_contacts
- Langfuse
- interviews_report_render.py
- test_knowledge_postgres.py
- test_tracing.py
- interviews_answer_controller.py
- test_evals.py
- .stream
- How to evaluate an AI feature: from the command to the fix
- Feature: Interview Feedback and Scoring (Slice 6)
- test_answer_stream.py
- FakeProvider
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- test_profile_evals.py
- .record_turn
- Langfuse Observability
- Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted
- 5. What can go wrong
- test_knowledge_ingest.py
- load_registry
- profile_reply.py
- interviews_job_url_utils.py
- ReplyAttempts
- Implementation: Context Management for the Interview LLM Calls
- pytest
- exception_handlers.py
- read_resume
- test_feedback_evals.py
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- interviews_retrieve.py
- get_current_user
- Feature: Langfuse Tracing
- Langfuse
- Implementation: U2 — One tenacity retry policy for the AI call layer
- merge_note_rankings
- profile_route.py
- The fundamentals
- Langfuse Implementation Notes
- test_turn_unavailable.py
- FeedbackCaseResult
- test_request_context.py
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- Project
- app_logs
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- InterviewFeedback
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Learnings: U5n — Make the notes help
- QuestionCategory
- Judge Calibration
- profile_resume_utils.py
- build_usage_report
- Blind ranking
- hint_for
- Prompt Engineering
- Implementation: Split interviews_dependencies.py by responsibility
- Langfuse Implementation Notes
- interviews_schema.py
- tests/conftest.py
- check_prompts
- Feature: Langfuse experiments for the interviews evals
- Langfuse v4 project migration
- Judge Calibration
- Slices in detail
- Langfuse CI/CD
- Prompt Engineering
- Feature: Settings refactor (grouped, owned by their users)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: Agentic Workflow v2
- FeedbackEvalCase
- test_start_reference_notes.py
- Role
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- decision
- ._generate
- test_answer_with_profile.py
- test_reaction_pick.py
- Any
- Implementation Steps
- RateLimiter
- Implementation: LLM as the Interviewer (it asks the questions)
- types.py
- test_start_with_profile.py
- topic_order_verdicts
- test_prompt_sync.py
- Implementation Plan: U5d — Focus the questions
- setup_logging
- Implementation: U1 structlog (structured JSON logs)
- Blind ranking
- Implementation: Three New Interview Roles (designer, qa, devops)
- summarize_job_description
- Implementation: Follow-up Questions (decide / write split)
- Implementation: Langfuse experiments for the interviews evals
- case
- test_feedback_contract.py
- interviews_context.py
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- build_context_manager
- Transcriber
- CandidateProfileRow
- test_turn_budget.py
- Platform and DevOps practice
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- Implementation: Layered Modules (route -> controller -> service -> repository)
- Cuewise BE — Project Instructions
- users_utils.py
- test_reply_contract.py
- InterviewerInputs
- run_task
- parse_profile_reply
- test_write.py
- LLMServerError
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
- Settings
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- Implementation: Settings refactor (grouped, owned by their users)
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Feature: U1 structlog (structured JSON logs)
- interviews/conftest.py
- Feature: U5n — Make the notes help
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- test_note_rubric_warnings.py
- U0 baselines
- test_layers.py
- Feature: Job URL (Slice 8b)
- ._provider_call
- test_log_context.py
- JobRole
- Implementation: AI module restructure
- Implementation: U3b1 Interview calls on LangChain
- feedback_score_v1.md
- clock
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- test_context_controller.py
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
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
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
- feedback_out
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- Implementation Plan: UUID primary keys
- interviewer_v7_json.md
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Feature: U5d — Focus the questions
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- run_generation
- job_description_summary_v1.md
- job_description_summary_v2.md
- test_answer_interview.py
- test_llm_fixture.py
- Feature: LLM as the Interviewer (it asks the questions)
- Implementation: U3b2 — Retrieval on LangChain
- test_retry_budget.py
- Setup complete-behavioral-junior+resume
- RecordingClient
- Setup long-job-description-frontend-junior
- Learn: Knowledge-base RAG for the question writer (Slice 8a)
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- InterviewQuestion
- Implementation Plan: Job URL (Slice 8b)
- Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)
- Setup neither-devops-mid
- Setup notes-designer-mid
- Feature: Follow-up Questions (decide / write split)
- GoogleEmbedder
- SafeFetcher
- Learn: Résumé upload and the candidate profile (Slice 8c)
- profile_dependencies.py
- main.py
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- build_embedder
- Setup strong-backend-mid
- Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- Implementation Plan: Three New Interview Roles (designer, qa, devops)
- Slices in detail
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- Implementation Plan: Langfuse Tracing
- Implementation Plan: Start an Interview (backend)
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- test_list_users.py
- interviewer_v10.md
- interviewer_v9.md
- RetryPolicy
- Learn: Job URL import and SSRF (Slice 8b)
- Implementation: Langfuse Tracing
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- U5n: notes per input case vs the notes-on baseline
- KnowledgeRepository
- test_create_admin.py
- Embedder
- Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)
- U5d: topic order per input case vs U5n's shipped prompts
- split_sections
- test_shipped_corpus.py
- hints_of
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- ._covers_every_criterion
- Implementation Plan: U3a LangChain foundation + first chains
- LLMError
- Learn: LangChain as the call layer, one task at a time (U3a)
- interviews_knowledge_ingest.py
- Learn: A prompt registry with Langfuse Prompt Management (U4)
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- interviews_model.py
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- interviewer_v13_json.md
- Langfuse CI/CD
- Learn: Layered architecture (route -> controller -> service -> repository)
- test_me.py
- Review (2026-12-03, level: low)
- U2 (tenacity) vs. the U0 baseline
- U3b2 (retrieval on LangChain) vs. the baseline
- U3c (provider chain, question bank removed, old layer deleted) vs. the baseline
- profile_extract_v1.md
- Clock
- GoogleSettings
- lf

## God Nodes (most connected - your core abstractions)
1. `Tracer` - 186 edges
2. `FakeChatModel` - 183 edges
3. `FakeProvider` - 149 edges
4. `LLMError` - 142 edges
5. `JobRole` - 140 edges
6. `User` - 131 edges
7. `LLMResult` - 125 edges
8. `Level` - 119 edges
9. `LLMServerError` - 105 edges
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

## Communities (425 total, 70 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.07
Nodes (47): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, google_protobuf, google_rpc, langchain_google_genai, Any (+39 more)

### Community 1 - "test_retry.py"
Cohesion: 0.14
Nodes (42): anyio_lowlevel, parse_retry_after(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, 5. What can go wrong, anyio_backend(), Clock, fields(), make_policy() (+34 more)

### Community 2 - "test_generation_arms.py"
Cohesion: 0.11
Nodes (45): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, ProviderChatModel, `route` is one provider, or a function from the call's system prompt to the…, AlignedEmbedder, notes_of(), parametrize, The generation eval's arms D and E (resume-aware-interview Step 9a; seam S5).… (+37 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.10
Nodes (67): log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http() (+59 more)

### Community 4 - "errors.py"
Cohesion: 0.07
Nodes (46): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+38 more)

### Community 5 - "User"
Cohesion: 0.11
Nodes (45): alias, AnswerControllerDep, Permission, StrEnum, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), User, answer_question() (+37 more)

### Community 6 - "AnswerService"
Cohesion: 0.05
Nodes (57): InterviewerUnavailableError, ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, Every LLM provider failed (or the reply was unusable) before a question could…, log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, interviewer_inputs(), llm_question() (+49 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (41): extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, How many different job-ad terms the text contains; repeats count once., At most `limit` characters, cut at the last whitespace so no word is split;… (+33 more)

### Community 8 - "build_chat_model"
Cohesion: 0.12
Nodes (26): ProviderConfig, BaseModel, One listed provider, resolved from its vendor settings., build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in…, Implementation Steps, Assertion edits for renamed setting paths (AC10), primary() (+18 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (49): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+41 more)

### Community 10 - "test_settings_base.py"
Cohesion: 0.09
Nodes (42): LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., check_env_file(), BaseSettings, Base of every settings group. Several groups share one `.env`, so each ignores…, Fail naming every key of the `.env` file that no settings group reads (a… (+34 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (37): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+29 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "test_answer_llm.py"
Cohesion: 0.10
Nodes (22): 2. What it is, Learning Log (`learnings.md`), 5. What can go wrong, Known Follow-ups (story 3: Chat with the interviewer), Trade-offs & Rationale, db(), Fresh in-memory SQLite DB per test, wired into the app's get_db dependency., messages() (+14 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.10
Nodes (39): anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+31 more)

### Community 16 - "Learn: Settings in groups, owned by the code that uses them"
Cohesion: 0.12
Nodes (17): Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, SpeechSettings, SttSettings, TtsSettings, 1. Why it exists, 2. What it is (+9 more)

### Community 17 - "get_logger"
Cohesion: 0.09
Nodes (43): bind_log_context(), get_logger(), Logger, Adds fields to every later log line of the current request (or, outside a…, log_retrieval(), Which reference notes an interview got at start: mode, count, scores, how many…, render_text(), 5. What can go wrong (+35 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (39): FakeResolver, fetcher(), public(), parametrize, Request, Response, SSRF-safe fetch (Slice 8b). A fake resolver and a recording MockTransport stand…, Answers from a host -> addresses table; `then` gives a different answer on… (+31 more)

### Community 19 - "pagination.py"
Cohesion: 0.12
Nodes (18): Page, page_params(), BaseModel, Query, Offset pagination shared by every list endpoint, so clients see one query…, UsersController, get_controller(), get_service() (+10 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 26 - "decode_token"
Cohesion: 0.11
Nodes (33): InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, create_token(), decode_token(), Any (+25 more)

### Community 27 - "test_profile_read_resume.py"
Cohesion: 0.19
Nodes (25): _content(), Image, make_pdf(), A PDF with one page per list. `encrypt` adds a standard security handler whose…, Rect, Text, test_a_long_resume_is_cut_at_the_cap_and_the_log_says_so(), one_column() (+17 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.18
Nodes (37): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, 5. What can go wrong, happy(), interview(), post(), parametrize, POST and GET /api/v1/interviews/{id}/feedback: the end-to-end seam for the… (+29 more)

### Community 29 - "Feature: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal, Non-Functional (+5 more)

### Community 30 - "_LostClaim"
Cohesion: 0.67
Nodes (3): _LostClaim, Exception, Another request took the row over while this one ran: this one's writes are…

### Community 31 - "test_profile_extract.py"
Cohesion: 0.14
Nodes (24): ExtractionFailedError, Exception, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the…, extract(), no_retry_waits(), fixture, parametrize, `extract_profile` on the LangChain layer: structured output inside the existing… (+16 more)

### Community 32 - "test_speech_contracts.py"
Cohesion: 0.08
Nodes (24): BaseModel, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip., SynthesisResult, get_speech_limiter(), Tests swap in a fresh limiter so counts never leak between them., anyio_backend(), _aura() (+16 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.07
Nodes (76): NamedTuple, A structured call's outcome: the parsed object, or None with `error` saying why…, Structured, 5. What can go wrong, 5. What can go wrong, call(), chain(), anyio (+68 more)

### Community 35 - "LLMBadResponseError"
Cohesion: 0.12
Nodes (35): EmbeddingKind, EmbeddingSizeError, StrEnum, The embedding contract features code against, separate from the chat model. An…, A vector of another length than configured. Vectors of different sizes can't be…, Response, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, LLMBadResponseError (+27 more)

### Community 36 - "RetrievalService"
Cohesion: 0.03
Nodes (74): One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, A named step inside the current trace (a Langfuse `chain`): the generations and…, Step, Why vector mode fell back to filter mode (logged as…, RetrievalDegrade, EligibleChunk, NamedTuple, The k eligible chunks embedded with `model` that are most similar to the query,… (+66 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.09
Nodes (50): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+42 more)

### Community 38 - "interviews_rag_evals.py"
Cohesion: 0.05
Nodes (69): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, ArmInterview, ArmSummary, _check_verdict(), generation_run_scores(), _generation_scores(), _group_verdict() (+61 more)

### Community 39 - "parse_note"
Cohesion: 0.10
Nodes (38): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, load_corpus(), parse_note(), ParsedNote (+30 more)

### Community 40 - "test_chat_stream.py"
Cohesion: 0.12
Nodes (33): 1. Why it exists, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Still open, Learn: the interview calls on LangChain (U3b1), _gemini(), anyio_backend() (+25 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_chat_contract.py"
Cohesion: 0.12
Nodes (28): Build, StreamOutcome, _collect(), _fake(), _fake_stream(), _gemini_stream(), Profile, AIMessageChunk (+20 more)

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "llm"
Cohesion: 0.05
Nodes (80): log_switch(), Logger, One event per hand-over: provider names and the error class only, never text., complete_chat(), complete_structured(), Any, ChatModel, Runnable (+72 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.11
Nodes (16): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_125_s_or_an_unreported_duration_is_accepted(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415() (+8 more)

### Community 47 - "test_config.py"
Cohesion: 0.15
Nodes (19): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, subprocess, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development() (+11 more)

### Community 48 - "profile_resume_files.py"
Cohesion: 0.17
Nodes (11): _escape(), _fill(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build…, Color, docx, docx_oxml, docx_oxml_ns (+3 more)

### Community 49 - "retrieval_run_scores"
Cohesion: 0.15
Nodes (25): distractor_outranks(), _print_retrieval_row(), One retrieval case's outcome: the ranking by meaning and its metrics, the…, The run's averages, as the console prints them: an errored case counts as a…, True when a distractor sits above the best expected note in the full ranking…, retrieval_run_scores(), RetrievalRow, case() (+17 more)

### Community 50 - "DeepgramTranscriber"
Cohesion: 0.07
Nodes (42): _google_chat_model(), BaseChatModel, _DeepgramAdapter, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer(), build_transcriber(), Speech-to-text for voice answers; None without a key. Never traced: audio and…, Text-to-speech for the interviewer's voice; None without a key (the interview… (+34 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.08
Nodes (62): 1. Why it exists, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split), decide() (+54 more)

### Community 52 - "test_generation_eval.py"
Cohesion: 0.10
Nodes (35): Slice 6: Feedback and scoring, Edge Cases, Test Results, arm_of(), corpus(), fill(), generated(), lf() (+27 more)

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
Nodes (62): Call, group_requests(), _int(), NamedTuple, The events of each request, oldest request first (the id is on every line of…, One `llm_call` line, with the size the context builder estimated for its input…, One HTTP request that touched an interview: the start, or one answer., Turn (+54 more)

### Community 58 - "test_ranking_verdict.py"
Cohesion: 0.12
Nodes (39): group_verdicts(), GroupVariety, _print_group_verdicts(), ranking_verdict(), RankingReport, A U5n sheet: the verdict and topic variety of each input case, from the run's…, Do the notes help? Shown only when the notes arm (C) was ranked first in…, A group's topic variety: per arm, the mean over its setups of the distinct… (+31 more)

### Community 59 - "auth_model.py"
Cohesion: 0.08
Nodes (44): ConflictError, permissions_for(), The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role, AuthController, Request -> service call, domain result -> response schema., get_controller(), get_service() (+36 more)

### Community 60 - "test_tracing_routes.py"
Cohesion: 0.13
Nodes (5): Tips, fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, traces()

### Community 61 - "interviews_feedback_evals.py"
Cohesion: 0.04
Nodes (117): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, assess_evidence(), build_threads(), _check_lengths() (+109 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.08
Nodes (33): placeholders(), PromptEntry, PromptRegistry, Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, PromptSource, check(), main() (+25 more)

### Community 64 - "interviews_voice_service.py"
Cohesion: 0.08
Nodes (31): NotFoundError, SessionNotInProgressError, Response, UUID, The interview voice adapter, HTTP side: request -> VoiceService, domain result…, The clip with the media type the synthesizer reported, never a hardcoded one.…, VoiceController, POST /interviews/{id}/transcriptions: what the candidate said, for them to… (+23 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.11
Nodes (46): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, competencies() (+38 more)

### Community 66 - "Completed Steps"
Cohesion: 0.08
Nodes (52): _non_negative_seconds(), _parser(), _positive(), ArgumentParser, build_sheet(), competencies_of(), filter_baseline(), Collection (+44 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.08
Nodes (75): fill_summaries(), main(), ChatModel, Path, The postings with a summary added where there was none, and one message per…, save_postings(), case_set_problems(), ExtraSetup (+67 more)

### Community 69 - "interviews_job_url_service.py"
Cohesion: 0.11
Nodes (36): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, JobTextFormat, Which clipboard copy the client sent: the HTML one when the browser has it (its… (+28 more)

### Community 70 - "ErrorResponse"
Cohesion: 0.04
Nodes (55): ErrorResponse, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied, Ready to Implement (+47 more)

### Community 71 - "interviews_answer_service.py"
Cohesion: 0.07
Nodes (80): Interviewer, Deadline, _decision_label(), fail_undecided(), plan_write(), UUID, The code's say over an answer turn: the shared deadline, the follow-up cap and…, The decide call gave no usable decision: the turn ends here, before a write… (+72 more)

### Community 72 - "Tracer"
Cohesion: 0.05
Nodes (45): Any, TraceLabels, Send what is still buffered, then stop the background exporter. Called once at…, Tracer, ChatModel, The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage() (+37 more)

### Community 73 - ".acall"
Cohesion: 0.11
Nodes (18): _Call, _OutOfTime, T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync…, The same rules for an async attempt; waits are awaited, so the event loop stays…, Log why a stamped error ends the call. Public for the stream, whose failure…, The state of one call (its start, budget, attempt count and event label). Built…, Stop when the coming wait would end at or past the call's budget. tenacity runs… (+10 more)

### Community 74 - "InterviewSession"
Cohesion: 0.13
Nodes (17): InterviewSession, message_count(), fixture, parametrize, An owner with a started 3-question interview: (owner, session_id, first…, started(), test_a_future_question_is_not_current_either(), test_any_question_but_the_current_one_is_the_same_409() (+9 more)

### Community 75 - "test_speech.py"
Cohesion: 0.11
Nodes (21): 5. What can go wrong, answered(), assert_hidden(), code(), fixture, GET /interviews/{id}/questions/{qid}/speech and /messages/{mid}/speech: the…, An owner with a started backend interview: (owner, session_id, first question)., The first question answered: (owner, session_id, q1, the reaction, q2). (+13 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "CandidateProfile"
Cohesion: 0.13
Nodes (25): CandidateProfile, BaseModel, The candidate profile: what a résumé becomes, what is stored, and what the API…, The multipart upload: exactly one part, `file`. Extra form fields are refused., ResumeUploadIn, ExpectedProfile, _key(), ProfileScore (+17 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.16
Nodes (18): _appears(), keep(), _normalized(), _phone_or_keep(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, The text with email addresses and phone numbers replaced by placeholders;…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, scrub_contacts() (+10 more)

### Community 79 - "Langfuse"
Cohesion: 0.10
Nodes (18): Credentials, Discovery, Install, Langfuse CLI Reference, Skill Feedback, Submission options, 1. Langfuse API via CLI, 2. Langfuse Documentation (+10 more)

### Community 80 - "interviews_report_render.py"
Cohesion: 0.15
Nodes (28): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+20 more)

### Community 81 - "test_knowledge_postgres.py"
Cohesion: 0.09
Nodes (31): alembic_config, KnowledgeChunk, _eligible(), Store one chunk with its scopes, retiring the row it replaces, in one commit (a…, Active chunks scoped to this role (or every role) and this level. Role and…, cosine_similarity(), 1 = same direction (same meaning), 0 = unrelated, -1 = opposite. Length is…, cuewise-be (+23 more)

### Community 82 - "test_tracing.py"
Cohesion: 0.04
Nodes (33): 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Eval log (AI features only), Learn: Prompt registry (one place for prompt versions and routing), client() (+25 more)

### Community 83 - "interviews_answer_controller.py"
Cohesion: 0.13
Nodes (29): answer_out(), _error_event(), _event(), _frame(), AnswerEvent, BaseModel, Answer turns: request -> AnswerService, domain result -> AnswerOut, and the…, _reaction_out() (+21 more)

### Community 84 - "test_evals.py"
Cohesion: 0.10
Nodes (39): Check, check_decision(), check_reply(), check_streamed_reply(), EvalCase, load_cases(), pause_for(), BaseModel (+31 more)

### Community 85 - ".stream"
Cohesion: 0.31
Nodes (4): Tests Pending, ReasoningEffort, Reply, A text reply is streamed word by word; a FakeStream as scripted. An LLMError…

### Community 86 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.14
Nodes (16): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+8 more)

### Community 87 - "Feature: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Feature: Interview Feedback and Scoring (Slice 6), Functional, Goal, Non-Functional, Out of Scope (+4 more)

### Community 88 - "test_answer_stream.py"
Cohesion: 0.06
Nodes (38): 5. What can go wrong, 6. Try it yourself, Deviations from Plan, closed_soon(), Whether a vendor stream closed within `ticks` event-loop turns after the caller…, FakeStream, NamedTuple, A scripted streamed reply: these chunks (each after `delay` seconds), then… (+30 more)

### Community 89 - "FakeProvider"
Cohesion: 0.15
Nodes (30): FakeProvider, long_case(), main(), noted(), reply(), run_case(), test_a_langfuse_outage_does_not_change_the_write_run(), test_a_negative_pause_is_refused() (+22 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.13
Nodes (32): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+24 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "test_profile_evals.py"
Cohesion: 0.14
Nodes (18): build_file(), EvalCase, load_cases(), run_one(), _print_case(), BaseModel, ChatModel, Path (+10 more)

### Community 93 - ".record_turn"
Cohesion: 0.05
Nodes (53): QuestionNotCurrentError, The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent, Save one whole turn in one commit: advance the session, the answer, the…, AnswerOut, Turn the outcome into rows and save the whole turn in one commit. `reaction` is…, done(), Deviations from Plan (+45 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.09
Nodes (20): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+12 more)

### Community 96 - "5. What can go wrong"
Cohesion: 0.12
Nodes (20): 5. What can go wrong, fastapi_testclient, in_temp_dir(), fixture, MonkeyPatch, parametrize, Path, Server startup refuses an unknown or misspelled key in `.env`, naming it (spec… (+12 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.26
Nodes (19): active(), corpus(), FailingOn, interview(), ingest_corpus: idempotent ingestion of the reference notes (knowledge-base-rag…, Fails on the n-th embed call (1-based), then works again., rows(), run() (+11 more)

### Community 98 - "load_registry"
Cohesion: 0.12
Nodes (31): load_registry(), Path, StrEnum, _read(), Status, _entry(), ok(), fixture (+23 more)

### Community 99 - "profile_reply.py"
Cohesion: 0.12
Nodes (25): clean_profile(), fit(), ModelProfile, ModelProject, ModelRole, BaseModel, The contract for the profile-extraction reply, and the check that enforces it.…, A schema-valid reply made safe to store: trimmed and cut to the caps, blanks… (+17 more)

### Community 100 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 101 - "ReplyAttempts"
Cohesion: 0.19
Nodes (13): The attempt header the four reply loops share: decide, write, write stream and…, Iterate to get `(attempt, seconds_left)` for each reply attempt that may start.…, ReplyAttempts, clock_of(), parametrize, The attempt header the four reply loops share (decide, write, write stream,…, `time_left` returning each value in turn., test_a_cancellation_in_the_loop_body_is_not_swallowed() (+5 more)

### Community 102 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 103 - "pytest"
Cohesion: 0.17
Nodes (12): pytest, parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text(), parametrize, stored_session() (+4 more)

### Community 104 - "exception_handlers.py"
Cohesion: 0.17
Nodes (24): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+16 more)

### Community 105 - "read_resume"
Cohesion: 0.13
Nodes (32): make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), _clean(), Exception, NamedTuple, Why a file was refused; `reason` is short and machine-readable (logged, never…, _read_docx() (+24 more)

### Community 106 - "test_feedback_evals.py"
Cohesion: 0.16
Nodes (19): Grader, main(), Step 8 of the feedback plan: the feedback eval task (`--task feedback`). The…, A fake provider: scores every criterion `value`, quoting the start of each…, _result(), run_main(), scores_on(), test_a_langfuse_outage_does_not_change_the_run() (+11 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.19
Nodes (18): _json_event(), LogEvent, parse_log(), Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).…, The requests that logged this session, oldest first: the start, then one…, Reads both log formats, so a log that rotated mid-change (`app.log.1` text,…, _split_fields() (+10 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (24): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+16 more)

### Community 111 - "get_current_user"
Cohesion: 0.11
Nodes (22): ForbiddenError, get_current_user(), Route guard: the caller's DB role must be one of `roles`. Use for coarse gates…, check(), require_roles(), check(), AuthServiceDep, bearer_scheme (+14 more)

### Community 112 - "Feature: Langfuse Tracing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: Langfuse Tracing, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.12
Nodes (15): 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U2 — One tenacity retry policy for the AI call layer, Known Issues (+7 more)

### Community 115 - "merge_note_rankings"
Cohesion: 0.07
Nodes (41): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview (+33 more)

### Community 116 - "profile_route.py"
Cohesion: 0.14
Nodes (16): _out(), ProfileController, The signed-in user's résumé profile: request -> ProfileService, stored row ->…, delete_profile(), get_profile(), post, ProfileUser, A PDF or Word résumé (multipart part `file`, up to 2 MB and 5 pages) becomes… (+8 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_turn_unavailable.py"
Cohesion: 0.26
Nodes (11): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+3 more)

### Community 120 - "FeedbackCaseResult"
Cohesion: 0.16
Nodes (19): criterion_spread(), feedback_hints_for(), feedback_trace_output(), FeedbackCaseResult, level_gap_check(), _print_case(), The pair's check, or None when there is nothing to compare: no pair, or either…, Per case: the largest gap between the highest and lowest score any one… (+11 more)

### Community 121 - "test_request_context.py"
Cohesion: 0.08
Nodes (15): Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, asyncio, Architecture & Design, fastapi_responses, Receive, Scope (+7 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.15
Nodes (27): embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small…, 15 cases with the kinds the label rules require: most expect API design first;… (+19 more)

### Community 124 - "Project"
Cohesion: 0.22
Nodes (20): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, Testing Strategy, _profile() (+12 more)

### Community 125 - "app_logs"
Cohesion: 0.04
Nodes (52): current_request_id(), Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement (+44 more)

### Community 126 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.13
Nodes (14): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links, Open Questions (+6 more)

### Community 127 - "InterviewFeedback"
Cohesion: 0.14
Nodes (17): InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, The first claim of an interview's feedback. False when another request inserted…, Edge Cases, rows(), rows_of(), test_a_fresh_generating_row_answers_409(), test_a_second_post_returns_the_stored_feedback_with_no_llm_call() (+9 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "Learnings: U5n — Make the notes help"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04) (+5 more)

### Community 131 - "QuestionCategory"
Cohesion: 0.03
Nodes (118): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, ModelDecision, ModelEvidence, ModelQuestionScore (+110 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.11
Nodes (28): Limits, thresholds and messages of the résumé upload (resume-upload spec)., _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship() (+20 more)

### Community 134 - "build_usage_report"
Cohesion: 0.35
Nodes (11): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums(), test_no_percentiles_without_llm_turns() (+3 more)

### Community 135 - "Blind ranking"
Cohesion: 0.06
Nodes (33): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid, Setup notes-qa-junior (+25 more)

### Community 136 - "hint_for"
Cohesion: 0.17
Nodes (12): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the…, reason_codes(), test_a_rate_limit_hint_says_it_is_not_a_quality_problem(), test_every_other_failure_has_a_hint() (+4 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "interviews_schema.py"
Cohesion: 0.06
Nodes (62): PageParams, NamedTuple, HistorySortColumn, The history columns GET /interviews sorts by; the values are the response's…, SessionStatus, SortDirection, interview_out(), InterviewsController (+54 more)

### Community 142 - "tests/conftest.py"
Cohesion: 0.05
Nodes (49): hash_password(), list_users(), PageDep, CurrentUserDep, Affected Files & Patterns, pwdlib, sqlalchemy_pool, structlog (+41 more)

### Community 143 - "check_prompts"
Cohesion: 0.15
Nodes (27): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 4. How it works (+19 more)

### Community 144 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional (+6 more)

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

### Community 150 - "Feature: Settings refactor (grouped, owned by their users)"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: Settings refactor (grouped, owned by their users), Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 151 - "Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?), Links, Open Questions (+6 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "FeedbackEvalCase"
Cohesion: 0.13
Nodes (14): Band, feedback_dataset_items(), FeedbackEvalCase, load_feedback_cases(), Any, BaseModel, model_validator, Path (+6 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.11
Nodes (29): embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job…, retrieval_lines() (+21 more)

### Community 156 - "Role"
Cohesion: 0.24
Nodes (17): Role, ground_profile(), The profile with every short item the source text does not contain dropped, and…, max_profile(), Every list full and every field at its cap: the largest profile 8c can store., test_a_profile_start_embeds_both_queries_in_one_call_and_notes_outlive_a_profile_delete(), profile(), parametrize (+9 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - "decision"
Cohesion: 0.17
Nodes (27): 5. What can go wrong, Deviations from Plan, decision(), labelled_cases(), last_line(), The trace id the fake gives a case in the given repeat's run (write and stream…, The console lines but the last, with the measured latencies blanked., run_decide() (+19 more)

### Community 161 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 162 - "test_reaction_pick.py"
Cohesion: 0.10
Nodes (24): pick_reaction(), Random, A predefined, neutral acknowledgement for the answer just given; never the same…, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Learning Log (`learnings.md`) (+16 more)

### Community 163 - "Any"
Cohesion: 0.03
Nodes (57): AbstractContextManager, Any, TraceLabels, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Create the dataset if needed and upsert its items (each carries its own `id`,…, The Langfuse SDK client, for tooling in `ai` that manages prompts (the sync…, The code's verdict on one reply, as a Langfuse `guardrail` right after the… (+49 more)

### Community 164 - "Implementation Steps"
Cohesion: 0.18
Nodes (18): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, attempt() (+10 more)

### Community 165 - "RateLimiter"
Cohesion: 0.07
Nodes (33): Per-user caps on paid speech calls. One limiter instance per process: every…, RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., RateLimiter, In-memory fixed-window rate limiting for sensitive endpoints. Per process only:…, Count one request for `key`: None when allowed, else whole seconds until its…, get_transcription_limiter(), _per_user_limit() (+25 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "types.py"
Cohesion: 0.18
Nodes (8): downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, portable_vector(), Column types shared by every module., A fixed-size vector column: pgvector's `vector(size)` on Postgres, a JSON list…, pgvector_sqlalchemy, sqlalchemy_types, TypeEngine

### Community 169 - "test_start_with_profile.py"
Cohesion: 0.22
Nodes (17): 5. What can go wrong, embedder(), first_question(), profile_of(), fixture, Starting an interview with the candidate's profile (resume-aware-interview Step…, A synthetic profile whose every free-text field carries `marker`, so a leak…, sent() (+9 more)

### Community 170 - "topic_order_verdicts"
Cohesion: 0.07
Nodes (37): _arm_pins(), PinnedPrompts, Versions an arm pins on the stream route's variants; None leaves a variant on…, The versions an arm pins; None sends what the registry routes., U5d: which input cases keep the topic-order prompt, from the blind ranking of…, run_one(), topic_order_verdicts(), 4. How it works (+29 more)

### Community 171 - "test_prompt_sync.py"
Cohesion: 0.21
Nodes (15): parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing(), test_check_exits_non_zero_on_edited_text_naming_route_and_version_and_writes_nothing(), test_check_reports_a_routed_version_that_was_never_pushed() (+7 more)

### Community 172 - "Implementation Plan: U5d — Focus the questions"
Cohesion: 0.07
Nodes (29): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+21 more)

### Community 173 - "setup_logging"
Cohesion: 0.06
Nodes (33): _default_request_id(), _formatter(), _json(), _json_renderer(), _merge_request_fields(), Any, Path, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything… (+25 more)

### Community 174 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.15
Nodes (12): Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links, Open Questions (+4 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.15
Nodes (12): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 177 - "summarize_job_description"
Cohesion: 0.21
Nodes (16): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), llm_lines(), no_retry_waits(), fixture, parametrize, The job-description summary on the LangChain layer… (+8 more)

### Community 178 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 179 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.15
Nodes (12): 13. Phase 2 real runs (yours), Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+4 more)

### Community 180 - "case"
Cohesion: 0.21
Nodes (15): feedback_scores_for(), (name, value, comment) per check, plus `valid_reply` and `case_passed`. An…, case(), run_feedback_case(), test_a_case_in_its_band_passes_every_check(), test_a_provider_error_is_the_cases_error(), test_an_errored_case_scores_only_validity_and_the_verdict(), test_quotes_rejected_on_both_attempts_make_the_case_an_error() (+7 more)

### Community 181 - "test_feedback_contract.py"
Cohesion: 0.07
Nodes (52): parse_score_reply(), The score call's closed JSON, checked against the interview it scored. Raises…, Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Failures (+44 more)

### Community 182 - "interviews_context.py"
Cohesion: 0.03
Nodes (121): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, ChatMessage, One turn of the conversation sent to the model. The model keeps no memory:…, BuiltContext, NamedTuple, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput (+113 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "build_context_manager"
Cohesion: 0.10
Nodes (34): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, The labelled text the write call is asked for (the parser reads it back…, build_context_manager(), `prompts` maps a strategy name to a prompt version (the eval runner's --prompt,…, SummaryInputs, _pinned_context(), Acceptance Criteria (+26 more)

### Community 185 - "Transcriber"
Cohesion: 0.06
Nodes (34): get_synthesizer(), get_transcriber(), Request, Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when no Deepgram key is configured…, Protocol, `audio` is a whole recording in a container the vendor detects itself (WebM,…, Transcriber (+26 more)

### Community 186 - "CandidateProfileRow"
Cohesion: 0.21
Nodes (9): CandidateProfileRow, A user's résumé profile: at most one per user (the unique user_id is the…, ProfileRepository, datetime, Session, UUID, End the read transaction before the slow model call, so no connection sits idle…, The user's one profile, inserted or replaced in one commit. Select-then-write… (+1 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.29
Nodes (10): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds(), test_a_write_retry_is_skipped_below_the_retry_minimum() (+2 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 190 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 191 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 193 - "test_reply_contract.py"
Cohesion: 0.26
Nodes (19): parse(), parametrize, reply(), test_a_bad_note_is_dropped_but_the_question_is_kept(), test_a_field_other_than_question_category_and_note_is_still_rejected(), test_a_follow_up_still_asks_one_question_only(), test_a_follow_up_that_repeats_an_earlier_follow_up_is_rejected(), test_a_question_already_asked_is_rejected_ignoring_case_and_spacing() (+11 more)

### Community 203 - "InterviewerInputs"
Cohesion: 0.05
Nodes (76): estimate_tokens(), Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, Task, InterviewerInputs, Plain values for one interviewer or decide call. (+68 more)

### Community 207 - "run_task"
Cohesion: 0.29
Nodes (12): console_number(), run_task(), test_a_failed_check_is_scored_false_with_its_detail(), test_a_write_result_shows_the_reply_and_the_notes_but_no_expected_action(), test_a_write_run_per_repeat_carries_what_produced_it(), test_each_case_shows_what_was_judged(), test_every_check_is_scored_on_each_write_case(), test_stream_shares_the_write_dataset_but_runs_as_its_own_task() (+4 more)

### Community 210 - "parse_profile_reply"
Cohesion: 0.29
Nodes (16): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, parametrize, parse_profile_reply: the model's JSON -> a capped, cleaned CandidateProfile, or…, reply(), test_a_fenced_reply_is_read(), test_a_reply_outside_the_schema_is_invalid(), test_a_reply_that_is_not_one_json_object_is_invalid() (+8 more)

### Community 212 - "test_write.py"
Cohesion: 0.30
Nodes (16): call_lines(), inputs(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category() (+8 more)

### Community 220 - "LLMServerError"
Cohesion: 0.04
Nodes (79): Any, LLMRateLimitError, LLMRequestError, LLMServerError, LLMTimeoutError, 5xx or a dropped connection: the provider's side failed., Other 4xx (bad key, bad request): retrying sends the same broken request again., _from_status() (+71 more)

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
Cohesion: 0.17
Nodes (11): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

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

### Community 244 - "Settings"
Cohesion: 0.10
Nodes (25): App, database and auth settings. Every other group lives with its owner: the AI…, Settings, env_names(), The environment variable names a settings group reads: the field's alias, or…, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions (+17 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.06
Nodes (32): LlmSettings, model_validator, Path, Self, Build every group from the environment and `env_file` (`None`: the environment…, load_subgroups(), Any, BaseModel (+24 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 249 - "interviews/conftest.py"
Cohesion: 0.06
Nodes (42): Affected Files & Patterns, answer(), _answer(), anyio_backend(), as_v5_text(), _decision_json(), delete_profile(), _llm_by_default() (+34 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 252 - "test_note_rubric_warnings.py"
Cohesion: 0.25
Nodes (13): header(), parametrize, Rubric checks at ingest (U5d step 1; AC1, EC1-EC3): a section judges an answer…, test_a_section_with_one_strong_and_one_weak_answer_has_no_warning(), test_each_problem_is_its_own_warning_and_the_section_is_still_ingested(), test_lowercase_words_in_a_sentence_are_not_answers(), test_neither_strong_nor_weak_is_one_warning_naming_both(), test_no_strong_answer_is_one_warning() (+5 more)

### Community 253 - "U0 baselines"
Cohesion: 0.18
Nodes (10): Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines, U5a baselines (new retrieval case set; notes vs no notes) (+2 more)

### Community 255 - "test_layers.py"
Cohesion: 0.09
Nodes (40): ast, 5. What can go wrong, 8. Check your understanding, Skills Consulted During Implementation, 5. What can go wrong, Review, check_ai(), check_core() (+32 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional, Out of Scope (+6 more)

### Community 257 - "._provider_call"
Cohesion: 0.31
Nodes (6): _message(), AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 258 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 259 - "JobRole"
Cohesion: 0.04
Nodes (120): prompt_registry(), The app's registry, loaded once per process., InterviewType, JobRole, Level, LevelGroup, StrEnum, QuestionSource (+112 more)

### Community 260 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 261 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+5 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "clock"
Cohesion: 0.09
Nodes (19): Attempted, What one call returned, plus how many attempts and how long it took (for the…, T, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong (+11 more)

### Community 264 - "feedback_score_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 265 - "Implementation: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Interview History List (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 266 - "Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Eval log (+5 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "test_context_controller.py"
Cohesion: 0.36
Nodes (10): candidate_messages(), noted(), run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer(), test_notes_never_appear_in_responses_or_logs() (+2 more)

### Community 270 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

### Community 271 - "Implementation: U4 Prompt Registry"
Cohesion: 0.11
Nodes (17): The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U4 Prompt Registry (+9 more)

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions (+6 more)

### Community 273 - "test_ai_config.py"
Cohesion: 0.13
Nodes (47): EmbeddingsSettings, Reference-note retrieval, through Gemini's native endpoint. The key is…, env(), _google(), _import_ai_config(), _load(), CompletedProcess, fixture (+39 more)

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

### Community 293 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+5 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+5 more)

### Community 296 - "_RoutedChatModel"
Cohesion: 0.20
Nodes (9): Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat(), run_stream_case(), test_a_streamed_provider_error_fails_the_case_without_crashing() (+1 more)

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.06
Nodes (27): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+19 more)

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

### Community 304 - "feedback_out"
Cohesion: 0.07
Nodes (27): feedback_out(), FeedbackController, UUID, The feedback and True when generated now (201), False when it was already…, What the client sees. Scores and text only once generated, so a half-written or…, get_feedback_controller(), Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository) (+19 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.08
Nodes (37): Request dependencies for the AI services every feature shares, built once at…, BaseModel, The speech-to-text contract features code against, separate from the text-only…, What the vendor heard. `text` may be blank (silence); the caller decides what…, TranscriptionResult, The text-to-speech contract features code against, next to the speech-to-text…, anyio_backend(), _Broken (+29 more)

### Community 309 - "Implementation Plan: UUID primary keys"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: UUID primary keys, Overview, Project Rules Applied, Ready to Implement, Requirements (no spec; derived) -> Implementation (+2 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+2 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+6 more)

### Community 316 - "Feature: U5d — Focus the questions"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions, Functional, Goal, Non-Functional (+6 more)

### Community 317 - "Implementation Plan: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 318 - "run_generation"
Cohesion: 0.03
Nodes (143): _evaluation(), final_line(), git_commit(), notes_fingerprint(), pacer(), wait(), Any, CompletedProcess (+135 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 322 - "test_llm_fixture.py"
Cohesion: 0.33
Nodes (9): _ask(), parametrize, The `llm` fixture (U3b1): the chat model the app gets serves every task,…, _streamed(), test_a_scripted_error_reaches_the_chat_model_caller_unchanged(), test_one_write_script_serves_blocking_and_streamed_calls_in_order(), test_the_chat_model_routes_by_system_prompt(), test_the_summary_goes_to_its_own_chat_fake() (+1 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "Implementation: U3b2 — Retrieval on LangChain"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U3b2 — Retrieval on LangChain, Known Issues, Links (+5 more)

### Community 325 - "test_retry_budget.py"
Cohesion: 0.22
Nodes (9): anyio_backend(), Clock, fixture, The worst-case number of HTTP calls one logical call can make, across both…, Fake time: only the retry waits move it, so the HTTP calls themselves are…, run_decide(), test_a_transport_error_stops_the_reply_loop(), test_both_layers_fully_used_never_exceed_the_worst_case() (+1 more)

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "RecordingClient"
Cohesion: 0.12
Nodes (10): stream(), submit_the_same_answer_elsewhere(), fresh_limiter(), owner(), fixture, Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, Fake wall clock for the claim token and the stale takeover., recording() (+2 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "Learn: Knowledge-base RAG for the question writer (Slice 8a)"
Cohesion: 0.09
Nodes (21): Why a section can't serve as a rubric. Judging an answer needs one Strong and…, _rubric_problems(), 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+13 more)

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

### Community 335 - "InterviewQuestion"
Cohesion: 0.05
Nodes (50): MessageKind, MessageRole, Transcript item kinds: a question comes from interview_questions, the other two…, InterviewMessage, InterviewQuestion, A candidate answer or the interviewer's reaction to one question. The questions…, A question as it was shown: written by the LLM, or (older sessions) stored up…, InterviewsRepository (+42 more)

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - "Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 8. Check your understanding, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback), stored_scores_json(), test_a_stale_row_with_stored_scores_is_taken_over_and_only_the_write_call_runs()

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Feature: Follow-up Questions (decide / write split)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: Follow-up Questions (decide / write split), Goal, Non-Functional, Out of Scope, Problem (+4 more)

### Community 341 - "GoogleEmbedder"
Cohesion: 0.08
Nodes (36): EmbeddingResult, BaseModel, GoogleEmbedder, invoke(), The top-k eligible notes for one query vector that clear the threshold, most…, 1. Why it exists, 2. What it is, 3. When to use it (+28 more)

### Community 344 - "SafeFetcher"
Cohesion: 0.11
Nodes (22): _decode(), FetchedPage, FetchError, BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach…, Scheme, credentials, port and every resolved address. Returns the address to… (+14 more)

### Community 347 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 348 - "profile_dependencies.py"
Cohesion: 0.07
Nodes (64): get_chat_model(), get_tracer(), ChatModel, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); a disabled tracer when the lifespan…, get_db(), Session, get_answer_controller() (+56 more)

### Community 354 - "main.py"
Cohesion: 0.09
Nodes (39): AiSettings, build_prompt_store(), health_check(), known_env_names(), lifespan(), FastAPI, Every variable some settings group reads: core, AI and the interviews feedback…, FeedbackSettings (+31 more)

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

### Community 365 - "build_embedder"
Cohesion: 0.18
Nodes (12): build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open (+4 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.20
Nodes (9): Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 368 - "Implementation Plan: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Goals and edge cases (stand-in for the spec), Implementation Plan: Three New Interview Roles (designer, qa, devops), Implementation Steps, Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 369 - "Slices in detail"
Cohesion: 0.13
Nodes (14): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, Slices in detail, U0: Baselines (+6 more)

### Community 370 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 371 - "Implementation Plan: Langfuse Tracing"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 372 - "Implementation Plan: Start an Interview (backend)"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Implementation Plan: Start an Interview (backend), Module Structure & Layer Rules, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 373 - "Setup strong-backend-mid-no-jd+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid-no-jd+resume, X, Y

### Community 374 - "Setup strong-backend-mid+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid+resume, X, Y

### Community 375 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.15
Nodes (12): Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 376 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "RetryPolicy"
Cohesion: 0.06
Nodes (39): BaseTransport, open_member(), Logger, The transport retry rules for one vendor adapter, on tenacity. It holds…, RetryPolicy, AsyncBaseTransport, Approaches Considered, Architecture & Design (+31 more)

### Community 380 - "Learn: Job URL import and SSRF (Slice 8b)"
Cohesion: 0.20
Nodes (9): is_public_address(), True only for a globally routable unicast address., 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 381 - "Implementation: Langfuse Tracing"
Cohesion: 0.15
Nodes (12): Baseline Failures, Commit message suggestion, Completed Steps, Implementation: Langfuse Tracing, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+4 more)

### Community 382 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "KnowledgeRepository"
Cohesion: 0.08
Nodes (30): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, KnowledgeRepository, Session, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, _embed(), ingest_corpus() (+22 more)

### Community 385 - "test_create_admin.py"
Cohesion: 0.40
Nodes (9): verify_password(), main(), Session, _no_prompt(), test_existing_user_is_promoted_without_touching_the_password(), test_invalid_email_is_rejected_before_prompting(), test_new_admin_password_follows_registration_rules(), test_running_twice_is_a_no_op() (+1 more)

### Community 386 - "Embedder"
Cohesion: 0.07
Nodes (27): Embedder, Protocol, 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding, Slice 8: Embeddings and RAG (split into 8a to 8e) (+19 more)

### Community 387 - "Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (+1 more)

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "split_sections"
Cohesion: 0.31
Nodes (7): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none()

### Community 390 - "test_shipped_corpus.py"
Cohesion: 0.18
Nodes (12): 9. Go deeper / Still open, Testing Strategy, Baseline Failures, Testing Strategy, Baseline Failures, is_rubric_warning(), parametrize, The shipped reference-note corpus (data/knowledge/): valid, broad enough, and… (+4 more)

### Community 391 - "hints_of"
Cohesion: 0.33
Nodes (10): hints_of(), mentions(), The hints on one case's result in Langfuse., test_a_cut_off_reply_hints_at_max_tokens_before_quality(), test_a_provider_error_hints_that_it_is_not_a_quality_problem(), test_a_reply_that_does_not_parse_hints_at_the_format(), test_a_right_action_with_a_different_gap_hints_at_an_ambiguous_label(), test_over_probing_a_normal_case_does_not_blame_an_injection() (+2 more)

### Community 392 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 394 - "Implementation Plan: U3a LangChain foundation + first chains"
Cohesion: 0.22
Nodes (8): Approaches Considered, Blockers & Resolutions, Implementation Plan: U3a LangChain foundation + first chains, Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation, Testing Strategy

### Community 395 - "LLMError"
Cohesion: 0.03
Nodes (133): anyio, anyio_from_thread, as_chain(), ChatChain, BaseChatModel, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, Ordered `(provider name, chat model)` pairs; the first is the primary., A bare chat model (tests, a single provider) is a chain of one. (+125 more)

### Community 396 - "Learn: LangChain as the call layer, one task at a time (U3a)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Decision: who owns retries (spec FR3) (+2 more)

### Community 397 - "interviews_knowledge_ingest.py"
Cohesion: 0.24
Nodes (15): main(), _parser(), ArgumentParser, Session, Ingest the reference notes into the database (knowledge-base RAG). uv run…, ingest(), Path, The ingest command: python -m… (+7 more)

### Community 398 - "Learn: A prompt registry with Langfuse Prompt Management (U4)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: A prompt registry with Langfuse Prompt Management (U4)

### Community 399 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.16
Nodes (15): Baseline Failures, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module), Baseline Failures, Baseline Failures, Baseline Failures, Baseline Failures, Baseline Failures, Testing Strategy (+7 more)

### Community 400 - "interviews_model.py"
Cohesion: 0.07
Nodes (28): Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin, Base, InterviewSessionChunk (+20 more)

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

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 410 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 415 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 416 - "Review (2026-12-03, level: low)"
Cohesion: 0.40
Nodes (5): Each active note's roles and levels, by note key: who can be given it (the eval…, Check results, Review (2026-12-03, level: low), Traceability, test_the_notes_check_runs_at_least_ten_setups_covering_every_role()

### Community 417 - "U2 (tenacity) vs. the U0 baseline"
Cohesion: 0.33
Nodes (5): An extra set of runs (not used for the verdict), Failures, Scores, Still to do, U2 (tenacity) vs. the U0 baseline

### Community 418 - "U3b2 (retrieval on LangChain) vs. the baseline"
Cohesion: 0.33
Nodes (4): Case-by-case check (Langfuse), Scores, Should this be the new baseline?, U3b2 (retrieval on LangChain) vs. the baseline

### Community 419 - "U3c (provider chain, question bank removed, old layer deleted) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U3c (provider chain, question bank removed, old layer deleted) vs. the baseline

### Community 420 - "profile_extract_v1.md"
Cohesion: 0.40
Nodes (4): Constraints, Input, Role, Task

### Community 422 - "GoogleSettings"
Cohesion: 0.50
Nodes (3): GoogleSettings, Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones…

### Community 424 - "lf"
Cohesion: 0.67
Nodes (3): lf(), fixture, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse…

## Knowledge Gaps
- **1538 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1533 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3382 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **70 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LLMError` connect `LLMError` to `KnowledgeRepository`, `Embedder`, `JobRole`, `errors.py`, `QuestionCategory`, `Learn: one retry policy on tenacity, and why reply retries stay out of it (U2)`, `AnswerService`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `Implementation: U3b1 Interview calls on LangChain`, `test_speech_contracts.py`, `FakeChatModel`, `LLMBadResponseError`, `RetrievalService`, `Implementation Steps`, `interviews_rag_evals.py`, `RateLimiter`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `test_chat_stream.py`, `llm`, `summarize_job_description`, `DeepgramTranscriber`, `test_gateway.py`, `interviews_context.py`, `interviews_feedback_evals.py`, `Cuewise BE — Project Instructions`, `interviews_voice_service.py`, `FakeEmbedder`, `Completed Steps`, `interviews_answer_service.py`, `.acall`, `InterviewQuestion`, `GoogleEmbedder`, `test_answer_stream.py`, `FakeProvider`, `LLMServerError`, `.record_turn`, `Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `Feature: Langfuse Tracing`, `Implementation Plan: Langfuse Tracing`, `RetryPolicy`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Why does `Tracer` connect `Tracer` to `test_generation_arms.py`, `QuestionCategory`, `errors.py`, `AnswerService`, `build_chat_model`, `test_summary_evals.py`, `Implementation Plan: U3a LangChain foundation + first chains`, `LLMError`, `interviews_schema.py`, `Learn: LangChain as the call layer, one task at a time (U3a)`, `Implementation: U4 Prompt Registry`, `Feature: Langfuse experiments for the interviews evals`, `test_feedback_endpoint.py`, `decision`, `test_profile_extract.py`, `FakeChatModel`, `Any`, `RetrievalService`, `interviews_rag_evals.py`, `test_chat_stream.py`, `test_prompt_sync.py`, `llm`, `summarize_job_description`, `test_gateway.py`, `test_generation_eval.py`, `interviews_context.py`, `build_context_manager`, `test_ranking_verdict.py`, `test_tracing_routes.py`, `interviews_feedback_evals.py`, `run_generation`, `prompts_sync.py`, `interviews_answer_service.py`, `RecordingClient`, `InterviewQuestion`, `test_tracing.py`, `test_write.py`, `test_evals.py`, `FakeProvider`, `test_prompt_store.py`, `profile_dependencies.py`, `LLMServerError`, `test_profile_evals.py`, `5. What can go wrong`, `main.py`, `test_feedback_evals.py`, `test_retrieval_eval.py`, `Implementation: Langfuse Tracing`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Why does `FakeChatModel` connect `FakeChatModel` to `test_generation_arms.py`, `QuestionCategory`, `Implementation: AI module restructure`, `Implementation: U3b1 Interview calls on LangChain`, `AnswerService`, `JobRole`, `build_chat_model`, `test_summary_evals.py`, `LLMError`, `tests/conftest.py`, `test_profile_extract.py`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `test_chat_stream.py`, `_RoutedChatModel`, `test_chat_contract.py`, `Implementation Plan: U5d — Focus the questions`, `llm`, `summarize_job_description`, `Learn: a provider fallback chain (U3c, built; real-model runs pending)`, `build_context_manager`, `interviews_feedback_evals.py`, `test_retrieval_case_set.py`, `test_retry_budget.py`, `interviews_answer_service.py`, `Tracer`, `test_tracing.py`, `test_write.py`, `test_evals.py`, `FakeProvider`, `LLMServerError`, `test_profile_evals.py`, `Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `profile_reply.py`, `build_embedder`, `interviews/conftest.py`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 56 INFERRED edges - model-reasoned connections that need verification._
- **Are the 30 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Are the 64 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 64 INFERRED edges - model-reasoned connections that need verification._
- **Are the 99 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 99 INFERRED edges - model-reasoned connections that need verification._
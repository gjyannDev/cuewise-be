# Graph Report - cuewise-be  (2026-12-03)

## Corpus Check
- 601 files · ~575,484 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 4, .example 1, .ini 1)

## Summary
- 8249 nodes · 23418 edges · 369 communities (307 shown, 62 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 4670 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `097f1367`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- FakeEmbedder
- test_interview_report.py
- profile_service.py
- interviews_route.py
- interviews_answer_service.py
- test_job_url_utils.py
- main.py
- test_summary_evals.py
- test_settings_base.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- FeedbackSettings
- test_deepgram.py
- interviews_schema.py
- Feature: Settings refactor (grouped, owned by their users)
- test_safe_fetch.py
- run_generation
- Implementation: Prompt Registry
- cuewise-be
- User
- profile_resume_files.py
- test_feedback_endpoint.py
- Implementation Plan: LLM as the Interviewer (it asks the questions)
- LLMResult
- test_profile_extract.py
- test_ranking_verdict.py
- Feature: Context Management for the Interview LLM Calls
- FakeChatModel
- EmbeddingKind
- Any
- test_profile_eval_metrics.py
- ChatTrace
- parse_note
- test_layers.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_chat_contract.py
- test_list_users.py
- llm
- test_transcribe.py
- Settings
- test_profile_read_resume.py
- interviews_job_url_service.py
- test_request_context.py
- test_context_strategies.py
- Implementation Plan: Context Management for the Interview LLM Calls
- test_create_interview.py
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- interviews_rag_evals.py
- errors.py
- test_tracing_routes.py
- test_stream_turn.py
- Rules
- prompts_sync.py
- .validate
- test_retrieval_service.py
- test_feedback_contract.py
- test_profile_routes.py
- test_retrieval_case_set.py
- test_chat_stream.py
- Feature: Interview Feedback and Scoring (Slice 6)
- interviews_job_url_utils.py
- FakeClient
- exception_handlers.py
- interviews_feedback_service.py
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- CandidateProfile
- scrub_contacts
- Langfuse
- load_registry
- test_knowledge_ingest.py
- Tracer
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- KnowledgeRepository
- Slices in detail
- How to evaluate an AI feature: from the command to the fix
- FakeProvider
- test_answer_stream.py
- test_evals.py
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- interviews_evals.py
- LLMRequestError
- Langfuse Observability
- test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction
- 5. What can go wrong
- auth_header
- get_logger
- parse_profile_reply
- interviews_report_render.py
- Implementation: U4 Prompt Registry
- Implementation: Context Management for the Interview LLM Calls
- fakes_chat.py
- test_feedback_turn.py
- ChatMessage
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
- test_feedback_context.py
- The fundamentals
- Langfuse Implementation Notes
- test_start_with_profile.py
- profile_extract.py
- ReadableRenderer
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- test_generation_eval.py
- Implementation: U1 structlog (structured JSON logs)
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- ReplyAttempts
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Implementation Plan: Error Handling
- failed
- Judge Calibration
- profile_resume_utils.py
- build_usage_report
- Blind ranking
- Langfuse CI/CD
- Prompt Engineering
- Implementation Plan: Job URL (Slice 8b)
- Langfuse Implementation Notes
- InterviewQuestion
- LogCapture
- check_prompts
- Feature: Langfuse experiments for the interviews evals
- Langfuse v4 project migration
- Judge Calibration
- retrieval_run_scores
- Langfuse CI/CD
- Prompt Engineering
- Role
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: Agentic Workflow v2
- Implementation: Job URL (Slice 8b)
- test_start_reference_notes.py
- ground_profile
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- decision
- test_profile_evals.py
- compute_overall
- test_knowledge_ingest_cli.py
- hint_for
- .retrieve
- test_prompt_sync.py
- Implementation: LLM as the Interviewer (it asks the questions)
- interviews_model.py
- typing
- interviews_feedback_evals.py
- Implementation: U2 — One tenacity retry policy for the AI call layer
- Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- Implementation Plan: Split interviews_dependencies.py by responsibility
- test_decide.py
- Implementation: Three New Interview Roles (designer, qa, devops)
- summarize_job_description
- Implementation: Follow-up Questions (decide / write split)
- Implementation: Langfuse experiments for the interviews evals
- test_answer_with_profile.py
- U3b1 stage 4 (feedback on LangChain, structured score) vs. the baseline
- interviews_context.py
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- QuestionCategory
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Cuewise BE — Project Instructions
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- Platform and DevOps practice
- Implementation: Split interviews_dependencies.py by responsibility
- Feature: Start an Interview (backend)
- run_task
- users_utils.py
- test_reply_contract.py
- ContextManager
- Implementation: Résumé-aware interview (Slice 8d)
- test_write.py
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
- ErrorResponse
- Communication and priorities
- Engineering habits
- Senior judgement
- Implementation: U3a LangChain foundation + first chains
- Design fundamentals
- DevOps fundamentals
- Test strategy and quality leadership
- Quality assurance basics
- Writing a knowledge-base note (guide)
- test_env_contract.py
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Feature: U1 structlog (structured JSON logs)
- Implementation: Eval runs in Langfuse (scores + datasets)
- profile_route.py
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- RetryPolicy
- test_prompt_store_lifespan.py
- 5. What can go wrong
- Feature: Job URL (Slice 8b)
- .stream
- test_answer_interview.py
- JobRole
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- Feature: Interview History List (backend)
- feedback_score_v1.md
- Learn: Adding interview roles (designer, qa, devops)
- feedback_score_v2.md
- Web
- Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- AppError
- Learn: Splitting the interviews dependency wiring
- interviews_feedback.py
- Implementation: Start an Interview (backend)
- test_ai_config.py
- Learn: Agentic workflow patterns (reflection, tool use, bounded autonomy)
- Implementation Plan: Agentic Workflow v2
- interviewer_v2.md
- interviewer_v3.md
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- Langfuse Observability
- interviewer_v4.md
- Implementation Plan: Langfuse Tracing
- interviewer_v5.md
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- ._generate
- Implementation Plan: U4 Prompt Registry
- main
- Feature: AI module restructure (`app/ai/` by capability)
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- test_get_interview.py
- Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- Implementation: Settings refactor (grouped, owned by their users)
- interviewer_v7_json.md
- Implementation Plan: UUID primary keys
- interviewer_v8.md
- interviewer_v8_json.md
- Implementation Steps
- test_reaction_pick.py
- WithInterviewData
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- test_eval_runs.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- Implementation: Error Handling
- hints_of
- Feature: LLM as the Interviewer (it asks the questions)
- Feature: Role-Based Access Control (single JWT)
- test_retry_budget.py
- prompts_registry.py
- RecordingClient
- test_create_admin.py
- Implementation Plan: Three New Interview Roles (designer, qa, devops)
- StreamedTurn
- U0 baselines
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- Implementation: AI module restructure
- note_parsing.py
- pytest
- InvalidReplyError
- Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)
- Learn: Résumé upload and the candidate profile (Slice 8c)
- LLMTimeoutError
- Implementation: Layered Modules (route -> controller -> service -> repository)
- GoogleEmbedder
- SafeFetcher
- test_log_context.py
- interviews/conftest.py
- test_me.py
- .__call__
- ProviderChatModel
- check_sdks
- Learn: Langfuse experiments for the interviews evals
- Learn: Layered architecture (route -> controller -> service -> repository)
- profile_extract_v1.md
- .record_turn
- ._covers_every_criterion

## God Nodes (most connected - your core abstractions)
1. `Tracer` - 184 edges
2. `FakeChatModel` - 183 edges
3. `FakeProvider` - 145 edges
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
- `6. Try it yourself` --references--> `EmbeddingSizeError`  [INFERRED]
  docs/features/u3b2-retrieval/learnings.md → app/ai/embeddings/embeddings_contract.py
- `Acceptance Criteria` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py
- `Functional` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py

## Import Cycles
- None detected.

## Communities (369 total, 62 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.06
Nodes (55): ChatGoogleGenerativeAI, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+47 more)

### Community 1 - "LLMServerError"
Cohesion: 0.09
Nodes (60): anyio_lowlevel, LLMRateLimitError, LLMServerError, 5xx or a dropped connection: the provider's side failed., parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is… (+52 more)

### Community 2 - "FakeEmbedder"
Cohesion: 0.10
Nodes (26): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, FakeEmbedder, Deterministic vectors (seeded by each text), or scripted ones per text so a…, fixture, parametrize, The generation eval's arms D and E (resume-aware-interview Step 9a; seam S5).…, The real keywords file plus one generation-only setup, so the shipped data… (+18 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.10
Nodes (66): log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http() (+58 more)

### Community 4 - "profile_service.py"
Cohesion: 0.07
Nodes (38): ProfileExtractionFailedError, ProfileNotFoundError, Over the byte, page or unzipped-size limit of a résumé upload., Not a PDF or a Word document by its content (the file name is never trusted)., Encrypted, corrupt, scanned, too little text, or no usable profile in it., The model gave no valid profile after the retry, timed out, or the provider…, ResumeTooLargeError, ResumeUnreadableError (+30 more)

### Community 5 - "interviews_route.py"
Cohesion: 0.04
Nodes (99): alias, AnswerControllerDep, ForbiddenError, health_check(), Permission, permissions_for(), StrEnum, The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later. (+91 more)

### Community 6 - "interviews_answer_service.py"
Cohesion: 0.04
Nodes (112): ChatChain, Ordered `(provider name, chat model)` pairs; the first is the primary., InterviewerUnavailableError, QuestionNotCurrentError, Every LLM provider failed (or the reply was unusable) before a question could…, SessionNotInProgressError, current_request_id(), build_threads() (+104 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (41): extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, How many different job-ad terms the text contains; repeats count once., At most `limit` characters, cut at the last whitespace so no word is split;… (+33 more)

### Community 8 - "main.py"
Cohesion: 0.04
Nodes (85): AiSettings, ProviderConfig, BaseModel, One listed provider, resolved from its vendor settings., build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, build_chat_model(), _google_chat_model() (+77 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (50): wait(), Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary() (+42 more)

### Community 10 - "test_settings_base.py"
Cohesion: 0.06
Nodes (57): LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., check_env_file(), env_names(), load_subgroups(), Any (+49 more)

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
Cohesion: 0.29
Nodes (12): FeedbackSettings, End-of-interview feedback: a score call, then a write call, under one budget…, env(), fixture, MonkeyPatch, parametrize, Path, test_a_value_out_of_bounds_refuses_to_start() (+4 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.08
Nodes (45): attempt(), _parse(), Response, The first channel's best transcript (blank for silence) and the reported audio…, anyio_backend(), audio(), Clock, listen_body() (+37 more)

### Community 16 - "interviews_schema.py"
Cohesion: 0.04
Nodes (94): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, HistorySortColumn (+86 more)

### Community 17 - "Feature: Settings refactor (grouped, owned by their users)"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: Settings refactor (grouped, owned by their users), Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (41): Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request, Response (+33 more)

### Community 19 - "run_generation"
Cohesion: 0.05
Nodes (63): final_line(), The console's last line: which Langfuse runs to open, or why nothing was…, Local time, as the Langfuse list shows the run's start: the name and the…, run_stamp(), Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Run `task` once per item as one Langfuse experiment run (a dataset run the UI…, dataset_items(), dataset_name() (+55 more)

### Community 20 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 26 - "User"
Cohesion: 0.05
Nodes (61): get_synthesizer(), get_transcriber(), Request, Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when no Deepgram key is configured…, Protocol, Transcriber, Protocol (+53 more)

### Community 27 - "profile_resume_files.py"
Cohesion: 0.10
Nodes (37): build_file(), The case as the file a candidate would upload. Hidden lines are white (PDF) or…, _content(), _escape(), _fill(), Image, make_pdf(), plain_zip() (+29 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.15
Nodes (47): 5. What can go wrong, happy(), interview(), post(), parametrize, POST and GET /api/v1/interviews/{id}/feedback: the end-to-end seam for the…, Insert a stored interview: one main question per answer, optional follow-ups…, row() (+39 more)

### Community 29 - "Implementation Plan: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.14
Nodes (13): QuestionSource, Who wrote a stored question: the LLM, or (older sessions, whose questions were…, Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Implementation Steps, Learning Log (`learnings.md`), Overview (+5 more)

### Community 30 - "LLMResult"
Cohesion: 0.05
Nodes (82): complete_chat(), complete_structured(), Any, ChatModel, Runnable, T, TraceLabels, `prompt | model.with_structured_output(schema)` (Gemini's native JSON schema).… (+74 more)

### Community 31 - "test_profile_extract.py"
Cohesion: 0.11
Nodes (26): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, extract(), no_retry_waits(), fixture, parametrize, `extract_profile` on the LangChain layer: structured output inside the existing…, The slice of PromptStore extract_profile uses, answering as if Langfuse served… (+18 more)

### Community 32 - "test_ranking_verdict.py"
Cohesion: 0.18
Nodes (18): load_generation_profiles(), load_profile_eval_data(), _post_judgements(), Path, ranking_verdict(), RankingReport, Post every rank (and rating) to its arm's result; returns the line saying what…, Do the notes help? Shown only when the notes arm (C) was ranked first in… (+10 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.08
Nodes (64): NamedTuple, A structured call's outcome: the parsed object, or None with `error` saying why…, Structured, 5. What can go wrong, 5. What can go wrong, call(), chain(), anyio (+56 more)

### Community 35 - "EmbeddingKind"
Cohesion: 0.13
Nodes (30): EmbeddingKind, EmbeddingSizeError, StrEnum, A vector of another length than configured. Vectors of different sizes can't be…, langchain_core_embeddings, Clock, make_embedder(), _make() (+22 more)

### Community 36 - "Any"
Cohesion: 0.05
Nodes (40): AbstractContextManager, Any, TraceLabels, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Create the dataset if needed and upsert its items (each carries its own `id`,…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the… (+32 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.09
Nodes (49): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+41 more)

### Community 38 - "ChatTrace"
Cohesion: 0.13
Nodes (12): ChatTrace, Any, BaseMessage, TraceLabels, One traced call: started by the first model run it sees, finished by the call…, A stream closed before it finished (client left, or the turn's deadline ran…, Generation, The stream was closed before it finished (client left, or the turn's deadline… (+4 more)

### Community 39 - "parse_note"
Cohesion: 0.07
Nodes (47): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, cosine_similarity(), _hash(), _listed() (+39 more)

### Community 40 - "test_layers.py"
Cohesion: 0.26
Nodes (13): ast, 5. What can go wrong, _one(), The layer rules of app/modules (CLAUDE.md, "Architecture"): route -> controller…, test_a_feature_importing_another_features_repository_is_reported(), test_a_layer_file_left_at_a_module_root_is_reported(), test_a_service_may_use_the_core_chat_model_alias(), test_clean_layer_imports_have_no_violations() (+5 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_chat_contract.py"
Cohesion: 0.11
Nodes (29): Build, langchain_core_prompts, StreamOutcome, _collect(), _fake(), _fake_stream(), _gemini_stream(), Profile (+21 more)

### Community 44 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

### Community 45 - "llm"
Cohesion: 0.03
Nodes (117): Any, ChatModel, Runnable, TraceLabels, `prompt | model` streamed: text chunks, then the LLMResult. Raises an LLMError…, stream_chat(), The same rules for an async attempt; waits are awaited, so the event loop stays…, parse_write_reply() (+109 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.08
Nodes (29): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, enum (+21 more)

### Community 47 - "Settings"
Cohesion: 0.09
Nodes (30): App, database and auth settings. Every other group lives with its owner: the AI…, Settings, Tests removed or moved in Step 10 (AC10), Baseline Failures, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1) (+22 more)

### Community 48 - "test_profile_read_resume.py"
Cohesion: 0.21
Nodes (24): make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), read_resume(), ResumeUnsupportedRefusal, Run, parametrize, read_resume: untrusted résumé bytes -> visible text in reading order, or a… (+16 more)

### Community 49 - "interviews_job_url_service.py"
Cohesion: 0.11
Nodes (34): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError (+26 more)

### Community 50 - "test_request_context.py"
Cohesion: 0.10
Nodes (11): Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, Architecture & Design, fastapi_responses, anyio_backend(), fixture, parametrize (+3 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.17
Nodes (37): 5. What can go wrong, decide(), fu(), full(), inputs(), parametrize, Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap() (+29 more)

### Community 52 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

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
Cohesion: 0.09
Nodes (57): QuestionKind, A main question opens a thread; a follow-up digs into the latest answer of that…, analyze_interview(), analyze_rollup(), _answer_growth(), _avg(), Bundle, _call_table() (+49 more)

### Community 58 - "interviews_rag_evals.py"
Cohesion: 0.06
Nodes (66): _arm_notes(), ArmSummary, build_sheet(), competencies_of(), distractor_outranks(), filter_baseline(), Gap, _is_short_items() (+58 more)

### Community 59 - "errors.py"
Cohesion: 0.05
Nodes (72): BadRequestError, ConflictError, InvalidCredentialsError, ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, TokenExpiredError, TokenInvalidError, TokenMissingError (+64 more)

### Community 60 - "test_tracing_routes.py"
Cohesion: 0.14
Nodes (4): fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, traces()

### Community 61 - "test_stream_turn.py"
Cohesion: 0.07
Nodes (60): anyio, Delta, StrEnum, What the turn ends with, after the limits: the model can only ask for the first…, The next chunk of the question being written (shown as it arrives)., TurnAction, What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase (+52 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.10
Nodes (28): PromptEntry, PromptRegistry, check(), main(), promote(), push(), Any, Exception (+20 more)

### Community 64 - ".validate"
Cohesion: 0.11
Nodes (13): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me (+5 more)

### Community 65 - "test_retrieval_service.py"
Cohesion: 0.12
Nodes (43): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, RetrievalService, EmbedCall, NamedTuple, competencies(), embedder_for(), RetrievalService.retrieve with the candidate profile's query (resume-aware-… (+35 more)

### Community 66 - "test_feedback_contract.py"
Cohesion: 0.20
Nodes (30): assess_evidence(), parse_score_reply(), The pre-check, before any LLM call: enough main questions have a real answer to…, The score call's closed JSON, checked against the interview it scored. Raises…, parametrize, question_json(), The feedback contract (interviews_feedback.py): the code pre-check, the score…, reason_of() (+22 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.10
Nodes (61): case_set_problems(), ExtraSetup, _label_problems(), load_gaps(), load_postings(), Posting, _posting_case(), posting_cases() (+53 more)

### Community 69 - "test_chat_stream.py"
Cohesion: 0.15
Nodes (28): 5. What can go wrong, 6. Try it yourself, anyio_backend(), _ClosingStreamClient, fixture, `stream_chat`, the async stream helper of the LangChain call layer (U3b1 step…, The Gemini SDK's async client, streaming slowly and recording when its stream…, Every text chunk, then the LLMResult or the LLMError the stream ended with. (+20 more)

### Community 70 - "Feature: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: Interview Feedback and Scoring (Slice 6), Functional, Goal, Non-Functional, Out of Scope (+4 more)

### Community 71 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 72 - "FakeClient"
Cohesion: 0.13
Nodes (14): The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_that_never_reached_the_model_still_records_its_failure(), test_a_call_with_a_prompt_link_links_its_generation_to_the_prompt(), test_a_call_without_a_link_has_no_prompt_field(), test_a_disabled_tracer_records_nothing(), test_a_failed_call_records_an_error_with_the_error_class() (+6 more)

### Community 73 - "exception_handlers.py"
Cohesion: 0.17
Nodes (24): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+16 more)

### Community 74 - "interviews_feedback_service.py"
Cohesion: 0.06
Nodes (51): FeedbackFailedError, FeedbackInProgressError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, The scores and evidence from the score call, then the text. Read back through…, StoredResult, FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`… (+43 more)

### Community 75 - "test_speech.py"
Cohesion: 0.10
Nodes (20): answered(), assert_hidden(), code(), fixture, GET /interviews/{id}/questions/{qid}/speech and /messages/{mid}/speech: the…, An owner with a started backend interview: (owner, session_id, first question)., The first question answered: (owner, session_id, q1, the reaction, q2)., row() (+12 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "CandidateProfile"
Cohesion: 0.10
Nodes (34): CandidateProfile, The candidate profile: what a résumé becomes, what is stored, and what the API…, ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple, Scoring an extracted profile against a hand-labelled synthetic résumé (resume-… (+26 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.24
Nodes (13): _phone_or_keep(), The text with email addresses and phone numbers replaced by placeholders;…, scrub_contacts(), Match, parametrize, scrub_contacts: email addresses and phone numbers removed before the résumé…, test_a_plain_email_is_removed(), test_an_email_with_plus_dots_and_subdomains_is_removed() (+5 more)

### Community 79 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 80 - "load_registry"
Cohesion: 0.14
Nodes (29): load_registry(), StrEnum, Status, _entry(), ok(), fixture, The JSON prompt registry: typed lookup and the guards that keep files, hashes,…, Write `<name>.md` files and a registry describing them; `overrides` patches… (+21 more)

### Community 81 - "test_knowledge_ingest.py"
Cohesion: 0.15
Nodes (31): _embed(), ingest_corpus(), IngestCounts, IngestError, Exception, NamedTuple, Ingestion stopped; the message names the chunk (or the setting) and the reason,…, embedding_text() (+23 more)

### Community 82 - "Tracer"
Cohesion: 0.03
Nodes (71): PromptSource, build_tracer(), Send what is still buffered, then stop the background exporter. Called once at…, On only when both keys are set. `environment` labels every trace: the caller…, Tracer, ChatModel, Ready to Implement, Baseline Failures (+63 more)

### Community 83 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+6 more)

### Community 84 - "KnowledgeRepository"
Cohesion: 0.12
Nodes (16): KnowledgeChunk, KnowledgeChunkScope, One (role, level) a chunk applies to. Rows instead of array columns, so the…, _eligible(), EligibleChunk, KnowledgeRepository, NamedTuple, Session (+8 more)

### Community 85 - "Slices in detail"
Cohesion: 0.18
Nodes (11): Slice 10: Provider fallback chain, Slice 1: Answer → reply (no streaming), Slice 2: Prompts as data + injection safety, Slice 3: Structured follow-up decisions, Slice 4: SSE streaming, Slice 5: Evals (the habit, made repeatable), Slice 7: Eval maturity (trust the judge, catch regressions), Slice 9: Tool use and agents (+3 more)

### Community 86 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.14
Nodes (16): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+8 more)

### Community 87 - "FakeProvider"
Cohesion: 0.15
Nodes (19): Reply, FakeProvider, last_line(), main(), The console lines but the last, with the measured latencies blanked., same_but_latency(), test_a_langfuse_outage_does_not_change_the_write_run(), test_a_negative_pause_is_refused() (+11 more)

### Community 88 - "test_answer_stream.py"
Cohesion: 0.05
Nodes (36): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Start an Interview (backend), Module Structure & Layer Rules, Overview, Project Rules Applied, Ready to Implement (+28 more)

### Community 89 - "test_evals.py"
Cohesion: 0.15
Nodes (29): load_cases(), Path, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat(), long_case(), noted(), reply() (+21 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.14
Nodes (31): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+23 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "interviews_evals.py"
Cohesion: 0.07
Nodes (62): anyio_from_thread, _action_and_gap(), _add_usage(), _case_inputs(), CaseResult, Check, check_decision(), check_reply() (+54 more)

### Community 93 - "LLMRequestError"
Cohesion: 0.16
Nodes (16): LLMRequestError, Other 4xx (bad key, bad request): retrying sends the same broken request again., assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write() (+8 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction"
Cohesion: 0.12
Nodes (14): Approaches Considered, FakeChatReply, FakeStreamReply, handler(), anyio, parametrize, test_deepgram_makes_at_most_its_retries_plus_one_calls_per_direction(), AIMessage (+6 more)

### Community 96 - "5. What can go wrong"
Cohesion: 0.12
Nodes (24): Path, Self, Build every group from the environment and `env_file` (`None`: the environment…, 5. What can go wrong, _settings(), _import_ai_config(), CompletedProcess, Path (+16 more)

### Community 97 - "auth_header"
Cohesion: 0.12
Nodes (16): auth_header(), _header(), Bearer header for a user; pass role to mint a token whose role claim differs…, answer(), _answer(), POST a recording to the transcription endpoint; `audio=None` sends no file part…, GET the spoken audio of one transcript line; `route` is "questions" or…, POST a setup for `user`; any field can be overridden, or dropped by passing… (+8 more)

### Community 98 - "get_logger"
Cohesion: 0.09
Nodes (43): bind_log_context(), get_logger(), Logger, Adds fields to every later log line of the current request (or, outside a…, render_text(), 6. Try it yourself, Edge Cases, 5. What can go wrong (+35 more)

### Community 99 - "parse_profile_reply"
Cohesion: 0.29
Nodes (16): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, parametrize, parse_profile_reply: the model's JSON -> a capped, cleaned CandidateProfile, or…, reply(), test_a_fenced_reply_is_read(), test_a_reply_outside_the_schema_is_invalid(), test_a_reply_that_is_not_one_json_object_is_invalid() (+8 more)

### Community 100 - "interviews_report_render.py"
Cohesion: 0.15
Nodes (26): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+18 more)

### Community 101 - "Implementation: U4 Prompt Registry"
Cohesion: 0.13
Nodes (14): 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U4 Prompt Registry, Known Issues, Links (+6 more)

### Community 102 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 103 - "fakes_chat.py"
Cohesion: 0.16
Nodes (19): fill_summaries(), main(), ChatModel, Path, The postings with a summary added where there was none, and one message per…, save_postings(), collections, google_api_core (+11 more)

### Community 104 - "test_feedback_turn.py"
Cohesion: 0.16
Nodes (22): Clock, generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, score(), score_inputs(), score_json(), SlowFirstCall (+14 more)

### Community 105 - "ChatMessage"
Cohesion: 0.07
Nodes (49): ChatMessage, One turn of the conversation sent to the model. The model keeps no memory:…, langchain_message(), prompt_template(), Any, BaseMessage, The conversion of a prompt's text (`prompts_registry.py` reads the files) into…, Our message as a LangChain message object (never a `("role", "text")` tuple:… (+41 more)

### Community 106 - "test_feedback_evals.py"
Cohesion: 0.11
Nodes (42): feedback_trace_output(), What came out next to what was wanted: the verdict, the overall against its…, case(), Grader, main(), parametrize, Step 8 of the feedback plan: the feedback eval task (`--task feedback`). The…, A fake provider: scores every criterion `value`, quoting the start of each… (+34 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.11
Nodes (28): Call, group_requests(), _int(), _json_event(), LogEvent, parse_log(), NamedTuple, Reading the app's own log back: what each request did for an interview, from… (+20 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (24): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+16 more)

### Community 111 - "InterviewerInputs"
Cohesion: 0.10
Nodes (35): InterviewerInputs, Plain values for one interviewer or decide call., Interviewer, ChatModel, UUID, The interview's first question; raises `InterviewerFailedError` when none could…, What the turn does after the decision, before the write call: shared by the…, WritePlan (+27 more)

### Community 112 - "Feature: Langfuse Tracing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: Langfuse Tracing, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.07
Nodes (27): UUID, The user's stored profile for an interview prompt, read live (never copied onto…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me (+19 more)

### Community 115 - "merge_note_rankings"
Cohesion: 0.30
Nodes (14): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores., test_a_job_description_fill_note_also_in_the_profile_side_is_kept_once(), test_a_profile_note_the_job_description_already_picked_is_not_repeated() (+6 more)

### Community 116 - "test_feedback_context.py"
Cohesion: 0.25
Nodes (19): Evidence, FeedbackScore, The score call: every thread whole, nothing droppable. Over its own limit it…, Criterion, What the score call rates, 1 to 5. Which ones apply depends on the question's…, Step 4 of the feedback plan: what the score and write calls send, through the…, score_inputs(), scored() (+11 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_start_with_profile.py"
Cohesion: 0.22
Nodes (17): 5. What can go wrong, embedder(), first_question(), profile_of(), fixture, Starting an interview with the candidate's profile (resume-aware-interview Step…, A synthetic profile whose every free-text field carries `marker`, so a leak…, sent() (+9 more)

### Community 120 - "profile_extract.py"
Cohesion: 0.06
Nodes (45): Condense a long job description once, so later calls send less…, extract_profile(), Extraction, ExtractionFailedError, ChatModel, Exception, NamedTuple, The extraction call: scrubbed résumé text in, a validated profile out (resume-… (+37 more)

### Community 121 - "ReadableRenderer"
Cohesion: 0.19
Nodes (11): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+3 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.13
Nodes (28): corpus(), embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small… (+20 more)

### Community 124 - "test_generation_eval.py"
Cohesion: 0.16
Nodes (32): Read your filled-in sheet, print how often each arm ranked first, then post…, run_ranking(), arm_of(), fill(), generated(), posted(), parametrize, quiet() (+24 more)

### Community 125 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.15
Nodes (12): Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links, Open Questions (+4 more)

### Community 126 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links (+7 more)

### Community 127 - "ReplyAttempts"
Cohesion: 0.20
Nodes (13): Iterate to get `(attempt, seconds_left)` for each reply attempt that may start.…, ReplyAttempts, asyncio, clock_of(), parametrize, The attempt header the four reply loops share (decide, write, write stream,…, `time_left` returning each value in turn., test_a_cancellation_in_the_loop_body_is_not_swallowed() (+5 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "Implementation Plan: Error Handling"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied, Ready to Implement, Requirements (no spec.md: requirement and edge-case IDs are defined here) (+4 more)

### Community 131 - "failed"
Cohesion: 0.16
Nodes (16): pause_for(), Seconds to wait between cases: what `--pause-seconds` asked for, else the…, Slice 6: Feedback and scoring, failed(), labelled(), parametrize, run_decide_case(), test_a_good_streamed_reply_passes_every_check() (+8 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.10
Nodes (38): _clean(), _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship() (+30 more)

### Community 134 - "build_usage_report"
Cohesion: 0.35
Nodes (11): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums(), test_no_percentiles_without_llm_turns() (+3 more)

### Community 135 - "Blind ranking"
Cohesion: 0.06
Nodes (33): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid, Setup notes-qa-junior (+25 more)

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
Nodes (92): InterviewQuestion, InterviewSession, A question as it was shown: written by the LLM, or (older sessions) stored up…, InterviewsRepository, Any, datetime, Session, UUID (+84 more)

### Community 142 - "LogCapture"
Cohesion: 0.12
Nodes (8): StringIO, AppLogs, LogCapture, LoggedLine, Path, What the real logging pipeline wrote during a test: the file's JSON lines and…, One JSON line of the log file, read the way older tests read a log record:…, _shown()

### Community 143 - "check_prompts"
Cohesion: 0.10
Nodes (36): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 1. Why it exists (+28 more)

### Community 144 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional (+6 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "retrieval_run_scores"
Cohesion: 0.09
Nodes (34): _print_retrieval_row(), The run's averages, as the console prints them: an errored case counts as a…, One retrieval case's outcome: the ranking by meaning and its metrics, the…, retrieval_run_scores(), RetrievalRow, Approaches Considered, Architecture & Design, Blockers & Resolutions (+26 more)

### Community 148 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "Role"
Cohesion: 0.20
Nodes (23): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, BaseModel, Role (+15 more)

### Community 151 - "Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.10
Nodes (20): Each active note's roles and levels, by note key: who can be given it (the eval…, Baseline Failures, Changes Made, Check results, Current Step, Debug Log, Deviations from Plan, Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?) (+12 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.14
Nodes (25): embedder(), has_notes(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, retrieval_lines(), session_of(), started() (+17 more)

### Community 156 - "ground_profile"
Cohesion: 0.21
Nodes (18): _appears(), ground_profile(), keep(), _normalized(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, The profile with every short item the source text does not contain dropped, and…, profile() (+10 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - "decision"
Cohesion: 0.21
Nodes (22): _session(), 5. What can go wrong, Deviations from Plan, decision(), labelled_cases(), The trace id the fake gives a case in the given repeat's run (write and stream…, run_decide(), scores_on() (+14 more)

### Community 160 - "test_profile_evals.py"
Cohesion: 0.21
Nodes (9): run_one(), ChatModel, run_case(), LabelledModel, Any, The profile eval runner offline: every synthetic case builds into a readable…, Answers each case with its own label, so the scores test the pipeline and the…, test_a_model_that_answers_the_labels_scores_one_everywhere() (+1 more)

### Community 161 - "compute_overall"
Cohesion: 0.22
Nodes (12): compute_overall(), QuestionScore, The mean of every criterion score of every main question, rounded half up to…, Plain, stiff, always valid: built from the stored scores and the score call's…, _template_note(), template_text(), 6. Try it yourself, score() (+4 more)

### Community 162 - "test_knowledge_ingest_cli.py"
Cohesion: 0.11
Nodes (25): main(), _parser(), ArgumentParser, Session, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, Progress (+17 more)

### Community 163 - "hint_for"
Cohesion: 0.18
Nodes (11): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the…, reason_codes(), test_a_rate_limit_hint_says_it_is_not_a_quality_problem(), test_every_other_failure_has_a_hint() (+3 more)

### Community 164 - ".retrieve"
Cohesion: 0.23
Nodes (10): _log_level(), NamedTuple, UUID, `profile_query` is the candidate profile's short items (only for an interview…, Retrieval, _skipped(), 4. How it works, Ready to Implement (+2 more)

### Community 165 - "test_prompt_sync.py"
Cohesion: 0.17
Nodes (18): fixture, parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), sdk(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing() (+10 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links (+7 more)

### Community 167 - "interviews_model.py"
Cohesion: 0.05
Nodes (64): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so… (+56 more)

### Community 169 - "typing"
Cohesion: 0.03
Nodes (64): The embedding contract features code against, separate from the chat model. An…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, as_chain(), BaseChatModel, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, A bare chat model (tests, a single provider) is a chain of one., _finish_reason(), AIMessage (+56 more)

### Community 170 - "interviews_feedback_evals.py"
Cohesion: 0.06
Nodes (53): ThreadTurn, Who wrote the feedback text: the write call, or the code's template when that…, TextSource, Band, _band_check(), check_feedback(), criterion_spread(), feedback_dataset_items() (+45 more)

### Community 171 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.12
Nodes (15): 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U2 — One tenacity retry policy for the AI call layer, Known Issues (+7 more)

### Community 172 - "Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)"
Cohesion: 0.15
Nodes (14): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+6 more)

### Community 173 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 174 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.08
Nodes (22): 2. Open work on 8a (yours, in this order), 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Knowledge-base RAG for the question writer (Slice 8a) (+14 more)

### Community 175 - "test_decide.py"
Cohesion: 0.29
Nodes (17): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build() (+9 more)

### Community 176 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.15
Nodes (12): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 177 - "summarize_job_description"
Cohesion: 0.17
Nodes (19): ChatModel, NamedTuple, What one summary call gave: the usable summary (None when it can't replace the…, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), SummaryOutcome, llm_lines(), no_retry_waits() (+11 more)

### Community 178 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 179 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): 13. Phase 2 real runs (yours), Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 180 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 181 - "U3b1 stage 4 (feedback on LangChain, structured score) vs. the baseline"
Cohesion: 0.08
Nodes (20): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Failures, Langfuse nesting (spec assumption to verify), Scores (+12 more)

### Community 182 - "interviews_context.py"
Cohesion: 0.05
Nodes (83): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, PromptStore, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in…, A store that only ever sends the repo files: the default for strategies built…, The route's last good Langfuse text, else its routed repo version. Never does… (+75 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "QuestionCategory"
Cohesion: 0.05
Nodes (77): _check_question(), Decision, HeaderSplit, InterviewerReply, _normalized(), parse_decision_reply(), parse_interviewer_reply(), parse_streamed_reply() (+69 more)

### Community 185 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.20
Nodes (9): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 186 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 187 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.16
Nodes (18): Baseline Failures, Baseline Failures, Baseline Failures, Baseline Failures, Baseline Failures, Baseline Failures, budget(), llm_lines() (+10 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 190 - "Feature: Start an Interview (backend)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: Start an Interview (backend), Functional, Goal, Non-Functional, Out of Scope (+4 more)

### Community 191 - "run_task"
Cohesion: 0.27
Nodes (13): console_number(), run_task(), test_a_failed_check_is_scored_false_with_its_detail(), test_a_provider_error_scores_the_case_failed_and_errored_with_the_class(), test_a_write_result_shows_the_reply_and_the_notes_but_no_expected_action(), test_a_write_run_per_repeat_carries_what_produced_it(), test_each_case_shows_what_was_judged(), test_every_check_is_scored_on_each_write_case() (+5 more)

### Community 193 - "test_reply_contract.py"
Cohesion: 0.08
Nodes (42): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split), Acceptance Criteria, Blockers (+34 more)

### Community 203 - "ContextManager"
Cohesion: 0.09
Nodes (52): ContextManager, estimate_tokens(), Task, WindowLedger, A note an interview was given: what the question writer sees (competency and…, ReferenceNote, test_over_the_limit_drops_ledger_entries_first_then_window_turns_never_the_latest(), manager() (+44 more)

### Community 207 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues (+8 more)

### Community 212 - "test_write.py"
Cohesion: 0.31
Nodes (16): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried() (+8 more)

### Community 220 - "LLMError"
Cohesion: 0.05
Nodes (67): log_switch(), Logger, One event per hand-over: provider names and the error class only, never text., _run(), attempt(), invoke(), LLMBadResponseError, LLMError (+59 more)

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

### Community 234 - "ErrorResponse"
Cohesion: 0.21
Nodes (12): ErrorResponse, Completed Steps, Test Cases, Acceptance Criteria, Project Conventions, Project Conventions, Acceptance Criteria, Project Conventions (+4 more)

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

### Community 244 - "test_env_contract.py"
Cohesion: 0.09
Nodes (26): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Settings refactor (grouped, owned by their users), Overview, Project Rules Applied, Skills Consulted (+18 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.09
Nodes (23): Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, SpeechSettings, SttSettings, TtsSettings, 1. Why it exists, 2. What it is (+15 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 249 - "Implementation: Eval runs in Langfuse (scores + datasets)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Deviations from Plan, Implementation: Eval runs in Langfuse (scores + datasets), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 250 - "profile_route.py"
Cohesion: 0.17
Nodes (15): delete_profile(), get_profile(), post, ProfileUser, A PDF or Word résumé (multipart part `file`, up to 2 MB and 5 pages) becomes…, The signed-in user's profile; 404 `PROFILE_NOT_FOUND` before the first upload., Remove the signed-in user's profile for good; 204 also when there was none., upload_resume() (+7 more)

### Community 251 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 252 - "RetryPolicy"
Cohesion: 0.03
Nodes (71): open_stream(), Attempted, _Call, _OutOfTime, BaseException, Logger, T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync… (+63 more)

### Community 253 - "test_prompt_store_lifespan.py"
Cohesion: 0.13
Nodes (12): fastapi_testclient, The app lifespan builds the prompt store and the context manager that uses it,…, test_a_served_label_is_picked_up_in_the_background_and_the_refresh_stops_on_shutdown(), test_repo_mode_never_asks_langfuse_for_a_prompt(), test_the_lifespan_builds_the_store_and_a_context_manager_that_uses_it(), test_without_a_lifespan_the_context_manager_is_the_repo_one(), The app lifespan runs the prompt check before anything else (prompt-registry…, The app lifespan builds the tracer once and flushes it on shutdown (langfuse-… (+4 more)

### Community 255 - "5. What can go wrong"
Cohesion: 0.29
Nodes (8): 5. What can go wrong, check_ai(), Every `app/ai` import of a feature module (`app.modules...`): the AI package is…, test_a_core_file_importing_the_ai_package_is_reported(), test_a_feature_importing_another_features_tooling_is_reported(), test_an_ai_file_importing_a_feature_module_is_reported(), test_an_ai_file_importing_only_core_and_its_own_package_is_clean(), test_the_real_ai_package_imports_no_feature_module()

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - ".stream"
Cohesion: 0.36
Nodes (4): Step 11: `FakeProvider.stream`, Tests Pending, ReasoningEffort, A text reply is streamed word by word; a FakeStream as scripted. An LLMError…

### Community 258 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 259 - "JobRole"
Cohesion: 0.05
Nodes (105): prompt_registry(), The app's registry, loaded once per process., InterviewType, JobRole, Level, MessageKind, StrEnum, Transcript item kinds: a question comes from interview_questions, the other two… (+97 more)

### Community 260 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.17
Nodes (11): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+3 more)

### Community 261 - "Feature: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal, Non-Functional (+5 more)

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
Cohesion: 0.18
Nodes (6): get_page_fetcher(), Tests swap in a fetcher with a fake resolver and transport: no network., Request, Response, The outside world of a test: which names resolve where, what each host serves,…, Web

### Community 266 - "Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Eval log (+5 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "AppError"
Cohesion: 0.10
Nodes (30): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+22 more)

### Community 270 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+2 more)

### Community 271 - "interviews_feedback.py"
Cohesion: 0.16
Nodes (19): _check_lengths(), FeedbackThread, _has_markup(), _normalized(), BaseModel, NamedTuple, _question_score(), End-of-interview feedback: what the score and write calls must return, and the… (+11 more)

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions (+6 more)

### Community 273 - "test_ai_config.py"
Cohesion: 0.14
Nodes (43): EmbeddingsSettings, GoogleSettings, Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones…, Reference-note retrieval, through Gemini's native endpoint. The key is…, env(), _google(), _load() (+35 more)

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
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+4 more)

### Community 291 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 292 - "interviewer_v4.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 293 - "Implementation Plan: Langfuse Tracing"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 296 - "._generate"
Cohesion: 0.50
Nodes (3): Any, BaseMessage, ChatResult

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

### Community 304 - "Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Functional, Goal, Non-Functional, Out of Scope (+4 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.12
Nodes (14): The notes stored for this interview at start, rank order; none for interviews…, 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links (+6 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.05
Nodes (63): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, BaseModel, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip., SynthesisResult (+55 more)

### Community 309 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.09
Nodes (21): LlmSettings, model_validator, 4. How it works, Assertion edits for renamed setting paths (AC10), Completed Steps, Current Step, Debug Log, Deviations from Plan (+13 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "Implementation Plan: UUID primary keys"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: UUID primary keys, Overview, Project Rules Applied, Ready to Implement, Requirements (no spec; derived) -> Implementation (+2 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Implementation Steps"
Cohesion: 0.06
Nodes (41): Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler, log_retrieval(), Which reference notes an interview got at start: mode, count, scores, how many…, Deviations from Plan (+33 more)

### Community 315 - "test_reaction_pick.py"
Cohesion: 0.21
Nodes (16): LevelGroup, Reactions are warmer for people early in their career and briefer for…, pick_reaction(), Random, A predefined, neutral acknowledgement for the answer just given; never the same…, Testing Strategy, pick(), parametrize (+8 more)

### Community 316 - "WithInterviewData"
Cohesion: 0.06
Nodes (34): The labelled text the write call is asked for (the parser reads it back…, A main-question write that carries the interview's own data: reference notes…, How many notes and whether the profile went into this write (numbers only, for…, WithInterviewData, Data, What an interviewer write carries beyond the job description; it picks the…, build_messages(), The user message (the system prompt is a template), the fenced text, and… (+26 more)

### Community 317 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 318 - "test_eval_runs.py"
Cohesion: 0.06
Nodes (52): _evaluation(), git_commit(), notes_fingerprint(), pacer(), Any, CompletedProcess, Score, What every eval task moved onto Langfuse experiments shares (langfuse-… (+44 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "Implementation: Error Handling"
Cohesion: 0.18
Nodes (10): Baseline Failures, Implementation: Error Handling, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status, Suggested Commit (+2 more)

### Community 322 - "hints_of"
Cohesion: 0.29
Nodes (11): hints_of(), mentions(), The hints on one case's result in Langfuse., test_a_cut_off_reply_hints_at_max_tokens_before_quality(), test_a_provider_error_hints_that_it_is_not_a_quality_problem(), down(), test_a_reply_that_does_not_parse_hints_at_the_format(), test_a_right_action_with_a_different_gap_hints_at_an_ambiguous_label() (+3 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "Feature: Role-Based Access Control (single JWT)"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Role-Based Access Control (single JWT), Goal, Non-Functional, Out of Scope (+4 more)

### Community 325 - "test_retry_budget.py"
Cohesion: 0.18
Nodes (12): anyio_backend(), Clock, counting(), fixture, The worst-case number of HTTP calls one logical call can make, across both…, Fake time: only the retry waits move it, so the HTTP calls themselves are…, A transport handler that answers from `responses` in turn and counts the…, run_decide() (+4 more)

### Community 326 - "prompts_registry.py"
Cohesion: 0.24
Nodes (7): Path, The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, _read(), Which text each route sends: Langfuse's, when it matches a registry version of…, dataclasses, functools, threading

### Community 327 - "RecordingClient"
Cohesion: 0.12
Nodes (10): stream(), submit_the_same_answer_elsewhere(), fresh_limiter(), owner(), fixture, Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, Fake wall clock for the claim token and the stale takeover., recording() (+2 more)

### Community 328 - "test_create_admin.py"
Cohesion: 0.40
Nodes (9): verify_password(), main(), Session, _no_prompt(), test_existing_user_is_promoted_without_touching_the_password(), test_invalid_email_is_rejected_before_prompting(), test_new_admin_password_follows_registration_rules(), test_running_twice_is_a_no_op() (+1 more)

### Community 329 - "Implementation Plan: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.20
Nodes (9): Architecture & Design, Blockers & Resolutions, Goals and edge cases (stand-in for the spec), Implementation Plan: Three New Interview Roles (designer, qa, devops), Overview, Project Rules Applied, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 330 - "StreamedTurn"
Cohesion: 0.18
Nodes (8): Affected Files & Patterns, parse_sse(), NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, Split a text/event-stream body into (event, data) pairs; returns them and the…, _stream(), StreamedTurn

### Community 331 - "U0 baselines"
Cohesion: 0.22
Nodes (8): Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines, U5a baselines (new retrieval case set; notes vs no notes)

### Community 332 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 333 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 334 - "note_parsing.py"
Cohesion: 0.23
Nodes (8): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), `parse_note` and `load_corpus` with the real section splitter, for tests that…

### Community 335 - "pytest"
Cohesion: 0.13
Nodes (19): pytest, parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text(), candidate_messages(), noted() (+11 more)

### Community 336 - "InvalidReplyError"
Cohesion: 0.31
Nodes (7): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, 7. What surprised me, Architecture & Design

### Community 337 - "Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 8. Check your understanding, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback), stored_scores_json(), test_a_stale_row_with_stored_scores_is_taken_over_and_only_the_write_call_runs()

### Community 338 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c), test_two_columns_are_read_left_then_right_with_sentences_unmixed()

### Community 339 - "LLMTimeoutError"
Cohesion: 0.08
Nodes (31): LLMTimeoutError, 1. Why it exists, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+23 more)

### Community 340 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 341 - "GoogleEmbedder"
Cohesion: 0.03
Nodes (81): Embedder, EmbeddingResult, BaseModel, Protocol, GoogleEmbedder, Any, BaseTransport, Response (+73 more)

### Community 344 - "SafeFetcher"
Cohesion: 0.07
Nodes (26): _decode(), FetchedPage, FetchError, is_public_address(), BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach… (+18 more)

### Community 347 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 348 - "interviews/conftest.py"
Cohesion: 0.05
Nodes (79): get_chat_model(), get_tracer(), ChatModel, Request dependencies for the AI services every feature shares, built once at…, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); a disabled tracer when the lifespan…, Per-user caps on paid speech calls. One limiter instance per process: every…, RateLimiter (+71 more)

### Community 354 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 361 - ".__call__"
Cohesion: 0.40
Nodes (3): Receive, Scope, Send

### Community 362 - "ProviderChatModel"
Cohesion: 0.29
Nodes (8): _message(), ProviderChatModel, AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult, `route` is one provider, or a function from the call's system prompt to the…

### Community 363 - "check_sdks"
Cohesion: 0.22
Nodes (11): Review, check_sdks(), _imports(), _is_llm_library(), parametrize, Every import of LangChain or a vendor SDK in an `app/` file outside `app/ai/`…, (absolute module, imported names) per import statement; relative imports…, test_a_feature_folder_importing_langchain_or_a_vendor_sdk_is_reported() (+3 more)

### Community 364 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

### Community 367 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 368 - "profile_extract_v1.md"
Cohesion: 0.40
Nodes (4): Constraints, Input, Role, Task

### Community 371 - ".record_turn"
Cohesion: 0.04
Nodes (53): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, ErrorBody, BaseModel, Save one whole turn in one commit: advance the session, the answer, the…, done() (+45 more)

## Knowledge Gaps
- **1334 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1329 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3126 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **62 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `test_langchain_behaviour.py`, `profile_service.py`, `interviews_answer_service.py`, `main.py`, `test_summary_evals.py`, `interviews_schema.py`, `Feature: Langfuse experiments for the interviews evals`, `run_generation`, `test_feedback_endpoint.py`, `LLMResult`, `test_profile_extract.py`, `test_ranking_verdict.py`, `decision`, `FakeChatModel`, `test_profile_evals.py`, `Any`, `test_prompt_sync.py`, `ChatTrace`, `typing`, `interviews_feedback_evals.py`, `llm`, `test_decide.py`, `summarize_job_description`, `interviews_context.py`, `interviews_rag_evals.py`, `test_tracing_routes.py`, `test_eval_runs.py`, `prompts_sync.py`, `test_retrieval_service.py`, `test_chat_stream.py`, `prompts_registry.py`, `RecordingClient`, `FakeClient`, `interviews_feedback_service.py`, `CandidateProfile`, `test_write.py`, `GoogleEmbedder`, `FakeProvider`, `test_evals.py`, `test_prompt_store.py`, `interviews/conftest.py`, `interviews_evals.py`, `5. What can go wrong`, `test_feedback_turn.py`, `ChatMessage`, `test_feedback_evals.py`, `InterviewerInputs`, `profile_extract.py`, `Implementation: Eval runs in Langfuse (scores + datasets)`, `test_retrieval_eval.py`, `test_generation_eval.py`, `test_prompt_store_lifespan.py`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `.stream`, `JobRole`, `FakeEmbedder`, `interviews_answer_service.py`, `main.py`, `AppError`, `User`, `Implementation Plan: LLM as the Interviewer (it asks the questions)`, `LLMResult`, `FakeChatModel`, `Implementation Plan: Langfuse Tracing`, `ChatTrace`, `typing`, `llm`, `summarize_job_description`, `test_gateway.py`, `QuestionCategory`, `Cuewise BE — Project Instructions`, `interviews_rag_evals.py`, `test_stream_turn.py`, `test_retrieval_service.py`, `test_chat_stream.py`, `test_knowledge_ingest.py`, `LLMTimeoutError`, `GoogleEmbedder`, `FakeProvider`, `interviews_evals.py`, `LLMRequestError`, `InterviewerInputs`, `Feature: Langfuse Tracing`, `profile_extract.py`, `RetryPolicy`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Why does `FakeProvider` connect `FakeProvider` to `test_langchain_behaviour.py`, `.stream`, `FakeEmbedder`, `JobRole`, `Learn: a provider fallback chain (U3c, built; real-model runs pending)`, `failed`, `interviews_answer_service.py`, `main.py`, `run_generation`, `test_feedback_endpoint.py`, `Implementation Plan: LLM as the Interviewer (it asks the questions)`, `LLMResult`, `decision`, `Feature: Context Management for the Interview LLM Calls`, `Any`, `Implementation Plan: Langfuse Tracing`, `Feature: AI module restructure (`app/ai/` by capability)`, `llm`, `QuestionCategory`, `interviews_rag_evals.py`, `test_stream_turn.py`, `run_task`, `hints_of`, `ContextManager`, `Implementation: AI module restructure`, `LLMTimeoutError`, `Slices in detail`, `test_evals.py`, `LLMError`, `interviews/conftest.py`, `ChatMessage`, `ErrorResponse`, `check_sdks`, `ProviderChatModel`, `test_generation_eval.py`, `.record_turn`, `The fundamentals`, `test_a_valid_docx_gives_its_paragraphs_then_its_table`, `Implementation Plan: Résumé upload and candidate profile (Slice 8c)`, `RetryPolicy`, `Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 56 INFERRED edges - model-reasoned connections that need verification._
- **Are the 30 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Are the 60 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 60 INFERRED edges - model-reasoned connections that need verification._
- **Are the 99 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 99 INFERRED edges - model-reasoned connections that need verification._
# Graph Report - cuewise-be  (2026-12-04)

## Corpus Check
- 613 files · ~603,114 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 4, .example 1, .ini 1)

## Summary
- 8481 nodes · 23955 edges · 390 communities (329 shown, 61 thin omitted)
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 4769 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `959b1e48`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- test_retry.py
- test_generation_arms.py
- test_interview_report.py
- errors.py
- User
- interviews_constants.py
- test_job_url_utils.py
- ai_config.py
- test_summary_evals.py
- test_settings_base.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_deepgram.py
- SettingsGroup
- bind_log_context
- test_safe_fetch.py
- test_generation_eval.py
- WithInterviewData
- cuewise-be
- profile_route.py
- profile_resume_files.py
- test_feedback_endpoint.py
- Feature: Interview History List (backend)
- interviews_write.py
- fake_reply
- test_context.py
- Feature: Context Management for the Interview LLM Calls
- FakeChatModel
- EmbeddingKind
- InputCase
- test_profile_eval_metrics.py
- interviews_rag_evals.py
- test_knowledge_utils.py
- test_chat_stream.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_chat_contract.py
- test_list_users.py
- LLMResult
- test_transcribe.py
- test_config.py
- test_profile_read_resume.py
- retrieval_run_scores
- DeepgramTranscriber
- test_context_strategies.py
- interviews_feedback_evals.py
- test_create_interview.py
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- test_ranking_verdict.py
- logging.py
- test_tracing_routes.py
- test_feedback_contract.py
- Rules
- prompts_registry.py
- ChatTrace
- FakeEmbedder
- FeedbackThread
- test_profile_routes.py
- test_retrieval_case_set.py
- RequestContextMiddleware
- Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_stream_turn.py
- FakeClient
- exception_handlers.py
- ._run
- test_speech.py
- Implementation: Résumé upload and candidate profile (Slice 8c)
- CandidateProfile
- scrub_contacts
- Langfuse
- interviews_report_render.py
- test_knowledge_ingest.py
- test_tracing.py
- QuestionCategory
- failed
- test_job_description_summary.py
- How to evaluate an AI feature: from the command to the fix
- Feature: Interview Feedback and Scoring (Slice 6)
- test_answer_stream.py
- FakeProvider
- test_prompt_store.py
- Learn: Context management (what to send, and what it costs)
- interviews_evals.py
- done
- Langfuse Observability
- ._next
- 5. What can go wrong
- FeedbackCaseResult
- analyze_rollup
- profile_reply.py
- interviews_job_url_utils.py
- Implementation: U4 Prompt Registry
- Implementation: Context Management for the Interview LLM Calls
- run_retrieval
- test_feedback_turn.py
- case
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
- Implementation Plan: LLM as the Interviewer (it asks the questions)
- The fundamentals
- Langfuse Implementation Notes
- test_answer_with_profile.py
- .score
- get_logger
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- Project
- auth_header
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- .load
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Implementation: U5n — Make the notes help
- test_profile_redaction.py
- Judge Calibration
- profile_resume_utils.py
- build_usage_report
- Blind ranking
- hint_for
- Prompt Engineering
- Implementation: Split interviews_dependencies.py by responsibility
- Langfuse Implementation Notes
- interviews_service.py
- app_logs
- load_registry
- Feature: Langfuse experiments for the interviews evals
- Langfuse v4 project migration
- Judge Calibration
- Slices in detail
- Langfuse CI/CD
- Prompt Engineering
- Feature: Settings refactor (grouped, owned by their users)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: Agentic Workflow v2
- SafeFetcher
- test_start_reference_notes.py
- Role
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- test_evals.py
- Feature: Start an Interview (backend)
- score_json
- test_reaction_pick.py
- Tracer
- Completed Steps
- Implementation Plan: Error Handling
- Implementation: LLM as the Interviewer (it asks the questions)
- interviews_model.py
- test_start_with_profile.py
- test_chat_stream_live.py
- Implementation: Error Handling
- Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)
- 4. How it works
- Implementation: U1 structlog (structured JSON logs)
- test_decide.py
- Implementation: Three New Interview Roles (designer, qa, devops)
- summarize_job_description
- Implementation: Follow-up Questions (decide / write split)
- Implementation: Langfuse experiments for the interviews evals
- Learnings: U5n — Make the notes help
- U3b1 stage 4 (feedback on LangChain, structured score) vs. the baseline
- interviews_context.py
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- interviews_reply.py
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Plan: Three New Interview Roles (designer, qa, devops)
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- Platform and DevOps practice
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- Feature: Role-Based Access Control (single JWT)
- types.py
- users_utils.py
- test_reply_contract.py
- ContextManager
- Implementation: Résumé-aware interview (Slice 8d)
- ErrorResponse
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
- llm
- Feature: U5n — Make the notes help
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- note_parsing.py
- U0 baselines
- test_layers.py
- Feature: Job URL (Slice 8b)
- KnowledgeRepository
- test_log_context.py
- JobRole
- Implementation: AI module restructure
- Learn: Langfuse experiments for the interviews evals
- feedback_score_v1.md
- Learn: Adding interview roles (designer, qa, devops)
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- test_context_controller.py
- Learn: Splitting the interviews dependency wiring
- parse_write_reply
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
- pytest
- Implementation Plan: Split interviews_dependencies.py by responsibility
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
- Implementation Plan: Context Management for the Interview LLM Calls
- interviews_feedback_service.py
- profile_evals.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- test_answer_interview.py
- Learn: Calling an LLM safely (Slice 1, interviewer reaction)
- Feature: LLM as the Interviewer (it asks the questions)
- test_speech_contracts.py
- test_retry_budget.py
- Setup complete-behavioral-junior+resume
- RecordingClient
- Setup long-job-description-frontend-junior
- test_shipped_corpus.py
- Implementation Plan: Follow-up Questions (decide / write split)
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- InterviewQuestion
- Implementation Plan: Job URL (Slice 8b)
- 5. What can go wrong
- Setup neither-devops-mid
- Setup notes-designer-mid
- Implementation: Layered Modules (route -> controller -> service -> repository)
- GoogleEmbedder
- safe_fetch.py
- Learn: Résumé upload and the candidate profile (Slice 8c)
- typing
- FeedbackSettings
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- Setup strong-backend-mid
- Implementation Steps
- test_tracing_lifespan.py
- test_knowledge_ingest_cli.py
- complete_chat
- Learn: Layered architecture (route -> controller -> service -> repository)
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- compute_overall
- profile_extract_v1.md
- interviewer_v10.md
- interviewer_v9.md
- RetryPolicy
- validate_summary
- U2 (tenacity) vs. the U0 baseline
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- U5n: notes per input case vs the notes-on baseline
- Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)
- assess_evidence
- U3c (provider chain, question bank removed, old layer deleted) vs. the baseline
- experiments
- lf
- .__init__

## God Nodes (most connected - your core abstractions)
1. `Tracer` - 186 edges
2. `FakeChatModel` - 183 edges
3. `FakeProvider` - 148 edges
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

## Communities (390 total, 61 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.07
Nodes (48): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, google_protobuf, google_rpc, Any, chunks() (+40 more)

### Community 1 - "test_retry.py"
Cohesion: 0.14
Nodes (42): anyio_lowlevel, parse_retry_after(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, 5. What can go wrong, anyio_backend(), Clock, fields(), make_policy() (+34 more)

### Community 2 - "test_generation_arms.py"
Cohesion: 0.09
Nodes (38): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, 5. What can go wrong, 6. Try it yourself, AlignedEmbedder, backend_notes(), notes_of(), fixture (+30 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.10
Nodes (65): analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http(), emit_start(), html_for() (+57 more)

### Community 4 - "errors.py"
Cohesion: 0.06
Nodes (51): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+43 more)

### Community 5 - "User"
Cohesion: 0.04
Nodes (101): alias, AnswerControllerDep, JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, NotFoundError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,… (+93 more)

### Community 6 - "interviews_constants.py"
Cohesion: 0.04
Nodes (114): InterviewerUnavailableError, QuestionNotCurrentError, Every LLM provider failed (or the reply was unusable) before a question could…, current_request_id(), log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, MessageKind, MessageRole (+106 more)

### Community 7 - "test_job_url_utils.py"
Cohesion: 0.09
Nodes (51): _job_url(), Shape only: http(s), a host, a valid port, no credentials. Whether the address…, _fit(), JobText, NamedTuple, The shared tail: a posting with enough text, cut to the job-description cap., _sizes(), extract_job_text() (+43 more)

### Community 8 - "ai_config.py"
Cohesion: 0.10
Nodes (30): AiSettings, LlmSettings, ProviderConfig, BaseModel, model_validator, Self, One listed provider, resolved from its vendor settings., ChatChain (+22 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (49): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+41 more)

### Community 10 - "test_settings_base.py"
Cohesion: 0.08
Nodes (48): check_env_file(), env_names(), load_subgroups(), Any, BaseModel, Path, Self, Build the group from the environment and `env_file`; `None` reads the… (+40 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (36): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+28 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Learning Log (`learnings.md`), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.10
Nodes (38): anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+30 more)

### Community 16 - "SettingsGroup"
Cohesion: 0.06
Nodes (30): EmbeddingsSettings, GoogleSettings, LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones… (+22 more)

### Community 17 - "bind_log_context"
Cohesion: 0.18
Nodes (22): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, log_retrieval(), log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, Which reference notes an interview got at start: mode, count, scores, how many…, analyze_interview(), render_text() (+14 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.11
Nodes (45): FetchedPage, Response, Refused before connecting, or the network side failed (DNS, timeout,…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError, UrlUnreachableError, FakeResolver, fetcher() (+37 more)

### Community 19 - "test_generation_eval.py"
Cohesion: 0.14
Nodes (33): arm_of(), corpus(), fill(), generated(), lf(), posted(), fixture, parametrize (+25 more)

### Community 20 - "WithInterviewData"
Cohesion: 0.05
Nodes (45): The labelled text the write call is asked for (the parser reads it back…, A main-question write that carries the interview's own data: reference notes…, How many notes and whether the profile went into this write (numbers only, for…, WithInterviewData, Data, What an interviewer write carries beyond the job description; it picks the…, Affected Files & Patterns, Approaches Considered (+37 more)

### Community 26 - "profile_route.py"
Cohesion: 0.17
Nodes (15): delete_profile(), get_profile(), post, ProfileUser, A PDF or Word résumé (multipart part `file`, up to 2 MB and 5 pages) becomes…, The signed-in user's profile; 404 `PROFILE_NOT_FOUND` before the first upload., Remove the signed-in user's profile for good; 204 also when there was none., upload_resume() (+7 more)

### Community 27 - "profile_resume_files.py"
Cohesion: 0.10
Nodes (37): build_file(), The case as the file a candidate would upload. Hidden lines are white (PDF) or…, _content(), _escape(), _fill(), Image, make_pdf(), plain_zip() (+29 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.20
Nodes (32): interview(), post(), parametrize, POST and GET /api/v1/interviews/{id}/feedback: the end-to-end seam for the…, Insert a stored interview: one main question per answer, optional follow-ups…, row(), rows(), rows_of() (+24 more)

### Community 29 - "Feature: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal, Non-Functional (+5 more)

### Community 30 - "interviews_write.py"
Cohesion: 0.07
Nodes (40): decide(), ChatModel, UUID, At most two attempts within the decide cap; any failure means "next_question"…, BaseModel, T, `schema` set: a structured call (the model fills it; `parse` still checks the…, ChatModel (+32 more)

### Community 31 - "fake_reply"
Cohesion: 0.08
Nodes (36): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, extract_profile(), ExtractionFailedError, ChatModel, Exception, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the…, Raises ExtractionFailedError, or EmptyProfileError when a valid reply holds no… (+28 more)

### Community 32 - "test_context.py"
Cohesion: 0.07
Nodes (42): prompt_template(), Any, The conversion of a prompt's text (`prompts_registry.py` reads the files) into…, What the template sends for `values`, in our message shape: the system text,…, The system message from a prompt's `{{name}}` text, then the history through a…, render_messages(), ChatPromptTemplate, functools (+34 more)

### Community 33 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.08
Nodes (58): 5. What can go wrong, 5. What can go wrong, call(), chain(), anyio, BaseModel, parametrize, The provider chain (U3c step 1): `complete_chat`, `complete_structured` and… (+50 more)

### Community 35 - "EmbeddingKind"
Cohesion: 0.13
Nodes (31): EmbeddingKind, EmbeddingSizeError, StrEnum, A vector of another length than configured. Vectors of different sizes can't be…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, langchain_core_embeddings, Clock, make_embedder() (+23 more)

### Community 36 - "InputCase"
Cohesion: 0.06
Nodes (47): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, _grouped(), GroupedSetup, load_generation_profiles(), load_grouped_setups(), _print_retrieval_modes(), Any (+39 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.09
Nodes (50): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+42 more)

### Community 38 - "interviews_rag_evals.py"
Cohesion: 0.06
Nodes (73): ArmSummary, build_sheet(), _check_verdict(), competencies_of(), distractor_outranks(), filter_baseline(), _group_verdict(), GroupVerdict (+65 more)

### Community 39 - "test_knowledge_utils.py"
Cohesion: 0.08
Nodes (49): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, _hash(), _listed(), load_corpus() (+41 more)

### Community 40 - "test_chat_stream.py"
Cohesion: 0.15
Nodes (29): 1. Why it exists, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Still open, Learn: the interview calls on LangChain (U3b1), anyio_backend(), fixture (+21 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_chat_contract.py"
Cohesion: 0.11
Nodes (30): Build, langchain_core_prompts, StreamOutcome, _collect(), _fake(), _fake_stream(), _gemini(), _gemini_stream() (+22 more)

### Community 44 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

### Community 45 - "LLMResult"
Cohesion: 0.03
Nodes (89): anyio, The embedding contract features code against, separate from the chat model. An…, as_chain(), log_switch(), BaseChatModel, Logger, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, A bare chat model (tests, a single provider) is a chain of one. (+81 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.08
Nodes (29): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, enum (+21 more)

### Community 47 - "test_config.py"
Cohesion: 0.09
Nodes (29): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links (+21 more)

### Community 48 - "test_profile_read_resume.py"
Cohesion: 0.21
Nodes (24): make_docx(), A copy of a zip (a DOCX) with parts added or replaced: macros, embedded…, rezip(), read_resume(), ResumeUnsupportedRefusal, Run, parametrize, read_resume: untrusted résumé bytes -> visible text in reading order, or a… (+16 more)

### Community 49 - "retrieval_run_scores"
Cohesion: 0.16
Nodes (24): Score, One retrieval case's outcome: the ranking by meaning and its metrics, the…, The run's averages, as the console prints them: an errored case counts as a…, retrieval_run_scores(), _retrieval_scores(), RetrievalRow, case(), CaseKind (+16 more)

### Community 50 - "DeepgramTranscriber"
Cohesion: 0.07
Nodes (39): _google_chat_model(), BaseChatModel, _DeepgramAdapter, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer(), build_transcriber(), Speech-to-text for voice answers; None without a key. Never traced: audio and…, Text-to-speech for the interviewer's voice; None without a key (the interview… (+31 more)

### Community 51 - "test_context_strategies.py"
Cohesion: 0.15
Nodes (40): ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., decide(), fu(), full(), inputs(), parametrize (+32 more)

### Community 52 - "interviews_feedback_evals.py"
Cohesion: 0.08
Nodes (36): ScoreResult, ThreadTurn, _Attempts, FeedbackGenerator, NamedTuple, The two LLM calls of end-of-interview feedback: score (closed JSON), then write…, Scored, WriteOutcome (+28 more)

### Community 53 - "test_create_interview.py"
Cohesion: 0.17
Nodes (18): parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_different_users_each_keep_their_own_in_progress_session(), test_failure_while_saving_questions_rolls_everything_back() (+10 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.14
Nodes (36): fail(), error(), import_url(), _post(), long_posting(), page(), paste(), fixture (+28 more)

### Community 56 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal, Known limits (+7 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.11
Nodes (34): QuestionKind, A main question opens a thread; a follow-up digs into the latest answer of that…, _answer_growth(), Bundle, _call_table(), Checks, bad_parent(), _consistency() (+26 more)

### Community 58 - "test_ranking_verdict.py"
Cohesion: 0.11
Nodes (43): group_verdicts(), GroupVariety, _post_judgements(), _print_group_verdicts(), ranking_verdict(), RankingReport, A U5n sheet: the verdict and topic variety of each input case, from the run's…, Read your filled-in sheet, print how often each arm ranked first, then post… (+35 more)

### Community 59 - "logging.py"
Cohesion: 0.02
Nodes (170): ConflictError, ForbiddenError, InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, The app's logging: structlog on top of the standard library's `logging`. Every… (+162 more)

### Community 60 - "test_tracing_routes.py"
Cohesion: 0.14
Nodes (4): fixture, Which requests open a Langfuse trace, and with what (langfuse-tracing AC1, AC2,…, RecordingClient, traces()

### Community 61 - "test_feedback_contract.py"
Cohesion: 0.31
Nodes (22): parse_score_reply(), The score call's closed JSON, checked against the interview it scored. Raises…, parametrize, question_json(), The feedback contract (interviews_feedback.py): the code pre-check, the score…, reason_of(), reply(), scores_for() (+14 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_registry.py"
Cohesion: 0.04
Nodes (59): placeholders(), PromptEntry, PromptRegistry, Path, The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, _read() (+51 more)

### Community 64 - "ChatTrace"
Cohesion: 0.08
Nodes (21): chat_messages(), ChatTrace, Any, BaseMessage, TraceLabels, One traced call: started by the first model run it sees, finished by the call…, A stream closed before it finished (client left, or the turn's deadline ran…, LangChain messages in our own shape, so the trace reads as role + text. (+13 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.10
Nodes (49): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, competencies(), embedder_for() (+41 more)

### Community 66 - "FeedbackThread"
Cohesion: 0.20
Nodes (13): Evidence, FeedbackThread, _normalized(), NamedTuple, _question_score(), QuestionScore, Case and whitespace don't make a quote different; anything else (words,…, Plain, stiff, always valid: built from the stored scores and the score call's… (+5 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.16
Nodes (42): case_set_problems(), _label_problems(), posting_cases(), The raw case of every posting, and the summary case of each posting that has a…, What is wrong with the labelled set, one message each (empty = fine). With…, Every expected and distractor note exists and is eligible for the case's role…, 5. What can go wrong, NotePools (+34 more)

### Community 69 - "RequestContextMiddleware"
Cohesion: 0.20
Nodes (7): Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, Architecture & Design, Receive, Scope, Send

### Community 70 - "Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Functional, Goal, Non-Functional, Out of Scope (+4 more)

### Community 71 - "test_stream_turn.py"
Cohesion: 0.13
Nodes (42): ActionKnown, Delta, PhaseChanged, NamedTuple, What one answer turn of the LLM interviewer hands around: its action, its…, The turn's final action, sent only once nothing can change it (a follow-up only…, The next chunk of the question being written (shown as it arrives)., The question text streamed so far is taken back: that draft failed, another one… (+34 more)

### Community 72 - "FakeClient"
Cohesion: 0.08
Nodes (26): The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_with_a_prompt_link_links_its_generation_to_the_prompt(), test_a_call_without_a_link_has_no_prompt_field(), test_a_disabled_tracer_records_nothing(), test_a_failed_call_records_an_error_with_the_error_class(), test_a_langfuse_failure_never_fails_the_call() (+18 more)

### Community 73 - "exception_handlers.py"
Cohesion: 0.17
Nodes (24): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+16 more)

### Community 74 - "._run"
Cohesion: 0.22
Nodes (12): CallUsage, log_feedback_summary(), One call's cost, summed over its attempts (what the feedback row stores)., How one generation ended (generated, insufficient, failed) and what it cost.…, sum_known(), _Claim, _Outcome, Any (+4 more)

### Community 75 - "test_speech.py"
Cohesion: 0.08
Nodes (26): Review, test_any_other_speak_request_failure_is_a_server_error_not_a_crash(), test_every_configurable_encoding_has_a_media_type(), answered(), assert_hidden(), code(), fixture, parametrize (+18 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "CandidateProfile"
Cohesion: 0.23
Nodes (16): CandidateProfile, The candidate profile: what a résumé becomes, what is stored, and what the API…, ExpectedProfile, _key(), BaseModel, Scoring an extracted profile against a hand-labelled synthetic résumé (resume-…, score_profile(), parametrize (+8 more)

### Community 78 - "scrub_contacts"
Cohesion: 0.16
Nodes (18): _appears(), keep(), _normalized(), _phone_or_keep(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, The text with email addresses and phone numbers replaced by placeholders;…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, scrub_contacts() (+10 more)

### Community 79 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 80 - "interviews_report_render.py"
Cohesion: 0.14
Nodes (29): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+21 more)

### Community 81 - "test_knowledge_ingest.py"
Cohesion: 0.20
Nodes (25): ingest_corpus(), IngestError, Exception, Ingestion stopped; the message names the chunk (or the setting) and the reason,…, NoteChunk, active(), chunks(), corpus() (+17 more)

### Community 82 - "test_tracing.py"
Cohesion: 0.03
Nodes (54): build_tracer(), On only when both keys are set. `environment` labels every trace: the caller…, contextvars, Ready to Implement, Baseline Failures, Commit message suggestion, Completed Steps, Implementation: Langfuse Tracing (+46 more)

### Community 83 - "QuestionCategory"
Cohesion: 0.10
Nodes (37): ChatModel, UUID, The streamed write step (interviewer_v5): the question is shown as it is…, One streamed attempt: the question's text chunks (never the CATEGORY line),…, `write` for interviewer_v5, streamed: question text as Deltas, then the Written…, stream_draft(), stream_write(), HeaderSplit (+29 more)

### Community 84 - "failed"
Cohesion: 0.14
Nodes (21): Check, check_decision(), check_reply(), check_streamed_reply(), Rule checks for one reply. Text checks look at the parsed question, or at the…, check_reply for interviewer_v5's streamed format: the CATEGORY line, then the…, The checks on what the candidate would read, whatever the reply format., The decide reply against the case's label; the injection check reads the raw… (+13 more)

### Community 85 - "test_job_description_summary.py"
Cohesion: 0.29
Nodes (7): google_api_core, parametrize, stored_session(), test_a_long_job_description_is_summarised_once_and_used_in_every_call(), test_a_short_or_missing_job_description_makes_no_extra_call(), test_an_unusable_summary_keeps_the_original_and_the_interview_starts(), test_summary_usage_is_logged_with_its_own_prompt_version()

### Community 86 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.14
Nodes (16): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+8 more)

### Community 87 - "Feature: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview Feedback and Scoring (Slice 6), Functional, Goal, Non-Functional (+5 more)

### Community 88 - "test_answer_stream.py"
Cohesion: 0.05
Nodes (42): 5. What can go wrong, 6. Try it yourself, Deviations from Plan, random, FakeStream, NamedTuple, A scripted streamed reply: these chunks (each after `delay` seconds), then…, POST an answer to the streaming endpoint and read the whole stream (or the JSON… (+34 more)

### Community 89 - "FakeProvider"
Cohesion: 0.10
Nodes (46): Reply, FakeProvider, console_number(), long_case(), main(), noted(), parametrize, reply() (+38 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.08
Nodes (43): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+35 more)

### Community 91 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 92 - "interviews_evals.py"
Cohesion: 0.07
Nodes (67): anyio_from_thread, _action_and_gap(), _add_usage(), _case_inputs(), CaseResult, decide_run_scores(), DecisionSummary, EvalCase (+59 more)

### Community 93 - "done"
Cohesion: 0.10
Nodes (21): done(), Progress, 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+13 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "._next"
Cohesion: 0.13
Nodes (13): Approaches Considered, FakeChatReply, FakeStreamReply, counting(), handler(), A transport handler that answers from `responses` in turn and counts the…, AIMessage, Any (+5 more)

### Community 96 - "5. What can go wrong"
Cohesion: 0.26
Nodes (13): 5. What can go wrong, in_temp_dir(), fixture, MonkeyPatch, parametrize, Path, Server startup refuses an unknown or misspelled key in `.env`, naming it (spec…, The lifespan reads `.env` from the current directory; CI has none, so each test… (+5 more)

### Community 97 - "FeedbackCaseResult"
Cohesion: 0.13
Nodes (22): criterion_spread(), feedback_dataset_items(), feedback_hints_for(), feedback_trace_output(), FeedbackCaseResult, level_gap_check(), _print_case(), Any (+14 more)

### Community 98 - "analyze_rollup"
Cohesion: 0.17
Nodes (21): analyze_rollup(), _avg(), _cost(), _effectiveness(), _efficiency(), _limit_tone(), _n(), _pct() (+13 more)

### Community 99 - "profile_reply.py"
Cohesion: 0.08
Nodes (47): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, clean_profile(), fit(), ModelProfile (+39 more)

### Community 100 - "interviews_job_url_utils.py"
Cohesion: 0.14
Nodes (16): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+8 more)

### Community 101 - "Implementation: U4 Prompt Registry"
Cohesion: 0.11
Nodes (16): The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U4 Prompt Registry (+8 more)

### Community 102 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 103 - "run_retrieval"
Cohesion: 0.10
Nodes (40): Each active note's roles and levels, by note key: who can be given it (the eval…, fill_summaries(), main(), ChatModel, Path, Saves the summary of each messy posting in `retrieval_eval_postings.json`…, The postings with a summary added where there was none, and one message per…, save_postings() (+32 more)

### Community 104 - "test_feedback_turn.py"
Cohesion: 0.17
Nodes (21): Clock, generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, score(), score_json(), SlowFirstCall, test_a_cut_off_reply_is_truncated_even_if_it_parses() (+13 more)

### Community 105 - "case"
Cohesion: 0.17
Nodes (18): feedback_scores_for(), (name, value, comment) per check, plus `valid_reply` and `case_passed`. An…, case(), parametrize, run_feedback_case(), test_a_badly_labelled_case_is_rejected(), test_a_case_in_its_band_passes_every_check(), test_a_pair_must_name_an_earlier_case() (+10 more)

### Community 106 - "test_feedback_evals.py"
Cohesion: 0.16
Nodes (19): Grader, main(), Step 8 of the feedback plan: the feedback eval task (`--task feedback`). The…, A fake provider: scores every criterion `value`, quoting the start of each…, _result(), run_main(), scores_on(), test_a_langfuse_outage_does_not_change_the_run() (+11 more)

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
Cohesion: 0.09
Nodes (47): The decide step of an answer turn: the model suggests following up or moving…, InterviewerInputs, Plain values for one interviewer or decide call., Decision, Interviewer, apply_limits(), Deadline, _decision_label() (+39 more)

### Community 112 - "Feature: Langfuse Tracing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: Langfuse Tracing, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Ready to Implement, Skills Consulted (+2 more)

### Community 115 - "merge_note_rankings"
Cohesion: 0.30
Nodes (14): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores., test_a_job_description_fill_note_also_in_the_profile_side_is_kept_once(), test_a_profile_note_the_job_description_already_picked_is_not_repeated() (+6 more)

### Community 116 - "Implementation Plan: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Learning Log (`learnings.md`), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (24): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+16 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 120 - ".score"
Cohesion: 0.12
Nodes (13): UUID, At most two attempts; a retry only for a reply that came back but broke the…, At most two attempts of the write call only. Failing is fine: the template…, Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: U3b1 Interview calls on LangChain, Overview, Project Rules Applied (+5 more)

### Community 121 - "get_logger"
Cohesion: 0.07
Nodes (35): get_logger(), Logger, asyncio, 6. Try it yourself, Edge Cases, 5. What can go wrong, fastapi_responses, parametrize (+27 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.14
Nodes (28): corpus(), embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small… (+20 more)

### Community 124 - "Project"
Cohesion: 0.22
Nodes (20): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, Testing Strategy, _profile() (+12 more)

### Community 125 - "auth_header"
Cohesion: 0.07
Nodes (26): Affected Files & Patterns, Step 2: Event contract, auth_header(), _header(), Bearer header for a user; pass role to mint a token whose role claim differs…, answer(), _answer(), parse_sse() (+18 more)

### Community 126 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links, Open Questions (+7 more)

### Community 127 - ".load"
Cohesion: 0.15
Nodes (14): Path, Build every group from the environment and `env_file` (`None`: the environment…, fixture, `AiSettings` built from the env vars given, on top of a valid default provider;…, settings_with(), _settings(), _settings(), _import_ai_config() (+6 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "Implementation: U5n — Make the notes help"
Cohesion: 0.11
Nodes (17): What a ranker judges the questions against: the interview's setup, the full job…, sheet_context(), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan (+9 more)

### Community 131 - "test_profile_redaction.py"
Cohesion: 0.26
Nodes (16): contextlib, assert_redacted(), assert_traced_in_full(), generations(), inputs(), anyio, resume-aware-interview Step 5: a write whose prompt carries the profile is…, A chat model replying `reply`, with the tracer riding on it as the factory… (+8 more)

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

### Community 140 - "interviews_service.py"
Cohesion: 0.04
Nodes (91): ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, Page, page_params(), PageParams, BaseModel, NamedTuple, Query (+83 more)

### Community 142 - "app_logs"
Cohesion: 0.04
Nodes (44): _formatter(), _json(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler (+36 more)

### Community 143 - "load_registry"
Cohesion: 0.07
Nodes (53): load_registry(), The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in… (+45 more)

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
Cohesion: 0.11
Nodes (18): Baseline Failures, Changes Made, Check results, Current Step, Debug Log, Deviations from Plan, Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?), Known Issues (+10 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "SafeFetcher"
Cohesion: 0.07
Nodes (22): Scheme, credentials, port and every resolved address. Returns the address to…, One hop: a page, or the redirect's Location to check next., SafeFetcher, Client, Baseline Failures, Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b) (+14 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.12
Nodes (29): embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job…, retrieval_lines() (+21 more)

### Community 156 - "Role"
Cohesion: 0.32
Nodes (14): Role, ground_profile(), The profile with every short item the source text does not contain dropped, and…, profile(), parametrize, ground_profile: short items the model returned must appear in the text it was…, test_a_profile_whose_items_all_appear_is_unchanged(), test_an_invented_skill_is_dropped_and_counted() (+6 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.11
Nodes (17): The code's verdict on one reply, as a Langfuse `guardrail` right after the…, 4. How it works, 9. Review gate (user), Baseline Failures, Changes Made, Current Step, Deviations from Plan, Implementation: Interview Feedback and Scoring (Slice 6) (+9 more)

### Community 159 - "test_evals.py"
Cohesion: 0.12
Nodes (44): load_cases(), Path, 5. What can go wrong, Deviations from Plan, decision(), hints_of(), labelled_cases(), last_line() (+36 more)

### Community 160 - "Feature: Start an Interview (backend)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: Start an Interview (backend), Functional, Goal, Non-Functional, Out of Scope (+4 more)

### Community 161 - "score_json"
Cohesion: 0.13
Nodes (19): stream(), submit_the_same_answer_elsewhere(), fresh_limiter(), happy(), owner(), fixture, Fake wall clock for the claim token and the stale takeover., score_json() (+11 more)

### Community 162 - "test_reaction_pick.py"
Cohesion: 0.29
Nodes (12): LevelGroup, Reactions are warmer for people early in their career and briefer for…, pick(), parametrize, test_a_one_entry_pool_still_works(), test_every_category_and_level_group_has_a_pool(), test_final_answer_uses_the_closing_pool(), test_never_repeats_the_previous_reaction() (+4 more)

### Community 163 - "Tracer"
Cohesion: 0.03
Nodes (92): AbstractContextManager, wait(), One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,…, Run `task` once per item as one Langfuse experiment run (a dataset run the UI…, The Langfuse SDK client, for tooling in `ai` that manages prompts (the sync… (+84 more)

### Community 164 - "Completed Steps"
Cohesion: 0.10
Nodes (32): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip, _eligible(), EligibleChunk (+24 more)

### Community 165 - "Implementation Plan: Error Handling"
Cohesion: 0.17
Nodes (11): Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied, Ready to Implement, Requirements (no spec.md: requirement and edge-case IDs are defined here), Skills Consulted (+3 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links (+7 more)

### Community 167 - "interviews_model.py"
Cohesion: 0.04
Nodes (58): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin, Base (+50 more)

### Community 169 - "test_start_with_profile.py"
Cohesion: 0.22
Nodes (17): 5. What can go wrong, embedder(), first_question(), profile_of(), fixture, Starting an interview with the candidate's profile (resume-aware-interview Step…, A synthetic profile whose every free-text field carries `marker`, so a leak…, sent() (+9 more)

### Community 170 - "test_chat_stream_live.py"
Cohesion: 0.29
Nodes (7): _model(), AIMessageChunk, Opt-in spike (U3b1 FR1): how the real Gemini chat model streams through…, _stream(), test_stream_usage_and_finish_reason_match_a_blocking_call(), test_tiny_timeout_fails_before_the_first_chunk(), test_whether_the_timeout_bounds_the_whole_stream()

### Community 171 - "Implementation: Error Handling"
Cohesion: 0.17
Nodes (11): Baseline Failures, Implementation: Error Handling, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status, Suggested Commit (+3 more)

### Community 172 - "Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management)"
Cohesion: 0.15
Nodes (14): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+6 more)

### Community 173 - "4. How it works"
Cohesion: 0.11
Nodes (20): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+12 more)

### Community 174 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links (+6 more)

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
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 179 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): 13. Phase 2 real runs (yours), Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 180 - "Learnings: U5n — Make the notes help"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 3. When to use it, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04), Eval log (+5 more)

### Community 181 - "U3b1 stage 4 (feedback on LangChain, structured score) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Langfuse nesting (spec assumption to verify), Scores, U3b1 stage 4 (feedback on LangChain, structured score) vs. the baseline, What this shows, Baseline, Failures, Scores (+7 more)

### Community 182 - "interviews_context.py"
Cohesion: 0.05
Nodes (89): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, StrEnum, Status, build_prompt_store(), PromptStore (+81 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "interviews_reply.py"
Cohesion: 0.12
Nodes (31): _check_question(), _normalized(), parse_decision_reply(), parse_interviewer_reply(), BaseModel, The contract for what the interviewer LLM must reply, and the check that…, The rules every written question must pass, whatever format it came in., The decide call suggests; the code still applies the follow-up cap and the time… (+23 more)

### Community 185 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 186 - "Implementation Plan: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Goals and edge cases (stand-in for the spec), Implementation Plan: Three New Interview Roles (designer, qa, devops), Implementation Steps, Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 187 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.17
Nodes (17): Baseline Failures, Baseline Failures, Test Results, Baseline Failures, Baseline Failures, budget(), llm_lines(), fixture (+9 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 190 - "Feature: Role-Based Access Control (single JWT)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Edge Cases, Feature: Role-Based Access Control (single JWT), Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 191 - "types.py"
Cohesion: 0.18
Nodes (8): downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, portable_vector(), Column types shared by every module., A fixed-size vector column: pgvector's `vector(size)` on Postgres, a JSON list…, pgvector_sqlalchemy, sqlalchemy_types, TypeEngine

### Community 193 - "test_reply_contract.py"
Cohesion: 0.08
Nodes (44): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split) (+36 more)

### Community 203 - "ContextManager"
Cohesion: 0.07
Nodes (66): BuiltContext, ContextManager, ContextReport, estimate_tokens(), _log(), NamedTuple, Context management: the one place that decides what each LLM call sends. The…, Task (+58 more)

### Community 207 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 210 - "ErrorResponse"
Cohesion: 0.25
Nodes (11): ErrorResponse, Affected Files & Patterns, Completed Steps, Project Conventions, Project Conventions, Acceptance Criteria, Acceptance Criteria, Acceptance Criteria (+3 more)

### Community 212 - "test_write.py"
Cohesion: 0.31
Nodes (16): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried() (+8 more)

### Community 220 - "LLMError"
Cohesion: 0.06
Nodes (76): Any, Response, attempt(), invoke(), LLMBadResponseError, LLMError, LLMRateLimitError, LLMRequestError (+68 more)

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
Nodes (15): 9 -> 10. Stop: user-run comparison evals, Baseline Failures, Check results, Completed Steps, Current Step, Debug Log, Implementation: U3a LangChain foundation + first chains, Known Issues (+7 more)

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
Nodes (29): App, database and auth settings. Every other group lives with its owner: the AI…, Settings, known_env_names(), Every variable some settings group reads: core, AI and the interviews feedback…, Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: Settings refactor (grouped, owned by their users) (+21 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.06
Nodes (36): Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, SpeechSettings, SttSettings, TtsSettings, 1. Why it exists, 2. What it is (+28 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 249 - "llm"
Cohesion: 0.05
Nodes (61): _RawScoreReply, ModelDecision, ModelEvidence, ModelQuestionScore, ModelScore, BaseModel, What the model is asked to fill on the LangChain layer's structured calls…, The decide call's reply (follow_up_decision_v1): `gap` is null for… (+53 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 252 - "note_parsing.py"
Cohesion: 0.23
Nodes (8): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), `parse_note` and `load_corpus` with the real section splitter, for tests that…

### Community 253 - "U0 baselines"
Cohesion: 0.18
Nodes (10): Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines, U3b1 baselines (old call layer, before the interview calls move to LangChain) (+2 more)

### Community 255 - "test_layers.py"
Cohesion: 0.06
Nodes (57): ast, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+49 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "KnowledgeRepository"
Cohesion: 0.12
Nodes (15): KnowledgeRepository, Session, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, _message(), ProviderChatModel, AIMessage, Any (+7 more)

### Community 258 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 259 - "JobRole"
Cohesion: 0.05
Nodes (97): prompt_registry(), The app's registry, loaded once per process., InterviewType, JobRole, Level, _Interview, The interview as plain values, read before the claim's commit expires the…, EvalSetup (+89 more)

### Community 260 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 261 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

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
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open, Learn: Splitting the interviews dependency wiring

### Community 271 - "parse_write_reply"
Cohesion: 0.27
Nodes (9): _check_lengths(), _has_markup(), parse_write_reply(), The write call's text, slot by slot: every section once and in order, list…, _slots(), WriteText, test_a_valid_write_reply_is_parsed_into_slots(), test_blank_lines_and_a_wrapped_summary_are_accepted() (+1 more)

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

### Community 293 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+6 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "Learn: Résumé-aware interview (Slice 8d)"
Cohesion: 0.11
Nodes (16): UUID, The user's stored profile for an interview prompt, read live (never copied onto…, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me (+8 more)

### Community 296 - "_RoutedChatModel"
Cohesion: 0.20
Nodes (9): Any, BaseMessage, ChatResult, The chat model of the `llm` fixture: the summary goes to `llm.summary`; every…, _RoutedChatModel, as_chat(), run_stream_case(), test_a_streamed_provider_error_fails_the_case_without_crashing() (+1 more)

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.06
Nodes (29): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+21 more)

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

### Community 303 - "pytest"
Cohesion: 0.08
Nodes (14): pytest, parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions(), parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms() (+6 more)

### Community 304 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.20
Nodes (9): Architecture & Design, Goals (standing in for the spec), Implementation Plan: Split interviews_dependencies.py by responsibility, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.14
Nodes (13): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+5 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.09
Nodes (35): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, 5. What can go wrong, anyio_backend(), _Broken, code_of() (+27 more)

### Community 309 - "Implementation Plan: UUID primary keys"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: UUID primary keys, Overview, Project Rules Applied, Ready to Implement, Requirements (no spec; derived) -> Implementation (+2 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+1 more)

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
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+5 more)

### Community 316 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.20
Nodes (9): Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 317 - "interviews_feedback_service.py"
Cohesion: 0.05
Nodes (62): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, build_threads(), BaseModel, End-of-interview feedback: what the score and write calls must return, and the… (+54 more)

### Community 318 - "profile_evals.py"
Cohesion: 0.04
Nodes (81): _evaluation(), final_line(), git_commit(), notes_fingerprint(), pacer(), Any, CompletedProcess, Score (+73 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 322 - "Learn: Calling an LLM safely (Slice 1, interviewer reaction)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Calling an LLM safely (Slice 1, interviewer reaction)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "test_speech_contracts.py"
Cohesion: 0.06
Nodes (32): BaseModel, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip., SynthesisResult, Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: Interview Room (backend) (+24 more)

### Community 325 - "test_retry_budget.py"
Cohesion: 0.22
Nodes (9): anyio_backend(), Clock, fixture, The worst-case number of HTTP calls one logical call can make, across both…, Fake time: only the retry waits move it, so the HTTP calls themselves are…, run_decide(), test_a_transport_error_stops_the_reply_loop(), test_both_layers_fully_used_never_exceed_the_worst_case() (+1 more)

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "RecordingClient"
Cohesion: 0.22
Nodes (3): Records the trace, its steps (chains) and the code's checks (guardrails) apart,…, recording(), RecordingClient

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "test_shipped_corpus.py"
Cohesion: 0.11
Nodes (15): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Knowledge-base RAG for the question writer (Slice 8a), Testing Strategy (+7 more)

### Community 330 - "Implementation Plan: Follow-up Questions (decide / write split)"
Cohesion: 0.07
Nodes (24): Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Follow-up Questions (decide / write split), Overview (+16 more)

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
Cohesion: 0.03
Nodes (103): InterviewMessage, InterviewQuestion, InterviewSession, A candidate answer or the interviewer's reaction to one question. The questions…, A question as it was shown: written by the LLM, or (older sessions) stored up…, InterviewsRepository, Any, datetime (+95 more)

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - "5. What can go wrong"
Cohesion: 0.16
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 8. Check your understanding, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback), stored_scores_json() (+5 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 341 - "GoogleEmbedder"
Cohesion: 0.03
Nodes (77): Embedder, EmbeddingResult, BaseModel, Protocol, build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, GoogleEmbedder, The top-k eligible notes for one query vector that clear the threshold, most… (+69 more)

### Community 344 - "safe_fetch.py"
Cohesion: 0.08
Nodes (20): _decode(), FetchError, is_public_address(), BaseTransport, Exception, Fetch a web page whose address a user chose, without letting that user reach…, Header charset, else a <meta> charset, else UTF-8; never raises (bad bytes…, True only for a globally routable unicast address. (+12 more)

### Community 347 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c), test_two_columns_are_read_left_then_right_with_sentences_unmixed()

### Community 348 - "typing"
Cohesion: 0.04
Nodes (106): get_chat_model(), get_synthesizer(), get_tracer(), get_transcriber(), ChatModel, Request, Request dependencies for the AI services every feature shares, built once at…, The provider chain, built once at startup (app lifespan). Tests override this… (+98 more)

### Community 354 - "FeedbackSettings"
Cohesion: 0.20
Nodes (14): FeedbackSettings, End-of-interview feedback: a score call, then a write call, under one budget…, dotenv, pydantic_settings, env(), fixture, MonkeyPatch, parametrize (+6 more)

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
Cohesion: 0.09
Nodes (20): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+12 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "Implementation Steps"
Cohesion: 0.10
Nodes (20): Blockers & Resolutions, Deviations Found During Implementation, Implementation Plan: SSE Streaming of the Interview Turn (Slice 4), Implementation Steps, Overview, Phase A: plumbing and progress events, Phase B: streaming the question text, Project Rules Applied (+12 more)

### Community 368 - "test_tracing_lifespan.py"
Cohesion: 0.33
Nodes (5): The app lifespan builds the tracer once and flushes it on shutdown (langfuse-…, RecordingClient, _run_app(), test_shutdown_completes_even_when_the_flush_fails(), test_shutdown_flushes_then_stops_the_tracer()

### Community 369 - "test_knowledge_ingest_cli.py"
Cohesion: 0.11
Nodes (25): main(), _parser(), ArgumentParser, Session, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, Progress (+17 more)

### Community 370 - "complete_chat"
Cohesion: 0.11
Nodes (28): complete_chat(), complete_structured(), Any, ChatModel, NamedTuple, Runnable, T, TraceLabels (+20 more)

### Community 371 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 372 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 373 - "Setup strong-backend-mid-no-jd+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid-no-jd+resume, X, Y

### Community 374 - "Setup strong-backend-mid+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid+resume, X, Y

### Community 375 - "compute_overall"
Cohesion: 0.47
Nodes (6): compute_overall(), The mean of every criterion score of every main question, rounded half up to…, 6. Try it yourself, score(), test_the_overall_is_the_mean_of_every_criterion_score(), test_the_overall_rounds_half_up_to_one_decimal()

### Community 376 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "RetryPolicy"
Cohesion: 0.02
Nodes (95): BaseTransport, Attempted, _Call, _OutOfTime, BaseException, Logger, T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync… (+87 more)

### Community 380 - "validate_summary"
Cohesion: 0.11
Nodes (17): The job-description summary replaces the original on every later call, so it…, validate_summary(), EmptyProfileError, Exception, No skills and no roles: not a résumé we can use (refused as unreadable, nothing…, Deviations from Plan, Blockers, Constraints (+9 more)

### Community 381 - "U2 (tenacity) vs. the U0 baseline"
Cohesion: 0.33
Nodes (5): An extra set of runs (not used for the verdict), Failures, Scores, Still to do, U2 (tenacity) vs. the U0 baseline

### Community 382 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)"
Cohesion: 0.33
Nodes (5): 3. Commands, 4. Environment gotchas, 5. Test baseline to compare against, 7. Reference material, Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)

### Community 385 - "assess_evidence"
Cohesion: 0.40
Nodes (5): assess_evidence(), The pre-check, before any LLM call: enough main questions have a real answer to…, test_enough_evidence_when_half_of_the_main_answers_have_15_words(), test_not_enough_evidence_when_fewer_than_half_are_substantive(), test_only_the_main_answer_counts_for_the_pre_check()

### Community 386 - "U3c (provider chain, question bank removed, old layer deleted) vs. the baseline"
Cohesion: 0.40
Nodes (4): Baseline, Failures, Scores, U3c (provider chain, question bank removed, old layer deleted) vs. the baseline

### Community 387 - "experiments"
Cohesion: 0.50
Nodes (4): case(), experiments(), fixture, A fake Langfuse client behind a Tracer, and a fixed git state so metadata is…

### Community 388 - "lf"
Cohesion: 0.67
Nodes (3): lf(), fixture, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse…

## Knowledge Gaps
- **1420 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+1415 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3243 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **61 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LLMError` connect `LLMError` to `errors.py`, `User`, `interviews_constants.py`, `interviews_service.py`, `SettingsGroup`, `interviews_write.py`, `fake_reply`, `FakeChatModel`, `Completed Steps`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `interviews_rag_evals.py`, `test_chat_stream.py`, `LLMResult`, `summarize_job_description`, `DeepgramTranscriber`, `interviews_feedback_evals.py`, `test_gateway.py`, `interviews_reply.py`, `logging.py`, `interviews_feedback_service.py`, `ChatTrace`, `FakeEmbedder`, `test_speech_contracts.py`, `test_stream_turn.py`, `test_speech.py`, `QuestionCategory`, `GoogleEmbedder`, `test_answer_stream.py`, `FakeProvider`, `interviews_evals.py`, `typing`, `InterviewerInputs`, `Feature: Langfuse Tracing`, `Implementation Steps`, `complete_chat`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `.score`, `llm`, `RetryPolicy`, `validate_summary`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Why does `Tracer` connect `Tracer` to `test_profile_redaction.py`, `experiments`, `interviews_constants.py`, `ai_config.py`, `test_summary_evals.py`, `interviews_service.py`, `Feature: Langfuse experiments for the interviews evals`, `test_generation_eval.py`, `test_feedback_endpoint.py`, `Implementation: Interview Feedback and Scoring (Slice 6)`, `fake_reply`, `test_evals.py`, `FakeChatModel`, `Completed Steps`, `interviews_rag_evals.py`, `test_chat_stream.py`, `LLMResult`, `test_decide.py`, `summarize_job_description`, `interviews_feedback_evals.py`, `interviews_context.py`, `test_ranking_verdict.py`, `test_tracing_routes.py`, `interviews_feedback_service.py`, `profile_evals.py`, `prompts_registry.py`, `ChatTrace`, `RecordingClient`, `FakeClient`, `test_tracing.py`, `test_write.py`, `GoogleEmbedder`, `FakeProvider`, `test_prompt_store.py`, `interviews_evals.py`, `typing`, `LLMError`, `5. What can go wrong`, `Implementation: U4 Prompt Registry`, `run_retrieval`, `test_feedback_turn.py`, `test_feedback_evals.py`, `test_retrieval_eval.py`, `test_tracing_lifespan.py`, `complete_chat`, `RetryPolicy`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Why does `InterviewQuestion` connect `InterviewQuestion` to `test_interview_report.py`, `JobRole`, `interviews_constants.py`, `build_usage_report`, `test_list_interviews.py`, `interviews_service.py`, `test_context_controller.py`, `bind_log_context`, `test_feedback_endpoint.py`, `interviews_model.py`, `test_start_with_profile.py`, `LLMResult`, `test_create_interview.py`, `test_start_llm.py`, `interviews_reply.py`, `interviews_report.py`, `test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only`, `test_feedback_contract.py`, `interviews_feedback_service.py`, `test_speech.py`, `test_answer_stream.py`, `test_answer_with_profile.py`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._
- **Are the 56 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 56 INFERRED edges - model-reasoned connections that need verification._
- **Are the 30 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `9. Go deeper / Still open`) actually correct?**
  _`FakeChatModel` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Are the 63 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 63 INFERRED edges - model-reasoned connections that need verification._
- **Are the 99 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 99 INFERRED edges - model-reasoned connections that need verification._
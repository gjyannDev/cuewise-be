# Graph Report - cuewise-be  (2026-12-18)

## Corpus Check
- 819 files · ~913,026 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 18 file(s) not represented in the graph (top: (none) 6, .jsonl 5, .example 1)

## Summary
- 11562 nodes · 31790 edges · 493 communities (427 shown, 66 thin omitted)
- Extraction: 79% EXTRACTED · 21% INFERRED · 0% AMBIGUOUS · INFERRED: 6655 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `da27e538`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- test_retry.py
- FakeEmbedder
- test_interview_report.py
- test_ranking_verdict.py
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- test_tracing.py
- Tracer
- test_knowledge_postgres.py
- test_summary_evals.py
- User
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- interviews/conftest.py
- test_deepgram.py
- test_realtime_livekit.py
- build_embedder
- test_safe_fetch.py
- build_tracer
- typing
- cuewise-be
- SafeFetcher
- 5. What can go wrong
- test_feedback_endpoint.py
- test_live_turn_service.py
- interviews_route.py
- interviews_evals.py
- AnswerService
- FakeLangfuse
- FakeChatModel
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- QuestionType
- test_profile_eval_metrics.py
- note_parsing.py
- interviews_feedback.py
- auth_dependencies.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- test_live_caller.py
- Blind ranking
- test_speech.py
- test_transcribe.py
- test_config.py
- interviews_context.py
- decision
- parse_decision_reply
- split_wait_phrase
- get_logger
- test_context_strategies.py
- test_start_llm.py
- test_job_url.py
- Slices in detail
- interviews_report.py
- QuestionTurn
- test_feedback_turn.py
- RetrievalCase
- Implementation: Context Management for the Interview LLM Calls
- Rules
- prompts_sync.py
- test_format_parts_evals.py
- test_retrieval_service.py
- profile_extract.py
- test_profile_routes.py
- test_retrieval_case_set.py
- test_live_summary.py
- test_user_ids.py
- test_job_url_utils.py
- interviews_format_parts_evals.py
- tests/conftest.py
- test_live_token.py
- .routes
- Implementation: Résumé upload and candidate profile (Slice 8c)
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- test_feedback_evals.py
- FakeTranscriber
- ._run
- FakeProvider
- FollowUpGap
- failed
- topic_order_verdicts
- test_follow_ups.py
- Role
- .build
- test_agent_call.py
- interviews_live_service.py
- test_prompt_store.py
- build_chat_model
- Cuewise BE — Project Instructions
- test_settings_base.py
- Langfuse Observability
- Implementation Plan: U8b2a — The agent runs a saved interview
- Implementation: U8f — Live call screen
- Completed Steps
- load_registry
- InputCase
- check_prompts
- Implementation: Résumé-aware interview (Slice 8d)
- test_profile_read_resume.py
- test_feedback_mark.py
- Implementation: AF3 — Format breakdown in feedback
- test_create_interview.py
- Implementation: Follow-up Questions (decide / write split)
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- audio_container
- InterviewQuestion
- quote_problem
- Langfuse
- Implementation: Live call in the interview room's UI
- merge_note_rankings
- ReadableRenderer
- The fundamentals
- Langfuse Implementation Notes
- test_knowledge_ingest_cli.py
- interviews_rag_evals.py
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- test_turn_unavailable.py
- interviews_report_render.py
- interviews_formats.py
- interviews_job_url_utils.py
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Implementation: C2 — Custom Interviewer page
- Feature: Follow-up Questions (decide / write split)
- Judge Calibration
- profile_resume_utils.py
- test_decide.py
- Blind ranking
- Implementation Plan: T1 — Time-based interviews
- Prompt Engineering
- Implementation: C1 — Custom interviews in the backend
- Langfuse Implementation Notes
- interviews_knowledge_utils.py
- test_reply_contract.py
- Feature: Context Management for the Interview LLM Calls
- Implementation: T1 — Time-based interviews
- Langfuse v4 project migration
- Judge Calibration
- sqlalchemy
- 4. How it works
- Prompt Engineering
- LogCapture
- interviews_retrieve.py
- Implementation: Agentic Workflow v2
- Implementation: AF3a — Format hint while answering
- test_start_reference_notes.py
- Feature: AI module restructure (`app/ai/` by capability)
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- errors.py
- Feature: Langfuse experiments for the interviews evals
- Implementation: Three New Interview Roles (designer, qa, devops)
- Implementation Plan: U8c3 — Fallback to the old voice flow
- Feature: U8c3 — Fallback to the old voice flow
- Implementation Plan: U8f — Live call screen
- .load
- Implementation: LLM as the Interviewer (it asks the questions)
- exception_handlers.py
- build_synthesizer
- test_custom_interview.py
- test_type_evals.py
- Implementation: U8b2b — Repeat, finish on feedback, measure
- pytest
- RetryPolicy
- realtime_livekit.py
- Blind ranking
- scrub_contacts
- Feature: U1 structlog (structured JSON logs)
- Implementation Plan: Job URL (Slice 8b)
- Feature: AF3 — Format breakdown in feedback
- Any
- Feature: AF0 — Spike: marking format parts
- Feature: SSE Streaming of the Interview Turn (Slice 4)
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: U8c1 — Turn-taking and timing
- profile_evals.py
- test_chat_contract.py
- test_turn_budget.py
- Platform and DevOps practice
- total
- Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- test_write.py
- users_utils.py
- Implementation Plan: Live call in the interview room's UI
- Feature: U8c2 — Barge-in
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- Implementation: U8b2a — The agent runs a saved interview
- Implementation: U8b1 — Live token route
- Feature: U8b2b — Repeat, finish on feedback, measure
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
- StreamedTurn
- Communication and priorities
- Engineering habits
- Senior judgement
- Feature: Langfuse Tracing
- Design fundamentals
- DevOps fundamentals
- Test strategy and quality leadership
- Quality assurance basics
- Writing a knowledge-base note (guide)
- Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)
- InterviewCall
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Implementation: AF2 — Rubric v2 and follow-up gaps per type
- Feature: Live call in the interview room's UI
- Feature: U5n — Make the notes help
- interviews_constants.py
- Feature: U8f — Live call screen
- test_prompt_sync.py
- test_layers.py
- Feature: Job URL (Slice 8b)
- LiveAgentSettings
- plan_questions
- test_stream_turn.py
- .validate
- Implementation Plan: AF1 — Question types and the planned mix
- feedback_score_v1.md
- Feature: AF3a — Format hint while answering
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- Feature: U3b1 Interview calls on LangChain
- Feature: T1 — Time-based interviews
- test_log_context.py
- Implementation: Start an Interview (backend)
- test_ai_config.py
- Learn: Agentic workflow patterns (reflection, tool use, bounded autonomy)
- Implementation Plan: Agentic Workflow v2
- interviewer_v2.md
- interviewer_v3.md
- Blind ranking
- Langfuse Observability
- interviewer_v4.md
- Implementation: Langfuse experiments for the interviews evals
- interviewer_v5.md
- Implementation Plan: U3b1 Interview calls on LangChain
- Implementation: U3a LangChain foundation + first chains
- Implementation Plan: U4 Prompt Registry
- InvalidReplyError
- Learn: a ticket into one LiveKit room (U8b1 live token route)
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- FeedbackSettings
- Implementation: U3b1 Interview calls on LangChain
- RetrievalService
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- test_question_types.py
- interviewer_v7_json.md
- Implementation: U3b2 — Retrieval on LangChain
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- Implementation: Prompt Registry
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- Feature: Settings refactor (grouped, owned by their users)
- test_retry_budget.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- test_generation_eval.py
- interviews_posting_summaries.py
- Feature: LLM as the Interviewer (it asks the questions)
- Implementation Plan: Langfuse Tracing
- test_answer_with_profile.py
- Setup complete-behavioral-junior+resume
- test_start_with_profile.py
- Setup long-job-description-frontend-junior
- AgentDispatchError
- Feature: C2 — Custom Interviewer page
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- test_keyterms.py
- interviews_schema.py
- Setup neither-devops-mid
- Setup notes-designer-mid
- Implementation Plan: C2 — Custom Interviewer page
- Implementation Plan: LLM as the Interviewer (it asks the questions)
- Implementation: Error Handling
- Implementation: Layered Modules (route -> controller -> service -> repository)
- Implementation Plan: U5d — Focus the questions
- Learn: the fallback to the old voice flow (U8c3)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Implementation: Split interviews_dependencies.py by responsibility
- Setup strong-backend-mid
- GoogleEmbedder
- hints_of
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- Interview Modes Roadmap (Cuewise)
- Implementation Plan: U8b1 — Live token route
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- Langfuse
- interviewer_v10.md
- interviewer_v9.md
- FakeRoomTokenIssuer
- Learn: Turn-taking and timing in a live voice interview (U8c1)
- test_get_interview.py
- Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted
- U5n: notes per input case vs the notes-on baseline
- ._provider_call
- Learn: the live call screen (U8f)
- Feature: C3 — Feedback on custom interviews
- Slices in detail
- U5d: topic order per input case vs U5n's shipped prompts
- Implementation: AI module restructure
- Feature: Role-Based Access Control (single JWT)
- run_scenario
- Implementation Plan: SSE Streaming of the Interview Turn (Slice 4)
- QuestionCategory
- InterviewerInputs
- test_list_users.py
- build_live_stt
- Implementation Plan: Follow-up Questions (decide / write split)
- feedback_score_v4.md
- admin
- Implementation: Settings refactor (grouped, owned by their users)
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- LLMError
- Implementation Steps
- interviewer_v13_json.md
- Feature: Start an Interview (backend)
- follow_up_decision_v2.md
- FakeStream
- turn
- Learn: Format hint while answering (AF3a)
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- interviews_agent_main.py
- Learn: counting barge-in (a candidate cutting a question short)
- LLMResult
- Learn: Langfuse experiments for the interviews evals
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- test_answer_interview.py
- Learn: Adding interview roles (designer, qa, devops)
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- .stream
- Learn: one room UI for Join now and Join live
- Learn: feedback for custom interviews (C3)
- live_caller.py
- Learn: Context management (what to send, and what it costs)
- Feature: U8b1 — Live token route
- uuid
- Implementation Plan: Context Management for the Interview LLM Calls
- JobRole
- Learn: Layered architecture (route -> controller -> service -> repository)
- Learn: the interviewer agent that runs a saved interview (U8b2a)
- Learn: Streaming and latency (Slice 4, SSE)
- pagination.py
- test_me.py
- build_usage_report
- U2 (tenacity) vs. the U0 baseline
- contextlib
- Learn: custom interviews in the backend (C1)
- Feature: AF1 — Question types and the planned mix
- Feature: Résumé-aware interview (Slice 8d)
- AF3 (format breakdown in feedback) vs. the AF0 bars and the baselines
- livekit_protocol_room
- Implementation: U8c2 — Barge-in
- Langfuse CI/CD
- format_parts_v1.md
- Learn: time-based interviews (T1)
- Langfuse CI/CD
- .__init__
- CandidateProfile
- Learn: the Custom Interviewer page (C2)
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- _label_problems
- anyio_backend
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- fakes_chat.py
- check_layers
- Call
- C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline
- Clip
- feedback_score_v3.md
- feedback_write_v2.md
- AiSettings
- test_tracing_routes.py
- rubric_version
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- AgentAudio
- question_count_for_minutes
- Mic
- test_feedback_typed_context.py
- Learn: Splitting the interviews dependency wiring
- interviewer_v14.md
- interviewer_v14_json.md
- interviewer_v15.md
- interviewer_v15_json.md
- interviewer_v16.md
- interviewer_v16_json.md
- interviewer_v17.md
- interviewer_v17_json.md
- interviewer_v18.md
- interviewer_v18_json.md
- interviewer_v19.md
- interviewer_v19_json.md
- model_validator
- Feature: U8b2a — The agent runs a saved interview
- test_evals.py
- sortable
- interviews_live_turn_service.py

## God Nodes (most connected - your core abstractions)
1. `FakeChatModel` - 228 edges
2. `Tracer` - 199 edges
3. `QuestionType` - 167 edges
4. `FakeProvider` - 162 edges
5. `JobRole` - 156 edges
6. `LLMError` - 147 edges
7. `User` - 146 edges
8. `Level` - 138 edges
9. `InterviewType` - 137 edges
10. `LLMResult` - 136 edges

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

## Communities (493 total, 66 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.08
Nodes (44): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, Any, chunks(), chunks(), _Flaky (+36 more)

### Community 1 - "test_retry.py"
Cohesion: 0.12
Nodes (45): anyio_lowlevel, 5. What can go wrong, anyio_backend(), Clock, fields(), make_policy(), anyio, fixture (+37 more)

### Community 2 - "FakeEmbedder"
Cohesion: 0.07
Nodes (68): KnowledgeRepository, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, FakeEmbedder, Deterministic vectors (seeded by each text), or scripted ones per text so a…, ProviderChatModel (+60 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.07
Nodes (87): log_retrieval(), log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, Which reference notes an interview got at start: mode, count, scores, how many…, render_text(), html_target(), main(), Path (+79 more)

### Community 4 - "test_ranking_verdict.py"
Cohesion: 0.12
Nodes (38): group_verdicts(), GroupVariety, _print_group_verdicts(), ranking_verdict(), RankingReport, A U5n sheet: the verdict and topic variety of each input case, from the run's…, Do the notes help? Shown only when the notes arm (C) was ranked first in…, A group's topic variety: per arm, the mean over its setups of the distinct… (+30 more)

### Community 5 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 6 - "test_tracing.py"
Cohesion: 0.05
Nodes (30): The LangChain tracing callback (spec FR5, AC8, EC14, EC15): one Langfuse…, result(), test_a_call_records_one_generation_with_its_messages_labels_and_usage(), test_a_call_with_a_prompt_link_links_its_generation_to_the_prompt(), test_a_call_without_a_link_has_no_prompt_field(), test_a_disabled_tracer_records_nothing(), test_a_failed_call_records_an_error_with_the_error_class(), test_a_langfuse_failure_never_fails_the_call() (+22 more)

### Community 7 - "Tracer"
Cohesion: 0.03
Nodes (116): _evaluation(), final_line(), git_commit(), notes_fingerprint(), pacer(), Any, CompletedProcess, Score (+108 more)

### Community 8 - "test_knowledge_postgres.py"
Cohesion: 0.11
Nodes (22): alembic_config, KnowledgeChunk, _eligible(), Store one chunk with its scopes, retiring the row it replaces, in one commit (a…, Active chunks scoped to this role (or every role) and this level. Role and…, cosine_similarity(), 1 = same direction (same meaning), 0 = unrelated, -1 = opposite. Length is…, cuewise-be (+14 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.09
Nodes (47): Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case(), _print_summary(), Any (+39 more)

### Community 10 - "User"
Cohesion: 0.04
Nodes (81): Protocol, Transcriber, Protocol, `text` spoken in the configured voice, as one whole clip., SpeechSynthesizer, FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError (+73 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.13
Nodes (30): answered(), history(), ids_of(), parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Start `n` interviews in a row; returns their ids newest first (each start…, started_ids(), test_a_column_sorts_by_its_stored_value_with_ties_newest_first() (+22 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "interviews/conftest.py"
Cohesion: 0.02
Nodes (141): get_agent_dispatcher(), get_chat_model(), get_synthesizer(), get_tracer(), get_transcriber(), ChatModel, Request, Request dependencies for the AI services every feature shares, built once at… (+133 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.08
Nodes (44): attempt(), _parse(), Response, The first channel's best transcript (blank for silence) and the reported audio…, anyio_backend(), audio(), Clock, listen_body() (+36 more)

### Community 16 - "test_realtime_livekit.py"
Cohesion: 0.14
Nodes (16): decode(), _dispatcher(), _FakeDispatchApi, issuer(), Exception, fixture, The token the issuer signs, decoded with the test secret the way LiveKit would…, Stands in for `LiveKitAPI`: an async context manager whose… (+8 more)

### Community 17 - "build_embedder"
Cohesion: 0.12
Nodes (20): build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+12 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.12
Nodes (42): Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request, Response (+34 more)

### Community 19 - "build_tracer"
Cohesion: 0.11
Nodes (19): build_tracer(), On only when both keys are set. `environment` labels every trace: the caller…, Ready to Implement, Baseline Failures, Commit message suggestion, Completed Steps, Implementation: Langfuse Tracing, Known Issues (+11 more)

### Community 20 - "typing"
Cohesion: 0.03
Nodes (93): The embedding contract features code against, separate from the chat model. An…, Attempted, What one call returned, plus how many attempts and how long it took (for the…, _DeepgramAdapter, T, What the Deepgram speech-to-text and text-to-speech adapters share.…, What both Deepgram adapters share: one authenticated client, the retry policy…, build_transcriber() (+85 more)

### Community 26 - "SafeFetcher"
Cohesion: 0.06
Nodes (27): _decode(), FetchedPage, FetchError, BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach…, Scheme, credentials, port and every resolved address. Returns the address to… (+19 more)

### Community 27 - "5. What can go wrong"
Cohesion: 0.12
Nodes (20): 5. What can go wrong, fastapi_testclient, in_temp_dir(), fixture, MonkeyPatch, parametrize, Path, Server startup refuses an unknown or misspelled key in `.env`, naming it (spec… (+12 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.05
Nodes (100): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, Who wrote the feedback text: the write call, or the code's template when that…, TextSource, InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, The first claim of an interview's feedback. False when another request inserted…, 9. The baseline comparison (after the maintainer's runs) (+92 more)

### Community 29 - "test_live_turn_service.py"
Cohesion: 0.08
Nodes (56): Numbers for the call's usage line, never what was said: wait phrases heard,…, Acknowledge, CallRefused, Outage, QuestionMoved, The question was answered elsewhere (a lost race): the current question, or the…, The turn failed and nothing was saved. `code` is a stable code, never text from…, The agent can't run this room. `reason`: `bad_room`, `not_found` or… (+48 more)

### Community 30 - "interviews_route.py"
Cohesion: 0.05
Nodes (85): alias, AnswerControllerDep, ForbiddenError, JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,… (+77 more)

### Community 31 - "interviews_evals.py"
Cohesion: 0.04
Nodes (115): anyio_from_thread, _action_and_gap(), _add_usage(), _allowed(), _case_inputs(), CaseResult, Check, check_decision() (+107 more)

### Community 32 - "AnswerService"
Cohesion: 0.03
Nodes (122): ConflictError, InterviewerUnavailableError, QuestionNotCurrentError, Every LLM provider failed (or the reply was unusable) before a question could…, log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, Delta, PhaseChanged (+114 more)

### Community 33 - "FakeLangfuse"
Cohesion: 0.05
Nodes (34): Blockers & Resolutions, Implementation Plan: C3 — Feedback on custom interviews, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+26 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.04
Nodes (109): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, ChatModel, NamedTuple, What one summary call gave: the usable summary (None when it can't replace the…, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), SummaryOutcome (+101 more)

### Community 35 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.05
Nodes (37): Testing Strategy, 15. Evals, fault check and graph, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan (+29 more)

### Community 36 - "QuestionType"
Cohesion: 0.14
Nodes (33): FormatPartsResult, parse_format_parts_reply(), PartMark, NamedTuple, The check on the format-parts call's reply (AF0): which parts of the question…, QuestionType, EvalSetup, Implementation Steps (+25 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.05
Nodes (75): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, injection_ignored(), _injection_share(), _mention_share() (+67 more)

### Community 38 - "note_parsing.py"
Cohesion: 0.12
Nodes (21): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), header() (+13 more)

### Community 39 - "interviews_feedback.py"
Cohesion: 0.06
Nodes (95): assess_evidence(), build_threads(), _check_lengths(), Evidence, FeedbackThread, _has_markup(), parse_score_reply(), parse_write_reply() (+87 more)

### Community 40 - "auth_dependencies.py"
Cohesion: 0.03
Nodes (111): InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, hash_password(), verify_password(), create_token() (+103 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "test_live_caller.py"
Cohesion: 0.15
Nodes (13): struct, nearest_rank(), Result, anyio_backend(), fixture, The parts of the scripted caller (live_caller.py) that need no room: the WAV…, Every reading is later than the one before, so "before" and "after" never tie., test_nearest_rank_percentiles_of_ten_values() (+5 more)

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "test_speech.py"
Cohesion: 0.10
Nodes (20): answered(), assert_hidden(), code(), fixture, GET /interviews/{id}/questions/{qid}/speech and /messages/{mid}/speech: the…, An owner with a started backend interview: (owner, session_id, first question)., The first question answered: (owner, session_id, q1, the reaction, q2)., row() (+12 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.17
Nodes (17): Tests removed or moved in Step 10 (AC10), sys, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings(), test_app_env_defaults_to_development(), test_core_holds_only_app_database_and_auth_settings(), test_core_imports_without_any_llm_variable_set() (+9 more)

### Community 48 - "interviews_context.py"
Cohesion: 0.03
Nodes (133): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, ChatMessage, One turn of the conversation sent to the model. The model keeps no memory:…, BuiltContext, NamedTuple, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput (+125 more)

### Community 49 - "decision"
Cohesion: 0.17
Nodes (26): 5. What can go wrong, Deviations from Plan, decision(), labelled_cases(), last_line(), The trace id the fake gives a case in the given repeat's run (write and stream…, The console lines but the last, with the measured latencies blanked., run_decide() (+18 more)

### Community 50 - "parse_decision_reply"
Cohesion: 0.09
Nodes (39): parse_decision_reply(), The decide call suggests; the code still applies the follow-up cap and the time…, allowed_gaps(), The type-specific rules the parsers and prompts share (AF2): which follow-up…, The gaps a follow-up on this question may name. None (an untyped question)…, decision(), parametrize, The decide call's contract: {action, gap, note}, closed lists, gap present… (+31 more)

### Community 51 - "split_wait_phrase"
Cohesion: 0.08
Nodes (34): Run each sample-rate conversion a call uses once, before any call starts. On…, warm_up_resamplers(), is_repeat_request(), A short text holding a listed repeat phrase as whole words asks to hear the…, A transcript that ends with a wait phrase ("let me think") gives the words…, split_wait_phrase(), 1. Why it exists, 2. What it is (+26 more)

### Community 52 - "get_logger"
Cohesion: 0.06
Nodes (46): get_logger(), Logger, AsyncBaseTransport, 5. What can go wrong, fastapi_responses, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on…, test_a_key_that_only_contains_a_sensitive_word_is_kept() (+38 more)

### Community 53 - "test_context_strategies.py"
Cohesion: 0.11
Nodes (50): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split) (+42 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (20): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+12 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.14
Nodes (36): Open Questions, fail(), error(), import_url(), _post(), long_posting(), page(), paste() (+28 more)

### Community 56 - "Slices in detail"
Cohesion: 0.12
Nodes (15): AF0: Spike: marking format parts, AF1: Question types and the planned mix, AF3: Format breakdown in feedback, AF4: Drill mode, AF4a: Drill in the backend, AF4b: Drill page, AFP1: Drill in the live call, AFP2: Progress per format (+7 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.07
Nodes (62): Call, group_requests(), _int(), NamedTuple, The events of each request, oldest request first (the id is on every line of…, One `llm_call` line, with the size the context builder estimated for its input…, One HTTP request that touched an interview: the start, or one answer., Turn (+54 more)

### Community 58 - "QuestionTurn"
Cohesion: 0.08
Nodes (40): An earlier question as the model would have written it. A follow-up was written…, A running note is optional model output about the latest answer; it is sent…, The job-description summary replaces the original on every later call, so it…, validate_note(), validate_summary(), EvalTurn, interviewer_history(), interviewer_input_messages() (+32 more)

### Community 59 - "test_feedback_turn.py"
Cohesion: 0.14
Nodes (33): compute_overall(), The mean of every criterion score of every main question, rounded half up to…, assert_redacted(), Clock, generations(), generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than… (+25 more)

### Community 60 - "RetrievalCase"
Cohesion: 0.17
Nodes (24): CaseKind, StrEnum, One retrieval case's outcome: the ranking by meaning and its metrics, the…, The run's averages, as the console prints them: an errored case counts as a…, retrieval_run_scores(), RetrievalCase, RetrievalRow, Implementation Steps (+16 more)

### Community 61 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.09
Nodes (31): PromptEntry, PromptRegistry, The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), PromptSource, check(), main(), promote() (+23 more)

### Community 64 - "test_format_parts_evals.py"
Cohesion: 0.06
Nodes (77): FormatPartsOutcome, NamedTuple, What one marking call gave: the checked result (None when no attempt gave a…, Branch, CaseScore, load_format_parts_cases(), pick_branch(), Path (+69 more)

### Community 65 - "test_retrieval_service.py"
Cohesion: 0.11
Nodes (48): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, NamedTuple, competencies(), embedder_for(), RetrievalService.retrieve with the candidate profile's query (resume-aware-… (+40 more)

### Community 66 - "profile_extract.py"
Cohesion: 0.07
Nodes (42): build_messages(), extract_profile(), Extraction, ExtractionFailedError, ChatModel, Exception, NamedTuple, The extraction call: scrubbed résumé text in, a validated profile out (resume-… (+34 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.20
Nodes (35): case_set_problems(), _is_short_items(), What is wrong with the labelled set, one message each (empty = fine). With…, case(), cells(), full_set(), hard_negatives(), multi_note() (+27 more)

### Community 69 - "test_live_summary.py"
Cohesion: 0.10
Nodes (49): _counts(), _left_out_reason(), lines_since(), LiveSummary, LiveUsage, main(), _models(), _ms() (+41 more)

### Community 70 - "test_user_ids.py"
Cohesion: 0.70
Nodes (4): test_me_returns_the_uuid7_id(), test_registered_user_gets_a_uuid7_id(), test_users_list_ids_are_uuid7_in_creation_order(), _uuid7()

### Community 71 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (43): extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, How many different job-ad terms the text contains; repeats count once., At most `limit` characters, cut at the last whitespace so no word is split;… (+35 more)

### Community 72 - "interviews_format_parts_evals.py"
Cohesion: 0.09
Nodes (42): wait(), CaseRun, _dataset_item(), format_parts_run_scores(), format_parts_scores_for(), FormatPartsCase, load_cases(), load_thread_cases() (+34 more)

### Community 73 - "tests/conftest.py"
Cohesion: 0.04
Nodes (66): _formatter(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler, health_check() (+58 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.13
Nodes (17): 5. What can go wrong, code(), fixture, parametrize, POST /interviews/{id}/live-token: a short-lived LiveKit token for one…, An owner with a started backend interview: (owner, session_id)., started(), test_404_409_and_429_never_dispatch() (+9 more)

### Community 75 - ".routes"
Cohesion: 0.12
Nodes (17): Every (path, variant) pair, variant None for a single route., Commit suggestions, Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal (+9 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 78 - "test_feedback_evals.py"
Cohesion: 0.04
Nodes (112): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, Band, _band_check(), check_feedback(), criterion_spread(), feedback_dataset_items(), feedback_hints_for() (+104 more)

### Community 79 - "FakeTranscriber"
Cohesion: 0.11
Nodes (13): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, test_the_text_comes_back_trimmed_and_capped_with_the_keyterms_passed_on(), FakeTranscriber, Scripted transcripts (text, a full result, or an error), one per call; records…, The speech-to-text seam of a test: a scripted transcriber and a fresh per-test… (+5 more)

### Community 80 - "._run"
Cohesion: 0.07
Nodes (34): CallUsage, log_feedback_summary(), One call's cost, summed over its attempts (what the feedback row stores)., One typed thread's marking: the checked result (None = no breakdown), every…, How one generation ended (generated, insufficient, failed) and what it cost.…, ThreadMarks, _Claim, _Outcome (+26 more)

### Community 81 - "FakeProvider"
Cohesion: 0.12
Nodes (36): FakeProvider, script_parts(), long_case(), main(), noted(), reply(), run_case(), test_a_langfuse_outage_does_not_change_the_write_run() (+28 more)

### Community 82 - "FollowUpGap"
Cohesion: 0.15
Nodes (29): FollowUpGap, The one clear gap a follow-up targets. Closed, so the write call gets app data,…, PlannedQuestion, NamedTuple, inputs(), AF2: the decide call applies the thread's type: a gap the type may not name is…, reply(), run() (+21 more)

### Community 83 - "failed"
Cohesion: 0.08
Nodes (28): pause_for(), Seconds to wait between cases: what `--pause-seconds` asked for, else the…, Slice 6: Feedback and scoring, Skills Consulted, Blockers, Constraints, Edge Cases, Feature: Interview Feedback and Scoring (Slice 6) (+20 more)

### Community 84 - "topic_order_verdicts"
Cohesion: 0.05
Nodes (49): U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), Why a section can't serve as a rubric. Judging an answer needs one Strong and…, _rubric_problems(), 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works (+41 more)

### Community 85 - "test_follow_ups.py"
Cohesion: 0.25
Nodes (17): answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries(), test_a_failed_follow_up_write_ends_the_turn_and_saves_nothing() (+9 more)

### Community 86 - "Role"
Cohesion: 0.14
Nodes (34): candidate_profile_block(), profile_query_text(), The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, Role, ground_profile(), The profile with every short item the source text does not contain dropped, and… (+26 more)

### Community 87 - ".build"
Cohesion: 0.06
Nodes (82): ContextReport, estimate_tokens(), _log(), Any, Protocol, How many oldest entries may be dropped; everything else is required., Strategy, Task (+74 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.05
Nodes (86): 5. What can go wrong, 5. What can go wrong, 7. What surprised me, Let every ready task run (a few loop turns), so a test sees the effect of the…, settle(), parametrize, `InterviewCall`: the live agent's rules, with fake ports and a hand-advanced…, The candidate's text reaches the call `after` seconds after the last question… (+78 more)

### Community 89 - "interviews_live_service.py"
Cohesion: 0.09
Nodes (36): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_room_token_issuer(), Built once at startup (app lifespan); None when LiveKit is not configured or…, AgentDispatcher, Protocol, The live-voice contract features code against: a ticket to join one room, and…, What a client needs to join: the server URL, a token for one room, the room,… (+28 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.14
Nodes (31): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+23 more)

### Community 91 - "build_chat_model"
Cohesion: 0.14
Nodes (22): build_chat_model(), The provider chain: one LangChain chat model per entry of `LLM_PROVIDERS`, in…, langchain_google_genai, primary(), fixture, `build_chat_model`: the provider chain, one LangChain chat model per listed…, settings_with(), test_an_empty_provider_list_cannot_build_a_chat_model() (+14 more)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 93 - "test_settings_base.py"
Cohesion: 0.07
Nodes (49): LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., check_env_file(), load_subgroups(), Any, BaseModel (+41 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "Implementation Plan: U8b2a — The agent runs a saved interview"
Cohesion: 0.07
Nodes (26): UUID, A user by id, for callers that already hold a verified id (the live agent: the…, ChatContext, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8b2a — The agent runs a saved interview, Overview (+18 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "Completed Steps"
Cohesion: 0.13
Nodes (37): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, _embed(), ingest_corpus(), IngestCounts, IngestError, Exception, NamedTuple (+29 more)

### Community 98 - "load_registry"
Cohesion: 0.12
Nodes (31): load_registry(), Path, StrEnum, _read(), Status, _entry(), ok(), fixture (+23 more)

### Community 99 - "InputCase"
Cohesion: 0.07
Nodes (30): InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, `top_k_by_input` is how many notes each input case gets (0 = none; default the…, A U5n setup that can't be built; the message starts with the setup id., SetupError, 1. Where 8a stands, 2. Open work on 8a (yours, in this order), 3. Commands (+22 more)

### Community 100 - "check_prompts"
Cohesion: 0.12
Nodes (29): check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 5. What can go wrong, 7. What surprised me, Eval log (AI features only) (+21 more)

### Community 101 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 102 - "test_profile_read_resume.py"
Cohesion: 0.08
Nodes (65): _content(), _escape(), _fill(), Image, make_docx(), make_pdf(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build… (+57 more)

### Community 103 - "test_feedback_mark.py"
Cohesion: 0.21
Nodes (20): 5. What can go wrong, _ByQuestion, Clock, generator(), mark(), AF3 step 5: `FeedbackGenerator.mark` marks each typed thread that has an…, Replies by the question in the prompt, and records the thread each call ran on., reply() (+12 more)

### Community 104 - "Implementation: AF3 — Format breakdown in feedback"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: AF3 — Format breakdown in feedback, Links (+8 more)

### Community 105 - "test_create_interview.py"
Cohesion: 0.14
Nodes (26): 5. What can go wrong, 5. What can go wrong, parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview() (+18 more)

### Community 106 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.13
Nodes (14): 12. Measure, tune, document, Baseline Failures, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links (+6 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.06
Nodes (44): _json_event(), LogEvent, parse_log(), Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).…, The requests that logged this session, oldest first: the start, then one…, Reads both log formats, so a log that rotated mid-change (`app.log.1` text,…, _split_fields() (+36 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+6 more)

### Community 110 - "audio_container"
Cohesion: 0.28
Nodes (13): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+5 more)

### Community 111 - "InterviewQuestion"
Cohesion: 0.02
Nodes (172): ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, PageParams, NamedTuple, interviewer_inputs(), llm_question(), How an answer turn's inputs are built from the session, and how a question the…, A question the LLM wrote; `results` is every call of the turn, so the stored… (+164 more)

### Community 112 - "quote_problem"
Cohesion: 0.05
Nodes (40): normalized_quote_text(), quote_problem(), Case and whitespace don't make a quote different; anything else (words,…, Why a quote can't be shown to the candidate (`quote_length` or…, AF0: can the model mark format parts? Results, Cost, Results per repeat, Setup (+32 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Implementation: Live call in the interview room's UI"
Cohesion: 0.11
Nodes (18): Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Live call in the interview room's UI (+10 more)

### Community 115 - "merge_note_rankings"
Cohesion: 0.13
Nodes (24): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview (+16 more)

### Community 116 - "ReadableRenderer"
Cohesion: 0.11
Nodes (17): _default_request_id(), _merge_request_fields(), Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), 1. Why it exists, 2. What it is (+9 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_knowledge_ingest_cli.py"
Cohesion: 0.06
Nodes (41): main(), _parser(), ArgumentParser, After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06) (+33 more)

### Community 120 - "interviews_rag_evals.py"
Cohesion: 0.03
Nodes (113): _non_negative_seconds(), _parser(), _positive(), ArgumentParser, _arm_pins(), _arm_plan(), ArmInterview, ArmSummary (+105 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.15
Nodes (26): embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small…, 15 cases with the kinds the label rules require: most expect API design first;… (+18 more)

### Community 124 - "test_turn_unavailable.py"
Cohesion: 0.23
Nodes (12): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+4 more)

### Community 125 - "interviews_report_render.py"
Cohesion: 0.14
Nodes (29): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+21 more)

### Community 126 - "interviews_formats.py"
Cohesion: 0.07
Nodes (59): AF3: one part of the question type's format as marked. The wording is built…, The same result with each listed question's breakdown set (by main number);…, StoredPart, The status lines that carry a planned question's type and variant hint to the…, AF3: the words the feedback shows for a format breakdown. Fixed text: the model…, FormatPart, LensTip, PartSpec (+51 more)

### Community 127 - "interviews_job_url_utils.py"
Cohesion: 0.14
Nodes (16): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+8 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "Implementation: C2 — Custom Interviewer page"
Cohesion: 0.10
Nodes (19): Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: C2 — Custom Interviewer page (+11 more)

### Community 131 - "Feature: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Follow-up Questions (decide / write split), Goal, Non-Functional, Out of Scope (+5 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "profile_resume_utils.py"
Cohesion: 0.13
Nodes (28): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _has_external_relationship(), _hex_lightness() (+20 more)

### Community 134 - "test_decide.py"
Cohesion: 0.27
Nodes (18): call_lines(), decision(), inputs(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call() (+10 more)

### Community 135 - "Blind ranking"
Cohesion: 0.05
Nodes (37): Blind ranking, Setup complete-behavioral-junior, Setup long-job-description-frontend-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid (+29 more)

### Community 136 - "Implementation Plan: T1 — Time-based interviews"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: T1 — Time-based interviews, Overview, Plan Review, Project Rules Applied, Ready to Implement (+4 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "Implementation: C1 — Custom interviews in the backend"
Cohesion: 0.11
Nodes (17): Baseline Failures, Completed Steps, Current Step, Debug Log, Final gate results, Implementation: C1 — Custom interviews in the backend, Known Issues, Links (+9 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "interviews_knowledge_utils.py"
Cohesion: 0.06
Nodes (65): NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _check_hidden(), Corpus, CorpusError, _hash(), _listed(), load_corpus() (+57 more)

### Community 142 - "test_reply_contract.py"
Cohesion: 0.26
Nodes (19): parse(), parametrize, reply(), test_a_bad_note_is_dropped_but_the_question_is_kept(), test_a_field_other_than_question_category_and_note_is_still_rejected(), test_a_follow_up_still_asks_one_question_only(), test_a_follow_up_that_repeats_an_earlier_follow_up_is_rejected(), test_a_question_already_asked_is_rejected_ignoring_case_and_spacing() (+11 more)

### Community 143 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 144 - "Implementation: T1 — Time-based interviews"
Cohesion: 0.11
Nodes (17): Baseline Failures, Changes Made, Check results, Current Step, Debug Log, Implementation: T1 — Time-based interviews, Known Issues, Links (+9 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "sqlalchemy"
Cohesion: 0.03
Nodes (38): Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, Base, portable_vector() (+30 more)

### Community 148 - "4. How it works"
Cohesion: 0.13
Nodes (17): is_public_address(), True only for a globally routable unicast address., _job_url(), Shape only: http(s), a host, a valid port, no credentials. Whether the address…, _fit(), JobText, NamedTuple, The shared tail: a posting with enough text, cut to the job-description cap. (+9 more)

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "LogCapture"
Cohesion: 0.12
Nodes (8): StringIO, AppLogs, LogCapture, LoggedLine, Path, What the real logging pipeline wrote during a test: the file's JSON lines and…, One JSON line of the log file, read the way older tests read a log record:…, _shown()

### Community 151 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (23): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+15 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: AF3a — Format hint while answering"
Cohesion: 0.05
Nodes (36): 1. Column and migration, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: AF3a — Format hint while answering (+28 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.12
Nodes (28): embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job…, retrieval_lines() (+20 more)

### Community 156 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.13
Nodes (14): 9. Review gate (user), Baseline Failures, Changes Made, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links, Open Questions (+6 more)

### Community 159 - "errors.py"
Cohesion: 0.03
Nodes (102): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+94 more)

### Community 160 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional (+6 more)

### Community 161 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.17
Nodes (11): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 162 - "Implementation Plan: U8c3 — Fallback to the old voice flow"
Cohesion: 0.13
Nodes (14): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8c3 — Fallback to the old voice flow, Implementation Steps, Overview, Plan Review (+6 more)

### Community 163 - "Feature: U8c3 — Fallback to the old voice flow"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c3 — Fallback to the old voice flow, Functional, Goal, Non-Functional (+6 more)

### Community 164 - "Implementation Plan: U8f — Live call screen"
Cohesion: 0.13
Nodes (14): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8f — Live call screen, Implementation Steps, Overview, Plan Review (+6 more)

### Community 165 - ".load"
Cohesion: 0.13
Nodes (15): Path, Build every group from the environment and `env_file` (`None`: the environment…, os, fixture, `AiSettings` built from the env vars given, on top of a valid default provider;…, settings_with(), _settings(), _settings() (+7 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "exception_handlers.py"
Cohesion: 0.19
Nodes (22): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+14 more)

### Community 168 - "build_synthesizer"
Cohesion: 0.18
Nodes (15): _google_chat_model(), BaseChatModel, build_synthesizer(), Text-to-speech for the interviewer's voice; None without a key (the interview…, 4. How it works, Implementation Steps, Changes Made, anyio_backend() (+7 more)

### Community 169 - "test_custom_interview.py"
Cohesion: 0.18
Nodes (15): 5. What can go wrong, _feedback(), parametrize, POST /api/v1/interviews/custom: an interview made of the candidate's own pasted…, _stored(), test_a_custom_start_stores_the_questions_in_order(), test_a_long_question_names_its_index_never_its_text(), test_a_mixed_list_is_422() (+7 more)

### Community 170 - "test_type_evals.py"
Cohesion: 0.17
Nodes (24): build_sheet(), _labels(), Adherence of the maintainer's labels to the planned types. A blank label is…, The blind sheet text and its key (row id -> planned type, case, repeat). Rows…, score_labels(), entries(), label_all(), labelled() (+16 more)

### Community 171 - "Implementation: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.12
Nodes (15): 1. Repeat phrases and the repeat check, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U8b2b — Repeat, finish on feedback, measure, Known Issues (+7 more)

### Community 172 - "pytest"
Cohesion: 0.13
Nodes (41): pytest, interview(), old_result(), owner(), parts_reply(), fixture, AF3 step 6 end to end: after the score is stored, each typed thread with an…, A completed mixed interview of COUNT questions whose types follow the app's own… (+33 more)

### Community 173 - "RetryPolicy"
Cohesion: 0.03
Nodes (78): BaseTransport, _OutOfTime, Logger, T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync…, The same rules for an async attempt; waits are awaited, so the event loop stays…, Log why a stamped error ends the call. Public for the stream, whose failure…, Stop when the coming wait would end at or past the call's budget. tenacity runs… (+70 more)

### Community 174 - "realtime_livekit.py"
Cohesion: 0.21
Nodes (12): build_room_token_issuer(), Room tokens for live voice; None unless the LiveKit URL, key and secret are all…, LiveKitTokenIssuer, LiveKit room tokens, signed locally (no network call). The grant is the least a…, livekit_api, livekit_protocol_agent_dispatch, parametrize, test_a_blank_setting_counts_as_missing() (+4 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "scrub_contacts"
Cohesion: 0.16
Nodes (18): _appears(), keep(), _normalized(), _phone_or_keep(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, The text with email addresses and phone numbers replaced by placeholders;…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, scrub_contacts() (+10 more)

### Community 177 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 178 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 179 - "Feature: AF3 — Format breakdown in feedback"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Edge Cases, Feature: AF3 — Format breakdown in feedback, Functional, Goal (+6 more)

### Community 180 - "Any"
Cohesion: 0.04
Nodes (40): AbstractContextManager, Any, TraceLabels, The stream was closed before it finished (client left, or the turn's deadline…, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, The Langfuse SDK client, for tooling in `ai` that manages prompts (the sync…, A named step inside the current trace (a Langfuse `chain`): the generations and… (+32 more)

### Community 181 - "Feature: AF0 — Spike: marking format parts"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: AF0 — Spike: marking format parts, Functional, Goal, Non-Functional (+7 more)

### Community 182 - "Feature: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.18
Nodes (10): Blockers, Constraints, Edge Cases, Feature: SSE Streaming of the Interview Turn (Slice 4), Goal, Non-Functional, Out of Scope, Problem (+2 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "Implementation: U8c1 — Turn-taking and timing"
Cohesion: 0.10
Nodes (18): on_user_state(), 7. Live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan (+10 more)

### Community 185 - "profile_evals.py"
Cohesion: 0.09
Nodes (29): build_file(), case_scores(), CaseResult, EvalCase, load_cases(), run_one(), _parser(), _print_case() (+21 more)

### Community 186 - "test_chat_contract.py"
Cohesion: 0.06
Nodes (61): Build, 5. What can go wrong, 6. Try it yourself, Tests Pending, langchain_core_prompts, StreamOutcome, _collect(), _fake() (+53 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.29
Nodes (10): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds(), test_a_write_retry_is_skipped_below_the_retry_minimum() (+2 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "total"
Cohesion: 0.17
Nodes (15): total(), Spec Requirements -> Implementation, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional (+7 more)

### Community 190 - "Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): ExtraSetup, A generation-only setup (not a shared eval case): the injection and mismatch…, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?), Overview (+6 more)

### Community 191 - "test_write.py"
Cohesion: 0.30
Nodes (16): call_lines(), inputs(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category() (+8 more)

### Community 193 - "Implementation Plan: Live call in the interview room's UI"
Cohesion: 0.13
Nodes (14): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Live call in the interview room's UI, Implementation Steps, Overview, Plan Review (+6 more)

### Community 203 - "Feature: U8c2 — Barge-in"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c2 — Barge-in, Goal, Non-Functional, Out of Scope (+5 more)

### Community 207 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.13
Nodes (14): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links, Open Questions (+6 more)

### Community 210 - "Implementation: U8b2a — The agent runs a saved interview"
Cohesion: 0.13
Nodes (14): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U8b2a — The agent runs a saved interview, Known Issues, Links, Open Questions (+6 more)

### Community 212 - "Implementation: U8b1 — Live token route"
Cohesion: 0.15
Nodes (12): Baseline Failures, Commit message suggestion, Implementation: U8b1 — Live token route, Links, Open Questions, Review, Skills Consulted During Implementation, Status (+4 more)

### Community 220 - "Feature: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.13
Nodes (14): Blockers, Constraints, Decided in grilling (2026-12-08, the maintainer), Edge Cases, Feature: U8b2b — Repeat, finish on feedback, measure, Functional, Goal, Non-Functional (+6 more)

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

### Community 234 - "StreamedTurn"
Cohesion: 0.17
Nodes (9): Affected Files & Patterns, Step 2: Event contract, _next(), NamedTuple, Event names with each run of question.delta shown once: the shape of the…, The streamed question as the client shows it: deltas appended, a reset clearing…, Builds a reply in the exact shape the interviewer LLM must produce., _reply_json() (+1 more)

### Community 235 - "Communication and priorities"
Cohesion: 0.50
Nodes (3): Communication and priorities, Explaining technical work, Prioritising under pressure

### Community 236 - "Engineering habits"
Cohesion: 0.50
Nodes (3): Code review, Engineering habits, Testing strategy

### Community 237 - "Senior judgement"
Cohesion: 0.50
Nodes (3): Ambiguous problems, Senior judgement, Technical direction

### Community 238 - "Feature: Langfuse Tracing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: Langfuse Tracing, Functional, Goal, Non-Functional, Out of Scope (+5 more)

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

### Community 244 - "Learnings: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open (+6 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "InterviewCall"
Cohesion: 0.05
Nodes (51): InterviewCall, Played, NamedTuple, VoiceEvent, The opening line, then the question as saved. Both can be spoken over; only…, A final transcript of the candidate's speech (`speech_ended_at`: when it ended,…, While the candidate is speaking the timer waits, so a long answer is never cut…, The candidate left: gathered speech is dropped; a turn already submitted is… (+43 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Implementation: AF2 — Rubric v2 and follow-up gaps per type"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Check results, Current Step, Debug Log, Done: 11. Real-model runs and comparison, Implementation: AF2 — Rubric v2 and follow-up gaps per type, Known Issues (+8 more)

### Community 249 - "Feature: Live call in the interview room's UI"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Defaults chosen (review these), Edge Cases, Feature: Live call in the interview room's UI, Functional, Goal (+7 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "interviews_constants.py"
Cohesion: 0.04
Nodes (92): ContextManager, ContextTooLargeError, Exception, Context management: the one place that decides what each LLM call sends. The…, Even with every droppable entry gone the input is over the strategy's limit., decide(), ChatModel, UUID (+84 more)

### Community 252 - "Feature: U8f — Live call screen"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8f — Live call screen, Functional, Goal, Non-Functional (+6 more)

### Community 253 - "test_prompt_sync.py"
Cohesion: 0.20
Nodes (16): parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing(), test_check_exits_non_zero_on_edited_text_naming_route_and_version_and_writes_nothing(), test_check_reports_a_routed_version_that_was_never_pushed() (+8 more)

### Community 255 - "test_layers.py"
Cohesion: 0.09
Nodes (39): ast, Skills Consulted During Implementation, 5. What can go wrong, Review, check_core(), check_sdks(), _imports(), _imports_of() (+31 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+6 more)

### Community 257 - "LiveAgentSettings"
Cohesion: 0.05
Nodes (43): Stop the line playing now and any queued behind it. True when a line was…, Interrupt what is playing now and anything queued behind it (LiveKit's…, How the session handles turns. LiveKit's end-of-turn model decides when an…, turn_handling_for(), LiveAgentSettings, model_validator, Self, The live interviewer agent (U8b2a). The owner wait is an estimate, not a… (+35 more)

### Community 258 - "plan_questions"
Cohesion: 0.10
Nodes (29): plan_questions(), UUID, One entry per main question. Shuffled blocks that hold every allowed type once…, 1. The plan helper, Baseline Failures, Changes Made, Current Step, Debug Log (+21 more)

### Community 259 - "test_stream_turn.py"
Cohesion: 0.23
Nodes (24): What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, collect(), collect_failed(), kinds(), make_interviewer(), Interviewer.stream_turn: the streamed answer turn yields what it is doing,…, The events a turn yielded before it ended in `InterviewerFailedError`, and the… (+16 more)

### Community 260 - ".validate"
Cohesion: 0.06
Nodes (26): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, Skills Consulted, 1. Why it exists, 2. What it is, 3. When to use it, 8. Check your understanding (+18 more)

### Community 261 - "Implementation Plan: AF1 — Question types and the planned mix"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AF1 — Question types and the planned mix, Overview, Plan Review, Project Rules Applied (+5 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "Feature: AF3a — Format hint while answering"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: AF3a — Format hint while answering, Functional, Goal, Non-Functional (+5 more)

### Community 264 - "feedback_score_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 265 - "Implementation: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Interview History List (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 266 - "Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.10
Nodes (19): Each active note's roles and levels, by note key: who can be given it (the eval…, Baseline Failures, Changes Made, Check results, Current Step, Debug Log, Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?), Known Issues (+11 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "Feature: U3b1 Interview calls on LangChain"
Cohesion: 0.20
Nodes (9): Blockers, Constraints, Feature: U3b1 Interview calls on LangChain, Goal, Non-Functional, Out of Scope, Project Conventions, Requirements (+1 more)

### Community 270 - "Feature: T1 — Time-based interviews"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: T1 — Time-based interviews, Goal, Non-Functional, Out of Scope (+4 more)

### Community 271 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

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

### Community 290 - "Blind ranking"
Cohesion: 0.40
Nodes (4): Blind ranking, Setup neither-frontend-senior, X, Y

### Community 291 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 292 - "interviewer_v4.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 293 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): 13. Phase 2 real runs (yours), Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "Implementation Plan: U3b1 Interview calls on LangChain"
Cohesion: 0.13
Nodes (12): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: U3b1 Interview calls on LangChain, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+4 more)

### Community 296 - "Implementation: U3a LangChain foundation + first chains"
Cohesion: 0.13
Nodes (14): 9 -> 10. Stop: user-run comparison evals, Check results, Completed Steps, Current Step, Debug Log, Implementation: U3a LangChain foundation + first chains, Known Issues, Links (+6 more)

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.05
Nodes (30): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+22 more)

### Community 298 - "InvalidReplyError"
Cohesion: 0.12
Nodes (30): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, 1. Why it exists (+22 more)

### Community 299 - "Learn: a ticket into one LiveKit room (U8b1 live token route)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: a ticket into one LiveKit room (U8b1 live token route)

### Community 300 - "interviewer_v6.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 301 - "interviewer_v6_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 302 - "interviewer_v7.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 303 - "FeedbackSettings"
Cohesion: 0.22
Nodes (17): FeedbackSettings, End-of-interview feedback: a score call, then a write call, under one budget…, env(), fixture, MonkeyPatch, parametrize, Path, test_a_live_agent_setting_must_be_above_zero() (+9 more)

### Community 304 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+5 more)

### Community 305 - "RetrievalService"
Cohesion: 0.03
Nodes (70): Why vector mode fell back to filter mode (logged as…, RetrievalDegrade, NamedTuple, UUID, `profile_query` is the candidate profile's short items (only for an interview…, Retrieval, RetrievalService, _skipped() (+62 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.15
Nodes (27): 5. What can go wrong, _Broken, code_of(), parametrize, The speech gateway: the generic half of every speech call (checks, vendor…, A vendor adapter with a bug: it raises something that isn't an LLMError., stt_lines(), synthesize() (+19 more)

### Community 309 - "test_question_types.py"
Cohesion: 0.07
Nodes (46): AF1 (question types and the planned mix) vs. the baselines, Failures, Left to do, Left to do, Round 1 (prompts v14-v16), Round 2 (prompts v17-v19, sharper type definitions), Scores, Scores (+38 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "Implementation: U3b2 — Retrieval on LangChain"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U3b2 — Retrieval on LangChain, Known Issues, Links (+5 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "Implementation: Prompt Registry"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Links (+6 more)

### Community 316 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Goal, Non-Functional, Out of Scope (+5 more)

### Community 317 - "Feature: Settings refactor (grouped, owned by their users)"
Cohesion: 0.07
Nodes (29): Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, SpeechSettings, SttSettings, TtsSettings, 1. Why it exists, 2. What it is (+21 more)

### Community 318 - "test_retry_budget.py"
Cohesion: 0.22
Nodes (9): anyio_backend(), Clock, fixture, The worst-case number of HTTP calls one logical call can make, across both…, Fake time: only the retry waits move it, so the HTTP calls themselves are…, run_decide(), test_a_transport_error_stops_the_reply_loop(), test_both_layers_fully_used_never_exceed_the_worst_case() (+1 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "test_generation_eval.py"
Cohesion: 0.08
Nodes (45): Read your filled-in sheet, print how often each arm ranked first, then post…, run_ranking(), Acceptance Criteria, Constraints, Edge Cases, Feature: C1 — Custom interviews in the backend, Goal, Non-Functional (+37 more)

### Community 322 - "interviews_posting_summaries.py"
Cohesion: 0.12
Nodes (33): fill_summaries(), main(), ChatModel, Path, Saves the summary of each messy posting in `retrieval_eval_postings.json`…, The postings with a summary added where there was none, and one message per…, save_postings(), distractor_outranks() (+25 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "Implementation Plan: Langfuse Tracing"
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 325 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "test_start_with_profile.py"
Cohesion: 0.11
Nodes (26): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+18 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "AgentDispatchError"
Cohesion: 0.22
Nodes (10): AgentDispatchError, Exception, The vendor failed to send the agent into a room. The message is generic: the…, build_agent_dispatcher(), Sends the interviewer agent into a room on every join; None unless the LiveKit…, LiveKitAgentDispatcher, Asks LiveKit to send the named agent into a room (explicit dispatch). A token's…, Changes Made (+2 more)

### Community 330 - "Feature: C2 — Custom Interviewer page"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: C2 — Custom Interviewer page, Functional, Goal, Non-Functional, Out of Scope (+5 more)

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

### Community 335 - "Implementation Plan: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 336 - "test_keyterms.py"
Cohesion: 0.47
Nodes (5): parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text()

### Community 337 - "interviews_schema.py"
Cohesion: 0.03
Nodes (86): current_request_id(), The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent, answer_out(), AnswerController, _error_event(), _event(), _frame() (+78 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Implementation Plan: C2 — Custom Interviewer page"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: C2 — Custom Interviewer page, Implementation Steps, Overview, Plan Review (+4 more)

### Community 341 - "Implementation Plan: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Learning Log (`learnings.md`), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 344 - "Implementation: Error Handling"
Cohesion: 0.17
Nodes (11): Baseline Failures, Implementation: Error Handling, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status, Suggested Commit (+3 more)

### Community 347 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 348 - "Implementation Plan: U5d — Focus the questions"
Cohesion: 0.17
Nodes (11): Approaches Considered, Blockers & Resolutions, Implementation Plan: U5d — Focus the questions, Moved to PM1 (post-MVP; not part of U5d), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 354 - "Learn: the fallback to the old voice flow (U8c3)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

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

### Community 365 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.05
Nodes (36): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Knowledge-base RAG for the question writer (Slice 8a) (+28 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "GoogleEmbedder"
Cohesion: 0.03
Nodes (88): Embedder, EmbeddingKind, EmbeddingResult, EmbeddingSizeError, BaseModel, Protocol, StrEnum, A vector of another length than configured. Vectors of different sizes can't be… (+80 more)

### Community 368 - "hints_of"
Cohesion: 0.26
Nodes (12): hints_of(), mentions(), The hints on one case's result in Langfuse., test_a_cut_off_reply_hints_at_max_tokens_before_quality(), test_a_provider_error_hints_that_it_is_not_a_quality_problem(), down(), down(), test_a_reply_that_does_not_parse_hints_at_the_format() (+4 more)

### Community 369 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.14
Nodes (13): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+5 more)

### Community 370 - "Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Edge Cases, Feature: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Functional, Goal, Non-Functional, Out of Scope (+4 more)

### Community 371 - "Interview Modes Roadmap (Cuewise)"
Cohesion: 0.22
Nodes (8): After the MVP, Build order, Interview Modes Roadmap (Cuewise), P1: Time cap, P2: Follow-ups in custom interviews, Phases, Progress, The rules for this path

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
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b), Known Issues, Links, Skills Consulted During Implementation, Status (+4 more)

### Community 376 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "FakeRoomTokenIssuer"
Cohesion: 0.20
Nodes (6): The vendor failed to build or sign a room token. The message is generic: the…, RoomTokenError, test_a_signing_failure_is_the_realtime_error_without_the_library_text(), FakeRoomTokenIssuer, A room token issuer that signs nothing: records each (room, identity) and…, The vendor library fails to build the token.

### Community 380 - "Learn: Turn-taking and timing in a live voice interview (U8c1)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Turn-taking and timing in a live voice interview (U8c1)

### Community 381 - "test_get_interview.py"
Cohesion: 0.11
Nodes (8): Findings, fixture, parametrize, An owner with one started 3-question interview; returns (owner, POST response…, started(), test_detail_returns_the_minutes_or_null(), test_interview_routes_document_error_responses(), test_minutes_are_listed_and_a_count_interview_has_none()

### Community 382 - "Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.06
Nodes (28): Testing Strategy, Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted, Overview, Project Rules Applied, Ready to Implement (+20 more)

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "._provider_call"
Cohesion: 0.39
Nodes (4): Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 385 - "Learn: the live call screen (U8f)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 386 - "Feature: C3 — Feedback on custom interviews"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Feature: C3 — Feedback on custom interviews, Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 387 - "Slices in detail"
Cohesion: 0.18
Nodes (11): Slice 10: Provider fallback chain, Slice 1: Answer → reply (no streaming), Slice 2: Prompts as data + injection safety, Slice 3: Structured follow-up decisions, Slice 4: SSE streaming, Slice 5: Evals (the habit, made repeatable), Slice 7: Eval maturity (trust the judge, catch regressions), Slice 9: Tool use and agents (+3 more)

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 390 - "Feature: Role-Based Access Control (single JWT)"
Cohesion: 0.18
Nodes (10): Blockers, Constraints, Feature: Role-Based Access Control (single JWT), Goal, Non-Functional, Out of Scope, Problem, Requirements (+2 more)

### Community 391 - "run_scenario"
Cohesion: 0.22
Nodes (8): run_scenario(), _Agent, _Mic, Stands in for the microphone: nothing is played or waited for, only counted., Speaks (is loud) once the mic has said `after` clips., test_an_agent_that_never_answers_has_no_delay(), test_an_agent_that_speaks_during_the_pause_is_early(), test_an_agent_that_waits_for_the_last_words_is_not_early()

### Community 392 - "Implementation Plan: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Deviations Found During Implementation, Implementation Plan: SSE Streaming of the Interview Turn (Slice 4), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 393 - "QuestionCategory"
Cohesion: 0.11
Nodes (38): _check_question(), HeaderSplit, InterviewerReply, _normalized(), parse_interviewer_reply(), parse_streamed_reply(), NamedTuple, interviewer_v5's finished question text, checked like a v4 reply. It was… (+30 more)

### Community 394 - "InterviewerInputs"
Cohesion: 0.05
Nodes (89): ChatModel, UUID, One streamed attempt: the question's text chunks (never the CATEGORY line),…, `write` for interviewer_v5, streamed: question text as Deltas, then the Written…, stream_draft(), stream_write(), InterviewerInputs, Plain values for one interviewer or decide call. (+81 more)

### Community 395 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

### Community 396 - "build_live_stt"
Cohesion: 0.21
Nodes (13): build_live_stt(), build_live_tts(), The Deepgram plugins the live agent worker plugs into its LiveKit session:…, Streaming transcription for the call; None without a Deepgram key., The interviewer's voice for the call; None without a Deepgram key., livekit_plugins, STT, anyio (+5 more)

### Community 397 - "Implementation Plan: Follow-up Questions (decide / write split)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Follow-up Questions (decide / write split), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 398 - "feedback_score_v4.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 399 - "admin"
Cohesion: 0.20
Nodes (10): Acceptance Criteria, Project Conventions, Acceptance Criteria, Edge Cases, Acceptance Criteria, Functional, Non-Functional, Requirements (+2 more)

### Community 400 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.08
Nodes (24): LlmSettings, field_validator, model_validator, Self, 4. How it works, Assertion edits for renamed setting paths (AC10), Baseline Failures, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module) (+16 more)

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

### Community 406 - "LLMError"
Cohesion: 0.04
Nodes (111): Any, Response, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, invoke(), LLMBadResponseError, LLMError, LLMRateLimitError, LLMRequestError (+103 more)

### Community 407 - "Implementation Steps"
Cohesion: 0.20
Nodes (10): Implementation Steps, Phase A: plumbing and progress events, Phase B: streaming the question text, Step 0: Rename the provider to a vendor-neutral name, Step 14: The event loop stays free, Step 15: Evals, Step 16: Measure, document, finish, Step 1: Add the dependency (+2 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Feature: Start an Interview (backend)"
Cohesion: 0.20
Nodes (9): Blockers, Constraints, Edge Cases, Feature: Start an Interview (backend), Goal, Out of Scope, Problem, User Flow (+1 more)

### Community 410 - "follow_up_decision_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 411 - "FakeStream"
Cohesion: 0.20
Nodes (10): Deviations from Plan, FakeStream, NamedTuple, A scripted streamed reply: these chunks (each after `delay` seconds), then…, follow_up_json(), inputs(), parametrize, test_leaving_mid_question_cancels_the_provider_call() (+2 more)

### Community 412 - "turn"
Cohesion: 0.24
Nodes (9): _no_llm_call(), fixture, Answer the current question through the plain or the streamed route:…, test_a_custom_start_calls_no_model_and_stores_no_notes(), test_a_one_question_interview_completes_on_its_answer(), test_each_answer_moves_to_the_next_pasted_question(), test_the_last_answer_completes_with_a_closing(), test_the_transcript_of_a_finished_custom_interview_shows_every_pasted_question() (+1 more)

### Community 413 - "Learn: Format hint while answering (AF3a)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Format hint while answering (AF3a)

### Community 414 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.22
Nodes (8): Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy, Trade-offs & Rationale

### Community 415 - "interviews_agent_main.py"
Cohesion: 0.04
Nodes (82): AgentServer, AgentSession, AgentSessionUsage, attach_events(), on_close(), on_error(), on_participant_left(), spawn() (+74 more)

### Community 416 - "Learn: counting barge-in (a candidate cutting a question short)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: counting barge-in (a candidate cutting a question short)

### Community 417 - "LLMResult"
Cohesion: 0.03
Nodes (109): as_chain(), ChatChain, log_switch(), BaseChatModel, Logger, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, Ordered `(provider name, chat model)` pairs; the first is the primary., A bare chat model (tests, a single provider) is a chain of one. (+101 more)

### Community 418 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

### Community 419 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.17
Nodes (11): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+3 more)

### Community 420 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 421 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 422 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+4 more)

### Community 423 - ".stream"
Cohesion: 0.36
Nodes (3): ReasoningEffort, Reply, A text reply is streamed word by word; a FakeStream as scripted. An LLMError…

### Community 424 - "Learn: one room UI for Join now and Join live"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 425 - "Learn: feedback for custom interviews (C3)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: feedback for custom interviews (C3)

### Community 426 - "live_caller.py"
Cohesion: 0.38
Nodes (11): build_clips(), clock(), main(), part_a(), part_b(), part_c(), _pause(), _phrase() (+3 more)

### Community 427 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 428 - "Feature: U8b1 — Live token route"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+6 more)

### Community 429 - "uuid"
Cohesion: 0.05
Nodes (74): lifespan(), FastAPI, build_context_manager(), FeedbackScoreInputs, NamedTuple, A main-question write that carries the interview's own data: reference notes…, Plain values for the score call: the whole interview, read once the interview…, `prompts` maps a strategy name to a prompt version (the eval runner's --prompt,… (+66 more)

### Community 431 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.20
Nodes (9): Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 432 - "JobRole"
Cohesion: 0.04
Nodes (133): prompt_registry(), The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, The app's registry, loaded once per process., InterviewType, JobRole, Level, LevelGroup, MessageKind (+125 more)

### Community 433 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 434 - "Learn: the interviewer agent that runs a saved interview (U8b2a)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: the interviewer agent that runs a saved interview (U8b2a), Start the worker

### Community 435 - "Learn: Streaming and latency (Slice 4, SSE)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, Learn: Streaming and latency (Slice 4, SSE)

### Community 436 - "pagination.py"
Cohesion: 0.08
Nodes (29): Page, page_params(), BaseModel, Query, Offset pagination shared by every list endpoint, so clients see one query…, UsersController, get_controller(), get_service() (+21 more)

### Community 437 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 438 - "build_usage_report"
Cohesion: 0.35
Nodes (11): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums(), test_no_percentiles_without_llm_turns() (+3 more)

### Community 439 - "U2 (tenacity) vs. the U0 baseline"
Cohesion: 0.33
Nodes (5): An extra set of runs (not used for the verdict), Failures, Scores, Still to do, U2 (tenacity) vs. the U0 baseline

### Community 440 - "contextlib"
Cohesion: 0.13
Nodes (22): get_context_manager(), Decides what each LLM call sends: the one the app's lifespan built on its…, contextlib, contextvars, A Langfuse client stand-in for experiment runs: datasets, `run_experiment` and…, candidate_messages(), noted(), fixture (+14 more)

### Community 441 - "Learn: custom interviews in the backend (C1)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: custom interviews in the backend (C1)

### Community 442 - "Feature: AF1 — Question types and the planned mix"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Edge Cases, Feature: AF1 — Question types and the planned mix, Functional, Goal (+7 more)

### Community 443 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (16): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal (+8 more)

### Community 444 - "AF3 (format breakdown in feedback) vs. the AF0 bars and the baselines"
Cohesion: 0.20
Nodes (9): AF3 (format breakdown in feedback) vs. the AF0 bars and the baselines, Cost and time, Decision, Per type (agreement on required parts), Regression: AF0's 30 cases alone (`--cases af0`), Regression: feedback, Runs (the first attempt, 2026-12-16, is kept as history), The bars (44 cases, the worst of the repeats decides) (+1 more)

### Community 447 - "Implementation: U8c2 — Barge-in"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8c2 — Barge-in, Known Issues (+8 more)

### Community 448 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 449 - "format_parts_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 450 - "Learn: time-based interviews (T1)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: time-based interviews (T1)

### Community 451 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 453 - "CandidateProfile"
Cohesion: 0.11
Nodes (28): CandidateProfile, BaseModel, The candidate profile: what a résumé becomes, what is stored, and what the API…, The multipart upload: exactly one part, `file`. Extra form fields are refused., ResumeUploadIn, UUID, The user's stored profile for an interview prompt, read live (never copied onto…, ExpectedProfile (+20 more)

### Community 454 - "Learn: the Custom Interviewer page (C2)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 455 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+5 more)

### Community 456 - "_label_problems"
Cohesion: 0.67
Nodes (3): _label_problems(), Every expected and distractor note exists and is eligible for the case's role…, NotePools

### Community 458 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 459 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.25
Nodes (8): Baseline Failures, Baseline Failures, Known Issues, Test Results, Baseline Failures, Baseline Failures, result(), test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only()

### Community 460 - "fakes_chat.py"
Cohesion: 0.08
Nodes (34): anyio, google_api_core, langchain_core_output_parsers, langchain_core_outputs, operator, A LangChain chat model for tests (spec FR6): scripted replies or errors, every…, _message(), AIMessage (+26 more)

### Community 466 - "check_layers"
Cohesion: 0.12
Nodes (15): Testing Strategy, Blockers & Resolutions, Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+7 more)

### Community 467 - "Call"
Cohesion: 0.24
Nodes (6): RemoteParticipant, Call, listen(), Self, One interview: started through the API, joined as its owner, with a microphone…, Track

### Community 468 - "C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline"
Cohesion: 0.29
Nodes (6): C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline, Decision, Failures, Scores, The new cases, What this shows

### Community 470 - "Clip"
Cohesion: 0.22
Nodes (8): Clip, The PCM of an Aura `linear16` WAV. Parsed by hand: a streamed WAV may carry a…, read_wav(), parametrize, A WAV header the way a streamed response writes it (an unknown data length)…, test_read_wav_refuses_what_it_cannot_play(), test_read_wav_takes_the_audio_even_when_the_declared_length_is_wrong(), wav()

### Community 471 - "feedback_score_v3.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 472 - "feedback_write_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 474 - "AiSettings"
Cohesion: 0.08
Nodes (44): AiSettings, ProviderConfig, BaseModel, One listed provider, resolved from its vendor settings., App, database and auth settings. Every other group lives with its owner: the AI…, Settings, env_names(), The environment variable names a settings group reads: the field's alias, or… (+36 more)

### Community 480 - "rubric_version"
Cohesion: 0.04
Nodes (46): The rubric these threads are scored with, stored on the feedback row., rubric_version(), AF2 (rubric v2 and follow-up gaps per type) vs. the baselines, Case sets, Failures, How the runs were made, Per-call token change, Scores (+38 more)

### Community 481 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 482 - "AgentAudio"
Cohesion: 0.22
Nodes (3): AgentAudio, What the agent's audio track did: when it was loud and for how long. Pure, so…, test_agent_audio_counts_only_loud_frames()

### Community 484 - "question_count_for_minutes"
Cohesion: 0.27
Nodes (8): question_count_for_minutes(), Main questions that fit `minutes` at `rate` minutes each (a main question and…, Deviations from Plan, test_an_item_has_only_the_table_fields(), parametrize, test_count_has_a_floor_of_one(), test_count_is_capped_at_the_maximum(), test_default_rate_maps_minutes_to_main_questions()

### Community 486 - "Mic"
Cohesion: 0.38
Nodes (3): Mic, A microphone that never goes silent on the wire: waiting is done by feeding…, Feed silence until `done()` or `timeout` seconds; True when `done()` came first.

### Community 487 - "test_feedback_typed_context.py"
Cohesion: 0.41
Nodes (10): ThreadTurn, build(), AF2: a typed interview's score call sends feedback_score_v4 with the rubric of…, system_and_user(), test_a_mixed_interview_lists_all_five_types(), test_a_typed_behavioral_interview_sends_v4_with_only_the_behavioral_types(), test_a_typed_technical_interview_lists_only_concept_and_design(), test_an_untyped_interview_still_sends_v3_and_names_the_category() (+2 more)

### Community 488 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+2 more)

### Community 491 - "interviewer_v14.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 492 - "interviewer_v14_json.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 493 - "interviewer_v15.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 494 - "interviewer_v15_json.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 495 - "interviewer_v16.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 496 - "interviewer_v16_json.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 497 - "interviewer_v17.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 498 - "interviewer_v17_json.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 499 - "interviewer_v18.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 500 - "interviewer_v18_json.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 501 - "interviewer_v19.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 502 - "interviewer_v19_json.md"
Cohesion: 0.25
Nodes (7): Capabilities, Constraints, Input, Output, Question types, Role, Task

### Community 507 - "Feature: U8b2a — The agent runs a saved interview"
Cohesion: 0.15
Nodes (11): Blockers, Constraints, Defaults chosen without asking (overrule at review), Feature: U8b2a — The agent runs a saved interview, Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 509 - "test_evals.py"
Cohesion: 0.12
Nodes (35): cases_for_task(), load_cases(), Path, The cases a task runs. decide: the labelled ones. write: every case but the…, as_chat(), case(), console_number(), experiments() (+27 more)

### Community 516 - "sortable"
Cohesion: 0.40
Nodes (5): fixture, Five sessions stored directly (oldest first), with values that sort differently…, One interview of each status, started in this order: completed, then abandoned,…, sortable(), three_statuses()

### Community 520 - "interviews_live_turn_service.py"
Cohesion: 0.05
Nodes (48): anyio_to_thread, _ms(), Clock, Protocol, StrEnum, The live interviewer's rules, with no LiveKit in them (U8b2a): what to say on…, Done when the line has been played or interrupted. Raises when speech is not…, Milliseconds from `start` to `end` (seconds); None when either is unknown. (+40 more)

## Knowledge Gaps
- **2373 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+2368 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4656 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **66 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LLMError` connect `LLMError` to `FakeEmbedder`, `InterviewerInputs`, `User`, `Feature: U3b1 Interview calls on LangChain`, `typing`, `FakeStream`, `interviews_evals.py`, `errors.py`, `LLMResult`, `FakeChatModel`, `AnswerService`, `Implementation Plan: U3b1 Interview calls on LangChain`, `build_synthesizer`, `RetryPolicy`, `JobRole`, `RetrievalService`, `interviews_context.py`, `test_gateway.py`, `test_chat_contract.py`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `test_format_parts_evals.py`, `profile_extract.py`, `Implementation Plan: Langfuse Tracing`, `fakes_chat.py`, `FakeTranscriber`, `FakeProvider`, `Cuewise BE — Project Instructions`, `Completed Steps`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `Feature: Langfuse Tracing`, `GoogleEmbedder`, `InterviewQuestion`, `interviews_rag_evals.py`, `interviews_constants.py`, `Implementation Plan: U3c — Fallback chain, question bank removal, old LLM layer deleted`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Why does `Tracer` connect `Tracer` to `test_evals.py`, `FakeEmbedder`, `test_ranking_verdict.py`, `test_tracing.py`, `test_decide.py`, `interviews_live_turn_service.py`, `test_summary_evals.py`, `User`, `InterviewerInputs`, `interviews/conftest.py`, `build_tracer`, `typing`, `LLMError`, `5. What can go wrong`, `test_feedback_endpoint.py`, `test_live_turn_service.py`, `errors.py`, `AnswerService`, `LLMResult`, `FakeChatModel`, `interviews_evals.py`, `Feature: Langfuse experiments for the interviews evals`, `FakeLangfuse`, `RetryPolicy`, `uuid`, `interviews_context.py`, `RetrievalService`, `decision`, `Any`, `contextlib`, `profile_evals.py`, `test_chat_contract.py`, `test_feedback_turn.py`, `prompts_sync.py`, `test_write.py`, `test_generation_eval.py`, `test_format_parts_evals.py`, `interviews_format_parts_evals.py`, `test_feedback_evals.py`, `FakeProvider`, `test_prompt_store.py`, `build_chat_model`, `test_tracing_routes.py`, `InputCase`, `test_feedback_mark.py`, `test_retrieval_eval.py`, `InterviewQuestion`, `interviews_rag_evals.py`, `interviews_constants.py`, `test_prompt_sync.py`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Why does `InterviewsRepository` connect `InterviewQuestion` to `test_interview_report.py`, `interviews_live_turn_service.py`, `test_knowledge_postgres.py`, `User`, `InterviewerInputs`, `interviews/conftest.py`, `sqlalchemy`, `test_start_reference_notes.py`, `test_feedback_endpoint.py`, `test_live_turn_service.py`, `errors.py`, `AnswerService`, `interviews_feedback.py`, `auth_dependencies.py`, `test_speech.py`, `interviews_schema.py`, `test_follow_ups.py`, `.build`, `interviews_live_service.py`, `test_create_interview.py`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Are the 37 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `Implementation Steps`) actually correct?**
  _`FakeChatModel` has 37 INFERRED edges - model-reasoned connections that need verification._
- **Are the 59 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 59 INFERRED edges - model-reasoned connections that need verification._
- **Are the 112 inferred relationships involving `QuestionType` (e.g. with `FeedbackThread` and `StoredQuestion`) actually correct?**
  _`QuestionType` has 112 INFERRED edges - model-reasoned connections that need verification._
- **Are the 68 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 68 INFERRED edges - model-reasoned connections that need verification._
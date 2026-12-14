# Graph Report - cuewise-be  (2026-12-14)

## Corpus Check
- 749 files · ~825,998 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 14 file(s) not represented in the graph (top: .jsonl 5, (none) 4, .example 1)

## Summary
- 10688 nodes · 29200 edges · 477 communities (411 shown, 66 thin omitted)
- Extraction: 79% EXTRACTED · 21% INFERRED · 0% AMBIGUOUS · INFERRED: 6098 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `39c09046`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- LLMServerError
- test_generation_arms.py
- test_interview_report.py
- test_ranking_verdict.py
- Implementation Steps
- Tracer
- interviews_job_url_service.py
- errors.py
- test_summary_evals.py
- interviews_shared_dependencies.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- RetrievalService
- test_deepgram.py
- main.py
- Implementation: Layered Modules (route -> controller -> service -> repository)
- test_safe_fetch.py
- TurnContext
- pytest
- cuewise-be
- profile_dependencies.py
- test_env_startup.py
- test_feedback_endpoint.py
- interviews_answer_controller.py
- decode_token
- interviews_evals.py
- InterviewSession
- interviews_route.py
- FakeChatModel
- Implementation: U8c3 — Fallback to the old voice flow
- test_format_parts_evals.py
- test_profile_eval_metrics.py
- Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- test_live_turn_service.py
- interviews/conftest.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- run_scenario
- Blind ranking
- test_speech.py
- test_transcribe.py
- test_config.py
- Implementation Plan: U8c1 — Turn-taking and timing
- ReadableRenderer
- load_grouped_setups
- QuestionTurn
- test_guards.py
- FormatPart
- test_start_llm.py
- test_job_url.py
- Feature: Résumé-aware interview (Slice 8d)
- interviews_report.py
- interviews_live_summary.py
- read_rankings
- interviews_live_turn_service.py
- test_chat_factory.py
- Rules
- prompts_sync.py
- .insert_feedback
- FakeEmbedder
- test_feedback_turn.py
- test_profile_routes.py
- interviews_rag_evals.py
- test_live_summary.py
- User
- test_job_url_utils.py
- interview_report.py
- test_chat_contract.py
- test_live_token.py
- Implementation Plan: Role-Based Access Control (single JWT)
- Implementation: Résumé upload and candidate profile (Slice 8c)
- interviews_format_parts_evals.py
- Grader
- ErrorResponse
- LLMResult
- test_stream_answer.py
- FakeProvider
- Slices in detail
- topic_order_verdicts
- test_follow_ups.py
- .record_turn
- ContextManager
- test_agent_call.py
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- test_prompt_store.py
- interview
- Cuewise BE — Project Instructions
- test_settings_base.py
- Langfuse Observability
- test_stream_turn.py
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- load_registry
- InterviewCall
- check_prompts
- interviews_format_parts_context.py
- profile_service.py
- Interviewer
- QuestionType
- test_create_interview.py
- Implementation: Follow-up Questions (decide / write split)
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- FakeLangfuse
- test_answer_stream.py
- Learn: marking format parts (AF0 spike)
- Langfuse
- Implementation: Live call in the interview room's UI
- merge_note_rankings
- Implementation: U5d — Focus the questions
- The fundamentals
- Langfuse Implementation Notes
- test_reply_contract.py
- run_cases
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- AnswerService
- FeedbackSettings
- interviews_report_render.py
- Implementation: AI module restructure
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Implementation: C2 — Custom Interviewer page
- interviews_context.py
- Judge Calibration
- Any
- profile_reply.py
- Blind ranking
- get_logger
- Prompt Engineering
- test_live_caller.py
- Langfuse Implementation Notes
- interviews_knowledge_utils.py
- test_knowledge_ingest_cli.py
- Feature: Context Management for the Interview LLM Calls
- Implementation: T1 — Time-based interviews
- Langfuse v4 project migration
- Judge Calibration
- Web
- run_rag_task
- Prompt Engineering
- test_write.py
- Implementation: U3b2 — Retrieval on LangChain
- Implementation: Agentic Workflow v2
- Implementation: U8a — LiveKit spike
- test_start_reference_notes.py
- test_feedback_evals.py
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- .routes
- interviews_job_url_utils.py
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- Implementation Plan: U8c3 — Fallback to the old voice flow
- Feature: U8c3 — Fallback to the old voice flow
- Implementation Plan: U8f — Live call screen
- Implementation: Split interviews_dependencies.py by responsibility
- Implementation: LLM as the Interviewer (it asks the questions)
- exception_handlers.py
- test_custom_interview.py
- prompt_template
- split_wait_phrase
- Feature: Follow-up Questions (decide / write split)
- Implementation: U2 — One tenacity retry policy for the AI call layer
- FakeSpeaker
- Blind ranking
- scrub_contacts
- Feature: U1 structlog (structured JSON logs)
- live_caller.py
- U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline
- Any
- Feature: AF0 — Spike: marking format parts
- tracing_tracer.py
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: U8c1 — Turn-taking and timing
- test_prompt_sync.py
- to_llm_error
- test_turn_budget.py
- Platform and DevOps practice
- Implementation: AF0 — Spike: marking format parts
- Implementation: Context Management for the Interview LLM Calls
- test_transcript.py
- users_utils.py
- Implementation Plan: Live call in the interview room's UI
- Feature: U8c2 — Barge-in
- feedback_dataset_items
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
- RateLimiter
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
- Implementation Plan: U8b2b — Repeat, finish on feedback, measure
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Call
- Feature: Live call in the interview room's UI
- Feature: U5n — Make the notes help
- PromptRegistry
- note_parsing.py
- Feature: AI module restructure (`app/ai/` by capability)
- test_layers.py
- Feature: Job URL (Slice 8b)
- turn
- Implementation Plan: C1 — Custom interviews in the backend
- Deadline
- Feature: C1 — Custom interviews in the backend
- Feature: C2 — Custom Interviewer page
- feedback_score_v1.md
- tests/conftest.py
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- Implementation: U1 structlog (structured JSON logs)
- Feature: T1 — Time-based interviews
- test_decide.py
- Implementation: Start an Interview (backend)
- test_ai_config.py
- Learn: Agentic workflow patterns (reflection, tool use, bounded autonomy)
- Implementation Plan: Agentic Workflow v2
- interviewer_v2.md
- interviewer_v3.md
- Blind ranking
- Langfuse Observability
- interviewer_v4.md
- test_tracing_routes.py
- interviewer_v5.md
- interviews_constants.py
- profile_route.py
- Implementation Plan: U4 Prompt Registry
- Implementation: Prompt Registry
- RecordingClient
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- Feature: U8c1 — Turn-taking and timing
- Implementation: U3b1 Interview calls on LangChain
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- FakeSynthesizer
- interviewer_v7_json.md
- TracerHandle
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- follow_up
- Feature: U5d — Focus the questions
- Implementation: Settings refactor (grouped, owned by their users)
- Implementation: Three New Interview Roles (designer, qa, devops)
- job_description_summary_v1.md
- job_description_summary_v2.md
- test_generation_eval.py
- Feature: Langfuse experiments for the interviews evals
- Feature: LLM as the Interviewer (it asks the questions)
- audio_container
- InvalidReplyError
- Setup complete-behavioral-junior+resume
- test_start_with_profile.py
- Setup long-job-description-frontend-junior
- Implementation: C1 — Custom interviews in the backend
- Implementation Plan: LLM as the Interviewer (it asks the questions)
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- test_retry_budget.py
- Implementation Plan: Job URL (Slice 8b)
- total
- Setup neither-devops-mid
- Setup notes-designer-mid
- Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted
- LLMError
- AgentAudio
- How to evaluate an AI feature: from the command to the fix
- Learn: the interviewer agent that runs a saved interview (U8b2a)
- Learn: the fallback to the old voice flow (U8c3)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Implementation Plan: Three New Interview Roles (designer, qa, devops)
- Setup strong-backend-mid
- typing
- Implementation Plan: T1 — Time-based interviews
- Mic
- Clip
- Interview Modes Roadmap (Cuewise)
- Implementation Plan: U8b1 — Live token route
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- Langfuse
- interviewer_v10.md
- interviewer_v9.md
- Implementation: U8c2 — Barge-in
- Learn: Turn-taking and timing in a live voice interview (U8c1)
- test_get_interview.py
- test_answer_llm.py
- U5n: notes per input case vs the notes-on baseline
- ._provider_call
- Learn: the live call screen (U8f)
- hint_for
- bind_log_context
- U5d: topic order per input case vs U5n's shipped prompts
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- test_turn_unavailable.py
- Learnings: U5d — Focus the questions
- Feature: U8b2a — The agent runs a saved interview
- InterviewType
- KnowledgeRepository
- SafeFetcher
- build_live_stt
- Implementation: C3 — Feedback on custom interviews
- Implementation Plan: AF0 — Spike: marking format parts
- U0 baselines
- test_answer_interview.py
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)
- Feature: C3 — Feedback on custom interviews
- interviewer_v13_json.md
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- Learn: custom interviews in the backend (C1)
- test_log_context.py
- Implementation: U8b2b — Repeat, finish on feedback, measure
- test_answer_with_profile.py
- types.py
- interviews_agent_main.py
- Role
- llm_chat.py
- InterviewQuestion
- _print_group_verdicts
- check_feedback
- Implementation Plan: AI module restructure (`app/ai/` by capability)
- Learnings: U5n — Make the notes help
- ._generate
- Learn: one room UI for Join now and Join live
- FeedbackCaseResult
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- Learn: Context management (what to send, and what it costs)
- url
- test_context.py
- quote_problem
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- AI Engineering Upgrade Path (Cuewise)
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Learn: Adding interview roles (designer, qa, devops)
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- Implementation Plan: Interview Feedback and Scoring (Slice 6)
- Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)
- Langfuse CI/CD
- test_context_controller.py
- _Stt
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- Learn: time-based interviews (T1)
- livekit_protocol_room
- Implementation Plan: U8a — LiveKit spike
- Implementation Plan: C3 — Feedback on custom interviews
- format_parts_v1.md
- Learn: A prompt registry with Langfuse Prompt Management (U4)
- Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)
- Learn: Résumé upload and the candidate profile (Slice 8c)
- profile_extract_v1.md
- Learn: Layered architecture (route -> controller -> service -> repository)
- Learn: repeating a question, ending on the feedback page, and measuring a live call (U8b2b)
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- Langfuse CI/CD
- Implementation Plan: Interview History List (backend)
- Slice 8: Embeddings and RAG (split into 8a to 8e)
- LLMTimeoutError
- U3c (provider chain, question bank removed, old layer deleted) vs. the baseline
- test_user_ids.py
- TurnTakingCounts
- test_job_description_summary.py
- Clock
- Learn: feedback for custom interviews (C3)
- test_a_badly_labelled_case_is_rejected
- C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline
- Learn: counting barge-in (a candidate cutting a question short)
- feedback_score_v3.md
- feedback_write_v2.md
- test_me.py
- Feature: Settings refactor (grouped, owned by their users)
- CandidateProfile
- test_answer_guards.py
- lf

## God Nodes (most connected - your core abstractions)
1. `FakeChatModel` - 200 edges
2. `Tracer` - 197 edges
3. `FakeProvider` - 149 edges
4. `LLMError` - 147 edges
5. `User` - 146 edges
6. `JobRole` - 143 edges
7. `LLMResult` - 132 edges
8. `Level` - 122 edges
9. `InterviewQuestion` - 108 edges
10. `LLMServerError` - 106 edges

## Surprising Connections (you probably didn't know these)
- `Edge Cases` --references--> `get_chat_model()`  [INFERRED]
  docs/features/ai-module-restructure/spec.md → app/ai/ai_dependencies.py
- `Acceptance Criteria` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py
- `Functional` --references--> `Embedder`  [INFERRED]
  docs/features/knowledge-base-rag/spec.md → app/ai/embeddings/embeddings_contract.py
- `Affected Files & Patterns` --references--> `build_embedder()`  [INFERRED]
  docs/features/ai-module-restructure/plan.md → app/ai/embeddings/embeddings_factory.py
- `Skills Consulted During Implementation` --references--> `GoogleEmbedder`  [INFERRED]
  docs/features/u3b2-retrieval/task.md → app/ai/embeddings/embeddings_google.py

## Import Cycles
- None detected.

## Communities (477 total, 66 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.08
Nodes (44): ChatGoogleGenerativeAI, Spike results (step 1, `tests/core/ai/test_langchain_behaviour.py`), GenerateContentResponse, google_ai_generativelanguage_v1beta_types, Any, chunks(), chunks(), _Flaky (+36 more)

### Community 1 - "LLMServerError"
Cohesion: 0.06
Nodes (76): anyio, anyio_lowlevel, Any, LLMRateLimitError, LLMRequestError, LLMServerError, The LLM contract every feature codes against: message/result types and typed…, 5xx or a dropped connection: the provider's side failed. (+68 more)

### Community 2 - "test_generation_arms.py"
Cohesion: 0.10
Nodes (51): parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, ProviderChatModel, `route` is one provider, or a function from the call's system prompt to the…, AlignedEmbedder, backend_notes(), notes_of(), fixture (+43 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.09
Nodes (69): log_retrieval(), log_turn_summary(), Why the turn ended as it did: the only place an overridden follow-up or a…, Which reference notes an interview got at start: mode, count, scores, how many…, analysis(), answer(), emit_answer_turn(), emit_call() (+61 more)

### Community 4 - "test_ranking_verdict.py"
Cohesion: 0.15
Nodes (32): _check_verdict(), _group_verdict(), group_verdicts(), GroupVariety, GroupVerdict, ranking_verdict(), Do the notes help? Shown only when the notes arm (C) was ranked first in…, A group's topic variety: per arm, the mean over its setups of the distinct… (+24 more)

### Community 5 - "Implementation Steps"
Cohesion: 0.05
Nodes (61): get_synthesizer(), get_transcriber(), Request dependencies for the AI services every feature shares, built once at…, Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when no Deepgram key is configured…, Protocol, The speech-to-text contract features code against, separate from the text-only…, Transcriber (+53 more)

### Community 6 - "Tracer"
Cohesion: 0.03
Nodes (59): build_tracer(), Send what is still buffered, then stop the background exporter. Called once at…, On only when both keys are set. `environment` labels every trace: the caller…, Tracer, ChatModel, contextvars, Ready to Implement, Baseline Failures (+51 more)

### Community 7 - "interviews_job_url_service.py"
Cohesion: 0.11
Nodes (34): JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError, JobTextFormat, Which clipboard copy the client sent: the HTML one when the browser has it (its… (+26 more)

### Community 8 - "errors.py"
Cohesion: 0.11
Nodes (36): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+28 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.08
Nodes (51): What produced a run, as the strings Langfuse stores: the run explains itself…, run_metadata(), Check, check_summary(), _dataset_items(), _has_fact(), load_summary_cases(), _print_case() (+43 more)

### Community 10 - "interviews_shared_dependencies.py"
Cohesion: 0.05
Nodes (63): get_tracer(), Built once at startup (app lifespan); a disabled tracer when the lifespan…, get_db(), get_answer_controller(), get_answer_service(), ChatModel, Depends, get_feedback_limiter() (+55 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.10
Nodes (38): answered(), history(), ids_of(), fixture, parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Five sessions stored directly (oldest first), with values that sort differently…, Start `n` interviews in a row; returns their ids newest first (each start… (+30 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "RetrievalService"
Cohesion: 0.04
Nodes (69): InputCase, Why an interview has no reference notes at all (logged as…, What an interview gives retrieval to rank with (U5n): a job description, a…, RetrievalSkip, _eligible(), EligibleChunk, NamedTuple, Active chunks scoped to this role (or every role) and this level. Role and… (+61 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.11
Nodes (39): anyio_backend(), audio(), listen_body(), make_synthesizer(), _make(), make_transcriber(), _make(), handler() (+31 more)

### Community 16 - "main.py"
Cohesion: 0.04
Nodes (77): AiSettings, ProviderConfig, BaseModel, Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, One listed provider, resolved from its vendor settings., SpeechSettings (+69 more)

### Community 17 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.17
Nodes (11): Baseline Failures, Changes Made, Implementation: Layered Modules (route -> controller -> service -> repository), Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.13
Nodes (42): FetchedPage, Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request (+34 more)

### Community 19 - "TurnContext"
Cohesion: 0.09
Nodes (30): QuestionNotCurrentError, log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, AnswerController, UUID, The checks and reads before the stream opens (sync DB work: the route runs it…, AnswerIn, AnswerOut (+22 more)

### Community 20 - "pytest"
Cohesion: 0.05
Nodes (63): _google_chat_model(), BaseChatModel, Attempted, What one call returned, plus how many attempts and how long it took (for the…, _DeepgramAdapter, T, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer() (+55 more)

### Community 26 - "profile_dependencies.py"
Cohesion: 0.08
Nodes (26): _out(), ProfileController, The signed-in user's résumé profile: request -> ProfileService, stored row ->…, get_profile_controller(), get_profile_now(), get_profile_service(), ChatModel, datetime (+18 more)

### Community 27 - "test_env_startup.py"
Cohesion: 0.11
Nodes (19): fastapi_testclient, in_temp_dir(), fixture, MonkeyPatch, parametrize, Path, Server startup refuses an unknown or misspelled key in `.env`, naming it (spec…, The lifespan reads `.env` from the current directory; CI has none, so each test… (+11 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.16
Nodes (37): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, InterviewFeedback, The end-of-interview feedback: at most one per interview (the unique session_id…, assert_no_pasted_text(), custom_interview(), post(), POST and GET /api/v1/interviews/{id}/feedback: the end-to-end seam for the… (+29 more)

### Community 29 - "interviews_answer_controller.py"
Cohesion: 0.07
Nodes (44): current_request_id(), The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent, answer_out(), _error_event(), _event(), _frame(), AnswerEvent (+36 more)

### Community 30 - "decode_token"
Cohesion: 0.08
Nodes (40): InvalidCredentialsError, TokenExpiredError, TokenInvalidError, TokenMissingError, UnauthorizedError, create_token(), decode_token(), Any (+32 more)

### Community 31 - "interviews_evals.py"
Cohesion: 0.06
Nodes (83): anyio_from_thread, Run `task` once per item as one Langfuse experiment run (a dataset run the UI…, _action_and_gap(), _add_usage(), _case_inputs(), CaseResult, Check, check_decision() (+75 more)

### Community 32 - "InterviewSession"
Cohesion: 0.07
Nodes (27): InterviewSession, _history_filter(), _history_order(), InterviewsRepository, Any, datetime, UUID, Reload rows a commit expired, so reading their fields later needs no database… (+19 more)

### Community 33 - "interviews_route.py"
Cohesion: 0.10
Nodes (49): alias, AnswerControllerDep, Permission, StrEnum, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), answer_question(), answer_question_stream() (+41 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.04
Nodes (124): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), fill_summaries(), main(), ChatModel, Path, The postings with a summary added where there was none, and one message per… (+116 more)

### Community 35 - "Implementation: U8c3 — Fallback to the old voice flow"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8c3 — Fallback to the old voice flow, Known Issues, Links (+7 more)

### Community 36 - "test_format_parts_evals.py"
Cohesion: 0.12
Nodes (40): Branch, CaseKind, load_format_parts_cases(), pick_branch(), Path, StrEnum, The rule on the cautious number: each metric is the worst of the repeats,…, RepeatSummary (+32 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.08
Nodes (52): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+44 more)

### Community 38 - "Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.18
Nodes (10): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 39 - "test_live_turn_service.py"
Cohesion: 0.15
Nodes (33): Acknowledge, CallRefused, The agent can't run this room. `reason`: `bad_room`, `not_found` or…, Spoken at once when an answer is submitted; never saved., candidate_rows(), finish_interview(), opened(), position() (+25 more)

### Community 40 - "interviews/conftest.py"
Cohesion: 0.03
Nodes (83): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_agent_dispatcher(), get_room_token_issuer(), Request, Built once at startup (app lifespan); None when LiveKit is not configured or…, Built once at startup (app lifespan); None when LiveKit is not configured or…, AgentDispatcher (+75 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "run_scenario"
Cohesion: 0.20
Nodes (8): run_scenario(), _Agent, _Mic, Stands in for the microphone: nothing is played or waited for, only counted., Speaks (is loud) once the mic has said `after` clips., test_an_agent_that_never_answers_has_no_delay(), test_an_agent_that_speaks_during_the_pause_is_early(), test_an_agent_that_waits_for_the_last_words_is_not_early()

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "test_speech.py"
Cohesion: 0.09
Nodes (24): 5. What can go wrong, test_a_transcription_fills_every_result_field(), test_a_vendor_failure_is_an_llm_error_with_its_attempts(), answered(), assert_hidden(), code(), fixture, GET /interviews/{id}/questions/{qid}/speech and /messages/{mid}/speech: the… (+16 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.08
Nodes (21): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, attempt(), code(), fixture, parametrize (+13 more)

### Community 47 - "test_config.py"
Cohesion: 0.14
Nodes (20): Tests removed or moved in Step 10 (AC10), Baseline Failures, Baseline Failures, subprocess, sys, _example_keys(), Core settings: app, database and auth only. The AI groups are tested in…, _settings() (+12 more)

### Community 48 - "Implementation Plan: U8c1 — Turn-taking and timing"
Cohesion: 0.09
Nodes (19): Clock, Protocol, Done when the line has been played or interrupted. Raises when speech is not…, Stop the line playing now and any queued behind it. True when a line was…, Room, Speaker, Approaches Considered, Blockers & Resolutions (+11 more)

### Community 49 - "ReadableRenderer"
Cohesion: 0.11
Nodes (19): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+11 more)

### Community 50 - "load_grouped_setups"
Cohesion: 0.10
Nodes (20): load_grouped_setups(), The U5n set, sorted by id: the shared and U5a setups (with a job description,…, A U5n setup that can't be built; the message starts with the setup id., SetupError, Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: U5d — Focus the questions (+12 more)

### Community 51 - "QuestionTurn"
Cohesion: 0.08
Nodes (66): interviewer_input_messages(), interviewer_values(), job_description_block(), NamedTuple, QuestionTurn, One answered question as the interviewer LLM sees it (reactions are app copy,…, The values of the full_history prompt's `{{placeholders}}`. Only trusted…, Untrusted text, fenced as data. Tags inside it are neutralised so it can't… (+58 more)

### Community 52 - "test_guards.py"
Cohesion: 0.13
Nodes (20): CurrentUserDep, admin_role(), _assert_401(), authenticated(), parametrize, read_and_read_self(), test_bad_tokens_are_token_invalid(), test_expired_token_is_token_expired() (+12 more)

### Community 53 - "FormatPart"
Cohesion: 0.14
Nodes (30): FormatPartsOutcome, NamedTuple, What one marking call gave: the checked result (None when no attempt gave a…, FormatPartsResult, PartMark, NamedTuple, The check on the format-parts call's reply (AF0): which parts of the question…, ModelFormatParts (+22 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.17
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.15
Nodes (36): 5. What can go wrong, fail(), error(), import_url(), _post(), long_posting(), page(), paste() (+28 more)

### Community 56 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.05
Nodes (37): _formatter(), _json(), _json_renderer(), Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases (+29 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.08
Nodes (57): group_requests(), The events of each request, oldest request first (the id is on every line of…, analyze_interview(), analyze_rollup(), _answer_growth(), _avg(), Bundle, _call_table() (+49 more)

### Community 58 - "interviews_live_summary.py"
Cohesion: 0.15
Nodes (19): _counts(), _left_out_reason(), lines_since(), LiveSummary, LiveUsage, main(), _models(), _ms() (+11 more)

### Community 59 - "read_rankings"
Cohesion: 0.17
Nodes (18): Exception, _ranking(), _rating(), Every setup of the key must have one complete ranking; anything else, and any…, `fit relevance variety specificity`, whole numbers 1 to 5; relevance may be `-`…, The grading file can't be read; the message starts with the line and gives the…, read_rankings(), SheetError (+10 more)

### Community 60 - "interviews_live_turn_service.py"
Cohesion: 0.05
Nodes (50): anyio_to_thread, _ms(), StrEnum, VoiceEvent, The live interviewer's rules, with no LiveKit in them (U8b2a): what to say on…, One line per submitted turn: numbers (ms), flags and codes, never what was…, Milliseconds from `start` to `end` (seconds); None when either is unknown., _State (+42 more)

### Community 61 - "test_chat_factory.py"
Cohesion: 0.12
Nodes (21): Path, Build every group from the environment and `env_file` (`None`: the environment…, langchain_google_genai, os, fixture, `AiSettings` built from the env vars given, on top of a valid default provider;…, settings_with(), _settings() (+13 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.10
Nodes (26): PromptEntry, check(), promote(), push(), Any, Exception, NamedTuple, Protocol (+18 more)

### Community 65 - "FakeEmbedder"
Cohesion: 0.10
Nodes (50): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, FakeEmbedder, NamedTuple, Deterministic vectors (seeded by each text), or scripted ones per text so a…, competencies() (+42 more)

### Community 66 - "test_feedback_turn.py"
Cohesion: 0.03
Nodes (138): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, assess_evidence(), _check_lengths(), compute_overall() (+130 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (34): 5. What can go wrong, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-…, stored() (+26 more)

### Community 68 - "interviews_rag_evals.py"
Cohesion: 0.03
Nodes (195): notes_fingerprint(), A short id for the ingested notes: changes when any note changes, not when the…, JobRole, Level, Each active note's roles and levels, by note key: who can be given it (the eval…, FeedbackEvalSetup, profile_only_mention_share(), ArmInterview (+187 more)

### Community 69 - "test_live_summary.py"
Cohesion: 0.20
Nodes (27): Plain text, like U8a's summary: one `p50 / p90` row per stage, so the two runs…, render(), Stat, 5. What can go wrong, log_line(), The live run summary (U8b2b Step 5). Seam: `summarize_live(events)` over parsed…, One answer turn with every stage field; each stage is 100 ms unless overridden., summary() (+19 more)

### Community 70 - "User"
Cohesion: 0.04
Nodes (87): ForbiddenError, RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., hash_password(), verify_password(), permissions_for(), The only reader of ROLE_PERMISSIONS, so a DB-backed lookup can replace it later., Role (+79 more)

### Community 71 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (41): extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, How many different job-ad terms the text contains; repeats count once., At most `limit` characters, cut at the last whitespace so no word is split;… (+33 more)

### Community 72 - "interview_report.py"
Cohesion: 0.16
Nodes (18): html_target(), main(), Path, UUID, Print the cost, effectiveness and efficiency of the interviewer. Numbers and…, A path ending in .html is the file; anything else is a folder, and the file is…, The rotated log first, so the lines stay in time order., read_log_lines() (+10 more)

### Community 73 - "test_chat_contract.py"
Cohesion: 0.07
Nodes (57): Build, 5. What can go wrong, 6. Try it yourself, FakeStreamReply, StreamOutcome, _collect(), _fake_stream(), _gemini() (+49 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.08
Nodes (25): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+17 more)

### Community 75 - "Implementation Plan: Role-Based Access Control (single JWT)"
Cohesion: 0.22
Nodes (8): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Role-Based Access Control (single JWT), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Trade-offs & Rationale

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "interviews_format_parts_evals.py"
Cohesion: 0.13
Nodes (28): CaseRun, _dataset_item(), format_parts_run_scores(), format_parts_scores_for(), FormatPartsCase, _passed(), verdict(), _print_case() (+20 more)

### Community 78 - "Grader"
Cohesion: 0.13
Nodes (26): feedback_scores_for(), feedback_trace_output(), What came out next to what was wanted: the verdict, the overall against its…, (name, value, comment) per check, plus `valid_reply` and `case_passed`. An…, case(), Grader, A fake provider: scores every criterion `value`, quoting the start of each…, _result() (+18 more)

### Community 79 - "ErrorResponse"
Cohesion: 0.03
Nodes (60): ErrorResponse, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied, Ready to Implement (+52 more)

### Community 80 - "LLMResult"
Cohesion: 0.04
Nodes (82): LLMResult, ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., The app's logging: structlog on top of the standard library's `logging`. Every…, Makes `fields` (at least `request_id`) part of every log line inside the block., request_log_context(), decide() (+74 more)

### Community 81 - "test_stream_answer.py"
Cohesion: 0.11
Nodes (23): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+15 more)

### Community 82 - "FakeProvider"
Cohesion: 0.06
Nodes (107): load_cases(), pause_for(), Path, Seconds to wait between cases: what `--pause-seconds` asked for, else the…, Reply, FakeProvider, as_chat(), console_number() (+99 more)

### Community 83 - "Slices in detail"
Cohesion: 0.18
Nodes (11): Slice 10: Provider fallback chain, Slice 1: Answer → reply (no streaming), Slice 2: Prompts as data + injection safety, Slice 3: Structured follow-up decisions, Slice 4: SSE streaming, Slice 5: Evals (the habit, made repeatable), Slice 7: Eval maturity (trust the judge, catch regressions), Slice 9: Tool use and agents (+3 more)

### Community 84 - "topic_order_verdicts"
Cohesion: 0.21
Nodes (16): U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), parametrize, ranked(), U5d: which input cases keep the topic-order prompt, from the blind ranking of…, group -> (setups O is first in, setups S is first in); returns (firsts, groups)., test_a_resume_case_that_is_behind_blocks_the_shared_prompt_even_if_the_pool_is_won(), test_a_tie_or_a_loss_keeps_the_shipped_prompt() (+8 more)

### Community 85 - "test_follow_ups.py"
Cohesion: 0.25
Nodes (17): answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows(), run_to_end(), summaries(), test_a_failed_follow_up_write_ends_the_turn_and_saves_nothing() (+9 more)

### Community 86 - ".record_turn"
Cohesion: 0.05
Nodes (41): ErrorBody, BaseModel, Save one whole turn in one commit: advance the session, the answer, the…, Deviations from Plan, Affected Files & Patterns, Affected Files & Patterns, Deviations Found During Implementation, Implementation Plan: SSE Streaming of the Interview Turn (Slice 4) (+33 more)

### Community 87 - "ContextManager"
Cohesion: 0.04
Nodes (110): ContextManager, ContextReport, estimate_tokens(), _log(), Any, Protocol, Context management: the one place that decides what each LLM call sends. The…, How many oldest entries may be dropped; everything else is required. (+102 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.05
Nodes (90): 5. What can go wrong, 5. What can go wrong, 7. What surprised me, FakeRoom, FakeSleep, A `sleep` that only returns when the test advances time past its deadline., Let every ready task run (a few loop turns), so a test sees the effect of the…, settle() (+82 more)

### Community 89 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+6 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.14
Nodes (31): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+23 more)

### Community 91 - "interview"
Cohesion: 0.18
Nodes (24): 5. What can go wrong, 8. Check your understanding, happy(), interview(), Insert a stored interview: one main question per answer, optional follow-ups…, score_json(), stored_scores_json(), test_a_failing_write_call_falls_back_to_the_template_and_keeps_the_scores() (+16 more)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 93 - "test_settings_base.py"
Cohesion: 0.06
Nodes (58): LangfuseSettings, PromptsSettings, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off., check_env_file(), env_names(), load_subgroups(), Any (+50 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "test_stream_turn.py"
Cohesion: 0.15
Nodes (34): Settled, What a streamed answer turn is doing, sent as `status` events so the candidate…, TurnPhase, FakeStream, NamedTuple, A scripted streamed reply: these chunks (each after `delay` seconds), then…, collect(), collect_failed() (+26 more)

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
Cohesion: 0.06
Nodes (51): InterviewCall, The opening line, then the question as saved. Both can be spoken over; only…, A final transcript of the candidate's speech (`speech_ended_at`: when it ended,…, While the candidate is speaking the timer waits, so a long answer is never cut…, Numbers for the call's usage line, never what was said: wait phrases heard,…, The candidate left: gathered speech is dropped; a turn already submitted is…, A turn already submitted is given `turn_drain_seconds` to finish saving before…, Speech (STT or TTS) stopped working. (+43 more)

### Community 100 - "check_prompts"
Cohesion: 0.15
Nodes (27): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 4. How it works (+19 more)

### Community 101 - "interviews_format_parts_context.py"
Cohesion: 0.15
Nodes (17): build_format_parts_context(), FormatParts, FormatPartsInputs, NamedTuple, What the format-parts call (AF0) sends: the marking prompt as the system…, PartSpec, NamedTuple, Answer formats: the question types and the parts each type's answer is expected… (+9 more)

### Community 102 - "profile_service.py"
Cohesion: 0.06
Nodes (87): Limits, thresholds and messages of the résumé upload (resume-upload spec)., The résumé upload, in separate steps: read -> scrub -> extract (LLM) -> parse…, _content(), _escape(), _fill(), Image, make_docx(), make_pdf() (+79 more)

### Community 103 - "Interviewer"
Cohesion: 0.13
Nodes (20): Interviewer, fail_undecided(), The decide call gave no usable decision: the turn ends here, before a write…, ChatModel, UUID, The same turn as `answer_turn` (same decide, limits and fallbacks), telling the…, The interview's first question; raises `InterviewerFailedError` when none could…, ChatModel (+12 more)

### Community 104 - "QuestionType"
Cohesion: 0.36
Nodes (18): parse_format_parts_reply(), QuestionType, 5. What can go wrong, mark_of(), parametrize, reply(), story_reply(), test_a_car_story_with_situation_and_task_folded_together_has_context_present() (+10 more)

### Community 105 - "test_create_interview.py"
Cohesion: 0.16
Nodes (21): 5. What can go wrong, parametrize, _question_count(), _questions(), _sessions(), test_a_new_role_is_returned_by_get_and_list(), test_a_new_role_starts_a_technical_interview(), test_different_users_each_keep_their_own_in_progress_session() (+13 more)

### Community 106 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.11
Nodes (27): Call, _int(), _json_event(), LogEvent, parse_log(), NamedTuple, Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).… (+19 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "FakeLangfuse"
Cohesion: 0.05
Nodes (38): Plan Review, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+30 more)

### Community 111 - "test_answer_stream.py"
Cohesion: 0.09
Nodes (17): assert_one_terminal(), follow_up_json(), message_count(), fixture, parametrize, POST /interviews/{id}/messages/stream: one answer turn as Server-Sent Events…, An owner with a started 3-question behavioral interview: (owner, session_id,…, started() (+9 more)

### Community 112 - "Learn: marking format parts (AF0 spike)"
Cohesion: 0.11
Nodes (17): AF0: can the model mark format parts? Results, Cost, Results per repeat, Setup, The stop rule, What it means for AF3, What was not done, Where the model and the labels disagree (+9 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Implementation: Live call in the interview room's UI"
Cohesion: 0.11
Nodes (18): Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Live call in the interview room's UI (+10 more)

### Community 115 - "merge_note_rankings"
Cohesion: 0.07
Nodes (40): merge_note_rankings(), The quota merge: job-description notes first, then at most `profile_slots`…, Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview (+32 more)

### Community 116 - "Implementation: U5d — Focus the questions"
Cohesion: 0.10
Nodes (20): 4 (done) → waiting for the maintainer, Baseline Failures, Check results, Current Step, Debug Log, Implementation: U5d — Focus the questions, Known Issues, Links (+12 more)

### Community 117 - "The fundamentals"
Cohesion: 0.08
Nodes (25): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+17 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "test_reply_contract.py"
Cohesion: 0.26
Nodes (19): parse(), parametrize, reply(), test_a_bad_note_is_dropped_but_the_question_is_kept(), test_a_field_other_than_question_category_and_note_is_still_rejected(), test_a_follow_up_still_asks_one_question_only(), test_a_follow_up_that_repeats_an_earlier_follow_up_is_rejected(), test_a_question_already_asked_is_rejected_ignoring_case_and_spacing() (+11 more)

### Community 120 - "run_cases"
Cohesion: 0.06
Nodes (59): _evaluation(), final_line(), git_commit(), pacer(), wait(), Any, CompletedProcess, Score (+51 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.15
Nodes (27): embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small…, 15 cases with the kinds the label rules require: most expect API design first;… (+19 more)

### Community 124 - "AnswerService"
Cohesion: 0.10
Nodes (42): ActionKnown, Delta, PhaseChanged, NamedTuple, The turn's final action, sent only once nothing can change it (a follow-up only…, The next chunk of the question being written (shown as it arrives)., The question text streamed so far is taken back: that draft failed, another one…, Reset (+34 more)

### Community 125 - "FeedbackSettings"
Cohesion: 0.22
Nodes (17): FeedbackSettings, End-of-interview feedback: a score call, then a write call, under one budget…, env(), fixture, MonkeyPatch, parametrize, Path, test_a_live_agent_setting_must_be_above_zero() (+9 more)

### Community 126 - "interviews_report_render.py"
Cohesion: 0.15
Nodes (27): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+19 more)

### Community 127 - "Implementation: AI module restructure"
Cohesion: 0.18
Nodes (10): Check results, Current Step, Findings, Follow-ups (do next, in this order), Implementation: AI module restructure, Project rules, Review, Status (+2 more)

### Community 128 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 129 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 130 - "Implementation: C2 — Custom Interviewer page"
Cohesion: 0.11
Nodes (18): Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: C2 — Custom Interviewer page (+10 more)

### Community 131 - "interviews_context.py"
Cohesion: 0.03
Nodes (118): get_prompt_store(), Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, BuiltContext, NamedTuple, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, StrategyOutput, PromptStore, Refresh now and every TTL in a daemon thread; returns at once. Does nothing in… (+110 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "Any"
Cohesion: 0.29
Nodes (11): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), Any, Every run of a paragraph, including the ones inside hyperlinks (paragraph.runs…, A run property as Word resolves it: the run's own, then its character style,… (+3 more)

### Community 134 - "profile_reply.py"
Cohesion: 0.15
Nodes (15): fit(), ModelProject, ModelRole, BaseModel, The contract for the profile-extraction reply, and the check that enforces it.…, Whitespace tidied, then cut to `max_length` on a word boundary (a single over-…, Tidied, blanks dropped, duplicates merged ignoring case (the first spelling…, RawProject (+7 more)

### Community 135 - "Blind ranking"
Cohesion: 0.06
Nodes (33): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid, Setup notes-qa-junior (+25 more)

### Community 136 - "get_logger"
Cohesion: 0.08
Nodes (28): get_logger(), Logger, 5. What can go wrong, fastapi_responses, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on…, test_a_key_that_only_contains_a_sensitive_word_is_kept(), test_a_logged_exception_is_one_line_with_the_traceback() (+20 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "test_live_caller.py"
Cohesion: 0.16
Nodes (12): nearest_rank(), Result, anyio_backend(), fixture, The parts of the scripted caller (live_caller.py) that need no room: the WAV…, Every reading is later than the one before, so "before" and "after" never tie., test_every_pause_is_in_range_and_a_pause_answer_has_no_wait_phrase(), test_nearest_rank_percentiles_of_ten_values() (+4 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "interviews_knowledge_utils.py"
Cohesion: 0.06
Nodes (75): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, _embed(), ingest_corpus(), IngestCounts, IngestError (+67 more)

### Community 142 - "test_knowledge_ingest_cli.py"
Cohesion: 0.21
Nodes (16): Slices in detail, U0: Baselines, U1: structlog, U4: Prompt templates + Langfuse Prompt Management, U5: Improve the current RAG (targeted), U7: LangGraph turn graph + tool use (dropped on 2026-12-06), ingest(), Path (+8 more)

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

### Community 147 - "Web"
Cohesion: 0.20
Nodes (5): fixture, Request, Response, The outside world of a test: which names resolve where, what each host serves,…, Web

### Community 148 - "run_rag_task"
Cohesion: 0.12
Nodes (18): Namespace, run_rag_task(), _session(), 13. Phase 2 real runs (yours), Baseline Failures, Changes Made, Current Step, Deviations from Plan (+10 more)

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "test_write.py"
Cohesion: 0.31
Nodes (16): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried() (+8 more)

### Community 151 - "Implementation: U3b2 — Retrieval on LangChain"
Cohesion: 0.05
Nodes (37): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+29 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: U8a — LiveKit spike"
Cohesion: 0.11
Nodes (18): Baseline Failures, Changes Made, Check results, Completed Steps, Debug Log, Deviations from Plan, Findings, Implementation: U8a — LiveKit spike (+10 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.12
Nodes (29): embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job…, retrieval_lines() (+21 more)

### Community 156 - "test_feedback_evals.py"
Cohesion: 0.18
Nodes (16): main(), Step 8 of the feedback plan: the feedback eval task (`--task feedback`). The…, run_main(), scores_on(), test_a_langfuse_outage_does_not_change_the_run(), test_a_single_run_posts_no_spread(), test_cases_run_in_file_order_so_the_senior_case_finds_its_junior_pair(), test_each_run_carries_both_prompts_and_its_settings() (+8 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.12
Nodes (16): Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues, Links (+8 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - ".routes"
Cohesion: 0.13
Nodes (16): Every (path, variant) pair, variant None for a single route., Acceptance Criteria, Blockers, Edge Cases, Feature: U4 Prompt Registry (LangChain prompt templates + Langfuse Prompt Management), Functional, Goal, Non-Functional (+8 more)

### Community 160 - "interviews_job_url_utils.py"
Cohesion: 0.13
Nodes (17): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+9 more)

### Community 161 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.17
Nodes (16): Baseline Failures, Known Issues, Baseline Failures, Baseline Failures, Testing Strategy, Baseline Failures, Test Results, Testing Strategy (+8 more)

### Community 162 - "Implementation Plan: U8c3 — Fallback to the old voice flow"
Cohesion: 0.13
Nodes (14): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8c3 — Fallback to the old voice flow, Implementation Steps, Overview, Plan Review (+6 more)

### Community 163 - "Feature: U8c3 — Fallback to the old voice flow"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c3 — Fallback to the old voice flow, Functional, Goal, Non-Functional (+6 more)

### Community 164 - "Implementation Plan: U8f — Live call screen"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8f — Live call screen, Overview, Plan Review, Project Rules Applied (+5 more)

### Community 165 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links, Open Questions (+6 more)

### Community 167 - "exception_handlers.py"
Cohesion: 0.19
Nodes (22): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+14 more)

### Community 169 - "test_custom_interview.py"
Cohesion: 0.18
Nodes (15): 5. What can go wrong, _feedback(), parametrize, POST /api/v1/interviews/custom: an interview made of the candidate's own pasted…, _stored(), test_a_custom_start_stores_the_questions_in_order(), test_a_long_question_names_its_index_never_its_text(), test_a_mixed_list_is_422() (+7 more)

### Community 170 - "prompt_template"
Cohesion: 0.23
Nodes (15): prompt_template(), The system message from a prompt's `{{name}}` text, then the history through a…, test_a_second_task_with_its_own_strategy_leaves_the_first_alone(), build(), parametrize, The shared prompt loader (prompt-registry AC9, EC13) and the text -> LangChain…, _system(), test_a_missing_variable_fails_before_any_model_call_naming_it() (+7 more)

### Community 171 - "split_wait_phrase"
Cohesion: 0.24
Nodes (15): A transcript that ends with a wait phrase ("let me think") gives the words…, split_wait_phrase(), test_part_b_is_ten_single_sentence_answers_with_no_wait_phrase_or_repeat_request(), parametrize, `split_wait_phrase`: a transcript that ends with a wait phrase ("let me think")…, test_a_phrase_at_the_end_is_removed_and_the_words_before_it_are_kept(), test_a_phrase_in_the_middle_is_part_of_the_answer(), test_a_real_word_before_a_one_word_phrase_keeps_it_an_answer() (+7 more)

### Community 172 - "Feature: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Follow-up Questions (decide / write split), Goal, Non-Functional, Out of Scope (+5 more)

### Community 173 - "Implementation: U2 — One tenacity retry policy for the AI call layer"
Cohesion: 0.12
Nodes (15): 15. Evals, fault check and graph, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U2 — One tenacity retry policy for the AI call layer, Known Issues (+7 more)

### Community 174 - "FakeSpeaker"
Cohesion: 0.10
Nodes (21): Played, NamedTuple, How a spoken line went, as far as LiveKit reported it: when its first audio…, call_usage_log_fields(), Any, The fields of the call's one `live_call_usage` line: numbers and model names…, log_usage(), Affected Files & Patterns (+13 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "scrub_contacts"
Cohesion: 0.13
Nodes (21): done(), Store the profile read from this file, replacing the user's previous one; any…, _usage(), _appears(), keep(), _normalized(), _phone_or_keep(), Pure helpers of the profile feature: contact scrubbing, résumé reading,… (+13 more)

### Community 177 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 178 - "live_caller.py"
Cohesion: 0.29
Nodes (12): argparse, struct, clock(), main(), part_a(), part_b(), part_c(), _pause() (+4 more)

### Community 179 - "U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline"
Cohesion: 0.10
Nodes (15): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Baseline, Failures, Scores (+7 more)

### Community 180 - "Any"
Cohesion: 0.04
Nodes (55): AbstractContextManager, Any, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the…, The Langfuse SDK client, for tooling in `ai` that manages prompts (the sync… (+47 more)

### Community 181 - "Feature: AF0 — Spike: marking format parts"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: AF0 — Spike: marking format parts, Functional, Goal, Non-Functional (+7 more)

### Community 182 - "tracing_tracer.py"
Cohesion: 0.04
Nodes (59): ChatMessage, BaseModel, One turn of the conversation sent to the model. The model keeps no memory:…, langchain_message(), BaseMessage, The conversion of a prompt's text (`prompts_registry.py` reads the files) into…, Our message as a LangChain message object (never a `("role", "text")` tuple:…, chat_messages() (+51 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "Implementation: U8c1 — Turn-taking and timing"
Cohesion: 0.07
Nodes (22): on_user_state(), JobContext, Counts LiveKit's end-of-turn model failures for one call. LiveKit exposes them…, TurnDetectorFailures, 7. Live run (maintainer), Baseline Failures, Changes Made, Completed Steps (+14 more)

### Community 185 - "test_prompt_sync.py"
Cohesion: 0.19
Nodes (17): main(), parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing(), test_check_exits_non_zero_on_edited_text_naming_route_and_version_and_writes_nothing() (+9 more)

### Community 186 - "to_llm_error"
Cohesion: 0.10
Nodes (29): The LLMError for `exc`, with `exc` as its cause. Messages are fixed text: a…, to_llm_error(), google_protobuf, google_rpc, langchain_core_exceptions, langchain_google_genai_chat_models, parametrize, RetryInfo (+21 more)

### Community 187 - "test_turn_budget.py"
Cohesion: 0.29
Nodes (10): budget(), llm_lines(), fixture, One deadline per answer turn, shared by the decide and the write call (AC13,…, start(), test_a_decide_call_that_never_answers_is_capped_and_then_ends_the_turn(), test_a_failed_decide_call_is_not_retried_with_the_last_seconds(), test_a_write_retry_is_skipped_below_the_retry_minimum() (+2 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "Implementation: AF0 — Spike: marking format parts"
Cohesion: 0.12
Nodes (15): Baseline Failures, Changes Made, Current Step, Debug Log, Implementation: AF0 — Spike: marking format parts, Known Issues, Links, Open Questions (+7 more)

### Community 190 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 191 - "test_transcript.py"
Cohesion: 0.27
Nodes (11): fixture, shape(), started(), test_a_legacy_answer_without_a_reaction_has_no_item(), test_abandoned_session_stops_where_it_was_left(), test_answered_turns_come_back_in_conversation_order(), test_completed_session_shows_every_question(), test_fresh_session_shows_only_the_first_question() (+3 more)

### Community 193 - "Implementation Plan: Live call in the interview room's UI"
Cohesion: 0.13
Nodes (14): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Live call in the interview room's UI, Implementation Steps, Overview, Plan Review (+6 more)

### Community 203 - "Feature: U8c2 — Barge-in"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c2 — Barge-in, Goal, Non-Functional, Out of Scope (+4 more)

### Community 207 - "feedback_dataset_items"
Cohesion: 0.40
Nodes (5): feedback_dataset_items(), Any, The cases as dataset items: the interview as input, the bands as the expected…, test_only_the_canary_case_shows_its_word_on_the_dataset_item(), test_the_dataset_items_carry_the_interview_and_the_expected_bands()

### Community 210 - "Implementation: U8b2a — The agent runs a saved interview"
Cohesion: 0.13
Nodes (14): Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U8b2a — The agent runs a saved interview, Known Issues, Links, Open Questions (+6 more)

### Community 212 - "Implementation: U8b1 — Live token route"
Cohesion: 0.17
Nodes (11): Baseline Failures, Commit message suggestion, Implementation: U8b1 — Live token route, Links, Open Questions, Skills Consulted During Implementation, Status, Test Cases (+3 more)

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

### Community 234 - "RateLimiter"
Cohesion: 0.11
Nodes (22): Per-user cap on live-token requests. One limiter instance per process (see…, Per-user caps on paid speech calls. One limiter instance per process: every…, RateLimiter, In-memory fixed-window rate limiting for sensitive endpoints. Per process only:…, Count one request for `key`: None when allowed, else whole seconds until its…, get_resume_limiter(), limit_resume_uploads(), ProfileUser (+14 more)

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
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Eval log (+5 more)

### Community 245 - "Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)"
Cohesion: 0.50
Nodes (3): Debugging a slow endpoint in production, Rolling out a risky change, Template (copy to app/modules/interviews/data/knowledge/<topic>.md, then replace everything below the header; roles: see note-guide.md)

### Community 246 - "Implementation Plan: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.17
Nodes (11): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8b2b — Repeat, finish on feedback, measure, Overview, Plan Review, Project Rules Applied, Ready to Implement (+3 more)

### Community 247 - "9d04cd22055a_use_uuid_primary_key_for_users.py"
Cohesion: 0.39
Nodes (7): _create_users(), downgrade(), _drop_users(), Recreate users with a UUID primary key. Hand-written: Postgres can't cast…, Restore the integer-key table. Data is not restored., upgrade(), Column

### Community 248 - "Call"
Cohesion: 0.22
Nodes (6): RemoteParticipant, Call, listen(), Self, One interview: started through the API, joined as its owner, with a microphone…, Track

### Community 249 - "Feature: Live call in the interview room's UI"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Defaults chosen (review these), Edge Cases, Feature: Live call in the interview room's UI, Functional, Goal (+7 more)

### Community 250 - "Feature: U5n — Make the notes help"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5n — Make the notes help, Functional, Goal, Non-Functional (+6 more)

### Community 251 - "PromptRegistry"
Cohesion: 0.07
Nodes (23): placeholders(), PromptRegistry, Path, Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, _read(), PromptSource, 15. User-run checks (waiting on the user) (+15 more)

### Community 252 - "note_parsing.py"
Cohesion: 0.12
Nodes (21): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), langchain_text_splitters, The section splitter of note ingestion (U3b2 Step 10): LangChain's…, test_a_heading_with_no_text_is_absent(), test_each_level_two_heading_gives_its_text_and_the_title_has_none(), header() (+13 more)

### Community 253 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 255 - "test_layers.py"
Cohesion: 0.06
Nodes (59): ast, 1. Why it exists, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+51 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+7 more)

### Community 257 - "turn"
Cohesion: 0.24
Nodes (9): _no_llm_call(), fixture, Answer the current question through the plain or the streamed route:…, test_a_custom_start_calls_no_model_and_stores_no_notes(), test_a_one_question_interview_completes_on_its_answer(), test_each_answer_moves_to_the_next_pasted_question(), test_the_last_answer_completes_with_a_closing(), test_the_transcript_of_a_finished_custom_interview_shows_every_pasted_question() (+1 more)

### Community 258 - "Implementation Plan: C1 — Custom interviews in the backend"
Cohesion: 0.14
Nodes (12): Approaches Considered, Blockers & Resolutions, Implementation Plan: C1 — Custom interviews in the backend, Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation, Testing Strategy (+4 more)

### Community 259 - "Deadline"
Cohesion: 0.06
Nodes (75): Decision, parse_decision_reply(), BaseModel, The contract for what the interviewer LLM must reply, and the check that…, The decide call suggests; the code still applies the follow-up cap and the time…, A follow-up carries no category: it inherits its main question's, so the model…, _RawDecision, _RawFollowUp (+67 more)

### Community 260 - "Feature: C1 — Custom interviews in the backend"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Constraints, Edge Cases, Feature: C1 — Custom interviews in the backend, Goal, Non-Functional, Out of Scope, Problem (+4 more)

### Community 261 - "Feature: C2 — Custom Interviewer page"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: C2 — Custom Interviewer page, Functional, Goal, Non-Functional (+6 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "tests/conftest.py"
Cohesion: 0.02
Nodes (104): ConflictError, Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, setup_logging(), _StderrHandler, health_check(), list_users() (+96 more)

### Community 264 - "feedback_score_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 265 - "Implementation: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Interview History List (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 266 - "Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?), Links, Open Questions (+6 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "Implementation: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U1 structlog (structured JSON logs), Known Issues, Links, Open Questions (+6 more)

### Community 270 - "Feature: T1 — Time-based interviews"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: T1 — Time-based interviews, Goal, Non-Functional, Out of Scope (+4 more)

### Community 271 - "test_decide.py"
Cohesion: 0.29
Nodes (17): call_lines(), decision(), outcomes(), The decide call on the LangChain call layer with structured output (U3b1 step…, run(), test_a_bad_note_is_dropped_and_the_decision_kept(), test_a_context_too_large_makes_no_call(), build() (+9 more)

### Community 272 - "Implementation: Start an Interview (backend)"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Start an Interview (backend), Known Issues, Links, Open Questions (+6 more)

### Community 273 - "test_ai_config.py"
Cohesion: 0.12
Nodes (50): EmbeddingsSettings, GoogleSettings, Google AI Studio (Gemini): `LLM_GOOGLE_*`., The chat-model settings LangChain doesn't unify across vendors, only the ones…, Reference-note retrieval, through Gemini's native endpoint. The key is…, env(), _google(), _import_ai_config() (+42 more)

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

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "interviews_constants.py"
Cohesion: 0.03
Nodes (171): InterviewerUnavailableError, ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, Every LLM provider failed (or the reply was unusable) before a question could…, Page, page_params(), PageParams, BaseModel (+163 more)

### Community 296 - "profile_route.py"
Cohesion: 0.18
Nodes (14): delete_profile(), get_profile(), post, ProfileUser, A PDF or Word résumé (multipart part `file`, up to 2 MB and 5 pages) becomes…, The signed-in user's profile; 404 `PROFILE_NOT_FOUND` before the first upload., Remove the signed-in user's profile for good; 204 also when there was none., upload_resume() (+6 more)

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.05
Nodes (30): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+22 more)

### Community 298 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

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

### Community 303 - "Feature: U8c1 — Turn-taking and timing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c1 — Turn-taking and timing, Functional, Goal, Non-Functional (+5 more)

### Community 304 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+6 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.15
Nodes (27): anyio_backend(), _Broken, code_of(), fixture, parametrize, The speech gateway: the generic half of every speech call (checks, vendor…, A vendor adapter with a bug: it raises something that isn't an LLMError., stt_lines() (+19 more)

### Community 309 - "FakeSynthesizer"
Cohesion: 0.15
Nodes (7): FakeSynthesizer, Scripted clips (bytes, a full result, or an error), one per call; records each…, The text-to-speech seam of a test: a scripted synthesizer and a fresh per-test…, LiveKit refuses to send the agent., No LiveKit configured for dispatching., No synthesizer configured (DEEPGRAM_API_KEY blank)., _Tts

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "TracerHandle"
Cohesion: 0.05
Nodes (65): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, Condense a long job description once, so later calls send less…, extract_profile(), ExtractionFailedError, ChatModel, Exception, No valid profile: `reason` is invalid_reply, empty_reply, no_time or the… (+57 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "follow_up"
Cohesion: 0.19
Nodes (12): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split) (+4 more)

### Community 316 - "Feature: U5d — Focus the questions"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions, Functional, Goal, Non-Functional (+6 more)

### Community 317 - "Implementation: Settings refactor (grouped, owned by their users)"
Cohesion: 0.08
Nodes (22): LlmSettings, field_validator, model_validator, Self, Assertion edits for renamed setting paths (AC10), Baseline Failures, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module), Completed Steps (+14 more)

### Community 318 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.15
Nodes (12): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "test_generation_eval.py"
Cohesion: 0.07
Nodes (49): _post_judgements(), Read your filled-in sheet, print how often each arm ranked first, then post…, Post every rank (and rating) to its arm's result; returns the line saying what…, run_ranking(), Slice 6: Feedback and scoring, Acceptance Criteria, Blockers, Constraints (+41 more)

### Community 322 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.13
Nodes (14): Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Functional, Goal, Non-Functional (+6 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "audio_container"
Cohesion: 0.28
Nodes (13): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+5 more)

### Community 325 - "InvalidReplyError"
Cohesion: 0.17
Nodes (23): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, 7. What surprised me (+15 more)

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "test_start_with_profile.py"
Cohesion: 0.11
Nodes (26): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+18 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "Implementation: C1 — Custom interviews in the backend"
Cohesion: 0.11
Nodes (17): Baseline Failures, Completed Steps, Current Step, Debug Log, Final gate results, Implementation: C1 — Custom interviews in the backend, Known Issues, Links (+9 more)

### Community 330 - "Implementation Plan: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.17
Nodes (11): Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Implementation Steps, Learning Log (`learnings.md`), Overview, Project Rules Applied, Ready to Implement (+3 more)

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

### Community 335 - "test_retry_budget.py"
Cohesion: 0.14
Nodes (16): anyio_backend(), Clock, counting(), handler(), anyio, fixture, parametrize, The worst-case number of HTTP calls one logical call can make, across both… (+8 more)

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - "total"
Cohesion: 0.17
Nodes (15): total(), Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Interview History List (backend), Functional, Goal (+7 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.12
Nodes (15): Baseline Failures, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U3c — Fallback chain, question bank removal, old LLM layer deleted, Known Issues, Links (+7 more)

### Community 341 - "LLMError"
Cohesion: 0.02
Nodes (112): LLMError, Exception, Base for every provider failure. `retryable` marks faults that may pass on…, _Call, _OutOfTime, BaseException, Logger, T (+104 more)

### Community 344 - "AgentAudio"
Cohesion: 0.22
Nodes (3): AgentAudio, What the agent's audio track did: when it was loud and for how long. Pure, so…, test_agent_audio_counts_only_loud_frames()

### Community 347 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.14
Nodes (16): injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output, 5. Triage: what kind of failure is it?, 6. Diagnose in Langfuse (+8 more)

### Community 348 - "Learn: the interviewer agent that runs a saved interview (U8b2a)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: the interviewer agent that runs a saved interview (U8b2a), Start the worker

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

### Community 365 - "Implementation Plan: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.06
Nodes (34): 2. Open work on 8a (yours, in this order), 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+26 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "typing"
Cohesion: 0.03
Nodes (93): Embedder, EmbeddingKind, EmbeddingResult, EmbeddingSizeError, BaseModel, Protocol, StrEnum, The embedding contract features code against, separate from the chat model. An… (+85 more)

### Community 368 - "Implementation Plan: T1 — Time-based interviews"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: T1 — Time-based interviews, Overview, Plan Review, Project Rules Applied, Ready to Implement (+4 more)

### Community 369 - "Mic"
Cohesion: 0.38
Nodes (3): Mic, A microphone that never goes silent on the wire: waiting is done by feeding…, Feed silence until `done()` or `timeout` seconds; True when `done()` came first.

### Community 370 - "Clip"
Cohesion: 0.28
Nodes (9): build_clips(), Clip, The PCM of an Aura `linear16` WAV. Parsed by hand: a streamed WAV may carry a…, read_wav(), parametrize, A WAV header the way a streamed response writes it (an unknown data length)…, test_read_wav_refuses_what_it_cannot_play(), test_read_wav_takes_the_audio_even_when_the_declared_length_is_wrong() (+1 more)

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
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Deviations from Plan, Implementation: Job URL (Slice 8b), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 376 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "Implementation: U8c2 — Barge-in"
Cohesion: 0.12
Nodes (15): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: U8c2 — Barge-in, Known Issues, Links (+7 more)

### Community 380 - "Learn: Turn-taking and timing in a live voice interview (U8c1)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Turn-taking and timing in a live voice interview (U8c1)

### Community 381 - "test_get_interview.py"
Cohesion: 0.14
Nodes (6): fixture, parametrize, An owner with one started 3-question interview; returns (owner, POST response…, started(), test_detail_returns_the_minutes_or_null(), test_interview_routes_document_error_responses()

### Community 382 - "test_answer_llm.py"
Cohesion: 0.05
Nodes (42): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+34 more)

### Community 383 - "U5n: notes per input case vs the notes-on baseline"
Cohesion: 0.33
Nodes (5): Blind ranking per group (repeat 1, 17 of 19 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 19 setups), U5n: notes per input case vs the notes-on baseline, Verdict

### Community 384 - "._provider_call"
Cohesion: 0.31
Nodes (6): _message(), AIMessage, Any, BaseMessage, ChatGenerationChunk, ChatResult

### Community 385 - "Learn: the live call screen (U8f)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 386 - "hint_for"
Cohesion: 0.18
Nodes (11): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the…, reason_codes(), test_a_rate_limit_hint_says_it_is_not_a_quality_problem(), test_every_other_failure_has_a_hint() (+3 more)

### Community 387 - "bind_log_context"
Cohesion: 0.07
Nodes (38): bind_log_context(), Adds fields to every later log line of the current request (or, outside a…, Assigns each request an id, echoes it as X-Request-ID, and logs one access…, RequestContextMiddleware, ASGIApp, Architecture & Design, Approaches Considered, Architecture & Design (+30 more)

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 390 - "test_turn_unavailable.py"
Cohesion: 0.23
Nodes (12): assert_nothing_saved(), assert_unavailable_body(), fixture, A turn whose question cannot be written ends in one retryable error and saves…, started(), test_a_failed_decide_also_ends_the_turn_without_a_write(), test_a_failed_decide_ends_the_stream_in_an_error_event(), test_a_stream_that_breaks_after_text_resets_then_fails() (+4 more)

### Community 391 - "Learnings: U5d — Focus the questions"
Cohesion: 0.11
Nodes (20): _arm_pins(), _grouped_for(), PinnedPrompts, Versions an arm pins on the stream route's variants; None leaves a variant on…, The versions an arm pins; None sends what the registry routes., The grouped setups an arm set runs on; empty for the older arms (they keep…, Why a section can't serve as a rubric. Judging an answer needs one Strong and…, _rubric_problems() (+12 more)

### Community 392 - "Feature: U8b2a — The agent runs a saved interview"
Cohesion: 0.15
Nodes (11): Blockers, Constraints, Defaults chosen without asking (overrule at review), Feature: U8b2a — The agent runs a saved interview, Goal, Non-Functional, Out of Scope, Problem (+3 more)

### Community 393 - "InterviewType"
Cohesion: 0.04
Nodes (112): prompt_registry(), The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, The app's registry, loaded once per process., _check_question(), HeaderSplit, InterviewerReply, _normalized(), parse_interviewer_reply() (+104 more)

### Community 394 - "KnowledgeRepository"
Cohesion: 0.03
Nodes (58): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so…, UUIDPrimaryKeyMixin, Base (+50 more)

### Community 395 - "SafeFetcher"
Cohesion: 0.07
Nodes (28): _decode(), FetchError, is_public_address(), BaseTransport, Exception, Response, Fetch a web page whose address a user chose, without letting that user reach…, Scheme, credentials, port and every resolved address. Returns the address to… (+20 more)

### Community 396 - "build_live_stt"
Cohesion: 0.21
Nodes (13): build_live_stt(), build_live_tts(), The Deepgram plugins the live agent worker plugs into its LiveKit session:…, Streaming transcription for the call; None without a Deepgram key., The interviewer's voice for the call; None without a Deepgram key., livekit_plugins, STT, anyio (+5 more)

### Community 397 - "Implementation: C3 — Feedback on custom interviews"
Cohesion: 0.11
Nodes (19): 9. The baseline comparison (after the maintainer's runs), Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: C3 — Feedback on custom interviews, Known Issues (+11 more)

### Community 398 - "Implementation Plan: AF0 — Spike: marking format parts"
Cohesion: 0.17
Nodes (11): Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AF0 — Spike: marking format parts, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 399 - "U0 baselines"
Cohesion: 0.18
Nodes (10): Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines, U5a baselines (new retrieval case set; notes vs no notes) (+2 more)

### Community 400 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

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

### Community 406 - "Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)"
Cohesion: 0.17
Nodes (11): Blockers, Constraints, Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 407 - "Feature: C3 — Feedback on custom interviews"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: C3 — Feedback on custom interviews, Goal, Non-Functional, Out of Scope (+5 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 410 - "Learn: custom interviews in the backend (C1)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: custom interviews in the backend (C1)

### Community 411 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 412 - "Implementation: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.13
Nodes (14): 1. Repeat phrases and the repeat check, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Implementation: U8b2b — Repeat, finish on feedback, measure, Known Issues (+6 more)

### Community 413 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 414 - "types.py"
Cohesion: 0.18
Nodes (8): downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, portable_vector(), Column types shared by every module., A fixed-size vector column: pgvector's `vector(size)` on Postgres, a JSON list…, pgvector_sqlalchemy, sqlalchemy_types, TypeEngine

### Community 415 - "interviews_agent_main.py"
Cohesion: 0.03
Nodes (109): AgentServer, AgentSession, AgentSessionUsage, attach_events(), on_close(), on_error(), on_participant_left(), spawn() (+101 more)

### Community 416 - "Role"
Cohesion: 0.13
Nodes (36): candidate_profile_block(), profile_query_text(), The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, BaseModel, Role, ground_profile() (+28 more)

### Community 417 - "llm_chat.py"
Cohesion: 0.03
Nodes (123): get_chat_model(), ChatModel, The provider chain, built once at startup (app lifespan). Tests override this…, as_chain(), ChatChain, log_switch(), BaseChatModel, Logger (+115 more)

### Community 418 - "InterviewQuestion"
Cohesion: 0.13
Nodes (23): InterviewQuestion, A question as it was shown: written by the LLM, or (older sessions) stored up…, Every stored question, grouped by interview in creation order (UUIDv7), for the…, build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, main(), test_lost_race_on_the_advance_saves_nothing(), turn() (+15 more)

### Community 419 - "_print_group_verdicts"
Cohesion: 0.24
Nodes (11): _print_group_verdicts(), RankingReport, A U5n sheet: the verdict and topic variety of each input case, from the run's…, `groups`: setup -> input case; `competencies`: arm -> setup -> each repeat's…, variety_summary(), test_ranking_a_u5d_sheet_prints_which_prompt_each_case_keeps(), test_ranking_r_prints_it_against_each_other_arm_on_the_resume_cases(), comps() (+3 more)

### Community 420 - "check_feedback"
Cohesion: 0.15
Nodes (10): Band, _band_check(), check_feedback(), model_validator, Self, The case's labels against what came out. Check names stay stable: Langfuse…, test_a_canary_check_without_any_text_fails_instead_of_passing_vacuously(), test_a_case_scored_when_it_should_not_have_been_points_at_the_pre_check() (+2 more)

### Community 421 - "Implementation Plan: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+3 more)

### Community 422 - "Learnings: U5n — Make the notes help"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding, 9. Still open, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04) (+5 more)

### Community 423 - "._generate"
Cohesion: 0.50
Nodes (3): Any, BaseMessage, ChatResult

### Community 424 - "Learn: one room UI for Join now and Join live"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 425 - "FeedbackCaseResult"
Cohesion: 0.22
Nodes (13): criterion_spread(), feedback_hints_for(), FeedbackCaseResult, level_gap_check(), _print_case(), The pair's check, or None when there is nothing to compare: no pair, or either…, Per case: the largest gap between the highest and lowest score any one…, Where to look first for each failed check (or the error), in the order the… (+5 more)

### Community 426 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+2 more)

### Community 427 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 428 - "url"
Cohesion: 0.07
Nodes (30): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+22 more)

### Community 429 - "test_context.py"
Cohesion: 0.11
Nodes (25): Any, What the template sends for `values`, in our message shape: the system text,…, render_messages(), ChatPromptTemplate, Inputs, manager(), NamedTuple, parametrize (+17 more)

### Community 431 - "quote_problem"
Cohesion: 0.31
Nodes (9): normalized_quote_text(), quote_problem(), Case and whitespace don't make a quote different; anything else (words,…, Why a quote can't be shown to the candidate (`quote_length` or…, test_a_quote_from_the_answer_passes_whatever_its_case_and_spacing(), test_a_quote_may_come_from_any_of_the_answers(), test_a_quote_not_in_the_answer_fails_with_quote_not_found(), test_a_quote_outside_the_length_limits_fails_with_quote_length() (+1 more)

### Community 432 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.12
Nodes (16): One streamed-turn event as the dict sse-starlette encodes: the event name, and…, The controller's events as SSE frames. Closing this (a client that left) closes…, sse_frame(), sse_frames(), Changes Made, Completed Steps, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4) (+8 more)

### Community 433 - "AI Engineering Upgrade Path (Cuewise)"
Cohesion: 0.22
Nodes (8): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, U5c: Eval-gated changes (moved out of U5 on 2026-12-06), U6: Langfuse evaluators (moved after the MVP on 2026-12-06)

### Community 434 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 435 - "Learn: Adding interview roles (designer, qa, devops)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 436 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.20
Nodes (9): Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 437 - "Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

### Community 438 - "Implementation Plan: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.22
Nodes (8): Implementation Plan: Interview Feedback and Scoring (Slice 6), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy, Trade-offs & Rationale

### Community 439 - "Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)"
Cohesion: 0.33
Nodes (5): 1. Why it exists, 2. What it is, 3. When to use it, 9. Go deeper / Still open, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)

### Community 440 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 441 - "test_context_controller.py"
Cohesion: 0.50
Nodes (8): candidate_messages(), noted(), run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer(), test_notes_never_appear_in_responses_or_logs(), test_older_answers_are_not_resent_in_a_long_interview()

### Community 442 - "_Stt"
Cohesion: 0.20
Nodes (5): The speech-to-text seam of a test: a scripted transcriber and a fresh per-test…, LiveKit refuses to send the agent., No LiveKit configured for dispatching., No transcriber configured (DEEPGRAM_API_KEY blank)., _Stt

### Community 443 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 444 - "Learn: time-based interviews (T1)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: time-based interviews (T1)

### Community 447 - "Implementation Plan: U8a — LiveKit spike"
Cohesion: 0.22
Nodes (8): Approaches Considered, Blockers & Resolutions, Implementation Plan: U8a — LiveKit spike, Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation, Testing Strategy

### Community 448 - "Implementation Plan: C3 — Feedback on custom interviews"
Cohesion: 0.22
Nodes (8): Blockers & Resolutions, Implementation Plan: C3 — Feedback on custom interviews, Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation, Testing Strategy, Trade-offs & Rationale

### Community 449 - "format_parts_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 450 - "Learn: A prompt registry with Langfuse Prompt Management (U4)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (+1 more)

### Community 451 - "Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)"
Cohesion: 0.29
Nodes (6): 1. Where 8a stands, 3. Commands, 4. Environment gotchas, 5. Test baseline to compare against, 7. Reference material, Handoff: Slice 8a (Knowledge-Base RAG) -> Slice 8b (Job URL)

### Community 452 - "Learn: Résumé upload and the candidate profile (Slice 8c)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Résumé upload and the candidate profile (Slice 8c)

### Community 453 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

### Community 454 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 455 - "Learn: repeating a question, ending on the feedback page, and measuring a live call (U8b2b)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: repeating a question, ending on the feedback page, and measuring a live call (U8b2b)

### Community 456 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 457 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 458 - "Implementation Plan: Interview History List (backend)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Interview History List (backend), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 459 - "Slice 8: Embeddings and RAG (split into 8a to 8e)"
Cohesion: 0.33
Nodes (6): 8a: Knowledge-base RAG for the question writer, 8b: Job URL, 8c: Résumé upload, 8d: Résumé-aware interview, 8e: Feedback grounding, Slice 8: Embeddings and RAG (split into 8a to 8e)

### Community 460 - "LLMTimeoutError"
Cohesion: 0.07
Nodes (32): LLMTimeoutError, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+24 more)

### Community 461 - "U3c (provider chain, question bank removed, old layer deleted) vs. the baseline"
Cohesion: 0.40
Nodes (4): Baseline, Failures, Scores, U3c (provider chain, question bank removed, old layer deleted) vs. the baseline

### Community 462 - "test_user_ids.py"
Cohesion: 0.70
Nodes (4): test_me_returns_the_uuid7_id(), test_registered_user_gets_a_uuid7_id(), test_users_list_ids_are_uuid7_in_creation_order(), _uuid7()

### Community 463 - "TurnTakingCounts"
Cohesion: 0.50
Nodes (4): NamedTuple, Summed over the calls that logged `live_call_usage` (U8c1): wait phrases heard,…, TurnTakingCounts, Completed Steps

### Community 464 - "test_job_description_summary.py"
Cohesion: 0.33
Nodes (6): parametrize, stored_session(), test_a_long_job_description_is_summarised_once_and_used_in_every_call(), test_a_short_or_missing_job_description_makes_no_extra_call(), test_an_unusable_summary_keeps_the_original_and_the_interview_starts(), test_summary_usage_is_logged_with_its_own_prompt_version()

### Community 466 - "Learn: feedback for custom interviews (C3)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: feedback for custom interviews (C3)

### Community 467 - "test_a_badly_labelled_case_is_rejected"
Cohesion: 0.50
Nodes (4): parametrize, test_a_badly_labelled_case_is_rejected(), test_a_custom_case_has_the_shape_of_a_custom_interview(), test_a_pair_must_name_an_earlier_case()

### Community 468 - "C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline"
Cohesion: 0.29
Nodes (6): C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline, Decision, Failures, Scores, The new cases, What this shows

### Community 469 - "Learn: counting barge-in (a candidate cutting a question short)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: counting barge-in (a candidate cutting a question short)

### Community 471 - "feedback_score_v3.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 472 - "feedback_write_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 473 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 474 - "Feature: Settings refactor (grouped, owned by their users)"
Cohesion: 0.14
Nodes (13): Blockers, Constraints, Edge Cases, Feature: Settings refactor (grouped, owned by their users), Functional, Goal, Non-Functional, Out of Scope (+5 more)

### Community 479 - "CandidateProfile"
Cohesion: 0.07
Nodes (46): CandidateProfile, The candidate profile: what a résumé becomes, what is stored, and what the API…, UUID, The user's stored profile for an interview prompt, read live (never copied onto…, ExpectedProfile, _key(), ProfileScore, BaseModel (+38 more)

### Community 486 - "test_answer_guards.py"
Cohesion: 0.14
Nodes (13): message_count(), fixture, parametrize, An owner with a started 3-question interview: (owner, session_id, first…, started(), test_a_future_question_is_not_current_either(), test_any_question_but_the_current_one_is_the_same_409(), test_database_failure_while_saving_the_answer_persists_nothing() (+5 more)

### Community 490 - "lf"
Cohesion: 0.67
Nodes (3): lf(), fixture, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse…

## Knowledge Gaps
- **2097 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+2092 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4267 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **66 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tracer` connect `Tracer` to `Implementation Plan: C1 — Custom interviews in the backend`, `interviews_context.py`, `Deadline`, `Implementation Steps`, `test_generation_arms.py`, `test_ranking_verdict.py`, `test_summary_evals.py`, `interviews_shared_dependencies.py`, `Implementation: C3 — Feedback on custom interviews`, `RetrievalService`, `test_decide.py`, `main.py`, `run_rag_task`, `test_write.py`, `test_env_startup.py`, `test_feedback_endpoint.py`, `test_feedback_evals.py`, `interviews_evals.py`, `InterviewSession`, `llm_chat.py`, `FakeChatModel`, `test_format_parts_evals.py`, `test_tracing_routes.py`, `interviews_constants.py`, `test_live_turn_service.py`, `RecordingClient`, `Any`, `tracing_tracer.py`, `TracerHandle`, `test_prompt_sync.py`, `interviews_live_turn_service.py`, `prompts_sync.py`, `test_generation_eval.py`, `test_feedback_turn.py`, `Feature: Langfuse experiments for the interviews evals`, `interviews_rag_evals.py`, `User`, `test_chat_contract.py`, `interviews_format_parts_evals.py`, `Grader`, `LLMResult`, `FakeProvider`, `LLMError`, `ContextManager`, `test_prompt_store.py`, `CandidateProfile`, `Interviewer`, `test_retrieval_eval.py`, `FakeLangfuse`, `typing`, `run_cases`, `PromptRegistry`, `AnswerService`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Why does `LLMError` connect `LLMError` to `LLMServerError`, `Deadline`, `Implementation Steps`, `errors.py`, `interviews_knowledge_utils.py`, `RetrievalService`, `TurnContext`, `pytest`, `interviews_evals.py`, `llm_chat.py`, `FakeChatModel`, `interviews_constants.py`, `test_speech.py`, `test_transcribe.py`, `Implementation: U3b1 Interview calls on LangChain`, `test_gateway.py`, `FormatPart`, `tracing_tracer.py`, `TracerHandle`, `FakeSynthesizer`, `to_llm_error`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `FakeEmbedder`, `test_feedback_turn.py`, `interviews_rag_evals.py`, `test_chat_contract.py`, `Implementation Plan: LLM as the Interviewer (it asks the questions)`, `LLMTimeoutError`, `LLMResult`, `FakeProvider`, `ContextManager`, `Cuewise BE — Project Instructions`, `test_stream_turn.py`, `Interviewer`, `Feature: Langfuse Tracing`, `typing`, `AnswerService`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **Why does `FakeChatModel` connect `FakeChatModel` to `test_generation_arms.py`, `interviews_context.py`, `Deadline`, `Tracer`, `tests/conftest.py`, `test_summary_evals.py`, `Implementation Plan: AF0 — Spike: marking format parts`, `test_decide.py`, `TurnContext`, `test_write.py`, `.routes`, `llm_chat.py`, `test_format_parts_evals.py`, `interviews/conftest.py`, `Learn: a provider fallback chain (U3c, built; real-model runs pending)`, `Implementation: U3b1 Interview calls on LangChain`, `FormatPart`, `tracing_tracer.py`, `TracerHandle`, `test_chat_factory.py`, `test_feedback_turn.py`, `interviews_rag_evals.py`, `test_chat_contract.py`, `test_retry_budget.py`, `FakeProvider`, `LLMError`, `CandidateProfile`, `InterviewCall`, `Interviewer`, `Implementation: AI module restructure`, `test_layers.py`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._
- **Are the 35 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `Implementation Steps`) actually correct?**
  _`FakeChatModel` has 35 INFERRED edges - model-reasoned connections that need verification._
- **Are the 59 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 59 INFERRED edges - model-reasoned connections that need verification._
- **Are the 64 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 64 INFERRED edges - model-reasoned connections that need verification._
- **Are the 103 inferred relationships involving `LLMError` (e.g. with `log_switch()` and `_run()`) actually correct?**
  _`LLMError` has 103 INFERRED edges - model-reasoned connections that need verification._
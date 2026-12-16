# Graph Report - cuewise-be  (2026-12-16)

## Corpus Check
- 797 files · ~882,840 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 18 file(s) not represented in the graph (top: (none) 6, .jsonl 5, .example 1)

## Summary
- 11257 nodes · 30839 edges · 493 communities (426 shown, 67 thin omitted)
- Extraction: 79% EXTRACTED · 21% INFERRED · 0% AMBIGUOUS · INFERRED: 6397 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `42a906c7`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_langchain_behaviour.py
- test_retry.py
- FakeEmbedder
- test_interview_report.py
- test_ranking_verdict.py
- User
- Tracer
- interviews_job_url_service.py
- errors.py
- test_summary_evals.py
- interviews_shared_dependencies.py
- test_list_interviews.py
- Implementation: Role-Based Access Control (single JWT)
- Implementation: UUID primary keys
- Completed Steps
- test_deepgram.py
- test_realtime_livekit.py
- Implementation: Layered Modules (route -> controller -> service -> repository)
- test_safe_fetch.py
- LLMError
- DeepgramSynthesizer
- cuewise-be
- profile_service.py
- 5. What can go wrong
- test_feedback_endpoint.py
- interviews_answer_controller.py
- decode_token
- interviews_evals.py
- InterviewQuestion
- interviews_route.py
- FakeChatModel
- test_a_valid_docx_gives_its_paragraphs_then_its_table
- interviews_feedback_evals.py
- test_profile_eval_metrics.py
- interviews_answer_service.py
- test_live_turn_service.py
- fakes_clients.py
- Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- test_error_handling.py
- run_scenario
- Blind ranking
- test_speech.py
- test_transcribe.py
- test_config.py
- test_context.py
- 4. How it works
- FollowUpGap
- test_reply_contract.py
- test_guards.py
- test_context_strategies.py
- test_start_llm.py
- test_job_url.py
- Slices in detail
- interviews_report.py
- test_decide_typed.py
- test_feedback_turn.py
- test_rag_evals.py
- interviews_utils.py
- Rules
- prompts_sync.py
- Grader
- test_retrieval_service.py
- test_feedback_contract.py
- test_profile_routes.py
- test_retrieval_case_set.py
- test_live_summary.py
- auth_dependencies.py
- test_job_url_utils.py
- interviews_report_render.py
- test_chat_stream.py
- test_live_token.py
- InputCase
- Implementation: Résumé upload and candidate profile (Slice 8c)
- U3b1 stage 4 (feedback on LangChain, structured score) vs. the baseline
- test_feedback_evals.py
- ErrorResponse
- interviews_feedback_service.py
- FakeProvider
- decision
- Slices in detail
- topic_order_verdicts
- test_follow_ups.py
- Feature: SSE Streaming of the Interview Turn (Slice 4)
- .build
- test_agent_call.py
- interviews_summary_evals.py
- test_prompt_store.py
- Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)
- Cuewise BE — Project Instructions
- test_settings_base.py
- Langfuse Observability
- rubric_version
- Implementation: U8f — Live call screen
- test_knowledge_ingest.py
- load_registry
- InterviewCall
- check_prompts
- stored_scores
- test_profile_read_resume.py
- interviews_live_turn_dependencies.py
- QuestionType
- test_create_interview.py
- Implementation: Follow-up Questions (decide / write split)
- Langfuse Dataset Construction
- parse_log
- Feature: Résumé upload and candidate profile (Slice 8c)
- run_cases
- test_answer_stream.py
- Learn: marking format parts (AF0 spike)
- Langfuse
- Implementation: Live call in the interview room's UI
- ReferenceNote
- Implementation: U5d — Focus the questions
- The fundamentals
- Langfuse Implementation Notes
- run_feedback_case
- interviews_rag_evals.py
- Blind ranking
- Feature: Agentic Workflow v2 (debug, review-feature, gated loop)
- test_retrieval_eval.py
- failed
- test_context_controller.py
- Implementation: AF1 — Question types and the planned mix
- Implementation: AI module restructure
- Langfuse Dataset Construction
- Langfuse v4 project migration
- Implementation: C2 — Custom Interviewer page
- test_request_context.py
- Judge Calibration
- 4. How it works
- profile_reply.py
- Blind ranking
- get_logger
- Prompt Engineering
- test_live_caller.py
- Langfuse Implementation Notes
- interviews_knowledge_utils.py
- test_reference_note_context.py
- Feature: Context Management for the Interview LLM Calls
- Implementation: T1 — Time-based interviews
- Langfuse v4 project migration
- Judge Calibration
- SafeFetcher
- Implementation: Langfuse experiments for the interviews evals
- Prompt Engineering
- test_write.py
- interviews_retrieve.py
- Implementation: Agentic Workflow v2
- Implementation: U8a — LiveKit spike
- test_start_reference_notes.py
- Langfuse Prompt Migration
- Implementation: Interview Room (backend)
- Implementation: Interview Feedback and Scoring (Slice 6)
- audio_container
- interviews_job_url_utils.py
- Implementation: Three New Interview Roles (designer, qa, devops)
- Implementation Plan: U8c3 — Fallback to the old voice flow
- Feature: U8c3 — Fallback to the old voice flow
- interviews_agent_call.py
- interviews_feedback.py
- Implementation: LLM as the Interviewer (it asks the questions)
- exception_handlers.py
- test_custom_interview.py
- test_type_evals.py
- Implementation: U8b2b — Repeat, finish on feedback, measure
- test_knowledge_ingest_cli.py
- RetryPolicy
- Implementation: U4 Prompt Registry
- Blind ranking
- scrub_contacts
- Feature: U1 structlog (structured JSON logs)
- live_caller.py
- summarize_job_description
- Any
- Feature: AF0 — Spike: marking format parts
- LangChain in Cuewise: a walkthrough from `main.py` to the model call
- Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- Implementation: U8c1 — Turn-taking and timing
- test_prompt_sync.py
- test_chat_contract.py
- test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only
- Platform and DevOps practice
- quote_problem
- Implementation: Context Management for the Interview LLM Calls
- Implementation Plan: Layered Modules (route -> controller -> service -> repository)
- users_utils.py
- Implementation Plan: Live call in the interview room's UI
- Feature: U8c2 — Barge-in
- .with_structured_output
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
- interviews/conftest.py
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
- Implementation Plan: U8b2a — The agent runs a saved interview
- 9d04cd22055a_use_uuid_primary_key_for_users.py
- Call
- Feature: Live call in the interview room's UI
- Feature: U5n — Make the notes help
- .validate
- Feature: U8f — Live call screen
- Feature: AI module restructure (`app/ai/` by capability)
- test_layers.py
- Feature: Job URL (Slice 8b)
- Feature: U8c1 — Turn-taking and timing
- Posting
- InterviewerInputs
- test_answer_llm.py
- test_feedback_typed.py
- feedback_score_v1.md
- score_labels
- feedback_score_v2.md
- Implementation: Interview History List (backend)
- Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)
- feedback_write_v1.md
- follow_up_decision_v1.md
- split_wait_phrase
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
- interviews_type_evals.py
- interviewer_v5.md
- interviews_live_turn_service.py
- Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Plan: U4 Prompt Registry
- Implementation: Prompt Registry
- RecordingClient
- interviewer_v6.md
- interviewer_v6_json.md
- interviewer_v7.md
- main.py
- Implementation: U3b1 Interview calls on LangChain
- Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)
- Implementation Steps
- interview-room/README.md
- test_gateway.py
- plan_questions
- interviewer_v7_json.md
- fake_reply
- interviewer_v8.md
- interviewer_v8_json.md
- Setup complete-behavioral-junior
- test_chat_factory.py
- Feature: U5d — Focus the questions
- Implementation Plan: Résumé-aware interview (Slice 8d)
- test_list_users.py
- job_description_summary_v1.md
- job_description_summary_v2.md
- test_generation_eval.py
- Feature: Langfuse experiments for the interviews evals
- Feature: LLM as the Interviewer (it asks the questions)
- Implementation Plan: AF0 — Spike: marking format parts
- parse_profile_reply
- Setup complete-behavioral-junior+resume
- test_start_with_profile.py
- Setup long-job-description-frontend-junior
- Implementation Plan: Context Management for the Interview LLM Calls
- Implementation Plan: Follow-up Questions (decide / write split)
- Setup long-job-description-frontend-junior+resume
- Setup near-empty-data-intern
- Setup near-empty-data-intern+resume
- Setup neither-backend-junior
- LLMServerError
- Implementation Plan: Job URL (Slice 8b)
- interviews_constants.py
- Setup neither-devops-mid
- Setup notes-designer-mid
- Implementation Plan: Split interviews_dependencies.py by responsibility
- Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted
- AgentAudio
- How to evaluate an AI feature: from the command to the fix
- Learn: the interviewer agent that runs a saved interview (U8b2a)
- Learn: the fallback to the old voice flow (U8c3)
- Setup notes-devops-senior
- Setup notes-fullstack-mid
- Setup notes-mobile-mid
- Setup notes-qa-junior
- Implementation: Split interviews_dependencies.py by responsibility
- Setup strong-backend-mid
- GoogleEmbedder
- test_answer_interview.py
- Mic
- read_wav
- Interview Modes Roadmap (Cuewise)
- Implementation Plan: U8b1 — Live token route
- Setup strong-backend-mid-no-jd+resume
- Setup strong-backend-mid+resume
- Implementation: Job URL (Slice 8b)
- Langfuse
- interviewer_v10.md
- interviewer_v9.md
- run_retrieval
- Learn: Turn-taking and timing in a live voice interview (U8c1)
- test_get_interview.py
- Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)
- U5n: notes per input case vs the notes-on baseline
- ._provider_call
- Learn: the live call screen (U8f)
- hint_for
- tests/conftest.py
- U5d: topic order per input case vs U5n's shipped prompts
- Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection
- AF2 (rubric v2 and follow-up gaps per type) vs. the baselines
- Learnings: U5d — Focus the questions
- Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)
- pytest
- uuid
- safe_fetch.py
- build_live_stt
- Implementation: C3 — Feedback on custom interviews
- feedback_score_v4.md
- U0 baselines
- SettingsGroup
- interviewer_v13.md
- interviewer_v11.md
- interviewer_v11_json.md
- interviewer_v12.md
- interviewer_v12_json.md
- Feature: U8a — LiveKit spike (latency, decide cost, turn outside a request)
- Feature: C3 — Feedback on custom interviews
- interviewer_v13_json.md
- Implementation Plan: Résumé upload and candidate profile (Slice 8c)
- follow_up_decision_v2.md
- test_log_context.py
- test_me.py
- test_answer_with_profile.py
- test_shipped_corpus.py
- interviews_agent_main.py
- Role
- llm
- build_usage_report
- test_keyterms.py
- FeedbackEvalCase
- _parse
- sheet_context
- run_main
- Learn: one room UI for Join now and Join live
- ._generate
- Learn: a provider fallback chain (U3c, built; real-model runs pending)
- Learn: Context management (what to send, and what it costs)
- Feature: U8b1 — Live token route
- interviews_context.py
- .__init__
- JobRole
- AI Engineering Upgrade Path (Cuewise)
- test_speech_contracts.py
- Implementation Plan: Three New Interview Roles (designer, qa, devops)
- PageParams
- ._fits_the_task
- QuestionScore
- pick_reaction
- Langfuse CI/CD
- Feature: AF1 — Question types and the planned mix
- Feature: Résumé-aware interview (Slice 8d)
- Implementation: Résumé-aware interview (Slice 8d)
- livekit_protocol_room
- Implementation: U8c2 — Barge-in
- FakeLangfuse
- format_parts_v1.md
- test_evals.py
- profile_extract_v1.md
- Learn: Layered architecture (route -> controller -> service -> repository)
- Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)
- U4 (prompt registry, prompts as LangChain templates) vs. the baseline
- Langfuse CI/CD
- ._post
- test_llm_fixture.py
- Learn: question types and the planned mix (AF1)
- C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline
- Learn: counting barge-in (a candidate cutting a question short)
- test_rubric_v2.py
- feedback_score_v3.md
- feedback_write_v2.md
- Implementation Plan: AF1 — Question types and the planned mix
- AiSettings
- test_tracing_routes.py
- Implementation: AF2 — Rubric v2 and follow-up gaps per type
- Implementation: SSE Streaming of the Interview Turn (Slice 4)
- CandidateProfile
- Implementation Plan: Langfuse Tracing
- Learn: Calling an LLM safely (Slice 1, interviewer reaction)
- Implementation Plan: T1 — Time-based interviews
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
- Learn: Knowledge-base RAG for the question writer (Slice 8a)
- Learn: Langfuse experiments for the interviews evals
- ReplyAttempts
- Findings
- sortable
- answered
- test_a_sorted_page_costs_the_same_queries_whatever_its_size
- lf

## God Nodes (most connected - your core abstractions)
1. `FakeChatModel` - 208 edges
2. `Tracer` - 197 edges
3. `FakeProvider` - 159 edges
4. `JobRole` - 156 edges
5. `LLMError` - 147 edges
6. `User` - 146 edges
7. `QuestionType` - 141 edges
8. `Level` - 138 edges
9. `LLMResult` - 135 edges
10. `InterviewType` - 134 edges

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

## Communities (493 total, 67 thin omitted)

### Community 0 - "test_langchain_behaviour.py"
Cohesion: 0.05
Nodes (59): ChatGoogleGenerativeAI, 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+51 more)

### Community 1 - "test_retry.py"
Cohesion: 0.12
Nodes (46): anyio_lowlevel, parse_retry_after(), raise_for_status(), The Retry-After header as seconds. Only the delta-seconds form is read; an HTTP…, Map a vendor's HTTP status to the typed errors; 200 passes. `retry_after` is…, 5. What can go wrong, anyio_backend(), Clock (+38 more)

### Community 2 - "FakeEmbedder"
Cohesion: 0.07
Nodes (69): KnowledgeRepository, Remove retired rows no interview points at (with their scopes); returns how…, End the read transaction before a slow call (the embedding), so no connection…, parse_arms(), `--arms`: comma-separated arm letters (any case), at least two (a ranking…, argparse, FakeEmbedder, Deterministic vectors (seeded by each text), or scripted ones per text so a… (+61 more)

### Community 3 - "test_interview_report.py"
Cohesion: 0.10
Nodes (67): log_retrieval(), Which reference notes an interview got at start: mode, count, scores, how many…, analysis(), answer(), emit_answer_turn(), emit_call(), emit_follow_up_turn(), emit_http() (+59 more)

### Community 4 - "test_ranking_verdict.py"
Cohesion: 0.11
Nodes (44): _check_verdict(), _group_verdict(), group_verdicts(), GroupVariety, GroupVerdict, _print_group_verdicts(), ranking_verdict(), RankingReport (+36 more)

### Community 5 - "User"
Cohesion: 0.06
Nodes (49): get_prompt_store(), get_synthesizer(), get_transcriber(), Request, Request dependencies for the AI services every feature shares, built once at…, Built once at startup (app lifespan); when the lifespan didn't run, a repo-only…, Built once at startup (app lifespan); None when no Deepgram key is configured…, Built once at startup (app lifespan); None when no Deepgram key is configured… (+41 more)

### Community 6 - "Tracer"
Cohesion: 0.04
Nodes (56): Any, TraceLabels, build_tracer(), Send what is still buffered, then stop the background exporter. Called once at…, On only when both keys are set. `environment` labels every trace: the caller…, Tracer, ChatModel, Completed Steps (+48 more)

### Community 7 - "interviews_job_url_service.py"
Cohesion: 0.12
Nodes (31): JobTextUnreadableError, JobUrlUnreachableError, JobUrlUnreadableError, Any network-side failure of a job link. One message for every cause, so…, The job link answered, but no job description could be read from it (not HTML,…, A pasted page held no job description (too little text, or not recognisably a…, The server answered, but not with an HTML page we are willing to read., ResponseUnreadableError (+23 more)

### Community 8 - "errors.py"
Cohesion: 0.10
Nodes (37): _cause(), _check_audio(), _log(), Logger, The generic half of every speech call: checks, vendor failures -> one 503, and…, What was said in `audio`, cut to `max_chars` and trimmed. `audio` may be one…, `text` spoken by the configured voice, as one whole clip. The caller decides…, synthesize() (+29 more)

### Community 9 - "test_summary_evals.py"
Cohesion: 0.15
Nodes (22): check_summary(), _has_fact(), ChatModel, The app's own summary call (`summarize_job_description`, as `InterviewsService`…, run_summary_case(), run_one(), case(), checks_by_name() (+14 more)

### Community 10 - "interviews_shared_dependencies.py"
Cohesion: 0.08
Nodes (50): get_chat_model(), get_tracer(), ChatModel, The provider chain, built once at startup (app lifespan). Tests override this…, Built once at startup (app lifespan); a disabled tracer when the lifespan…, RateLimitedError, Raise with `headers={"Retry-After": "<seconds>"}`., get_db() (+42 more)

### Community 11 - "test_list_interviews.py"
Cohesion: 0.16
Nodes (26): history(), ids_of(), parametrize, GET /api/v1/interviews: the candidate's interview history, newest first,…, Start `n` interviews in a row; returns their ids newest first (each start…, started_ids(), test_a_column_sorts_by_its_stored_value_with_ties_newest_first(), test_a_page_costs_the_same_queries_whatever_its_size() (+18 more)

### Community 12 - "Implementation: Role-Based Access Control (single JWT)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: Role-Based Access Control (single JWT), Known Issues, Links, Open Questions (+5 more)

### Community 13 - "Implementation: UUID primary keys"
Cohesion: 0.14
Nodes (13): Baseline Failures, Changes Made, Completed Steps, Deviations from Plan, Implementation: UUID primary keys, Known Issues, Links, Open Questions (+5 more)

### Community 14 - "Completed Steps"
Cohesion: 0.05
Nodes (64): Why vector mode fell back to filter mode (logged as…, Why an interview has no reference notes at all (logged as…, RetrievalDegrade, RetrievalSkip, EligibleChunk, NamedTuple, The k eligible chunks embedded with `model` that are most similar to the query,…, The notes stored for this interview at start, rank order; none for interviews… (+56 more)

### Community 15 - "test_deepgram.py"
Cohesion: 0.10
Nodes (39): anyio_backend(), audio(), Clock, listen_body(), make_synthesizer(), _make(), make_transcriber(), _make() (+31 more)

### Community 16 - "test_realtime_livekit.py"
Cohesion: 0.07
Nodes (35): build_agent_dispatcher(), build_room_token_issuer(), Room tokens for live voice; None unless the LiveKit URL, key and secret are all…, Sends the interviewer agent into a room on every join; None unless the LiveKit…, LiveKitAgentDispatcher, LiveKitTokenIssuer, LiveKit room tokens, signed locally (no network call). The grant is the least a…, Asks LiveKit to send the named agent into a room (explicit dispatch). A token's… (+27 more)

### Community 17 - "Implementation: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.08
Nodes (22): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AI module restructure (`app/ai/` by capability), Overview, Project Rules Applied, Ready to Implement (+14 more)

### Community 18 - "test_safe_fetch.py"
Cohesion: 0.12
Nodes (43): FetchedPage, Refused before connecting, or the network side failed (DNS, timeout,…, UrlUnreachableError, FakeResolver, fetcher(), public(), parametrize, Request (+35 more)

### Community 19 - "LLMError"
Cohesion: 0.03
Nodes (169): anyio, as_chain(), log_switch(), BaseChatModel, Logger, The provider chain (U3c): the chat models of `LLM_PROVIDERS`, in order, which…, A bare chat model (tests, a single provider) is a chain of one., One event per hand-over: provider names and the error class only, never text. (+161 more)

### Community 20 - "DeepgramSynthesizer"
Cohesion: 0.09
Nodes (36): _google_chat_model(), BaseChatModel, _DeepgramAdapter, What both Deepgram adapters share: one authenticated client, the retry policy…, build_synthesizer(), build_transcriber(), Speech-to-text for voice answers; None without a key. Never traced: audio and…, Text-to-speech for the interviewer's voice; None without a key (the interview… (+28 more)

### Community 26 - "profile_service.py"
Cohesion: 0.06
Nodes (43): Limits, thresholds and messages of the résumé upload (resume-upload spec)., _out(), ProfileController, The signed-in user's résumé profile: request -> ProfileService, stored row ->…, get_profile_controller(), get_profile_now(), limit_resume_uploads(), datetime (+35 more)

### Community 27 - "5. What can go wrong"
Cohesion: 0.12
Nodes (20): 5. What can go wrong, fastapi_testclient, in_temp_dir(), fixture, MonkeyPatch, parametrize, Path, Server startup refuses an unknown or misspelled key in `.env`, naming it (spec… (+12 more)

### Community 28 - "test_feedback_endpoint.py"
Cohesion: 0.11
Nodes (66): FeedbackStatus, A feedback row's life: `generating` while a request holds it, then `generated`…, Known Issues, 5. What can go wrong, 8. Check your understanding, assert_no_pasted_text(), custom_interview(), happy() (+58 more)

### Community 29 - "interviews_answer_controller.py"
Cohesion: 0.07
Nodes (42): The SSE event names of a streamed turn: the contract with the client. `done`…, StreamEvent, answer_out(), _error_event(), _event(), _frame(), AnswerEvent, BaseModel (+34 more)

### Community 30 - "decode_token"
Cohesion: 0.09
Nodes (35): TokenInvalidError, create_token(), decode_token(), Any, UUID, datetime, Testing Strategy, Affected Files & Patterns (+27 more)

### Community 31 - "interviews_evals.py"
Cohesion: 0.03
Nodes (129): anyio_from_thread, pacer(), wait(), `wait()` sleeps `pause` seconds on every call but the first. Called before each…, ContextTooLargeError, Exception, Even with every droppable entry gone the input is over the strategy's limit., Run `task` once per item as one Langfuse experiment run (a dataset run the UI… (+121 more)

### Community 32 - "InterviewQuestion"
Cohesion: 0.04
Nodes (85): build_threads(), Stored rows as plain values, one thread per main question in interview order (a…, MessageRole, QuestionKind, A main question opens a thread; a follow-up digs into the latest answer of that…, InterviewMessage, InterviewQuestion, InterviewSession (+77 more)

### Community 33 - "interviews_route.py"
Cohesion: 0.07
Nodes (62): alias, AnswerControllerDep, Permission, StrEnum, Route guard: the caller's DB role must grant every permission in `perms`., require_permissions(), FeedbackController, UUID (+54 more)

### Community 34 - "FakeChatModel"
Cohesion: 0.08
Nodes (62): LLMRequestError, Other 4xx (bad key, bad request): retrying sends the same broken request again., 5. What can go wrong, 5. What can go wrong, call(), chain(), anyio, BaseModel (+54 more)

### Community 35 - "test_a_valid_docx_gives_its_paragraphs_then_its_table"
Cohesion: 0.04
Nodes (50): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: C2 — Custom Interviewer page, Implementation Steps, Overview, Plan Review (+42 more)

### Community 36 - "interviews_feedback_evals.py"
Cohesion: 0.03
Nodes (142): final_line(), What every eval task moved onto Langfuse experiments shares (langfuse-…, The console's last line: which Langfuse runs to open, or why nothing was…, What produced a run, as the strings Langfuse stores: the run explains itself…, Unique per command, repeat and arm (Langfuse merges runs that share a name on…, `--note` as the run's description: blank gives none, a long one is cut., run_description(), run_metadata() (+134 more)

### Community 37 - "test_profile_eval_metrics.py"
Cohesion: 0.08
Nodes (54): ArmProfileSummary, coverage_spread(), guard_verdict(), GuardStatus, GuardVerdict, _injection_share(), _mention_share(), notes_overlap() (+46 more)

### Community 38 - "interviews_answer_service.py"
Cohesion: 0.05
Nodes (74): InterviewerUnavailableError, QuestionNotCurrentError, Every LLM provider failed (or the reply was unusable) before a question could…, log_stream_summary(), How a streamed turn felt and ended: time to the first event and to the first…, interviewer_inputs(), llm_question(), How an answer turn's inputs are built from the session, and how a question the… (+66 more)

### Community 39 - "test_live_turn_service.py"
Cohesion: 0.08
Nodes (56): Acknowledge, CallRefused, Outage, QuestionMoved, The question was answered elsewhere (a lost race): the current question, or the…, The turn failed and nothing was saved. `code` is a stable code, never text from…, Yields `Acknowledge` first, then exactly one closing event; a repeat request…, The agent can't run this room. `reason`: `bad_room`, `not_found` or… (+48 more)

### Community 40 - "fakes_clients.py"
Cohesion: 0.06
Nodes (53): LiveKit (live voice): the room URL and the key pair that signs room tokens. Any…, RealtimeSettings, get_agent_dispatcher(), get_room_token_issuer(), Built once at startup (app lifespan); None when LiveKit is not configured or…, Built once at startup (app lifespan); None when LiveKit is not configured or…, AgentDispatcher, AgentDispatchError (+45 more)

### Community 41 - "Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.12
Nodes (15): 11. Live verification (waiting on the owner), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Known Issues, Links (+7 more)

### Community 42 - "test_error_handling.py"
Cohesion: 0.27
Nodes (10): error_of(), test_app_error_returns_standard_shape(), test_auth_error_sends_bearer_challenge_and_specific_code(), test_crash_details_shown_only_in_debug(), test_crash_returns_generic_500_without_details(), test_database_unreachable_returns_503(), test_integrity_error_returns_generic_conflict(), test_malformed_json_returns_readable_validation_error() (+2 more)

### Community 43 - "run_scenario"
Cohesion: 0.20
Nodes (9): Clip, run_scenario(), _Agent, _Mic, Stands in for the microphone: nothing is played or waited for, only counted., Speaks (is loud) once the mic has said `after` clips., test_an_agent_that_never_answers_has_no_delay(), test_an_agent_that_speaks_during_the_pause_is_early() (+1 more)

### Community 44 - "Blind ranking"
Cohesion: 0.05
Nodes (40): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-history-backend-senior, Setup long-job-description-frontend-junior, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup notes-designer-mid, Setup notes-devops-senior (+32 more)

### Community 45 - "test_speech.py"
Cohesion: 0.08
Nodes (27): 5. What can go wrong, Review, test_any_other_speak_request_failure_is_a_server_error_not_a_crash(), test_every_configurable_encoding_has_a_media_type(), test_a_transcription_fills_every_result_field(), test_a_vendor_failure_is_an_llm_error_with_its_attempts(), answered(), assert_hidden() (+19 more)

### Community 46 - "test_transcribe.py"
Cohesion: 0.12
Nodes (15): code(), fixture, parametrize, An owner with a started backend interview: (owner, session_id)., started(), test_a_blank_transcript_is_no_speech(), test_a_disallowed_type_or_mismatched_signature_is_415(), test_a_reported_duration_over_125_s_is_too_long() (+7 more)

### Community 47 - "test_config.py"
Cohesion: 0.07
Nodes (34): Acceptance criteria trace, Baseline (Step 1, measured 2026-11-29, branch feat/restructure-ai-module), Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Settings refactor (grouped, owned by their users), Legacy-key test cases removed in Step 10 (AC10) (+26 more)

### Community 48 - "test_context.py"
Cohesion: 0.07
Nodes (42): prompt_template(), The conversion of a prompt's text (`prompts_registry.py` reads the files) into…, The system message from a prompt's `{{name}}` text, then the history through a…, ChatPromptTemplate, 7. What surprised me, Eval log, functools, langchain_core_prompts (+34 more)

### Community 49 - "4. How it works"
Cohesion: 0.11
Nodes (20): _default_request_id(), _merge_request_fields(), Any, Replaces the value of every sensitive key (see SENSITIVE_KEYS) before anything…, Dev console: time, level, short request id, logger, event, then one aligned…, ReadableRenderer, redact_sensitive(), _redacted() (+12 more)

### Community 50 - "FollowUpGap"
Cohesion: 0.10
Nodes (40): _json(), Criterion, FollowUpGap, The one clear gap a follow-up targets. Closed, so the write call gets app data,…, What the score call rates, 1 to 5. Which ones apply depends on the question's…, allowed_gaps(), The type-specific rules the parsers and prompts share (AF2): which follow-up…, The gaps a follow-up on this question may name. None (an untyped question)… (+32 more)

### Community 51 - "test_reply_contract.py"
Cohesion: 0.08
Nodes (42): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 9. Go deeper / Still open, Learn: Follow-up questions (decide / write split), Acceptance Criteria (+34 more)

### Community 52 - "test_guards.py"
Cohesion: 0.13
Nodes (20): CurrentUserDep, admin_role(), _assert_401(), authenticated(), parametrize, read_and_read_self(), test_bad_tokens_are_token_invalid(), test_expired_token_is_token_expired() (+12 more)

### Community 53 - "test_context_strategies.py"
Cohesion: 0.17
Nodes (37): 5. What can go wrong, decide(), fu(), full(), inputs(), Follow-up k on main question i., test_a_follow_up_write_call_states_the_follow_up_and_its_gap(), test_a_maximum_interview_stays_under_the_limit_and_beats_full_history_once_it_outgrows_the_window() (+29 more)

### Community 54 - "test_start_llm.py"
Cohesion: 0.18
Nodes (19): assert_unavailable(), call_lines(), llm_lines(), parametrize, The `llm_call` lines only (the call layer's `retry_wait` / `retry_giveup`…, result(), stored_questions(), test_a_provider_error_fails_the_start_after_the_call_layer() (+11 more)

### Community 55 - "test_job_url.py"
Cohesion: 0.14
Nodes (37): 5. What can go wrong, fail(), error(), import_url(), _post(), long_posting(), page(), paste() (+29 more)

### Community 56 - "Slices in detail"
Cohesion: 0.12
Nodes (15): AF0: Spike: marking format parts, AF1: Question types and the planned mix, AF3: Format breakdown in feedback, AF4: Drill mode, AF4a: Drill in the backend, AF4b: Drill page, AFP1: Drill in the live call, AFP2: Progress per format (+7 more)

### Community 57 - "interviews_report.py"
Cohesion: 0.07
Nodes (63): Call, group_requests(), _int(), NamedTuple, The events of each request, oldest request first (the id is on every line of…, The requests that logged this session, oldest first: the start, then one…, One `llm_call` line, with the size the context builder estimated for its input…, One HTTP request that touched an interview: the start, or one answer. (+55 more)

### Community 58 - "test_decide_typed.py"
Cohesion: 0.15
Nodes (29): StrEnum, VariantHint, PlannedQuestion, NamedTuple, inputs(), AF2: the decide call applies the thread's type: a gap the type may not name is…, reply(), run() (+21 more)

### Community 59 - "test_feedback_turn.py"
Cohesion: 0.15
Nodes (32): 5. What can go wrong, assert_redacted(), Clock, generations(), generator(), End-of-interview feedback on the LangChain call layer (U3b1 step 16, FR8, AC8,…, Uses up the budget on its first call, so a retry would start with less than…, A chat model with the tracer riding on it as the factory attaches it, over a… (+24 more)

### Community 60 - "test_rag_evals.py"
Cohesion: 0.10
Nodes (37): build_sheet(), filter_baseline(), _print_retrieval_row(), Collection, Exception, _ranking(), _rating(), One block per setup with each arm's question set under a neutral label in a… (+29 more)

### Community 61 - "interviews_utils.py"
Cohesion: 0.11
Nodes (30): interviewer_input_messages(), interviewer_values(), job_description_block(), main_numbers(), NamedTuple, Random, QuestionTurn, One answered question as the interviewer LLM sees it (reactions are app copy,… (+22 more)

### Community 62 - "Rules"
Cohesion: 0.09
Nodes (20): caveman, Example output, How to invoke, See also, What it does, 1. Answer first, 2. Kill ceremony, 3. Short word (+12 more)

### Community 63 - "prompts_sync.py"
Cohesion: 0.10
Nodes (27): PromptEntry, PromptRegistry, PromptSource, check(), main(), promote(), push(), Any (+19 more)

### Community 64 - "Grader"
Cohesion: 0.16
Nodes (23): feedback_trace_output(), What came out next to what was wanted: the verdict, the overall against its…, case(), Grader, A fake provider: scores every criterion `value`, quoting the start of each…, _result(), run_feedback_case(), test_a_case_in_its_band_passes_every_check() (+15 more)

### Community 65 - "test_retrieval_service.py"
Cohesion: 0.11
Nodes (48): How an interview's reference notes were picked: ranked by meaning against the…, RetrievalMode, 5. What can go wrong, EmbedCall, NamedTuple, competencies(), embedder_for(), RetrievalService.retrieve with the candidate profile's query (resume-aware-… (+40 more)

### Community 66 - "test_feedback_contract.py"
Cohesion: 0.19
Nodes (32): assess_evidence(), FeedbackThread, parse_score_reply(), The pre-check, before any LLM call: enough main questions have a real answer to…, The score call's closed JSON, checked against the interview it scored. Raises…, One main question with its follow-ups and every answer: what one set of scores…, parametrize, question_json() (+24 more)

### Community 67 - "test_profile_routes.py"
Cohesion: 0.11
Nodes (35): 5. What can go wrong, Synthetic résumé data and the scripted model shared by the profile tests (no…, resume_docx(), resume_pdf(), body_profile(), parametrize, The profile routes end to end: scripted model behind the real tracing wrapper,…, Swagger UI builds its request from the OpenAPI schema. Declared as a url-… (+27 more)

### Community 68 - "test_retrieval_case_set.py"
Cohesion: 0.16
Nodes (42): case_set_problems(), _is_short_items(), _label_problems(), posting_cases(), The raw case of every posting, and the summary case of each posting that has a…, What is wrong with the labelled set, one message each (empty = fine). With…, Every expected and distractor note exists and is eligible for the case's role…, 5. What can go wrong (+34 more)

### Community 69 - "test_live_summary.py"
Cohesion: 0.10
Nodes (47): _counts(), _left_out_reason(), lines_since(), LiveSummary, LiveUsage, main(), _models(), _ms() (+39 more)

### Community 70 - "auth_dependencies.py"
Cohesion: 0.04
Nodes (83): ConflictError, ForbiddenError, InvalidCredentialsError, TokenExpiredError, TokenMissingError, UnauthorizedError, hash_password(), verify_password() (+75 more)

### Community 71 - "test_job_url_utils.py"
Cohesion: 0.11
Nodes (41): extract_job_text(), job_term_hits(), looks_like_job_posting(), pasted_job_text(), The posting as plain text, or None when the page has too little text to be one…, A page the candidate copied from their own browser (for sites that block our…, How many different job-ad terms the text contains; repeats count once., At most `limit` characters, cut at the last whitespace so no word is split;… (+33 more)

### Community 72 - "interviews_report_render.py"
Cohesion: 0.08
Nodes (48): Metric, One number with its meaning. `fraction` (0..1) draws a meter in the HTML;…, _cell_class(), _heading(), _html_block(), _html_header(), _html_item(), _html_list_card() (+40 more)

### Community 73 - "test_chat_stream.py"
Cohesion: 0.12
Nodes (34): 1. Why it exists, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 9. Still open, Learn: the interview calls on LangChain (U3b1), anyio_backend(), _ClosingStreamClient (+26 more)

### Community 74 - "test_live_token.py"
Cohesion: 0.08
Nodes (25): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+17 more)

### Community 75 - "InputCase"
Cohesion: 0.05
Nodes (51): Every (path, variant) pair, variant None for a single route., InputCase, What an interview gives retrieval to rank with (U5n): a job description, a…, load_generation_profiles(), load_grouped_setups(), A U5n setup that can't be built; the message starts with the setup id., The U5n set, sorted by id: the shared and U5a setups (with a job description,…, The synthetic profile of each setup (arms D and E), validated by the same… (+43 more)

### Community 76 - "Implementation: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gates for you, Implementation: Résumé upload and candidate profile (Slice 8c), Known Issues, Links (+7 more)

### Community 77 - "U3b1 stage 4 (feedback on LangChain, structured score) vs. the baseline"
Cohesion: 0.08
Nodes (20): Failures, Scores, Should this be the new baseline?, U3b1 stage 2 (decide on LangChain, structured output) vs. the baseline, Why it may have improved, Failures, Langfuse nesting (spec assumption to verify), Scores (+12 more)

### Community 78 - "test_feedback_evals.py"
Cohesion: 0.12
Nodes (26): check_feedback(), The case's labels against what came out. Check names stay stable: Langfuse…, main(), Step 8 of the feedback plan: the feedback eval task (`--task feedback`). The…, run_main(), scores_on(), test_a_canary_check_without_any_text_fails_instead_of_passing_vacuously(), test_a_case_scored_when_it_should_not_have_been_points_at_the_pre_check() (+18 more)

### Community 79 - "ErrorResponse"
Cohesion: 0.03
Nodes (68): ErrorResponse, Affected Files & Patterns, Blockers & Resolutions, Implementation Notes (added during /implement), Implementation Plan: Error Handling, Overview, Project Rules Applied, Ready to Implement (+60 more)

### Community 80 - "interviews_feedback_service.py"
Cohesion: 0.10
Nodes (29): FeedbackFailedError, FeedbackInProgressError, FeedbackNotFoundError, InterviewNotCompletedError, The LLM could not produce valid scores in time: nothing partial is returned;…, log_feedback_summary(), How one generation ended (generated, insufficient, failed) and what it cost.…, InterviewFeedback (+21 more)

### Community 81 - "FakeProvider"
Cohesion: 0.14
Nodes (33): FakeProvider, long_case(), main(), noted(), reply(), run_case(), test_a_langfuse_outage_does_not_change_the_write_run(), test_a_negative_pause_is_refused() (+25 more)

### Community 82 - "decision"
Cohesion: 0.12
Nodes (37): 5. What can go wrong, Deviations from Plan, decision(), hints_of(), labelled_cases(), last_line(), mentions(), The hints on one case's result in Langfuse. (+29 more)

### Community 83 - "Slices in detail"
Cohesion: 0.09
Nodes (21): AI Engineering Learning Path (Cuewise), Build order: "Chat with the interviewer", Build order: scoring, retrieval and tools, How to make it stick, Later stages (after the core is solid), `learnings.md` template (tutorial style), Progress, Slice 10: Provider fallback chain (+13 more)

### Community 84 - "topic_order_verdicts"
Cohesion: 0.21
Nodes (16): U5d: which input cases keep the topic-order prompt, from the blind ranking of…, topic_order_verdicts(), parametrize, ranked(), U5d: which input cases keep the topic-order prompt, from the blind ranking of…, group -> (setups O is first in, setups S is first in); returns (firsts, groups)., test_a_resume_case_that_is_behind_blocks_the_shared_prompt_even_if_the_pool_is_won(), test_a_tie_or_a_loss_keeps_the_shipped_prompt() (+8 more)

### Community 85 - "test_follow_ups.py"
Cohesion: 0.15
Nodes (24): question_count_for_minutes(), Main questions that fit `minutes` at `rate` minutes each (a main question and…, Deviations from Plan, answers(), follow_up_json(), Follow-up questions through the answer endpoint: the decide call suggests, the…, Answer whatever is asked until the interview completes; returns every answer…, rows() (+16 more)

### Community 86 - "Feature: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: SSE Streaming of the Interview Turn (Slice 4), Goal, Non-Functional, Out of Scope (+3 more)

### Community 87 - ".build"
Cohesion: 0.12
Nodes (46): estimate_tokens(), Any, How many oldest entries may be dropped; everything else is required., Evidence, Step 4 of the feedback plan: what the score and write calls send, through the…, score_inputs(), scored(), test_a_question_that_is_only_a_tag_still_sits_inside_the_fence() (+38 more)

### Community 88 - "test_agent_call.py"
Cohesion: 0.05
Nodes (86): 5. What can go wrong, 5. What can go wrong, 7. What surprised me, Let every ready task run (a few loop turns), so a test sees the effect of the…, settle(), parametrize, `InterviewCall`: the live agent's rules, with fake ports and a hand-advanced…, The candidate's text reaches the call `after` seconds after the last question… (+78 more)

### Community 89 - "interviews_summary_evals.py"
Cohesion: 0.19
Nodes (20): Check, _dataset_items(), load_summary_cases(), _print_case(), _print_summary(), Any, BaseModel, Namespace (+12 more)

### Community 90 - "test_prompt_store.py"
Cohesion: 0.14
Nodes (31): 5. What can go wrong, BlockingClient, LangfusePrompt, PromptSource, The prompt store: which text a route sends, from Langfuse when it matches a…, What `get_prompt` returns for a text prompt: its text and version., A Langfuse that hangs until released: what an unreachable server looks like to…, served() (+23 more)

### Community 91 - "Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Eval log, Learn: Rubrics, scoring and an LLM as the judge (Slice 6: end-of-interview feedback)

### Community 92 - "Cuewise BE — Project Instructions"
Cohesion: 0.14
Nodes (13): About the Project, AI Engineering Guidelines, Architecture: Modular, Feature-Driven, Code Principles, Common Commands, Cuewise BE — Project Instructions, Don'ts, FastAPI Best Practices & Standards (+5 more)

### Community 93 - "test_settings_base.py"
Cohesion: 0.08
Nodes (49): check_env_file(), env_names(), load_subgroups(), Any, BaseModel, Path, Self, Build the group from the environment and `env_file`; `None` reads the… (+41 more)

### Community 94 - "Langfuse Observability"
Cohesion: 0.20
Nodes (9): 1. Assess Current State, 2. Verify Baseline Requirements, 3. Run and Self-Audit the Traces (required), 4. Explore Traces With the User, Always Explain Why, Common Mistakes, Langfuse Observability, Multi-agent systems (subagent dispatch) (+1 more)

### Community 95 - "rubric_version"
Cohesion: 0.11
Nodes (19): The rubric these threads are scored with, stored on the feedback row., rubric_version(), Spec Requirements -> Implementation, Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Edge Cases (+11 more)

### Community 96 - "Implementation: U8f — Live call screen"
Cohesion: 0.11
Nodes (18): 6. Hands-on live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: U8f — Live call screen (+10 more)

### Community 97 - "test_knowledge_ingest.py"
Cohesion: 0.13
Nodes (33): log_embedding_call(), One line per embedding call (ingest or retrieval): metadata only, never the…, _embed(), ingest_corpus(), IngestCounts, IngestError, Exception, NamedTuple (+25 more)

### Community 98 - "load_registry"
Cohesion: 0.11
Nodes (32): load_registry(), Path, StrEnum, _read(), Status, Plan Review, _entry(), ok() (+24 more)

### Community 99 - "InterviewCall"
Cohesion: 0.06
Nodes (50): InterviewCall, Played, NamedTuple, The opening line, then the question as saved. Both can be spoken over; only…, A final transcript of the candidate's speech (`speech_ended_at`: when it ended,…, While the candidate is speaking the timer waits, so a long answer is never cut…, Numbers for the call's usage line, never what was said: wait phrases heard,…, The candidate left: gathered speech is dropped; a turn already submitted is… (+42 more)

### Community 100 - "check_prompts"
Cohesion: 0.10
Nodes (34): The hash the registry stores: of the LF text, so a CRLF checkout hashes the…, text_sha256(), check_prompts(), PromptCheckError, Exception, One or more prompts cannot be sent; the message lists each one., Raises PromptCheckError naming every file, hash, variable or route problem in…, 2. What it is (+26 more)

### Community 101 - "stored_scores"
Cohesion: 0.14
Nodes (21): BaseModel, The scores and evidence from the score call, then the text. Read back through…, The validated scores with their questions' text and category, ready to store…, _RawEvidence, stored_scores(), StoredEvidence, StoredQuestion, StoredResult (+13 more)

### Community 102 - "test_profile_read_resume.py"
Cohesion: 0.07
Nodes (72): _content(), _escape(), _fill(), Image, make_docx(), make_pdf(), plain_zip(), Synthetic résumé files written in code: the tests and the profile eval build… (+64 more)

### Community 103 - "interviews_live_turn_dependencies.py"
Cohesion: 0.13
Nodes (16): build_live_turn_service(), open_unit(), ChatModel, Builds the live turn service for the agent worker, with no FastAPI request…, LiveUnit, NamedTuple, UUID, VoiceEvent (+8 more)

### Community 104 - "QuestionType"
Cohesion: 0.15
Nodes (34): ThreadTurn, parse_format_parts_reply(), QuestionType, 5. What can go wrong, build(), AF2: a typed interview's score call sends feedback_score_v4 with the rubric of…, system_and_user(), test_a_mixed_interview_lists_all_five_types() (+26 more)

### Community 105 - "test_create_interview.py"
Cohesion: 0.10
Nodes (29): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+21 more)

### Community 106 - "Implementation: Follow-up Questions (decide / write split)"
Cohesion: 0.14
Nodes (13): 12. Measure, tune, document, Changes Made, Current Step, Deviations from Plan, Implementation: Follow-up Questions (decide / write split), Known Issues, Links, Open Questions (+5 more)

### Community 107 - "Langfuse Dataset Construction"
Cohesion: 0.12
Nodes (13): Critical Rules, Langfuse Dataset Construction, Primary Guide, Workflow, 1. Determine Online or Offline, 2. Establish the Metric Set, 3. Implement and Verify, Setting up evals (+5 more)

### Community 108 - "parse_log"
Cohesion: 0.09
Nodes (30): _json_event(), LogEvent, parse_log(), Reading the app's own log back: what each request did for an interview, from…, Old text lines: `llm_call a=1 b=2` -> ("llm_call", [("a", "1"), ("b", "2")]).…, Reads both log formats, so a log that rotated mid-change (`app.log.1` text,…, _split_fields(), _text() (+22 more)

### Community 109 - "Feature: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Decisions, Edge Cases, Feature: Résumé upload and candidate profile (Slice 8c), Functional, Goal (+7 more)

### Community 110 - "run_cases"
Cohesion: 0.09
Nodes (30): _evaluation(), git_commit(), Any, CompletedProcess, Score, Run every case once, in order, as one Langfuse experiment run; whatever the run…, The short commit hash, `-dirty` when the working tree has changes, `unknown`…, run_cases() (+22 more)

### Community 111 - "test_answer_stream.py"
Cohesion: 0.03
Nodes (68): Save one whole turn in one commit: advance the session, the answer, the…, AnswerOut, Deviations from Plan, 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself (+60 more)

### Community 112 - "Learn: marking format parts (AF0 spike)"
Cohesion: 0.11
Nodes (17): AF0: can the model mark format parts? Results, Cost, Results per repeat, Setup, The stop rule, What it means for AF3, What was not done, Where the model and the labels disagree (+9 more)

### Community 113 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 114 - "Implementation: Live call in the interview room's UI"
Cohesion: 0.11
Nodes (18): Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Live call in the interview room's UI (+10 more)

### Community 115 - "ReferenceNote"
Cohesion: 0.27
Nodes (16): merge_note_rankings(), A note an interview was given: what the question writer sees (competency and…, The quota merge: job-description notes first, then at most `profile_slots`…, ReferenceNote, names(), ranked(), merge_note_rankings: the quota merge of the job-description and profile…, Notes named by single letters, ranked in the given order with falling scores. (+8 more)

### Community 116 - "Implementation: U5d — Focus the questions"
Cohesion: 0.10
Nodes (19): 4 (done) → waiting for the maintainer, Baseline Failures, Check results, Current Step, Debug Log, Implementation: U5d — Focus the questions, Known Issues, Links (+11 more)

### Community 117 - "The fundamentals"
Cohesion: 0.13
Nodes (15): 10. Evaluation (the most important one), 11. Rubrics, scoring and LLM-as-judge, 12. Embeddings and retrieval (RAG), 13. Tool use and agents, 1. How an LLM call actually works, 2. Context management, 3. Prompt engineering as engineering, 4. Structured output and validation (+7 more)

### Community 118 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 119 - "run_feedback_case"
Cohesion: 0.15
Nodes (19): criterion_spread(), feedback_hints_for(), feedback_scores_for(), FeedbackCaseResult, level_gap_check(), _print_case(), ChatModel, The pair's check, or None when there is nothing to compare: no pair, or either… (+11 more)

### Community 120 - "interviews_rag_evals.py"
Cohesion: 0.05
Nodes (75): Local time, as the Langfuse list shows the run's start: the name and the…, run_stamp(), _arm_pins(), _arm_plan(), ArmInterview, ArmSummary, competencies_of(), _eval_session_id() (+67 more)

### Community 121 - "Blind ranking"
Cohesion: 0.09
Nodes (21): Blind ranking, Setup complete-behavioral-junior+resume, Setup long-job-description-frontend-junior+resume, Setup near-empty-data-intern+resume, Setup strong-backend-mid-no-jd+resume, Setup strong-backend-mid+resume, X, X (+13 more)

### Community 122 - "Feature: Agentic Workflow v2 (debug, review-feature, gated loop)"
Cohesion: 0.14
Nodes (15): Overview, Project Rules Applied, Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Agentic Workflow v2 (debug, review-feature, gated loop), Functional (+7 more)

### Community 123 - "test_retrieval_eval.py"
Cohesion: 0.13
Nodes (29): corpus(), embedder(), labelled(), lf(), fixture, quiet(), `run_retrieval` as a Langfuse experiment run (langfuse-experiments Step 5;…, `_retrieval_cases` (the set used when no cases are passed) is the small… (+21 more)

### Community 124 - "failed"
Cohesion: 0.08
Nodes (30): pause_for(), Seconds to wait between cases: what `--pause-seconds` asked for, else the…, Slice 6: Feedback and scoring, Skills Consulted, Acceptance Criteria, Blockers, Constraints, Edge Cases (+22 more)

### Community 125 - "test_context_controller.py"
Cohesion: 0.36
Nodes (10): candidate_messages(), noted(), run(), test_a_bad_note_is_dropped_the_question_kept_and_nothing_retried(), test_a_too_large_context_ends_the_start_without_calling_the_llm(), test_a_valid_note_is_stored_and_shown_in_later_ledgers(), test_no_note_without_one_in_the_reply_or_for_the_final_answer(), test_notes_never_appear_in_responses_or_logs() (+2 more)

### Community 126 - "Implementation: AF1 — Question types and the planned mix"
Cohesion: 0.11
Nodes (17): 1. The plan helper, Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Implementation: AF1 — Question types and the planned mix, Known Issues (+9 more)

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
Cohesion: 0.10
Nodes (19): Baseline Failures, Changes Made, Check results, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: C2 — Custom Interviewer page (+11 more)

### Community 131 - "test_request_context.py"
Cohesion: 0.12
Nodes (9): fastapi_responses, anyio_backend(), anyio, fixture, parametrize, test_a_log_line_after_the_request_is_outside_it(), test_concurrent_requests_and_streams_keep_their_own_context(), test_request_id_header_sent_exactly_once() (+1 more)

### Community 132 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 133 - "4. How it works"
Cohesion: 0.13
Nodes (24): _docx_lines(), paragraph(), table(), _docx_run_visible(), _effective(), _find_columns(), _hex_lightness(), _in_reading_order() (+16 more)

### Community 134 - "profile_reply.py"
Cohesion: 0.07
Nodes (38): clean_profile(), fit(), ModelProfile, ModelProject, ModelRole, BaseModel, The contract for the profile-extraction reply, and the check that enforces it.…, A schema-valid reply made safe to store: trimmed and cut to the caps, blanks… (+30 more)

### Community 135 - "Blind ranking"
Cohesion: 0.05
Nodes (37): Blind ranking, Setup complete-behavioral-junior, Setup long-job-description-frontend-junior, Setup near-empty-data-intern, Setup notes-designer-mid, Setup notes-devops-senior, Setup notes-fullstack-mid, Setup notes-mobile-mid (+29 more)

### Community 136 - "get_logger"
Cohesion: 0.10
Nodes (35): BaseTransport, get_logger(), Logger, AsyncBaseTransport, 5. What can go wrong, structlog, parametrize, The logging pipeline (U1 structlog): what actually lands in the log file and on… (+27 more)

### Community 137 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 138 - "test_live_caller.py"
Cohesion: 0.14
Nodes (14): struct, nearest_rank(), Result, anyio_backend(), fixture, The parts of the scripted caller (live_caller.py) that need no room: the WAV…, Every reading is later than the one before, so "before" and "after" never tie., test_every_pause_is_in_range_and_a_pause_answer_has_no_wait_phrase() (+6 more)

### Community 139 - "Langfuse Implementation Notes"
Cohesion: 0.18
Nodes (10): Annotation queues, Annotation target: OBSERVATION versus TRACE, Common gotchas, Credentials, Error Analysis, Langfuse Implementation Notes, Primary Guide, Prompt fixes (+2 more)

### Community 140 - "interviews_knowledge_utils.py"
Cohesion: 0.04
Nodes (81): Splitting a note's body into its `##` sections with LangChain's…, Each `##` heading's text; text before the first `##` (the `#` title) has no…, split_sections(), NoteSource, Where a note's content came from. A model grounding a model on its own drafts…, main(), _parser(), ArgumentParser (+73 more)

### Community 142 - "test_reference_note_context.py"
Cohesion: 0.22
Nodes (16): first_user(), inputs(), _max_note(), anyio, parametrize, Reference notes in the question writer's input (knowledge-base-rag Step 9;…, test_a_follow_up_write_gets_no_notes_and_the_plain_prompt(), test_a_main_question_write_gets_the_notes_after_the_job_description_in_rank_order() (+8 more)

### Community 143 - "Feature: Context Management for the Interview LLM Calls"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Context Management for the Interview LLM Calls, Functional, Goal, Non-Functional (+6 more)

### Community 144 - "Implementation: T1 — Time-based interviews"
Cohesion: 0.13
Nodes (14): Baseline Failures, Changes Made, Current Step, Debug Log, Implementation: T1 — Time-based interviews, Known Issues, Links, Open Questions (+6 more)

### Community 145 - "Langfuse v4 project migration"
Cohesion: 0.25
Nodes (7): Choose the execution mode, Langfuse v4 project migration, Migrate evaluators, Migrate exports, Migrate the codebase, Sources of truth, Validate and report

### Community 146 - "Judge Calibration"
Cohesion: 0.29
Nodes (6): 1. Prepare the calibration, 2. Run the calibration, 3. Review the results, 4. Iterate until the judge is approved, 5. Deploy the approved judge, Judge Calibration

### Community 147 - "SafeFetcher"
Cohesion: 0.09
Nodes (18): Response, Scheme, credentials, port and every resolved address. Returns the address to…, One hop: a page, or the redirect's Location to check next., SafeFetcher, get_job_url_controller(), get_job_url_service(), get_page_fetcher(), Depends (+10 more)

### Community 148 - "Implementation: Langfuse experiments for the interviews evals"
Cohesion: 0.14
Nodes (13): 13. Phase 2 real runs (yours), Changes Made, Current Step, Implementation: Langfuse experiments for the interviews evals, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 149 - "Prompt Engineering"
Cohesion: 0.40
Nodes (4): Adjusting an existing prompt, Model-specific tuning, Prompt Engineering, Universal principles

### Community 150 - "test_write.py"
Cohesion: 0.31
Nodes (16): call_lines(), The blocking write on the LangChain call layer (U3b1 step 5, FR5, AC5, AC10):…, reply(), run(), test_a_context_too_large_makes_no_call(), build(), test_a_follow_up_takes_the_main_questions_category(), test_a_rejected_request_is_not_retried() (+8 more)

### Community 151 - "interviews_retrieve.py"
Cohesion: 0.09
Nodes (24): _Chunk, Nearest, NamedTuple, Protocol, UUID, Vector search as a LangChain retriever (U3b2). A retriever is LangChain's "text…, The search's chunks for `vector`, most similar first, through the retriever., VectorRetriever (+16 more)

### Community 152 - "Implementation: Agentic Workflow v2"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Dry runs (needs the user), Implementation: Agentic Workflow v2 (+8 more)

### Community 154 - "Implementation: U8a — LiveKit spike"
Cohesion: 0.11
Nodes (18): Baseline Failures, Changes Made, Check results, Completed Steps, Debug Log, Findings, Implementation: U8a — LiveKit spike, Known Issues (+10 more)

### Community 155 - "test_start_reference_notes.py"
Cohesion: 0.11
Nodes (30): corpus(), embedder(), has_notes(), notes_on_for_every_case(), fixture, UUID, Reference notes at interview start: retrieved, stored with the interview,…, These tests cover the notes path end to end. U5n ships notes off wherever a job… (+22 more)

### Community 156 - "Langfuse Prompt Migration"
Cohesion: 0.12
Nodes (14): 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure, 3. Present the plan, then create and refactor, 4. Verify, Langfuse Prompt Migration, Prerequisites, 1. Inventory every prompt (before writing any code), 2. Convert templating and decide structure (+6 more)

### Community 157 - "Implementation: Interview Room (backend)"
Cohesion: 0.11
Nodes (17): Baseline Failures, Changes Made, Current Step, Debug Log, Deviations from Plan, Done. Next: `/review-feature`, Implementation: Interview Room (backend), Known Issues (+9 more)

### Community 158 - "Implementation: Interview Feedback and Scoring (Slice 6)"
Cohesion: 0.12
Nodes (15): 9. Review gate (user), Baseline Failures, Changes Made, Completed Steps, Current Step, Implementation: Interview Feedback and Scoring (Slice 6), Known Issues, Links (+7 more)

### Community 159 - "audio_container"
Cohesion: 0.28
Nodes (13): audio_container(), AudioContainer, _has_signature(), StrEnum, Audio rules every speech feature shares: which recording containers are…, Recording containers an upload may arrive in (what browsers' MediaRecorder…, The container of an uploaded recording, or None when its declared type isn't…, parametrize (+5 more)

### Community 160 - "interviews_job_url_utils.py"
Cohesion: 0.14
Nodes (16): _find_posting(), _from_jsonld(), _from_main_content(), _html_to_text(), _plain(), _posting_text(), Turn a fetched job page into plain job-description text (Slice 8b). Pure…, A JSON-LD description is usually HTML, sometimes entity-escaped HTML: unescape,… (+8 more)

### Community 161 - "Implementation: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.17
Nodes (11): Changes Made, Completed Steps, Deviations from Plan, Implementation: Three New Interview Roles (designer, qa, devops), Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 162 - "Implementation Plan: U8c3 — Fallback to the old voice flow"
Cohesion: 0.14
Nodes (13): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U8c3 — Fallback to the old voice flow, Implementation Steps, Overview, Plan Review (+5 more)

### Community 163 - "Feature: U8c3 — Fallback to the old voice flow"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c3 — Fallback to the old voice flow, Functional, Goal, Non-Functional (+6 more)

### Community 164 - "interviews_agent_call.py"
Cohesion: 0.04
Nodes (45): _ms(), Clock, Protocol, StrEnum, VoiceEvent, The live interviewer's rules, with no LiveKit in them (U8b2a): what to say on…, One line per submitted turn: numbers (ms), flags and codes, never what was…, Milliseconds from `start` to `end` (seconds); None when either is unknown. (+37 more)

### Community 165 - "interviews_feedback.py"
Cohesion: 0.22
Nodes (13): _check_lengths(), _has_markup(), parse_write_reply(), NamedTuple, _question_score(), End-of-interview feedback: what the score and write calls must return, and the…, The labelled text the write call is asked for (the parser reads it back…, The write call's text, slot by slot: every section once and in order, list… (+5 more)

### Community 166 - "Implementation: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Baseline Failures, Changes Made, Completed Steps, Current Step, Deviations from Plan, Implementation: LLM as the Interviewer (it asks the questions), Known Issues, Links (+7 more)

### Community 167 - "exception_handlers.py"
Cohesion: 0.13
Nodes (27): app_error_handler(), _error_response(), http_exception_handler(), integrity_error_handler(), operational_error_handler(), Any, BaseException, Exception (+19 more)

### Community 169 - "test_custom_interview.py"
Cohesion: 0.06
Nodes (42): 5. What can go wrong, Baseline Failures, Completed Steps, Current Step, Debug Log, Final gate results, Implementation: C1 — Custom interviews in the backend, Known Issues (+34 more)

### Community 170 - "test_type_evals.py"
Cohesion: 0.23
Nodes (14): build_sheet(), Path, The blind sheet text and its key (row id -> planned type, case, repeat). Rows…, Write the sheet and, beside it, its key; returns the key's path., One run's sheet, `<base stem>.<label><suffix>`, with its key beside it; None…, SheetEntry, write_run_sheet(), write_sheet() (+6 more)

### Community 171 - "Implementation: U8b2b — Repeat, finish on feedback, measure"
Cohesion: 0.07
Nodes (28): Run each sample-rate conversion a call uses once, before any call starts. On…, warm_up_resamplers(), 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me (+20 more)

### Community 172 - "test_knowledge_ingest_cli.py"
Cohesion: 0.21
Nodes (16): Slices in detail, U0: Baselines, U1: structlog, U4: Prompt templates + Langfuse Prompt Management, U5: Improve the current RAG (targeted), U7: LangGraph turn graph + tool use (dropped on 2026-12-06), ingest(), Path (+8 more)

### Community 173 - "RetryPolicy"
Cohesion: 0.03
Nodes (80): Attempted, _Call, _OutOfTime, Logger, T, Run `attempt(remaining_budget)` until it returns or the rules say stop (sync…, The same rules for an async attempt; waits are awaited, so the event loop stays…, Log why a stamped error ends the call. Public for the stream, whose failure… (+72 more)

### Community 174 - "Implementation: U4 Prompt Registry"
Cohesion: 0.13
Nodes (14): 15. User-run checks (waiting on the user), Baseline Failures, Completed Steps, Current Step, Debug Log, Implementation: U4 Prompt Registry, Known Issues, Links (+6 more)

### Community 175 - "Blind ranking"
Cohesion: 0.12
Nodes (16): Blind ranking, Setup complete-behavioral-junior, Setup near-empty-data-intern, Setup profile-injection-backend-mid, Setup profile-mismatch-backend-mid, Setup strong-backend-mid, X, X (+8 more)

### Community 176 - "scrub_contacts"
Cohesion: 0.15
Nodes (19): _appears(), keep(), _normalized(), _phone_or_keep(), Pure helpers of the profile feature: contact scrubbing, résumé reading,…, The text with email addresses and phone numbers replaced by placeholders;…, `item` occurs in `source` as a whole word or phrase, ignoring case and spacing…, scrub_contacts() (+11 more)

### Community 177 - "Feature: U1 structlog (structured JSON logs)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U1 structlog (structured JSON logs), Functional, Goal, Non-Functional (+6 more)

### Community 178 - "live_caller.py"
Cohesion: 0.38
Nodes (11): build_clips(), clock(), main(), part_a(), part_b(), part_c(), _pause(), _phrase() (+3 more)

### Community 179 - "summarize_job_description"
Cohesion: 0.10
Nodes (32): ChatModel, One summary call; see `SummaryOutcome`. A reply that `validate_summary` rejects…, summarize_job_description(), google_api_core, outcomes(), The format-parts call (AF0 step 6): one question, its type and the answer in;…, run(), story_reply() (+24 more)

### Community 180 - "Any"
Cohesion: 0.03
Nodes (71): AbstractContextManager, Any, One step of a trace as Langfuse sees it; `finish` sets its outcome. Safe when…, One trace for one request: everything started inside it (the generations) nests…, Set the output of the trace being built (call it inside `trace()`): what a…, Attach a score to a trace (a bool becomes a Langfuse BOOLEAN). A stable…, Create the dataset if needed and upsert its items (each carries its own `id`,…, The Langfuse text prompt `name` at `label`, or None when tracing is off or the… (+63 more)

### Community 181 - "Feature: AF0 — Spike: marking format parts"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: AF0 — Spike: marking format parts, Functional, Goal, Non-Functional (+7 more)

### Community 182 - "LangChain in Cuewise: a walkthrough from `main.py` to the model call"
Cohesion: 0.15
Nodes (13): chat_messages(), BaseMessage, LangChain messages in our own shape, so the trace reads as role + text., 0. The five LangChain ideas you need, 1. App startup: `main.py`, 2. Building the model: `ai/llm/llm_factory.py`, 4. One turn: `modules/interviews/ai/turn/interviews_turn.py`, 7. Observing the call: `ai/tracing/tracing_chat.py` (+5 more)

### Community 183 - "Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5a — Measure (do the notes help, and is the retrieval eval honest?), Functional, Goal, Non-Functional (+6 more)

### Community 184 - "Implementation: U8c1 — Turn-taking and timing"
Cohesion: 0.10
Nodes (19): on_user_state(), Interrupt what is playing now and anything queued behind it (LiveKit's…, 7. Live run (maintainer), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log (+11 more)

### Community 185 - "test_prompt_sync.py"
Cohesion: 0.20
Nodes (16): parametrize, The prompt sync script (U4 Step 12): push registry versions to Langfuse as…, run(), test_a_langfuse_failure_exits_2_naming_only_the_error_type(), test_a_pushed_version_carries_the_files_text_and_its_hash(), test_a_second_run_pushes_nothing(), test_check_exits_non_zero_on_edited_text_naming_route_and_version_and_writes_nothing(), test_check_reports_a_routed_version_that_was_never_pushed() (+8 more)

### Community 186 - "test_chat_contract.py"
Cohesion: 0.17
Nodes (21): Build, _collect(), Profile, AIMessageChunk, BaseException, BaseModel, Exception, parametrize (+13 more)

### Community 187 - "test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only"
Cohesion: 0.17
Nodes (17): Baseline Failures, Known Issues, Test Results, Baseline Failures, Baseline Failures, budget(), llm_lines(), fixture (+9 more)

### Community 188 - "Platform and DevOps practice"
Cohesion: 0.25
Nodes (7): CI/CD pipelines with safe rollback, Cloud security, backup and recovery, Containers and Kubernetes troubleshooting, Infrastructure as code in practice, Monitoring, alerting and observability, Platform and DevOps practice, Production problems with no obvious cause

### Community 189 - "quote_problem"
Cohesion: 0.10
Nodes (23): normalized_quote_text(), quote_problem(), Case and whitespace don't make a quote different; anything else (words,…, Why a quote can't be shown to the candidate (`quote_length` or…, Baseline Failures, Changes Made, Current Step, Debug Log (+15 more)

### Community 190 - "Implementation: Context Management for the Interview LLM Calls"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Context Management for the Interview LLM Calls, Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 191 - "Implementation Plan: Layered Modules (route -> controller -> service -> repository)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Deviations from the spec (approved by the user; spec.md updated to match), Implementation Plan: Layered Modules (route -> controller -> service -> repository), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 193 - "Implementation Plan: Live call in the interview room's UI"
Cohesion: 0.13
Nodes (14): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: Live call in the interview room's UI, Implementation Steps, Overview, Plan Review (+6 more)

### Community 203 - "Feature: U8c2 — Barge-in"
Cohesion: 0.15
Nodes (12): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c2 — Barge-in, Goal, Non-Functional, Out of Scope (+4 more)

### Community 207 - ".with_structured_output"
Cohesion: 0.15
Nodes (11): Approaches Considered, FakeChatReply, FakeStreamReply, handler(), AIMessage, Any, BaseMessage, BaseModel (+3 more)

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

### Community 234 - "interviews/conftest.py"
Cohesion: 0.02
Nodes (100): Per-user cap on live-token requests. One limiter instance per process (see…, Per-user caps on paid speech calls. One limiter instance per process: every…, RateLimiter, In-memory fixed-window rate limiting for sensitive endpoints. Per process only:…, Count one request for `key`: None when allowed, else whole seconds until its…, get_live_token_limiter(), Tests swap in a fresh limiter so counts never leak between them., get_transcription_limiter() (+92 more)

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

### Community 246 - "Implementation Plan: U8b2a — The agent runs a saved interview"
Cohesion: 0.08
Nodes (22): ChatContext, Approaches Considered, Architecture & Design, Implementation Plan: U8b2a — The agent runs a saved interview, Overview, Plan Review, Project Rules Applied, Ready to Implement (+14 more)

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

### Community 251 - ".validate"
Cohesion: 0.09
Nodes (18): placeholders(), Every problem, each naming the version or route: files, hashes, variables,…, The version `path` (and, for a variant route, `variant`) sends. KeyError for an…, Skills Consulted, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself (+10 more)

### Community 252 - "Feature: U8f — Live call screen"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8f — Live call screen, Functional, Goal, Non-Functional (+6 more)

### Community 253 - "Feature: AI module restructure (`app/ai/` by capability)"
Cohesion: 0.17
Nodes (11): Blockers, Edge Cases, Feature: AI module restructure (`app/ai/` by capability), Goal, Non-Functional, Out of Scope, Problem, Project Conventions (+3 more)

### Community 255 - "test_layers.py"
Cohesion: 0.04
Nodes (73): ast, 1. Why it exists, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+65 more)

### Community 256 - "Feature: Job URL (Slice 8b)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: Job URL (Slice 8b), Functional, Goal, Non-Functional (+6 more)

### Community 257 - "Feature: U8c1 — Turn-taking and timing"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8c1 — Turn-taking and timing, Functional, Goal, Non-Functional (+5 more)

### Community 258 - "Posting"
Cohesion: 0.16
Nodes (21): fill_summaries(), main(), ChatModel, Path, The postings with a summary added where there was none, and one message per…, save_postings(), Gap, Posting (+13 more)

### Community 259 - "InterviewerInputs"
Cohesion: 0.04
Nodes (126): InvalidReplyError, load_object(), Exception, Reading a model's JSON reply: one optional ```json fence around one JSON…, The reply as a JSON object: one optional fence around it, nothing else before…, decide(), ChatModel, UUID (+118 more)

### Community 260 - "test_answer_llm.py"
Cohesion: 0.03
Nodes (68): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: custom interviews in the backend (C1) (+60 more)

### Community 261 - "test_feedback_typed.py"
Cohesion: 0.38
Nodes (11): owner(), fixture, AF2 end to end: feedback for a typed interview uses feedback_score_v4 and…, score_json(), test_a_score_reply_with_another_types_criteria_is_retried_then_the_feedback_fails(), test_a_typed_interview_is_scored_on_each_types_criteria_with_v4_and_rubric_v2(), test_a_typed_interview_with_no_real_answers_makes_no_score_call(), test_the_write_call_is_told_each_questions_type() (+3 more)

### Community 262 - "feedback_score_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 263 - "score_labels"
Cohesion: 0.23
Nodes (15): Adherence of the maintainer's labels to the planned types. A blank label is…, score_labels(), label_all(), labelled(), Collection, The maintainer's pass over the sheet: fill each `Type:` line, keyed by the row…, Label every row with its planned type, except `wrong` (the next type over) and…, sheet_and_key() (+7 more)

### Community 264 - "feedback_score_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 265 - "Implementation: Interview History List (backend)"
Cohesion: 0.14
Nodes (13): Baseline Failures, Completed Steps, Deviations from Plan, Implementation: Interview History List (backend), Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 266 - "Implementation: U5a — Measure (do the notes help, and is the retrieval eval honest?)"
Cohesion: 0.06
Nodes (32): ExtraSetup, A generation-only setup (not a shared eval case): the injection and mismatch…, Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: U5a — Measure (do the notes help, and is the retrieval eval honest?), Overview (+24 more)

### Community 267 - "feedback_write_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 268 - "follow_up_decision_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 269 - "split_wait_phrase"
Cohesion: 0.08
Nodes (36): Stop the line playing now and any queued behind it. True when a line was…, is_repeat_request(), _plain_words(), Lowercase, punctuation (apostrophes too) removed, single spaces: "Didn’t catch…, A short text holding a listed repeat phrase as whole words asks to hear the…, A transcript that ends with a wait phrase ("let me think") gives the words…, split_wait_phrase(), Affected Files & Patterns (+28 more)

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

### Community 293 - "interviews_type_evals.py"
Cohesion: 0.20
Nodes (10): _labels(), NamedTuple, Namespace, AF1's type adherence eval: a blind sheet of the model's typed questions, and a…, `--task type_labels`: score a labelled sheet against its key. Exit 0 when it…, The base path of a run's type sheets: `--sheet` when it was given, else…, run_type_labels(), type_sheet_base() (+2 more)

### Community 294 - "interviewer_v5.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 295 - "interviews_live_turn_service.py"
Cohesion: 0.04
Nodes (108): anyio_to_thread, The same turn as `answer_turn` (same decide, limits and fallbacks), telling the…, ActionKnown, Delta, PhaseChanged, NamedTuple, The turn's final action, sent only once nothing can change it (a follow-up only…, The next chunk of the question being written (shown as it arrives). (+100 more)

### Community 296 - "Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Blockers & Resolutions, Implementation Plan: Knowledge-Base RAG for the Question Writer (Slice 8a), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 297 - "Implementation Plan: U4 Prompt Registry"
Cohesion: 0.10
Nodes (15): Approaches Considered, Blockers & Resolutions, Implementation Plan: U4 Prompt Registry, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+7 more)

### Community 298 - "Implementation: Prompt Registry"
Cohesion: 0.12
Nodes (16): Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: Prompt Registry, Known Issues (+8 more)

### Community 299 - "RecordingClient"
Cohesion: 0.15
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

### Community 303 - "main.py"
Cohesion: 0.08
Nodes (42): build_prompt_store(), health_check(), known_env_names(), lifespan(), FastAPI, Every variable some settings group reads: core, AI and the interviews feedback…, FeedbackSettings, LiveAgentSettings (+34 more)

### Community 304 - "Implementation: U3b1 Interview calls on LangChain"
Cohesion: 0.11
Nodes (16): Baseline Failures, Changes Made, Current Step, Debug Log, Done, Implementation: U3b1 Interview calls on LangChain, Known Issues, Links (+8 more)

### Community 305 - "Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.15
Nodes (12): 11. Corpus review (your gate), then 12. Real runs, Baseline Failures, Changes Made, Current Step, Implementation: Knowledge-Base RAG for the Question Writer (Slice 8a), Known Issues, Links, Open Questions (+4 more)

### Community 306 - "Implementation Steps"
Cohesion: 0.50
Nodes (4): Implementation Steps, Milestone A: reliability and recovery, Milestone B: techniques, Step 0 (setup)

### Community 308 - "test_gateway.py"
Cohesion: 0.11
Nodes (32): BaseModel, What the vendor heard. `text` may be blank (silence); the caller decides what…, `audio` is a whole recording in a container the vendor detects itself (WebM,…, TranscriptionResult, anyio_backend(), _Broken, code_of(), fixture (+24 more)

### Community 309 - "plan_questions"
Cohesion: 0.14
Nodes (33): plan_questions(), UUID, One entry per main question. Shuffled blocks that hold every allowed type once…, 5. What can go wrong, planned(), parametrize, Planned question types through the endpoints (AF1 step 4): the type is decided…, The plan the code should have made for this interview. (+25 more)

### Community 310 - "interviewer_v7_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 311 - "fake_reply"
Cohesion: 0.09
Nodes (35): Carries the app's Tracer on a chat model (`build_chat_model(..., tracer=)`…, TracerHandle, BaseCallbackHandler, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me (+27 more)

### Community 312 - "interviewer_v8.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 313 - "interviewer_v8_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 314 - "Setup complete-behavioral-junior"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior, X, Y

### Community 315 - "test_chat_factory.py"
Cohesion: 0.10
Nodes (25): LlmSettings, ProviderConfig, BaseModel, field_validator, model_validator, Self, One listed provider, resolved from its vendor settings., 4. How it works (+17 more)

### Community 316 - "Feature: U5d — Focus the questions"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U5d — Focus the questions, Functional, Goal, Non-Functional (+6 more)

### Community 317 - "Implementation Plan: Résumé-aware interview (Slice 8d)"
Cohesion: 0.18
Nodes (10): Architecture & Design, Blockers & Resolutions, Decisions (grill-me, 2026-11-14), Deviations during implementation (2026-11-14, see task.md), Implementation Plan: Résumé-aware interview (Slice 8d), Overview, Ready to Implement, Skills Consulted (+2 more)

### Community 318 - "test_list_users.py"
Cohesion: 0.18
Nodes (3): parametrize, test_out_of_range_pagination_is_422(), test_plain_user_is_forbidden()

### Community 319 - "job_description_summary_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 320 - "job_description_summary_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 321 - "test_generation_eval.py"
Cohesion: 0.13
Nodes (32): Read your filled-in sheet, print how often each arm ranked first, then post…, run_ranking(), Test Cases, arm_of(), fill(), generated(), posted(), parametrize (+24 more)

### Community 322 - "Feature: Langfuse experiments for the interviews evals"
Cohesion: 0.17
Nodes (11): Assumptions to verify (external system behaviour), Blockers, Constraints, Edge Cases, Feature: Langfuse experiments for the interviews evals, Goal, Out of Scope, Problem (+3 more)

### Community 323 - "Feature: LLM as the Interviewer (it asks the questions)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Changes to earlier specs, Constraints, Edge Cases, Feature: LLM as the Interviewer (it asks the questions), Functional, Goal (+7 more)

### Community 324 - "Implementation Plan: AF0 — Spike: marking format parts"
Cohesion: 0.20
Nodes (9): Architecture & Design, Blockers & Resolutions, Implementation Plan: AF0 — Spike: marking format parts, Overview, Project Rules Applied, Ready to Implement, Spec Requirements -> Implementation, Testing Strategy (+1 more)

### Community 325 - "parse_profile_reply"
Cohesion: 0.16
Nodes (23): parse_profile_reply(), A JSON-text reply, checked against `RawProfile`, then `clean_profile`. The live…, 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open (+15 more)

### Community 326 - "Setup complete-behavioral-junior+resume"
Cohesion: 0.67
Nodes (3): Setup complete-behavioral-junior+resume, X, Y

### Community 327 - "test_start_with_profile.py"
Cohesion: 0.11
Nodes (26): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+18 more)

### Community 328 - "Setup long-job-description-frontend-junior"
Cohesion: 0.67
Nodes (3): Setup long-job-description-frontend-junior, X, Y

### Community 329 - "Implementation Plan: Context Management for the Interview LLM Calls"
Cohesion: 0.20
Nodes (9): Architecture & Design, Blockers & Resolutions, Implementation Plan: Context Management for the Interview LLM Calls, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 330 - "Implementation Plan: Follow-up Questions (decide / write split)"
Cohesion: 0.20
Nodes (9): Blockers & Resolutions, Implementation Plan: Follow-up Questions (decide / write split), Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+1 more)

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

### Community 335 - "LLMServerError"
Cohesion: 0.05
Nodes (62): EmbeddingKind, EmbeddingSizeError, StrEnum, The embedding contract features code against, separate from the chat model. An…, A vector of another length than configured. Vectors of different sizes can't be…, Gemini embeddings through Google's native `batchEmbedContents` endpoint, over…, LLMServerError, 5xx or a dropped connection: the provider's side failed. (+54 more)

### Community 336 - "Implementation Plan: Job URL (Slice 8b)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Job URL (Slice 8b), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 337 - "interviews_constants.py"
Cohesion: 0.05
Nodes (85): ProfileRequiredError, An interview asked to use the candidate's profile, and there is none to use…, Data, HistorySortColumn, InterviewMode, MessageKind, StrEnum, QuestionSource (+77 more)

### Community 338 - "Setup neither-devops-mid"
Cohesion: 0.67
Nodes (3): Setup neither-devops-mid, X, Y

### Community 339 - "Setup notes-designer-mid"
Cohesion: 0.67
Nodes (3): Setup notes-designer-mid, X, Y

### Community 340 - "Implementation Plan: Split interviews_dependencies.py by responsibility"
Cohesion: 0.20
Nodes (9): Architecture & Design, Goals (standing in for the spec), Implementation Plan: Split interviews_dependencies.py by responsibility, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+1 more)

### Community 341 - "Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted"
Cohesion: 0.14
Nodes (13): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted, Functional, Goal, Non-Functional (+5 more)

### Community 344 - "AgentAudio"
Cohesion: 0.22
Nodes (3): AgentAudio, What the agent's audio track did: when it was loud and for how long. Pure, so…, test_agent_audio_counts_only_loud_frames()

### Community 347 - "How to evaluate an AI feature: from the command to the fix"
Cohesion: 0.10
Nodes (23): notes_fingerprint(), A short id for the ingested notes: changes when any note changes, not when the…, injection_ignored(), 10. Adding an eval for a new AI feature, 1. Know what each task measures, 2. Before you run, 3. Run, 4. Read the output (+15 more)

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

### Community 365 - "Implementation: Split interviews_dependencies.py by responsibility"
Cohesion: 0.14
Nodes (13): Changes Made, Completed Steps, Deviations from Plan, Implementation: Split interviews_dependencies.py by responsibility, Known Issues, Links, Open Questions, Skills Consulted During Implementation (+5 more)

### Community 366 - "Setup strong-backend-mid"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid, X, Y

### Community 367 - "GoogleEmbedder"
Cohesion: 0.03
Nodes (78): Embedder, EmbeddingResult, BaseModel, Protocol, GoogleEmbedder, Any, Response, The top-k eligible notes for one query vector that clear the threshold, most… (+70 more)

### Community 368 - "test_answer_interview.py"
Cohesion: 0.31
Nodes (5): candidate_rows(), UUID, session_uuid(), test_answering_a_question_saves_it_and_moves_to_the_next(), test_full_interview_without_llm_completes()

### Community 369 - "Mic"
Cohesion: 0.38
Nodes (3): Mic, A microphone that never goes silent on the wire: waiting is done by feeding…, Feed silence until `done()` or `timeout` seconds; True when `done()` came first.

### Community 370 - "read_wav"
Cohesion: 0.29
Nodes (7): The PCM of an Aura `linear16` WAV. Parsed by hand: a streamed WAV may carry a…, read_wav(), parametrize, A WAV header the way a streamed response writes it (an unknown data length)…, test_read_wav_refuses_what_it_cannot_play(), test_read_wav_takes_the_audio_even_when_the_declared_length_is_wrong(), wav()

### Community 371 - "Interview Modes Roadmap (Cuewise)"
Cohesion: 0.22
Nodes (8): After the MVP, Build order, Interview Modes Roadmap (Cuewise), P1: Time cap, P2: Follow-ups in custom interviews, Phases, Progress, The rules for this path

### Community 372 - "Implementation Plan: U8b1 — Live token route"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: U8b1 — Live token route, Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 373 - "Setup strong-backend-mid-no-jd+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid-no-jd+resume, X, Y

### Community 374 - "Setup strong-backend-mid+resume"
Cohesion: 0.67
Nodes (3): Setup strong-backend-mid+resume, X, Y

### Community 375 - "Implementation: Job URL (Slice 8b)"
Cohesion: 0.15
Nodes (12): Baseline Failures, Changes Made, Implementation: Job URL (Slice 8b), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+4 more)

### Community 376 - "Langfuse"
Cohesion: 0.09
Nodes (19): Credentials, Discovery, Install, Langfuse CLI Reference, Tips, Skill Feedback, Submission options, 1. Langfuse API via CLI (+11 more)

### Community 377 - "interviewer_v10.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 378 - "interviewer_v9.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 379 - "run_retrieval"
Cohesion: 0.10
Nodes (42): Each active note's roles and levels, by note key: who can be given it (the eval…, CaseKind, StrEnum, distractor_outranks(), load_gaps(), load_postings(), Score, One retrieval case's outcome: the ranking by meaning and its metrics, the… (+34 more)

### Community 380 - "Learn: Turn-taking and timing in a live voice interview (U8c1)"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 8. Check your understanding, 9. Go deeper / Still open, Learn: Turn-taking and timing in a live voice interview (U8c1)

### Community 381 - "test_get_interview.py"
Cohesion: 0.14
Nodes (6): fixture, parametrize, An owner with one started 3-question interview; returns (owner, POST response…, started(), test_detail_returns_the_minutes_or_null(), test_interview_routes_document_error_responses()

### Community 382 - "Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1)"
Cohesion: 0.18
Nodes (10): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: Answer a Question and Get the Interviewer's Reaction (LLM Slice 1), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+2 more)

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
Cohesion: 0.20
Nodes (10): hint_for(), The hint for a failure code (`invalid_reply:<reason>`, `empty_reply`, a…, inspect, parametrize, Hints for feedback failures: where to look first, shown in Langfuse next to the…, reason_codes(), test_a_rate_limit_hint_says_it_is_not_a_quality_problem(), test_every_other_failure_has_a_hint() (+2 more)

### Community 387 - "tests/conftest.py"
Cohesion: 0.03
Nodes (79): bind_log_context(), current_request_id(), _formatter(), _json_renderer(), Path, Writes to whatever `sys.stderr` is at the time of the write (test runners and…, Routes every logger through the processor chain. Safe to call again (tests do):…, Adds fields to every later log line of the current request (or, outside a… (+71 more)

### Community 388 - "U5d: topic order per input case vs U5n's shipped prompts"
Cohesion: 0.33
Nodes (5): Blind ranking per input case (repeat 1, 13 of 14 setups ranked), Langfuse runs, Scores per repeat (run-level means over the 14 setups), U5d: topic order per input case vs U5n's shipped prompts, Verdict

### Community 389 - "Learn: The LLM as the interviewer (Slice 2): prompts, structured output, injection"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 390 - "AF2 (rubric v2 and follow-up gaps per type) vs. the baselines"
Cohesion: 0.22
Nodes (7): AF2 (rubric v2 and follow-up gaps per type) vs. the baselines, Case sets, Failures, How to run (the maintainer), Per-call token change (to fill), Scores, What this shows

### Community 391 - "Learnings: U5d — Focus the questions"
Cohesion: 0.17
Nodes (11): Why a section can't serve as a rubric. Judging an answer needs one Strong and…, _rubric_problems(), 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me / measurements, 8. Check your understanding (+3 more)

### Community 392 - "Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)

### Community 393 - "pytest"
Cohesion: 0.05
Nodes (66): prompt_registry(), The prompt registry: `app/prompts/prompt_registry.json` describes every prompt…, The app's registry, loaded once per process., 5. What can go wrong, pytest, re, Opt-in drift test (U4 AC11): every routed prompt version in Langfuse has the…, test_every_routed_version_in_langfuse_matches_its_repo_file() (+58 more)

### Community 394 - "uuid"
Cohesion: 0.03
Nodes (56): alembic_config, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), downgrade(), Downgrade schema. The `vector` extension stays: other database objects may use…, Primary key for every table (CLAUDE.md IDs rule). UUIDv7 is time-ordered, so… (+48 more)

### Community 395 - "safe_fetch.py"
Cohesion: 0.08
Nodes (19): _decode(), FetchError, is_public_address(), BaseTransport, Exception, Fetch a web page whose address a user chose, without letting that user reach…, Header charset, else a <meta> charset, else UTF-8; never raises (bad bytes…, True only for a globally routable unicast address. (+11 more)

### Community 396 - "build_live_stt"
Cohesion: 0.21
Nodes (13): build_live_stt(), build_live_tts(), The Deepgram plugins the live agent worker plugs into its LiveKit session:…, Streaming transcription for the call; None without a Deepgram key., The interviewer's voice for the call; None without a Deepgram key., livekit_plugins, STT, anyio (+5 more)

### Community 397 - "Implementation: C3 — Feedback on custom interviews"
Cohesion: 0.12
Nodes (16): 9. The baseline comparison (after the maintainer's runs), Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log, Deviations from Plan, Implementation: C3 — Feedback on custom interviews (+8 more)

### Community 398 - "feedback_score_v4.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 399 - "U0 baselines"
Cohesion: 0.17
Nodes (11): AF1 baselines (question types, v17-v19), Before relying on this, Cost, Eval baselines, How to use this file, Live interviews (from `logs/app.log`, before U1), Prompts with no eval baseline (gaps), U0 baselines (+3 more)

### Community 400 - "SettingsGroup"
Cohesion: 0.06
Nodes (33): GoogleSettings, LangfuseSettings, PromptsSettings, Speech-to-text (voice answers). The names do not share a prefix, so each field…, Text-to-speech (the interviewer's voice)., The speech vendor (Deepgram): one key and base URL serve both directions. No…, Where routed prompt text comes from: `repo` sends the app/prompts/ files with…, Tracing: both keys set = on, anything less = off. (+25 more)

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
Cohesion: 0.15
Nodes (12): Blockers, Constraints, Feature: C3 — Feedback on custom interviews, Functional, Goal, Non-Functional, Out of Scope, Problem (+4 more)

### Community 408 - "interviewer_v13_json.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 409 - "Implementation Plan: Résumé upload and candidate profile (Slice 8c)"
Cohesion: 0.17
Nodes (11): Affected Files & Patterns, Blockers & Resolutions, Deviations found during implementation (2026-11-14), Implementation Plan: Résumé upload and candidate profile (Slice 8c), Overview, Project Rules Applied, Ready to Implement, Skills Consulted (+3 more)

### Community 410 - "follow_up_decision_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 411 - "test_log_context.py"
Cohesion: 0.29
Nodes (9): fixture, Log context on real interview requests (U1 structlog, AC4): `session` and…, Every line of the one request whose access line ends with `path_end`., _request_lines(), started(), test_a_request_for_someone_elses_interview_logs_the_id_it_asked_for(), test_a_start_request_logs_the_new_session_and_the_user_on_every_line(), test_a_streamed_turn_logs_its_session_and_user_from_inside_the_stream() (+1 more)

### Community 412 - "test_me.py"
Cohesion: 0.33
Nodes (3): parametrize, test_auth_routes_document_error_responses(), test_me_returns_profile_with_resolved_permissions()

### Community 413 - "test_answer_with_profile.py"
Cohesion: 0.25
Nodes (12): opted_in(), profile_of(), fixture, question_at(), Answer turns of an interview that uses the candidate's profile (resume-aware-…, A user with profile ZZOLD and an interview started with use_profile; returns…, sent(), test_a_follow_up_turn_and_its_decide_call_never_carry_the_profile() (+4 more)

### Community 414 - "test_shipped_corpus.py"
Cohesion: 0.38
Nodes (6): is_rubric_warning(), parametrize, The shipped reference-note corpus (data/knowledge/): valid, broad enough, and…, test_every_role_and_level_has_enough_notes_for_filter_mode(), test_every_shipped_note_is_valid_and_raises_no_warning(), test_shipped_notes_do_not_add_rubric_problems()

### Community 415 - "interviews_agent_main.py"
Cohesion: 0.03
Nodes (87): AgentServer, AgentSession, AgentSessionUsage, attach_events(), on_close(), on_error(), on_participant_left(), spawn() (+79 more)

### Community 416 - "Role"
Cohesion: 0.12
Nodes (37): candidate_profile_block(), profile_query_text(), The candidate profile as interview input: a fenced prompt block and a short…, The profile fenced as data, like the job description. Summaries and…, The profile's short items as one retrieval query. None: nothing to embed., Project, BaseModel, The multipart upload: exactly one part, `file`. Extra form fields are refused. (+29 more)

### Community 417 - "llm"
Cohesion: 0.03
Nodes (111): ChatChain, Ordered `(provider name, chat model)` pairs; the first is the primary., complete_chat(), complete_structured(), Any, ChatModel, NamedTuple, Runnable (+103 more)

### Community 418 - "build_usage_report"
Cohesion: 0.35
Nodes (11): build_usage_report(), Stored LLM usage per interview and question position: numbers and ids only,…, q(), test_an_empty_database_prints_an_empty_report(), test_follow_ups_are_counted_and_their_tokens_shown_by_question_kind(), test_interviews_are_reported_separately(), test_missing_usage_is_a_dash_and_left_out_of_the_sums(), test_no_percentiles_without_llm_turns() (+3 more)

### Community 419 - "test_keyterms.py"
Cohesion: 0.47
Nodes (5): parametrize, test_each_role_list_includes_the_shared_terms_once(), test_each_role_list_stays_well_under_deepgrams_keyterm_limit(), test_every_role_has_keyterms(), test_terms_are_plain_text()

### Community 420 - "FeedbackEvalCase"
Cohesion: 0.10
Nodes (20): feedback_dataset_items(), FeedbackEvalCase, load_feedback_cases(), Any, model_validator, Path, Self, The score prompt versions of these cases, each through the app's own variant… (+12 more)

### Community 421 - "_parse"
Cohesion: 0.40
Nodes (4): attempt(), _parse(), Response, The first channel's best transcript (blank for silence) and the reported audio…

### Community 422 - "sheet_context"
Cohesion: 0.20
Nodes (10): What a ranker judges the questions against: the interview's setup, the full job…, sheet_context(), 7. What surprised me / measurements, Change runs (step 9): skipped by the maintainer's decision (2026-12-04), Decision (step 10, 2026-12-04), Eval log, Fresh sheet (step 8): A vs P, ranked by the maintainer (2026-12-03), Step 7: the new setups, reviewed by the maintainer (2026-12-03) (+2 more)

### Community 423 - "run_main"
Cohesion: 0.60
Nodes (5): good_summary_for_every_case(), run_main(), test_each_case_records_a_summary_generation_with_its_labels(), test_main_runs_every_case_as_one_experiment_run_with_check_scores(), test_the_run_scores_equal_the_console_summary_and_carry_token_usage()

### Community 424 - "Learn: one room UI for Join now and Join live"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 425 - "._generate"
Cohesion: 0.50
Nodes (3): Any, BaseMessage, ChatResult

### Community 426 - "Learn: a provider fallback chain (U3c, built; real-model runs pending)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Eval log (AI features only) (+2 more)

### Community 427 - "Learn: Context management (what to send, and what it costs)"
Cohesion: 0.18
Nodes (10): 1. Why it exists, 2. What it is, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding (+2 more)

### Community 428 - "Feature: U8b1 — Live token route"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Blockers, Constraints, Edge Cases, Feature: U8b1 — Live token route, Functional, Goal, Non-Functional (+6 more)

### Community 429 - "interviews_context.py"
Cohesion: 0.02
Nodes (152): BuiltContext, ContextManager, ContextReport, _log(), NamedTuple, Protocol, `messages` is the rendered payload (token estimate, trace, fingerprint tests);…, Strategy (+144 more)

### Community 432 - "JobRole"
Cohesion: 0.07
Nodes (69): InterviewType, JobRole, Level, EvalSetup, FeedbackEvalSetup, ExtraSetupFields, The startup prompt check: the registry is consistent, and every routed…, decision_values() (+61 more)

### Community 433 - "AI Engineering Upgrade Path (Cuewise)"
Cohesion: 0.22
Nodes (8): After the MVP, AI Engineering Upgrade Path (Cuewise), Build order, How to make it stick, PM1: Notes judge the answers (moved out of U5d on 2026-12-06), Progress, U5c: Eval-gated changes (moved out of U5 on 2026-12-06), U6: Langfuse evaluators (moved after the MVP on 2026-12-06)

### Community 434 - "test_speech_contracts.py"
Cohesion: 0.14
Nodes (16): BaseModel, One spoken clip. `content_type` is what the vendor says the audio is: the…, `text` spoken in the configured voice, as one whole clip., SynthesisResult, attempt(), anyio_backend(), _aura(), _deepgram() (+8 more)

### Community 435 - "Implementation Plan: Three New Interview Roles (designer, qa, devops)"
Cohesion: 0.15
Nodes (11): Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Goals and edge cases (stand-in for the spec), Implementation Plan: Three New Interview Roles (designer, qa, devops), Implementation Steps, Overview, Project Rules Applied (+3 more)

### Community 436 - "PageParams"
Cohesion: 0.06
Nodes (48): Page, page_params(), PageParams, BaseModel, NamedTuple, Query, Offset pagination shared by every list endpoint, so clients see one query…, total() (+40 more)

### Community 438 - "QuestionScore"
Cohesion: 0.11
Nodes (22): compute_overall(), QuestionScore, The mean of every criterion score of every main question, rounded half up to…, Plain, stiff, always valid: built from the stored scores and the score call's…, _template_note(), template_text(), 6. Try it yourself, Blockers & Resolutions (+14 more)

### Community 439 - "pick_reaction"
Cohesion: 0.14
Nodes (14): pick_reaction(), A predefined, neutral acknowledgement for the answer just given; never the same…, Affected Files & Patterns, Architecture & Design, Blockers & Resolutions, Implementation Plan: LLM as the Interviewer (it asks the questions), Implementation Steps, Learning Log (`learnings.md`) (+6 more)

### Community 440 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 442 - "Feature: AF1 — Question types and the planned mix"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Constraints, Defaults written without asking (review), Edge Cases, Feature: AF1 — Question types and the planned mix, Functional, Goal (+7 more)

### Community 443 - "Feature: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Acceptance Criteria, Blockers, Decisions, Edge Cases, Feature: Résumé-aware interview (Slice 8d), Functional, Goal, Known limits (+7 more)

### Community 444 - "Implementation: Résumé-aware interview (Slice 8d)"
Cohesion: 0.12
Nodes (15): Changes Made, Completed Steps, Current Step, Deviations from Plan, Gate: Step 10, real-model runs (yours), Implementation: Résumé-aware interview (Slice 8d), Known Issues, Links (+7 more)

### Community 447 - "Implementation: U8c2 — Barge-in"
Cohesion: 0.10
Nodes (21): call_usage_log_fields(), Any, The fields of the call's one `live_call_usage` line: numbers and model names…, Baseline Failures, Changes Made, Completed Steps, Current Step, Debug Log (+13 more)

### Community 448 - "FakeLangfuse"
Cohesion: 0.06
Nodes (18): Blockers & Resolutions, Implementation Plan: C3 — Feedback on custom interviews, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation, Testing Strategy (+10 more)

### Community 449 - "format_parts_v1.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 451 - "test_evals.py"
Cohesion: 0.13
Nodes (31): load_cases(), Path, as_chat(), case(), console_number(), fixture, A write or stream run writes AF1's type sheets next to `--sheet` (default…, run_stream_case() (+23 more)

### Community 453 - "profile_extract_v1.md"
Cohesion: 0.33
Nodes (5): Constraints, Input, Output, Role, Task

### Community 454 - "Learn: Layered architecture (route -> controller -> service -> repository)"
Cohesion: 0.29
Nodes (6): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 9. Go deeper / Still open, Learn: Layered architecture (route -> controller -> service -> repository)

### Community 455 - "Feature: Knowledge-Base RAG for the Question Writer (Slice 8a)"
Cohesion: 0.13
Nodes (14): Acceptance Criteria, Assumptions to verify, Blockers, Edge Cases, Feature: Knowledge-Base RAG for the Question Writer (Slice 8a), Functional, Goal, Non-Functional (+6 more)

### Community 456 - "U4 (prompt registry, prompts as LangChain templates) vs. the baseline"
Cohesion: 0.33
Nodes (5): Baseline, Failures, Not covered by these runs, Scores, U4 (prompt registry, prompts as LangChain templates) vs. the baseline

### Community 457 - "Langfuse CI/CD"
Cohesion: 0.40
Nodes (4): Checklist, Common Issues, GitHub specific checklist, Langfuse CI/CD

### Community 459 - "._post"
Cohesion: 0.50
Nodes (3): Any, Response, One POST that never waits past the total budget; a non-2xx or failed request…

### Community 460 - "test_llm_fixture.py"
Cohesion: 0.33
Nodes (9): _ask(), parametrize, The `llm` fixture (U3b1): the chat model the app gets serves every task,…, _streamed(), test_a_scripted_error_reaches_the_chat_model_caller_unchanged(), test_one_write_script_serves_blocking_and_streamed_calls_in_order(), test_the_chat_model_routes_by_system_prompt(), test_the_summary_goes_to_its_own_chat_fake() (+1 more)

### Community 463 - "Learn: question types and the planned mix (AF1)"
Cohesion: 0.09
Nodes (21): AF1 (question types and the planned mix) vs. the baselines, Failures, Left to do, Left to do, Round 1 (prompts v14-v16), Round 2 (prompts v17-v19, sharper type definitions), Scores, Scores (+13 more)

### Community 468 - "C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline"
Cohesion: 0.29
Nodes (6): C3 (feedback on custom interviews: fenced questions, `feedback_score_v3` + `feedback_write_v2`) vs. the baseline, Decision, Failures, Scores, The new cases, What this shows

### Community 469 - "Learn: counting barge-in (a candidate cutting a question short)"
Cohesion: 0.22
Nodes (8): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: counting barge-in (a candidate cutting a question short)

### Community 470 - "test_rubric_v2.py"
Cohesion: 0.09
Nodes (38): LevelGroup, Reactions are warmer for people early in their career and briefer for…, The v2 feedback rubric file (AF2): the criteria of each question type, with…, TypedRubric, load_typed_rubric(), Read and validate the per-type feedback rubric (AF2); a bad one fails loudly at…, The anchors of the criteria these question types are scored on, with this level…, feedback_score_v4's values: the same names as v3's, but the criteria and rubric… (+30 more)

### Community 471 - "feedback_score_v3.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 472 - "feedback_write_v2.md"
Cohesion: 0.29
Nodes (6): Capabilities, Constraints, Input, Output, Role, Task

### Community 473 - "Implementation Plan: AF1 — Question types and the planned mix"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Architecture & Design, Blockers & Resolutions, Implementation Plan: AF1 — Question types and the planned mix, Overview, Plan Review, Project Rules Applied (+4 more)

### Community 474 - "AiSettings"
Cohesion: 0.06
Nodes (42): AiSettings, Path, Build every group from the environment and `env_file` (`None`: the environment…, build_embedder(), Embeddings for reference-note retrieval; None without the Google key (notes are…, App, database and auth settings. Every other group lives with its owner: the AI…, Settings, Affected Files & Patterns (+34 more)

### Community 476 - "Implementation: AF2 — Rubric v2 and follow-up gaps per type"
Cohesion: 0.05
Nodes (37): model_validator, Self, The feedback rubric file: ground truth for every score, versioned like a prompt., Rubric, load_rubric(), Path, Read and validate a feedback rubric file; a bad one fails loudly at startup., The anchors of the criteria this interview can be scored on, with this level… (+29 more)

### Community 477 - "Implementation: SSE Streaming of the Interview Turn (Slice 4)"
Cohesion: 0.17
Nodes (11): Changes Made, Deviations from Plan, Implementation: SSE Streaming of the Interview Turn (Slice 4), Known Issues, Links, Open Questions, Skills Consulted During Implementation, Status (+3 more)

### Community 479 - "CandidateProfile"
Cohesion: 0.08
Nodes (46): CandidateProfile, The candidate profile: what a résumé becomes, what is stored, and what the API…, done(), ExpectedProfile, _key(), ProfileScore, BaseModel, NamedTuple (+38 more)

### Community 483 - "Implementation Plan: Langfuse Tracing"
Cohesion: 0.18
Nodes (10): Blockers & Resolutions, Implementation Plan: Langfuse Tracing, Implementation Steps, Overview, Project Rules Applied, Ready to Implement, Skills Consulted, Spec Requirements -> Implementation (+2 more)

### Community 484 - "Learn: Calling an LLM safely (Slice 1, interviewer reaction)"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 3. When to use it, 4. How it works, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open (+1 more)

### Community 486 - "Implementation Plan: T1 — Time-based interviews"
Cohesion: 0.15
Nodes (12): Affected Files & Patterns, Approaches Considered, Blockers & Resolutions, Implementation Plan: T1 — Time-based interviews, Overview, Plan Review, Project Rules Applied, Ready to Implement (+4 more)

### Community 488 - "Learn: Splitting the interviews dependency wiring"
Cohesion: 0.20
Nodes (9): 1. Why it exists, 2. What it is, 3. When to use it, 5. What can go wrong, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Still open (+1 more)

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

### Community 503 - "Learn: Knowledge-base RAG for the question writer (Slice 8a)"
Cohesion: 0.14
Nodes (13): 1. Why it exists, 2. What it is, 3. When to use it, 6. Try it yourself, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Knowledge-base RAG for the question writer (Slice 8a) (+5 more)

### Community 504 - "Learn: Langfuse experiments for the interviews evals"
Cohesion: 0.25
Nodes (7): 1. Why it exists, 2. What it is, 3. When to use it, 7. What surprised me, 8. Check your understanding, 9. Go deeper / Still open, Learn: Langfuse experiments for the interviews evals

### Community 507 - "ReplyAttempts"
Cohesion: 0.13
Nodes (18): Iterate to get `(attempt, seconds_left)` for each reply attempt that may start.…, ReplyAttempts, An extra set of runs (not used for the verdict), Failures, Scores, Still to do, U2 (tenacity) vs. the U0 baseline, Affected Files & Patterns (+10 more)

### Community 513 - "Findings"
Cohesion: 0.40
Nodes (5): Check results, Findings, Project rules, Review, test_minutes_are_listed_and_a_count_interview_has_none()

### Community 516 - "sortable"
Cohesion: 0.40
Nodes (5): fixture, Five sessions stored directly (oldest first), with values that sort differently…, One interview of each status, started in this order: completed, then abandoned,…, sortable(), three_statuses()

### Community 518 - "answered"
Cohesion: 0.67
Nodes (3): answered(), test_answered_count_after_plain_turns(), test_follow_ups_do_not_count_as_answered_questions()

### Community 520 - "lf"
Cohesion: 0.67
Nodes (3): lf(), fixture, A fake Langfuse client and a fixed git state (feedback runs as a Langfuse…

## Knowledge Gaps
- **2289 isolated node(s):** `cuewise-be`, `What it does`, `How to invoke`, `Example output`, `See also` (+2284 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 4528 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **67 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LLMError` connect `LLMError` to `FakeEmbedder`, `InterviewerInputs`, `User`, `errors.py`, `Learn: A speech layer that doesn't leak into features (STT + TTS for the interview room)`, `Completed Steps`, `DeepgramSynthesizer`, `interviews_evals.py`, `llm`, `FakeChatModel`, `interviews_feedback_evals.py`, `interviews_answer_service.py`, `interviews_live_turn_service.py`, `fakes_clients.py`, `RetryPolicy`, `interviews_context.py`, `test_speech.py`, `test_speech_contracts.py`, `summarize_job_description`, `test_gateway.py`, `pick_reaction`, `test_rag_evals.py`, `test_chat_stream.py`, `LLMServerError`, `FakeProvider`, `Feature: U3c — Fallback chain, question bank removal, old LLM layer deleted`, `Cuewise BE — Project Instructions`, `test_knowledge_ingest.py`, `Implementation Plan: Langfuse Tracing`, `interviews/conftest.py`, `Feature: Langfuse Tracing`, `GoogleEmbedder`, `interviews_rag_evals.py`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
- **Why does `Tracer` connect `Tracer` to `test_langchain_behaviour.py`, `FakeEmbedder`, `InterviewerInputs`, `test_ranking_verdict.py`, `User`, `test_summary_evals.py`, `interviews_shared_dependencies.py`, `Completed Steps`, `test_decide.py`, `LLMError`, `test_write.py`, `5. What can go wrong`, `test_feedback_endpoint.py`, `interviews_evals.py`, `InterviewQuestion`, `llm`, `FakeChatModel`, `interviews_feedback_evals.py`, `interviews_answer_service.py`, `test_live_turn_service.py`, `run_main`, `RecordingClient`, `interviews_context.py`, `RetryPolicy`, `main.py`, `summarize_job_description`, `Any`, `fake_reply`, `test_prompt_sync.py`, `test_feedback_turn.py`, `prompts_sync.py`, `FakeLangfuse`, `test_generation_eval.py`, `Feature: Langfuse experiments for the interviews evals`, `test_evals.py`, `Grader`, `test_profile_routes.py`, `test_chat_stream.py`, `test_feedback_evals.py`, `interviews_feedback_service.py`, `interviews_constants.py`, `decision`, `FakeProvider`, `interviews_summary_evals.py`, `test_prompt_store.py`, `test_tracing_routes.py`, `CandidateProfile`, `interviews_live_turn_dependencies.py`, `test_retrieval_eval.py`, `run_cases`, `GoogleEmbedder`, `run_feedback_case`, `interviews_rag_evals.py`, `run_retrieval`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Why does `LLMResult` connect `LLMError` to `._provider_call`, `FakeEmbedder`, `InterviewerInputs`, `test_answer_llm.py`, `Tracer`, `profile_service.py`, `interviews_evals.py`, `llm`, `FakeChatModel`, `interviews_feedback_evals.py`, `interviews_answer_service.py`, `interviews_context.py`, `RetryPolicy`, `Implementation: U3b1 Interview calls on LangChain`, `test_start_llm.py`, `test_usage_of_both_calls_is_summed_and_every_call_logs_metadata_only`, `Grader`, `test_generation_eval.py`, `test_evals.py`, `test_chat_stream.py`, `test_llm_fixture.py`, `test_feedback_evals.py`, `interviews_feedback_service.py`, `interviews_constants.py`, `FakeProvider`, `decision`, `CandidateProfile`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._
- **Are the 35 inferred relationships involving `FakeChatModel` (e.g. with `U3: Migrate to LangChain + provider fallback chain` and `Implementation Steps`) actually correct?**
  _`FakeChatModel` has 35 INFERRED edges - model-reasoned connections that need verification._
- **Are the 59 inferred relationships involving `Tracer` (e.g. with `run_cases()` and `build_chat_model()`) actually correct?**
  _`Tracer` has 59 INFERRED edges - model-reasoned connections that need verification._
- **Are the 66 inferred relationships involving `FakeProvider` (e.g. with `Build order: "Chat with the interviewer"` and `Slice 1: Answer → reply (no streaming)`) actually correct?**
  _`FakeProvider` has 66 INFERRED edges - model-reasoned connections that need verification._
- **Are the 98 inferred relationships involving `JobRole` (e.g. with `FeedbackScoreInputs` and `FeedbackWriteInputs`) actually correct?**
  _`JobRole` has 98 INFERRED edges - model-reasoned connections that need verification._
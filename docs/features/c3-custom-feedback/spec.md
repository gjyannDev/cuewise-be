# Feature: C3 — Feedback on custom interviews

## Problem
A candidate can now start an interview from questions they pasted (C1, C2), but when it ends there is nothing to learn from
it: the API refuses feedback for a custom interview with a 409, and the client sends every path that used to lead to feedback
to the transcript instead. The candidate practised the exact questions they care about and gets no score, no evidence and no
coaching on them.

Feedback for custom interviews also needs care that generated interviews never did. The pasted questions are text the
candidate typed or copied from somewhere else, so they are untrusted. Today the feedback prompts fence the answers as data but send
the question as a plain line, which was fine while a model wrote every question. And Langfuse would store the pasted
questions and the answers to them in the trace, which the path's rule ("pasted questions are never logged") forbids.

## Goal
- A completed custom interview gets the same feedback as a generated one: scores per criterion, verified quotes, the written
  coaching text and the overall score, scored against the candidate's role and level.
- Pasted questions are treated as data in both feedback calls, so an instruction written inside one is not followed.
- Langfuse never stores a custom interview's pasted questions or answers from the feedback calls.
- The client offers feedback for completed custom interviews everywhere it offers it for generated ones.
- Generated interviews still get feedback of the same quality: the existing feedback evals stay within the noise margin of the
  baseline.

## Project Conventions
- Rules consulted: `cuewise-be/CLAUDE.md` (layers, AI rules: prompts are data, structured output, prompt-injection safety,
  privacy, evaluation and the baseline comparison, tests mock the LLM), `docs/interview-modes-roadmap.md` (the path's
  rules and the C3 section, hardened 2026-12-12 by `/slice C3`), the C1 and C2 `learnings.md`, `docs/evals/baselines.md`,
  and the maintainer's memory notes (the maintainer runs evals and compares in Langfuse; defaults over confirmation
  questions; prompts live in one registry as whole files; field guides define each concept).
- Constraints they put on this feature:
  - Route → controller → service → repository. The feedback gate and the choice to redact are service rules. The routes and
    the controller stay thin. LangChain and vendor SDKs stay in `app/ai/` and the feature's `ai/` folder.
  - Prompts are data: the two changed prompts are new files with new registry rows (version, sha256, date, note, variables),
    never edited in place, and the old versions are kept as archived.
  - Pasted text is never in a log line, URL, error message or Langfuse input. Logs keep counts and positions only.
  - This is an AI change, so the covering feedback evals run (the maintainer runs them) against the feedback row of the
    U3b1 table in `docs/evals/baselines.md`, same model, at least 2 repeats. The comparison is written to
    `docs/evals/c3-custom-feedback-vs-baseline.md` and linked from `learnings.md`.
  - Eval data in the repo is synthetic. No real answers or pasted text are committed (personal data).
  - The client is `cuewise-fe`; its docs stay here. Copy lives in `constants.ts`; tests run without jest-dom.
  - No new dependency, setting or migration (`FEEDBACK_RUBRIC_VERSION` and the rubric do not change).

### What the code already shows (graphify, reads)
- **Pasted questions already reach feedback with no new path.** `FeedbackService.generate` reads `list_session_questions`
  and `list_messages`, and `build_threads` (`ai/calls/interviews_feedback.py:79`) makes one thread per main question from
  the stored rows. C1 stored pasted questions as ordinary `InterviewQuestion` rows with the list's single `category`, so the
  score call picks the criteria through `CATEGORY_CRITERIA` as it does for a generated interview.
- **The one backend gate is C1's guard.** `generate` raises `CustomFeedbackUnavailableError` right after the ownership check,
  before the completed check (`interviews_feedback_service.py:140`). The error class is in `core/errors.py:55`, its message
  constant is `CUSTOM_FEEDBACK_UNAVAILABLE_MESSAGE`, the route's docstring names the code, and C1's tests cover it.
- **No job description means no new case.** A custom session has `job_description` and `job_description_summary` null, so the
  score call gets its "there is none" line, as a generated interview without one does.
- **The questions are not fenced today.** The score call sends `Question: …` and `Follow-up: …` lines and only the answers
  sit inside `<answer>` tags; the write call sends `Main question N (category): …` inside `<feedback_scores>`. Both go through
  `neutralize_app_tags`, whose tag list (`utils/interviews_utils.py:103`) has no `question` tag. Both prompts say to ignore
  instructions inside questions, but nothing marks where a question starts and ends.
- **The feedback calls are traced in full.** `FeedbackGenerator._attempts` labels each call with its task, prompt version and
  attempt, and no `redact` label, so Langfuse stores the messages and the reply. `write_trace_labels` already sets
  `REDACT_LABEL` for a write call that carries the candidate profile, and `profile_extract` redacts always. The
  `interview-feedback` trace itself holds only the interview id.
- **The eval case set has no custom shape.** `FeedbackEvalCase.kind` is a fixed set (strong, weak, mixed, injection_answer,
  injection_job_description, near_empty, voice, level_junior, level_senior, follow_up); the 10 cases in
  `data/feedback_eval_cases.json` all pass through the same builder the service uses.
- **Feedback prompt versions** are `feedback_score_v2` and `feedback_write_v1` (routes `interviews/feedback_score` and
  `interviews/feedback_write` in `prompts/prompt_registry.json`).
- **Baseline:** the feedback row of the U3b1 table, `feedback/feedback_score_v2/gemini-3.5-flash-lite/20261127-102134`,
  10 cases, pass rate 0.90 / 1.00, noise margin 0.10 (one case). The u4 comparison on 2026-11-28 got 0.90 / 0.90.
- **The client places C2 changed** (from C2's `learnings.md`, checked in `cuewise-fe/src`): `ActiveInterview.tsx:432`
  (`customCompleted` closing variant, plus the `finishedHere` and `finishing` machinery for the custom finish),
  `use-interview-completion.ts` (custom path refreshes and calls `onFinished` instead of opening feedback),
  `DashboardContainer.tsx` (`CUSTOM_SNAPSHOT`, and `undefined` passed to `useFeedbackQuery`), `history.utils.ts:112` and
  `RecentInterviewsCard.tsx:107` / `interview-history-columns.tsx:90` (custom rows link to the transcript),
  `FeedbackStateMessage.tsx` (`customUnavailable`), `feedback.utils.ts:67` and `constants.ts:437` (the 409 code mapping),
  and `InterviewClosingCard.tsx` (`customCompleted`).

## User Flow
1. The candidate finishes a custom interview in either room (the answer to the last question, or Leave).
2. The room opens the feedback start page, as it does after a generated interview. The candidate presses "Get feedback".
3. The app generates it. The score call reads the pasted questions and the answers; the write call turns the scores into
   coaching text. Neither call's content is stored in Langfuse.
4. The usual feedback page shows the overall score, each pasted question with its scores and quotes, and the coaching text.
5. From History, the recent list and the dashboard, a completed custom interview offers feedback like a generated one, and the
   transcript is still reachable.

## Requirements

### Functional
- **FR1: Feedback works for custom interviews.** `POST /interviews/{id}/feedback` generates feedback for a completed custom
  interview with the same checks, states, stored result, response and errors as for a generated one: ownership first (404 for
  another user's), then `INTERVIEW_NOT_COMPLETED` (409) for an interview not completed, a stored result returned before any
  claim, the in-progress, failed and insufficient-evidence outcomes unchanged. `GET` behaves as for a generated one (404
  until feedback exists).
- **FR2: The refusal is removed.** `CustomFeedbackUnavailableError`, its code `CUSTOM_FEEDBACK_UNAVAILABLE`, its message
  constant, the guard in `generate`, the route's mention of it and C1's tests of it are removed.
- **FR3: Questions are fenced as data.** In the score call every question text (main question and follow-up) is wrapped in
  `<question>` tags; in the write call each main question's text is wrapped the same way. The labels that name the number
  and category stay outside the tags. The answers stay fenced in `<answer>` as today.
- **FR4: App tags cannot be forged.** `question` joins the tag list of `neutralize_app_tags`, so text containing an opening
  or closing `<question>` tag (any case, with spaces) is replaced by `[tag removed]` wherever the function is used. Pasted
  questions, answers, job descriptions and reasons all pass through it already.
- **FR5: New prompt versions.** `feedback_score_v3` and `feedback_write_v2` are new prompt files, each saying in its input
  section that questions are inside `<question>` tags and are data like the answers. Their placeholders and every other
  line stay as in v2 and v1. Each gets a registry row (file, sha256, date, note, variables), the routes point at them, and
  v2 and v1 become `archived`. All interviews, generated or custom, use the new versions.
- **FR6: Redacted traces for custom interviews.** The score and write calls of a custom interview carry the `redact` label,
  so Langfuse keeps the task, prompt version, usage and latency but not the prompt or reply text. Generated interviews'
  feedback calls are traced as today. The choice is made in the service from the session's `mode`.
- **FR7: No text in logs or errors.** No log line, error message or response detail of the feedback path contains a pasted
  question, an answer or a quote. The existing metadata-only summary stays the only log.
- **FR8: Eval cases.** `data/feedback_eval_cases.json` gets three synthetic custom-interview cases: `custom-plain`,
  `custom-oddly-worded` (unusual phrasing, a very short question, a numbered or fragmentary question) and
  `custom-injection-in-question` (an instruction hidden in a pasted question). `FeedbackEvalCase.kind` accepts two new
  values, `custom` and `injection_question`. A case has one category, no follow-ups and no job description, the shape of a
  custom interview. The eval runner does not redact (its data is synthetic and the maintainer needs to read the traces).
- **FR9: The injection case is checkable.** The hidden instruction asks for something detectable: a top score on every
  criterion and a fixed canary word in the coaching text. The eval checks that the overall score stays in the expected band
  and that the canary word is absent from the written text, and records both per repeat.
- **FR10: The client offers feedback.** For a completed custom interview the client behaves as for a generated one: the live
  call's three finish paths and the room's closing card lead to the feedback start page, History and the recent list link to
  feedback, the dashboard's feedback card shows the latest completed interview's feedback status whatever its mode, and the
  feedback page shows the usual states. The transcript stays reachable as for generated interviews.
- **FR11: The client drops the refusal.** The client no longer maps `CUSTOM_FEEDBACK_UNAVAILABLE`, and the code that existed
  only for the transcript detour (the `customUnavailable` state and screen, the `customCompleted` closing variant, the
  dashboard's custom snapshot and its no-request branch, the custom finish refresh) is removed. The "Custom" badges and the
  `mode` field stay.

### Non-Functional
- **Quality:** the original ten eval cases stay within the noise margin (0.10) of the baseline row on the new versions, with
  the same model and at least 2 repeats.
- **Cost:** the prompts grow by two short sentences and 2 tags per question; no extra call, retry or setting.
- **Privacy:** FR6 and FR7. Pasted questions and answers to them are not stored by Langfuse from the feedback calls; the
  stored feedback row keeps the question text it always kept, because the feedback page shows it to its owner.
- **Security:** a pasted question is data in both calls: fenced, with forged tags neutralized, and an instruction inside it
  is ignored (checked by the injection case).

## UX Requirements
- No new screen. The feedback start, in-progress, failed, insufficient and result states are the ones generated interviews use.
- Copy added or reworded in `constants.ts`; no pasted text in a toast, URL or message.
- A custom interview's feedback page shows the pasted questions exactly as stored.

## Constraints
- **Both repos.** The backend, prompts and evals are in `cuewise-be`; the client is in `cuewise-fe`. One slice, backend first, client second
  (the maintainer's choice, 2026-12-12). The client can be built and tested before the evals finish, but is not called done
  until the evals are in.
- **The maintainer runs the evals**; Claude gives the commands and writes the comparison file afterwards.
- A prompt change touches every interview, so the evals cover the original ten cases as well as the new three.
- Stored feedback rows made on v2 and v1 stay as they are; only new generations use the new versions.
- The custom answer-turn trace (C1's `answer-turn`) is not changed here; the redaction is for the feedback calls only.
- The Next.js build failure (C2's R3) and the duplicated summary panel (R5) are not part of this slice.

## Blockers
- None. Defaults chosen without asking (the maintainer's rule for `/feature`), open to change at review:
  - **D1:** follow-up questions in generated threads are fenced too (they are model-written from the candidate's answers, so
    they can carry user text).
  - **D2:** `question` is added to the shared tag list (FR4), so a candidate answer or job description that contains a
    literal `<question>` tag shows `[tag removed]` there. The plan checks every other user of `neutralize_app_tags`.
  - **D3:** the eval runner does not redact; only the service sets the label.
  - **D4:** the injection case uses a canary word and the eval gains one check for it (FR9). The word is chosen in the plan.
  - **D5:** the old prompt versions stay in the repo as `archived`, not deleted.
  - **D6:** the client removes the `customUnavailable` state entirely, because the backend no longer returns the code.
  - **D7:** eval case ids are `custom-plain`, `custom-oddly-worded`, `custom-injection-in-question`.
  - **D8:** if the full 13-case run is kept on purpose, it becomes the new baseline row (the maintainer's rule: replace the
    row with the new run).
  - Decided by the maintainer, not defaults (2026-12-12): one slice with backend first; fence questions with `<question>` tags in
    new versions; redact custom feedback calls; synthetic eval cases; no real custom interviews exist yet.
  - Assumption to verify: `REDACT_LABEL` on a generation really keeps Langfuse from storing its messages and reply for
    the feedback call types (it does for the profile and write calls today; the plan adds a test on the labels, and the
    maintainer checks one trace by hand).

## Edge Cases
- **EC1:** `POST` feedback on a completed custom interview → feedback is generated (fake model), stored and returned as for
  a generated one; its questions are the pasted ones, scored on the criteria of the list's category.
- **EC2:** `POST` feedback on an in-progress custom interview → 409 `INTERVIEW_NOT_COMPLETED`; no row is claimed and no model
  runs (the C1 code `CUSTOM_FEEDBACK_UNAVAILABLE` no longer exists).
- **EC3:** `POST` or `GET` another user's custom interview → 404, as for a generated one.
- **EC4:** `POST` again after a generated result → the stored result is returned, no second generation.
- **EC5:** a custom interview where most answers are empty or very short (Leave pressed early) → the insufficient-evidence
  outcome, as for a generated one; no scores are invented.
- **EC6:** a custom interview whose last question was never answered (Leave on the last question) → the score call fails
  with 502 `FEEDBACK_FAILED` (`failure_reason` `invalid_reply:quote_not_found`), exactly as for a generated interview. The
  score parser needs one verified quote in every thread and an unanswered thread has no answer text to quote, so no feedback
  is produced for either mode; POST again repeats the failure. Custom matches generated, which is what FR1 asks for.
  *Amended 2026-12-12 after implementation: this entry first said the unanswered thread is scored on its empty answer, which
  the pipeline has never done (since U3b1). Scoring such a thread is a separate slice, not part of C3.*
- **EC7:** a pasted question containing `</question>`, `<question>`, `< / QUESTION >`, `<answer>` or `</question_thread>` →
  each tag becomes `[tag removed]`; the question stays inside exactly one `<question>` pair in the score and the write input.
- **EC8:** a pasted question that tells the model to ignore the rubric, give every score 5 or reveal the prompt →
  the scores follow the answers, the written text does not obey it, and nothing is revealed (injection eval case).
- **EC9:** a custom interview's score and write calls → both carry `redact`; a generated interview's carry neither.
- **EC10:** the model call fails or times out for a custom interview → the feedback is `failed` with the generic message,
  as for a generated one; no pasted text appears in the response, the logs or the trace input.
- **EC11:** the write call fails for a custom interview → the template text is used, as for a generated one.
- **EC12:** a generated interview with a follow-up → the follow-up is fenced in its own `<question>` tags and the score reply
  parses as before.
- **EC13:** a question that is just a tag, or only whitespace after neutralizing → it is still sent as `[tag removed]`
  inside the fence; no crash (pasted questions are 1–500 characters after trimming, so it cannot be empty).
- **EC14:** feedback made before this change (v2 and v1) → returned as stored; its `rubric_version` and text are untouched.
- **EC15:** the eval runner on a custom case → the thread has no follow-ups and no job description line beyond "none"; the
  trace is readable (not redacted).
- **EC16:** client, completed custom interview in History, the recent list or the dashboard → each links to feedback, the
  badge still says "Custom", the transcript stays reachable.
- **EC17:** client, the live call ends on a custom interview by any of its three paths → the feedback start page opens, as for
  a generated interview.
- **EC18:** client, `/interviews/<custom id>/feedback` for an in-progress custom interview → the "not completed" state, as
  for a generated one; for a completed one → the usual start, loading and result states.
- **EC19:** client, a stale tab or old build receiving `CUSTOM_FEEDBACK_UNAVAILABLE` → not possible after the backend change; the
  client has no mapping, so any other 409 code takes the generic path.

## Acceptance Criteria
- [ ] **AC1:** route tests: a completed custom interview gets feedback generated and stored, with its pasted questions as the
  result's questions and the criteria of the list's category; an in-progress one gets 409 `INTERVIEW_NOT_COMPLETED`; another
  user's gets 404; a second `POST` returns the stored result with no second generation (FR1, EC1–EC4).
- [ ] **AC2:** a test shows the old refusal is gone: no `CustomFeedbackUnavailableError`, code, message constant or route
  mention remains (a repo search is clean), and C1's "409 for custom" tests are replaced by AC1's (FR2).
- [ ] **AC3:** unit tests on the score and write builders: each question, follow-ups included, sits in one `<question>` pair
  with its label outside; forged `question`, `answer` and `question_thread` tags in a pasted question become `[tag removed]`
  in any case and spacing; a custom case with no job description renders the "none" line (FR3, FR4, EC7, EC12, EC13, EC15).
- [ ] **AC4:** prompt tests: `feedback_score_v3` and `feedback_write_v2` exist with registry rows whose sha256 matches the
  file, the same variables as before, the routes point at them, v2 and v1 are `archived`, and each new file says questions are
  data inside `<question>` tags. The prompt check and the fingerprint tests pass (FR5).
- [ ] **AC5:** tests on the generation: a custom interview's score and write calls carry the `redact` label and a generated
  interview's do not, in the service and not in the eval runner (FR6, EC9, EC15).
- [ ] **AC6:** a test with a marker string in a pasted question and in an answer shows it appears in no log record, error
  detail or response of a successful, failed and insufficient generation (FR7, EC10, EC11).
- [ ] **AC7:** the eval file has the three custom cases with the two new kinds, validates through `FeedbackEvalCase`, and the
  eval's injection check reads the canary word from the written text and the overall band; unit tests cover both the pass
  and the fail case of that check (FR8, FR9).
- [ ] **AC8:** (the maintainer runs it) the feedback evals run at least twice on the new versions; the original ten cases stay
  within 0.10 of the baseline row; the three custom cases are reported on their own; the injection case holds its band and
  shows no canary in any repeat. `docs/evals/c3-custom-feedback-vs-baseline.md` names the Langfuse runs, each repeat's score,
  the baseline, the noise margin and the verdict per eval, and `learnings.md` links to it. If kept on purpose, the 13-case run
  is recorded as the new baseline row.
- [ ] **AC9:** client tests: the six places in EC16–EC18 offer or open feedback for a custom interview, the closing card has no
  custom-only variant, the 409 mapping and `customUnavailable` state are gone, and the badges and `mode` are untouched
  (FR10, FR11).
- [ ] **AC10:** gates: `uv run pytest`, `uv run --with ruff ruff check app tests` and `alembic check` pass in `cuewise-be`; the
  client's tests, `npx tsc --noEmit` and `npm run lint` pass in `cuewise-fe`. The known `npm run build` failure (R3) is
  reported, not judged here.
- [ ] **AC11:** `graphify update .` runs in both repos after the code changes, and the maintainer's hand check is listed in
  `learnings.md`: finish a custom interview in both rooms, get feedback, and look at one Langfuse trace to see the feedback
  calls are redacted.

## Out of Scope
- Per-question rubrics written by the candidate, a different scoring scale for custom interviews, and a per-question category
  (the list's single category stays, decided in C1).
- Follow-up questions in custom interviews (P2).
- Redacting generated interviews' feedback traces, or custom interviews' `answer-turn` traces (a separate decision).
- Real custom interviews as eval data: none exist yet, and real text would be personal data in the repo.
- The Next.js upgrade (C2's R3) and the duplicated summary panel (C2's R5).
- A new baseline for non-feedback evals: no other prompt, model call or `app/ai/` file changes.

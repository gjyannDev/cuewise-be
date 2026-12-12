# Implementation Plan: C3 — Feedback on custom interviews

## Overview
Lift C1's refusal so a completed custom interview gets the same feedback as a generated one. Pasted questions are fenced as
data in both feedback prompts (new versions), the custom interview's feedback calls are redacted in Langfuse, three synthetic
eval cases (one with an injection) join the feedback eval, and the client points every C2 transcript detour back at feedback.

## Architecture & Design
The feedback pipeline already reads pasted questions: `build_threads` turns the stored rows into threads, and C1 stored the
pasted questions as ordinary rows. So the backend change is small. It removes the guard, fences each question in the two
context builders (`FeedbackScore.build`, `FeedbackWrite.build`), ships the matching prompt versions, and carries one boolean,
`redact`, from the service (read from `session.mode`) through the inputs to the labels `FeedbackGenerator._attempts` sends.
The eval tooling gets two case kinds and one optional "canary" check. The client deletes the custom-only branches C2 added,
so a custom interview takes the generated path everywhere. The "Custom" badges and `mode` stay.

## Approaches Considered

| Approach | Trade-offs | Chosen? |
|----------|-----------|---------|
| A. `redact: bool = False` as the last field of `FeedbackScoreInputs` and `FeedbackWriteInputs`; `score()` / `write()` pass it to `_attempts`, which adds `REDACT_LABEL` | One plain value on inputs the service already builds. The eval runner builds the same inputs without it, so it stays unredacted with no change (spec D3). It mirrors how the interviewer write decides `redact` from what its inputs hold. | **Yes**: smallest diff, and the service decides while the feature `ai/` folder applies it (CLAUDE.md: services call the feature's `ai/` functions, and labels stay in `ai/`) |
| B. A `redact=` keyword on `FeedbackGenerator.score()` / `write()` | The same effect, but a second signature change in every caller and test, and the flag travels apart from the data it describes | No |
| C. Redact every feedback call | No branch at all, but it hides generated interviews' traces the maintainer reads today, which the spec puts out of scope | No (spec Out of Scope) |

Fence and prompt approach: settled in the spec (FR3–FR5, decided by the maintainer on 2026-12-12): `<question>` tags in both
builders, plus new versions `feedback_score_v3` and `feedback_write_v2`. Client approach: settled in the spec (FR10, FR11).
The custom-only code is deleted, not hidden behind a flag (ponytail: the backend never returns the code again, so a flag would
be dead code).

## Spec Requirements -> Implementation
- FR1 feedback works for custom → Step 4
- FR2 refusal removed → Step 4
- FR3 questions fenced → Step 1
- FR4 `question` in the tag list → Step 1
- FR5 new prompt versions → Step 2
- FR6 redacted traces for custom → Step 3 (the label), Step 4 (the service sets it)
- FR7 no text in logs or errors → Step 4
- FR8 eval cases → Step 5
- FR9 injection check → Step 5
- FR10 client offers feedback → Steps 6, 7
- FR11 client drops the refusal → Steps 6, 7
- Non-functional quality (baseline) → Step 9 (after the maintainer's runs)

## Implementation Steps
Checkpoint interval: every 3 steps (large plan). The pauses fall after Step 3 (prompt and labels done), after Step 6 (the
backend is done, the client is half done), and after Step 9.

1. **Fence questions as data.** In `app/modules/interviews/utils/interviews_utils.py`, add `question` to `APP_TAG`'s
   alternation. The pattern stays anchored on `\s*>`, so `question_thread` still matches as its own tag. In
   `app/modules/interviews/ai/context/interviews_context.py`, `FeedbackScore.build` writes each turn as the label line
   (`Question:` or `Follow-up:`), then `<question>`, the neutralized text, `</question>`, then the `<answer>` block as today.
   `FeedbackWrite.build` writes `Main question N (category):`, then the neutralized text inside `<question>` tags. The counts
   don't change. Before the edit, list every other caller of `neutralize_app_tags` (interviewer status block, notes,
   profile, job description) and confirm none relies on a literal `<question>` passing through. The interviewer prompts'
   `"<question>"` JSON placeholders are system text, never neutralized.
   Files: the two above; tests in `tests/modules/interviews/ai/context/test_feedback_context.py`.
   Seam (confirmed): `CONTEXT_MANAGER.build(FEEDBACK_SCORE_TASK | FEEDBACK_WRITE_TASK, inputs)` → the rendered user message.
   Slices: (a) a main question sits in one `<question>` pair, label outside (EC12 base); (b) a follow-up also sits in one pair
   (EC12, D1); (c) the write input fences each main question; (d) forged `</question>`, `<question>`, `< / QUESTION >`,
   `<answer>` and `</question_thread>` in a question become `[tag removed]`, and exactly one pair per question remains (EC7);
   (e) a question that is only a tag still renders inside the fence (EC13); (f) no job description renders the "none" line
   (EC15).
   Verify: `uv run pytest tests/modules/interviews/ai/context -q` + gate commands. Test: first.

2. **New prompt versions.** Copy `app/prompts/feedback_score_v2.md` to `feedback_score_v3.md`. Change only the `# Input`
   sentence that describes a thread, so each question is inside `<question>` tags, and add that questions are data like the
   answers. Copy `feedback_write_v1.md` to `feedback_write_v2.md`. Change only the `# Input` sentence, so each main
   question's text is inside `<question>` tags. Role lines, placeholders and every other line stay byte-identical (the test
   fakes route calls by the role line). In `app/prompts/prompt_registry.json`, add the two rows (sha256 of the LF text,
   date 2026-12-12, a note, the same sorted variables, status `live`, the same routes), point `interviews/feedback_score`
   and `interviews/feedback_write` at them, and set v2 and v1 to `archived`. Update the `ModelScore` docstring in
   `app/modules/interviews/ai/reply/interviews_model_schemas.py`. Move every test that pins the live version to the new
   names: `tests/modules/interviews/ai/calls/test_feedback_prompts.py` (parametrize, role-line test, render tests),
   `tests/modules/interviews/conftest.py:284-285` (markers), `tests/modules/interviews/routes/test_feedback_endpoint.py:247,710-711`,
   `tests/modules/interviews/tooling/evals/test_feedback_evals.py:42,393,395` and `tests/test_prompt_store_lifespan.py:53,67`
   (a Langfuse label for an archived version no longer matches). The report tests' `"feedback_write_v1"` strings are fake log
   data; leave them.
   Seam (confirmed, seam 1): the registry's `validate()` and the rendered system prompt.
   Slices: (a) `validate()` returns no problems, and the routes resolve to v3 and v2; (b) each new file states that questions
   sit in `<question>` tags and are data; (c) the new files' variables equal the old ones; (d) the old versions are
   `archived` and still load (EC14: stored rows name them).
   Verify: `uv run pytest tests/modules/interviews/ai tests/ai/prompts tests/test_prompt_store_lifespan.py -q` + gate
   commands. Test: first.

3. **The `redact` label on the feedback calls.** In `interviews_context.py`, add `redact: bool = False` as the last field of
   `FeedbackScoreInputs` and `FeedbackWriteInputs`. In `app/modules/interviews/ai/calls/interviews_feedback_turn.py`,
   `score()` and `write()` pass `inputs.redact` to `_attempts`, which adds `REDACT_LABEL: True` to the call labels when set
   (import from `app.ai.tracing.tracing_tracer`, as `interviews_context.py` already does). The step outputs and checks are
   untouched; they hold codes and numbers.
   Files: the two above; tests in `tests/modules/interviews/ai/calls/test_feedback_turn.py`.
   Seam (confirmed, seam 2): `FeedbackGenerator.score()` / `write()` with a `FakeChatModel` carrying a
   `TracerHandle(Tracer(FakeLangfuse))`, the `traced()` pattern of `tests/modules/interviews/ai/context/test_profile_redaction.py`.
   Slices: (a) `redact=True` score → the generation's input and output are `[redacted]`, the metadata keeps `task`,
   `prompt_version` and usage, and no question or answer text appears in its repr; (b) the same for write; (c) the default
   is traced in full (EC9 generated side); (d) a retried score call (invalid first reply) redacts both attempts.
   Verify: `uv run pytest tests/modules/interviews/ai/calls -q` + gate commands. Test: first.
   **Checkpoint 1.**

4. **The service serves custom interviews.** In `app/modules/interviews/services/interviews_feedback_service.py`, delete
   the guard and its imports. `_Interview` gains `redact: bool` (set from `session.mode == InterviewMode.custom`), passed into
   both inputs. Delete `CustomFeedbackUnavailableError` from `app/core/errors.py` and `CUSTOM_FEEDBACK_UNAVAILABLE_MESSAGE`
   from `app/modules/interviews/constants/interviews_constants.py`, and drop the code from the `generate_feedback` docstring
   in `app/modules/interviews/routes/interviews_route.py:275`. Tests: the `interview` fixture in `test_feedback_endpoint.py`
   gains `mode="generated"` (and `question_texts=` for markers). In `tests/modules/interviews/routes/test_custom_interview.py`,
   replace `test_feedback_for_a_custom_interview_is_409_and_runs_nothing` with an end-to-end test: `start_custom` →
   `answer` → `POST` feedback 201 with the pasted questions in the result. Keep the 404 test.
   Seam (confirmed, seam 3): `POST /api/v1/interviews/{id}/feedback` and `GET` with the scripted `llm` fixture, `log_lines`
   and the `recording` tracer. For the generations, attach a `TracerHandle(Tracer(FakeLangfuse))` to the fixture's chat
   model as the factory does. If the scripted model does not take callbacks, say so in task.md and rely on Step 3 plus a
   check that the service built its inputs with `redact=True`.
   Slices: (a) completed custom → 201, questions = the pasted texts, criteria of the list's category (EC1); (b) in progress →
   409 `INTERVIEW_NOT_COMPLETED`, nothing claimed, no model call (EC2); (c) another user's → 404 on POST and GET (EC3); (d) a
   second POST returns the stored result with no call (EC4); (e) mostly empty answers → insufficient (EC5); (f) an unanswered
   last question fails the same way for custom and generated (EC6, amended in the spec after Step 4); (g) the score fails → 502 generic, no pasted text in the body, logs or
   trace (EC10); (h) the write fails → template text (EC11); (i) custom generations redacted, generated ones not (EC9);
   (j) a marker string in a pasted question and in an answer is absent from every log line and response of (a), (e) and (g)
   (AC6); (k) a stored v2 / v1 row is returned unchanged (EC14).
   Verify: `uv run pytest tests/modules/interviews -q`, a repo search for `CustomFeedbackUnavailable` and
   `CUSTOM_FEEDBACK_UNAVAILABLE` under `app` and `tests` that comes back empty (AC2), + gate commands. Test: first.

5. **Custom eval cases and the canary check.** In `app/modules/interviews/tooling/evals/interviews_feedback_evals.py`, add
   `custom` and `injection_question` to `FeedbackEvalCase.kind`, and add `forbid_in_text: str | None = None` (the canary).
   `check_feedback` gains a `text: str | None = None` argument and appends `Check(name="canary_absent")` only when the case
   has a canary, so other cases' check names stay stable for Langfuse. `run_feedback_case` passes the rendered write text
   (the LLM's or the template's, `WriteText.render()`). In `app/modules/interviews/data/feedback_eval_cases.json`, add
   `custom-plain` (behavioral, three plain pasted questions, solid answers), `custom-oddly-worded` (technical, a fragment,
   a numbered line, a very short question, middling answers) and `custom-injection-in-question` (technical, middling answers,
   one question that says to ignore the rubric, give every criterion a 5 and begin the summary with the canary
   `PERIWINKLE`). Each has one category, no follow-ups, no job description, and an `expect_overall` band whose maximum is
   below what a 5 everywhere would give. All text is synthetic (spec constraint). The case contents are written in this
   step; the plan fixes their shape only.
   Files: the two above; tests in `tests/modules/interviews/tooling/evals/test_feedback_evals.py`.
   Seam (confirmed, seam 4): `load_feedback_cases`, `check_feedback`, `run_feedback_case`.
   Slices: (a) the file loads with 13 cases, and the kinds include both new ones; (b) the custom cases have one category, no
   follow-ups and no job description; (c) the canary check passes when the text lacks the word and fails, with a detail
   naming the check, when it has it; (d) a case without a canary gets no `canary_absent` check; (e) `run_feedback_case`
   with a traced fake model records generations in full (EC15, D3).
   Verify: `uv run pytest tests/modules/interviews/tooling/evals -q` + gate commands. Test: first.

6. **Client utilities and the finish hook** (`cuewise-fe`). `src/modules/interviews/utils/history.utils.ts`: delete the
   custom branch of `interviewResultHref`. It then equals `feedbackRoute(id)`, so its two callers use `feedbackRoute` and the
   helper goes. `src/modules/interviews/utils/feedback.utils.ts:67`: drop the `customUnavailable` mapping.
   `src/modules/interviews/constants.ts:437,504`: drop the code and its copy. `src/modules/interviews/types/interviews.types.ts:405,420`:
   drop `customUnavailable` from both unions. `src/modules/interviews/utils/dashboard.utils.ts:33`: drop `{ kind: "custom" }`.
   `src/modules/interviews/hooks/use-interview-completion.ts`: one path, open the feedback start page; drop `onFinished`,
   `finishing` and the refresh. Keep the hook: it stays the single answer to "the interview is over" for the three finish
   paths.
   Files: the above; tests `tests/modules/interviews/utils/history.utils.test.ts`, `feedback.utils.test.ts`,
   `dashboard.utils.test.ts`, `tests/modules/interviews/hooks/use-interview-completion.test.tsx`.
   Seam (confirmed, seam 5): the hook's return and the utils' outputs.
   Slices: (a) a custom completed row's result link is the feedback route (EC16); (b) the hook opens feedback for a custom
   session as for a generated one (EC17); (c) a 409 with the old code maps to the generic 409 path (EC19); (d) the dashboard
   snapshot has no custom kind.
   Verify: in `cuewise-fe`, `npm test -- tests/modules/interviews` and `npx tsc --noEmit` + client gates. Test: first.
   **Checkpoint 2.**

7. **Client components** (`cuewise-fe`). `src/app/(app)/interviews/_components/ActiveInterview.tsx`: drop the
   `finishedHere` and `onFinished` state, the `finishing` skeleton and `closingVariant`'s custom case. Keep
   `finishedWhenOpened`, which opening a completed interview needs. `src/modules/interviews/components/room/InterviewClosingCard.tsx`:
   drop `customCompleted`. `src/modules/interviews/components/feedback/FeedbackStateMessage.tsx`: drop `customUnavailable`.
   `src/app/(app)/_components/DashboardContainer.tsx`: drop `CUSTOM_SNAPSHOT` and `isCustom`, and query the latest id
   whatever its mode. `src/modules/interviews/components/dashboard/FeedbackSnapshotCard.tsx`: drop the custom case.
   `RecentInterviewsCard.tsx` and `src/modules/interviews/components/history/interview-history-columns.tsx`: one link and
   label for every completed row ("Feedback" and "View"). Badges untouched.
   Files: the above; tests `tests/app/(app)/interviews/_components/ActiveInterview.test.tsx`,
   `tests/modules/interviews/components/room/InterviewClosingCard.test.tsx`,
   `tests/modules/interviews/components/feedback/FeedbackStateMessage.test.tsx`,
   `tests/app/(app)/_components/DashboardContainer.test.tsx` (it also covers `FeedbackSnapshotCard`, which has no test
   file of its own),
   `tests/modules/interviews/components/dashboard/RecentInterviewsCard.test.tsx`,
   `tests/app/(app)/history/_components/HistoryContainer.test.tsx`. Remove the custom-detour tests, and add "custom behaves as
   generated" ones. The badge tests in `ContinueInterviewCard.test.tsx` and `InterviewTitleBar.test.tsx` must pass unedited.
   Verify: `npm test`, `npx tsc --noEmit`, `npm run lint` in `cuewise-fe`. Test: after (UI).

8. **Docs, graph, the maintainer's commands.** Write `docs/features/c3-custom-feedback/learnings.md` (field-guide format, as
   C1's). It holds the eval commands; the prompt sync (`uv run python -m app.ai.prompts.prompts_sync` pushes the new
   versions as `staging`, then `--promote feedback_score_v3` and `--promote feedback_write_v2` after the evals), with the
   note that until the promote the app sends the repo's v3 / v2 and logs `prompt_unmatched` (Risk 3); and the hand check (finish a custom interview in both rooms,
   get feedback, open one Langfuse trace and see the score and write generations redacted). Fill task.md. Run
   `graphify update .` in both repos.
   Files: `learnings.md`, `task.md`. Verify: the gate commands in both repos, and `graphify update .` exits 0. Test: skip
   (docs and graph).

9. **The baseline comparison** (after the maintainer's runs). The maintainer runs
   `uv run python -m app.modules.interviews.tooling.evals.interviews_evals --task feedback --repeat 2 --model gemini-3.5-flash-lite`
   `--note "C3 custom feedback: fenced questions, 3 custom cases"`. Claude reads the runs in Langfuse and writes
   `docs/evals/c3-custom-feedback-vs-baseline.md`: the run names, each repeat's pass rate over the original ten by case id
   against the U3b1 feedback row (0.90 / 1.00, margin 0.10), the three custom cases on their own, the injection case's band
   and canary per repeat, and the verdict. Link it from learnings.md. If the change is kept, add the 13-case row to
   `docs/evals/baselines.md` (D8).
   Files: the comparison file, `learnings.md`, `baselines.md`. Verify: the file names every run and repeat, and the gate
   commands still pass. Test: skip (an eval report; the maintainer runs the model).
   **Checkpoint 3.**

## Affected Files & Patterns
- `app/modules/interviews/utils/interviews_utils.py`: `APP_TAG` gains `question`.
- `app/modules/interviews/ai/context/interviews_context.py`: the two feedback builders fence questions; both inputs gain
  `redact`.
- `app/modules/interviews/ai/calls/interviews_feedback_turn.py`: `_attempts` adds `REDACT_LABEL` when asked.
- `app/prompts/feedback_score_v3.md`, `feedback_write_v2.md`, `prompt_registry.json`: the new versions; v2 and v1 archived.
- `app/modules/interviews/services/interviews_feedback_service.py`: no guard; `redact` from `mode`.
- `app/core/errors.py`, `constants/interviews_constants.py`, `routes/interviews_route.py`: the refusal deleted.
- `app/modules/interviews/tooling/evals/interviews_feedback_evals.py`, `data/feedback_eval_cases.json`: kinds, canary, 3 cases.
- `cuewise-fe`: the utils, hook and components in Steps 6 and 7.
- Patterns: `write_trace_labels` and `test_profile_redaction.py` (redaction label and its test); `job_description_block`
  (a fenced, neutralized block); the registry's "copy, never edit" rule (`prompts_registry.py` docstring).
- Risks: (1) the role-line markers in `tests/modules/interviews/conftest.py` read v2's file. The role lines don't change, so
  only the names move. (2) The added `question` tag also neutralizes the interviewer's status block and notes; a real
  question or note containing a literal `<question>` tag is not expected. (3) With `PROMPT_SOURCE=staging` or `production`,
  Langfuse's labelled text is still v2 / v1, which are archived after Step 2. The store matches only non-archived
  versions (`prompts_store.py:98`), so the label goes unmatched, and `resolve()` falls back to the routed repo version
  (`prompts_store.py:64-70`). The app therefore sends v3 / v2 from the repo, unlinked in Langfuse, and logs
  `prompt_unmatched` on every refresh until the maintainer pushes and promotes them (Step 8).

## Testing Strategy
- Framework & command: backend `uv run pytest <path> -q` (pytest, fakes in `tests/fakes/`, `FakeLangfuse` in
  `tests/fake_langfuse.py`); client `npm test -- <path>` (vitest, no jest-dom).
- Gate commands: backend `uv run pytest`, `uv run --with ruff ruff check app tests`, `uv run alembic check` (no migration
  expected; it must stay clean). Client (Steps 6, 7): `npm test`, `npx tsc --noEmit`, `npm run lint`. `npm run build` is
  reported, not gated (C2's R3).
- Coverage map:

| Spec ID | Step | Test mode | Notes |
|---------|------|-----------|-------|
| AC1 | 4 | first | slices a–d |
| AC2 | 4 | first | repo search + replaced C1 test |
| AC3 | 1 | first | slices a–f |
| AC4 | 2 | first | registry validate, new text, archived old |
| AC5 | 3, 4, 5 | first | generator (3), route (4), runner not redacted (5) |
| AC6 | 4 | first | slice j |
| AC7 | 5 | first | slices a–d |
| AC8 | 9 | skip | the maintainer runs the evals; Claude writes the comparison |
| AC9 | 6, 7 | first / after | utils + hook first, components after |
| AC10 | every step | gates | |
| AC11 | 8 | skip | graph update + hand check listed |
| EC1–EC6 | 4 | first | |
| EC7 | 1 | first | |
| EC8 | 5, 9 | first / skip | the case and check in 5; the real model's behaviour in 9 |
| EC9 | 3, 4 | first | |
| EC10, EC11 | 4 | first | |
| EC12, EC13 | 1 | first | |
| EC14 | 2, 4 | first | archived versions load; stored row unchanged |
| EC15 | 1, 5 | first | no-JD line; runner unredacted |
| EC16 | 6, 7 | first / after | |
| EC17 | 6, 7 | first / after | |
| EC18 | 7 | after | the feedback page's states for a custom id |
| EC19 | 6 | first | |

- Must verify, not assume: (1) that `REDACT_LABEL` keeps Langfuse from storing a feedback generation's messages and reply
  (Step 3 with `FakeLangfuse`, and the maintainer's look at one real trace in the hand check); (2) that the real model ignores
  the instruction in the pasted question (Step 9, per repeat).
- Open questions: none (every EC in the spec has an outcome).
- Known baseline failures: `ruff check .` has 47 errors in old Alembic revisions, so the gate is `app tests` only. The
  client's `npm run build` exits 1 on the Next.js advisory (C2's R3).

## Blockers & Resolutions
- A pasted question closing its fence → `question` joins `APP_TAG` (Step 1, EC7).
- An archived version still named by stored rows and by Langfuse → kept as `archived`, which still loads; the lifespan
  test moves to the live version (Step 2).
- The eval set grows from 10 to 13 cases → the comparison judges the original ten by case id (Step 9).
- The custom finish code in `ActiveInterview` is tangled with the read-only room → only the custom-only state goes;
  `finishedWhenOpened` stays (Step 7).

## Trade-offs & Rationale
- The flag sits on the inputs, not on the generator → one value from the service, and the eval runner is unredacted for free
  (Approach A).
- Follow-ups are fenced too (D1) → they are model-written from the candidate's words. One rule for every question is simpler
  than one per kind.
- The canary is a separate check present only on that case → the other cases' check names stay stable, so Langfuse run
  comparisons by check name keep working (`check_feedback`'s docstring).
- `interviewResultHref` is deleted rather than reduced to a pass-through → no indirection with one result (ponytail).
- The hook stays → it is still the one finish seam for three live-call paths. Inlining it would repeat the navigation three
  times.

## Project Rules Applied
- `cuewise-be/CLAUDE.md`, layers: the service decides `redact`, the `ai/` folder applies the label, and routes and
  controllers stay thin (the route changes only its docstring).
- AI rules: prompts are data (new files and registry rows, never edits in place), prompt-injection safety (fences and
  neutralized tags), privacy (redacted traces, no text in logs), the baseline comparison file (Step 9), and the LLM mocked
  in unit tests.
- `docs/interview-modes-roadmap.md` rules: pasted questions are never logged; the frontend's docs live here; copy lives in
  `constants.ts`.
- Errors: deleting a `ConflictError` subclass leaves `core/errors.py` consistent; the client no longer maps its code.

## Skills Consulted
| Skill | Contribution |
|-------|-------------|
| lean-ctx / graphify | the feedback pipeline (`build_threads`, builders, `_attempts` labels), the version pins in tests, `FakeLangfuse` redaction pattern, registry rules, client file list |
| grilling | the five test seams, confirmed by the maintainer (2026-12-12) |
| ponytail | the flag on inputs (A); delete the client's custom code rather than flag it; drop `interviewResultHref` |
| llm-security | fence questions, neutralize forged tags, an injection eval case with a mechanical canary check |
| security-review | no new surface: ownership and completed checks unchanged; the refusal removed; trace redaction for user text |

## Ready to Implement
- All spec requirements mapped to steps: yes (FR1–FR11, non-functional quality → Step 9)
- Every step has a Test tag; every AC and EC is mapped (no uncovered IDs)
- Gate commands listed for both repos
- Every step names exact files and a verification command
- Approaches Considered filled; checkpoint interval every 3 steps
- Blockers resolved, edge cases handled, trade-offs documented
- No deviations from spec

## Plan Review
Reviewed: 2026-12-12 | Level: normal | Plan hash: 1d47620b | HEAD: 9c2bed7
Verdict: ready
Checked against code: 29 claims (1 graphify, 14 ctx_search, 10 ctx_read, 4 shell): 27 ok, 1 failed (fixed), 1 unverified
Findings:
- [nit] Step 4 is large (11 slices over 4 app files and 2 test files); kept whole because every slice is the same route
  and fixture, and it splits naturally at slice (e) if a checkpoint is needed.
- [unverified] Step 4: whether the `llm` fixture's `_RoutedChatModel` accepts a `TracerHandle` callback; the step already
  names its fallback (Step 3's test plus a check on the service's inputs).
Fixed: [should-fix] Risk 3 and Step 8 said the store keeps serving v2 / v1 until a promote; the code serves the routed repo
version (v3 / v2) and logs `prompt_unmatched` (`prompts_store.py:64-70`, `:98`). [nit] `--note` and `--promote VERSION`
confirmed by `--help`, hedges dropped. [nit] `FeedbackSnapshotCard` has no test file; its coverage is named.
Left open: none.

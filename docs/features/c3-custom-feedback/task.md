# Implementation: C3 — Feedback on custom interviews

## Status
Ready for review (Steps 1–9 done; the maintainer's hand check and the prompt promote are still open, see learnings.md section 9)
Health Check: all present (review level: normal)
Plan review: ready (the recomputed plan hash `0c306b86` differs from the recorded `1d47620b`, HEAD unchanged at `9c2bed7`; continued)

## Completed Steps
- [x] 1. Fence questions as data (`APP_TAG` gains `question`; both feedback builders fence each question)
- [x] 2. New prompt versions (`feedback_score_v3`, `feedback_write_v2`; v2 and v1 archived; routes repointed; test pins moved)
- [x] 3. The `redact` label on the feedback calls (`redact` on both inputs; `_attempts` adds `REDACT_LABEL`)
- [x] 4. The service serves custom interviews (guard, error class and message deleted; `_Interview.redact` from `mode`)
- [x] 5. Custom eval cases and the canary check (kinds `custom`, `injection_question`; `forbid_in_text`; `canary_absent`; 3 synthetic cases, 13 in all)
- [x] 6. Client utilities and the finish hook (`useInterviewCompletion` opens the feedback start page for every mode; `customUnavailable`, `interviewResultHref` and the dashboard's `custom` kind deleted; the two row-action links now use `feedbackRoute`)
- [x] 7. Client components (`ActiveInterview` loses `finishedHere`/`onFinished`/`finishing` and the custom closing variant; `InterviewClosingCard` loses `customCompleted`; `FeedbackStateMessage`, `DashboardContainer` and `FeedbackSnapshotCard` lose the custom cases; the unused `DASHBOARD_COPY.feedback.custom` is deleted; tests say custom behaves as generated)
- [x] 8. Docs, graph, the maintainer's commands (`learnings.md` written with the eval command, prompt sync, hand check and pending marks; `graphify update .` exit 0 in both repos)
- [x] 9. The baseline comparison (maintainer's runs read in Langfuse; `docs/evals/c3-custom-feedback-vs-baseline.md`; 13-case row replaced the feedback row in `docs/evals/baselines.md`)

## Current Step
### 9. The baseline comparison (after the maintainer's runs)
Finalized: full backend suite, client suite and build ran after Step 8 (docs-only changes since); AC1–AC11 are covered (AC8 by the maintainer's run, AC11's hand check is the maintainer's). EC6 settled by amending the spec (R1).

## Changes Made
Nothing committed (the user commits). Suggested message for Steps 1–3: `feat(interviews): fence feedback questions, new feedback prompt versions, redact label (C3)`

## Test Results
- Step 1: `tests/modules/interviews/ai` + `utils`: 902 passed; ruff on `app tests` clean.
- Step 2: full suite 3260 passed, 10 skipped (3247 before C3 + 13 new); ruff clean.
- Step 3: `tests/modules/interviews/ai`: 665 passed; ruff clean; `alembic check` clean.
- Step 4: `tests/modules/interviews`: 2169 passed, 5 skipped; ruff clean; `alembic check` clean; a grep for `CustomFeedbackUnavailable` / `CUSTOM_FEEDBACK_UNAVAILABLE` under `app` and `tests` is empty (AC2). The `ctx_search` index was stale after the deletions, so the check used `grep`.
- Step 6 (`cuewise-fe`): `tests/modules/interviews/utils` + `hooks`: 20 files, 486 tests passed. `npx tsc --noEmit` is red on purpose until Step 7: it lists only the Step 7 files (`DashboardContainer`, `ActiveInterview`, `FeedbackSnapshotCard`, `FeedbackStateMessage` and its test).
- Step 7 (`cuewise-fe`): `npm test` 66 files, 1085 tests passed; `npx tsc --noEmit` clean; `npm run lint` clean. The `ContinueInterviewCard` and `InterviewTitleBar` badge tests were not edited and pass (AC11).
- Step 9 (maintainer's run, 2026-12-12, `--repeat 2`, `gemini-3.5-flash-lite`, runs `feedback/feedback_score_v3/gemini-3.5-flash-lite/20261212-164318/r1` and `/r2`): original ten 1.00 / 0.90 vs baseline 0.90 / 1.00 (margin 0.10): no change; all 13: 1.000 / 0.923; custom three 3/3 both repeats; canary absent both repeats; overall in band 1.00 / 1.00; 0 errors, 0 rejected quotes, 0 template texts. Verdict: keep.
- Step 8: full backend `uv run pytest` 3284 passed, 10 skipped, 0 failed (the profile docx test that failed once after Step 6 passed; flaky, unrelated). `ruff check app tests` clean; `alembic check` clean. Client `npm run build`: compiles, exits 1 on the Next.js advisory (C2's R3); with this shell's `NODE_ENV=development` it fails earlier on `/_not-found`, so use `NODE_ENV=production`. `graphify update .` exit 0 in both repos.
- Step 5: `tests/modules/interviews/tooling`: 504 passed; ruff clean. The canary is matched case-insensitively and its failure detail does not repeat the word.

## Tests Pending
- The hand check (both rooms, one redacted trace) and the prompt promote (`--promote feedback_score_v3`, `--promote feedback_write_v2`) are the maintainer's.

## Test Cases
| ID | Step | Case | Tag | Source | Status |
|----|------|------|-----|--------|--------|
| T1 | 1 | score call fences a main question, label outside | spec | EC12, FR3 | pass |
| T2 | 1 | score call fences a follow-up in its own pair | spec | EC12, D1 | pass |
| T3 | 1 | write call fences each main question | spec | FR3 | pass |
| T4 | 1 | forged tags cannot close the score fence | spec | EC7, FR4 | pass |
| T5 | 1 | forged tags cannot close the write fence | spec | EC7, FR4 | pass |
| T6 | 1 | a question that is only a tag stays inside the fence | spec | EC13 | pass |
| T7 | 1 | no job description renders the "none" line | spec | EC15 | pass (existing test) |

## Open Questions
- None.

## Baseline Failures
- `ruff check .` repo-wide: 47 old Alembic errors (gate is `app tests`). Client `npm run build` exits 1 on the Next.js advisory (C2's R3).

## Known Issues
- EC6 (spec amended 2026-12-12 to match; review R1): as first written it did not hold, for generated or custom interviews alike: `_question_score` needs at least one verified quote per thread, and an unanswered thread has no answer text to quote, so the score call fails (`invalid_reply:quote_not_found` or `evidence_missing`, 502). Custom behaves exactly like generated here, which is what FR1 requires. Changing the parser would touch every interview's feedback and the baseline, so it is out of C3. Pinned by `test_an_unanswered_question_fails_the_same_way_for_custom_and_generated`. To discuss: allow an evidence-free thread when its answer is empty (a separate slice).
- Step 4 plan question (does `_RoutedChatModel` accept a `TracerHandle`?): yes. `llm.chat.callbacks = [TracerHandle(...)]` works, so `test_only_a_custom_interviews_feedback_generations_are_redacted` checks the real generations end to end and the fallback was not needed.
- Slice (j) clarification: the feedback response of a completed custom interview shows the pasted questions to their owner by design (spec Non-Functional, Privacy), so the marker check on that response covers the answers only. Logs and trace hold neither.
- Running pytest with paths from several folders (for example `tests/modules/interviews/ai tests/ai/prompts ... routes/test_feedback_endpoint.py`) fails with "fixture 'llm' not found"; the folder alone and the full run pass. Not a code problem.

## Deviations from Plan
- Spec EC6 and plan Step 4 (f) were amended after implementation: an unanswered last question fails scoring (502) for both modes instead of being scored on an empty answer (review R1).
- None of substance. The two row-action links (`RecentInterviewsCard`, `interview-history-columns`) were switched to `feedbackRoute` in Step 6 instead of Step 7, because deleting `interviewResultHref` would not compile otherwise; their tests were updated in Step 7.

## Suggested commit messages
- Backend: `feat(interviews): feedback for custom interviews with fenced questions and redacted traces (C3)`
- Client: `feat(interviews): finish custom interviews into feedback like generated ones (C3)`

## Debug Log
- None.

## Skills Consulted During Implementation
| Step | Skill | Why |
|------|-------|-----|
| 1 | tdd / test, ponytail | red then green at the `CONTEXT_MANAGER.build` seam; smallest edit |

## Links
- Spec: docs/features/c3-custom-feedback/spec.md
- Plan: docs/features/c3-custom-feedback/plan.md

## Review

Scope: the uncommitted C3 changes in `cuewise-be` and `cuewise-fe` (the `main...` diff is 197 files because the branch carries earlier unmerged work, so it is not the review scope). `graphify-out/` churn is excluded. `docs/interview-modes-roadmap.md` was already modified before C3 started and is not part of this review.

| ID | Severity | Source | File:line | Finding | Status |
|----|----------|--------|-----------|---------|--------|
| R1 | should-fix | traceability | spec.md EC6; `tests/modules/interviews/routes/test_feedback_endpoint.py:849` | Spec EC6 says an unanswered last question is scored from an empty answer. The code cannot do that for any interview: the score parser needs one verified quote per thread, and an unanswered thread has none, so the call fails with a 502. The test pins "custom fails like generated" instead, and the spec was not amended. The mismatch is recorded under Known Issues but not in the spec. Decide: amend EC6 to say what holds, or open a slice that lets an evidence-free thread score when its answer is empty. | fixed: spec EC6 amended to say what holds (502 `FEEDBACK_FAILED` for custom and generated alike; scoring an empty answer is a separate slice); plan Step 4 (f) updated |
| R2 | nit | code-review | `app/modules/interviews/ai/context/interviews_context.py:422` and `:435` | `redact` defaults to `False` on both input tuples and on `_attempts`, so a privacy flag fails open: a new caller that builds the inputs for a custom session and forgets it traces the pasted text. Today only the service (which sets it) and the eval runner (synthetic data, by design) build them. Making the field required would fail loudly at the call site. | fixed: `redact` is now a required field on both tuples and on `_attempts` (no default); the service passes it, the eval runner passes `False` on purpose, tests updated |
| R3 | nit | code-review | `app/modules/interviews/utils/interviews_utils.py:104` | Adding `question` to `APP_TAG` also widens `neutralize_app_tags`, `validate_note`, `validate_summary` and `_has_markup`: a literal `<question>` in a candidate's answer shows as `[tag removed]` in the other prompts' histories, and a model-written note or summary containing it is rejected. Plan Risk 2 accepted this, but no test pins it. A small test on the two validators would document the choice. | fixed: two parametrized cases added (note and summary validators reject a `<question>` tag) in `test_context_prompts.py` |
| R4 | nit | code-review | `app/modules/interviews/tooling/evals/interviews_feedback_evals.py:281` | `canary_absent` uses `(text or "")`, so a caller that forgets `text=` gets a passing check that tested nothing. The runner passes it today. Also `forbid_in_text` is not in the Langfuse dataset item, so the canary expectation is not visible there. | fixed: no text now fails the check; `forbid_in_text` is in the dataset item's metadata (only for a case that has one); two tests added |
| R5 | nit | code-review | `app/modules/interviews/ai/context/interviews_context.py:465` | Reviewer worry: the two extra tag lines per turn could push a large interview over `FEEDBACK_SCORE_INPUT_LIMIT`. Checked: the limit is 25,000 estimated tokens against a worst case of about 22,000, and `MAX_FOLLOW_UPS` is now 1 (not 2), so the worst case is smaller and the added tags are about 200 tokens. Headroom is ample. | won't fix |

Source notes: R1 comes from the traceability step; R2 to R5 from `code-review` (it found no correctness bug). The `security-review` and `llm-security` passes were done by hand against this diff: the fence cannot be closed by a pasted tag (tested), the prompts say a question is data, the redaction reaches both calls including structured output and retries (tested through the real route), no pasted text is logged or put in errors, and the stored feedback shows the questions to their owner only. No findings beyond R2 and R3. `simplify` (report-only, by reading the diff): nothing to remove; the client change is net deletion.

Project-rules checklist (`CLAUDE.md`): layers unchanged (no route, controller or repository change except a docstring); prompts are files with registry rows and a sha256 each; LLM output is still validated by the parser; the feedback change was compared with the baseline (`docs/evals/c3-custom-feedback-vs-baseline.md`); no new setting, dependency or migration; no personal data logged. No violations.

Traceability: AC1 to AC11 and EC1 to EC19 each have a passing test or a recorded verification (EC6 now matches the code after the spec amendment, R1). EC18 (the feedback page for an in-progress custom interview) is covered by the mode-agnostic `notCompleted` mapping test, not a custom-specific one, which is enough now that the page no longer branches on mode. The maintainer's hand check and the prompt promote are still open (`learnings.md`, section 9).

### Check results
| Check | Result |
|-------|--------|
| `uv run pytest` (backend) | pass: 3284 passed, 10 skipped; after fixing R2 to R4: 3288 passed, 10 skipped |
| `uv run --with ruff ruff check app tests` | pass (also after the R2 to R4 fixes) |
| `uv run alembic check` | pass: no new upgrade operations (also after the fixes) |
| `npm test` (client) | pass: 66 files, 1085 tests |
| `npx tsc --noEmit` | pass |
| `npm run lint` | pass |
| `npm run build` | exits 1 on the Next.js advisory (C2's R3, baseline failure); compiles first. Not rerun at review: only docs changed since Step 8 |
| static security scan, dependency audit | not run: no scanner configured in either repo; none installed without asking |
| migration up/down/up round-trip | not run: C3 adds no migration (`alembic check` clean) |
| `code-review` | run, ran 1243 related tests and ruff: no correctness bug |
| `security-review`, `llm-security` | by hand, see Source notes |
| `simplify` | report-only by reading: no findings |

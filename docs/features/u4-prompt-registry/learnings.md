# Learn: A prompt registry with Langfuse Prompt Management (U4)

**Concepts:** a prompt is data with a contract (declared variables); a content hash proves a text is the one you reviewed; serve remote text without ever blocking a request; link a generation to the prompt version that produced it; promote a prompt by moving a label, not by deploying. **Status:** built and tested offline (2674 tests, 2026-11-28); seed, trace link, drift test and the six evals measured on real Langfuse (2026-11-28). The eval comparison is in `docs/evals/u4-prompt-registry-vs-baseline.md`: no change in quality.

## 1. Why it exists
Before U4 a prompt was a Markdown file filled by our own `{{name}}` string replacer, and LangChain only ever saw the finished messages wrapped in a template with no variables (`fixed_prompt`). Three things followed:
- Nothing declared a prompt's inputs, so a prompt that needed a value the code lacked failed mid-interview (or silently sent `{{x}}` as text).
- Nothing proved a shipped prompt had not been edited in place. Stored replies, logs and traces name the version, so an edited file silently breaks that history.
- A Langfuse trace showed the version only as a metadata string, and every prompt change needed a code deploy.

The prompt files lived in two feature folders behind a Python registry that covered interviews only. There were 18 prompt files (17 interviews, 1 profile) and 8 routes.

## 2. What it is
One JSON file, `app/prompts/prompt_registry.json`, describes every prompt version (file, sha256, date, note, declared variables, status, route) and which version each **route** sends. A route is a Langfuse prompt name: `interviews/<task>[/<variant>]` or `profile/profile_extract`.

```
prompt_registry.json ──► PromptStore.resolve(route)  ──► prompt_template(text).partial(values)  ──► model
   (what exists)            memory only                    {{name}} -> f-string, history via         (+ link to the
                            ▲                              MessagesPlaceholder                        Langfuse version)
                            │ background refresh, every TTL
                         Langfuse label (staging / production), accepted only if its sha256
                         equals a registry version of the SAME route
```
What the model receives is byte-identical to before; only how the text is built and where it comes from changed.

## 3. When to use it
| Do this | When | Why / limit |
|---|---|---|
| `PROMPT_SOURCE=repo` | local work, tests, CI | the working tree is what is sent; no Langfuse prompt call, no link |
| `PROMPT_SOURCE=staging` | trying a new version against real traffic | the newest pushed version, reachable with no deploy |
| `PROMPT_SOURCE=production` | the deployed app | moves only when you `--promote` after the evals |
| a new file + registry entry | any prompt text change | never edit a shipped `.md`: the hash guard fails and the startup check refuses to start |
| `--prompt <version>` in the evals | comparing versions | pins that version's repo file, archived ones included |

**I'd revisit this when** a second feature needs prompts that are not one system message (few-shot, tool prompts), or when promotion should be automatic (that is U7, the regression gate).

## 4. How it works
**Options considered**

| Option | Verdict |
|---|---|
| Our own exact `{{name}}` -> f-string conversion (`prompts.py:38`) | **Chosen.** Deterministic, byte-identical on all 18 files, values inserted literally |
| LangChain `template_format="mustache"` | Rejected: it HTML-escapes values (`&` -> `&amp;`), which would change every payload |
| Langfuse `get_langchain_prompt()` | Rejected: guesses JSON braces by looking at the next character |
| A Langfuse *chat* prompt with placeholders | Rejected: splits one file across messages and hashes differently from the file |
| Fetch from Langfuse on every call | Rejected: `stream_write` builds its context on the event loop, so a blocking fetch would stall every request |

**One request, walked through the code** (an interview answer, `PROMPT_SOURCE=production`):
1. The app's lifespan built the store and started its refresh thread, then built the context manager on it (`main.py:36-45`).
2. `get_context_manager` hands that manager to the services (`interviews_shared_dependencies.py:39`).
3. The write step calls `context.build(...)`; `WindowLedger.build` asks `_resolve` (`interviews_context.py:510`), which calls `PromptStore.resolve` (`prompt_store.py:59`): the route's last good Langfuse text, else the routed repo file. No network.
4. `_templated` (`interviews_context.py:515`) turns the text into a template, binds the interview's values as partial variables and renders the messages from that same template, so the token estimate is of exactly what is sent.
5. `complete_chat(..., prompt_link=built.link)` opens the generation with `prompt=<link>` (`tracing.py:331`), so Langfuse shows the prompt name and version on the trace.
6. Meanwhile the thread runs `refresh()` every TTL (`prompt_store.py:71`): it fetches each route's label, hashes the text, and keeps it only if the hash equals a live or experiment registry version of that route (`prompt_store.py:80`).

**The guards.** `registry.validate()` (`prompt_registry.py:101`) names every missing or unlisted file, hash mismatch, declared-vs-placeholder variable disagreement, route to a missing/archived version, route-field mismatch, and a route whose servable versions declare different variables. `check_prompts` (`interviews_prompt_utils.py:44`) adds the call-side half: the names the code fills must equal the routed version's declared variables. The app refuses to start on any of them.

## 5. What can go wrong
| Failure | What the user sees | What the code does | Proof (test name) |
|---|---|---|---|
| Langfuse is down at startup or mid-run | nothing | uses the route's last good text, else the repo file; one warning naming route and label | `test_a_failed_refresh_keeps_the_last_good_text`, `test_start_returns_at_once_even_when_langfuse_hangs` |
| Langfuse text was edited in its UI | nothing | text matches no registry entry of that route: keeps the last good text and warns (never logs the text) | `test_an_unknown_text_keeps_the_last_good_text_and_warns_by_name_only` |
| `production` points at another route's version | nothing | the hash match is scoped to the route, so it is rejected | `test_a_text_that_matches_another_routes_version_is_rejected` |
| A prompt file edited in place | the app will not start | `validate()` names the file | `test_an_edited_routed_file_is_refused_naming_it` |
| A prompt needs a variable the code does not fill (or the reverse) | the app will not start | `check_prompts` names route, version and variable | `test_a_variable_the_call_does_not_supply_is_named` |
| A user's answer contains `{{role}}` or `{x}` | nothing | values are inserted as typed, never read again | `test_values_are_inserted_literally_never_rendered_or_escaped`, `test_user_text_in_an_answer_is_never_read_as_a_template` |
| A variable missing at call time | generic 500 | `KeyError` before any model call, naming only the variable | `test_a_missing_variable_fails_before_any_model_call_naming_it` |
| Tracing off (no keys) | nothing | repo text, no link, no warnings | `test_tracing_off_uses_the_repo_with_no_fetch_and_no_warning` |
| `--promote` of a never-pushed, archived or experiment version | the script exits 2 | refuses and writes nothing | `test_promote_refuses_a_version_that_was_never_pushed`, `test_promote_refuses_archived_experiment_and_unknown_versions` |
| Langfuse drifted from the repo | `--check` exits 1 | names route and version, changes nothing | `test_check_exits_non_zero_on_edited_text_naming_route_and_version_and_writes_nothing` |

## 6. Try it yourself
1. **Predict:** after `--seed`, which Langfuse version of `interviews/interviewer_turn/plain` carries `production`, and which `staging`? (Write it down.) Then run the seed (below) and look.
2. Run the offline checks: `uv run pytest tests/core/ai/test_prompt_registry.py tests/core/ai/test_prompt_store.py tests/core/ai/test_prompt_sync.py -q`.
3. Break a guard on purpose in a scratch copy: append one line to `interviewer_v5.md` and call `check_prompts(load_registry(copy))`. **Predict** the message, then compare it with `test_an_edited_routed_file_is_refused_naming_it`.
4. Put the new settings in `.env` (`PROMPT_SOURCE=repo`, `PROMPT_CACHE_TTL_SECONDS=60`, `PROMPT_FETCH_TIMEOUT_SECONDS=2`), then seed Langfuse: `uv run python -m app.core.ai.prompt_sync --seed`, and `uv run python -m app.core.ai.prompt_sync --check` should print "no drift".
5. Run one interview with `$env:PROMPT_SOURCE = "production"` and open its trace in Langfuse: the generation should link to `interviews/interviewer_turn/plain`.

## 7. What surprised me
- **The mustache format looked like the obvious choice and was wrong.** It reads `{{name}}` natively but escapes values; a probe showed `&` -> `&amp;`. Only checking the output of all 18 files against the old renderer made that visible (`test_every_registry_file_renders_exactly_like_the_old_renderer`).
- **A flaky timing assertion was hiding in an old test.** `test_usage_of_both_calls_...` asserted `budget_left_ms=30000` on the real clock, which needs under 0.5 ms before the decide call. Rendering a LangChain template tipped it over about 1 run in 4. The fix was to use the existing fake `clock` fixture, keeping the exact assertion.
- **The SDK cache would have doubled the delay.** The plan set the Langfuse SDK cache TTL equal to the refresh interval, so a moved label could take two intervals to show. In the 5.1.0 source `cache_ttl_seconds=0` bypasses the cache, and our store already keeps the last good text, so the store passes 0.
- **The default test run must stay offline even when `.env` has Langfuse keys.** The drift test therefore needs `LLM_LIVE_TEST=1` as well as the keys, which is stricter than the spec's "skipped without keys".
- **Measured 2026-11-28 (AC12):** after `--seed`, one interview with `PROMPT_SOURCE=production` produced three generations (`interviewer_turn`, `follow_up_decision`, `interviewer_stream`), each linked in Langfuse to its route (`interviews/interviewer_turn/notes`, `interviews/follow_up_decision`, `interviews/interviewer_stream/notes`, all version 1), with `prompt_source: langfuse` and the registry version in metadata. Slash names work in `get_prompt` and in the sync (the seed pushed 12 routes). **Still pending:** how the folders look in the Langfuse UI. The drift test passed on 2026-11-28 (all 12 routed versions match their repo files, 5.58 s).
- **Measured 2026-11-28 (AC13):** the six evals (`gemini-3.5-flash-lite`, `--repeat 2`, note "U4 prompt registry") score inside every baseline's noise margin (write 1.00 / 1.00, stream 1.00 / 1.00, decide 0.933 / 0.933, feedback 0.90 / 0.90, summary 0.83 / 1.00, generation arms A, C, D 0.800 / 0.775, 0.575 / 0.700, 0.592 / 0.575). Full table: `docs/evals/u4-prompt-registry-vs-baseline.md`.
- **Five errored generation items were all Gemini rate limits (429), not our code.** The score `errored` alone does not say why. The cause is only visible on the item's trace (a generation at level ERROR with `LLMRateLimitError status=429`), so reading it there turned "5 unexplained errors" into "provider limit", the same class as the baseline's.
- **Still pending:** how the folders look in the Langfuse UI; the profile eval (not run).

### Eval log
| # | Run (date, session) | What changed | Versions | Pass | Errors | Task metrics | Tokens in / out | Failures → type | Decision |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-11-28, your run, `gemini-3.5-flash-lite`, 2 repeats (runs `write/.../20261128-201624`, `stream/.../202700`, `decide/.../204117`, `feedback/.../205150`, `summary/.../205510`, `generation/.../210103`) | U4 migration, no prompt text changed | unchanged (v4/v5/v7/v8, decide v1, summary v2, score v2, write v1) | write 1.00 / 1.00; stream 1.00 / 1.00; decide 0.933 / 0.933; feedback 0.90 / 0.90; summary 0.83 / 1.00; generation A 0.800 / 0.775, C 0.575 / 0.700, D 0.592 / 0.575 | 0 in write, stream, decide, feedback, summary; 5 of 28 generation items (all 429 rate limits) | prompt tokens: summary 502 in / 72 out; generation A ~940, C ~1,520, D ~1,800 in | feedback: 1 quality miss per repeat (`trade_offs`, r2 also `depth`); summary r1: 1 `facts_kept` miss (quality); generation: 5 rate limits (infrastructure) | keep; no baseline row changes (`docs/evals/u4-prompt-registry-vs-baseline.md`) |

- The payloads are byte-identical to before (the fingerprint and context tests pass unedited), so the expected result was "within the noise margin". The run proved it on the real model; there was no gain to look for.

## 8. Check your understanding
1. **Why** is the hash match scoped to the route rather than to all versions?
2. **When** does a request wait on Langfuse?
3. **How** would you try a new interviewer prompt on real traffic without touching `production`?
4. **What if** someone edits `interviewer_v7_json.md` in place?

<details>
<summary>Reference answers (write yours first)</summary>

1. A route's reply format and inputs are fixed in code (JSON vs streamed text, notes, profile). A version from another route would fit the hash but not the code, so only that route's versions may be served. `validate()` also forces one variable set per route.
2. Never. `resolve()` reads memory; only the background thread talks to Langfuse (`prompt_store.py:59`, `:116`). That is also why startup never waits.
3. Add a new `.md` and registry entry, run the sync with no flag (it lands as `staging`), set `PROMPT_SOURCE=staging` where you test, run the evals with `--prompt <new>`, and only then `--promote <new>`.
4. The hash no longer matches: `validate()` fails, the guard tests fail, and the app refuses to start naming the file. The fix is a new version, never an edit.
</details>

## 9. Go deeper / Still open
- Spec: `docs/features/u4-prompt-registry/spec.md`; plan: `plan.md`; progress and deviations: `task.md`. Upgrade path: `docs/ai-engineering-upgrade-path.md` section U4.
- Step 15 is done (2026-11-28): `.env` settings, `--seed`, the interview on `PROMPT_SOURCE=production` (AC12), the drift test, the six evals and the comparison (AC13: `docs/evals/u4-prompt-registry-vs-baseline.md`).
- Not run: the profile eval (`profile_evals`) and the retrieval eval; neither changed behavior.
- Still open from U3c: the web client must handle `503 INTERVIEWER_UNAVAILABLE`.
- Unlocks: U7 (a regression gate that promotes automatically) and selectable interviewer agents (config over one engine).

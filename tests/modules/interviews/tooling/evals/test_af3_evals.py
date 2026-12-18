"""AF3 step 8: the thread eval cases (a main answer plus a follow-up), the `--cases` flag and the runner's joined
answers. AF0's own set, scoring and stop rule are covered by test_format_parts_evals.py and stay unchanged."""

import json
from collections import Counter

import pytest

from app.modules.interviews.ai.context.interviews_format_parts_context import (
    build_format_parts_context,
)
from app.modules.interviews.constants.interviews_formats import (
    FORMAT_PARTS,
    QuestionType,
)
from app.modules.interviews.tooling.evals.interviews_evals import main
from app.modules.interviews.tooling.evals.interviews_format_parts_evals import (
    FORMAT_PARTS_EVAL_CASES_PATH,
    FORMAT_PARTS_THREAD_CASES_PATH,
    FormatPartsCase,
    load_cases,
    load_format_parts_cases,
    load_thread_cases,
    run_format_parts_case,
)
from tests.fakes.fakes_chat import FakeChatModel


def test_the_thread_set_loads_with_two_thread_cases_for_every_type_and_more_hypothetical_cases():
    cases = load_thread_cases(FORMAT_PARTS_THREAD_CASES_PATH)

    threads = Counter(c.type for c in cases if c.follow_ups)
    assert all(threads[t] >= 2 for t in QuestionType)
    # AF0 had six hypothetical cases, one label above its bar: the new set adds more of them.
    assert sum(c.type is QuestionType.hypothetical and not c.follow_ups for c in cases) >= 4


def test_a_label_that_does_not_fit_the_type_fails_naming_the_case(tmp_path):
    raw = json.loads(FORMAT_PARTS_THREAD_CASES_PATH.read_text(encoding="utf-8"))
    raw[0]["labels"]["steps"] = True  # a story has no `steps`
    path = tmp_path / "cases.json"
    path.write_text(json.dumps(raw), encoding="utf-8")

    with pytest.raises(ValueError, match=raw[0]["id"]):
        load_thread_cases(path)


def test_case_ids_are_unique_across_both_files():
    ids = [c.id for c in load_cases("all")]

    assert len(ids) == len(set(ids))


def test_cases_af0_is_todays_set_and_af3_and_all_add_the_thread_cases():
    af0 = load_format_parts_cases(FORMAT_PARTS_EVAL_CASES_PATH)
    af3 = load_thread_cases(FORMAT_PARTS_THREAD_CASES_PATH)

    assert load_cases("af0") == af0 and len(af0) == 30
    assert load_cases("af3") == af3
    assert load_cases("all") == [*af0, *af3]


def test_a_thread_case_reaches_the_call_as_its_answers_in_order():
    case = next(c for c in load_thread_cases(FORMAT_PARTS_THREAD_CASES_PATH) if c.follow_ups)
    model = FakeChatModel(["not json", "not json"])

    run_format_parts_case(model, case, max_tokens=300, context=build_format_parts_context())

    user = model.calls[0][0][-1].content
    block = user.split("<answer>")[1].split("</answer>")[0]
    assert case.answers == [case.answer, *case.follow_ups]
    assert all(answer in block for answer in case.answers)
    assert block.index(case.answer) < block.index(case.follow_ups[0])


def perfect_reply(case: FormatPartsCase) -> str:
    quote = case.answers[-1][:60].strip()
    return json.dumps(
        {
            "parts": [
                {"part": s.part.value, "present": bool(case.label(s.part)), "quote": quote if case.label(s.part) else None}
                for s in FORMAT_PARTS[case.type]
            ]
        }
    )


@pytest.mark.parametrize(("flag", "count"), [("af3", 14), ("all", 44)])
def test_main_runs_the_chosen_cases_through_the_runner(flag, count, capsys):
    cases = load_cases(flag)
    model = FakeChatModel([perfect_reply(c) for c in cases])

    assert main(["--task", "format_parts", "--cases", flag], chat_model=model) == 0

    out = capsys.readouterr().out
    assert f"cases={count}" in out
    assert len(model.calls) == count


def test_the_default_is_all_the_cases(capsys):
    main(["--task", "format_parts"], chat_model=FakeChatModel(default="not json"))

    assert "cases=44" in capsys.readouterr().out


def test_an_unknown_cases_value_is_refused():
    with pytest.raises(SystemExit):
        main(["--task", "format_parts", "--cases", "nope"], chat_model=FakeChatModel())

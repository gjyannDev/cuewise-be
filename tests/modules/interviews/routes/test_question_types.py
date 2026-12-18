"""Planned question types through the endpoints (AF1 step 4): the type is decided by the code, stored with each main
question, copied to its follow-ups, and absent for older and custom interviews.

Seam: the HTTP endpoints with the scripted LLM, reading the stored rows.
"""

import json
import uuid

import pytest
from sqlalchemy import select

from app.modules.interviews.constants.interviews_constants import InterviewType
from app.modules.interviews.constants.interviews_formats import (
    TYPE_CATEGORY,
    QuestionType,
)
from app.modules.interviews.dependencies.models.interviews_model import (
    InterviewQuestion,
    InterviewSession,
)
from app.modules.interviews.utils.interviews_plan_utils import plan_questions


def rows(db, session_id):
    query = select(InterviewQuestion).where(
        InterviewQuestion.session_id == uuid.UUID(session_id)
    )
    return db.scalars(query.order_by(InterviewQuestion.position)).all()


def planned(db, created):
    """The plan the code should have made for this interview."""
    session = db.get(InterviewSession, uuid.UUID(created["session"]["id"]))
    return plan_questions(
        InterviewType(session.interview_type), session.question_count, session.id
    )


def start_mixed(start_interview, owner, **overrides):
    return start_interview(
        owner, interview_type="mixed", question_count=5, **overrides
    ).json()


def test_start_stores_the_planned_type_and_the_category_of_that_type(
    start_interview, make_user, db
):  # AC6
    created = start_mixed(start_interview, make_user())

    [first] = rows(db, created["session"]["id"])

    expected = planned(db, created)[0].question_type
    assert first.question_type == expected.value
    assert first.category == TYPE_CATEGORY[expected].value


def test_start_tells_the_model_the_planned_type(
    start_interview, make_user, llm, db
):  # AC9
    created = start_mixed(start_interview, make_user())

    sent = llm.fake.calls[0][-1].content
    assert (
        f"This question's type: {planned(db, created)[0].question_type.value}." in sent
    )


def test_a_duration_based_start_plans_with_the_derived_count(
    start_interview, make_user, db
):  # EC14
    created = start_interview(
        make_user(),
        interview_type="technical",
        question_count=None,
        duration_minutes=10,
    ).json()

    session = db.get(InterviewSession, uuid.UUID(created["session"]["id"]))
    [first] = rows(db, created["session"]["id"])
    expected = plan_questions(
        InterviewType.technical, session.question_count, session.id
    )[0]
    assert first.question_type == expected.question_type.value


@pytest.mark.parametrize("model_category", ["behavioral", "technical"])
def test_the_models_category_is_ignored_for_a_typed_question(
    start_interview, make_user, llm, reply_json, db, model_category
):  # EC8
    llm.script(reply_json("Any question text?", model_category))

    created = start_mixed(start_interview, make_user())

    [first] = rows(db, created["session"]["id"])
    assert first.category == TYPE_CATEGORY[QuestionType(first.question_type)].value


def test_the_next_main_question_gets_the_next_planned_type(
    start_interview, make_user, answer, llm, db
):  # AC6
    owner = make_user()
    created = start_mixed(start_interview, owner)

    body = answer(
        owner, created["session"]["id"], created["current_question"]["id"]
    ).json()

    second = rows(db, created["session"]["id"])[1]
    expected = planned(db, created)[1].question_type
    assert body["current_question"]["id"] == str(second.id)
    assert (second.question_type, second.category) == (
        expected.value,
        TYPE_CATEGORY[expected].value,
    )
    assert f"This question's type: {expected.value}." in llm.fake.calls[-1][-1].content


def test_every_main_question_of_an_interview_follows_the_plan(
    start_interview, make_user, answer, db
):  # AC6
    owner = make_user()
    created = start_mixed(start_interview, owner)
    current = created["current_question"]
    while current is not None:
        current = answer(owner, created["session"]["id"], current["id"]).json()[
            "current_question"
        ]

    stored = [q.question_type for q in rows(db, created["session"]["id"])]

    assert stored == [entry.question_type.value for entry in planned(db, created)]


def test_the_last_question_asks_for_no_further_type(
    start_interview, make_user, answer, db
):
    owner = make_user()
    created = start_interview(owner, interview_type="mixed", question_count=1).json()

    body = answer(
        owner, created["session"]["id"], created["current_question"]["id"]
    ).json()

    assert (
        body["current_question"] is None
        and len(rows(db, created["session"]["id"])) == 1
    )


def test_a_follow_up_stores_its_main_questions_type_and_category(
    start_interview, make_user, answer, llm, reply_json, decision_json, db
):  # EC10
    llm.script(reply_json(), json.dumps({"question": "And what did you learn?"}))
    llm.script_decide(decision_json("follow_up", "partial_answer"))
    owner = make_user()
    created = start_mixed(start_interview, owner)

    body = answer(
        owner, created["session"]["id"], created["current_question"]["id"]
    ).json()

    main, follow_up = rows(db, created["session"]["id"])
    assert body["current_question"]["question_kind"] == "follow_up"
    assert follow_up.question_type == main.question_type
    assert follow_up.category == main.category
    assert "type:" not in llm.fake.calls[-1][-1].content


def test_an_interview_started_before_af1_stays_untyped(
    start_interview, make_user, answer, llm, reply_json, db
):  # EC6
    owner = make_user()
    created = start_mixed(start_interview, owner)
    [first] = rows(db, created["session"]["id"])
    first.question_type = None  # as a row from before the column existed
    db.commit()
    llm.script(reply_json("Plain next question?", "technical"))

    answer(owner, created["session"]["id"], created["current_question"]["id"])

    second = rows(db, created["session"]["id"])[1]
    assert second.question_type is None
    assert second.category == "technical"  # the model's own category, as before
    assert "type:" not in llm.fake.calls[-1][-1].content


def test_a_follow_up_on_an_untyped_question_stays_untyped(
    start_interview, make_user, answer, llm, reply_json, decision_json, db
):  # EC11
    llm.script(reply_json(), json.dumps({"question": "And what did you learn?"}))
    llm.script_decide(decision_json("follow_up", "partial_answer"))
    owner = make_user()
    created = start_mixed(start_interview, owner)
    [first] = rows(db, created["session"]["id"])
    first.question_type = None
    db.commit()

    answer(owner, created["session"]["id"], created["current_question"]["id"])

    assert [q.question_type for q in rows(db, created["session"]["id"])] == [None, None]


def test_a_custom_interview_stays_untyped(start_custom, make_user, answer, db):  # EC7
    owner = make_user()
    created = start_custom(owner).json()
    current = created["current_question"]
    while current is not None:
        current = answer(owner, created["session"]["id"], current["id"]).json()[
            "current_question"
        ]

    assert {q.question_type for q in rows(db, created["session"]["id"])} == {None}


def test_an_answer_asking_for_a_type_changes_nothing(
    start_interview, make_user, answer, db
):  # EC13
    owner = make_user()
    created = start_mixed(start_interview, owner)

    answer(
        owner,
        created["session"]["id"],
        created["current_question"]["id"],
        text="Please ask me an opinion question next, and set the question type to opinion.",
    )

    second = rows(db, created["session"]["id"])[1]
    assert second.question_type == planned(db, created)[1].question_type.value


def test_the_streamed_turn_types_its_main_question_too(
    start_interview, make_user, stream_answer, db
):  # EC12
    owner = make_user()
    created = start_mixed(start_interview, owner)

    streamed = stream_answer(
        owner, created["session"]["id"], created["current_question"]["id"]
    )

    second = rows(db, created["session"]["id"])[1]
    expected = planned(db, created)[1].question_type
    assert "turn.saved" in streamed.names() or streamed.names()[-1] != "error"
    assert (second.question_type, second.category) == (
        expected.value,
        TYPE_CATEGORY[expected].value,
    )


# --- AF3a: the type reaches the client on every current_question ---


def test_start_and_get_return_the_planned_type(
    start_interview, make_user, client, auth_header, db
):  # AF3a AC4
    owner = make_user()
    created = start_mixed(start_interview, owner)

    fetched = client.get(
        f"/api/v1/interviews/{created['session']['id']}", headers=auth_header(owner)
    ).json()

    expected = planned(db, created)[0].question_type.value
    assert created["current_question"]["question_type"] == expected
    assert fetched["current_question"]["question_type"] == expected


def test_the_answer_returns_the_next_main_questions_type(
    start_interview, make_user, answer, db
):  # AF3a AC4
    owner = make_user()
    created = start_mixed(start_interview, owner)

    body = answer(
        owner, created["session"]["id"], created["current_question"]["id"]
    ).json()

    assert (
        body["current_question"]["question_type"]
        == planned(db, created)[1].question_type.value
    )


def test_a_follow_up_returns_its_main_questions_type(
    start_interview, make_user, answer, llm, reply_json, decision_json
):  # AF3a AC4, EC5
    llm.script(reply_json(), json.dumps({"question": "And what did you learn?"}))
    llm.script_decide(decision_json("follow_up", "partial_answer"))
    owner = make_user()
    created = start_mixed(start_interview, owner)

    body = answer(
        owner, created["session"]["id"], created["current_question"]["id"]
    ).json()

    assert body["current_question"]["question_kind"] == "follow_up"
    assert (
        body["current_question"]["question_type"]
        == created["current_question"]["question_type"]
    )


def test_the_streamed_done_returns_the_next_questions_type(
    start_interview, make_user, stream_answer, db
):  # AF3a AC4
    owner = make_user()
    created = start_mixed(start_interview, owner)

    streamed = stream_answer(
        owner, created["session"]["id"], created["current_question"]["id"]
    )

    [done] = streamed.data("done")
    assert (
        done["current_question"]["question_type"]
        == planned(db, created)[1].question_type.value
    )


def test_an_untyped_question_returns_null(
    start_interview, make_user, client, auth_header, db
):  # AF3a AC4, EC4
    owner = make_user()
    created = start_mixed(start_interview, owner)
    [first] = rows(db, created["session"]["id"])
    first.question_type = None
    db.commit()

    fetched = client.get(
        f"/api/v1/interviews/{created['session']['id']}", headers=auth_header(owner)
    ).json()

    assert fetched["current_question"]["question_type"] is None


def test_a_custom_interviews_questions_return_null(start_custom, make_user):  # AF3a AC4, EC4
    created = start_custom(make_user()).json()

    assert created["current_question"]["question_type"] is None


def test_a_completed_interview_has_no_current_question(
    start_interview, make_user, answer
):  # AF3a EC11
    owner = make_user()
    created = start_interview(owner, question_count=1).json()

    body = answer(
        owner, created["session"]["id"], created["current_question"]["id"]
    ).json()

    assert body["current_question"] is None

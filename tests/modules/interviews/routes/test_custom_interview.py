"""POST /api/v1/interviews/custom: an interview made of the candidate's own pasted questions (spec: c1-custom-backend)."""

import json
import uuid

import pytest
from sqlalchemy import func, select

from app.modules.interviews.ai.calls.interviews_feedback import WriteText
from app.modules.interviews.constants.interviews_constants import (
    CATEGORY_CRITERIA,
    CLOSING_REACTIONS,
    REACTION_POOLS,
    QuestionCategory,
)
from app.modules.interviews.dependencies.models.interviews_knowledge_model import (
    InterviewSessionChunk,
)
from app.modules.interviews.dependencies.models.interviews_model import (
    InterviewFeedback,
    InterviewQuestion,
    InterviewSession,
)

CUSTOM = "/api/v1/interviews/custom"
INTERVIEWS = "/api/v1/interviews"


def _stored(db, session_id):
    query = select(InterviewQuestion).where(InterviewQuestion.session_id == uuid.UUID(session_id))
    return list(db.scalars(query.order_by(InterviewQuestion.position)))


def _no_llm_call(llm):
    assert [p.calls for p in (llm.fake, llm.decide, llm.score, llm.write)] == [[], [], [], []]
    assert llm.summary.calls == []


def test_a_custom_start_stores_the_questions_in_order(start_custom, make_user, db):  # AC1, EC1
    r = start_custom(make_user(), interview_type="technical", questions=["Q one?", "Q two?", "Q three?"])

    assert r.status_code == 201
    body = r.json()
    session = body["session"]
    assert (session["mode"], session["question_count"], session["duration_minutes"]) == ("custom", 3, None)
    assert (session["interview_type"], session["use_profile"], session["job_description"]) == ("technical", False, None)
    assert (body["current_question"]["position"], body["current_question"]["text"]) == (1, "Q one?")
    rows = _stored(db, session["id"])
    assert [(q.position, q.main_number, q.text) for q in rows] == [(1, 1, "Q one?"), (2, 2, "Q two?"), (3, 3, "Q three?")]
    assert {(q.kind, q.category, q.source) for q in rows} == {("main", "technical", "stored")}


def test_questions_are_trimmed_and_blanks_dropped(start_custom, make_user, db):  # AC1, EC2
    r = start_custom(make_user(), questions=["  Q1  ", "", "   ", "Q2"])

    assert r.status_code == 201
    assert r.json()["session"]["question_count"] == 2
    assert [q.text for q in _stored(db, r.json()["session"]["id"])] == ["Q1", "Q2"]


@pytest.mark.parametrize("questions", [[], ["", "  "]], ids=["empty", "all-blank"])
def test_no_question_is_422(start_custom, make_user, db, questions):  # AC2, EC3
    r = start_custom(make_user(), questions=questions)

    assert r.status_code == 422
    assert db.scalar(select(func.count()).select_from(InterviewSession)) == 0


def test_eleven_questions_are_422_and_ten_are_201(start_custom, make_user):  # AC2, EC4
    user = make_user()

    over = start_custom(user, questions=[f"Question {i}?" for i in range(11)])
    ok = start_custom(user, questions=[f"Question {i}?" for i in range(10)])

    assert over.status_code == 422
    assert "10" in over.json()["error"]["details"][0]["issue"]
    assert ok.status_code == 201


def test_a_long_question_names_its_index_never_its_text(start_custom, make_user):  # AC2, EC5
    user = make_user()
    secret = "S" * 501

    r = start_custom(user, questions=["Fine?", secret])

    assert r.status_code == 422
    assert r.json()["error"]["details"][0]["field"] == "body.questions.1"
    assert secret not in r.text
    assert start_custom(user, questions=["S" * 500]).status_code == 201


def test_a_mixed_list_is_422(start_custom, make_user):  # AC2, EC6
    assert start_custom(make_user(), interview_type="mixed").status_code == 422


@pytest.mark.parametrize(
    "extra",
    [
        {"question_count": 3},
        {"duration_minutes": 10},
        {"job_description": "A job."},
        {"use_profile": True},
        {"show_format_hint": True},
        {"show_format_hint": False},
        {"status": "completed"},
    ],
    ids=lambda e: next(iter(e)) + str(next(iter(e.values()))),
)
def test_an_extra_field_is_422(start_custom, make_user, extra):  # AC2, EC7; AF3a AC3, EC3
    assert start_custom(make_user(), **extra).status_code == 422


@pytest.mark.parametrize(
    "questions", ["Q?", ["Fine?", 5], ["Fine?", None], {"a": "b"}], ids=["string", "number", "null", "object"]
)
def test_a_wrong_type_is_422(start_custom, make_user, questions):  # AC2, EC8
    assert start_custom(make_user(), questions=questions).status_code == 422


def test_a_nul_character_is_422_not_a_database_error(start_custom, make_user):  # review R1
    r = start_custom(make_user(), questions=["Fine?", "Bad\u0000text?"])

    assert r.status_code == 422
    assert r.json()["error"]["details"][0]["field"] == "body.questions.1"
    assert "Bad" not in r.text


def test_more_than_fifty_raw_items_are_422(start_custom, make_user):  # AC2, EC9
    r = start_custom(make_user(), questions=["Q?"] + [""] * 50)

    assert r.status_code == 422


def test_a_custom_start_abandons_the_one_in_progress(start_interview, start_custom, make_user, client, auth_header):
    # AC3, EC10
    user = make_user()
    old = start_interview(user).json()["session"]["id"]

    new = start_custom(user).json()["session"]["id"]

    states = {i: client.get(f"/api/v1/interviews/{i}", headers=auth_header(user)).json()["session"]["status"] for i in (old, new)}
    assert states == {old: "abandoned", new: "in_progress"}


def test_a_custom_start_calls_no_model_and_stores_no_notes(start_custom, make_user, llm, db):  # AC3, EC11
    r = start_custom(make_user())

    assert r.status_code == 201
    _no_llm_call(llm)
    assert db.scalar(select(func.count()).select_from(InterviewSessionChunk)) == 0


# --- The custom turn: every answer moves to the next pasted question; the last one completes. No model runs. ---

CLOSINGS = {line for lines in CLOSING_REACTIONS.values() for line in lines}
MOVE_ONS = {line for lines in REACTION_POOLS.values() for line in lines}


@pytest.fixture
def custom(start_custom, make_user):
    """An owner with a started custom interview of three questions, as (owner, start response body)."""
    owner = make_user()
    return owner, start_custom(owner, questions=["First?", "Second?", "Third?"]).json()


@pytest.fixture(params=["plain", "stream"])
def turn(request, answer, stream_answer):
    """Answer the current question through the plain or the streamed route: turn(owner, body) -> the answer's result."""

    def plain(owner, body):
        r = answer(owner, body["session"]["id"], body["current_question"]["id"])
        assert r.status_code == 201
        return r.json()

    def streamed(owner, body):
        t = stream_answer(owner, body["session"]["id"], body["current_question"]["id"])
        assert t.status_code == 200
        return t.data("done")[0]

    return plain if request.param == "plain" else streamed


def test_each_answer_moves_to_the_next_pasted_question(custom, turn, llm):  # AC4, EC12
    owner, body = custom

    done = turn(owner, body)

    assert done["session"]["status"] == "in_progress"
    assert done["current_question"]["text"] == "Second?"
    assert done["reaction"]["text"] in MOVE_ONS
    _no_llm_call(llm)


def test_the_last_answer_completes_with_a_closing(start_custom, make_user, turn, llm):
    # AC4, EC13
    owner = make_user()
    body = start_custom(owner, questions=["First?", "Second?"]).json()

    done = turn(owner, turn(owner, body))

    assert done["session"]["status"] == "completed"
    assert done["current_question"] is None
    assert done["reaction"]["text"] in CLOSINGS
    _no_llm_call(llm)


def test_a_one_question_interview_completes_on_its_answer(start_custom, make_user, turn, llm):  # AC4, EC14
    owner = make_user()
    body = start_custom(owner, questions=["Only?"]).json()

    done = turn(owner, body)

    assert (done["session"]["status"], done["current_question"]) == ("completed", None)
    assert done["reaction"]["text"] in CLOSINGS
    _no_llm_call(llm)


def test_a_stale_question_id_is_409(custom, answer):  # AC4, EC15
    owner, body = custom
    answer(owner, body["session"]["id"], body["current_question"]["id"])

    r = answer(owner, body["session"]["id"], body["current_question"]["id"])

    assert r.status_code == 409
    assert r.json()["error"]["code"] == "QUESTION_NOT_CURRENT"


# --- Feedback for a custom interview (C3 lifted C1's refusal) ---


def _feedback(client, auth_header, user, session_id):
    return client.post(f"{INTERVIEWS}/{session_id}/feedback", headers=auth_header(user))


def test_a_finished_custom_interview_gets_feedback_on_its_pasted_questions(
    client, auth_header, start_custom, make_user, answer, llm, db
):  # C3 AC1, EC1 (replaces C1's refusal)
    quote = "moved the billing retries onto a queue"
    text = f"At my last job I {quote} so customers were never charged twice, and support tickets dropped by half."
    scores = {c.value: 3 for c in CATEGORY_CRITERIA[QuestionCategory.technical]}
    llm.script_score(
        json.dumps(
            {
                "enough_evidence": True,
                "questions": [
                    {
                        "main_number": 1,
                        "scores": scores,
                        "evidence": [{"criterion": "correctness", "quote": quote, "reason": "Names the change."}],
                    }
                ],
            }
        )
    )
    llm.script_write(
        WriteText(
            "You gave a clear answer.",
            ("You named the change.", "You gave a result."),
            ("Add the trade-offs.", "Keep it shorter."),
            ("Practise it out loud.",),
            {1: "Good; add a number."},
        ).render()
    )
    owner = make_user()
    body = start_custom(owner, interview_type="technical", questions=["Only pasted question?"]).json()
    answer(owner, body["session"]["id"], body["current_question"]["id"], text)

    r = _feedback(client, auth_header, owner, body["session"]["id"])

    assert r.status_code == 201
    assert [q["question"] for q in r.json()["questions"]] == ["Only pasted question?"]
    assert set(r.json()["questions"][0]["scores"]) == set(scores)
    assert db.scalar(select(func.count()).select_from(InterviewFeedback)) == 1


def test_feedback_for_another_users_custom_interview_is_404(client, auth_header, custom, make_user):  # AC7, EC18
    _, body = custom

    r = _feedback(client, auth_header, make_user(email="stranger@example.com"), body["session"]["id"])

    assert r.status_code == 404


def test_the_transcript_of_a_finished_custom_interview_shows_every_pasted_question(
    client, auth_header, start_custom, make_user, turn
):  # AC8, EC22
    owner = make_user()
    body = start_custom(owner, questions=["First?", "Second?"]).json()
    session_id = body["session"]["id"]

    turn(owner, turn(owner, body))

    r = client.get(f"{INTERVIEWS}/{session_id}/messages", headers=auth_header(owner))
    assert r.status_code == 200
    items = r.json()["items"]
    assert [(i["kind"], i["position"]) for i in items] == [
        ("question", 1),
        ("answer", 1),
        ("reaction", 1),
        ("question", 2),
        ("answer", 2),
        ("reaction", 2),
    ]
    assert [i["text"] for i in items if i["kind"] == "question"] == ["First?", "Second?"]

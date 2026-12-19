"""AF4a: interview_sessions.practice_style / drill_type (AC1, EC4) and the interview_drill_attempts table."""

import pytest
from sqlalchemy.exc import IntegrityError

from app.modules.interviews.constants.interviews_constants import (
    InterviewType,
    JobRole,
    Level,
    PracticeStyle,
    QuestionCategory,
)
from app.modules.interviews.dependencies.models.interviews_model import (
    InterviewDrillAttempt,
    InterviewQuestion,
    InterviewSession,
)
from app.modules.interviews.repositories.interviews_repository import (
    InterviewsRepository,
)


def _session(db, make_user, **extra) -> InterviewSession:
    session = InterviewSession(
        user_id=make_user().id,
        role=JobRole.backend,
        level=Level.mid,
        interview_type=InterviewType.behavioral,
        question_count=3,
        **extra,
    )
    db.add(session)
    db.commit()
    return session


def _question(db, session) -> InterviewQuestion:
    question = InterviewQuestion(
        session_id=session.id,
        position=1,
        text="Q?",
        category=QuestionCategory.behavioral,
        question_type="hypothetical",
    )
    db.add(question)
    db.commit()
    return question


def test_a_session_saved_without_the_new_columns_reads_as_an_interview(db, make_user):  # EC4
    session = _session(db, make_user)
    db.expire_all()

    row = db.get(InterviewSession, session.id)
    assert row.practice_style == PracticeStyle.interview
    assert row.drill_type is None


def test_a_drill_session_reads_back_its_style_and_type(db, make_user):
    session = _session(db, make_user, practice_style=PracticeStyle.drill, drill_type="hypothetical")
    db.expire_all()

    row = db.get(InterviewSession, session.id)
    assert row.practice_style == PracticeStyle.drill
    assert row.drill_type == "hypothetical"


def test_an_unmarked_attempt_reads_back_with_no_parts(db, make_user):
    session = _session(db, make_user, practice_style=PracticeStyle.drill, drill_type="hypothetical")
    question = _question(db, session)
    db.add(
        InterviewDrillAttempt(
            session_id=session.id, question_id=question.id, attempt_number=1, answer="a", marked=False
        )
    )
    db.commit()
    db.expire_all()

    row = db.query(InterviewDrillAttempt).one()
    assert (row.marked, row.parts, row.tip, row.latency_ms) == (False, None, None, None)


def test_a_marked_attempt_keeps_its_parts_in_order(db, make_user):
    session = _session(db, make_user, practice_style=PracticeStyle.drill, drill_type="hypothetical")
    question = _question(db, session)
    parts = [{"part": "approach", "state": "present", "quote": "I would"}, {"part": "steps", "state": "missing", "quote": None}]
    db.add(
        InterviewDrillAttempt(
            session_id=session.id, question_id=question.id, attempt_number=1, answer="a", marked=True, parts=parts
        )
    )
    db.commit()
    db.expire_all()

    assert db.query(InterviewDrillAttempt).one().parts == parts


def test_two_attempts_cannot_take_the_same_number_for_a_question(db, make_user):  # EC11 backstop
    session = _session(db, make_user, practice_style=PracticeStyle.drill, drill_type="hypothetical")
    question = _question(db, session)
    for _ in range(2):
        db.add(
            InterviewDrillAttempt(
                session_id=session.id, question_id=question.id, attempt_number=1, answer="a", marked=False
            )
        )

    with pytest.raises(IntegrityError):
        db.commit()
    db.rollback()


def test_a_drills_attempts_are_listed_in_attempt_order_not_insert_order(db, make_user):  # R2
    session = _session(db, make_user, practice_style=PracticeStyle.drill, drill_type="hypothetical")
    question = _question(db, session)
    for number in (2, 1):
        db.add(
            InterviewDrillAttempt(
                session_id=session.id, question_id=question.id, attempt_number=number, answer="a", marked=False
            )
        )
        db.commit()

    listed = InterviewsRepository(db).list_session_attempts(session.id)

    assert [a.attempt_number for a in listed] == [1, 2]

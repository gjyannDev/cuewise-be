"""interview_questions.question_type (AF1 step 2; EC15): nullable, so rows saved without it read as None."""

from app.modules.interviews.constants.interviews_constants import (
    InterviewType,
    JobRole,
    Level,
    QuestionCategory,
)
from app.modules.interviews.dependencies.models.interviews_model import (
    InterviewQuestion,
    InterviewSession,
)


def _session(db, make_user) -> InterviewSession:
    session = InterviewSession(
        user_id=make_user().id,
        role=JobRole.backend,
        level=Level.mid,
        interview_type=InterviewType.mixed,
        question_count=3,
    )
    db.add(session)
    db.commit()
    return session


def test_a_question_saved_without_a_type_reads_back_as_none(db, make_user):
    session = _session(db, make_user)
    question = InterviewQuestion(
        session_id=session.id,
        position=1,
        text="Q?",
        category=QuestionCategory.technical,
    )
    db.add(question)
    db.commit()
    db.expire_all()

    assert db.get(InterviewQuestion, question.id).question_type is None


def test_a_stored_type_reads_back(db, make_user):
    session = _session(db, make_user)
    question = InterviewQuestion(
        session_id=session.id,
        position=1,
        text="Q?",
        category=QuestionCategory.behavioral,
        question_type="story",
    )
    db.add(question)
    db.commit()
    db.expire_all()

    assert db.get(InterviewQuestion, question.id).question_type == "story"

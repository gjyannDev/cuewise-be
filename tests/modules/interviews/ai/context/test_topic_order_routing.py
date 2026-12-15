"""The U5d topic-order interviewer prompts (v11 for a job description, v12 for a résumé): what each input case sends.

The registry's routes already map a data variant to a version, and the variants follow the input cases: plain = job
description only, profile = a résumé (with or without a job description), notes = neither input. So the new versions
are tried by pinning them (the eval arm) and shipped, per case, by pointing the route at them (U5d AC3, AC5).
"""

import uuid

import pytest

from app.ai.prompts.prompts_registry import prompt_registry
from app.modules.interviews.ai.context.interviews_context import (
    CONTEXT_MANAGER,
    InterviewerInputs,
    build_context_manager,
)
from app.modules.interviews.constants.interviews_constants import (
    INTERVIEWER_STREAM_TASK,
    FollowUpAction,
    FollowUpGap,
    InterviewType,
    JobRole,
    Level,
)
from app.modules.interviews.utils.interviews_knowledge_utils import ReferenceNote
from app.modules.interviews.utils.interviews_utils import QuestionTurn
from app.modules.profile.schemas.profile_schema import CandidateProfile, Project, Role

PROFILE = CandidateProfile(
    skills=["ZZSKILL-Kafka"],
    roles=[Role(title="Backend Engineer", summary="ZZSUMMARY built a ledger.")],
    projects=[Project(name="ZZPROJECT-ledger", description="Double-entry.", technologies=["PostgreSQL"])],
)
NOTES = (ReferenceNote(uuid.uuid7(), "API design", "Probe versioning.", 1, None),)


def inputs(**overrides) -> InterviewerInputs:
    values = {
        "role": JobRole.backend,
        "level": Level.mid,
        "interview_type": InterviewType.technical,
        "question_count": 5,
        "job_description": "Payments APIs in Python.",
        "turns": [],
    }
    return InterviewerInputs(**(values | overrides))


def system_text(built) -> str:
    return built.messages[0].content


def test_the_routes_send_v12_for_a_resume_and_keep_the_others():  # AC5: the ranking kept v12 for both résumé cases, not v11
    jd_only = CONTEXT_MANAGER.build(INTERVIEWER_STREAM_TASK, inputs())
    resume = CONTEXT_MANAGER.build(INTERVIEWER_STREAM_TASK, inputs(candidate_profile=PROFILE))
    resume_only = CONTEXT_MANAGER.build(
        INTERVIEWER_STREAM_TASK, inputs(job_description=None, candidate_profile=PROFILE)
    )
    neither = CONTEXT_MANAGER.build(INTERVIEWER_STREAM_TASK, inputs(job_description=None, reference_notes=NOTES))

    assert [b.prompt_version for b in (jd_only, resume, resume_only, neither)] == [
        "interviewer_v17",
        "interviewer_v19",
        "interviewer_v19",
        "interviewer_v18",
    ]


def test_a_pinned_plain_version_is_what_a_job_description_only_interview_sends():  # AC3
    manager = build_context_manager(stream_plain_version="interviewer_v11")

    built = manager.build(INTERVIEWER_STREAM_TASK, inputs())

    assert built.prompt_version == "interviewer_v11"
    assert "must-haves" in system_text(built) and "nice-to-haves" in system_text(built)


@pytest.mark.parametrize("job_description", ["Payments APIs in Python.", None])
def test_a_pinned_profile_version_is_what_a_resume_interview_sends_with_or_without_a_job_description(job_description):  # AC3
    manager = build_context_manager(stream_profile_version="interviewer_v12")

    built = manager.build(INTERVIEWER_STREAM_TASK, inputs(job_description=job_description, candidate_profile=PROFILE))

    assert built.prompt_version == "interviewer_v12"
    assert "<candidate_profile>" in built.messages[1].content
    assert "also lists" in system_text(built)  # job description + résumé: skills both name first
    assert "With a profile but no job description" in system_text(built)  # résumé only


def test_pinning_the_topic_order_leaves_the_neither_case_on_its_own_prompt():  # AC3: neither is unchanged
    manager = build_context_manager(stream_plain_version="interviewer_v11", stream_profile_version="interviewer_v12")

    built = manager.build(INTERVIEWER_STREAM_TASK, inputs(job_description=None, reference_notes=NOTES))

    assert built.prompt_version == "interviewer_v18"


def test_the_topic_order_applies_to_main_questions_only():  # the follow-up rules are v5's, word for word
    follow_up = inputs(
        turns=[QuestionTurn("Q1?", "technical", "A1.")], mode=FollowUpAction.follow_up, gap=FollowUpGap.no_tradeoff
    )
    pinned = build_context_manager(stream_plain_version="interviewer_v11").build(INTERVIEWER_STREAM_TASK, follow_up)
    shipped = CONTEXT_MANAGER.build(INTERVIEWER_STREAM_TASK, follow_up)

    assert pinned.messages[1:] == shipped.messages[1:]  # same data, same status block
    registry = prompt_registry()
    follow_up_rules = registry.text("interviewer_v5").split("For a follow-up:")[1]
    assert registry.text("interviewer_v11").split("For a follow-up:")[1] == follow_up_rules


@pytest.mark.parametrize(
    ("version", "parent"),
    [
        ("interviewer_v11", "interviewer_v5"),
        ("interviewer_v11_json", "interviewer_v4"),
        ("interviewer_v12", "interviewer_v8"),
        ("interviewer_v12_json", "interviewer_v8_json"),
        ("interviewer_v13", "interviewer_v12"),
        ("interviewer_v13_json", "interviewer_v12_json"),
    ],
)
def test_each_new_prompt_changes_only_the_topic_rules_of_its_parent(version, parent):  # AC3: one cause per comparison
    registry = prompt_registry()
    new, old = registry.text(version).splitlines(), registry.text(parent).splitlines()

    changed = [line for line in new if line not in old]

    assert changed  # something changed ...
    assert all(("topic" in line or "profile" in line) for line in changed)  # ... and only the topic and profile rules


def test_the_json_twins_carry_the_same_order_as_their_streamed_prompts():
    registry = prompt_registry()

    for streamed, json_twin in (("interviewer_v11", "interviewer_v11_json"), ("interviewer_v12", "interviewer_v12_json")):
        order = [line for line in registry.text(streamed).splitlines() if "in this order" in line]
        assert order and all(line in registry.text(json_twin).splitlines() for line in order)


def test_only_the_prompts_the_ranking_kept_are_live():  # AC5: v12 won the résumé cases; v11 lost the job-description case
    registry = prompt_registry()

    assert registry.versions["interviewer_v11"].status == "experiment"
    assert registry.versions["interviewer_v11_json"].status == "experiment"
    assert registry.versions["interviewer_v12"].status == "live"
    assert registry.versions["interviewer_v12_json"].status == "live"


def test_the_blocking_route_sends_the_json_twin_of_the_kept_prompt():
    registry = prompt_registry()

    assert (
        registry.route("interviews/interviewer_turn", "profile")
        == "interviewer_v19_json"
    )
    assert (
        registry.route("interviews/interviewer_turn", "plain") == "interviewer_v17_json"
    )


def test_v13_names_a_listed_item_with_you_listed_and_never_as_something_the_candidate_did():  # review R6
    registry = prompt_registry()

    for version in ("interviewer_v13", "interviewer_v13_json"):
        text = registry.text(version)
        assert '"you listed"' in text and 'never "the service you built"' in text
        assert registry.versions[version].status == "experiment"  # not routed until its run is read
    assert 'never "the service you built"' not in registry.text("interviewer_v12")  # v12 had the weaker wording

"""U5n Step 3: the generation eval's setups grouped by input case (AC1; seam: the public setup loader).

The groups come from `input_case`, the same helper retrieval uses, so the eval and the app agree on what "with a job
description", "résumé only", "both" and "neither" mean. A résumé setup reuses a base setup's role, level and synthetic
profile; its id differs from the base's so a sheet never confuses the two.
"""

import json
import re
from collections import Counter

import pytest

from app.modules.interviews.constants.interviews_constants import InputCase
from app.modules.interviews.tooling.evals.interviews_rag_evals import (
    GENERATION_KEYWORDS_PATH,
    SetupError,
    load_generation_profiles,
    load_grouped_setups,
)

JD_IDS = {
    "strong-backend-mid",
    "long-history-backend-senior",
    "long-job-description-frontend-junior",
    "notes-fullstack-mid",
    "notes-designer-mid",
    "notes-qa-junior",
    "notes-devops-senior",
    "notes-mobile-mid",
}
JD_RESUME_IDS = {
    "strong-backend-mid+resume",
    "long-history-backend-senior+resume",
    "long-job-description-frontend-junior+resume",
}
RESUME_IDS = {
    "near-empty-data-intern+resume",
    "complete-behavioral-junior+resume",
    "strong-backend-mid-no-jd+resume",
}


@pytest.fixture(scope="module")
def setups():
    return load_grouped_setups()


def ids_of(setups, group: InputCase) -> set[str]:
    return {s.case.id for s in setups if s.group == group}


def test_the_shipped_setups_form_four_groups_of_8_5_3_and_3(setups):
    assert Counter(s.group for s in setups) == {
        InputCase.jd: 8,
        InputCase.neither: 5,
        InputCase.resume: 3,
        InputCase.jd_resume: 3,
    }


def test_each_group_holds_the_planned_setups(setups):
    assert ids_of(setups, InputCase.jd) == JD_IDS
    assert ids_of(setups, InputCase.jd_resume) == JD_RESUME_IDS
    assert ids_of(setups, InputCase.resume) == RESUME_IDS
    assert {"near-empty-data-intern", "complete-behavioral-junior"} <= ids_of(setups, InputCase.neither)


def test_ids_are_unique_and_every_resume_variant_differs_from_its_base(setups):
    ids = [s.case.id for s in setups]

    assert len(ids) == len(set(ids)) == 19
    assert all(i.endswith("+resume") for i in JD_RESUME_IDS | RESUME_IDS)


def test_a_resume_setup_carries_its_base_profile_and_the_others_carry_none(setups):
    profiles = load_generation_profiles()
    by_id = {s.case.id: s for s in setups}

    assert by_id["strong-backend-mid+resume"].profile == profiles["strong-backend-mid"]
    assert by_id["strong-backend-mid-no-jd+resume"].profile == profiles["strong-backend-mid"]
    assert by_id["near-empty-data-intern+resume"].profile == profiles["near-empty-data-intern"]
    assert all(s.profile is None for s in setups if s.group in (InputCase.jd, InputCase.neither))


def test_the_job_description_is_kept_with_both_and_dropped_for_resume_only(setups):
    by_id = {s.case.id: s for s in setups}
    base = by_id["strong-backend-mid"]

    both = by_id["strong-backend-mid+resume"]
    assert both.case.job_description == base.case.job_description and both.skills == base.skills
    alone = by_id["strong-backend-mid-no-jd+resume"]
    assert alone.case.job_description is None and alone.case.setup == base.case.setup


def test_the_neither_group_is_role_and_level_only_with_a_different_role_each(setups):
    neither = [s for s in setups if s.group == InputCase.neither]

    assert all(s.case.job_description is None for s in neither)
    assert len({s.case.setup.role for s in neither}) == len(neither)


def test_every_resume_only_setup_has_a_keyword_list(setups):  # AC1: drafted from the profile, reviewed in Step 7
    assert all(s.skills for s in setups if s.group == InputCase.resume)


@pytest.mark.parametrize(
    ("entry", "reason"),
    [
        ({"id": "ghost+resume", "base": "no-such-setup"}, "no-such-setup"),
        ({"id": "notes-qa-junior+resume", "base": "notes-qa-junior"}, "no synthetic profile"),
        ({"id": "strong-backend-mid", "base": "strong-backend-mid"}, "used twice"),
    ],
)
def test_a_bad_resume_setup_is_refused_naming_its_id(tmp_path, entry, reason):
    data = json.loads(GENERATION_KEYWORDS_PATH.read_text(encoding="utf-8"))
    data["u5n"]["resume_setups"].append(entry)
    path = tmp_path / "keywords.json"
    path.write_text(json.dumps(data), encoding="utf-8")

    with pytest.raises(SetupError, match=re.escape(entry["id"])) as error:
        load_grouped_setups(path)
    assert reason in str(error.value)

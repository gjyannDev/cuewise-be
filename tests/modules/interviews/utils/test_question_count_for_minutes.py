import pytest

from app.modules.interviews.constants.interviews_constants import (
    DURATION_MINUTES_CHOICES,
    MINUTES_PER_MAIN_QUESTION,
)
from app.modules.interviews.utils.interviews_utils import question_count_for_minutes


def test_rate_is_one_and_a_half_minutes_and_choices_are_5_10_15():
    assert MINUTES_PER_MAIN_QUESTION == 1.5
    assert DURATION_MINUTES_CHOICES == (5, 10, 15)


@pytest.mark.parametrize(("minutes", "expected"), [(5, 3), (10, 6), (15, 10)])
def test_default_rate_maps_minutes_to_main_questions(minutes, expected):
    assert question_count_for_minutes(minutes) == expected


def test_count_is_capped_at_the_maximum():
    assert question_count_for_minutes(15, rate=1.0) == 10


def test_count_has_a_floor_of_one():
    assert question_count_for_minutes(5, rate=6.0) == 1

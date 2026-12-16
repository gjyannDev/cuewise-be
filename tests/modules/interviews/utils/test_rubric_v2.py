import json
from pathlib import Path

import pytest

from app.modules.interviews.constants.interviews_constants import (
    FEEDBACK_RUBRIC_V2_PATH,
    FEEDBACK_RUBRIC_V2_VERSION,
    Criterion,
    Level,
    LevelGroup,
)
from app.modules.interviews.constants.interviews_formats import (
    TYPE_CRITERIA,
    QuestionType,
)
from app.modules.interviews.utils.interviews_utils import (
    FEEDBACK_RUBRIC_V2,
    load_typed_rubric,
    render_typed_rubric,
)


def _shipped() -> dict:
    return json.loads(Path(FEEDBACK_RUBRIC_V2_PATH).read_text(encoding="utf-8"))


def _write(tmp_path: Path, data: dict) -> Path:
    path = tmp_path / "feedback_rubric_v2.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def test_the_shipped_rubric_loads_with_exactly_each_types_criteria():
    assert FEEDBACK_RUBRIC_V2.version == FEEDBACK_RUBRIC_V2_VERSION
    assert set(FEEDBACK_RUBRIC_V2.types) == set(QuestionType)
    for question_type, entries in FEEDBACK_RUBRIC_V2.types.items():
        assert set(entries) == set(TYPE_CRITERIA[question_type])
        for entry in entries.values():
            assert sorted(entry.levels) == [1, 2, 3, 4, 5]
            assert set(entry.expectations) == set(LevelGroup)


def test_a_missing_criterion_fails_with_the_file_name(tmp_path):
    data = _shipped()
    del data["types"]["hypothetical"]["judgment"]
    with pytest.raises(ValueError, match="feedback_rubric_v2.json"):
        load_typed_rubric(_write(tmp_path, data))


def test_a_criterion_of_another_type_fails(tmp_path):
    data = _shipped()
    data["types"]["opinion"]["ownership"] = data["types"]["story"]["ownership"]
    with pytest.raises(ValueError, match="feedback_rubric_v2.json"):
        load_typed_rubric(_write(tmp_path, data))


def test_a_missing_type_fails(tmp_path):
    data = _shipped()
    del data["types"]["design"]
    with pytest.raises(ValueError, match="feedback_rubric_v2.json"):
        load_typed_rubric(_write(tmp_path, data))


def test_a_missing_anchor_fails(tmp_path):
    data = _shipped()
    del data["types"]["story"]["outcome"]["levels"]["3"]
    with pytest.raises(ValueError, match="feedback_rubric_v2.json"):
        load_typed_rubric(_write(tmp_path, data))


def test_render_lists_only_the_requested_types_with_this_levels_expectation():
    text = render_typed_rubric(FEEDBACK_RUBRIC_V2, [QuestionType.hypothetical, QuestionType.opinion], Level.junior)
    for criterion in TYPE_CRITERIA[QuestionType.hypothetical]:
        assert f'"{criterion.value}" (hypothetical)' in text
    assert '"reasoning" (opinion)' in text
    assert "(story)" not in text
    assert "(concept)" not in text
    assert '"ownership"' not in text
    entry = FEEDBACK_RUBRIC_V2.types[QuestionType.hypothetical][Criterion.judgment]
    assert entry.expectations[LevelGroup.early] in text
    assert entry.expectations[LevelGroup.experienced] not in text

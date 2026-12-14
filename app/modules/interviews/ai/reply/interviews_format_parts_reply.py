"""The check on the format-parts call's reply (AF0): which parts of the question type's format the answer has.

The model suggests; the code decides. The shape must be exact (each part of the type once, none else), and a part
counts as present only when its quote is really in the answer, by the same rules the feedback call uses.
"""

from typing import NamedTuple

from pydantic import ValidationError

from app.ai.llm.llm_json_reply import InvalidReplyError, load_object
from app.modules.interviews.ai.reply.interviews_model_schemas import ModelFormatParts
from app.modules.interviews.constants.interviews_formats import (
    FORMAT_PARTS,
    FormatPart,
    QuestionType,
)
from app.modules.interviews.utils.interviews_utils import quote_problem


class PartMark(NamedTuple):
    part: FormatPart
    required: bool
    # After the quote check: a present part with a bad quote is missing here.
    present: bool
    quote: str | None  # only when present


class FormatPartsResult(NamedTuple):
    marks: tuple[PartMark, ...]  # in the type's order
    present_claims: int  # parts the model marked present, before the quote check
    invalid_quotes: int  # of those, the ones whose quote failed


def parse_format_parts_reply(
    question_type: QuestionType, answer: str, text: str
) -> FormatPartsResult:
    try:
        reply = ModelFormatParts.model_validate(load_object(text))
    except ValidationError as exc:
        raise InvalidReplyError("schema") from exc

    specs = FORMAT_PARTS[question_type]
    expected = {spec.part for spec in specs}
    seen = [mark.part for mark in reply.parts]
    if any(part not in expected for part in seen):
        raise InvalidReplyError("unknown_part")
    if len(set(seen)) != len(seen):
        raise InvalidReplyError("repeated_part")
    if set(seen) != expected:
        raise InvalidReplyError("missing_part")

    by_part = {mark.part: mark for mark in reply.parts}
    marks: list[PartMark] = []
    claims = invalid = 0
    for spec in specs:
        raw = by_part[spec.part]
        if not raw.present:
            marks.append(PartMark(spec.part, spec.required, False, None))
            continue
        claims += 1
        quote = (raw.quote or "").strip()
        if quote_problem(quote, [answer]):
            invalid += 1
            marks.append(PartMark(spec.part, spec.required, False, None))
        else:
            marks.append(PartMark(spec.part, spec.required, True, quote))
    return FormatPartsResult(tuple(marks), claims, invalid)

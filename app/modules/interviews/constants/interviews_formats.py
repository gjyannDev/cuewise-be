"""Answer formats: the question types and the parts each type's answer is expected to have (AF0 spike, then AF1+)."""

from enum import StrEnum
from typing import NamedTuple

from .interviews_constants import QuestionCategory


class QuestionType(StrEnum):
    story = "story"
    hypothetical = "hypothetical"
    opinion = "opinion"
    concept = "concept"
    design = "design"


class VariantHint(StrEnum):
    challenge = "challenge"
    failure = "failure"


# The category of a typed question comes from its type, never from the model's reply.
TYPE_CATEGORY: dict[QuestionType, QuestionCategory] = {
    QuestionType.story: QuestionCategory.behavioral,
    QuestionType.hypothetical: QuestionCategory.behavioral,
    QuestionType.opinion: QuestionCategory.behavioral,
    QuestionType.concept: QuestionCategory.technical,
    QuestionType.design: QuestionCategory.technical,
}


class FormatPart(StrEnum):
    context = "context"
    action = "action"
    result = "result"
    obstacle = "obstacle"
    lesson = "lesson"
    approach = "approach"
    steps = "steps"
    validation = "validation"
    point = "point"
    reason = "reason"
    example = "example"
    point_again = "point_again"
    what = "what"
    how = "how"
    why_when = "why_when"
    architecture = "architecture"
    implementation = "implementation"
    outcome = "outcome"


class PartSpec(NamedTuple):
    part: FormatPart
    required: bool = True


# Story is the STAR family: CAR, PAR, SOAR and SHARE count the same, so situation and task are one "context" part.
FORMAT_PARTS: dict[QuestionType, tuple[PartSpec, ...]] = {
    QuestionType.story: (
        PartSpec(FormatPart.context),
        PartSpec(FormatPart.action),
        PartSpec(FormatPart.result),
        PartSpec(FormatPart.obstacle, required=False),
        PartSpec(FormatPart.lesson, required=False),
    ),
    QuestionType.hypothetical: (
        PartSpec(FormatPart.approach),
        PartSpec(FormatPart.steps),
        PartSpec(FormatPart.validation),
    ),
    QuestionType.opinion: (
        PartSpec(FormatPart.point),
        PartSpec(FormatPart.reason),
        PartSpec(FormatPart.example),
        PartSpec(FormatPart.point_again),
    ),
    QuestionType.concept: (
        PartSpec(FormatPart.what),
        PartSpec(FormatPart.how),
        PartSpec(FormatPart.why_when),
    ),
    QuestionType.design: (
        PartSpec(FormatPart.context),
        PartSpec(FormatPart.architecture),
        PartSpec(FormatPart.implementation),
        PartSpec(FormatPart.outcome),
    ),
}

# One plain-words line per part, sent to the prompt and quoted in the results file. "context" means different
# things for a story and a design answer, so the key holds the type too.
FORMAT_PART_DEFINITIONS: dict[tuple[QuestionType, FormatPart], str] = {
    (
        QuestionType.story,
        FormatPart.context,
    ): "The situation or task: what was going on and what the candidate had to achieve. Either one counts.",
    (QuestionType.story, FormatPart.action): "What the candidate personally did.",
    (
        QuestionType.story,
        FormatPart.result,
    ): "What happened in the end, with a number or a concrete outcome if there is one.",
    (
        QuestionType.story,
        FormatPart.obstacle,
    ): "A difficulty or complication met along the way.",
    (
        QuestionType.story,
        FormatPart.lesson,
    ): "What the candidate learned or would do differently.",
    (
        QuestionType.hypothetical,
        FormatPart.approach,
    ): "The overall way the candidate would tackle the situation.",
    (
        QuestionType.hypothetical,
        FormatPart.steps,
    ): "The concrete steps, in order, the candidate would take.",
    (
        QuestionType.hypothetical,
        FormatPart.validation,
    ): "How the candidate would check that it worked or what could go wrong.",
    (
        QuestionType.opinion,
        FormatPart.point,
    ): "The candidate's position, stated up front.",
    (QuestionType.opinion, FormatPart.reason): "Why the candidate holds that position.",
    (
        QuestionType.opinion,
        FormatPart.example,
    ): "A concrete example that supports the position.",
    (QuestionType.opinion, FormatPart.point_again): "The position restated at the end.",
    (QuestionType.concept, FormatPart.what): "A definition: what the thing is.",
    (QuestionType.concept, FormatPart.how): "How it works.",
    (
        QuestionType.concept,
        FormatPart.why_when,
    ): "Why it matters or when to use it, or not.",
    (
        QuestionType.design,
        FormatPart.context,
    ): "The problem, the requirements and the constraints.",
    (
        QuestionType.design,
        FormatPart.architecture,
    ): "The main components and how they fit together.",
    (
        QuestionType.design,
        FormatPart.implementation,
    ): "How the key pieces are built: data, technologies, trade-offs.",
    (
        QuestionType.design,
        FormatPart.outcome,
    ): "The result, the risks left or how it scales.",
}

FORMAT_PARTS_TASK = "format_parts"
FORMAT_PARTS_ROUTE = "interviews/format_parts"
FORMAT_PARTS_TIME_CAP_SECONDS = 15.0

"""Answer formats: the question types and the parts each type's answer is expected to have (AF0 spike, then AF1+)."""

from enum import StrEnum
from typing import NamedTuple

from .interviews_constants import (
    Criterion,
    FollowUpGap,
    InterviewType,
    QuestionCategory,
)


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

# AF4a: a drill's interview type comes from its type (the session columns and the writer need one).
DRILL_INTERVIEW_TYPE: dict[QuestionType, InterviewType] = {
    QuestionType.story: InterviewType.behavioral,
    QuestionType.hypothetical: InterviewType.behavioral,
    QuestionType.opinion: InterviewType.behavioral,
    QuestionType.concept: InterviewType.technical,
    QuestionType.design: InterviewType.technical,
}


# AF2: what the score call rates for each type (feedback_rubric_v2), structure first.
TYPE_CRITERIA: dict[QuestionType, tuple[Criterion, ...]] = {
    QuestionType.story: (
        Criterion.structure,
        Criterion.specificity,
        Criterion.ownership,
        Criterion.outcome,
    ),
    QuestionType.hypothetical: (
        Criterion.structure,
        Criterion.judgment,
        Criterion.trade_offs,
        Criterion.clarity,
    ),
    QuestionType.opinion: (
        Criterion.structure,
        Criterion.reasoning,
        Criterion.example,
        Criterion.clarity,
    ),
    QuestionType.concept: (
        Criterion.structure,
        Criterion.correctness,
        Criterion.depth,
        Criterion.clarity,
    ),
    QuestionType.design: (
        Criterion.structure,
        Criterion.correctness,
        Criterion.trade_offs,
        Criterion.depth,
    ),
}

# AF2: the gaps a follow-up may name, by type. A story adds no_obstacle only when its question invited SOAR.
UNTYPED_GAPS: frozenset[FollowUpGap] = frozenset(
    {
        FollowUpGap.missing_situation,
        FollowUpGap.missing_own_action,
        FollowUpGap.missing_result,
        FollowUpGap.no_tradeoff,
        FollowUpGap.no_how,
        FollowUpGap.no_example,
        FollowUpGap.partial_answer,
    }
)
TYPE_GAPS: dict[QuestionType, frozenset[FollowUpGap]] = {
    QuestionType.story: frozenset(
        {
            FollowUpGap.missing_situation,
            FollowUpGap.missing_own_action,
            FollowUpGap.missing_result,
            FollowUpGap.partial_answer,
        }
    ),
    QuestionType.hypothetical: frozenset(
        {
            FollowUpGap.no_approach,
            FollowUpGap.no_validation,
            FollowUpGap.no_tradeoff,
            FollowUpGap.partial_answer,
        }
    ),
    QuestionType.opinion: frozenset(
        {FollowUpGap.no_reason, FollowUpGap.no_example, FollowUpGap.partial_answer}
    ),
    QuestionType.concept: frozenset(
        {
            FollowUpGap.no_how,
            FollowUpGap.no_why,
            FollowUpGap.no_example,
            FollowUpGap.partial_answer,
        }
    ),
    QuestionType.design: frozenset(
        {
            FollowUpGap.missing_context,
            FollowUpGap.no_tradeoff,
            FollowUpGap.no_how,
            FollowUpGap.partial_answer,
        }
    ),
}
# The writer's status block says what a new gap means; the seven old gaps are explained in the interviewer prompts.
GAP_MEANINGS: dict[FollowUpGap, str] = {
    FollowUpGap.no_approach: "the answer gives no overall approach: what they would do first, and why",
    FollowUpGap.no_validation: "the answer does not say how they would check it worked or what could go wrong",
    FollowUpGap.no_reason: "the answer states a position with no reason behind it",
    FollowUpGap.missing_context: "the answer skips the problem, requirements and constraints the design answers",
    FollowUpGap.no_why: "the answer says what it is and how it works, but not why it matters or when to use it",
    FollowUpGap.no_obstacle: "the answer names no difficulty or complication met along the way",
}

# The prompt-registry variants of the decide and score routes: untyped keeps v1 / v3, typed uses v2 / v4.
UNTYPED_VARIANT = "untyped"
TYPED_VARIANT = "typed"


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


class PartState(StrEnum):
    present = "present"
    missing = "missing"
    # The model said present, but its quote is not in the answers: shown neutrally, never as a miss.
    not_confirmed = "not_confirmed"


class LensTip(StrEnum):
    soar = "soar"
    share = "share"


FORMAT_PARTS_TASK = "format_parts"
FORMAT_PARTS_ROUTE = "interviews/format_parts"
FORMAT_PARTS_TIME_CAP_SECONDS = 15.0

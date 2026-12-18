"""AF3: the words the feedback shows for a format breakdown. Fixed text: the model writes none of it."""

from .interviews_formats import FormatPart, LensTip, QuestionType

# Read through the module at call time, so a test can change them.
MARK_MIN_SECONDS = 4.0  # below this much time left (after the write reserve), a thread is not marked
MARK_MAX_WORKERS = 4  # threads marking at once

S, H, O, C, D = (
    QuestionType.story,
    QuestionType.hypothetical,
    QuestionType.opinion,
    QuestionType.concept,
    QuestionType.design,
)
P = FormatPart

PART_LABELS: dict[tuple[QuestionType, FormatPart], str] = {
    (S, P.context): "Situation",
    (S, P.action): "Action",
    (S, P.result): "Result",
    (S, P.obstacle): "Obstacle",
    (S, P.lesson): "Lesson",
    (H, P.approach): "Approach",
    (H, P.steps): "Steps",
    (H, P.validation): "Validation",
    (O, P.point): "Position",
    (O, P.reason): "Reason",
    (O, P.example): "Example",
    (O, P.point_again): "Closing position",
    (C, P.what): "Definition",
    (C, P.how): "How it works",
    (C, P.why_when): "Why or when",
    (D, P.context): "Requirements",
    (D, P.architecture): "Architecture",
    (D, P.implementation): "Implementation",
    (D, P.outcome): "Outcome",
}

MISSING_SENTENCES: dict[tuple[QuestionType, FormatPart], str] = {
    (S, P.context): "The answer does not say what the situation was or what you had to achieve.",
    (S, P.action): "The answer does not say what you did yourself.",
    (S, P.result): "The answer does not say what happened in the end.",
    (S, P.obstacle): "The answer does not name a difficulty you met along the way.",
    (S, P.lesson): "The answer does not say what you learned or would do differently.",
    (H, P.approach): "The answer does not give an overall approach.",
    (H, P.steps): "The answer does not list the concrete steps you would take, in order.",
    (H, P.validation): "The answer does not say how you would check it worked or what could go wrong.",
    (O, P.point): "The answer does not state your position up front.",
    (O, P.reason): "The answer does not say why you hold that position.",
    (O, P.example): "The answer gives no concrete example that supports your position.",
    (O, P.point_again): "The answer does not restate your position at the end.",
    (C, P.what): "The answer does not say what the thing is.",
    (C, P.how): "The answer does not explain how it works.",
    (C, P.why_when): "The answer does not say why it matters or when to use it.",
    (D, P.context): "The answer does not state the problem, the requirements or the constraints.",
    (D, P.architecture): "The answer does not describe the main components and how they fit together.",
    (D, P.implementation): "The answer does not say how the key pieces are built.",
    (D, P.outcome): "The answer does not say how it turns out, what risks remain or how it scales.",
}

LENS_TIP_TEXTS: dict[LensTip, str] = {
    LensTip.soar: (
        "This question asked about a challenge. Name the obstacle you met: the SOAR format "
        "(Situation, Obstacle, Action, Result) puts it right after the situation."
    ),
    LensTip.share: (
        "This question asked about a failure. Say what you learned: the SHARE format "
        "(Situation, Hindsight, Action, Result, Evaluation) ends on the lesson."
    ),
}

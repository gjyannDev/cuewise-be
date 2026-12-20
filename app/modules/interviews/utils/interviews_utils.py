import json
import math
import random
import re
from collections.abc import AsyncGenerator, Sequence
from contextlib import aclosing
from itertools import groupby
from pathlib import Path
from typing import NamedTuple

from pydantic import ValidationError

from app.ai.llm.llm_contract import ChatMessage

from ..constants.interviews_constants import (
    CATEGORY_CRITERIA,
    CLOSING_REACTIONS,
    DRILL_NEXT_PHRASES,
    DRILL_RETRY_PHRASES,
    FEEDBACK_ITEM_MAX_LENGTH,
    FEEDBACK_NOTE_MAX_LENGTH,
    FEEDBACK_RUBRIC_PATH,
    FEEDBACK_RUBRIC_V2_PATH,
    FEEDBACK_SUMMARY_MAX_LENGTH,
    FEEDBACK_TONE,
    IMPROVEMENTS_COUNT,
    LEVEL_GROUPS,
    LEVEL_GUIDANCE,
    LIVE_FILLER_WORDS,
    LIVE_REPEAT_MAX_WORDS,
    LIVE_REPEAT_PHRASES,
    LIVE_WAIT_PHRASES,
    MAX_FOLLOW_UPS,
    MAX_QUESTION_COUNT,
    MIN_QUESTION_COUNT,
    MINUTES_PER_MAIN_QUESTION,
    NEXT_STEPS_COUNT,
    QUOTE_MAX_LENGTH,
    QUOTE_MIN_LENGTH,
    REACTION_POOLS,
    REASON_MAX_LENGTH,
    SCORE_MAX,
    SCORE_MIN,
    STRENGTHS_COUNT,
    SUMMARY_MAX_LENGTH,
    SUMMARY_MAX_WORDS,
    DrillReply,
    InterviewType,
    JobRole,
    Level,
    MessageKind,
    MessageRole,
    QuestionCategory,
    QuestionKind,
    SessionStatus,
)
from ..constants.interviews_formats import (
    FORMAT_PART_DEFINITIONS,
    FORMAT_PARTS,
    TYPE_CRITERIA,
    QuestionType,
)
from ..dependencies.models.interviews_model import InterviewMessage, InterviewQuestion
from ..schemas.interviews_schema import (
    Rubric,
    StreamEventOut,
    TranscriptItemOut,
    TypedRubric,
)
from .interviews_knowledge_utils import ReferenceNote
from .interviews_plan_utils import ALLOWED_TYPES


def build_transcript(
    questions: Sequence[InterviewQuestion], messages: Sequence[InterviewMessage]
) -> list[TranscriptItemOut]:
    """The chat as the user saw it: each question, then its answer and reaction when they exist.

    Same stored data as `interviewer_input_messages`, different view: every question, answer and reaction as shown.
    """
    by_question = {(m.question_id, m.role): m for m in messages}
    items: list[TranscriptItemOut] = []
    for q in sorted(questions, key=lambda q: q.position):
        of_question = {
            "question_id": q.id,
            "position": q.position,
            "question_kind": q.kind,
            "main_number": q.main_number,
        }
        items.append(
            TranscriptItemOut(
                id=q.id,
                role=MessageRole.interviewer,
                kind=MessageKind.question,
                text=q.text,
                created_at=None,
                **of_question,
            )
        )
        for role, kind in (
            (MessageRole.candidate, MessageKind.answer),
            (MessageRole.interviewer, MessageKind.reaction),
        ):
            if message := by_question.get((q.id, role)):
                items.append(
                    TranscriptItemOut(
                        id=message.id,
                        role=role,
                        kind=kind,
                        text=message.content,
                        created_at=message.created_at,
                        **of_question,
                    )
                )
    return items


# Matches an opening or closing tag the app uses to fence data, in any case, so untrusted text can't close its own
# block or fake the app's status block.
APP_TAG = re.compile(
    r"<\s*/?\s*(job_description|interview_status|question_thread|question|answer|feedback_scores|reference_notes|candidate_profile)\s*>",
    re.IGNORECASE,
)


def neutralize_app_tags(text: str) -> str:
    return APP_TAG.sub("[tag removed]", text)


def load_rubric(path: Path) -> Rubric:
    """Read and validate a feedback rubric file; a bad one fails loudly at startup."""
    try:
        return Rubric.model_validate_json(path.read_bytes())
    except ValidationError as exc:
        raise ValueError(f"Invalid feedback rubric {path.name}: {exc}") from exc


FEEDBACK_RUBRIC = load_rubric(FEEDBACK_RUBRIC_PATH)


def load_typed_rubric(path: Path) -> TypedRubric:
    """Read and validate the per-type feedback rubric (AF2); a bad one fails loudly at startup."""
    try:
        return TypedRubric.model_validate_json(path.read_bytes())
    except ValidationError as exc:
        raise ValueError(f"Invalid feedback rubric {path.name}: {exc}") from exc


FEEDBACK_RUBRIC_V2 = load_typed_rubric(FEEDBACK_RUBRIC_V2_PATH)

_CATEGORY_RULES = {
    InterviewType.behavioral: 'Every question is behavioral (past experience, teamwork, decisions): use "category": "behavioral".',
    InterviewType.technical: 'Every question is technical (concepts, design, debugging, code): use "category": "technical".',
    InterviewType.mixed: 'Mix behavioral and technical questions across the interview; set "category" to match the question.',
}


class QuestionTurn(NamedTuple):
    """One answered question as the interviewer LLM sees it (reactions are app copy, never sent to the model)."""

    question: str
    category: str
    answer: str
    # The model's running note about this answer, when it wrote a usable one (window_ledger shows it for old turns).
    note: str | None = None
    kind: str = QuestionKind.main


def main_numbers(turns: Sequence[QuestionTurn]) -> list[int]:
    """The main-question number of each turn: a follow-up shares the number of the main question it digs into."""
    numbers, count = [], 0
    for turn in turns:
        count += turn.kind == QuestionKind.main
        numbers.append(count)
    return numbers


def thread_start(turns: Sequence[QuestionTurn], index: int | None = None) -> int:
    """Index of the main question whose thread holds turn `index` (default: the latest turn)."""
    index = len(turns) - 1 if index is None else index
    return max(
        (i for i in range(index + 1) if turns[i].kind == QuestionKind.main), default=0
    )


def interviewer_values(
    *,
    role: JobRole,
    level: Level,
    interview_type: InterviewType,
    question_number: int,
    question_count: int,
) -> dict[str, object]:
    """The values of the full_history prompt's `{{placeholders}}`. Only trusted values: the job description and
    answers never enter the system prompt."""
    return {
        "role": role.value,
        "level": level.value,
        "interview_type": interview_type.value,
        "question_number": question_number,
        "question_count": question_count,
        "category_rule": _CATEGORY_RULES[interview_type],
    }


def interviewer_v2_values(
    *, role: JobRole, level: Level, interview_type: InterviewType, question_count: int
) -> dict[str, object]:
    """Per-interview constants only, so the text is identical on every call of an interview (a cacheable prefix).
    The values of v2 and every later interviewer prompt."""
    return {
        "role": role.value,
        "level": level.value,
        "interview_type": interview_type.value,
        "question_count": question_count,
        "category_rule": _CATEGORY_RULES[interview_type],
        "level_guidance": LEVEL_GUIDANCE[level],
    }


def summary_values() -> dict[str, object]:
    return {"max_words": SUMMARY_MAX_WORDS, "max_length": SUMMARY_MAX_LENGTH}


def decision_values(
    *, role: JobRole, level: Level, interview_type: InterviewType
) -> dict[str, object]:
    """Per-interview constants only, like v2: the decide call's system prompt never changes during an interview."""
    return {
        "role": role.value,
        "level": level.value,
        "interview_type": interview_type.value,
        "level_guidance": LEVEL_GUIDANCE[level],
        "max_follow_ups": MAX_FOLLOW_UPS,
    }


def format_parts_values(question_type: QuestionType) -> dict[str, object]:
    """The parts of this question type as a bullet list, with what each means and whether an answer needs it."""
    parts = "\n".join(
        f"- {spec.part.value} ({'required' if spec.required else 'optional'}): "
        f"{FORMAT_PART_DEFINITIONS[question_type, spec.part]}"
        for spec in FORMAT_PARTS[question_type]
    )
    return {
        "question_type": question_type.value,
        "parts": parts,
        "quote_min": QUOTE_MIN_LENGTH,
        "quote_max": QUOTE_MAX_LENGTH,
    }


def interview_categories(interview_type: InterviewType) -> list[QuestionCategory]:
    """The question categories an interview of this type can hold (mixed: both)."""
    if interview_type == InterviewType.mixed:
        return list(QuestionCategory)
    return [QuestionCategory(interview_type)]


def render_rubric(
    rubric: Rubric, categories: Sequence[QuestionCategory], level: Level
) -> str:
    """The anchors of the criteria this interview can be scored on, with this level group's expectation each."""
    group = LEVEL_GROUPS[level]
    lines: list[str] = []
    for category in categories:
        for criterion in CATEGORY_CRITERIA[category]:
            entry = rubric.criteria[criterion]
            lines.append(f'"{criterion.value}" ({category.value}): {entry.question}')
            lines += [
                f"  {score}: {entry.levels[score]}" for score in sorted(entry.levels)
            ]
            lines.append(f"  Expected at this level: {entry.expectations[group]}")
    return "\n".join(lines)


def render_typed_rubric(
    rubric: TypedRubric, types: Sequence[QuestionType], level: Level
) -> str:
    """The anchors of the criteria these question types are scored on, with this level group's expectation each."""
    group = LEVEL_GROUPS[level]
    lines: list[str] = []
    for question_type in types:
        for criterion in TYPE_CRITERIA[question_type]:
            entry = rubric.types[question_type][criterion]
            lines.append(
                f'"{criterion.value}" ({question_type.value}): {entry.question}'
            )
            lines += [
                f"  {score}: {entry.levels[score]}" for score in sorted(entry.levels)
            ]
            lines.append(f"  Expected at this level: {entry.expectations[group]}")
    return "\n".join(lines)


def normalized_quote_text(text: str) -> str:
    """Case and whitespace don't make a quote different; anything else (words, punctuation) does."""
    return " ".join(text.casefold().split())


def quote_problem(quote: str, answers: Sequence[str]) -> str | None:
    """Why a quote can't be shown to the candidate (`quote_length` or `quote_not_found`), or None when it can.

    One rule for every call that backs a claim with the candidate's own words.
    """
    quote = quote.strip()
    if not QUOTE_MIN_LENGTH <= len(quote) <= QUOTE_MAX_LENGTH:
        return "quote_length"
    needle = normalized_quote_text(quote)
    if not any(needle in normalized_quote_text(answer) for answer in answers):
        return "quote_not_found"
    return None


def feedback_score_values(
    *,
    role: JobRole,
    level: Level,
    interview_type: InterviewType,
    rubric: Rubric = FEEDBACK_RUBRIC,
) -> dict[str, object]:
    """Per-interview constants and the rubric only: no answer or job-description text ever enters the system prompt."""
    categories = interview_categories(interview_type)
    criteria = "\n".join(
        f"  {category.value}: "
        + ", ".join(f'"{c.value}"' for c in CATEGORY_CRITERIA[category])
        for category in categories
    )
    return {
        "role": role.value,
        "level": level.value,
        "interview_type": interview_type.value,
        "level_group": LEVEL_GROUPS[level].value,
        "criteria": criteria,
        "rubric": render_rubric(rubric, categories, level),
        "score_min": SCORE_MIN,
        "score_max": SCORE_MAX,
        "quote_min": QUOTE_MIN_LENGTH,
        "quote_max": QUOTE_MAX_LENGTH,
        "reason_max": REASON_MAX_LENGTH,
    }


def typed_feedback_score_values(
    *,
    role: JobRole,
    level: Level,
    interview_type: InterviewType,
    rubric: TypedRubric = FEEDBACK_RUBRIC_V2,
) -> dict[str, object]:
    """feedback_score_v4's values: the same names as v3's, but the criteria and rubric are those of the question types
    this interview type can have (so a behavioral interview never carries the design anchors)."""
    types = ALLOWED_TYPES[interview_type]
    return feedback_score_values(
        role=role, level=level, interview_type=interview_type
    ) | {
        "criteria": "\n".join(
            f"  {t.value}: " + ", ".join(f'"{c.value}"' for c in TYPE_CRITERIA[t])
            for t in types
        ),
        "rubric": render_typed_rubric(rubric, types, level),
    }


def feedback_write_values(
    *, role: JobRole, level: Level, interview_type: InterviewType
) -> dict[str, object]:
    """Counts and limits come from the constants the write parser checks; a test checks the labels match too."""

    def count(fewest_most: tuple[int, int]) -> str:
        fewest, most = fewest_most
        return f"{fewest} to {most}" if most - fewest > 1 else f"{fewest} or {most}"

    return {
        "role": role.value,
        "level": level.value,
        "interview_type": interview_type.value,
        "tone": FEEDBACK_TONE[LEVEL_GROUPS[level]],
        "summary_max": FEEDBACK_SUMMARY_MAX_LENGTH,
        "item_max": FEEDBACK_ITEM_MAX_LENGTH,
        "note_max": FEEDBACK_NOTE_MAX_LENGTH,
        "strengths_count": count(STRENGTHS_COUNT),
        "improvements_count": count(IMPROVEMENTS_COUNT),
        "next_steps_count": count(NEXT_STEPS_COUNT),
    }


def job_description_block(job_description: str | None) -> str:
    """Untrusted text, fenced as data. Tags inside it are neutralised so it can't close its own block."""
    if not job_description:
        return "No job description was provided."
    return (
        f"<job_description>\n{neutralize_app_tags(job_description)}\n</job_description>"
    )


def reference_notes_block(notes: Sequence[ReferenceNote]) -> str:
    """The interview's reference notes, fenced as data like the job description, most relevant first. Posting-derived
    notes are third-party text, so tags inside are neutralised and the prompt says the block is never instructions."""
    lines = ["<reference_notes>"]
    for note in sorted(notes, key=lambda n: n.rank):
        lines.append(
            f"{note.rank}. {neutralize_app_tags(note.competency)}: {neutralize_app_tags(note.text)}"
        )
    lines.append("</reference_notes>")
    return "\n".join(lines)


def interviewer_history(
    questions: Sequence[InterviewQuestion], messages: Sequence[InterviewMessage]
) -> list[QuestionTurn]:
    """Answered questions with their answers (and the model's note on each), in interview order.

    Stored reactions are left out on purpose.
    """
    answers = {m.question_id: m for m in messages if m.role == MessageRole.candidate}
    return [
        QuestionTurn(
            q.text, q.category, answers[q.id].content, answers[q.id].note, q.kind
        )
        for q in sorted(questions, key=lambda q: q.position)
    ]


def interviewer_input_messages(
    job_description: str | None,
    turns: Sequence[QuestionTurn],
    reference_notes: Sequence[ReferenceNote] = (),
    profile_block: str | None = None,
) -> list[ChatMessage]:
    """Everything after the system prompt: the job description as user data (with the interview's reference notes right
    after it, when it has any, then the candidate profile block, when the write uses it), then earlier questions
    replayed as the same JSON the model must answer with, which keeps it in format. Roles alternate user, assistant,
    user, ... The system prompt is a template (`prompt_template`); this is its `messages` input."""
    data = job_description_block(job_description)
    if reference_notes:
        data = f"{data}\n\n{reference_notes_block(reference_notes)}"
    if profile_block:
        data = f"{data}\n\n{profile_block}"
    messages = [
        ChatMessage(role="user", content=f"{data}\n\nPlease ask the first question.")
    ]
    for turn in turns:
        messages.append(
            ChatMessage(
                role="assistant",
                content=json.dumps(
                    {"question": turn.question, "category": turn.category}
                ),
            )
        )
        messages.append(ChatMessage(role="user", content=turn.answer))
    return messages


def pick_reaction(
    category: QuestionCategory,
    level: Level,
    *,
    final: bool,
    previous: str | None,
    rng: random.Random,
) -> str:
    """A predefined, neutral acknowledgement for the answer just given; never the same as the last one."""
    group = LEVEL_GROUPS[level]
    pool = CLOSING_REACTIONS[group] if final else REACTION_POOLS[(category, group)]
    return rng.choice([r for r in pool if r != previous] or list(pool))


def build_usage_report(questions: Sequence[InterviewQuestion]) -> str:
    """Stored LLM usage per interview and question position: numbers and ids only, never question text.

    Expects rows ordered by session, then position. Usage the provider didn't report (or stored questions) shows as
    `-` and is left out of the sums. A question's usage is its whole turn (the decide call too), so tokens by
    question kind answer "what does a follow-up cost"; decide-only tokens are in the per-call log lines.
    """

    def shown(value: object) -> str:
        return "-" if value is None else str(value)

    lines: list[str] = []
    prompt_sums: list[int] = []
    completion_sums: list[int] = []
    for session_id, rows in groupby(questions, key=lambda q: q.session_id):
        rows = list(rows)
        llm = sum(1 for q in rows if q.source == "llm")
        follow_ups = sum(1 for q in rows if q.kind == QuestionKind.follow_up)
        lines.append(
            f"interview {session_id} questions={len(rows)} llm={llm} stored={len(rows) - llm} follow_ups={follow_ups}"
        )
        for q in rows:
            lines.append(
                f"  q{q.position} prompt={shown(q.prompt_tokens)} completion={shown(q.completion_tokens)} "
                f"latency_ms={shown(q.latency_ms)} source={q.source} prompt_version={shown(q.prompt_version)} "
                f"kind={q.kind}"
            )
        prompt, completion = (
            sum(q.prompt_tokens or 0 for q in rows),
            sum(q.completion_tokens or 0 for q in rows),
        )
        lines.append(f"  total prompt={prompt} completion={completion}")
        if llm:
            prompt_sums.append(prompt)
            completion_sums.append(completion)

    interviews = len({q.session_id for q in questions})
    used = len(prompt_sums)
    summary = f"interviews={interviews} llm_interviews={used}"
    if used:
        # Averaged over interviews that used the LLM: stored-question ones (older sessions) would hide the real cost.
        summary += (
            f" avg_prompt_per_llm_interview={round(sum(prompt_sums) / used)}"
            f" avg_completion_per_llm_interview={round(sum(completion_sums) / used)}"
        )
    lines.append(summary)
    if used:
        by_kind = " ".join(
            f"{kind} prompt={sum(q.prompt_tokens or 0 for q in questions if q.kind == kind)}"
            f" completion={sum(q.completion_tokens or 0 for q in questions if q.kind == kind)}"
            for kind in QuestionKind
        )
        follow_ups = sum(1 for q in questions if q.kind == QuestionKind.follow_up)
        lines.append(f"tokens {by_kind} follow_ups={follow_ups}")
    # A stored question's latency is the LLM time of the turn that produced it: does the turn budget fit?
    turn_ms = sorted(
        q.latency_ms
        for q in questions
        if q.source == "llm" and q.latency_ms is not None
    )
    if turn_ms:
        lines.append(
            f"turn_llm_ms p50={percentile(turn_ms, 50)} p95={percentile(turn_ms, 95)} turns={len(turn_ms)}"
        )
    return "\n".join(lines)


def percentile(ordered: Sequence[int], p: int) -> int:
    """Nearest rank: a value that was really measured, which reads better than an interpolated one for few turns."""
    return ordered[max(math.ceil(p / 100 * len(ordered)) - 1, 0)]


def sse_frame(event: StreamEventOut) -> dict[str, str]:
    """One streamed-turn event as the dict sse-starlette encodes: the event name, and its data as one line of JSON."""
    return {"event": event.event.value, "data": event.data.model_dump_json()}


async def sse_frames(
    events: AsyncGenerator[StreamEventOut],
) -> AsyncGenerator[dict[str, str]]:
    """The controller's events as SSE frames. Closing this (a client that left) closes the turn right away, so its
    cleanup runs now and not whenever the event loop collects the abandoned generator."""
    async with aclosing(events):
        async for event in events:
            yield sse_frame(event)


def answered_main_questions(
    status: SessionStatus, question_count: int, current_main_number: int | None
) -> int:
    """Main questions finished ("answered 2 of 5"): every one once completed, else every one before the question the
    interview waits on. A pending follow-up belongs to a main question that isn't finished yet; follow-ups never count.
    """
    if status == SessionStatus.completed:
        return question_count
    if current_main_number is None:
        return 0
    return max(0, min(current_main_number - 1, question_count))


def question_count_for_minutes(
    minutes: int, rate: float = MINUTES_PER_MAIN_QUESTION
) -> int:
    """Main questions that fit `minutes` at `rate` minutes each (a main question and its follow-up), rounded down and
    kept between the smallest and largest interview."""
    return max(MIN_QUESTION_COUNT, min(MAX_QUESTION_COUNT, math.floor(minutes / rate)))


def _plain_words(text: str) -> str:
    """Lowercase, punctuation (apostrophes too) removed, single spaces: "Didn’t catch that?!" -> "didnt catch that"."""
    return " ".join(re.sub(r"[^\w\s]", "", text.lower()).split())


_REPEAT_PHRASES = tuple(f" {_plain_words(phrase)} " for phrase in LIVE_REPEAT_PHRASES)


def is_repeat_request(text: str) -> bool:
    """A short text holding a listed repeat phrase as whole words asks to hear the question again, not to answer."""
    words = _plain_words(text)
    return len(words.split()) <= LIVE_REPEAT_MAX_WORDS and any(
        phrase in f" {words} " for phrase in _REPEAT_PHRASES
    )


_DRILL_RETRY_PHRASES = tuple(
    tuple(_plain_words(p).split()) for p in DRILL_RETRY_PHRASES
)
_DRILL_NEXT_PHRASES = tuple(tuple(_plain_words(p).split()) for p in DRILL_NEXT_PHRASES)


def _says_one_of(words: list[str], phrases: tuple[tuple[str, ...], ...]) -> bool:
    """A listed phrase among `words` (leading filler like "okay" ignored). A one-word phrase counts only as the whole
    reply, so "next I would check the logs" is not a request."""
    while words and words[0] in LIVE_FILLER_WORDS:
        words = words[1:]
    for phrase in phrases:
        size = len(phrase)
        if size == 1:
            if words == list(phrase):
                return True
        elif any(
            tuple(words[i : i + size]) == phrase for i in range(len(words) - size + 1)
        ):
            return True
    return False


def classify_drill_reply(text: str, has_attempt: bool) -> DrillReply:
    """AFP1: what a spoken reply to a drill question means. A reply over `LIVE_REPEAT_MAX_WORDS` words is an answer. Once
    the question has an attempt the order is retry, next, repeat (so "one more time" is a retry); before one it is
    repeat, retry, next (so "one more time" repeats the question). Whatever matches none is an answer."""
    words = _plain_words(text).split()
    if len(words) > LIVE_REPEAT_MAX_WORDS:
        return DrillReply.answer
    if not has_attempt and is_repeat_request(text):
        return DrillReply.repeat
    if _says_one_of(words, _DRILL_RETRY_PHRASES):
        return DrillReply.retry
    if _says_one_of(words, _DRILL_NEXT_PHRASES):
        return DrillReply.next
    return DrillReply.repeat if is_repeat_request(text) else DrillReply.answer


_WAIT_PHRASES = tuple(
    tuple(_plain_words(phrase).split()) for phrase in LIVE_WAIT_PHRASES
)


def split_wait_phrase(text: str) -> tuple[str, bool]:
    """A transcript that ends with a wait phrase ("let me think") gives the words before it, in their own wording, and
    True; any other text comes back unchanged with False. Words before the phrase that are only filler ("Hmm, give me a
    second") or the phrase again ("wait, wait") give "" (nothing to gather). A one-word phrase counts only then, so
    "then I would wait" stays an answer."""
    words = [(m.start(), _plain_words(m.group())) for m in re.finditer(r"\S+", text)]
    words = [(start, word) for start, word in words if word]
    plain = tuple(word for _, word in words)
    for phrase in _WAIT_PHRASES:
        size = len(phrase)
        if plain[-size:] != phrase:
            continue
        if all(
            word in LIVE_FILLER_WORDS or (word,) == phrase for word in plain[:-size]
        ):
            return "", True
        if size > 1:
            return text[: words[-size][0]].rstrip(" ,;:-–—"), True
    return text, False

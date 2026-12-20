from enum import StrEnum
from fractions import Fraction
from pathlib import Path


class JobRole(StrEnum):
    frontend = "frontend"
    backend = "backend"
    fullstack = "fullstack"
    mobile = "mobile"
    data = "data"
    designer = "designer"
    qa = "qa"
    devops = "devops"


class Level(StrEnum):
    intern = "intern"
    junior = "junior"
    mid = "mid"
    senior = "senior"


class QuestionCategory(StrEnum):
    behavioral = "behavioral"
    technical = "technical"


class InterviewType(StrEnum):
    behavioral = "behavioral"
    technical = "technical"
    mixed = "mixed"


class SessionStatus(StrEnum):
    in_progress = "in_progress"
    abandoned = "abandoned"
    completed = "completed"


class InterviewMode(StrEnum):
    """Who wrote the interview's questions: the interviewer (generated) or the candidate's pasted list (custom)."""

    generated = "generated"
    custom = "custom"


class PracticeStyle(StrEnum):
    """AF4a: a realistic interview, or a drill (one question type, retries, marking after every answer)."""

    interview = "interview"
    drill = "drill"


class HistorySortColumn(StrEnum):
    """The history columns GET /interviews sorts by; the values are the response's field names."""

    created_at = "created_at"
    role = "role"
    level = "level"
    interview_type = "interview_type"
    status = "status"


class SortDirection(StrEnum):
    asc = "asc"
    desc = "desc"


class MessageRole(StrEnum):
    candidate = "candidate"
    interviewer = "interviewer"


class QuestionSource(StrEnum):
    """Who wrote a stored question: the LLM, or (older sessions, whose questions were all stored up front) nobody."""

    llm = "llm"
    stored = "stored"


class QuestionKind(StrEnum):
    """A main question opens a thread; a follow-up digs into the latest answer of that thread."""

    main = "main"
    follow_up = "follow_up"


class Data(StrEnum):
    """What an interviewer write carries beyond the job description; it picks the prompt variant of its route."""

    plain = "plain"
    # The interview's reference notes (knowledge-base RAG, Slice 8a).
    notes = "notes"
    # The candidate profile, with any notes too (resume-aware interview, Slice 8d).
    profile = "profile"


class FollowUpAction(StrEnum):
    """What the decide call may answer (a closed list: anything else is an invalid reply)."""

    follow_up = "follow_up"
    next_question = "next_question"


class FollowUpGap(StrEnum):
    """The one clear gap a follow-up targets. Closed, so the write call gets app data, not model free text."""

    missing_situation = "missing_situation"
    missing_own_action = "missing_own_action"
    missing_result = "missing_result"
    no_tradeoff = "no_tradeoff"
    no_how = "no_how"
    no_example = "no_example"
    partial_answer = "partial_answer"
    # AF2: the gaps of typed questions (which type may use which is TYPE_GAPS in interviews_formats).
    no_approach = "no_approach"
    no_validation = "no_validation"
    no_reason = "no_reason"
    missing_context = "missing_context"
    no_why = "no_why"
    no_obstacle = "no_obstacle"


class MessageKind(StrEnum):
    """Transcript item kinds: a question comes from interview_questions, the other two from interview_messages."""

    question = "question"
    answer = "answer"
    reaction = "reaction"


class TurnPhase(StrEnum):
    """What a streamed answer turn is doing, sent as `status` events so the candidate never waits on a silent page."""

    received = "received"
    deciding = "deciding"
    writing = "writing"


class StreamEvent(StrEnum):
    """The SSE event names of a streamed turn: the contract with the client. `done` and `error` are terminal."""

    status = "status"
    reaction = "reaction"
    question_delta = "question.delta"
    reset = "reset"
    done = "done"
    error = "error"


class FeedbackStatus(StrEnum):
    """A feedback row's life: `generating` while a request holds it, then `generated` (final) or `failed` (POST again)."""

    generating = "generating"
    generated = "generated"
    failed = "failed"


class TextSource(StrEnum):
    """Who wrote the feedback text: the write call, or the code's template when that call failed. Stored, never shown."""

    llm = "llm"
    template = "template"


class Criterion(StrEnum):
    """What the score call rates, 1 to 5. Which ones apply depends on the question's category (CATEGORY_CRITERIA)."""

    structure = "structure"
    specificity = "specificity"
    ownership = "ownership"
    outcome = "outcome"
    correctness = "correctness"
    depth = "depth"
    trade_offs = "trade_offs"
    clarity = "clarity"
    # AF2: the criteria of typed questions (which type uses which is TYPE_CRITERIA in interviews_formats).
    judgment = "judgment"
    reasoning = "reasoning"
    example = "example"


# Bank and reference-note role tag: a question or note tagged "general" is eligible for every JobRole.
GENERAL_ROLE = "general"

MIN_QUESTION_COUNT = 1
MAX_QUESTION_COUNT = 10
# Custom interviews: the candidate's own pasted questions. The raw list is capped before cleaning, so blank padding
# can't make the server do much work.
CUSTOM_QUESTION_MAX_LENGTH = 500
CUSTOM_QUESTIONS_MAX_ITEMS = 50
# Time-based setup: the minutes a candidate can pick, and the minutes one main question takes (its one follow-up included).
DURATION_MINUTES_CHOICES = (5, 10, 15)
MINUTES_PER_MAIN_QUESTION = 1.5
FIRST_POSITION = 1
# Bounded now because a later story puts this untrusted text into LLM prompts.
JOB_DESCRIPTION_MAX_LENGTH = 2000
# Bounds the tokens (and money) one answer can push into every later LLM call of the session.
MAX_ANSWER_LENGTH = 2000
# An LLM-written question longer than this is treated as an invalid reply (a rambling model, not a question).
MAX_QUESTION_LENGTH = 500
# One retry for a reply that came back but broke the contract; never more (each attempt costs a call).
MAX_REPLY_ATTEMPTS = 2
# A retry is only worth starting if this much of the turn's LLM time budget is left.
MIN_SECONDS_FOR_RETRY = 5.0

# --- Follow-ups: the model decides, the code enforces these (starting values, tuned from the logged latencies) ---
MAX_FOLLOW_UPS = 1
# The decide call never runs longer than this, so a slow one can't eat the time of the question the user sees.
DECIDE_MAX_SECONDS = 10.0
# Below this much time left on the turn, no write call is started: the turn ends in the retryable error.
MIN_SECONDS_FOR_WRITE = 5.0
# Kept back from the decide call for the write call that follows it.
WRITE_RESERVE_SECONDS = MIN_SECONDS_FOR_WRITE

# --- SSE streaming of an answer turn ---
# Comment lines sent while a stream is idle, so proxies with idle timeouts keep the connection open.
STREAM_PING_SECONDS = 15

# Voice answers: the audio rules and the transcription limit live in `app/ai/speech` (shared by every speech feature).
# Feedback generation spends two LLM calls (the first reads the whole interview); a retry is only needed after a failure.
FEEDBACKS_PER_MINUTE = 3

# AF4a drills: three questions of one type, up to three attempts each. Every attempt is one paid marking call.
DRILL_QUESTION_COUNT = 3
MAX_DRILL_ATTEMPTS = 3
DRILL_ATTEMPTS_PER_MINUTE = 6

# Job URL import (Slice 8b). Each request makes the server fetch a page someone else chose, so it is capped per user.
JOB_URLS_PER_MINUTE = 10
JOB_URL_MAX_LENGTH = 2048
# Whole fetch, every redirect hop and the body read included; below the web app's 25 s forwarder timeout.
JOB_URL_TOTAL_SECONDS = 8.0
JOB_URL_CONNECT_SECONDS = 3.0
# A posting page is rarely over a few hundred KB of HTML; more is a file, a feed or an attack.
JOB_URL_MAX_BYTES = 1024 * 1024
JOB_URL_MAX_REDIRECTS = 3
JOB_URL_ALLOWED_PORTS = frozenset({80, 443})
# Below this, the page is a JavaScript shell, a login wall or a cookie wall: ask the candidate to paste the text.
# Tuned on the fixture pages in tests/modules/interviews/data/job_pages/.
JOB_TEXT_MIN_CHARS = 200
# "Does this text look like a job posting": distinct terms present, matched lower case as substrings (so stems like
# "responsibilit" match "Responsibilities"). A convenience filter for honest wrong links, not a security control: a
# page can stuff keywords, and the candidate's review stays the real check. English only. Words common outside job
# ads ("team", "role", "manager", "years of", "compensation") are left out: a news page uses them too.
# Tuned on tests/modules/interviews/data/job_pages/ (postings 6-7 hits, news and recipe 0); retune from app.job_url logs.
JOB_TERMS = (
    "responsibilit",
    "requirement",
    "qualification",
    "experience",
    "you will",
    "you'll",
    "we are looking",
    "we're looking",
    "what we offer",
    "benefits",
    "salary",
    "full-time",
    "full time",
    "part-time",
    "remote",
    "hybrid",
    "apply",
    "hiring",
    "candidate",
    "skills",
    "engineer",
    "developer",
)
JOB_TERMS_MIN_HITS = 3
# The one text of the retryable error (start, answer, streamed answer): generic, no vendor or provider named.
INTERVIEWER_UNAVAILABLE_MESSAGE = (
    "The interviewer couldn't write the next question right now. Please try again."
)
JOB_URL_UNREACHABLE_MESSAGE = (
    "We couldn't open that link. Please paste the job description instead."
)
JOB_URL_UNREADABLE_MESSAGE = "We couldn't read a job description from that page. Please paste the job description instead."
# Paste fallback for sites that block our fetch: the candidate copies the whole page from their own browser. A page's
# clipboard HTML can be large (inline styles), so the cap matches the fetch byte cap rather than the 2000-char result.
JOB_PASTE_MAX_CHARS = 1_000_000
JOB_TEXT_UNREADABLE_MESSAGE = "We couldn't find a job description in what you pasted. Please paste just the job description into the box."
# A start with use_profile and no stored profile (resume-aware-interview AC2).
PROFILE_REQUIRED_MESSAGE = (
    "This interview is set to use your résumé, but you haven't uploaded one yet. Upload a résumé first, "
    "or start the interview without it."
)


class JobTextFormat(StrEnum):
    """Which clipboard copy the client sent: the HTML one when the browser has it (its structure lets us drop menus
    and footers), else the plain text one."""

    html = "html"
    text = "text"


# Terms Deepgram should favour when it transcribes an answer (keyterm prompting, Nova-3). Without them the spike heard
# "useEffect" as "use event" and "Redis" as "Redix"; keyterms only help the terms listed, so domain phrases are here too.
# Plain text, no weights; each role's list stays far below Deepgram's 500-token cap.
SHARED_KEYTERMS = (
    "API",
    "REST",
    "GraphQL",
    "JSON",
    "OAuth",
    "JWT",
    "CI/CD",
    "Docker",
    "Kubernetes",
    "AWS",
    "PostgreSQL",
    "Redis",
    "TypeScript",
    "microservices",
    "row-level security",
    "QR code",
    "push notification",
    "unit tests",
)
_ROLE_ONLY_KEYTERMS = {
    JobRole.frontend: (
        "React",
        "useEffect",
        "useState",
        "useMemo",
        "TanStack Query",
        "Next.js",
        "Tailwind",
        "Redux",
        "Zustand",
        "Vite",
        "webpack",
        "hydration",
        "server-side rendering",
        "ARIA",
        "flexbox",
        "Core Web Vitals",
        "Storybook",
        "Playwright",
        "Vitest",
    ),
    JobRole.backend: (
        "FastAPI",
        "Django",
        "Flask",
        "Node.js",
        "Express",
        "NestJS",
        "SQLAlchemy",
        "Alembic",
        "MySQL",
        "MongoDB",
        "Kafka",
        "RabbitMQ",
        "Celery",
        "gRPC",
        "nginx",
        "Terraform",
        "idempotency",
        "sharding",
        "N+1 query",
        "rate limiting",
    ),
    JobRole.fullstack: (
        "React",
        "useEffect",
        "TanStack Query",
        "Next.js",
        "Tailwind",
        "Node.js",
        "Express",
        "FastAPI",
        "Prisma",
        "tRPC",
        "Supabase",
        "Vercel",
        "nginx",
        "server-side rendering",
        "rate limiting",
    ),
    JobRole.mobile: (
        "React Native",
        "Expo",
        "Flutter",
        "Swift",
        "SwiftUI",
        "Kotlin",
        "Jetpack Compose",
        "Xcode",
        "Android Studio",
        "TestFlight",
        "App Store",
        "Google Play",
        "Reanimated",
        "deep link",
        "offline-first",
    ),
    JobRole.data: (
        "pandas",
        "NumPy",
        "PySpark",
        "Apache Spark",
        "Airflow",
        "dbt",
        "Snowflake",
        "BigQuery",
        "Databricks",
        "ETL",
        "Kafka",
        "Parquet",
        "Jupyter",
        "scikit-learn",
        "PyTorch",
        "data warehouse",
        "data lake",
    ),
    JobRole.designer: (
        "Figma",
        "wireframe",
        "mockup",
        "prototype",
        "user flow",
        "usability testing",
        "user research",
        "persona",
        "design system",
        "WCAG",
        "accessibility",
        "heuristic evaluation",
        "A/B test",
        "information architecture",
    ),
    JobRole.qa: (
        "test case",
        "test plan",
        "regression testing",
        "exploratory testing",
        "smoke test",
        "boundary value analysis",
        "equivalence partitioning",
        "Postman",
        "Jira",
        "Selenium",
        "Cypress",
        "Playwright",
        "STLC",
        "acceptance criteria",
        "bug report",
    ),
    JobRole.devops: (
        "Terraform",
        "Ansible",
        "Helm",
        "Jenkins",
        "GitHub Actions",
        "GitLab CI",
        "Prometheus",
        "Grafana",
        "CloudWatch",
        "infrastructure as code",
        "load balancer",
        "VPC",
        "IAM",
        "on-call",
        "rollback",
    ),
}
ROLE_KEYTERMS: dict[JobRole, tuple[str, ...]] = {
    role: SHARED_KEYTERMS + terms for role, terms in _ROLE_ONLY_KEYTERMS.items()
}

# The interviews module root: templates/ and data/ live there, next to the layer folders.
MODULE_DIR = Path(__file__).resolve().parents[1]
# Prompt text, versions and which task sends which: app/prompts/prompt_registry.json (read through app/ai/prompts/prompts_registry.py).

# --- Context management: what each LLM call sends (see app/ai/prompts/prompts_context.py) ---
INTERVIEWER_TASK = "interviewer_turn"
SUMMARY_TASK = "job_description_summary"
FULL_HISTORY = "full_history"
WINDOW_LEDGER = "window_ledger"
INTERVIEWER_STREAM_TASK = "interviewer_stream"
DECISION_TASK = "follow_up_decision"
# Starting values, tuned by the eval comparison (docs/features/context-management/learnings.md).
WINDOW_TURNS = 3
WINDOW_ANSWER_CAP = 600
# Estimated tokens. A safety net, not a cost target: a worst-case window_ledger call is about 4,000.
WINDOW_INPUT_LIMIT = 5000
# Added to the limit for a main-question write that carries reference notes: six maximum-size notes are about 1,100
# tokens and the v6 prompts about 100 more than v4/v5. Older history is still trimmed first; the notes go last.
REFERENCE_NOTES_TOKEN_ALLOWANCE = 1500
# Added on top for a main-question write that carries the candidate profile: a profile at every field cap renders to
# about 3,400 characters (~850 tokens) without organization and period, and v12's profile rules and topic order add
# roughly 360 more (the largest profile measured 1,210 over the notes-only prompt in U5d, so 1,200 no longer fit; v8's
# rules added ~200). Older history is trimmed first, then the profile block, then the notes (resume-aware-interview).
PROFILE_TOKEN_ALLOWANCE = 1300
TRUNCATION_MARKER = " [answer shortened]"
NOTE_MAX_LENGTH = 200
# A job description longer than this is condensed once at interview start.
SUMMARY_THRESHOLD = 600
SUMMARY_MAX_LENGTH = 500
# Models count tokens, not characters, so the prompt asks for words: 60 words is about 400 characters, under the cap.
SUMMARY_MAX_WORDS = 60
SUMMARY_TIME_CAP_SECONDS = 10.0

# Fills {{level_guidance}} in interviewer_v2, so difficulty is spelled out rather than left to the level word.
LEVEL_GUIDANCE = {
    Level.intern: (
        "For an intern, test fundamentals and how they learn; school or personal projects are fine as examples; "
        "one concept per question."
    ),
    Level.junior: (
        "For a junior, focus on everyday work: small features, debugging, reading existing code and handling "
        "review feedback."
    ),
    Level.mid: (
        "For a mid-level developer, focus on owning features end to end, design trade-offs, production issues and "
        "working across teams."
    ),
    Level.senior: (
        "For a senior, focus on system design at scale, ambiguous problems, technical leadership, mentoring and "
        "cross-team decisions."
    ),
}


class LevelGroup(StrEnum):
    """Reactions are warmer for people early in their career and briefer for experienced ones."""

    early = "early"
    experienced = "experienced"


LEVEL_GROUPS = {
    Level.intern: LevelGroup.early,
    Level.junior: LevelGroup.early,
    Level.mid: LevelGroup.experienced,
    Level.senior: LevelGroup.experienced,
}

# Predefined reactions shown after an answer: no LLM, no tokens, no risk. The app can't tell a strong answer from a
# weak one, so every line is a neutral acknowledgement (no praise, verdict or score); a test enforces the rules.
# Placeholder copy: edit freely while keeping at least 5 entries per pool.
REACTION_POOLS: dict[tuple[QuestionCategory, LevelGroup], tuple[str, ...]] = {
    (QuestionCategory.behavioral, LevelGroup.early): (
        "Thanks for sharing that experience with me.",
        "Thank you for walking me through that.",
        "I appreciate you telling me about that.",
        "Thanks, that helps me understand how you work.",
        "Thank you for being open about that experience.",
        "Thanks for taking the time to explain that.",
    ),
    (QuestionCategory.behavioral, LevelGroup.experienced): (
        "Thanks for sharing that.",
        "Understood, thank you.",
        "Got it, thanks.",
        "Thank you, that is helpful context.",
        "Noted, thanks for the detail.",
        "Thanks, that gives me a clear picture.",
    ),
    (QuestionCategory.technical, LevelGroup.early): (
        "Thanks for talking me through your thinking.",
        "Thank you for explaining your approach.",
        "I appreciate you walking me through that.",
        "Thanks, it helps to hear how you reason about it.",
        "Thank you for sharing how you would tackle that.",
    ),
    (QuestionCategory.technical, LevelGroup.experienced): (
        "Thanks for walking through that.",
        "Understood, thanks for the explanation.",
        "Got it, thank you.",
        "Noted, thanks for the detail on your approach.",
        "Thanks, that is clear.",
    ),
}

# Shown after the last answer, when the interview completes.
CLOSING_REACTIONS: dict[LevelGroup, tuple[str, ...]] = {
    LevelGroup.early: (
        "Thank you, that was the last question. Thanks for taking the time to practice.",
        "That was the final question. Thank you for your time today.",
        "Thanks, that wraps up the interview. I appreciate your time.",
        "That brings us to the end of the interview. Thank you for practicing with me.",
        "Thank you, we are done with the questions for today.",
    ),
    LevelGroup.experienced: (
        "Thanks, that was the last question.",
        "That wraps up the interview. Thank you for your time.",
        "That was the final question, thanks.",
        "We are done for today. Thank you.",
        "Thanks, that completes the interview.",
    ),
}

# --- Live voice (U8b2a): fixed lines the interviewer agent speaks. Data, not code; neutral, no praise or verdict. ---
# Spoken at once when an answer is submitted, before the turn finishes; never saved. Not the saved reaction.
ACKNOWLEDGEMENTS: tuple[str, ...] = (
    "Okay, thanks.",
    "Got it.",
    "Thank you.",
    "Understood.",
    "Alright, thanks.",
)
LIVE_OPENING_LINE = "Hello, let's begin."
LIVE_OUTAGE_LINE = "I'm having trouble on my side. Please rejoin in a moment and we'll pick up from this question."
LIVE_NO_INTERVIEW_LINE = (
    "This interview isn't open anymore. Please start or resume one from your list."
)
# U8b2b: a short answer containing one of these phrases is a request to hear the question again, not an answer.
# A false repeat costs one repeated question; a missed one saves "can you repeat that?" and moves the interview on.
LIVE_REPEAT_PHRASES: tuple[str, ...] = (
    "repeat that",
    "repeat the question",
    "repeat it",
    "repeat please",
    "you repeat",
    "say that again",
    "say it again",
    "come again",
    "pardon",
    "one more time",
    "didn't catch that",
    "didn't hear",
)
LIVE_REPEAT_MAX_WORDS = 8
LIVE_REPEAT_LEAD_IN = "Sure."
# U8c1: a transcript that ends with one of these asks the agent to keep listening (up to LIVE_AGENT_WAIT_HOLD_SECONDS of
# silence) instead of ending the answer. A false hold costs time (up to that wait), never words: what was said is still
# the answer. One-word phrases only count as the whole transcript, so "then I would wait" stays an answer.
LIVE_WAIT_PHRASES: tuple[str, ...] = (
    "let me think",
    "let me think about that",
    "give me a moment",
    "give me a second",
    "one moment",
    "hold on",
    "hang on",
    "just a moment",
    "just a second",
    "wait",
)
# Words that carry no answer when they are all that comes before a wait phrase ("Hmm, give me a second", "Oh wait"): the
# phrase then stands alone, so nothing is gathered and a one-word phrase still counts. Lowercase, without punctuation.
LIVE_FILLER_WORDS: frozenset[str] = frozenset(
    {
        "um",
        "uh",
        "er",
        "ah",
        "oh",
        "hmm",
        "hm",
        "mm",
        "okay",
        "ok",
        "so",
        "well",
        "right",
        "alright",
    }
)


class DrillReply(StrEnum):
    """AFP1: what a short spoken reply means after a drill answer (see `classify_drill_reply`)."""

    answer = "answer"
    retry = "retry"
    next = "next"
    repeat = "repeat"


# AFP1: a short reply with one of these phrases, after a drill answer, asks for another attempt / the next question. One-word
# phrases count only as the whole reply ("Next I would check the logs" stays an answer). Several phrases are also in
# LIVE_REPEAT_PHRASES ("one more time"); once the question has an attempt, retry wins, before one the question is repeated.
DRILL_RETRY_PHRASES: tuple[str, ...] = (
    "try again",
    "try it again",
    "let me try again",
    "go again",
    "another try",
    "another go",
    "one more time",
    "say it again",
    "retry",
)
DRILL_NEXT_PHRASES: tuple[str, ...] = (
    "next question",
    "next one",
    "next please",
    "move on",
    "go on",
    "skip",
    "next",
)
# AFP1: fixed lines the agent speaks in a drill (data, not model text; the tip itself is AF4a's code-chosen text).
DRILL_CHOICE_LINE = "Try again, or next question?"
DRILL_GO_AHEAD_LINE = "Okay, go ahead."
DRILL_ALL_PARTS_LINE = "No required part was missing."
DRILL_UNMARKED_LINE = "I couldn't check that one."
DRILL_MOVE_ON_LINE = "That was your last try, so let's move on."
DRILL_TRY_FIRST_LINE = "Give this one a try first."
DRILL_CLOSING_LINE = "That was the last question. Your summary is on the screen."

# --- End-of-interview feedback: a score call (closed JSON), then a write call (plain text) ---
CATEGORY_CRITERIA: dict[QuestionCategory, tuple[Criterion, ...]] = {
    QuestionCategory.behavioral: (
        Criterion.structure,
        Criterion.specificity,
        Criterion.ownership,
        Criterion.outcome,
    ),
    QuestionCategory.technical: (
        Criterion.correctness,
        Criterion.depth,
        Criterion.trade_offs,
        Criterion.clarity,
    ),
}
# The criteria feedback_rubric_v1 covers (by category); the AF2 criteria belong to rubric v2 only.
V1_CRITERIA = frozenset(c for criteria in CATEGORY_CRITERIA.values() for c in criteria)
SCORE_MIN = 1
SCORE_MAX = 5
# The code pre-check (no LLM call): a main question's answer of this many words is substantive, and at least this share
# of the main questions must be substantive before anything is scored.
SUBSTANTIVE_ANSWER_WORDS = 15
SUBSTANTIVE_SHARE = 0.5
QUOTE_MIN_LENGTH = 10
QUOTE_MAX_LENGTH = 200
# Also bounds the score reply: with one evidence item per criterion, the largest interview stays inside its token cap.
REASON_MAX_LENGTH = 120
FEEDBACK_SUMMARY_MAX_LENGTH = 300
FEEDBACK_ITEM_MAX_LENGTH = 200
FEEDBACK_NOTE_MAX_LENGTH = 160
# (fewest, most) items the write call must return per list.
STRENGTHS_COUNT = (2, 3)
IMPROVEMENTS_COUNT = (2, 3)
NEXT_STEPS_COUNT = (1, 3)
# The write call's section labels, in order: the prompt asks for them and the parser reads them.
SUMMARY_LABEL = "SUMMARY"
STRENGTHS_LABEL = "STRENGTHS"
IMPROVEMENTS_LABEL = "IMPROVEMENTS"
NEXT_STEPS_LABEL = "NEXT STEPS"
NOTES_LABEL = "NOTES"
SECTION_LABELS = (
    SUMMARY_LABEL,
    STRENGTHS_LABEL,
    IMPROVEMENTS_LABEL,
    NEXT_STEPS_LABEL,
    NOTES_LABEL,
)
# Fills {{tone}} in the write prompt, by level group (like the reactions: warmer early on, briefer later).
FEEDBACK_TONE = {
    LevelGroup.early: "warm and encouraging; they are early in their career, so start with what went well.",
    LevelGroup.experienced: "direct and brief; they are experienced, so be concise and concrete.",
}
FEEDBACK_SCORE_TASK = "feedback_score"
FEEDBACK_WRITE_TASK = "feedback_write"
# Langfuse: each call is a step holding its attempts (generations) and the code's check of each reply (guardrails).
FEEDBACK_SCORE_STEP = "score"
FEEDBACK_WRITE_STEP = "write"
FEEDBACK_MARK_STEP = "mark"
FEEDBACK_CHECKS = {
    FEEDBACK_SCORE_TASK: "check-score-reply",
    FEEDBACK_WRITE_TASK: "check-write-reply",
}
# Ground truth for every score: never edit a shipped version in place, stored feedback names it.
FEEDBACK_RUBRIC_VERSION = "feedback_rubric_v1"
FEEDBACK_RUBRIC_PATH = MODULE_DIR / "data" / f"{FEEDBACK_RUBRIC_VERSION}.json"
# AF2: the rubric of typed interviews, by question type. Untyped interviews keep v1.
FEEDBACK_RUBRIC_V2_VERSION = "feedback_rubric_v2"
FEEDBACK_RUBRIC_V2_PATH = MODULE_DIR / "data" / f"{FEEDBACK_RUBRIC_V2_VERSION}.json"
# Estimated tokens. The largest allowed interview (10 main questions with 2 follow-ups each, 500-character questions,
# 2,000-character answers) plus the prompt and rubric is about 22,000; nothing can be dropped, so over this it fails.
FEEDBACK_SCORE_INPUT_LIMIT = 25000
# Answers longer than this are shortened in the score call (quotes are still checked against the full text). Equal to
# the answer limit today, so it only bites if that limit grows.
FEEDBACK_ANSWER_CAP = MAX_ANSWER_LENGTH
# The whole result when the pre-check (or the model) finds too little to assess: no scores are invented.
FEEDBACK_INSUFFICIENT_MESSAGE = (
    "There were not enough answers to assess this interview. Answer at least half of the questions in a few "
    "sentences each, then try another practice interview."
)
CRITERION_LABELS: dict[Criterion, str] = {
    Criterion.structure: "Structure",
    Criterion.specificity: "Specific detail",
    Criterion.ownership: "Your own role",
    Criterion.outcome: "Outcome",
    Criterion.correctness: "Correctness",
    Criterion.depth: "Depth",
    Criterion.trade_offs: "Trade-offs",
    Criterion.clarity: "Clarity",
    Criterion.judgment: "Judgment",
    Criterion.reasoning: "Reasoning",
    Criterion.example: "Example",
}
# The template text's advice when the write call fails: one practical tip per criterion (each under the item limit).
CRITERION_TIPS: dict[Criterion, str] = {
    Criterion.structure: "Tell each story in order: the situation, your task, what you did, and the result.",
    Criterion.specificity: "Use one real example with concrete details: names of tools, numbers, dates.",
    Criterion.ownership: 'Say what you did yourself ("I"), not only what the team did ("we").',
    Criterion.outcome: "End with the result: what changed, ideally with a number, and what you learned.",
    Criterion.correctness: "Check the core facts of your answer, and say so when you are unsure.",
    Criterion.depth: "Explain how it works underneath, not only what it is called.",
    Criterion.trade_offs: "Name an alternative you considered and why you chose one over the other.",
    Criterion.clarity: "Start with a one-sentence answer, then add the detail in a clear order.",
    Criterion.judgment: "Say what you would check or do first, and why that order makes sense.",
    Criterion.reasoning: "Give the reason behind your position, not only the position.",
    Criterion.example: "Back your point with one concrete example from real work.",
}

# --- Knowledge-base RAG (Slice 8a): reference notes picked once at interview start, stored per interview ---


class RetrievalMode(StrEnum):
    """How an interview's reference notes were picked: ranked by meaning against the job description, or by role and
    level alone (no job description, or vector ranking was not possible)."""

    vector = "vector"
    filter = "filter"


class RetrievalDegrade(StrEnum):
    """Why vector mode fell back to filter mode (logged as retrieval_degraded:<reason>)."""

    not_configured = "not_configured"
    embedder_error = "embedder_error"
    rate_limited = "rate_limited"
    timeout = "timeout"
    size_mismatch = "size_mismatch"
    below_threshold = "below_threshold"


class RetrievalSkip(StrEnum):
    """Why an interview has no reference notes at all (logged as retrieval_skipped:<reason>); it runs as before."""

    no_match = "no_match"
    db_error = "db_error"
    # The interview's input case gets 0 notes by an eval decision (U5n): no database query, no embedding call.
    notes_off = "notes_off"


class InputCase(StrEnum):
    """What an interview gives retrieval to rank with (U5n): a job description, a résumé (the stored profile with
    `use_profile` on), both, or neither. Each case gets its own notes count, set from an eval decision."""

    jd = "jd"
    jd_resume = "jd_resume"
    resume = "resume"
    neither = "neither"


class NoteSource(StrEnum):
    """Where a note's content came from. A model grounding a model on its own drafts mostly echoes what it already
    knows, so a share of the corpus must come from somewhere else (MIN_NON_DRAFTED_SHARE)."""

    drafted = "drafted"
    posting = "posting"
    user = "user"


RETRIEVAL_TOP_K = 6
# How many notes each input case gets (U5n): 0 = no notes (retrieval_skipped:notes_off), fewer = a smaller top count.
# Set only from an eval decision per case, never per environment. U5n's blind ranking (2026-12-03,
# docs/features/u5n-notes-help/learnings.md): with a job description or a résumé the notes pulled the questions off
# them, so those cases get none; with neither, the notes helped and stay.
RETRIEVAL_TOP_K_BY_INPUT: dict[InputCase, int] = {
    InputCase.jd: 0,
    InputCase.jd_resume: 0,
    InputCase.resume: 0,
    InputCase.neither: RETRIEVAL_TOP_K,
}
# Of those, at most this many may come from the candidate profile's query (resume-aware-interview): the job description
# keeps the topic, the profile only adds notes it didn't pick. 0 turns the profile half of the query off (code kept),
# the switch the eval's decision rule uses if the query change breaks the skill_coverage guard.
RETRIEVAL_PROFILE_SLOTS = 2
# The embedding call at interview start never delays the start by more than this; then filter mode takes over.
RETRIEVAL_TIME_CAP_SECONDS = 5.0
# Cosine similarity a vector-mode note must reach. From the retrieval eval's sweep (2026-11-11, gemini-embedding-001,
# 21 cases): recall@5 stays 1.0 up to 0.60 and falls to 0.86 at 0.65, so 0.55 keeps one step of margin below the cliff.
# Scores bunch in ~0.55-0.72, so this only drops clear misses; the ranking does the real work.
RETRIEVAL_MIN_SIMILARITY = 0.55
MIN_NON_DRAFTED_SHARE = Fraction(1, 3)
KNOWLEDGE_DIR = MODULE_DIR / "data" / "knowledge"
# Per section (chunk). Six of them go into every main-question write, so they must stay small next to the interview.
KNOWLEDGE_SECTION_MAX_LENGTH = 600
# The competency column's size; a heading is a short label, not a sentence.
KNOWLEDGE_HEADING_MAX_LENGTH = 128
# The vector column's size, fixed by the migration; EMBEDDING_DIMENSIONS must match it.
KNOWLEDGE_VECTOR_SIZE = 768

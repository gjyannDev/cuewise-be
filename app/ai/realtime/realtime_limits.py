"""Per-user cap on live-token requests. One limiter instance per process (see `core/rate_limit.py` for the
multi-instance caveat); the FastAPI dependency that applies it lives with the feature, like the speech limits."""

from app.core.rate_limit import RateLimiter

LIVE_TOKENS_PER_MINUTE = 10

# One dispatch call per join, made while the token request waits: short, so a slow vendor answers 503, not a hang.
DISPATCH_TIMEOUT_SECONDS = 5.0

LIVE_TOKEN_LIMITER = RateLimiter(limit=LIVE_TOKENS_PER_MINUTE, window_seconds=60)

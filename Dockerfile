# The live interviewer worker (app/modules/interviews/agent), for LiveKit Cloud agent hosting. It must be named `Dockerfile`:
# on non-Enterprise plans `lk agent deploy` uploads this folder and LiveKit's build service builds this file (no --image).
# The API's file is Dockerfile.api (Render). Local build: docker build -t cuewise-worker .
# LiveKit Cloud's rules: Debian slim base, non-root user, fixed start command, no .env in the image, and no
# LIVEKIT_URL / LIVEKIT_API_KEY / LIVEKIT_API_SECRET here (LiveKit Cloud injects them at runtime).
FROM ghcr.io/astral-sh/uv:python3.14-bookworm-slim

ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy PYTHONUNBUFFERED=1
WORKDIR /app

# Dependencies first, so this layer is cached until pyproject.toml or uv.lock change.
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

# The app writes a size-capped logs/app.log next to stdout (app/core/logging.py); the non-root user needs that folder.
RUN adduser --disabled-password --gecos "" --home /app --shell /sbin/nologin --uid 10001 appuser \
    && mkdir logs && chown appuser:appuser logs
COPY --chown=appuser:appuser app ./app
USER appuser

# `start` is the production mode of LiveKit's CLI (`dev` is for local work). Plain python, no `uv run` wrapper.
ENV PATH="/app/.venv/bin:$PATH"
CMD ["python", "-m", "app.modules.interviews.agent.interviews_agent_main", "start"]

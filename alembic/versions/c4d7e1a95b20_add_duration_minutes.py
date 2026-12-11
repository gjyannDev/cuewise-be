"""add interview_sessions.duration_minutes (T1 time-based interviews)

Revision ID: c4d7e1a95b20
Revises: b8f3a2c91d6e
Create Date: 2026-12-11 12:00:00.000000

"""
from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = 'c4d7e1a95b20'
down_revision: str | Sequence[str] | None = 'b8f3a2c91d6e'
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    # Nullable and not backfilled: interviews made before T1 were started with a question count, so they stay null.
    op.add_column('interview_sessions', sa.Column('duration_minutes', sa.Integer(), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('interview_sessions', 'duration_minutes')

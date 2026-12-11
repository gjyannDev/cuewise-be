"""add interview_sessions.mode (C1 custom interviews)

Revision ID: 87bf2855195f
Revises: c4d7e1a95b20
Create Date: 2026-12-11 16:52:23.793105

"""
from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = '87bf2855195f'
down_revision: str | Sequence[str] | None = 'c4d7e1a95b20'
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    # The server default backfills every existing interview as generated.
    op.add_column(
        'interview_sessions',
        sa.Column('mode', sa.String(length=16), server_default='generated', nullable=False),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('interview_sessions', 'mode')

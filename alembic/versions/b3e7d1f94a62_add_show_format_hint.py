"""add interview show_format_hint: per-interview choice to show the format card in Join Now (AF3a)

Revision ID: b3e7d1f94a62
Revises: a91c4e7d2b36
Create Date: 2026-12-18 12:00:00.000000

"""
from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = 'b3e7d1f94a62'
down_revision: str | Sequence[str] | None = 'a91c4e7d2b36'
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    # NOT NULL is safe on existing rows: Postgres stores the constant default in the catalog (no table rewrite),
    # and every interview from before this column reads false.
    op.add_column(
        'interview_sessions',
        sa.Column('show_format_hint', sa.Boolean(), server_default=sa.text('false'), nullable=False),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('interview_sessions', 'show_format_hint')

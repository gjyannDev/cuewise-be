"""add interview_questions.question_type (AF1 planned question types)

Revision ID: a91c4e7d2b36
Revises: 87bf2855195f
Create Date: 2026-12-14 21:00:00.000000

"""
from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = 'a91c4e7d2b36'
down_revision: str | Sequence[str] | None = '87bf2855195f'
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    # Nullable on purpose: every existing question stays untyped.
    op.add_column('interview_questions', sa.Column('question_type', sa.String(length=32), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('interview_questions', 'question_type')

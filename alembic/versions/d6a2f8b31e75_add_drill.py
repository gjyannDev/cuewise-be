"""add drill: practice_style and drill_type on interview_sessions, and interview_drill_attempts (AF4a)

Revision ID: d6a2f8b31e75
Revises: b3e7d1f94a62
Create Date: 2026-12-19 12:00:00.000000

"""

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "d6a2f8b31e75"
down_revision: str | Sequence[str] | None = "b3e7d1f94a62"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    # NOT NULL is safe on existing rows: Postgres stores the constant default in the catalog (no table rewrite),
    # and every interview from before this column reads 'interview'.
    op.add_column(
        "interview_sessions",
        sa.Column(
            "practice_style",
            sa.String(length=16),
            server_default="interview",
            nullable=False,
        ),
    )
    op.add_column(
        "interview_sessions",
        sa.Column("drill_type", sa.String(length=32), nullable=True),
    )
    op.create_table(
        "interview_drill_attempts",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("session_id", sa.Uuid(), nullable=False),
        sa.Column("question_id", sa.Uuid(), nullable=False),
        sa.Column("attempt_number", sa.Integer(), nullable=False),
        sa.Column("answer", sa.Text(), nullable=False),
        sa.Column("marked", sa.Boolean(), nullable=False),
        sa.Column("parts", sa.JSON(), nullable=True),
        sa.Column("tip", sa.String(length=512), nullable=True),
        sa.Column("model", sa.String(length=128), nullable=True),
        sa.Column("prompt_version", sa.String(length=64), nullable=True),
        sa.Column("prompt_tokens", sa.Integer(), nullable=True),
        sa.Column("completion_tokens", sa.Integer(), nullable=True),
        sa.Column("latency_ms", sa.Integer(), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        # Deleting an interview or a question deletes its attempts.
        sa.ForeignKeyConstraint(
            ["session_id"], ["interview_sessions.id"], ondelete="CASCADE"
        ),
        sa.ForeignKeyConstraint(
            ["question_id"], ["interview_questions.id"], ondelete="CASCADE"
        ),
        sa.PrimaryKeyConstraint("id"),
        # The guarantee behind the attempt limit: two simultaneous attempts can't take the same number.
        sa.UniqueConstraint("question_id", "attempt_number"),
    )
    op.create_index(
        "ix_interview_drill_attempts_session_id_id",
        "interview_drill_attempts",
        ["session_id", "id"],
        unique=False,
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index(
        "ix_interview_drill_attempts_session_id_id",
        table_name="interview_drill_attempts",
    )
    op.drop_table("interview_drill_attempts")
    op.drop_column("interview_sessions", "drill_type")
    op.drop_column("interview_sessions", "practice_style")

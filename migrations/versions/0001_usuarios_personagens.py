"""usuarios e personagens"""

import sqlalchemy as sa
from alembic import op

revision = "0001"
down_revision = None


def _created_at():
    return sa.Column("created_at", sa.DateTime, nullable=False, server_default=sa.func.now())


def upgrade():
    op.create_table(
        "users",
        sa.Column("id", sa.Uuid, primary_key=True),
        sa.Column("discord_id", sa.String, nullable=False, unique=True),
        sa.Column("display_name", sa.String, nullable=False),
        _created_at(),
    )
    op.create_table(
        "characters",
        sa.Column("id", sa.Uuid, primary_key=True),
        sa.Column("owner_user_id", sa.Uuid, sa.ForeignKey("users.id"), nullable=False),
        sa.Column("name", sa.String, nullable=False),
        sa.Column("ancestry", sa.String, nullable=False),
        sa.Column("class_name", sa.String, nullable=False),
        sa.Column("sheet_url", sa.String),
        sa.Column("level", sa.Integer, nullable=False),
        sa.Column("status", sa.String, nullable=False),
        _created_at(),
        sa.CheckConstraint(
            "status IN ('ACTIVE','DEAD','RETIRED','ARCHIVED')", name="characters_status"
        ),
    )
    op.create_index("ix_characters_owner_user_id", "characters", ["owner_user_id"])


def downgrade():
    op.drop_table("characters")
    op.drop_table("users")

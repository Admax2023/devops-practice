"""Persist cash change returned to customers.

Revision ID: 0003
Revises: 0002
Create Date: 2026-10-30
"""
from __future__ import annotations

from typing import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0003"
down_revision: str | None = "0002"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column(
        "payments",
        sa.Column("change_amount", sa.Numeric(precision=12, scale=2), server_default="0", nullable=False),
    )


def downgrade() -> None:
    op.drop_column("payments", "change_amount")

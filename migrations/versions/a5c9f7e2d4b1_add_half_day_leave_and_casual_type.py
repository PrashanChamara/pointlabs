"""add half-day leave metadata and Casual Leave reference data

Revision ID: a5c9f7e2d4b1
Revises: f4b6d8e0a2c4
Create Date: 2026-11-19 12:00:00.000000
"""

from alembic import op
import sqlalchemy as sa


revision = "a5c9f7e2d4b1"
down_revision = "f4b6d8e0a2c4"
branch_labels = None
depends_on = None


def upgrade():
    # A server default protects existing historical rows during the schema
    # upgrade. New application rows set these values explicitly.
    with op.batch_alter_table("leave_request") as batch_op:
        batch_op.add_column(sa.Column("duration_type", sa.String(length=20), nullable=False, server_default="full_day"))
        batch_op.add_column(sa.Column("half_day_session", sa.String(length=20), nullable=True))

    # Casual Leave is reference data, not an assumed entitlement policy. Add
    # it only when absent, or repair a blank legacy code. Existing policy data
    # and non-empty administrator-defined codes are never changed.
    bind = op.get_bind()
    existing = bind.execute(
        sa.text("SELECT id, code FROM leave_type WHERE LOWER(name) = LOWER(:name)"),
        {"name": "Casual Leave"},
    ).mappings().first()
    if existing is None:
        bind.execute(
            sa.text(
                "INSERT INTO leave_type "
                "(name, code, default_days, accrual_method, requires_manager_approval, is_active) "
                "VALUES (:name, :code, :default_days, :accrual_method, :requires_manager_approval, :is_active)"
            ),
            {
                "name": "Casual Leave", "code": "CASUAL", "default_days": 0,
                "accrual_method": "annual", "requires_manager_approval": True,
                "is_active": True,
            },
        )
    elif not (existing["code"] or "").strip():
        bind.execute(
            sa.text("UPDATE leave_type SET code = :code WHERE id = :id AND (code IS NULL OR TRIM(code) = '')"),
            {"code": "CASUAL", "id": existing["id"]},
        )


def downgrade():
    # Intentionally non-destructive: dropping these columns would erase real
    # half-day history and Casual Leave can be referenced by live records.
    pass

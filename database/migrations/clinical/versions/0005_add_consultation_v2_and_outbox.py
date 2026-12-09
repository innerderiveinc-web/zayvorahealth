"""Add Consultation V2 sessions, audit events, communication outbox, and delivery receipts with RLS

Revision ID: 0005_add_consultation_v2_and_outbox
Revises: 0004_add_composite_indexes
Create Date: 2026-12-09 14:50:00.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = "0005_add_consultation_v2_and_outbox"
down_revision: Union[str, None] = "0004_add_composite_indexes"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

V2_TABLES = [
    "consultation_sessions",
    "consultation_events",
    "communication_outbox",
    "delivery_receipts",
]


def upgrade() -> None:
    op.create_table(
        "consultation_sessions",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("organization_id", postgresql.UUID(as_uuid=True), nullable=False, index=True),
        sa.Column("patient_id", postgresql.UUID(as_uuid=True), nullable=False, index=True),
        sa.Column("created_by_user_id", sa.String(length=64), nullable=False),
        sa.Column("original_narrative", sa.Text(), nullable=False),
        sa.Column("narrative_language", sa.String(length=24), nullable=False, server_default="en"),
        sa.Column("structured_intake", sa.JSON(), nullable=True),
        sa.Column("perspectives", sa.JSON(), nullable=False, server_default="{}"),
        sa.Column("safety_review", sa.JSON(), nullable=False, server_default="{}"),
        sa.Column("prescription_state", sa.String(length=40), nullable=False, server_default="NONE"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )

    op.create_table(
        "consultation_events",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("organization_id", postgresql.UUID(as_uuid=True), nullable=False, index=True),
        sa.Column("consultation_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("consultation_sessions.id"), nullable=False, index=True),
        sa.Column("action", sa.String(length=80), nullable=False),
        sa.Column("actor_user_id", sa.String(length=64), nullable=False),
        sa.Column("actor_roles", sa.JSON(), nullable=False, server_default="[]"),
        sa.Column("detail", sa.Text(), nullable=False, server_default=""),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )

    op.create_table(
        "communication_outbox",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("organization_id", postgresql.UUID(as_uuid=True), nullable=False, index=True),
        sa.Column("patient_id", postgresql.UUID(as_uuid=True), nullable=True, index=True),
        sa.Column("channel", sa.String(length=32), nullable=False),
        sa.Column("recipient", sa.String(length=120), nullable=False),
        sa.Column("message_type", sa.String(length=100), nullable=False),
        sa.Column("payload", sa.JSON(), nullable=False, server_default="{}"),
        sa.Column("delivery_status", sa.String(length=40), nullable=False, server_default="QUEUED_FOR_PROVIDER_ACK"),
        sa.Column("provider_message_id", sa.String(length=120), nullable=True, index=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )

    op.create_table(
        "delivery_receipts",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("organization_id", postgresql.UUID(as_uuid=True), nullable=False, index=True),
        sa.Column("outbox_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("communication_outbox.id"), nullable=True),
        sa.Column("provider_message_id", sa.String(length=120), nullable=False, index=True),
        sa.Column("status", sa.String(length=32), nullable=False),
        sa.Column("provider_error", sa.Text(), nullable=True),
        sa.Column("acknowledged_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )

    for table in V2_TABLES:
        op.execute(f"ALTER TABLE {table} ENABLE ROW LEVEL SECURITY;")
        op.execute(f"ALTER TABLE {table} FORCE ROW LEVEL SECURITY;")
        op.execute(
            f"CREATE POLICY tenant_isolation_{table} ON {table} "
            f"USING (organization_id = NULLIF(current_setting('app.current_org_id', true), '')::uuid) "
            f"WITH CHECK (organization_id = NULLIF(current_setting('app.current_org_id', true), '')::uuid);"
        )


def downgrade() -> None:
    for table in reversed(V2_TABLES):
        op.execute(f"DROP POLICY IF EXISTS tenant_isolation_{table} ON {table};")
        op.execute(f"ALTER TABLE {table} NO FORCE ROW LEVEL SECURITY;")
        op.execute(f"ALTER TABLE {table} DISABLE ROW LEVEL SECURITY;")
        op.drop_table(table)

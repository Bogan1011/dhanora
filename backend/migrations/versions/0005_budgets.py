"""Monthly expense budgets with personal/shared isolation."""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import UUID

revision = "0005_budgets"
down_revision = "0004_finance"
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        "budgets",
        sa.Column("family_id", UUID(as_uuid=True), sa.ForeignKey("families.id", ondelete="RESTRICT"), primary_key=True),
        sa.Column("scope_key", sa.String(36), primary_key=True),
        sa.Column("month", sa.Date(), primary_key=True),
        sa.Column("category", sa.String(60), primary_key=True),
        sa.Column("private_owner_id", UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="RESTRICT"), nullable=True),
        sa.Column("limit_paise", sa.BigInteger(), nullable=False),
        sa.CheckConstraint("limit_paise BETWEEN 1 AND 1000000000000", name="ck_budgets_limit"),
        sa.CheckConstraint("EXTRACT(DAY FROM month) = 1", name="ck_budgets_month"),
        sa.CheckConstraint("scope_key = 'shared' OR scope_key = CAST(private_owner_id AS VARCHAR)", name="ck_budgets_scope"),
        sa.CheckConstraint("(scope_key = 'shared' AND private_owner_id IS NULL) OR (scope_key <> 'shared' AND private_owner_id IS NOT NULL)", name="ck_budgets_owner"),
    )

def downgrade():
    op.drop_table("budgets")

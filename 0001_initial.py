"""initial schema"""
from alembic import op
import sqlalchemy as sa

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table("admins", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("username", sa.String(80), nullable=False, unique=True), sa.Column("password_hash", sa.String(255), nullable=False), sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False))
    op.create_table("elections", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("title", sa.String(160), nullable=False), sa.Column("description", sa.Text()), sa.Column("status", sa.String(20), nullable=False, server_default="draft"), sa.Column("start_time", sa.DateTime(timezone=True)), sa.Column("end_time", sa.DateTime(timezone=True)), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False))
    op.create_table("voters", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("name", sa.String(160), nullable=False), sa.Column("voter_code", sa.String(80), nullable=False, unique=True), sa.Column("fingerprint_id", sa.Integer(), unique=True), sa.Column("has_voted", sa.Boolean(), nullable=False, server_default=sa.false()), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False))
    op.create_table("candidates", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("election_id", sa.Integer(), sa.ForeignKey("elections.id", ondelete="CASCADE"), nullable=False), sa.Column("name", sa.String(160), nullable=False), sa.Column("symbol", sa.String(80)), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False), sa.UniqueConstraint("election_id", "name", name="uq_candidate_election_name"))
    op.create_table("ballots", sa.Column("id", sa.BigInteger(), sa.Identity(), primary_key=True), sa.Column("election_id", sa.Integer(), sa.ForeignKey("elections.id", ondelete="CASCADE"), nullable=False), sa.Column("candidate_id", sa.Integer(), sa.ForeignKey("candidates.id", ondelete="RESTRICT"), nullable=False), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False))
    op.create_table("audit_logs", sa.Column("id", sa.BigInteger(), sa.Identity(), primary_key=True), sa.Column("admin_id", sa.Integer(), sa.ForeignKey("admins.id", ondelete="SET NULL")), sa.Column("action", sa.String(80), nullable=False), sa.Column("resource_type", sa.String(80)), sa.Column("resource_id", sa.String(80)), sa.Column("metadata", sa.JSON(), nullable=False), sa.Column("request_id", sa.String(80)), sa.Column("created_at", sa.DateTime(timezone=True), nullable=False))
    op.create_index("idx_voters_fingerprint_id", "voters", ["fingerprint_id"])
    op.create_index("idx_ballots_election_id", "ballots", ["election_id"])
    op.create_index("idx_ballots_candidate_id", "ballots", ["candidate_id"])

def downgrade():
    op.drop_index("idx_ballots_candidate_id", table_name="ballots")
    op.drop_index("idx_ballots_election_id", table_name="ballots")
    op.drop_index("idx_voters_fingerprint_id", table_name="voters")
    op.drop_table("audit_logs"); op.drop_table("ballots"); op.drop_table("candidates"); op.drop_table("voters"); op.drop_table("elections"); op.drop_table("admins")

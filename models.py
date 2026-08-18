from datetime import datetime, timezone
from .extensions import db

def now():
    return datetime.now(timezone.utc)

class Admin(db.Model):
    __tablename__ = "admins"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    is_active = db.Column(db.Boolean, nullable=False, default=True)
    created_at = db.Column(db.DateTime(timezone=True), default=now, nullable=False)

class Election(db.Model):
    __tablename__ = "elections"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(160), nullable=False)
    description = db.Column(db.Text)
    status = db.Column(db.String(20), nullable=False, default="draft")
    start_time = db.Column(db.DateTime(timezone=True))
    end_time = db.Column(db.DateTime(timezone=True))
    created_at = db.Column(db.DateTime(timezone=True), default=now, nullable=False)
    candidates = db.relationship("Candidate", backref="election", cascade="all, delete-orphan")
    def to_dict(self):
        return {"id":self.id,"title":self.title,"description":self.description,"status":self.status,
                "start_time":self.start_time.isoformat() if self.start_time else None,
                "end_time":self.end_time.isoformat() if self.end_time else None}

class Voter(db.Model):
    __tablename__ = "voters"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(160), nullable=False)
    voter_code = db.Column(db.String(80), unique=True, nullable=False)
    fingerprint_id = db.Column(db.Integer, unique=True)
    has_voted = db.Column(db.Boolean, nullable=False, default=False)
    created_at = db.Column(db.DateTime(timezone=True), default=now, nullable=False)
    def to_dict(self):
        return {"id":self.id,"name":self.name,"voter_code":self.voter_code,
                "fingerprint_id":self.fingerprint_id,"has_voted":self.has_voted}

class Candidate(db.Model):
    __tablename__ = "candidates"
    id = db.Column(db.Integer, primary_key=True)
    election_id = db.Column(db.Integer, db.ForeignKey("elections.id", ondelete="CASCADE"), nullable=False)
    name = db.Column(db.String(160), nullable=False)
    symbol = db.Column(db.String(80), default="★")
    created_at = db.Column(db.DateTime(timezone=True), default=now, nullable=False)
    __table_args__ = (db.UniqueConstraint("election_id","name",name="uq_candidate_election_name"),)
    def to_dict(self):
        return {"id":self.id,"election_id":self.election_id,"name":self.name,"symbol":self.symbol}

class Ballot(db.Model):
    __tablename__ = "ballots"
    id = db.Column(db.BigInteger, db.Identity(), primary_key=True)
    election_id = db.Column(db.Integer, db.ForeignKey("elections.id", ondelete="CASCADE"), nullable=False)
    candidate_id = db.Column(db.Integer, db.ForeignKey("candidates.id", ondelete="RESTRICT"), nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), default=now, nullable=False)

class AuditLog(db.Model):
    __tablename__ = "audit_logs"
    id = db.Column(db.BigInteger, db.Identity(), primary_key=True)
    admin_id = db.Column(db.Integer, db.ForeignKey("admins.id", ondelete="SET NULL"))
    action = db.Column(db.String(80), nullable=False)
    resource_type = db.Column(db.String(80))
    resource_id = db.Column(db.String(80))
    metadata = db.Column(db.JSON, nullable=False, default=dict)
    request_id = db.Column(db.String(80))
    created_at = db.Column(db.DateTime(timezone=True), default=now, nullable=False)

from datetime import datetime, timezone
from flask import Blueprint, jsonify, request
from ..common.decorators import admin_required
from ..models import Election
from ..extensions import db
from ..audit import log_action
bp = Blueprint("elections", __name__)

@bp.get("")
@admin_required
def list_elections():
    return jsonify([e.to_dict() for e in Election.query.order_by(Election.id.desc()).all()])

@bp.post("")
@admin_required
def create():
    data=request.get_json(silent=True) or {}
    title=str(data.get("title","")).strip()
    if not title: return jsonify(error="title is required"),400
    e=Election(title=title,description=str(data.get("description","")).strip() or None)
    db.session.add(e); db.session.flush()
    log_action("ELECTION_CREATED","election",e.id,{"title":e.title})
    db.session.commit()
    return jsonify(e.to_dict()),201

@bp.post("/<int:election_id>/activate")
@admin_required
def activate(election_id):
    e=Election.query.get_or_404(election_id)
    Election.query.filter(Election.id != e.id, Election.status=="active").update({"status":"closed"})
    e.status="active"; e.start_time=datetime.now(timezone.utc)
    log_action("ELECTION_ACTIVATED","election",e.id)
    db.session.commit()
    return jsonify(e.to_dict())

@bp.post("/<int:election_id>/close")
@admin_required
def close(election_id):
    e=Election.query.get_or_404(election_id)
    e.status="closed"; e.end_time=datetime.now(timezone.utc)
    log_action("ELECTION_CLOSED","election",e.id)
    db.session.commit()
    return jsonify(e.to_dict())

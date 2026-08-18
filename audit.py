from flask import request
from flask_jwt_extended import get_jwt_identity
from .extensions import db
from .models import AuditLog

def log_action(action, resource_type=None, resource_id=None, metadata=None):
    try:
        admin_id = get_jwt_identity()
        admin_id = int(admin_id) if admin_id else None
    except Exception:
        admin_id = None
    db.session.add(AuditLog(
        admin_id=admin_id, action=action, resource_type=resource_type,
        resource_id=str(resource_id) if resource_id is not None else None,
        metadata=metadata or {}, request_id=getattr(request, "request_id", None)
    ))

from sqlmodel import Session
from app.db.models import AuditLog

def log_audit(session: Session, actor_id: int, action: str, entity_type: str, entity_id: int = None, old_value: str = None, new_value: str = None):
    entry = AuditLog(actor_id=actor_id, action=action, entity_type=entity_type, entity_id=entity_id, old_value=old_value, new_value=new_value)
    session.add(entry)
    session.commit()
    session.refresh(entry)
    return entry

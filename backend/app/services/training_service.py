from fastapi import HTTPException
from sqlmodel import Session
from app.db.models import TrainingProgress, TrainingStatus
from app.services.audit_service import log_audit
from datetime import datetime

def submit_training(session: Session, tp_id: int, actor):
    tp = session.get(TrainingProgress, tp_id)
    if not tp:
        raise HTTPException(status_code=404, detail="Training progress not found")
    if tp.instructor_id != getattr(actor, 'id', None):
        raise HTTPException(status_code=403, detail="Only assigned instructor can submit training progress")
    # validate scores
    for field in ('maneuver_score', 'communication_score', 'situational_awareness_score'):
        val = getattr(tp, field)
        if val is None or not (1 <= val <= 5):
            raise HTTPException(status_code=400, detail=f"{field} must be 1-5")
    if not tp.remarks:
        raise HTTPException(status_code=400, detail="Remarks required on submission")
    old = tp.status
    tp.status = TrainingStatus.SUBMITTED
    tp.submitted_at = datetime.utcnow()
    session.add(tp)
    session.commit()
    session.refresh(tp)
    log_audit(session, getattr(actor, 'id', None) or 0, "submit_training", "training_progress", tp.id, old_value=str(old), new_value=str(tp.status))
    return tp

def approve_training(session: Session, tp_id: int, actor):
    tp = session.get(TrainingProgress, tp_id)
    if not tp:
        raise HTTPException(status_code=404, detail="Training progress not found")
    if getattr(actor, 'role', None) != 'CFI' and getattr(actor, 'role', None) != 'ADMIN':
        raise HTTPException(status_code=403, detail="Only CFI can approve training progress")
    old = tp.status
    tp.status = TrainingStatus.APPROVED
    tp.approved_by = getattr(actor, 'id', None) or 0
    tp.approved_at = datetime.utcnow()
    session.add(tp)
    session.commit()
    session.refresh(tp)
    log_audit(session, getattr(actor, 'id', None) or 0, "approve_training", "training_progress", tp.id, old_value=str(old), new_value=str(tp.status))
    return tp

def reject_training(session: Session, tp_id: int, actor, reason: str = None):
    tp = session.get(TrainingProgress, tp_id)
    if not tp:
        raise HTTPException(status_code=404, detail="Training progress not found")
    if getattr(actor, 'role', None) != 'CFI' and getattr(actor, 'role', None) != 'ADMIN':
        raise HTTPException(status_code=403, detail="Only CFI can reject training progress")
    old = tp.status
    tp.status = TrainingStatus.REJECTED
    session.add(tp)
    session.commit()
    session.refresh(tp)
    log_audit(session, getattr(actor, 'id', None) or 0, "reject_training", "training_progress", tp.id, old_value=str(old), new_value=str(tp.status))
    return tp

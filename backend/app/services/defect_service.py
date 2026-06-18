from sqlmodel import Session, select
from fastapi import HTTPException
from app.db.models import Defect, Aircraft, DefectSeverity
from app.services.audit_service import log_audit

def create_defect(session: Session, payload: dict, actor_id: int):
    cleaned_payload = dict(payload)
    cleaned_payload.setdefault('reported_by', actor_id)
    cleaned_payload.setdefault('status', 'OPEN')
    d = Defect(**cleaned_payload)
    session.add(d)
    # ground aircraft
    ac = session.get(Aircraft, d.aircraft_id)
    if not ac:
        raise HTTPException(status_code=404, detail="Aircraft not found")
    old_ac_status = ac.status
    ac.status = ac.status.GROUNDED if hasattr(ac.status, 'GROUNDED') else 'GROUNDED'
    session.add(ac)
    session.commit()
    session.refresh(d)
    session.refresh(ac)
    log_audit(session, actor_id, "create_defect", "defect", d.id, old_value=None, new_value=str(d.__dict__))
    log_audit(session, actor_id, "ground_aircraft_due_defect", "aircraft", ac.id, old_value=str(old_ac_status), new_value=str(ac.status))
    return d

def resolve_defect(session: Session, defect_id: int, actor_id: int):
    d = session.get(Defect, defect_id)
    if not d:
        raise HTTPException(status_code=404, detail="Defect not found")
    if d.status == 'RESOLVED':
        raise HTTPException(status_code=400, detail="Defect already resolved")
    old = d.status
    d.status = 'RESOLVED'
    session.add(d)
    # if no other open defects for aircraft, mark READY
    stmt = select(Defect).where(Defect.aircraft_id == d.aircraft_id, Defect.status != 'RESOLVED')
    remaining = session.exec(stmt).all()
    ac = session.get(Aircraft, d.aircraft_id)
    if ac is None:
        raise HTTPException(status_code=404, detail="Aircraft not found")
    old_ac = ac.status
    if not remaining:
        ac.status = ac.status.READY if hasattr(ac.status, 'READY') else 'READY'
        session.add(ac)
        log_audit(session, actor_id, "mark_aircraft_ready_after_defect_resolved", "aircraft", ac.id, old_value=str(old_ac), new_value=str(ac.status))
    session.commit()
    session.refresh(d)
    return d

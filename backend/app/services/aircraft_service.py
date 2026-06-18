from sqlmodel import Session
from fastapi import HTTPException
from app.db.models import Aircraft, AircraftStatus
from app.services.audit_service import log_audit

def ground_aircraft(session: Session, aircraft_id: int, actor_id: int):
    ac = session.get(Aircraft, aircraft_id)
    if not ac:
        raise HTTPException(status_code=404, detail="Aircraft not found")
    old = ac.status
    ac.status = AircraftStatus.GROUNDED
    session.add(ac)
    session.commit()
    session.refresh(ac)
    log_audit(session, actor_id, "ground_aircraft", "aircraft", ac.id, old_value=str(old), new_value=str(ac.status))
    return ac

def mark_ready(session: Session, aircraft_id: int, actor_id: int):
    ac = session.get(Aircraft, aircraft_id)
    if not ac:
        raise HTTPException(status_code=404, detail="Aircraft not found")
    old = ac.status
    ac.status = AircraftStatus.READY
    session.add(ac)
    session.commit()
    session.refresh(ac)
    log_audit(session, actor_id, "mark_aircraft_ready", "aircraft", ac.id, old_value=str(old), new_value=str(ac.status))
    return ac

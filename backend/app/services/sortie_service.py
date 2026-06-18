from fastapi import HTTPException
from sqlmodel import Session, select
from app.db.models import Sortie, SortieStatus, Aircraft, AircraftStatus
from app.services.audit_service import log_audit

ALLOWED_RELEASE_ROLES = {"DISPATCHER", "ADMIN"}

def release_sortie(session: Session, sortie_id: int, actor):
    sortie = session.get(Sortie, sortie_id)
    if not sortie:
        raise HTTPException(status_code=404, detail="Sortie not found")
    if sortie.status != SortieStatus.SCHEDULED:
        raise HTTPException(status_code=400, detail=f"Sortie must be SCHEDULED to release (current={sortie.status})")
    if actor.role not in ALLOWED_RELEASE_ROLES:
        raise HTTPException(status_code=403, detail="Insufficient role to release sortie")
    # Check aircraft readiness
    aircraft = session.get(Aircraft, sortie.aircraft_id)
    if aircraft is None:
        raise HTTPException(status_code=404, detail="Assigned aircraft not found")
    if aircraft.status != AircraftStatus.READY:
        raise HTTPException(status_code=400, detail="Aircraft not ready for release")
    # perform transition
    old = sortie.status
    sortie.status = SortieStatus.RELEASED
    session.add(sortie)
    session.commit()
    session.refresh(sortie)
    log_audit(session, getattr(actor, 'id', None) or 0, "release_sortie", "sortie", sortie.id, old_value=str(old), new_value=str(sortie.status))
    return sortie


def mark_airborne(session: Session, sortie_id: int, actor):
    sortie = session.get(Sortie, sortie_id)
    if not sortie:
        raise HTTPException(status_code=404, detail="Sortie not found")
    if sortie.status != SortieStatus.RELEASED:
        raise HTTPException(status_code=400, detail="Sortie must be RELEASED to mark AIRBORNE")
    if actor.role not in ALLOWED_RELEASE_ROLES and getattr(actor, 'role', None) != 'INSTRUCTOR' and getattr(actor, 'role', None) != 'ADMIN':
        raise HTTPException(status_code=403, detail="Insufficient role to mark airborne")
    # set aircraft status
    aircraft = session.get(Aircraft, sortie.aircraft_id)
    if not aircraft:
        raise HTTPException(status_code=404, detail="Assigned aircraft not found")
    aircraft_old = aircraft.status
    aircraft.status = AircraftStatus.AIRBORNE
    sortie_old = sortie.status
    sortie.status = SortieStatus.AIRBORNE
    session.add(aircraft)
    session.add(sortie)
    session.commit()
    session.refresh(sortie)
    log_audit(session, getattr(actor, 'id', None) or 0, "mark_airborne", "sortie", sortie.id, old_value=str(sortie_old), new_value=str(sortie.status))
    log_audit(session, getattr(actor, 'id', None) or 0, "aircraft_takeoff", "aircraft", aircraft.id, old_value=str(aircraft_old), new_value=str(aircraft.status))
    return sortie


def mark_landed(session: Session, sortie_id: int, actor):
    sortie = session.get(Sortie, sortie_id)
    if not sortie:
        raise HTTPException(status_code=404, detail="Sortie not found")
    if sortie.status != SortieStatus.AIRBORNE:
        raise HTTPException(status_code=400, detail="Sortie must be AIRBORNE to mark LANDED")
    # set aircraft status
    aircraft = session.get(Aircraft, sortie.aircraft_id)
    if not aircraft:
        raise HTTPException(status_code=404, detail="Assigned aircraft not found")
    aircraft_old = aircraft.status
    aircraft.status = AircraftStatus.LANDED
    sortie_old = sortie.status
    sortie.status = SortieStatus.LANDED
    session.add(aircraft)
    session.add(sortie)
    session.commit()
    session.refresh(sortie)
    log_audit(session, getattr(actor, 'id', None) or 0, "mark_landed", "sortie", sortie.id, old_value=str(sortie_old), new_value=str(sortie.status))
    log_audit(session, getattr(actor, 'id', None) or 0, "aircraft_landed", "aircraft", aircraft.id, old_value=str(aircraft_old), new_value=str(aircraft.status))
    return sortie


def cancel_sortie(session: Session, sortie_id: int, actor):
    sortie = session.get(Sortie, sortie_id)
    if not sortie:
        raise HTTPException(status_code=404, detail="Sortie not found")
    if getattr(actor, 'role', None) not in {"DISPATCHER", "ADMIN"}:
        raise HTTPException(status_code=403, detail="Insufficient role to cancel sortie")
    old = sortie.status
    sortie.status = SortieStatus.CANCELLED
    session.add(sortie)
    session.commit()
    session.refresh(sortie)
    log_audit(session, getattr(actor, 'id', None) or 0, "cancel_sortie", "sortie", sortie.id, old_value=str(old), new_value=str(sortie.status))
    return sortie


def close_sortie(session: Session, sortie_id: int, actor):
    sortie = session.get(Sortie, sortie_id)
    if not sortie:
        raise HTTPException(status_code=404, detail="Sortie not found")
    # can only close if status is TRAINING_APPROVED
    if sortie.status != SortieStatus.TRAINING_APPROVED:
        raise HTTPException(status_code=400, detail="Sortie must be TRAINING_APPROVED before closing")
    # set sortie closed and aircraft to READY
    aircraft = session.get(Aircraft, sortie.aircraft_id)
    if not aircraft:
        raise HTTPException(status_code=404, detail="Assigned aircraft not found")
    sortie_old = sortie.status
    aircraft_old = aircraft.status
    sortie.status = SortieStatus.CLOSED
    aircraft.status = AircraftStatus.READY
    session.add(sortie)
    session.add(aircraft)
    session.commit()
    session.refresh(sortie)
    log_audit(session, getattr(actor, 'id', None) or 0, "close_sortie", "sortie", sortie.id, old_value=str(sortie_old), new_value=str(sortie.status))
    log_audit(session, getattr(actor, 'id', None) or 0, "aircraft_ready_after_sortie_close", "aircraft", aircraft.id, old_value=str(aircraft_old), new_value=str(aircraft.status))
    return sortie

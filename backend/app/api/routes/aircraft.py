from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.core.security import get_current_user
from app.db.database import get_session
from app.services.aircraft_service import ground_aircraft, mark_ready

router = APIRouter()

@router.patch("/{aircraft_id}/ground")
def ground(aircraft_id: int, user = Depends(get_current_user), session: Session = Depends(get_session)):
    return ground_aircraft(session, aircraft_id, getattr(user, 'id', None) or 0)

@router.patch("/{aircraft_id}/ready")
def ready(aircraft_id: int, user = Depends(get_current_user), session: Session = Depends(get_session)):
    return mark_ready(session, aircraft_id, getattr(user, 'id', None) or 0)

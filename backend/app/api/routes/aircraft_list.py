from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.db.database import get_session
from app.core.security import get_current_user
from app.db.models import Aircraft

router = APIRouter()

@router.get("/")
def list_aircraft(user = Depends(get_current_user), session: Session = Depends(get_session)):
    # all roles can view aircraft but data filtered for cadet
    if getattr(user,'role',None) == 'CADET':
        stmt = select(Aircraft).where(Aircraft.base_id == getattr(user,'base_id', None))
    else:
        stmt = select(Aircraft)
    rows = session.exec(stmt).all()
    return rows

@router.get("/{aircraft_id}")
def get_aircraft(aircraft_id: int, user = Depends(get_current_user), session: Session = Depends(get_session)):
    ac = session.get(Aircraft, aircraft_id)
    if not ac:
        raise HTTPException(status_code=404, detail="Aircraft not found")
    return ac

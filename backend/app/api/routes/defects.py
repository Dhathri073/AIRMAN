from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.core.security import get_current_user
from app.db.database import get_session
from app.services.defect_service import create_defect, resolve_defect
from app.db.models import Defect

router = APIRouter()

@router.post("/")
def create(d: dict, user = Depends(get_current_user), session: Session = Depends(get_session)):
    return create_defect(session, d, getattr(user, 'id', None) or 0)

@router.get("/")
def list_defects(session: Session = Depends(get_session)):
    stmt = select(Defect)
    rows = session.exec(stmt).all()
    return rows

@router.get("/{defect_id}")
def get_defect(defect_id: int, session: Session = Depends(get_session)):
    d = session.get(Defect, defect_id)
    if not d:
        raise HTTPException(status_code=404, detail="Defect not found")
    return d

@router.patch("/{defect_id}/resolve")
def resolve(defect_id: int, user = Depends(get_current_user), session: Session = Depends(get_session)):
    return resolve_defect(session, defect_id, getattr(user, 'id', None) or 0)

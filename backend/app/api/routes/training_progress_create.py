from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from app.core.security import get_current_user
from app.db.database import get_session
from app.db.models import TrainingProgress

router = APIRouter()

@router.post("/")
def create_tp(payload: dict, user = Depends(get_current_user), session: Session = Depends(get_session)):
    # Only instructor creates training progress
    if getattr(user,'role',None) != 'INSTRUCTOR' and getattr(user,'role',None) != 'ADMIN':
        raise HTTPException(status_code=403, detail="Only instructor can create training progress")
    tp = TrainingProgress(**payload)
    session.add(tp)
    session.commit()
    session.refresh(tp)
    return tp

@router.get("/{sortie_id}")
def get_by_sortie(sortie_id: int, user = Depends(get_current_user), session: Session = Depends(get_session)):
    tp = session.exec(session.query(TrainingProgress).filter(TrainingProgress.sortie_id==sortie_id)).all()
    return tp

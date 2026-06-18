from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.core.security import get_current_user
from app.db.database import get_session
from app.services.training_service import submit_training, approve_training, reject_training

router = APIRouter()

@router.patch("/{tp_id}/submit")
def submit(tp_id: int, user = Depends(get_current_user), session: Session = Depends(get_session)):
    return submit_training(session, tp_id, user)

@router.patch("/{tp_id}/approve")
def approve(tp_id: int, user = Depends(get_current_user), session: Session = Depends(get_session)):
    return approve_training(session, tp_id, user)

@router.patch("/{tp_id}/reject")
def reject(tp_id: int, user = Depends(get_current_user), session: Session = Depends(get_session)):
    return reject_training(session, tp_id, user)

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from typing import List
from app.db.database import get_session
from app.schemas.sortie import SortieCreate, SortieRead
from app.db.models import Sortie
from app.core.security import get_current_user
from app.services.sortie_service import release_sortie
from app.services.sortie_service import mark_airborne, mark_landed, cancel_sortie, close_sortie

router = APIRouter()

@router.post("/", response_model=SortieRead)
def create_sortie(payload: SortieCreate, session: Session = Depends(get_session)):
    s = Sortie(**payload.dict())
    session.add(s)
    session.commit()
    session.refresh(s)
    return s

@router.get("/", response_model=List[SortieRead])
def list_sorties(session: Session = Depends(get_session)):
    stmt = select(Sortie)
    return session.exec(stmt).all()

@router.get("/{sortie_id}", response_model=SortieRead)
def get_sortie(sortie_id: int, session: Session = Depends(get_session)):
    sortie = session.get(Sortie, sortie_id)
    if not sortie:
        raise HTTPException(status_code=404, detail="Sortie not found")
    return sortie

@router.patch("/{sortie_id}/release", response_model=SortieRead)
def release(sortie_id: int, user = Depends(get_current_user), session: Session = Depends(get_session)):
    return release_sortie(session, sortie_id, user)

@router.patch("/{sortie_id}/airborne", response_model=SortieRead)
def airborne(sortie_id: int, user = Depends(get_current_user), session: Session = Depends(get_session)):
    return mark_airborne(session, sortie_id, user)

@router.patch("/{sortie_id}/landed", response_model=SortieRead)
def landed(sortie_id: int, user = Depends(get_current_user), session: Session = Depends(get_session)):
    return mark_landed(session, sortie_id, user)

@router.patch("/{sortie_id}/cancel", response_model=SortieRead)
def cancel(sortie_id: int, user = Depends(get_current_user), session: Session = Depends(get_session)):
    return cancel_sortie(session, sortie_id, user)

@router.patch("/{sortie_id}/close", response_model=SortieRead)
def close(sortie_id: int, user = Depends(get_current_user), session: Session = Depends(get_session)):
    return close_sortie(session, sortie_id, user)

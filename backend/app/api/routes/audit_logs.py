from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from app.core.security import get_current_user
from app.db.database import get_session
from app.db.models import AuditLog

router = APIRouter()

@router.get("/")
def list_logs(session: Session = Depends(get_session)):
    stmt = select(AuditLog)
    rows = session.exec(stmt).all()
    return rows

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.core.security import get_current_user
from app.db.database import get_session
from app.db.models import User as UserModel

router = APIRouter()

@router.get("/")
def list_users(user = Depends(get_current_user), session: Session = Depends(get_session)):
    # RBAC: only ADMIN can list all users
    if getattr(user, 'role', None) not in {"ADMIN"}:
        raise HTTPException(status_code=403, detail="Insufficient role to list users")
    stmt = select(UserModel)
    rows = session.exec(stmt).all()
    return rows

@router.get("/{user_id}")
def get_user(user_id: int, user = Depends(get_current_user), session: Session = Depends(get_session)):
    # allow admin or the user themselves
    target = session.get(UserModel, user_id)
    if not target:
        raise HTTPException(status_code=404, detail="User not found")
    if getattr(user, 'role', None) != 'ADMIN' and getattr(user, 'email', None) != target.email:
        raise HTTPException(status_code=403, detail="Insufficient role to view user")
    return target

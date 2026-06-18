from fastapi import Header, HTTPException, Depends
from typing import Optional
from app.db.models import User

# Mock auth: caller passes X-User-Email and X-User-Role headers
async def get_current_user(x_user_email: Optional[str] = Header(None), x_user_role: Optional[str] = Header(None)) -> User:
    if not x_user_email or not x_user_role:
        raise HTTPException(status_code=401, detail="Missing mock auth headers")
    # Return a lightweight User-like object (not persisted) for RBAC checks
    return User(id=0, full_name=x_user_email.split("@")[0], email=x_user_email, role=x_user_role, base_id=None)

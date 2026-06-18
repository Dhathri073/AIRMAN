from fastapi import APIRouter
from app.schemas.user import UserLogin, UserRead

router = APIRouter()

@router.post("/login")
def login(payload: UserLogin):
    # Mock login: echo back user info; real tokens omitted
    return {"email": payload.email, "role": payload.role}

@router.get("/me")
def me():
    # In real app, use dependency to get current user
    return {"msg": "Use header-based mock auth: X-User-Email, X-User-Role"}

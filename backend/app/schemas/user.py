from typing import Optional
from pydantic import BaseModel
from datetime import datetime
from app.db.models import Role

class UserCreate(BaseModel):
    full_name: str
    email: str
    role: Role
    base_id: Optional[int]

class UserRead(BaseModel):
    id: int
    full_name: str
    email: str
    role: Role
    base_id: Optional[int]
    created_at: Optional[datetime]

class UserLogin(BaseModel):
    email: str
    role: Role

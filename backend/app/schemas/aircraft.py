from typing import Optional
from pydantic import BaseModel
from datetime import datetime
from app.db.models import AircraftStatus

class AircraftCreate(BaseModel):
    registration: str
    aircraft_type: str
    base_id: Optional[int]
    tbo_remaining_hours: Optional[float]

class AircraftRead(BaseModel):
    id: int
    registration: str
    aircraft_type: str
    base_id: Optional[int]
    status: AircraftStatus
    tbo_remaining_hours: Optional[float]
    created_at: datetime

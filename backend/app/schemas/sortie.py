from typing import Optional
from pydantic import BaseModel
from datetime import datetime
from app.db.models import SortieStatus

class SortieCreate(BaseModel):
    sortie_number: str
    cadet_id: int
    instructor_id: int
    aircraft_id: int
    base_id: int
    lesson_type: str
    scheduled_start: Optional[datetime]
    scheduled_end: Optional[datetime]

class SortieRead(BaseModel):
    id: int
    sortie_number: str
    cadet_id: int
    instructor_id: int
    aircraft_id: int
    base_id: int
    lesson_type: str
    scheduled_start: Optional[datetime]
    scheduled_end: Optional[datetime]
    actual_start: Optional[datetime]
    actual_end: Optional[datetime]
    status: SortieStatus
    delay_minutes: Optional[int]
    created_at: datetime
    updated_at: Optional[datetime]

from typing import Optional
from pydantic import BaseModel
from datetime import datetime
from app.db.models import TrainingStatus

class TrainingProgressCreate(BaseModel):
    sortie_id: int
    cadet_id: int
    instructor_id: int
    lesson_type: str
    maneuver_score: Optional[int]
    communication_score: Optional[int]
    situational_awareness_score: Optional[int]
    remarks: Optional[str]

class TrainingProgressRead(BaseModel):
    id: int
    sortie_id: int
    cadet_id: int
    instructor_id: int
    lesson_type: str
    maneuver_score: Optional[int]
    communication_score: Optional[int]
    situational_awareness_score: Optional[int]
    remarks: Optional[str]
    status: TrainingStatus
    submitted_at: Optional[datetime]
    approved_by: Optional[int]
    approved_at: Optional[datetime]

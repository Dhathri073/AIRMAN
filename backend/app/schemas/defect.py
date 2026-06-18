from typing import Optional
from pydantic import BaseModel
from datetime import datetime
from app.db.models import DefectSeverity

class DefectCreate(BaseModel):
    aircraft_id: int
    sortie_id: Optional[int]
    reported_by: int
    severity: DefectSeverity
    description: str

class DefectRead(BaseModel):
    id: int
    aircraft_id: int
    sortie_id: Optional[int]
    reported_by: int
    severity: DefectSeverity
    description: str
    status: str
    created_at: datetime

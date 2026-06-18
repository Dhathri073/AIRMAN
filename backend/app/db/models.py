from typing import Optional
from datetime import datetime
from enum import Enum
from sqlmodel import SQLModel, Field, Relationship

class Role(str, Enum):
    ADMIN = "ADMIN"
    DISPATCHER = "DISPATCHER"
    INSTRUCTOR = "INSTRUCTOR"
    CFI = "CFI"
    CADET = "CADET"
    MAINTENANCE_OFFICER = "MAINTENANCE_OFFICER"

class AircraftStatus(str, Enum):
    READY = "READY"
    SCHEDULED = "SCHEDULED"
    AIRBORNE = "AIRBORNE"
    LANDED = "LANDED"
    GROUNDED = "GROUNDED"
    MAINTENANCE = "MAINTENANCE"

class SortieStatus(str, Enum):
    SCHEDULED = "SCHEDULED"
    RELEASED = "RELEASED"
    AIRBORNE = "AIRBORNE"
    LANDED = "LANDED"
    TRAINING_SUBMITTED = "TRAINING_SUBMITTED"
    TRAINING_APPROVED = "TRAINING_APPROVED"
    CLOSED = "CLOSED"
    CANCELLED = "CANCELLED"
    AIRCRAFT_GROUNDED = "AIRCRAFT_GROUNDED"
    RECOVERY_REQUIRED = "RECOVERY_REQUIRED"

class TrainingStatus(str, Enum):
    DRAFT = "DRAFT"
    SUBMITTED = "SUBMITTED"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"

class DefectSeverity(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

class Base(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    code: str
    location: Optional[str]
    created_at: datetime = Field(default_factory=datetime.utcnow)

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    full_name: str
    email: str
    role: Role
    base_id: Optional[int]
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Aircraft(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    registration: str
    aircraft_type: str
    base_id: Optional[int]
    status: AircraftStatus = Field(default=AircraftStatus.READY)
    tbo_remaining_hours: Optional[float]
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Sortie(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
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
    status: SortieStatus = Field(default=SortieStatus.SCHEDULED)
    delay_minutes: Optional[int]
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None

class TrainingProgress(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    sortie_id: int
    cadet_id: int
    instructor_id: int
    lesson_type: str
    maneuver_score: Optional[int]
    communication_score: Optional[int]
    situational_awareness_score: Optional[int]
    remarks: Optional[str]
    status: TrainingStatus = Field(default=TrainingStatus.DRAFT)
    submitted_at: Optional[datetime]
    approved_by: Optional[int]
    approved_at: Optional[datetime]

class Defect(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    aircraft_id: int
    sortie_id: Optional[int]
    reported_by: int
    severity: DefectSeverity
    description: str
    status: str = "OPEN"
    created_at: datetime = Field(default_factory=datetime.utcnow)

class AuditLog(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    actor_id: Optional[int]
    action: str
    entity_type: str
    entity_id: Optional[int]
    old_value: Optional[str]
    new_value: Optional[str]
    created_at: datetime = Field(default_factory=datetime.utcnow)

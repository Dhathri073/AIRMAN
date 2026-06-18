from typing import Optional
from pydantic import BaseModel
from datetime import datetime

class AuditLogRead(BaseModel):
    id: int
    actor_id: Optional[int]
    action: str
    entity_type: str
    entity_id: Optional[int]
    old_value: Optional[str]
    new_value: Optional[str]
    created_at: datetime

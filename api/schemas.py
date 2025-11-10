from datetime import datetime

from pydantic import BaseModel, Field

from db.models import IncidentSource, IncidentStatus


class IncidentCreate(BaseModel):
    description: str = Field(..., min_length=1)
    source: IncidentSource
    status: IncidentStatus = IncidentStatus.OPEN


class IncidentUpdateStatus(BaseModel):
    status: IncidentStatus


class IncidentOut(BaseModel):
    id: int
    description: str
    status: IncidentStatus
    source: IncidentSource
    created_at: datetime

    model_config = dict(from_attributes=True)

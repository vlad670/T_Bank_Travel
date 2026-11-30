from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class PlanItemCreate(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = None
    day_number: int = Field(ge=1, default=1)
    scheduled_at: datetime | None = None


class PlanItemOut(PlanItemCreate):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    trip_id: UUID

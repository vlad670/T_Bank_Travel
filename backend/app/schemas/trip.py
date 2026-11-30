from datetime import date, datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class TripCreate(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    currency: str = Field(default="RUB", max_length=8)
    start_date: date | None = None
    end_date: date | None = None


class TripOut(TripCreate):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    invite_code: str
    created_at: datetime

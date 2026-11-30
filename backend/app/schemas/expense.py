from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ExpenseSplitIn(BaseModel):
    user_id: UUID
    amount: float = Field(gt=0)


class ExpenseCreate(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    amount: float = Field(gt=0)
    currency: str = Field(default="RUB", max_length=8)
    paid_by_id: UUID
    receipt_url: str | None = None
    splits: list[ExpenseSplitIn] = Field(min_length=1)


class ExpenseOut(ExpenseCreate):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    trip_id: UUID
    status: str
    created_at: datetime


class DisputeCreate(BaseModel):
    reason: str = Field(min_length=3, max_length=1000)


class DisputeOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    expense_id: UUID
    opened_by_id: UUID
    reason: str
    status: str
    created_at: datetime
    resolved_at: datetime | None = None

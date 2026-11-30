from uuid import UUID

from pydantic import BaseModel


class BalanceOut(BaseModel):
    user_id: UUID
    net_amount: float


class TransferSuggestion(BaseModel):
    from_user_id: UUID
    to_user_id: UUID
    amount: float

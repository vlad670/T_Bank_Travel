from uuid import UUID

from fastapi import APIRouter

from app.api.expenses import _EXPENSES
from app.schemas.finance import BalanceOut, TransferSuggestion
from app.services.debts import ExpenseEntry, compute_net_balances, minimize_transfers

router = APIRouter()


@router.get("/trips/{trip_id}/finances/balances", response_model=list[BalanceOut])
async def get_balances(trip_id: UUID) -> list[BalanceOut]:
    entries = [
        ExpenseEntry(
            paid_by_id=exp.paid_by_id,
            splits=[(s.user_id, s.amount) for s in exp.splits],
        )
        for exp in _EXPENSES.values()
        if exp.trip_id == trip_id
    ]
    balances = compute_net_balances(entries)
    return [BalanceOut(user_id=uid, net_amount=amt) for uid, amt in balances.items()]


@router.get("/trips/{trip_id}/finances/settlements", response_model=list[TransferSuggestion])
async def get_settlements(trip_id: UUID) -> list[TransferSuggestion]:
    entries = [
        ExpenseEntry(
            paid_by_id=exp.paid_by_id,
            splits=[(s.user_id, s.amount) for s in exp.splits],
        )
        for exp in _EXPENSES.values()
        if exp.trip_id == trip_id
    ]
    balances = compute_net_balances(entries)
    settlements = minimize_transfers(balances)
    return [
        TransferSuggestion(
            from_user_id=s.from_user_id,
            to_user_id=s.to_user_id,
            amount=s.amount,
        )
        for s in settlements
    ]

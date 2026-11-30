from datetime import UTC, datetime
from uuid import UUID, uuid4

from fastapi import APIRouter, HTTPException, status

from app.schemas.expense import DisputeCreate, DisputeOut, ExpenseCreate, ExpenseOut
from app.services.disputes import DisputeError, open_dispute

router = APIRouter()

_EXPENSES: dict[UUID, ExpenseOut] = {}


@router.get("/trips/{trip_id}/expenses", response_model=list[ExpenseOut])
async def list_expenses(trip_id: UUID) -> list[ExpenseOut]:
    return [exp for exp in _EXPENSES.values() if exp.trip_id == trip_id]


@router.post(
    "/trips/{trip_id}/expenses",
    response_model=ExpenseOut,
    status_code=status.HTTP_201_CREATED,
)
async def create_expense(trip_id: UUID, payload: ExpenseCreate) -> ExpenseOut:
    expense = ExpenseOut(
        id=uuid4(),
        trip_id=trip_id,
        status="active",
        created_at=datetime.now(UTC),
        **payload.model_dump(),
    )
    _EXPENSES[expense.id] = expense
    return expense


@router.post(
    "/expenses/{expense_id}/disputes",
    response_model=DisputeOut,
    status_code=status.HTTP_201_CREATED,
)
async def create_dispute(expense_id: UUID, payload: DisputeCreate) -> DisputeOut:
    expense = _EXPENSES.get(expense_id)
    if expense is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found")
    try:
        record = open_dispute(
            expense_id=expense_id,
            opened_by_id=expense.paid_by_id,
            reason=payload.reason,
        )
    except DisputeError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc

    expense.status = "disputed"
    return DisputeOut(
        id=record.id,
        expense_id=record.expense_id,
        opened_by_id=record.opened_by_id,
        reason=record.reason,
        status=record.status.value,
        created_at=record.created_at,
        resolved_at=record.resolved_at,
    )

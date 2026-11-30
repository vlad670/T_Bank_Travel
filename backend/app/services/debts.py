from collections import defaultdict
from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class ExpenseEntry:
    paid_by_id: UUID
    splits: list[tuple[UUID, float]]


@dataclass(frozen=True)
class Settlement:
    from_user_id: UUID
    to_user_id: UUID
    amount: float


def compute_net_balances(expenses: list[ExpenseEntry]) -> dict[UUID, float]:
    """Compute net balance per user: positive means owed money, negative means owes money."""
    balances: dict[UUID, float] = defaultdict(float)
    for expense in expenses:
        total_split = sum(amount for _, amount in expense.splits)
        balances[expense.paid_by_id] += total_split
        for user_id, amount in expense.splits:
            balances[user_id] -= amount
    return {uid: round(amount, 2) for uid, amount in balances.items() if abs(amount) > 0.005}


def minimize_transfers(balances: dict[UUID, float]) -> list[Settlement]:
    """Greedy algorithm to minimize number of transfers needed to settle all debts."""
    creditors = sorted(
        [(uid, amt) for uid, amt in balances.items() if amt > 0.005],
        key=lambda x: x[1],
        reverse=True,
    )
    debtors = sorted(
        [(uid, -amt) for uid, amt in balances.items() if amt < -0.005],
        key=lambda x: x[1],
        reverse=True,
    )

    settlements: list[Settlement] = []
    i, j = 0, 0
    while i < len(debtors) and j < len(creditors):
        debtor_id, debt = debtors[i]
        creditor_id, credit = creditors[j]
        transfer = round(min(debt, credit), 2)

        if transfer > 0:
            settlements.append(
                Settlement(from_user_id=debtor_id, to_user_id=creditor_id, amount=transfer)
            )

        debt = round(debt - transfer, 2)
        credit = round(credit - transfer, 2)
        debtors[i] = (debtor_id, debt)
        creditors[j] = (creditor_id, credit)

        if debt <= 0.005:
            i += 1
        if credit <= 0.005:
            j += 1

    return settlements

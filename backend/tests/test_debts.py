from uuid import uuid4

from app.services.debts import ExpenseEntry, compute_net_balances, minimize_transfers


def test_minimize_transfers_simple_split() -> None:
    alice, bob, carol = uuid4(), uuid4(), uuid4()
    expenses = [
        ExpenseEntry(
            paid_by_id=alice,
            splits=[(alice, 100.0), (bob, 100.0), (carol, 100.0)],
        )
    ]

    balances = compute_net_balances(expenses)
    assert balances[alice] == 200.0
    assert balances[bob] == -100.0
    assert balances[carol] == -100.0

    settlements = minimize_transfers(balances)
    assert len(settlements) == 2
    assert sum(s.amount for s in settlements) == 200.0
    assert all(s.to_user_id == alice for s in settlements)


def test_minimize_transfers_cancels_mutual_debts() -> None:
    alice, bob = uuid4(), uuid4()
    expenses = [
        ExpenseEntry(paid_by_id=alice, splits=[(alice, 50.0), (bob, 50.0)]),
        ExpenseEntry(paid_by_id=bob, splits=[(alice, 50.0), (bob, 50.0)]),
    ]

    balances = compute_net_balances(expenses)
    assert balances == {}
    assert minimize_transfers(balances) == []

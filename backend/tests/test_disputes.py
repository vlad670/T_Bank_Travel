from uuid import uuid4

import pytest

from app.services.disputes import DisputeError, DisputeStatus, open_dispute, resolve_dispute


def test_open_and_resolve_dispute() -> None:
    dispute = open_dispute(
        expense_id=uuid4(),
        opened_by_id=uuid4(),
        reason="Я не участвовал в оплате такси",
    )
    assert dispute.status == DisputeStatus.OPEN

    resolved = resolve_dispute(dispute, accept=True)
    assert resolved.status == DisputeStatus.ACCEPTED
    assert resolved.resolved_at is not None

    with pytest.raises(DisputeError):
        resolve_dispute(resolved, accept=False)


def test_open_dispute_rejects_short_reason() -> None:
    with pytest.raises(DisputeError):
        open_dispute(expense_id=uuid4(), opened_by_id=uuid4(), reason="  ")

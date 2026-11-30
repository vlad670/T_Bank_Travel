from dataclasses import dataclass, field
from datetime import UTC, datetime
from enum import StrEnum
from uuid import UUID, uuid4


class DisputeStatus(StrEnum):
    OPEN = "open"
    ACCEPTED = "accepted"
    REJECTED = "rejected"


@dataclass
class DisputeRecord:
    expense_id: UUID
    opened_by_id: UUID
    reason: str
    id: UUID = field(default_factory=uuid4)
    status: DisputeStatus = DisputeStatus.OPEN
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    resolved_at: datetime | None = None


class DisputeError(ValueError):
    """Raised when an invalid dispute transition is attempted."""


def open_dispute(expense_id: UUID, opened_by_id: UUID, reason: str) -> DisputeRecord:
    cleaned = reason.strip()
    if len(cleaned) < 3:
        raise DisputeError("Dispute reason must be at least 3 characters long")
    return DisputeRecord(expense_id=expense_id, opened_by_id=opened_by_id, reason=cleaned)


def resolve_dispute(dispute: DisputeRecord, accept: bool) -> DisputeRecord:
    if dispute.status != DisputeStatus.OPEN:
        raise DisputeError(f"Dispute {dispute.id} is already {dispute.status}")
    dispute.status = DisputeStatus.ACCEPTED if accept else DisputeStatus.REJECTED
    dispute.resolved_at = datetime.now(UTC)
    return dispute

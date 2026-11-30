import secrets
from datetime import UTC, datetime
from uuid import UUID, uuid4

from fastapi import APIRouter, status

from app.schemas.trip import TripCreate, TripOut

router = APIRouter()

# In-memory placeholder store until DB repository layer is wired
_TRIPS: dict[UUID, TripOut] = {}


@router.get("", response_model=list[TripOut])
async def list_trips() -> list[TripOut]:
    return list(_TRIPS.values())


@router.post("", response_model=TripOut, status_code=status.HTTP_201_CREATED)
async def create_trip(payload: TripCreate) -> TripOut:
    trip = TripOut(
        id=uuid4(),
        invite_code=secrets.token_hex(4).upper(),
        created_at=datetime.now(UTC),
        **payload.model_dump(),
    )
    _TRIPS[trip.id] = trip
    return trip

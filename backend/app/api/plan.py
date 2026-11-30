from uuid import UUID, uuid4

from fastapi import APIRouter, status

from app.schemas.plan import PlanItemCreate, PlanItemOut

router = APIRouter()

_PLAN_ITEMS: dict[UUID, PlanItemOut] = {}


@router.get("/trips/{trip_id}/plan", response_model=list[PlanItemOut])
async def list_plan_items(trip_id: UUID) -> list[PlanItemOut]:
    return [item for item in _PLAN_ITEMS.values() if item.trip_id == trip_id]


@router.post(
    "/trips/{trip_id}/plan",
    response_model=PlanItemOut,
    status_code=status.HTTP_201_CREATED,
)
async def create_plan_item(trip_id: UUID, payload: PlanItemCreate) -> PlanItemOut:
    item = PlanItemOut(id=uuid4(), trip_id=trip_id, **payload.model_dump())
    _PLAN_ITEMS[item.id] = item
    return item

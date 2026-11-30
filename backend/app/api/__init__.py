from fastapi import APIRouter

from app.api import expenses, finances, plan, trips, ws

api_router = APIRouter()
api_router.include_router(trips.router, prefix="/trips", tags=["trips"])
api_router.include_router(expenses.router, tags=["expenses"])
api_router.include_router(finances.router, tags=["finances"])
api_router.include_router(plan.router, tags=["plan"])
api_router.include_router(ws.router, tags=["ws"])

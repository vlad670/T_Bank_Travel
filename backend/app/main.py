from fastapi import FastAPI

from app.api import api_router
from app.core.config import settings
from app.core.idempotency import IdempotencyMiddleware


def create_app() -> FastAPI:
    app = FastAPI(title=settings.APP_NAME, version="0.1.0")
    app.add_middleware(IdempotencyMiddleware)
    app.include_router(api_router, prefix=settings.API_V1_PREFIX)

    @app.get("/health", tags=["health"])
    async def health_check() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()

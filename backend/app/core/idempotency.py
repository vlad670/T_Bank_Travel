from collections.abc import Awaitable, Callable
from dataclasses import dataclass

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp

IDEMPOTENT_METHODS = {"POST", "PUT", "PATCH"}


@dataclass
class CachedResponse:
    status_code: int
    body: bytes
    media_type: str | None
    headers: dict[str, str]


class IdempotencyStore:
    """In-memory store for idempotency keys; swap with Redis/PostgreSQL in production."""

    def __init__(self) -> None:
        self._store: dict[str, CachedResponse] = {}

    def get(self, key: str) -> CachedResponse | None:
        return self._store.get(key)

    def set(self, key: str, value: CachedResponse) -> None:
        self._store[key] = value


class IdempotencyMiddleware(BaseHTTPMiddleware):
    """Caches responses for mutating requests carrying an Idempotency-Key header."""

    def __init__(self, app: ASGIApp, store: IdempotencyStore | None = None) -> None:
        super().__init__(app)
        self.store = store or IdempotencyStore()

    async def dispatch(
        self, request: Request, call_next: Callable[[Request], Awaitable[Response]]
    ) -> Response:
        if request.method not in IDEMPOTENT_METHODS:
            return await call_next(request)

        idem_key = request.headers.get("Idempotency-Key")
        if not idem_key:
            return await call_next(request)

        cache_key = f"{request.method}:{request.url.path}:{idem_key}"
        cached = self.store.get(cache_key)
        if cached is not None:
            return Response(
                content=cached.body,
                status_code=cached.status_code,
                media_type=cached.media_type,
                headers={**cached.headers, "X-Idempotency-Replayed": "true"},
            )

        response = await call_next(request)
        body = b""
        async for chunk in response.body_iterator:
            body += chunk

        if 200 <= response.status_code < 500:
            headers = {
                k: v for k, v in response.headers.items() if k.lower() != "content-length"
            }
            self.store.set(
                cache_key,
                CachedResponse(
                    status_code=response.status_code,
                    body=body,
                    media_type=response.media_type,
                    headers=headers,
                ),
            )

        return Response(
            content=body,
            status_code=response.status_code,
            media_type=response.media_type,
            headers=dict(response.headers),
        )

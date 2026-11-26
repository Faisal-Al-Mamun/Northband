from collections import defaultdict, deque
from time import monotonic

from fastapi import HTTPException, Request, status

_hits: dict[str, deque[float]] = defaultdict(deque)


def client_ip(request: Request) -> str:
    if request.client and request.client.host:
        return request.client.host
    return "unknown"


def enforce_rate_limit(key: str, *, limit: int, window_seconds: int) -> None:
    """In-process sliding window. Used when Redis is down and in unit tests."""
    now = monotonic()
    bucket = _hits[key]
    cutoff = now - window_seconds
    while bucket and bucket[0] < cutoff:
        bucket.popleft()
    if len(bucket) >= limit:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Too many attempts. Wait a few minutes and try again.",
        )
    bucket.append(now)


async def enforce_rate_limit_async(key: str, *, limit: int, window_seconds: int) -> None:
    try:
        from app.agents.events import get_redis

        redis = await get_redis()
        redis_key = f"northband:rl:{key}"
        count = await redis.incr(redis_key)
        if count == 1:
            await redis.expire(redis_key, window_seconds)
        if int(count) > limit:
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Too many attempts. Wait a few minutes and try again.",
            )
        return
    except HTTPException:
        raise
    except Exception:
        enforce_rate_limit(key, limit=limit, window_seconds=window_seconds)


async def limit_auth(request: Request) -> None:
    await enforce_rate_limit_async(f"auth:{client_ip(request)}", limit=8, window_seconds=300)


async def limit_evaluations(request: Request) -> None:
    await enforce_rate_limit_async(f"eval:{client_ip(request)}", limit=20, window_seconds=600)

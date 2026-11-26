import pytest
from fastapi import HTTPException

from app.security.rate_limit import enforce_rate_limit


def test_memory_rate_limit_allows_then_blocks() -> None:
    key = "test:memory-window"
    for _ in range(3):
        enforce_rate_limit(key, limit=3, window_seconds=60)
    with pytest.raises(HTTPException) as err:
        enforce_rate_limit(key, limit=3, window_seconds=60)
    assert err.value.status_code == 429

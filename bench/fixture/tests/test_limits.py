from shrinkly.paginate import paginate
from shrinkly.rate_limit import RateLimiter


def test_rate_limiter_blocks_after_the_limit():
    rl = RateLimiter(2, 1)
    assert rl.allow("ip", 0)
    assert rl.allow("ip", 0.01)
    assert not rl.allow("ip", 0.02)


def test_paginate_splits_items():
    assert paginate([1, 2, 3, 4, 5], 1, 2) == {"items": [1, 2], "page": 1, "total_pages": 3}

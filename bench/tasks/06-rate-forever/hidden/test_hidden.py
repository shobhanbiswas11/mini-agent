from shrinkly.rate_limit import RateLimiter

def test_the_limit_resets_in_the_next_window():
    rl = RateLimiter(2, 1)
    assert rl.allow("ip", 0)
    assert rl.allow("ip", 0.1)
    assert not rl.allow("ip", 0.2)
    assert rl.allow("ip", 1.0)
    assert rl.allow("other", 0.2)

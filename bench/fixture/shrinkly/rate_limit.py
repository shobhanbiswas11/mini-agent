# Fixed-window rate limiter: at most `limit` requests per key per window.
class RateLimiter:
    def __init__(self, limit: int, window_seconds: float):
        self.limit = limit
        self.window_seconds = window_seconds
        self.windows: dict[str, list] = {}  # key -> [window start, count]

    def allow(self, key: str, now: float) -> bool:
        w = self.windows.get(key)
        if w is None or now - w[0] >= self.window_seconds:
            self.windows[key] = [now, 1]
            return True
        if w[1] >= self.limit:
            return False
        w[1] += 1
        return True

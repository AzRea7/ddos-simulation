# src/server/rate_limiter.py

import time
from collections import defaultdict, deque
from typing import Deque, Dict


class RateLimiter:
    """
    Simple per-IP sliding window rate limiter.

    - max_requests: how many requests are allowed
    - window_seconds: in this many seconds
    """

    def __init__(self, max_requests: int, window_seconds: float) -> None:
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        # ip -> deque of timestamps
        self._requests: Dict[str, Deque[float]] = defaultdict(deque)

    def is_allowed(self, ip: str) -> bool:
        """
        Returns True if this request is allowed for the given IP,
        False if the IP has exceeded the rate limit.
        """
        now = time.time()
        window_start = now - self.window_seconds

        timestamps = self._requests[ip]

        # Drop timestamps that are outside the current window
        while timestamps and timestamps[0] < window_start:
            timestamps.popleft()

        if len(timestamps) >= self.max_requests:
            # Too many requests in this window
            return False

        # Record this request
        timestamps.append(now)
        return True


# Global instance used by the Flask app
rate_limiter = RateLimiter(
    max_requests=20,     # max 20 requests
    window_seconds=1.0,  # per 1 second per IP
)

"""
Simple rate limiting to prevent abuse
"""
from datetime import datetime, timedelta
from collections import defaultdict
from typing import Dict, Tuple
import hashlib


class RateLimiter:
    """Simple in-memory rate limiter"""

    def __init__(
        self,
        requests_per_minute: int = 10,
        requests_per_hour: int = 100
    ):
        """
        Initialize rate limiter

        Args:
            requests_per_minute: Maximum requests per minute per IP
            requests_per_hour: Maximum requests per hour per IP
        """
        self.requests_per_minute = requests_per_minute
        self.requests_per_hour = requests_per_hour

        # Store timestamps of requests per IP
        self.minute_requests: Dict[str, list] = defaultdict(list)
        self.hour_requests: Dict[str, list] = defaultdict(list)

    def _get_client_key(self, ip_address: str, user_agent: str = "") -> str:
        """Generate unique key for client"""
        content = f"{ip_address}|{user_agent}"
        return hashlib.sha256(content.encode()).hexdigest()

    def _cleanup_old_requests(self, client_key: str) -> None:
        """Remove old request timestamps"""
        now = datetime.now()

        # Clean minute window
        minute_ago = now - timedelta(minutes=1)
        self.minute_requests[client_key] = [
            ts for ts in self.minute_requests[client_key]
            if ts > minute_ago
        ]

        # Clean hour window
        hour_ago = now - timedelta(hours=1)
        self.hour_requests[client_key] = [
            ts for ts in self.hour_requests[client_key]
            if ts > hour_ago
        ]

    def check_rate_limit(
        self,
        ip_address: str,
        user_agent: str = ""
    ) -> Tuple[bool, str, int]:
        """
        Check if request is within rate limits

        Args:
            ip_address: Client IP address
            user_agent: Client user agent

        Returns:
            Tuple of (allowed, message, retry_after_seconds)
        """
        client_key = self._get_client_key(ip_address, user_agent)
        self._cleanup_old_requests(client_key)

        now = datetime.now()

        # Check minute limit
        minute_count = len(self.minute_requests[client_key])
        if minute_count >= self.requests_per_minute:
            return (
                False,
                f"Rate limit exceeded: {self.requests_per_minute} requests per minute",
                60
            )

        # Check hour limit
        hour_count = len(self.hour_requests[client_key])
        if hour_count >= self.requests_per_hour:
            return (
                False,
                f"Rate limit exceeded: {self.requests_per_hour} requests per hour",
                3600
            )

        # Add current request
        self.minute_requests[client_key].append(now)
        self.hour_requests[client_key].append(now)

        return (True, "OK", 0)

    def get_remaining(
        self,
        ip_address: str,
        user_agent: str = ""
    ) -> Dict[str, int]:
        """
        Get remaining requests for client

        Args:
            ip_address: Client IP address
            user_agent: Client user agent

        Returns:
            Dictionary with remaining requests
        """
        client_key = self._get_client_key(ip_address, user_agent)
        self._cleanup_old_requests(client_key)

        minute_used = len(self.minute_requests[client_key])
        hour_used = len(self.hour_requests[client_key])

        return {
            'minute_remaining': max(0, self.requests_per_minute - minute_used),
            'minute_limit': self.requests_per_minute,
            'hour_remaining': max(0, self.requests_per_hour - hour_used),
            'hour_limit': self.requests_per_hour
        }

    def clear(self) -> None:
        """Clear all rate limit data"""
        self.minute_requests.clear()
        self.hour_requests.clear()

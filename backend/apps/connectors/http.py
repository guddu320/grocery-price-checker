import random
import time
from dataclasses import dataclass

import requests


DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/126.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-IN,en;q=0.9",
}


@dataclass
class HttpClient:
    timeout: int = 12
    retries: int = 3
    min_delay_seconds: float = 0.4
    max_delay_seconds: float = 1.1

    def __post_init__(self) -> None:
        self.session = requests.Session()
        self.session.headers.update(DEFAULT_HEADERS)

    def get(self, url: str, params: dict | None = None) -> requests.Response:
        last_error: Exception | None = None
        for attempt in range(self.retries):
            try:
                response = self.session.get(url, params=params, timeout=self.timeout)
                response.raise_for_status()
                if attempt < self.retries - 1:
                    time.sleep(random.uniform(self.min_delay_seconds, self.max_delay_seconds))
                return response
            except Exception as exc:  # noqa: BLE001
                last_error = exc
                if attempt < self.retries - 1:
                    time.sleep(random.uniform(self.min_delay_seconds, self.max_delay_seconds))
        raise RuntimeError("connector request failed") from last_error

"""HTTP GETs that retry on rate limits and server errors, then fail loudly.

Every request error raises. A script that can't reach its source must exit non-zero and leave
its data file unchanged (D-002), so nothing here returns a fallback value.
"""

import logging
from functools import cache
from typing import Any

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

log = logging.getLogger(__name__)

USER_AGENT = "joshchiou.github.io site scripts"
TIMEOUT = 30
# 429 is a rate limit (Semantic Scholar, GitHub's secondary limit); Retry-After is honored.
RETRY = Retry(
    total=5,
    backoff_factor=2,
    status_forcelist=(429, 500, 502, 503, 504),
    allowed_methods=frozenset({"GET"}),
    respect_retry_after_header=True,
)


@cache
def session(retry: bool = True) -> requests.Session:
    """Return a shared session, with the retry policy unless `retry` is False.

    Args:
        retry: Retry rate limits, server errors, and failed connections. Turn it off where a
            blocked host is expected and has a fallback (check_sri.py reads npm instead).
    """
    s = requests.Session()
    adapter = HTTPAdapter(max_retries=RETRY if retry else 0)
    s.mount("https://", adapter)
    s.mount("http://", adapter)
    s.headers["User-Agent"] = USER_AGENT
    return s


def get(
    url: str,
    *,
    params: dict[str, str] | None = None,
    headers: dict[str, str] | None = None,
    timeout: float = TIMEOUT,
    missing_ok: bool = False,
    retry: bool = True,
) -> requests.Response | None:
    """GET a URL, retrying rate limits and server errors.

    Args:
        url: Address to fetch.
        params: Query parameters.
        headers: Extra request headers.
        timeout: Seconds to wait for each attempt.
        missing_ok: Return None on 404 instead of raising.
        retry: Use the retry policy; see `session`.

    Returns:
        The response, or None for a 404 when `missing_ok` is set.

    Raises:
        requests.HTTPError: On any other 4xx or 5xx status.
        requests.RequestException: When the retries run out or the host can't be reached.
    """
    resp = session(retry).get(url, params=params, headers=headers, timeout=timeout)
    if missing_ok and resp.status_code == 404:
        return None
    resp.raise_for_status()
    return resp


def get_json(url: str, **kwargs: Any) -> Any:
    """GET a URL and parse the JSON body; takes the keyword arguments of `get`.

    Returns:
        The parsed body, or None for a 404 when `missing_ok` is set.
    """
    resp = get(url, **kwargs)
    return None if resp is None else resp.json()


def get_bytes(url: str, **kwargs: Any) -> bytes:
    """GET a URL and return the raw body; takes the keyword arguments of `get`."""
    return get(url, **kwargs).content

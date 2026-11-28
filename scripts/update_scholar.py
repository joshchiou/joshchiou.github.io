#!/usr/bin/env python3
"""Fetch Google Scholar stats.

Writes _data/scholar_stats.json with citation count, h-index, i10-index, and
update metadata. Publication counts are not stored here: the site counts
papers.bib at build time (_plugins/publication-stats.rb). If the Scholar fetch fails, exits
non-zero and leaves the file untouched, so the workflow run turns red instead
of committing stale numbers with a fresh timestamp (D-002).

Google Scholar blocks GitHub Actions runners, so the workflow reads the profile
through SerpAPI's Google Scholar Author API when SERPAPI_KEY is set (repo secret).
Without the key, it falls back to scraping Scholar directly with scholarly, which
works from a home connection but not from CI. The Scholar id is `scholar_userid` in
_config.yml.

Usage:
    SERPAPI_KEY=... pixi run -e data python scripts/update_scholar.py
    pixi run -e scholar-local python scripts/update_scholar.py   # scholarly fallback
"""

import argparse
import json
import logging
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests

from sitelib import http
from sitelib.datafiles import load_json, profile, write_json
from sitelib.paths import DATA

log = logging.getLogger(__name__)

OUT_PATH = DATA / "scholar_stats.json"
SERPAPI_URL = "https://serpapi.com/search.json"
SCHOLARLY_TIMEOUT = 60


def fetch_serpapi(scholar_id: str, api_key: str) -> dict:
    """Read citations, h-index, and i10-index from SerpAPI's google_scholar_author engine.

    Args:
        scholar_id: Google Scholar profile id.
        api_key: SerpAPI key.

    Returns:
        `citations`, `h_index`, `i10_index`, and `source`.

    Raises:
        SystemExit: If the request fails or the response has no citation table.
    """
    params = {"engine": "google_scholar_author", "author_id": scholar_id, "hl": "en", "api_key": api_key}
    try:
        data = http.get_json(SERPAPI_URL, params=params, timeout=60)
    except requests.RequestException as e:
        # requests puts the URL, and with it the API key, in its messages; report only the kind.
        status = getattr(e.response, "status_code", None)
        raise SystemExit(f"SerpAPI request failed: {type(e).__name__}" + (f" (HTTP {status})" if status else "")) from None
    if "error" in data:
        raise SystemExit(f"SerpAPI error: {data['error']}")
    metrics = {name: values.get("all") for row in data.get("cited_by", {}).get("table", []) for name, values in row.items()}
    if not metrics.get("citations"):
        raise SystemExit("SerpAPI response had no citation table")
    return {
        "citations": int(metrics["citations"]),
        "h_index": int(metrics.get("h_index") or 0),
        "i10_index": int(metrics.get("i10_index") or 0),
        "source": "google_scholar",
    }


def fetch_scholarly(scholar_id: str) -> dict:
    """Scrape the profile with scholarly, in a subprocess so a hung request can be timed out.

    Args:
        scholar_id: Google Scholar profile id.

    Returns:
        `citations`, `h_index`, `i10_index`, and `source`.

    Raises:
        SystemExit: If scholarly fails or doesn't answer within SCHOLARLY_TIMEOUT seconds.
    """
    code = (
        "import json, sys\n"
        "from scholarly import scholarly\n"
        "a = scholarly.fill(scholarly.search_author_id(sys.argv[1]), sections=['indices'])\n"
        "print(json.dumps({'citations': a['citedby'], 'h_index': a['hindex'], 'i10_index': a['i10index']}))\n"
    )
    result = subprocess.run(
        [sys.executable, "-c", code, scholar_id], capture_output=True, text=True, timeout=SCHOLARLY_TIMEOUT
    )
    if result.returncode != 0:
        raise SystemExit(f"Google Scholar fetch failed: {result.stderr.strip()}")
    return {**json.loads(result.stdout), "source": "google_scholar"}


def write_stats(fetched: dict, out_path: Path = OUT_PATH, now: datetime | None = None) -> dict:
    """Write freshly fetched numbers with the time they were fetched.

    Scholar's count can drop (it merges duplicate records), so a drop is reported but written:
    the page must show what Scholar shows, and `updated_at` must date the numbers beside it.

    Args:
        fetched: Output of a fetch function.
        out_path: File to write.
        now: Fetch time; the current time by default.

    Returns:
        The stats written.
    """
    previous = load_json(out_path) if out_path.exists() else {}
    if fetched["citations"] < previous.get("citations", 0):
        msg = f"citations fell from {previous['citations']} to {fetched['citations']}; writing the new count"
        log.warning("::warning::%s" if "GITHUB_ACTIONS" in os.environ else "%s", msg)
    stats = {
        "citations": fetched["citations"],
        "h_index": fetched["h_index"],
        "i10_index": fetched["i10_index"],
        "source": fetched["source"],
        "updated_at": (now or datetime.now(timezone.utc)).isoformat(),
    }
    write_json(out_path, stats)
    return stats


def main() -> None:
    """Fetch the stats and write them; exit non-zero without writing if the fetch fails."""
    argparse.ArgumentParser(description=__doc__.splitlines()[0]).parse_args()
    scholar_id = profile().scholar
    api_key = os.environ.get("SERPAPI_KEY", "").strip()
    if api_key:
        fetched = fetch_serpapi(scholar_id, api_key)
    else:
        log.info("SERPAPI_KEY not set; trying Google Scholar directly")
        fetched = fetch_scholarly(scholar_id)
    stats = write_stats(fetched)
    log.info("%s citations, h-index %s, i10-index %s", stats["citations"], stats["h_index"], stats["i10_index"])


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    main()

#!/usr/bin/env python3
"""Fetch GitHub profile and repo stats, write _data/github_stats.json.

Uses GITHUB_TOKEN if available (5,000 req/hr), falls back to
unauthenticated (60 req/hr). The user is `github_username` in _config.yml; the featured repos
are the `github_repos` in _data/repositories.yml.

Any failed request, including a featured repo that no longer exists or is private, stops the run
with a non-zero exit and leaves the file unchanged (D-002): a red run means stale numbers.

Usage:
    pixi run -e data python scripts/update_github.py
    GITHUB_TOKEN=... pixi run -e data python scripts/update_github.py
"""

import argparse
import logging
import os
from datetime import datetime, timezone
from pathlib import Path

from sitelib import http
from sitelib.datafiles import load_yaml, profile, write_json
from sitelib.paths import DATA

log = logging.getLogger(__name__)

API_BASE = "https://api.github.com"
REPOS_PATH = DATA / "repositories.yml"
OUT_PATH = DATA / "github_stats.json"
PAGE_SIZE = 100
# A repo card lists every language with at least this share of the repo's code, up to MAX_LANGUAGES.
MIN_LANGUAGE_SHARE = 0.05
MAX_LANGUAGES = 3


def get_headers() -> dict[str, str]:
    """Return API headers, authenticated when GITHUB_TOKEN is set."""
    headers = {"Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    else:
        log.warning("No GITHUB_TOKEN; using unauthenticated requests (60 per hour)")
    return headers


def main_languages(byte_counts: dict[str, int] | None) -> list[str]:
    """Languages from GitHub's /languages breakdown (bytes per language), largest first."""
    if not byte_counts:
        return []
    total = sum(byte_counts.values())
    ranked = sorted(byte_counts.items(), key=lambda kv: -kv[1])
    return [name for name, n in ranked if n / total >= MIN_LANGUAGE_SHARE][:MAX_LANGUAGES]


def featured_repos(path: Path = REPOS_PATH) -> list[str]:
    """Return the featured repo slugs (`owner/name`) from _data/repositories.yml."""
    return [r["repo"] for r in load_yaml(path).get("github_repos", [])]


def all_repos(user: str, headers: dict[str, str]) -> list[dict]:
    """Return every public repo of `user`, following pagination."""
    repos: list[dict] = []
    page = 1
    while True:
        batch = http.get_json(f"{API_BASE}/users/{user}/repos", params={"per_page": str(PAGE_SIZE), "page": str(page)}, headers=headers)
        repos.extend(batch)
        if len(batch) < PAGE_SIZE:
            return repos
        page += 1


def collect(user: str, featured: list[str], headers: dict[str, str]) -> dict:
    """Fetch everything github_stats.json holds; raises on the first failed request."""
    profile_data = http.get_json(f"{API_BASE}/users/{user}", headers=headers)
    repos = all_repos(user, headers)
    total_stars = sum(r.get("stargazers_count", 0) for r in repos)
    log.info("%s: %d repos, %d stars", user, len(repos), total_stars)

    cards = {}
    for slug in featured:
        data = http.get_json(f"{API_BASE}/repos/{slug}", headers=headers)
        languages = main_languages(http.get_json(f"{API_BASE}/repos/{slug}/languages", headers=headers))
        cards[slug] = {
            "language": data.get("language"),
            "languages": languages or ([data["language"]] if data.get("language") else []),
            "stars": data.get("stargazers_count", 0),
            "forks": data.get("forks_count", 0),
            "description": data.get("description", ""),
        }
        log.info("  %s: %s, %d stars, %d forks", slug, ", ".join(cards[slug]["languages"]) or "no languages",
                 cards[slug]["stars"], cards[slug]["forks"])

    return {
        "avatar_url": profile_data.get("avatar_url", ""),
        "name": profile_data.get("name", user),
        "public_repos": profile_data.get("public_repos", 0),
        "followers": profile_data.get("followers", 0),
        "total_stars": total_stars,
        "repos": cards,
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }


def main() -> None:
    """Fetch the stats and write them only if every request succeeded."""
    argparse.ArgumentParser(description=__doc__.splitlines()[0]).parse_args()
    stats = collect(profile().github, featured_repos(), get_headers())
    write_json(OUT_PATH, stats)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    main()

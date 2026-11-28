#!/usr/bin/env python3
"""Check that every preprint in papers.bib is still unpublished.

Preprints count toward the site's publication total only until they're published (D-019). Once a
journal version exists, the bib entry should be replaced by it, or the paper is listed, and
counted, twice. This asks the bioRxiv/medRxiv API for each preprint's published DOI and fails if
one has been published. It also fails if a preprint DOI doesn't exist, which catches typos.

Runs weekly and on manual dispatch in the External checks workflow, not on PRs: a preprint
being published is no fault of the PR. The API isn't reachable from every sandbox.

Usage:
    pixi run -e data python scripts/check_preprints.py
"""

import argparse
import sys

from sitelib import http
from sitelib.bib import parse_bib

API = "https://api.biorxiv.org/details/{server}/{doi}"
PREPRINT_PREFIXES = ("10.1101/", "10.64898/")  # see D-012


def fetch(url: str) -> dict:
    """Return the bioRxiv API's JSON answer for a URL."""
    return http.get_json(url)


def lookup(doi: str, server: str) -> dict | None:
    """The latest version's record, or None if the server doesn't know the DOI."""
    records = fetch(API.format(server=server, doi=doi)).get("collection") or []
    return records[-1] if records else None


def check(entries: list[dict]) -> list[str]:
    problems = []
    bib_dois = {e.get("doi", "").lower() for e in entries}
    for e in entries:
        doi = e.get("doi", "")
        if not doi.startswith(PREPRINT_PREFIXES):
            continue
        server = "medrxiv" if e.get("journal", "").lower() == "medrxiv" else "biorxiv"
        record = lookup(doi, server)
        if record is None:
            problems.append(f"{e['key']}: {server} has no preprint with DOI {doi}")
            continue
        published = (record.get("published") or "NA").strip()
        if published != "NA":
            where = " (already in papers.bib, so it's listed twice)" if published.lower() in bib_dois else ""
            problems.append(f"{e['key']}: published as https://doi.org/{published}{where}; "
                            "replace the preprint entry with the published one")
    return problems


def main() -> None:
    """Check every preprint and exit non-zero if any was published or doesn't exist."""
    argparse.ArgumentParser(description=__doc__.splitlines()[0]).parse_args()
    entries = parse_bib()
    preprints = [e for e in entries if e.get("doi", "").startswith(PREPRINT_PREFIXES)]
    problems = check(entries)
    for p in problems:
        print(f"FAIL: {p}")
    if problems:
        sys.exit(f"{len(problems)} preprint problem(s)")
    print(f"All {len(preprints)} preprints are unpublished and their DOIs resolve.")


if __name__ == "__main__":
    main()

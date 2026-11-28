#!/usr/bin/env python3
"""Add abstracts, PubMed IDs, and open-access PDF links to papers.bib via Europe PMC.

For each entry with a DOI, looks the paper up on Europe PMC and adds any of
these fields the entry is missing:
  abstract  - shown behind the "Abstract" button on the publications page
  pmid      - PubMed ID
  pdf       - Europe PMC full-text PDF, only when the paper is open access

Existing fields are never overwritten. Creates a PR via `gh` for review and starts the site
checks on it. A failed lookup stops the run before anything is written.

Usage:
    pixi run -e data python scripts/enrich_bib.py          # dry-run: print what would change
    pixi run -e data python scripts/enrich_bib.py --pr     # write papers.bib and open a PR
"""

import argparse
import html
import logging
import re
import time

from sitelib import http
from sitelib.bib import add_fields, read_entries
from sitelib.gitpr import open_pr
from sitelib.paths import BIB

log = logging.getLogger(__name__)

EPMC_API = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
BRANCH_PREFIX = "auto/enrich-publications-"
EPMC_PAUSE_SECONDS = 0.5


def clean_abstract(text: str) -> str:
    """Strip HTML from Europe PMC abstracts and make the text safe inside a BibTeX field."""
    text = re.sub(r"<h4>.*?</h4>", " ", text)  # section labels like "Background"
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text)
    text = text.replace("{", "(").replace("}", ")")
    return re.sub(r"\s+", " ", text).strip()


def fetch_epmc(doi: str) -> dict | None:
    """Return Europe PMC's core record for a DOI, or None if it has none."""
    data = http.get_json(EPMC_API, params={"query": f'DOI:"{doi}"', "resultType": "core", "format": "json"})
    results = data.get("resultList", {}).get("result", [])
    return results[0] if results else None


def new_fields(fields: dict[str, str], record: dict) -> dict[str, str]:
    """Fields from the Europe PMC record that the entry doesn't have yet."""
    added = {}
    if "abstract" not in fields and record.get("abstractText"):
        added["abstract"] = clean_abstract(record["abstractText"])
    if "pmid" not in fields and record.get("pmid"):
        added["pmid"] = record["pmid"]
    pmcid = record.get("pmcid")
    if "pdf" not in fields and pmcid and record.get("isOpenAccess") == "Y":
        added["pdf"] = f"https://europepmc.org/articles/{pmcid}?pdf=render"
    return added


def enrich(text: str) -> tuple[str, list[tuple[str, list[str]]]]:
    """Return papers.bib text with new fields added, and the (key, field names) added per entry."""
    changes = []
    pieces, last = [], 0
    for entry in read_entries(text):
        doi = entry.fields.get("doi")
        if not doi:
            continue
        time.sleep(EPMC_PAUSE_SECONDS)
        record = fetch_epmc(doi)
        if record is None:
            log.info("  %s: not found on Europe PMC", entry.key)
            continue
        added = new_fields(entry.fields, record)
        if not added:
            continue
        pieces += [text[last : entry.start], add_fields(text[entry.start : entry.end], added)]
        last = entry.end
        changes.append((entry.key, sorted(added)))
        log.info("  %s: + %s", entry.key, ", ".join(sorted(added)))
    return "".join(pieces) + text[last:], changes


def main() -> None:
    """Print the fields Europe PMC would add, or with --pr write them and open a PR."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--pr", action="store_true", help="Write papers.bib and create a PR")
    args = parser.parse_args()

    updated, changes = enrich(BIB.read_text())
    if not changes:
        log.info("Nothing to add.")
        return
    log.info("%d entries would gain fields.", len(changes))
    if not args.pr:
        log.info("Dry run; papers.bib not written. Use --pr to create a PR.")
        return

    BIB.write_text(updated)
    summary = "\n".join(f"- `{key}`: {', '.join(fields)}" for key, fields in changes)
    open_pr(
        BRANCH_PREFIX,
        [BIB],
        f"feat: add abstracts/PMIDs/OA PDFs to {len(changes)} publications\n\n{summary}",
        f"Add abstracts and links to {len(changes)} publications",
        f"## Publication metadata from Europe PMC\n\n{summary}\n\n"
        "`pdf` links are added only for open-access papers. Spot-check abstracts for formatting before merging.",
    )


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    main()

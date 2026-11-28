#!/usr/bin/env python3
"""Discover new publications via ORCID + Semantic Scholar, propose BibTeX PRs.

Compares ORCID works (the `orcid_id` in _config.yml) against papers.bib. For new DOIs, fetches
metadata from Semantic Scholar and generates draft BibTeX entries. Creates a PR via `gh` and
starts the site checks on it.

Semantic Scholar rate limits are retried with backoff; if they persist, the run fails rather than
reporting the paper as not found. Generated keys never repeat a key already in papers.bib or
another new entry.

Usage:
    pixi run -e data python scripts/update_publications.py          # dry-run: print new entries
    pixi run -e data python scripts/update_publications.py --pr     # create a PR with new entries
"""

import argparse
import logging
import re
import time
from pathlib import Path

from sitelib import http
from sitelib.bib import normalize_title, parse_bib, unique_key
from sitelib.datafiles import profile
from sitelib.gitpr import open_pr, open_pr_branch
from sitelib.paths import BIB, SCRIPTS

log = logging.getLogger(__name__)

S2_API = "https://api.semanticscholar.org/graph/v1/paper"
IGNORE_PATH = SCRIPTS / "publication_ignore.txt"
BRANCH_PREFIX = "auto/new-publications-"
S2_PAUSE_SECONDS = 1  # Semantic Scholar's unauthenticated limit is about one request a second


def load_ignored_dois(path: Path = IGNORE_PATH) -> set[str]:
    """DOIs rejected in review (preprints of listed papers, datasets), one per line; '#' starts a comment."""
    if not path.exists():
        return set()
    dois = set()
    for line in path.read_text().splitlines():
        doi = line.split("#", 1)[0].strip().lower()
        if doi:
            dois.add(doi)
    return dois


def title_already_listed(title: str, existing_titles: set[str]) -> bool:
    """True if the title matches an existing one, or one contains the other (e.g. "Multi-INTACT: ...")."""
    t = normalize_title(title)
    if not t:
        return False
    return any(t == e or (len(t) > 40 and (t in e or e in t)) for e in existing_titles)


def fetch_orcid_works(orcid_id: str) -> list[dict]:
    """Return ORCID works that have a DOI, as dicts of `doi`, `title`, `year`, and `journal`."""
    data = http.get_json(f"https://pub.orcid.org/v3.0/{orcid_id}/works", headers={"Accept": "application/json"})
    works = []
    for group in data.get("group", []):
        summaries = group.get("work-summary", [])
        if not summaries:
            continue
        summary = summaries[0]
        title = summary.get("title", {}).get("title", {}).get("value", "")
        year = (summary.get("publication-date") or {}).get("year", {}).get("value", "")
        journal = (summary.get("journal-title") or {}).get("value", "")
        doi = next(
            (e.get("external-id-value", "").strip() for e in summary.get("external-ids", {}).get("external-id", [])
             if e.get("external-id-type") == "doi"),
            None,
        )
        if doi:
            works.append({"doi": doi.lower(), "title": title, "year": year, "journal": journal})
    return works


def fetch_s2_metadata(doi: str) -> dict | None:
    """Return Semantic Scholar's record for a DOI, or None if it has none (404).

    Raises:
        requests.RequestException: On any other failure, including a rate limit that outlasts
            the retries.
    """
    return http.get_json(f"{S2_API}/DOI:{doi}", params={"fields": "title,authors,venue,year,externalIds,abstract"},
                         timeout=15, missing_ok=True)


def make_bib_key(authors: list[dict], year: str, title: str, taken: set[str]) -> str:
    """Return `<last name><year><first title word>`, suffixed if needed so it isn't in `taken`."""
    last = "unknown"
    if authors:
        parts = authors[0].get("name", "").split()
        if parts:
            last = re.sub(r"[^a-z]", "", parts[-1].lower())
    first_word = re.sub(r"[^a-z]", "", title.split()[0].lower()) if title else "untitled"
    return unique_key(f"{last}{year}{first_word}", taken)


def format_bibtex(key: str, meta: dict, doi: str) -> str:
    """Return a draft `@article` entry for review."""
    authors = " and ".join(a.get("name", "") for a in meta.get("authors", []))
    lines = [f"@article{{{key},", f"  author = {{{authors}}},", f"  title = {{{meta.get('title', '')}}},"]
    if meta.get("venue"):
        lines.append(f"  journal = {{{meta['venue']}}},")
    if meta.get("year"):
        lines.append(f"  year = {{{meta['year']}}},")
    lines += [f"  doi = {{{doi}}},", "  selected = {false}", "}"]
    return "\n".join(lines)


def new_works(works: list[dict], entries: list[dict], ignored: set[str]) -> list[dict]:
    """Works whose DOI and title are not already in papers.bib or the ignore list."""
    dois = {e["doi"].lower() for e in entries if e.get("doi")}
    titles = {normalize_title(e["title"]) for e in entries if e.get("title")}
    return [w for w in works if w["doi"] not in dois and w["doi"] not in ignored
            and not title_already_listed(w.get("title", ""), titles)]


def draft_entries(works: list[dict], taken: set[str]) -> list[dict]:
    """Look each work up on Semantic Scholar and draft its entry; works it doesn't know are skipped."""
    drafts = []
    for work in works:
        time.sleep(S2_PAUSE_SECONDS)
        meta = fetch_s2_metadata(work["doi"])
        if meta is None:
            log.info("  %s: not on Semantic Scholar; skipped", work["doi"])
            continue
        title = meta.get("title") or work["title"]
        key = make_bib_key(meta.get("authors", []), str(meta.get("year") or work["year"]), title, taken)
        taken.add(key)
        drafts.append({"key": key, "title": title, "bib": format_bibtex(key, meta, work["doi"])})
        log.info("  %s -> %s: %s", work["doi"], key, title[:60])
    return drafts


def main() -> None:
    """Find new works and print them, or with --pr append them to papers.bib and open a PR."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--pr", action="store_true", help="Create a PR with new entries")
    args = parser.parse_args()

    orcid_id = profile().orcid
    works = fetch_orcid_works(orcid_id)
    entries = parse_bib(BIB)
    ignored = load_ignored_dois()
    todo = new_works(works, entries, ignored)
    log.info("ORCID %s: %d works; %d entries in papers.bib; %d DOIs ignored; %d new",
             orcid_id, len(works), len(entries), len(ignored), len(todo))
    if not todo:
        log.info("No new publications found.")
        return

    drafts = draft_entries(todo, {e["key"] for e in entries})
    if not drafts:
        log.info("No new entries could be generated (all skipped).")
        return

    if not args.pr:
        log.info("Dry run; entries not written. Use --pr to create a PR.")
        for d in drafts:
            print(f"\n{d['bib']}")
        return

    pending = open_pr_branch(BRANCH_PREFIX)
    if pending:
        log.info("PR from %s is still open; review it first. Not opening another.", pending)
        return

    BIB.write_text(BIB.read_text().rstrip() + "\n\n" + "\n\n".join(d["bib"] for d in drafts) + "\n")
    titles = "\n".join(f"- {d['title']}" for d in drafts)
    open_pr(
        BRANCH_PREFIX,
        [BIB],
        f"feat: add {len(drafts)} new publication(s) from ORCID\n\n{titles}",
        f"Add {len(drafts)} new publication(s)",
        f"## New publications discovered via ORCID\n\n{titles}\n\nReview the BibTeX entries and add "
        "`selected`, `cv_order`, `altmetric`, and `preview` fields as needed. To reject an entry (a "
        "preprint of a listed paper, a dataset), close this PR and add its DOI to "
        "`scripts/publication_ignore.txt`.",
    )


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    main()

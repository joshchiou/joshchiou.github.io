"""Failure paths of the data scripts: a failed fetch exits non-zero and changes no file (D-002)."""

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest
import requests

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import enrich_bib  # noqa: E402
import update_github  # noqa: E402
import update_publications  # noqa: E402
import update_scholar  # noqa: E402

OLD = {"citations": 9000, "h_index": 30, "i10_index": 40, "source": "google_scholar", "updated_at": "2026-01-01T00:00:00+00:00"}


def http_error(status: int) -> requests.HTTPError:
    resp = requests.Response()
    resp.status_code = status
    return requests.HTTPError(f"{status} for url: https://serpapi.com/search.json?api_key=SECRET", response=resp)


@pytest.fixture
def scholar_file(tmp_path, monkeypatch):
    path = tmp_path / "scholar_stats.json"
    path.write_text(json.dumps(OLD, indent=2) + "\n")
    monkeypatch.setattr(update_scholar, "OUT_PATH", path)
    return path


# ---------------------------------------------------------------- GitHub


@pytest.fixture
def github_file(tmp_path, monkeypatch):
    path = tmp_path / "github_stats.json"
    path.write_text('{"updated_at": "2026-01-01"}\n')
    monkeypatch.setattr(update_github, "OUT_PATH", path)
    monkeypatch.setattr(update_github, "featured_repos", lambda: ["joshchiou/gone"])
    monkeypatch.setattr(sys, "argv", ["update_github.py"])
    return path


def fake_github(fail_on: str):
    def get_json(url, **kwargs):
        if fail_on in url:
            raise http_error(404)
        if url.endswith("/repos"):
            return []
        if url.endswith("/languages"):
            return {"Python": 1}
        return {"name": "Joshua Chiou", "language": "Python"}

    return get_json


@pytest.mark.parametrize("fail_on", ["/users/joshchiou", "/repos/joshchiou/gone", "/languages"])
def test_github_request_error_leaves_the_file_unchanged(github_file, monkeypatch, fail_on):
    before = github_file.read_text()
    monkeypatch.setattr(update_github.http, "get_json", fake_github(fail_on))
    with pytest.raises(requests.HTTPError):
        update_github.main()
    assert github_file.read_text() == before


def test_github_success_writes_every_featured_repo(github_file, monkeypatch):
    monkeypatch.setattr(update_github.http, "get_json", fake_github("never"))
    update_github.main()
    stats = json.loads(github_file.read_text())
    assert stats["repos"]["joshchiou/gone"]["languages"] == ["Python"]
    assert stats["updated_at"] != "2026-01-01"


# ---------------------------------------------------------------- Scholar


def test_scholar_request_error_exits_without_writing_or_leaking_the_key(scholar_file, monkeypatch):
    before = scholar_file.read_text()

    def fail(url, **kwargs):
        raise http_error(500)

    monkeypatch.setattr(update_scholar.http, "get_json", fail)
    monkeypatch.setenv("SERPAPI_KEY", "SECRET")
    monkeypatch.setattr(sys, "argv", ["update_scholar.py"])
    with pytest.raises(SystemExit) as exc:
        update_scholar.main()
    assert "SECRET" not in str(exc.value) and "HTTP 500" in str(exc.value)
    assert scholar_file.read_text() == before


def test_scholar_response_without_citations_exits_without_writing(scholar_file, monkeypatch):
    before = scholar_file.read_text()
    monkeypatch.setattr(update_scholar.http, "get_json", lambda url, **kw: {"cited_by": {"table": []}})
    with pytest.raises(SystemExit):
        update_scholar.fetch_serpapi("id", "key")
    assert scholar_file.read_text() == before


def test_scholar_drop_writes_the_new_count_not_the_old_one_with_a_new_date(scholar_file):
    now = datetime(2026, 11, 25, tzinfo=timezone.utc)
    update_scholar.write_stats({"citations": 8990, "h_index": 29, "i10_index": 40, "source": "google_scholar"},
                               scholar_file, now)
    stats = json.loads(scholar_file.read_text())
    assert (stats["citations"], stats["h_index"], stats["updated_at"]) == (8990, 29, now.isoformat())


def test_scholar_parses_the_serpapi_table(monkeypatch):
    table = [{"citations": {"all": 9100}}, {"h_index": {"all": 31}}, {"i10_index": {"all": 41}}]
    monkeypatch.setattr(update_scholar.http, "get_json", lambda url, **kw: {"cited_by": {"table": table}})
    assert update_scholar.fetch_serpapi("id", "key") == {"citations": 9100, "h_index": 31, "i10_index": 41,
                                                          "source": "google_scholar"}


# ---------------------------------------------------------------- publications


def test_new_keys_never_repeat_existing_or_each_other(monkeypatch):
    monkeypatch.setattr(update_publications.time, "sleep", lambda s: None)
    meta = {"title": "Plasma proteomic study", "authors": [{"name": "Benjamin Sun"}], "year": 2023}
    monkeypatch.setattr(update_publications, "fetch_s2_metadata", lambda doi: meta)
    works = [{"doi": "10.1/a", "title": "x", "year": "2023"}, {"doi": "10.1/b", "title": "y", "year": "2023"}]
    drafts = update_publications.draft_entries(works, {"sun2023plasma"})
    assert [d["key"] for d in drafts] == ["sun2023plasmab", "sun2023plasmac"]


def test_semantic_scholar_rate_limit_fails_instead_of_reading_as_not_found(monkeypatch):
    monkeypatch.setattr(update_publications.time, "sleep", lambda s: None)

    def limited(url, **kwargs):
        raise http_error(429)

    monkeypatch.setattr(update_publications.http, "get_json", limited)
    with pytest.raises(requests.HTTPError):
        update_publications.draft_entries([{"doi": "10.1/a", "title": "x", "year": "2023"}], set())


def test_semantic_scholar_404_skips_the_work(monkeypatch):
    monkeypatch.setattr(update_publications.time, "sleep", lambda s: None)
    monkeypatch.setattr(update_publications.http, "get_json", lambda url, **kw: None)
    assert update_publications.draft_entries([{"doi": "10.1/a", "title": "x", "year": "2023"}], set()) == []


def test_new_works_skips_listed_dois_titles_and_ignored():
    entries = [{"key": "a", "doi": "10.1/A", "title": "An {Existing} paper"}]
    works = [{"doi": "10.1/a", "title": "?"}, {"doi": "10.9/z", "title": "An existing paper"},
             {"doi": "10.9/ign", "title": "Ignored"}, {"doi": "10.9/new", "title": "New one"}]
    assert [w["doi"] for w in update_publications.new_works(works, entries, {"10.9/ign"})] == ["10.9/new"]


# ---------------------------------------------------------------- enrichment


def test_enrich_adds_missing_fields_in_place(monkeypatch):
    monkeypatch.setattr(enrich_bib.time, "sleep", lambda s: None)
    record = {"abstractText": "<h4>Background</h4>A {b} test.", "pmid": "42", "pmcid": "PMC1", "isOpenAccess": "Y"}
    monkeypatch.setattr(enrich_bib, "fetch_epmc", lambda doi: record if doi == "10.1/x" else None)
    text = "@article{a,\n  doi = {10.1/x},\n  pmid = {7}\n}\n\n@article{b,\n  doi = {10.2/y}\n}\n"
    out, changes = enrich_bib.enrich(text)
    assert changes == [("a", ["abstract", "pdf"])]
    assert out == ("@article{a,\n  doi = {10.1/x},\n  pmid = {7},\n  abstract = {A (b) test.},\n"
                   "  pdf = {https://europepmc.org/articles/PMC1?pdf=render}\n}\n\n@article{b,\n  doi = {10.2/y}\n}\n")


def test_enrich_lookup_error_stops_the_run(monkeypatch):
    monkeypatch.setattr(enrich_bib.time, "sleep", lambda s: None)

    def down(url, **kwargs):
        raise http_error(503)

    monkeypatch.setattr(enrich_bib.http, "get_json", down)
    with pytest.raises(requests.HTTPError):
        enrich_bib.enrich("@article{a,\n  doi = {10.1/x}\n}\n")

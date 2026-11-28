"""Tests for scripts/sitelib: the BibTeX reader, data files, profile ids, HTTP, and the PR helper."""

import json
import sys
from pathlib import Path

import pytest
import requests

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from sitelib import bib, datafiles, gitpr, http  # noqa: E402

BIB_TEXT = """% comment
@article{first2021,
  title = {A {Nested} title},
  doi = {10.1/ABC},
  year = 2021
}

@misc{second2022,
  title = {Second},
  doi = {10.2/def},
}
"""


def test_entries_carry_fields_and_their_span():
    entries = bib.read_entries(BIB_TEXT)
    assert [(e.type, e.key) for e in entries] == [("article", "first2021"), ("misc", "second2022")]
    assert entries[0].fields == {"title": "A {Nested} title", "doi": "10.1/ABC", "year": "2021"}
    for e in entries:
        span = BIB_TEXT[e.start : e.end]
        assert span.startswith("@") and span.endswith("}")
        assert e.key in span


def test_parse_bib_reads_the_committed_file():
    entries = bib.parse_bib()
    assert entries and all(e["key"] and e["type"] for e in entries)
    assert "chiou2021interpreting" in {e["key"] for e in entries}


@pytest.mark.parametrize("ending", ["  doi = {10.2/def},\n}", "  doi = {10.2/def}\n}"])
def test_add_fields_appends_before_the_closing_brace(ending):
    entry = "@misc{second2022,\n  title = {Second},\n" + ending
    out = bib.add_fields(entry, {"pmid": "123", "pdf": "https://x"})
    assert out.endswith("  pmid = {123},\n  pdf = {https://x}\n}")
    assert bib.read_entries(out)[0].fields == {"title": "Second", "doi": "10.2/def", "pmid": "123", "pdf": "https://x"}


def test_unique_key_adds_a_letter_only_when_taken():
    assert bib.unique_key("chiou2021a", set()) == "chiou2021a"
    assert bib.unique_key("chiou2021a", {"chiou2021a"}) == "chiou2021ab"
    assert bib.unique_key("chiou2021a", {"chiou2021a", "chiou2021ab"}) == "chiou2021ac"


def test_normalize_title_ignores_braces_and_punctuation():
    assert bib.normalize_title("Multi-INTACT: {An} integrative") == "multi intact an integrative"


def test_profile_ids_come_from_config():
    config = datafiles.load_yaml(ROOT / "_config.yml")
    p = datafiles.profile()
    assert (p.github, p.orcid, p.scholar) == (config["github_username"], config["orcid_id"], config["scholar_userid"])


def test_write_json_replaces_the_file_and_leaves_no_temp(tmp_path):
    path = tmp_path / "stats.json"
    path.write_text("old")
    datafiles.write_json(path, {"a": 1}, indent=1)
    assert path.read_text() == '{\n "a": 1\n}\n'
    assert [p.name for p in tmp_path.iterdir()] == ["stats.json"]


class FakeSession:
    def __init__(self, status, body=b"{}"):
        self.status, self.body = status, body

    def get(self, url, **kwargs):
        resp = requests.Response()
        resp.status_code, resp._content, resp.url = self.status, self.body, url
        return resp


def test_get_returns_none_for_a_missing_record_only_when_asked(monkeypatch):
    monkeypatch.setattr(http, "session", lambda retry=True: FakeSession(404))
    assert http.get_json("https://example.org/x", missing_ok=True) is None
    with pytest.raises(requests.HTTPError):
        http.get_json("https://example.org/x")


def test_get_raises_on_a_rate_limit(monkeypatch):
    monkeypatch.setattr(http, "session", lambda retry=True: FakeSession(429))
    with pytest.raises(requests.HTTPError):
        http.get_json("https://example.org/x", missing_ok=True)


def test_retry_policy_covers_rate_limits():
    assert 429 in http.RETRY.status_forcelist
    assert http.RETRY.respect_retry_after_header


def test_open_pr_starts_the_checks_on_the_new_branch(monkeypatch, tmp_path):
    calls = []
    monkeypatch.setattr(gitpr, "run", lambda *cmd: calls.append(cmd) or "https://github.com/pr/1\n")
    branch = gitpr.open_pr("auto/x-", [tmp_path / "papers.bib"], "msg", "title", "body")
    assert branch.startswith("auto/x-")
    assert calls[0] == ("git", "checkout", "-b", branch)
    assert ("gh", "workflow", "run", gitpr.CHECKS_WORKFLOW, "--ref", branch) == calls[-1]
    assert any(c[:3] == ("gh", "pr", "create") for c in calls)


def test_checks_workflow_exists_and_can_be_dispatched():
    text = (ROOT / ".github" / "workflows" / gitpr.CHECKS_WORKFLOW).read_text()
    assert "workflow_dispatch" in text


def test_open_pr_branch_finds_a_pending_pr(monkeypatch):
    monkeypatch.setattr(gitpr, "run", lambda *cmd: "feature\nauto/new-publications-1\n")
    assert gitpr.open_pr_branch("auto/new-publications-") == "auto/new-publications-1"
    assert gitpr.open_pr_branch("auto/enrich-") is None


def test_json_round_trip(tmp_path):
    path = tmp_path / "x.json"
    datafiles.write_json(path, {"b": [1, 2]})
    assert datafiles.load_json(path) == json.loads(path.read_text()) == {"b": [1, 2]}

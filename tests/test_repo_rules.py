"""Writing rules for the text the site shows (D-009)."""

import subprocess

from conftest import ROOT

# The same paths as the grep in CLAUDE.md; the docs are left out because they quote the character.
CHECKED = ["_pages", "_projects", "_news", "_data", "_includes", "_layouts", "_config.yml", "_bibliography", "assets/js"]


def test_no_em_dashes() -> None:
    """Em dashes are rewritten with a comma, colon, parentheses, or a new sentence."""
    found = subprocess.run(["git", "grep", "-n", "\u2014", "--", *CHECKED], cwd=ROOT, capture_output=True, text=True)
    assert found.stdout == "", found.stdout[:2000]

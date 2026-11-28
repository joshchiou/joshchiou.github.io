"""Repository locations used by more than one script."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts"
DATA = ROOT / "_data"
CONFIG = ROOT / "_config.yml"
BIB = ROOT / "_bibliography" / "papers.bib"
SITE = ROOT / "_site"

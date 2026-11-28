"""The one BibTeX reader for the scripts: entries, their fields, and where each sits in the file.

It reads what papers.bib uses (`@type{key,` then `field = {value}` or `field = bare`, with nested
braces) and nothing more. It is independent of jekyll-scholar, so check_site.py can recompute the
site's numbers without trusting the code that rendered them.
"""

import re
from dataclasses import dataclass, field
from pathlib import Path

from sitelib.paths import BIB

ENTRY_START = re.compile(r"^@(\w+)\{([^,\s]+),", re.MULTILINE)
FIELD_START = re.compile(r"^\s*(\w+)\s*=\s*", re.MULTILINE)


@dataclass
class Entry:
    """One BibTeX entry.

    Attributes:
        type: Entry type, lowercased (`article`, `misc`).
        key: Citation key.
        fields: Field values by lowercased name, outer braces removed; the first wins on repeats.
        start: Offset of the `@` in the file text.
        end: Offset just past the entry's closing brace.
    """

    type: str
    key: str
    fields: dict[str, str] = field(default_factory=dict)
    start: int = 0
    end: int = 0

    def as_dict(self) -> dict[str, str]:
        """Return `type`, `key`, and the fields in one flat dict."""
        return {"type": self.type, "key": self.key, **self.fields}


def _closing_brace(text: str, start: int) -> int:
    """Return the offset just past the brace that closes the one opened before `start`."""
    depth, i = 1, start
    while depth and i < len(text):
        depth += {"{": 1, "}": -1}.get(text[i], 0)
        i += 1
    return i


def read_entries(text: str) -> list[Entry]:
    """Parse BibTeX text into entries with their positions.

    Args:
        text: Contents of a .bib file.

    Returns:
        Entries in file order.
    """
    entries = []
    for m in ENTRY_START.finditer(text):
        end = _closing_brace(text, m.end())
        body = text[m.end() : end - 1]
        fields: dict[str, str] = {}
        for f in FIELD_START.finditer(body):
            j = f.end()
            if body[j] == "{":
                value = body[j + 1 : _closing_brace(body, j + 1) - 1]
            else:
                value = re.match(r"[^,\n]*", body[j:]).group(0)
            fields.setdefault(f.group(1).lower(), value.strip())
        entries.append(Entry(m.group(1).lower(), m.group(2), fields, m.start(), end))
    return entries


def parse_bib(path: Path = BIB) -> list[dict[str, str]]:
    """Read a .bib file into flat dicts of `type`, `key`, and fields.

    Args:
        path: The .bib file; papers.bib by default.

    Returns:
        One dict per entry, in file order.
    """
    return [e.as_dict() for e in read_entries(path.read_text(encoding="utf-8"))]


def add_fields(entry_text: str, fields: dict[str, str]) -> str:
    """Append fields to the end of one entry's text.

    Args:
        entry_text: The entry from `@` through its closing brace.
        fields: Field names and values to add, in order.

    Returns:
        The entry text with the fields added before the closing brace.
    """
    body = entry_text.rstrip()[:-1].rstrip()
    if not body.endswith(","):
        body += ","
    return body + ",".join(f"\n  {k} = {{{v}}}" for k, v in fields.items()) + "\n}"


def normalize_title(title: str) -> str:
    """Lowercase a title and reduce it to words, so braces and punctuation don't matter."""
    return re.sub(r"[^a-z0-9]+", " ", title.lower()).strip()


def unique_key(base: str, taken: set[str]) -> str:
    """Return `base`, or `base` plus the first free letter suffix (`b`, `c`, ...) if it's taken.

    Args:
        base: Proposed key, such as `chiou2021interpreting`.
        taken: Keys already in use; the caller adds the result to it.

    Returns:
        A key not in `taken`.

    Raises:
        ValueError: If every suffix from b to z is taken.
    """
    if base not in taken:
        return base
    for suffix in "bcdefghijklmnopqrstuvwxyz":
        if base + suffix not in taken:
            return base + suffix
    raise ValueError(f"no free key for {base}")

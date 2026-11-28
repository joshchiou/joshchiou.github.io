"""Read and write the site's data files, and read the profile ids from _config.yml."""

import json
import logging
import os
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from typing import Any

import yaml

from sitelib.paths import CONFIG

log = logging.getLogger(__name__)


def load_json(path: Path) -> Any:
    """Parse a JSON file.

    Args:
        path: File to read.

    Returns:
        The parsed value.
    """
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data: Any, indent: int = 2) -> None:
    """Write `data` as JSON with a trailing newline, replacing the file in one step.

    The file is written beside the target and renamed over it, so an interrupted run never
    leaves a half-written data file for the next commit to pick up.

    Args:
        path: File to write.
        data: JSON-serializable value.
        indent: Indent width; the cycling files use 1 to keep their diffs small.
    """
    tmp = path.with_name(f".{path.name}.tmp")
    tmp.write_text(json.dumps(data, indent=indent) + "\n", encoding="utf-8")
    os.replace(tmp, path)
    log.info("Wrote %s", path.name)


def load_yaml(path: Path) -> Any:
    """Parse a YAML file.

    Args:
        path: File to read.

    Returns:
        The parsed value.
    """
    return yaml.safe_load(path.read_text(encoding="utf-8"))


@cache
def site_config() -> dict:
    """Return _config.yml, parsed once per run."""
    return load_yaml(CONFIG)


@dataclass(frozen=True)
class Profile:
    """Josh's account ids on the services the scripts read, as set in _config.yml."""

    github: str
    orcid: str
    scholar: str


def profile() -> Profile:
    """Return the GitHub, ORCID, and Google Scholar ids from _config.yml.

    The site's social links use the same keys, so the scripts and the pages can't disagree.

    Raises:
        KeyError: If _config.yml is missing one of the ids.
    """
    config = site_config()
    return Profile(
        github=str(config["github_username"]),
        orcid=str(config["orcid_id"]),
        scholar=str(config["scholar_userid"]),
    )

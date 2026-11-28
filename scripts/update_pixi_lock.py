#!/usr/bin/env python3
"""Open a pull request when `pixi update` changes pixi.lock.

Dependabot does not update pixi.lock, so a monthly workflow runs `pixi update` and then this
script, which commits the new lock to a branch, opens a PR, and starts the build and checks on it.

Usage:
    pixi update && python scripts/update_pixi_lock.py        # say what would happen
    pixi update && python scripts/update_pixi_lock.py --pr   # commit, push, and open the PR (CI)
"""

import argparse
import logging
import sys
from pathlib import Path

from sitelib.gitpr import open_pr, open_pr_branch, run
from sitelib.paths import ROOT

log = logging.getLogger(__name__)

PREFIX = "auto/pixi-lock-"
LOCK = ROOT / "pixi.lock"


def main() -> int:
    """Open the PR if the lock changed and no earlier update PR is still open.

    Returns:
        Process exit code.
    """
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--pr", action="store_true", help="commit the lock to a new branch, push it, and open a PR")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    # Only a tracked lock that differs from HEAD counts; an untracked file is not an update.
    if not run("git", "diff", "--name-only", "HEAD", "--", str(LOCK)).strip():
        log.info("pixi.lock is up to date.")
        return 0
    if not args.pr:
        log.info("pixi.lock changed. Run with --pr to open a pull request.")
        return 0
    earlier = open_pr_branch(PREFIX)
    if earlier:
        log.info("An earlier lock update is still open on %s; skipping.", earlier)
        return 0
    stat = run("git", "diff", "--stat", "--", str(LOCK)).strip()
    body = (
        "Monthly `pixi update`: newer builds of the packages named in `pixi.toml`, within its version "
        "ranges.\n\nThe build and checks run on this branch; merge when they pass.\n\n```\n" + stat + "\n```"
    )
    open_pr(PREFIX, [Path(LOCK)], "build(deps): update pixi.lock", "Update pixi.lock", body)
    return 0


if __name__ == "__main__":
    sys.exit(main())

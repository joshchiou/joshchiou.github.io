"""Commit changed files to a new branch, open a PR with `gh`, and start its checks.

A PR opened with the workflow's GITHUB_TOKEN starts no `pull_request` workflows, so the build and
checks would never run on it. `workflow_dispatch` is the exception GitHub allows, so after opening
the PR this dispatches the build-and-check workflow on the PR's branch; its result shows on the PR.
"""

import logging
import subprocess
import time
from pathlib import Path

log = logging.getLogger(__name__)

BASE = "master"
CHECKS_WORKFLOW = "deploy.yml"


def run(*cmd: str) -> str:
    """Run a command, fail on a non-zero exit, and return its stdout."""
    return subprocess.run(cmd, check=True, capture_output=True, text=True).stdout


def open_pr_branch(prefix: str) -> str | None:
    """Return the branch of an open PR whose branch starts with `prefix`, if there is one.

    Args:
        prefix: Branch prefix the script uses, such as `auto/new-publications-`.

    Returns:
        The branch name, or None when no such PR is open.
    """
    out = run("gh", "pr", "list", "--state", "open", "--json", "headRefName", "--jq", ".[].headRefName")
    return next((b for b in out.split() if b.startswith(prefix)), None)


def open_pr(prefix: str, paths: list[Path], commit_message: str, title: str, body: str) -> str:
    """Commit `paths` to a new branch, push it, open a PR against master, and start its checks.

    Args:
        prefix: Branch prefix; a Unix timestamp is appended.
        paths: Files to commit.
        commit_message: Commit message.
        title: PR title.
        body: PR description (Markdown).

    Returns:
        The new branch name.
    """
    branch = f"{prefix}{int(time.time())}"
    run("git", "checkout", "-b", branch)
    run("git", "add", *map(str, paths))
    # Name the paths so nothing else that happens to be staged goes into the commit.
    run("git", "commit", "-m", commit_message, "--", *map(str, paths))
    run("git", "push", "-u", "origin", branch)
    url = run("gh", "pr", "create", "--title", title, "--body", body, "--base", BASE, "--head", branch).strip()
    log.info("Opened %s", url)
    run("gh", "workflow", "run", CHECKS_WORKFLOW, "--ref", branch)
    log.info("Started %s on %s", CHECKS_WORKFLOW, branch)
    return branch

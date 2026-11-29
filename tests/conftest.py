"""Shared setup for the tests: paths, the page list, and one static server and browser per run.

The browser tests read the built site in _site, or the build named by SITE_DIR. On GitHub a missing
build or a missing browser library is an error, not a skip, so a broken environment cannot pass.
"""

import functools
import http.server
import os
import re
import sys
import threading
from collections.abc import Iterator
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SITE = Path(os.environ.get("SITE_DIR", ROOT / "_site"))
ON_CI = bool(os.environ.get("GITHUB_ACTIONS"))
BUILT = (SITE / "index.html").exists()
sys.path.insert(0, str(ROOT / "scripts"))

# Applied by the browser test modules as `pytestmark`.
needs_site = pytest.mark.skipif(not BUILT and not ON_CI, reason="site not built")

PAGES = sorted(
    "/" + str(p.relative_to(SITE)).removesuffix("index.html")
    for p in SITE.rglob("*.html")
    if p.relative_to(SITE).parts[0] != "assets" and not p.name.startswith("google")
)
# Analytics and citation badges are third-party code, not site features.
THIRD_PARTY = re.compile(r"https?://([^/]*\.)?(goatcounter\.com|gc\.zgo\.at|cloudfront\.net|altmetric\.com)/")
# Local files a page requests on purpose knowing they may not exist: the gallery probes for photos.
EXPECTED_MISSING = re.compile(r"/assets/img/projects/fun/travel/travel-\d+\.webp$")


def pytest_configure(config: pytest.Config) -> None:
    """Fail the run on GitHub when there is no built site to test."""
    if ON_CI and not BUILT:
        raise pytest.UsageError(f"{SITE} has no index.html; build the site before running the tests")


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    """Static file handler that does not log each request."""

    def log_message(self, *args: object) -> None:
        pass


@pytest.fixture(scope="session")
def base_url() -> Iterator[str]:
    """Serve the built site on a free local port for the whole run."""
    handler = functools.partial(QuietHandler, directory=str(SITE))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_address[1]}"
    server.shutdown()


@pytest.fixture(scope="session")
def browser() -> Iterator[object]:
    """Launch one Chromium for the whole run (CHROMIUM_PATH picks a specific binary)."""
    if ON_CI:
        import playwright.sync_api as playwright
    else:
        playwright = pytest.importorskip("playwright.sync_api")
    with playwright.sync_playwright() as p:
        path = os.environ.get("CHROMIUM_PATH")
        b = p.chromium.launch(executable_path=path) if path else p.chromium.launch()
        yield b
        b.close()

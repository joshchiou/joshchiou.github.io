"""Front-end checks on the built site: structured data, cache busting, responsive images, icons,
narrow and dark pages, a run with the CDN unreachable, the search palette, the menu, layout shift.

Runs against _site, or the build named by SITE_DIR. Same setup as test_interactive.py:
    python3 -m pytest tests/test_frontend.py
"""

import functools
import hashlib
import http.server
import json
import os
import re
import threading
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SITE = Path(os.environ.get("SITE_DIR", ROOT / "_site"))

yaml = pytest.importorskip("yaml")
playwright = pytest.importorskip("playwright.sync_api")
pytestmark = pytest.mark.skipif(not (SITE / "index.html").exists(), reason="site not built")

PAGES = sorted(
    "/" + str(p.relative_to(SITE)).removesuffix("index.html")
    for p in SITE.rglob("*.html")
    if p.relative_to(SITE).parts[0] not in ("assets", ".pixi") and not p.name.startswith("google")
)
THIRD_PARTY = re.compile(r"https?://([^/]*\.)?(goatcounter\.com|gc\.zgo\.at|cloudfront\.net|dimensions\.ai|altmetric\.com)/")
CDN = re.compile(r"https?://(cdn\.jsdelivr\.net|cdnjs\.cloudflare\.com|unpkg\.com)/")
# Pages may probe for travel photos that don't exist yet.
EXPECTED_MISSING = re.compile(r"/assets/img/projects/fun/travel/travel-\d+\.webp$")


def html(path):
    return (SITE / path.lstrip("/") / ("index.html" if path.endswith("/") else "")).read_text()


# ---------------------------------------------------------------- static checks


@pytest.mark.parametrize("path", PAGES)
def test_structured_data_parses(path):
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html(path), re.S):
        json.loads(block)


def test_main_css_is_cache_busted_by_its_sources():
    sources = sorted(p for p in (ROOT / "_sass").rglob("*") if p.is_file())
    sources += [ROOT / "assets" / "css" / "main.scss", ROOT / "_data" / "icons.yml"]
    digest = hashlib.md5(b"".join(p.read_bytes() for p in sources)).hexdigest()
    assert digest != hashlib.md5(b"").hexdigest()
    assert f"/assets/css/main.css?{digest}" in html("/")


def test_profile_photo_has_responsive_webp():
    page = html("/")
    assert re.search(r'<source[^>]+srcset="[^"]*prof_pic-480\.webp 480w', page)


def icon_classes_used():
    """Icon class pairs in the built pages and site scripts, e.g. ('fa-solid', 'fa-dna')."""
    text = "".join(p.read_text() for p in SITE.rglob("*.html") if p.relative_to(SITE).parts[0] != ".pixi")
    text += "".join(p.read_text() for p in (SITE / "assets" / "js").rglob("*.js") if "search" not in p.parts)
    pairs = set()
    for cls in re.findall(r'class="([^"]*)"', text):
        names = cls.split()
        for prefix in ("fa-solid", "fa-regular", "fa-brands", "ti", "ai"):
            if prefix in names:
                stem = "fa" if prefix.startswith("fa-") else prefix
                pairs |= {(prefix, n) for n in names if n.startswith(stem + "-") and n not in SIZE_CLASSES}
    return pairs


SIZE_CLASSES = {"fa-solid", "fa-regular", "fa-brands", "fa-xs", "fa-sm", "fa-lg", "fa-2x", "fa-fw"}


def test_every_icon_on_the_site_has_a_glyph():
    icons = yaml.safe_load((ROOT / "_data" / "icons.yml").read_text())
    used = icon_classes_used()
    assert used, "no icons found; the class pattern is out of date"
    missing = sorted(f"{s} {n}" for s, n in used if n not in (icons.get(s) or {}))
    assert missing == [], f"add these to _data/icons.yml: {missing}"


def test_no_icon_fonts_are_shipped():
    # The only font files are the self-hosted text face (Inter, _sass/site/_fonts.scss).
    fonts = [p.name for p in SITE.joinpath("assets").rglob("*") if p.suffix in (".woff", ".woff2", ".ttf", ".eot")]
    assert sorted(fonts) == ["inter-greek.woff2", "inter-latin-ext.woff2", "inter-latin.woff2"]


# ---------------------------------------------------------------- browser checks


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@pytest.fixture(scope="module")
def base_url():
    handler = functools.partial(QuietHandler, directory=str(SITE))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_address[1]}"
    server.shutdown()


@pytest.fixture(scope="module")
def browser():
    with playwright.sync_playwright() as p:
        path = os.environ.get("CHROMIUM_PATH")
        b = p.chromium.launch(executable_path=path) if path else p.chromium.launch()
        yield b
        b.close()


@pytest.fixture
def open_page(browser, base_url):
    """open_page(path, width=1280, theme=None, block_cdn=False) -> (page, problems)"""
    contexts = []

    def make(path, width=1280, theme=None, block_cdn=False):
        ctx = browser.new_context(viewport={"width": width, "height": 900})
        contexts.append(ctx)
        ctx.route(THIRD_PARTY, lambda r: r.abort())
        if block_cdn:
            ctx.route(CDN, lambda r: r.abort())
        if theme:
            ctx.add_init_script(f"localStorage.setItem('theme', '{theme}')")
        page = ctx.new_page()
        problems = []
        page.on("pageerror", lambda e: problems.append(f"JavaScript error: {e}"))
        page.on(
            "response",
            lambda r: r.url.startswith(base_url)
            and r.status >= 400
            and not EXPECTED_MISSING.search(r.url)
            and problems.append(f"{r.status} for {r.url[len(base_url):]}"),
        )
        page.goto(base_url + path, wait_until="load")
        page.wait_for_timeout(300)
        return page, problems

    yield make
    for ctx in contexts:
        ctx.close()


@pytest.mark.parametrize("path", PAGES)
def test_no_sideways_scroll_at_320px(open_page, path):
    page, problems = open_page(path, width=320)
    overflow = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
    assert overflow <= 0, f"{path} is {overflow}px wider than a 320px screen"
    assert problems == []


@pytest.mark.parametrize("path", PAGES)
def test_dark_theme_pages_load_cleanly(open_page, path):
    page, problems = open_page(path, theme="dark")
    assert page.evaluate("document.documentElement.getAttribute('data-theme')") == "dark"
    assert problems == []


@pytest.mark.parametrize("path", PAGES)
def test_pages_work_with_the_cdn_unreachable(open_page, path):
    page, problems = open_page(path, width=390, block_cdn=True)
    assert problems == []
    assert page.locator("main").is_visible()
    page.locator(".navbar-toggler").click()
    page.wait_for_timeout(500)
    assert page.locator("#navbarNav a.nav-link", has_text="publications").is_visible()


@pytest.mark.parametrize("width,collapsed", [(390, True), (700, True), (800, False), (1280, False)])
def test_menu_button_below_768px(open_page, width, collapsed):
    page, problems = open_page("/cv/", width=width)
    assert page.locator(".navbar-toggler").is_visible() is collapsed
    if collapsed:
        page.locator(".navbar-toggler").click()
        page.wait_for_timeout(500)
        assert page.locator("#search-toggle").inner_text().strip() == "search"
        page.locator("#navbarNav a.nav-link", has_text="publications").click()
        page.wait_for_url("**/publications/")
    else:
        assert page.locator("#search-toggle").inner_text().strip() == "ctrl k"
    assert problems == []


def test_theme_toggle_says_which_theme_is_on(open_page):
    page, problems = open_page("/")
    labels = []
    for _ in range(3):
        page.click("#light-toggle")
        labels.append(page.get_attribute("#light-toggle", "aria-label"))
    assert labels[:2] == ["Change theme, now light", "Change theme, now dark"]
    assert labels[2].startswith("Change theme, now system")
    assert page.get_attribute("#light-toggle", "title") == "Change theme"
    assert problems == []


def test_search_palette_loads_on_first_use(open_page):
    page, problems = open_page("/")
    requests = []
    page.on("request", lambda r: requests.append(r.url))
    page.wait_for_timeout(300)
    assert page.evaluate("customElements.get('ninja-keys')") is None
    assert not any("/assets/js/search" in u for u in requests)

    page.click("#search-toggle")
    page.wait_for_function("document.querySelector('ninja-keys').visible === true", timeout=10000)

    # Papers are in the index.
    page.keyboard.type("UK Biobank")
    page.wait_for_timeout(300)
    sections = page.evaluate("document.querySelector('ninja-keys')._actionMatches.map(a => a.section)")
    assert "Publications" in sections

    # Nothing found: a message, and a status for screen readers.
    page.keyboard.press("Control+A")
    page.keyboard.type("zzqqxxj")
    page.wait_for_timeout(300)
    shadow = "document.querySelector('ninja-keys').shadowRoot"
    assert "No results" in page.evaluate(f"{shadow}.querySelector('.no-results').textContent")
    assert "No results" in page.evaluate(f"{shadow}.querySelector('[role=status]').textContent")
    assert page.evaluate(f"{shadow}.querySelector('[role=dialog]') !== null")

    # Esc closes it and focus goes back to the button that opened it.
    page.keyboard.press("Escape")
    page.wait_for_timeout(200)
    assert page.evaluate("document.querySelector('ninja-keys').visible") is False
    assert page.evaluate("document.activeElement.id") == "search-toggle"
    assert problems == []


def test_search_shortcut_opens_the_palette_before_it_has_loaded(open_page):
    page, problems = open_page("/cv/")
    page.keyboard.press("Control+k")
    page.wait_for_function("document.querySelector('ninja-keys').visible === true", timeout=10000)
    page.keyboard.type("publications")
    page.wait_for_timeout(300)
    page.keyboard.press("Enter")
    page.wait_for_url("**/publications/", timeout=5000)
    assert problems == []


def test_search_placeholder_and_group_labels_meet_contrast(open_page):
    for theme in ("light", "dark"):
        page, _ = open_page("/", theme=theme)
        page.click("#search-toggle")
        page.wait_for_function("document.querySelector('ninja-keys').visible === true", timeout=10000)
        colors = page.evaluate(
            """() => { const s = getComputedStyle(document.querySelector('ninja-keys'));
                 return [s.getPropertyValue('--ninja-placeholder-color'), s.getPropertyValue('--ninja-group-text-color'),
                         getComputedStyle(document.documentElement).getPropertyValue('--global-text-color-light')]; }"""
        )
        assert colors[0].strip() == colors[2].strip() and colors[1].strip() == colors[2].strip(), colors


def test_homepage_layout_shift_on_a_phone(browser, base_url):
    ctx = browser.new_context(viewport={"width": 390, "height": 800})
    ctx.route(THIRD_PARTY, lambda r: r.abort())
    # Web fonts swapping in shift text too, by an amount that depends on the network; leave them out
    # so this measures what the page itself controls: space reserved for images.
    ctx.route(re.compile(r"https://fonts\.(googleapis|gstatic)\.com/"), lambda r: r.abort())
    # Slow images down so they arrive after the text, as on a phone network.
    ctx.route(re.compile(r"\.(webp|jpg|png)(\?|$)"), lambda r: (threading.Event().wait(0.4), r.continue_()))
    page = ctx.new_page()
    page.add_init_script(
        """window.__cls = 0; new PerformanceObserver(l => { for (const e of l.getEntries())
           if (!e.hadRecentInput) window.__cls += e.value; }).observe({ type: 'layout-shift', buffered: true });"""
    )
    page.goto(base_url + "/", wait_until="load")
    page.wait_for_timeout(1500)
    cls = page.evaluate("window.__cls")
    ctx.close()
    assert cls < 0.1, f"layout shift {cls:.3f}"

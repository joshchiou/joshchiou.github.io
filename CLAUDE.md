# CLAUDE.md

Josh Chiou's personal academic website: an al-folio Jekyll fork, deployed to GitHub Pages.
This file is the starting point for a new session; the guides below hold the detail.

## Read first

- [docs/site-guide.md](docs/site-guide.md): every page, the file that feeds it, the automation, and
  recipes for common changes (new paper, news item, talk, repo, project).
- [docs/design.md](docs/design.md): typeface, colors, components, image rules, illustration palette,
  accessibility checks.
- [docs/writing-style.md](docs/writing-style.md): voice, naming, punctuation, and patterns for each
  kind of text.
- [docs/STATUS.md](docs/STATUS.md): what is live, what is open, and who it waits on. Rewritten at
  the end of each session with the `handoff` skill (repo rules in `.claude/handoff-inputs.md`).
- [docs/DECISIONS.md](docs/DECISIONS.md): append-only log of decisions and why the alternatives
  were rejected. Check it before changing something that looks odd.

**Visuals:** Josh likes the site's figures, photos, and graphics as they are. Don't replace,
restyle, dim, or decorate them, and don't add drawn illustrations, without asking first (D-023,
D-025). Bug fixes to how they load or lay out are fine.

Two writing rules apply to all visible text, docs, and commit messages:

1. **American English** (analyze, color, modeling, gray, traveled).
2. **No em dashes.** Rewrite with a comma, colon, parentheses, or a new sentence. En dashes only in
   number ranges. `grep -rn "—" _pages _projects _news _data _includes _layouts _config.yml _bibliography assets/js`
   should come back empty.

## What this is

Customized fork of [al-folio](https://github.com/alshedivat/al-folio). Content lives in:

- `_pages/about.md`: landing page content
- `_data/cv.yml`: CV data (experience, education, talks, skills, awards)
- `_bibliography/papers.bib`: all publications (jekyll-scholar)
- `_news/*.md`: news items shown on the about page
- `_projects/*.md`: project cards and pages (`work_` and `fun_` prefixes)
- `_data/repositories.yml`, `_data/contributions.yml`: code page repos and open-source PRs
- `_data/research_themes.yml`, `_data/press.yml`: homepage theme cards, press list
- `_data/github_stats.json`, `_data/scholar_stats.json`: auto-updated by GitHub Actions
- `_data/cycling_*.json`: from Apple Health via `scripts/cycling_data.py` (docs/cycling-data.md)
- `_data/travel_countries.yml`, `_data/travel_cities.yml`: from the Timeline script, then hand-edited

Template-level files (`_sass/`, `_layouts/`, `_includes/`) are mostly upstream
al-folio. Customized ones: `_layouts/bib.liquid` (thumbnails, TL;DRs, badges), `_layouts/page.liquid`
(image credit line), `_layouts/about.liquid`, `_includes/head.liquid` (JSON-LD, Google verification),
`_includes/metadata.liquid` (page titles, `og_image`), `_includes/publication_meta.liquid`, and the
new includes `research_themes.liquid`, `talks.liquid`, `press.liquid`, `scripts.liquid`.

**Styles:** the site's own Sass is in `_sass/site/`, one partial per page or component (tokens,
global, cards, home, publications, code, cv, one per project page, print, icons); `_sass/_custom.scss`
is only the import list, and its order matters. `_base.scss` is upstream al-folio as released.

**Scripts:** `_includes/scripts.liquid` loads everything, deferred: jQuery and Bootstrap from
`assets/js/` (so the menu works without the CDN), the libraries a page lists in front matter
(`libs: [echarts]`), `assets/js/site.js` (code every page runs), then the page's own files
(`scripts: [cycling]` loads `assets/js/pages/cycling.js`). Write new code in those files, not
inline, so it is cache-busted. The Ctrl+K palette and its index (`assets/js/search-data.js`) load
on first use.

**Icons:** no icon fonts. `<i class="fa-solid fa-dna">`, `ti ti-*` and `ai ai-*` classes draw SVG
glyphs listed in `_data/icons.yml`; a new icon needs an entry there (`tests/test_frontend.py` checks).

## Tagline

Places to update together when role/focus changes:

1. `_pages/about.md` subtitle, front-matter description, and first paragraph
2. `_config.yml` description (meta tag)
3. `_includes/head.liquid` JSON-LD `jobTitle` and WebSite `description`
4. `_data/cv.yml` current role (add a `roles` entry, keep the previous one)
5. `assets/img/og-image.svg` (social preview), then `pixi run -e figures python scripts/render_og_image.py`
   to regenerate `og-image.png` (set `CHROMIUM_PATH` if Playwright's browser isn't installed)

## Build

Every tool comes from a lockfile: Ruby, Node, and Python from `pixi.lock` (environments in
`pixi.toml`), gems from `Gemfile.lock`, PurgeCSS and Prettier from `package-lock.json`. No
`pip install`, no global npm packages.

```bash
pixi run -e ci bundle config set --local path vendor/bundle   # once, as CI does
pixi run -e ci bundle install      # first time, and after Gemfile changes
pixi run -e ci npm ci              # first time, and after package.json changes
pixi run -e ci bundle exec jekyll serve                     # local dev at http://localhost:4000
pixi run -e ci bundle exec jekyll build --strict_front_matter  # production build check
# "invalid byte sequence in US-ASCII" from bibtex-ruby: export LANG=C.UTF-8 LC_ALL=C.UTF-8 first
pixi run -e ci npx purgecss -c purgecss.config.js   # the deploy ships purged CSS; test that
pixi run -e ci python scripts/check_site.py         # every number against its source file
pixi run -e ci python -m playwright install chromium   # once, for the browser tests and the CV PDF
pixi run -e ci python -m pytest tests               # unit and browser tests
pixi run -e data python scripts/check_sri.py        # CDN integrity hashes
```

Environments: `site` (Jekyll), `data` (data and check scripts), `ci` (build, checks, tests, CV
PDF), `figures` (card art, image prep), `scholar-local` (the `scholarly` fallback), `dev`
(`actionlint`). The "Build, check, and deploy" workflow (`deploy.yml`) builds once with
`--strict_front_matter`, runs `check_site.py`, the tests (browser tests on the purged CSS), and an
offline link check on that build, then deploys exactly that build; on PRs it stops after the
checks. `check_sri.py` and `check_preprints.py` call outside services, so they run weekly in
"External checks" instead of on PRs. See "Automation" in docs/site-guide.md. Publication counts come from `papers.bib` at build time (`_plugins/publication-stats.rb`,
top journals listed in `top_journals` in `_config.yml`); never hardcode a count in a template.

Or with Docker, which builds this repo's `Dockerfile` (Ruby 3.3 and `Gemfile.lock`, as in CI;
ImageMagick comes from Debian rather than `pixi.lock`):

```bash
docker compose up
```

**Scripts:** flat files in `scripts/`, run as `python scripts/<name>.py`. Shared code lives in
`scripts/sitelib/` (paths, the one BibTeX reader, data files, HTTP with retries, opening a PR);
the GitHub, ORCID, and Scholar ids come from `_config.yml`.

**CV PDF:** `assets/pdf/CV.pdf` is not committed. The deploy workflow renders `/cv/` to PDF with
`scripts/build_cv_pdf.py` (Playwright + Chromium), so it always matches `_data/cv.yml`. Print layout
lives in `_sass/site/_print.scss`. To preview locally after a build:
`pixi run -e ci python scripts/build_cv_pdf.py --out ~/CV.pdf` (set `CHROMIUM_PATH` if needed).

## Data pipelines

**Cycling:** Apple Health, not Strava (its API became paid in June 2026; D-018). An iPhone
Shortcut posts each Apple Watch ride to the "Add Ride" workflow; a periodic Health export run
through `scripts/cycling_data.py import-health` adds elevation and fills gaps. Rides through
2026-06-21 are a frozen Strava archive. Setup and instructions: docs/cycling-data.md. Never
commit a Health export.

**Travel:** export the JSON on the phone (Google Maps → your profile → Timeline → ⋮ → Export
Timeline data; Timeline lives on the device, so this can't be automated), then run
`scripts/parse_location_history.py [--dry-run] /path/to/export.json`. iOS and Android exports
both work. It only appends places missing from `_data/travel_countries.yml` and
`_data/travel_cities.yml`, so hand edits survive (see docs/DECISIONS.md D-013). New countries need
a `continent` added by hand; review new cities and delete noise, which stays deleted because
proposed cities are remembered in `scripts/.travel_seen.json` (gitignored). Geocodes via Nominatim,
cached in `scripts/.geocode_cache.json` (gitignored; first run ~5 min at 1 req/sec). Never commit
the export itself.

**Scholar stats** (citations, h-index, i10-index): `scripts/update_scholar.py` via `.github/workflows/update-scholar.yml` (weekly).
Google Scholar blocks GitHub Actions runners, so the workflow reads the profile through SerpAPI
(Google Scholar Author API) using the `SERPAPI_KEY` repo secret; the free plan covers a weekly
run. Without the key the script falls back to `scholarly` (`pixi run -e scholar-local`), which only
works off CI. On a failed fetch the script exits non-zero and leaves `_data/scholar_stats.json`
unchanged, so a red run means stale numbers. A lower count than last week is written as
Scholar reports it (Scholar merges duplicate records), with a warning in the run log. The GitHub
stats script follows the same rule: any failed request fails the run and writes nothing.

**Refresh chain:** the Scholar, GitHub stats, and Add Ride workflows push with `GITHUB_TOKEN`, which
doesn't trigger push-based workflows, so `deploy.yml` also runs on `workflow_run` after each of
them succeeds. New data workflows that should update the live site must be added to that list.
Each data workflow runs `check_site.py` on the new data before it pushes. Add Ride has no
concurrency group (GitHub would drop all but the newest pending ride); each run adds its ride to
the latest master and, if another run pushed first, fetches and adds it again.

**New publications:** `scripts/update_publications.py` (weekly) opens a PR with ORCID works whose
DOI and title aren't already in `papers.bib` or `scripts/publication_ignore.txt`, and skips the
week while an earlier one is still open. PRs opened by a workflow start no PR checks, so the
script dispatches the build-and-check workflow on the PR branch (`scripts/sitelib/gitpr.py`). Preprint versions with different titles still appear: to
reject one, close the PR and add its DOI to the ignore list so it doesn't come back. Needs repo setting "Allow GitHub Actions to create and approve
pull requests" (Settings → Actions → General).

**Publication metadata:** run the "Enrich Publication Metadata" workflow (manual trigger) to
add missing `abstract`, `pmid`, and open-access `pdf` fields from Europe PMC via
`scripts/enrich_bib.py`; it opens a PR. Selected papers also carry a hand-written `tldr`
(plain-language summary) and a `preview` image path. Every paper names its topics in a `themes` field (ids from
`_data/publication_themes.yml`) for the theme filter on /publications/.

## Homepage and publications data

- `_data/research_themes.yml`: the three research theme cards on the homepage
- `_data/press.yml`: media coverage listed on /publications/ (newest first)
- `_data/cv.yml` "Talks & Presentations": also rendered on /publications/; add slides/video
  links as `linkitems` (`linkname: slides`, `link: https://doi.org/...`)
- `contact_note` in `_config.yml`: text under the homepage social icons

## Talk slides (Zenodo)

Slides are archived on Zenodo (DOI, permanent), not committed to this public repo.
`scripts/zenodo_deposit.py META.json slides.pdf` creates a **draft** only; Josh publishes it.
Metadata lives in `docs/talks/*.zenodo.json`. Needs `ZENODO_TOKEN` (deposit:write scope) and
`zenodo.org` allowed in the environment's network settings. Get employer clearance before
posting any deck: the EASD 2026 deck (© Lilly) is not cleared and must not be uploaded.
The Festival of Genomics 2025 deck is **on hold** (Josh, Oct 2026): do not upload until he says so.

## Bib keys for key papers

- `chiou2021interpreting`: T1D and exocrine pancreas, _Nature_ 2021
- `chiou2021single`: islet scATAC-seq, 2021
- `sun2023plasma`: UKB-PPP, _Nature_ 2023
- `intact2025multi`: Multi-INTACT methods paper
- SURMOUNT-5 proteomics: not yet published; see "Pending" in docs/site-guide.md for what to do when it is

## Don't touch unless re-templating

- `_sass/*.scss`: al-folio CSS (upstream; `_cv.scss` and `_themes.scss` keep older edits). Put
  site styles in the matching `_sass/site/` partial.
- `_config.yml` third_party_libraries block: library versions and integrity hashes. If you must
  change one, run `scripts/check_sri.py`; a wrong hash silently disables the library.
- `theme.js` is deferred, so inline scripts must read `data-theme` from `<html>` (set by the inline
  snippet in `head.liquid`) instead of calling `determineComputedTheme()` (D-016).
- `bin/entry_point.sh`: the Docker container's start script (upstream)
- `assets/js/search/` is the vendored ninja-keys palette with commented site fixes in
  `ninja-action.min.js` (long titles), `ninja-keys.min.js` (screen-reader roles, "No results") and
  `ninja-header.min.js` (input label); reapply them if the library is ever updated.

## Project card images

Each project card has a 16:10 image set via `img:` in its frontmatter, in `assets/img/projects/work/`
and `assets/img/projects/fun/`:

- Paper cards use cropped panels from Josh's papers: T1D uses the Manhattan plot (Chiou 2021
  _Nature_ Fig. 1a), islet the scATAC UMAP, UKB-PPP the pQTL map. The same crops serve as
  `preview` thumbnails in `papers.bib`; other selected papers' thumbnails are in
  `assets/img/publication_preview/`.
- Lilly, Pfizer, and Home Assistant are drawn by `scripts/render_project_art.py` from synthetic data
  (no real results; the Lilly and Pfizer cards say so in their credit line).
- Travel is drawn by `scripts/render_travel_card.py` from the travel data files. Re-run it after
  editing them.
- Homepage research theme images are separate 5:2 two-panel composites in
  `assets/img/research_themes/` (see docs/design.md); the clinical trial one comes from
  `render_project_art.py`.
- `img_credit:` in a project's frontmatter adds a "Card image: …" attribution line at the bottom of
  its page. Every figure taken from a paper needs one.
- `og_image:` points at a JPG copy in `assets/img/projects/og/` (social sites don't read WebP/SVG
  reliably). Regenerate it when the card image changes.

To replace a card image with a photo:

1. Run `pixi run -e figures python scripts/prep_images.py /path/to/source assets/img/projects/work/` (or `fun/`)
2. Update the `img:` field in the project's `_projects/*.md` frontmatter
3. Optionally add `img_position: top` (or `center`, `bottom`) to control cropping via CSS `object-position`

`prep_images.py` writes one WebP per photo. The build makes 480/800/1400px copies only for JPG, PNG,
and GIF files (today the profile photo).

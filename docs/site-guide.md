# Site guide

How joshchiou.github.io is put together: what each page shows, which file feeds it, and where to
make common changes. For visual design see [design.md](design.md). For writing rules see
[writing-style.md](writing-style.md).

## Pages

The site is an [al-folio](https://github.com/alshedivat/al-folio) Jekyll fork. The navigation bar
lists four pages in this order; the name in the top-left corner links to the homepage.

| Page             | URL              | Source                                            | Fed by                                                                                                                                                                       |
| ---------------- | ---------------- | ------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| About (homepage) | `/`              | `_pages/about.md`, `_layouts/about.liquid`        | bio text in `about.md`, `_data/research_themes.yml`, `_data/scholar_stats.json`, selected papers in `papers.bib`, `_news/`, social links and `contact_note` in `_config.yml` |
| Publications     | `/publications/` | `_pages/publications.md`                          | `_bibliography/papers.bib`, talks from `_data/cv.yml`, `_data/press.yml`                                                                                                     |
| Projects         | `/projects/`     | `_pages/projects.md`, `_includes/projects.liquid` | `_projects/*.md`                                                                                                                                                             |
| Code             | `/code/`         | `_pages/code.md`                                  | `_data/github_stats.json`, `_data/repositories.yml`, `_data/contributions.yml`                                                                                               |
| CV               | `/cv/`           | `_pages/cv.md`, `_layouts/cv.liquid`              | `_data/cv.yml`; the PDF is rendered from this page at deploy time                                                                                                            |

Two pages are reachable but not in the navigation bar: `/news/` (full news archive) and the 404 page.

### Homepage, top to bottom

1. Name, tagline (`subtitle` in `about.md` front matter), and profile photo.
2. Bio: two short paragraphs.
3. Stats (publications, citations, h-index) and one CTA row: Publications, CV (the `/cv/` page),
   and a quiet PDF link. The numbers are in the static HTML; the count-up animation only plays in
   a visible tab and always ends on the real number.
4. **research**: three theme cards from `_data/research_themes.yml`, each linking to a project,
   with a 5:2 image from `assets/img/research_themes/`.
5. **selected publications**: entries in `papers.bib` with `selected = {true}`.
6. **news**: the five most recent scientific, speaking, career, and scientific-software items from
   `_news/`. Items with `homepage: false` (Home Assistant work) are left out here but stay on `/news/`.
7. Contact: social icons and `contact_note` from `_config.yml`.

### Publications page, top to bottom

1. Publication count, counted from `papers.bib` at build time by `_plugins/publication-stats.rb`
   (`_includes/publication_meta.liquid`). Preprints count until they're published; the PhD thesis
   is listed but not counted (`counted = {false}`). Never type a count into a template; see
   [D-014](DECISIONS.md#d-014-publication-counts-come-from-papersbib-at-build-time).
2. Search box and two dropdowns on one line (`_includes/bib_search.liquid`,
   `assets/js/bibsearch.js`): "show" (all, selected, or first or co-first author) and "theme". The
   choices are kept in the query string, so a filtered view can be linked
   (`/publications/?show=selected`). There is no year filter; the list is already grouped by year. Themes are listed in
   `_data/publication_themes.yml`; each entry names its own in a `themes` field; untagged entries
   show under "other".
3. Every entry in `papers.bib`, newest first and grouped by year. Selected papers
   (`selected = {true}`) show their 4:3 `preview` thumbnail and one-sentence `tldr` here; they are
   a filter, not a second list
   ([D-022](DECISIONS.md#d-022-selected-papers-are-a-filter-on-the-publications-page-not-a-second-list)).
4. **Talks & Presentations**: read from the section of that name in `_data/cv.yml`.
5. **Press**: `_data/press.yml`, newest first.

### Code page, top to bottom

1. **Featured repositories** from `_data/repositories.yml`, with language tags, stars, and forks
   from `_data/github_stats.json`.
2. **Open-source contributions**: merged pull requests from `_data/contributions.yml`, with
   type and language filters.
3. A small GitHub card (name, handle, organizations) at the bottom. The page shows no follower,
   star, or repo totals ([D-026](DECISIONS.md#d-026-the-code-page-and-homepage-lead-with-work-not-activity-counts)).

### Projects

Each file in `_projects/` is one card and one page. The filename prefix sets the section:
`work_*.md` (category `work`) and `fun_*.md` (category `fun`). Fun cards are ordered by
`importance`, lower first. Work cards run the other way, newest first, so a new work project takes
the highest `importance`.

Every project page follows the same pattern:

1. A **TL;DR** box (`<div class="project-tldr">`) with one sentence.
2. Prose sections under `##` headings.
3. For work projects, a closing **Related:** line linking to a related project.
4. A "Card image: …" credit line, generated from `img_credit` in the front matter.

| Front matter                          | Purpose                                                                              |
| ------------------------------------- | ------------------------------------------------------------------------------------ |
| `title`, `description`                | Card title and one-line summary; the description is also the page's meta description |
| `img`                                 | 16:10 card image, also used on the page                                              |
| `img_credit`                          | Attribution line; required for any figure taken from a paper                         |
| `img_position`                        | Optional crop anchor: `top`, `center`, `bottom`, or any CSS `object-position` value  |
| `img_tag`                             | Short label laid over the card image (the synthetic illustrations use it)            |
| `figure`, `figure_alt`, `figure_wide` | Figure shown at the top of the page, its alt text, and `true` for full column width  |
| `disclaimer`                          | Note shown under the page title                                                      |
| `libs`, `scripts`                     | CDN libraries from `_config.yml` and files in `assets/js/pages/` the page loads      |
| `og_image`                            | Relative path to a JPG used for link previews                                        |
| `importance`                          | Sort order within the section (work: highest first; fun: lowest first)               |
| `category`                            | `work` or `fun`                                                                      |
| `related_publications`                | `true` to list cited papers at the bottom                                            |

The fun pages pull from their own data files: cycling from `_data/cycling_*.json` (see [cycling-data.md](cycling-data.md)), `bikes.yml`,
`featured_rides.yml`; cocktails from
`cocktail_recipes.yml`, `cocktail_bars.yml`, `cocktail_gallery.yml`; Home Assistant from `hass_layers.yml`,
`hass_stats.yml`; travel from `travel_countries.yml`, `travel_cities.yml`; Claire from
`claire.yml`, `claire_genetics.yml`.

## Automation

| Workflow                                | When                                                            | What it does                                                                                                                                                                                                         |
| --------------------------------------- | --------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Build, check, and deploy (`deploy.yml`) | Pull requests, push to master, manual, after each data workflow | Builds once (strict front matter), runs Prettier, `check_site.py`, PurgeCSS, the CV PDF, the tests in `tests/` (browser tests included) and an offline link check on that build; on master, deploys that exact build |
| Add Ride                                | When the iPhone Shortcut posts a finished ride                  | Adds it to `_data/cycling_rides.json`, rebuilds the cycling data, runs `check_site.py`, pushes ([cycling-data.md](cycling-data.md))                                                                                  |
| Update GitHub Stats                     | Tuesdays                                                        | Refreshes `_data/github_stats.json`, including stats for every repo in `repositories.yml`; any failed request fails the run and changes nothing                                                                      |
| Update Scholar Stats                    | Wednesdays                                                      | Refreshes `_data/scholar_stats.json` via SerpAPI (`SERPAPI_KEY` secret); a red run means stale numbers                                                                                                               |
| Discover New Publications               | Thursdays                                                       | Opens a PR with ORCID works missing from `papers.bib`, then starts Build, check, and deploy on its branch                                                                                                            |
| Enrich Publication Metadata             | Manual                                                          | Opens a PR adding abstracts, PMIDs, and open-access PDF links, then starts Build, check, and deploy on its branch                                                                                                    |
| External checks                         | Mondays, manual                                                 | `check_sri.py` and `check_preprints.py`, which call outside services, so they never fail an unrelated PR                                                                                                             |
| Lint                                    | Pull requests                                                   | Prettier (`npx prettier --check .`), the same check the deploy job runs                                                                                                                                              |
| Check for broken links                  | Mondays, manual                                                 | lychee on external links in the Markdown and HTML sources; outside sites fail on their own schedule, so it never runs on a pull request                                                                              |
| Update pixi.lock                        | First of each month, manual                                     | Re-solves `pixi.lock` (`scripts/update_pixi_lock.py --pr`) and opens a PR, then starts Build, check, and deploy on its branch                                                                                        |
| Lighthouse CI                           | After each deploy from master                                   | Performance, accessibility, and SEO scores for the live site                                                                                                                                                         |

Every workflow gets its tools from the lockfiles: `prefix-dev/setup-pixi` installs an
environment from `pixi.lock` (Ruby, Node, Python and its packages), then `bundle install` and
`npm ci` read `Gemfile.lock` and `package-lock.json`. Two exceptions, both pinned by version: Lint and
Lighthouse CI use `actions/setup-node`, and Lighthouse CI installs `@lhci/cli` at a fixed version.
Third-party actions are pinned by commit.

Generated data files, vendored files, and the historical notes in `docs/superpowers/` are listed in
`.prettierignore`. Sites that block bots, gated URLs, and Liquid expressions (which lychee would
read as literal paths) are listed in `.lycheeignore`. Run `pixi run -e ci npx prettier --write .` before
committing template or style changes.

`scripts/check_site.py` recomputes every number the site shows (publication and top-journal
counts, Selected papers, Scholar stats, the number of repo cards, travel, and cycling stats) from the source files and
compares it with the built HTML, so pages can't disagree with each other or with their data. It also
checks the data files themselves: duplicate bib keys or DOIs, missing fields, a top journal spelled
differently, an h-index that the citation count can't support, cities in countries that aren't
listed. Data that a workflow has stopped refreshing shows as a warning, not a failure. Run it after
a local build with `pixi run -e ci python scripts/check_site.py`. When you add a page that shows a number, add a
check for it.

`scripts/check_preprints.py` asks the bioRxiv/medRxiv API whether each preprint has been published
and fails if one has, since the entry should then be replaced by the journal version. It also
catches preprint DOIs that don't exist. It runs weekly in External checks, not on PRs.

`scripts/check_sri.py` downloads every CDN library in `_config.yml` and compares it with its
integrity hash. A wrong hash makes the browser refuse the script without any visible error; that is
how the cocktails and travel carousels stopped responding. Run it whenever you change a library's
URL or version; it also runs weekly in External checks.

`tests/test_interactive.py` loads every built page in headless Chromium and fails on JavaScript
errors, blocked scripts, or missing local files, then drives each interactive feature: the cocktails
and travel carousels, the travel map and bars, the cycling chart tabs and bike carousel, the Home
Assistant diagram, the code page filters, publication search, site search, the theme toggle, the
mobile menu, and the homepage count-up. When you add an interactive feature, add a test for it.
`tests/test_frontend.py` checks what visitors don't see directly: structured data that parses,
cache-busted `main.css`, responsive images, an SVG for every icon class, no sideways scroll at 320px,
clean pages in dark mode and with the CDN unreachable, the menu button below 768px, the search
palette (loads on first use, finds papers, "No results", focus back on close), the theme toggle's
label, and phone layout shift under 0.1. Set `SITE_DIR` to test a build outside `_site`.
Run everything locally with:

```bash
pixi run -e ci bundle exec jekyll build --strict_front_matter && pixi run -e ci npx purgecss -c purgecss.config.js
pixi run -e ci python scripts/check_site.py && pixi run -e data python scripts/check_sri.py
pixi run -e ci python -m pytest tests
```

Where jsDelivr is blocked (cloud sandboxes), set `CDN_FALLBACK=npm` to serve the CDN files from
the npm registry, and `CHROMIUM_PATH` to point at an installed Chromium.

Data workflows push with `GITHUB_TOKEN`, which does not trigger other workflows, so `deploy.yml`
lists each of them under `workflow_run`. Add any new data workflow to that list.

## Scripts

| Script                                                                                                                       | Use                                                                                                                                            |
| ---------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| `cycling_data.py`, `update_github.py`, `update_scholar.py`, `update_publications.py`, `enrich_bib.py`, `update_pixi_lock.py` | Run by the workflows above                                                                                                                     |
| `parse_location_history.py`                                                                                                  | Adds new places from a Google Maps Timeline export (run locally)                                                                               |
| `render_travel_card.py`                                                                                                      | Redraws the travel card map from the travel data                                                                                               |
| `render_project_art.py`                                                                                                      | Redraws the Lilly, Pfizer, and Home Assistant card illustrations                                                                               |
| `render_og_image.py`                                                                                                         | Renders `assets/img/og-image.png` (the site-wide link preview) from its SVG                                                                    |
| `prep_images.py`, `publish_images.sh`                                                                                        | Convert photos to WebP (one file per photo); publish gallery photos to GitHub releases from the untracked, git-ignored `assets/img/originals/` |
| `build_cv_pdf.py`                                                                                                            | Renders `/cv/` to PDF (the deploy workflow runs it)                                                                                            |
| `zenodo_deposit.py`                                                                                                          | Creates a Zenodo draft for talk slides; Josh publishes it                                                                                      |

## Common changes

**New paper.** Add the entry to `papers.bib` (or merge the weekly discovery PR), with a `themes`
field naming its ids from `_data/publication_themes.yml` (space-separated; leave it out for
"other"); `check_site.py` rejects unknown ids. For a selected
paper, add `selected = {true}`, a `cv_order`, a `tldr` (see the writing guide), and a 4:3 `preview`
image in `assets/img/publication_preview/`. Other fields that change the page: `altmetric = {true}`
shows the Altmetric badge, a `*` after a co-first author's name marks the shared first authorship,
`contribution` adds a "my part" line, `project_url` adds a "View project" button, and
`counted = {false}` lists an entry without counting it (the thesis).

**News item.** Add `_news/YYYY-MM-DD-slug.md` with `date` and `inline: true`, and
one or two sentences of inline HTML. Links use `target="_blank"`. The homepage shows scientific,
speaking, career, and scientific-software news; for hobby code (Home Assistant PRs) add
`homepage: false` so it stays on `/news/` and the code page only.

**Talk.** Add an item to the "Talks & Presentations" section of `_data/cv.yml`. Slides and video go
in `linkitems`. If the talk became a paper, name its bib key in `paper:`; the talk then stays
listed when a filter on /publications/ keeps that paper, and hides otherwise.

**Press mention.** Add to the top of `_data/press.yml`, with `paper:` in the same way.

**Repository on the code page.** Add `repo: owner/name` and a one-sentence `desc` to
`_data/repositories.yml`, ending with the role where it adds something ("Author." or "Maintainer."). Cards show two lines,
so keep it under about 60 characters. Repos owned by
`joshchiou` show the short name; others show `owner/name`. Language tags come from GitHub's language
breakdown (every language with at least 5% of the code, up to three), filled in by the weekly
Update GitHub Stats run; until it runs, a new card has none. Set `languages: [Python, R]` on an
entry to override what GitHub reports.

**New role or title.** Follow the tagline checklist in [CLAUDE.md](../CLAUDE.md), and add a news item.

**New project.** Copy an existing `_projects/` file of the same category, keep the page pattern
above, and make a 16:10 card image (see "Project card images" in CLAUDE.md).

## Pending: SURMOUNT-5 proteomics paper

The analysis code ([EliLillyCo/surmount5-proteomics](https://github.com/EliLillyCo/surmount5-proteomics))
and the results dashboard (surmount5-proteomics.lilly.com) are linked from the Lilly project page.
The page describes the dashboard as available, in Josh's wording; it may still ask for a reviewer
token until publication. When the paper is published:

1. Add it to `papers.bib` with `code` (the GitHub URL) and `website` (the dashboard URL) fields,
   `selected = {true}`, a `tldr`, and a `preview`.
2. Cite the paper on `_projects/work_lilly_proteomics.md`.
3. Remove the dashboard line from `.lycheeignore` so the link checker covers it.
4. Add a news item, and consider replacing the synthetic Lilly card illustration with a figure
   from the paper (with `img_credit`).

## History

`docs/superpowers/specs/` and `docs/superpowers/plans/` record earlier redesigns (April and May
2026). They explain past decisions but are not kept up to date; this guide and CLAUDE.md are.

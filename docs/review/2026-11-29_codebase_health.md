# Codebase health review, 2026-11-29

Snapshot: `9e35a4f` (branch `site-review-2026-11`, four commits ahead of the deployed `master`).
Mode: whole repo. Full reports, ledgers, the brief, the file lists, and the test log are in
[`2026-11-29_codebase_health/`](2026-11-29_codebase_health/).

| Role                | Tuple                          | Files read in full                 | Report                                                                              |
| ------------------- | ------------------------------ | ---------------------------------- | ----------------------------------------------------------------------------------- |
| Lead                | (Fable 5.2, xhigh, Enterprise) | 63 of 63 (5,206 lines)             | [lead_review.md](2026-11-29_codebase_health/lead_review.md)                         |
| Helper 1, backend   | (Opus 5.5, xhigh, Enterprise)  | 73 of 73 (6,369 lines)             | [helper1_backend_review.md](2026-11-29_codebase_health/helper1_backend_review.md)   |
| Helper 2, front end | (Opus 5.5, xhigh, Enterprise)  | 98 of 103 (13,233 of 14,432 lines) | [helper2_frontend_review.md](2026-11-29_codebase_health/helper2_frontend_review.md) |

Coverage, recounted from the three ledgers against the file lists: every one of the 337 tracked
files is on exactly one list; 239 were assigned for reading and 234 were read in full. The five
not read in full are three source maps and the country outlines (one-line machine files, parsed
with tools) and a generated SVG (first 500 of 1,695 lines read, the rest checked by pattern). The
other 98 files (lock files, vendored and minified code, data JSON, `papers.bib`, the redesign
history, images) were queried by tool only. No fresh-clone worker ran: the workflow installs from
a clean checkout on every push.

Tags: `lead`, `h1`, `h2` say who found an item; `✓` means the orchestrator re-read it at the cited
lines or reproduced it.

## Bottom line

**Sound:** the build, the checks, and the deploy path. Every workflow starts from read-only
permissions, nothing uses `pull_request_target`, the data scripts fail loudly, all 80 internal doc
links resolve, and 181 tests pass (the 2 skips come from how the browser tests are run on this
instance).

**Wrong on the live site today:** picking a paper in the Ctrl+K search opens an empty publication
list. Nothing else blocks a release. The rest is one risky deploy step, a few gaps in what the
checks cover, about 10,000 lines and 1.4 MB of files nothing uses, and docs that have drifted.

## MUST

### A. Wrong on a page or in a run

1. **Ctrl+K paper links land on an empty list** (h2 ✓, reproduced in a browser).
   `assets/js/search-data.js:566` opens `/publications/#<bibkey>`; `assets/js/bibsearch.js:195-199`
   treats any hash as a search term, and the key is in no searched text. Fix: when the hash names
   an entry, scroll to it and leave the search box empty; add a test.
2. **The structured-data search URL searches nothing** (lead, h2 ✓). `_includes/head.liquid:170`
   advertises `/publications/?query=…`; the page reads the term only from the hash. Fix: use
   `#{search_term_string}` or drop the action.
3. **A repeated ride post still commits and redeploys** (h1 ✓). `scripts/cycling_data.py:219`
   writes a fresh `updated_at` on every call, so "nothing to push" in `add-ride.yml:65-67` never
   happens. Fix: skip the writes when the merge reports "unchanged"; extend
   `tests/test_cycling_data.py:142` to compare the stats file.
4. **The site guide gives the wrong card order for work projects** (lead ✓).
   `docs/site-guide.md:67` says lower `importance` comes first; `_pages/projects.md:22-23` reverses
   the work section. Fix: state both orders.

### B. Deploy and safety

5. **The "Convert large images" deploy step does nothing useful and can damage images** (h1, lead ✓).
   `.github/workflows/deploy.yml:78-84` fires on three images every deploy and converts their whole
   folders to WebP copies nothing references. If a large JPG ever lands beside committed WebPs,
   `prep_images.py --keep-names` re-encodes those WebPs. Fix: delete the step and the `images`
   feature in `pixi.toml:41-43,70`.
6. **A GitHub token is handed to every build and nothing reads it** (h1, lead ✓).
   `deploy.yml:89`. Pull-request builds run the pull request's own plugins. Fix: delete the line.

### C. Clearly dead

7. **Two citation-count plugins, reachable by no paper** (h1, h2, lead ✓):
   `_plugins/google-scholar-citations.rb`, `_plugins/inspirehep-citations.rb`. Two traps: their
   tags are still named in `_layouts/bib.liquid:412-436`, so deleting only the plugins breaks the
   build; and `jemoji` is the only gem that brings in the library they require, so deleting only
   `jemoji` breaks it too. `docs/STATUS.md` suggests both partial deletions. Fix: remove the
   plugins, the badge branches, and the gems in one change.
8. **Unreachable templates, about 1,300 lines** (h2, lead ✓): `_includes/resume/*` (12 files) and
   `_layouts/cv.liquid:73-142`; `_includes/cv/{list,map,nested_list,list_groups}.liquid`;
   `_includes/project_intro.liquid`, `_includes/repository/repo.liquid`,
   `assets/css/project-intro.css`; `_includes/projects_horizontal.liquid`; `_layouts/none.liquid`;
   `_layouts/post.liquid` with `_includes/citation.liquid`; `_includes/video.liquid`.
9. **Unused tracked files, 1.4 MB and about 7,900 lines** (h2, lead ✓): three `.map` files, three
   `assets/css/jupyter*.css`, two placeholder SVGs, two al-folio sample GIFs.
10. **Data files nothing reads** (lead ✓): `_data/bike_gallery.yml`, `_data/cycling_locations.yml`;
    `docs/site-guide.md:89` lists both as feeding the cycling page.
11. **`strip_metadata` in `scripts/prep_images.py:78-85` is never called** (h1 ✓).

## SHOULD

**Checks that miss things**

- Prettier runs only on pull requests, and Josh pushes to `master` directly (h1). Run it in
  `deploy.yml` or on push.
- The browser tests skip instead of failing when the environment or the build is missing, and the
  deploy still passes (h1, lead). Fail under CI.
- Every non-pull-request run shares one concurrency group, so a bot branch's check can replace a
  pending `master` deploy (h1). Key the group on the ref.
- External link checks run on every pull request and push and can go red because of an outside
  site; the workflow also carries al-folio leftovers (h1). Move to the weekly run and trim.
- Nothing checks: the CV PDF's content, per-journal counts, the CV page count, repo stars and
  forks, featured-ride miles, the bike counts typed in `fun_cycling.md`, the release-hosted photo
  URLs, the em dash rule, the co-first marker plugin, or the travel append-only rule (lead, h1).
- Third-party actions are pinned by tag in jobs that hold write tokens (h1, lead). Pin by commit.
- `lhci` is installed globally and unpinned (h1, lead).

**Fail quietly**

- `travel.js:89`: without d3 the page shows "Loading map…" forever (h2).
- `_includes/figure.liquid:77`: the image error handler calls jQuery before it has loaded and,
  when it does run, strips every responsive source on the page (h2).
- `prep_images.py` exits 0 on conversion errors; `sitelib/gitpr.py` hides the error text of a
  failed push (h1).

**Unused, smaller**

- 15 of 19 CDN libraries in `_config.yml` are loaded by no page, and the weekly hash check
  downloads all of them (h2, lead). `CLAUDE.md` says to ask before touching that block.
- Six gems (`classifier-reborn`, `unicode_utils`, `jekyll-feed`, `jekyll-toc`, `jemoji`,
  `css_parser`), most of `download-3rd-party.rb`, `file-exists.rb`, and the dead branches of
  `bib.liquid` (lead, h1, h2).
- About 110 lines of handlers in `theme.js` for features no page has; three dead pieces in
  `site.js` (h2).
- Unread `_config.yml` keys, four unused icons, unused pixi tasks and environments, fields the
  GitHub stats script fetches that no page shows (lead, h1, h2).
- Upstream leftovers: issue templates, `stale.yml`, `release.yml`, `.pre-commit-config.yaml`, the
  devcontainer (h1, lead).
- Swiper loads on the travel page for a gallery with no photos; the hidden GitHub avatar is still
  downloaded (h2).

**Stated in more than one place**

- Scholar id, ORCID, GitHub handle, and site URL are typed in templates although `_config.yml` has
  them; the homepage emits two `WebSite` blocks (lead, h2).
- Travel colors in Sass and JavaScript; text-on-accent `#fff` in ten places; the phone breakpoint
  written four ways (h2).
- Server and browser setup copied across the two browser test files and `build_cv_pdf.py`; six
  duplicated tests; two tests that cannot fail (h1, lead).
- CV timeline facts hard-coded in `cv/timeline.liquid`; each multi-role job states its titles twice
  in `cv.yml` (h2, lead).

**Docs against code**

- "Responsive WebP at 480/800/1400" is not what happens (lead). "Nothing is installed unpinned" is
  false (h1, lead). A fresh clone has no documented step to install Chromium for the tests (lead).
- Script docstrings and three docs say `pip install`, bare `python3`, `bundle`, or `npx` (h1, lead).
- The site guide lacks the "Update pixi.lock" workflow, eight front-matter keys, and the recipe
  fields `altmetric`, `paper`, `themes`, `contribution` (lead, h1).
- No script makes the social JPGs or the 900 px release photos the docs tell you to regenerate
  (lead, h1). `assets/img/originals/` is untracked and not ignored.
- `docs/STATUS.md` is two commits behind; the Pfizer wording, contact note, and talks and press
  filter have no decision entry (lead).
- The credit-line wording in `writing-style.md` and the "no axis labels" line in `design.md`
  predate the November review (lead).
- Stale comments and paths in `site.js`, `theme.js`, `code.js`, `cycling.js`, `build_cv_pdf.py`,
  `claire_genetics.yml`; project card titles are `h2` where `design.md` says `h3` (h2).
- Nine older scripts predate the docstring and type-hint style; nothing lints Python (h1).

## Fine as is

- Decisions that cite old paths: entries are append-only.
- `docs/superpowers/` is stale by declaration.
- The role title in seven places: the Tagline checklist is the settled answer.
- `check_site.py` keeps its own counting rules and unit factors: independence is its purpose (D-014).
- Tracked generated files (cycling stats, card art, the social image): the build reads them.
- The inline theme script repeats `theme.js` logic on purpose (D-016).
- 36 undefined icon classes sit in branches for profiles that are not set (D-030).
- Unused sections of upstream `_base.scss` stay; PurgeCSS strips them from what ships.
- Altmetric and GoatCounter cannot be pinned; the vendors publish no versioned files.
- Add Ride has no concurrency group, on purpose. The build runner pin stays (Playwright 1.60).
- Stale data is a warning, not a failure (D-002).
- No finding proposes changing a figure, photo, or graphic (D-023, D-025).

## Where reviewers differ

- **Upstream Sass partials** (`_distill`, `_tabs`, `_typograms`): h2 would delete them; the lead
  keeps them because `CLAUDE.md` says upstream Sass is untouched and PurgeCSS strips them. Settled
  as: keep, unless Josh wants them gone.
- **The deploy image step**: h1 rated it MUST, the lead SHOULD. Kept as MUST because of the
  re-encoding path.
- **Dead templates and assets**: rated MUST by both who reported them ("clearly dead"). They break
  nothing; they are in the fix order after the live bugs.

## Earlier-review status

No earlier review exists in `docs/review/`.

## Fix order

Each step is its own commit on `site-review-2026-11`; steps 1 and 2 change behavior, 3 to 5 must
not change any page.

| Step                        | What                                                                                                                                                                                                                 | Proof                                                                                                                 |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| 1. Live bugs                | MUST 1 to 4; the travel map message; the image error handler                                                                                                                                                         | New browser tests for the palette link and the missing-d3 message; full suite                                         |
| 2. Deploy and checks        | MUST 5 and 6; Prettier in the deploy; fail-not-skip under CI; concurrency group by ref; actions pinned by commit; `lhci` pinned; `.gitignore` additions                                                              | `actionlint` on every workflow; a check-only dispatch of the workflow on the branch                                   |
| 3. Remove what nothing uses | MUST 7 to 11; the six gems; dead `bib.liquid` branches with their plugins; `theme.js` and `site.js` dead code; unread config keys; unused icons; upstream GitHub leftovers                                           | Build before and after, and compare `_site` file by file with build dates and cache hashes masked: no page may differ |
| 4. Tests                    | One `conftest.py`; drop duplicated and cannot-fail tests; add tests for the CV print layout, co-first markers, the travel append rule, icons both ways, the em dash rule; add the missing numbers to `check_site.py` | Suite passes; each new test shown to fail when its target is broken                                                   |
| 5. One source each          | Ids and URL from `_config.yml`; one `WebSite` block; travel colors, on-accent color, and breakpoint as tokens                                                                                                        | Same `_site` comparison as step 3; structured data compared as parsed JSON                                            |
| 6. Docs                     | Everything under "Docs against code"; a decision entry for the wording and filter changes; STATUS refreshed                                                                                                          | Prettier, the em dash grep, the anchor check                                                                          |

Left out unless Josh asks: the Python style pass on nine older scripts, moving the site's CV styles
out of the upstream-named Sass file, merging repeated selectors, trimming `download-3rd-party.rb`
further than its dead half, and scripting the social JPGs and 900 px photos.

## Merge order

1. Josh pushes the four commits already on `site-review-2026-11` (`fcf796e` to `9e35a4f`).
2. This review, on the docs-only branch `docs/tidy-check-2026-11-29`.
3. Fix steps 1 to 6 as commits on `site-review-2026-11`, pushed by Josh; steps 1 and 2 can go out
   before the rest.

## Decisions for Josh

| #   | Question                                                                                                                            | Options                                                                        | Recommendation |
| --- | ----------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ | -------------- |
| 1   | Travel coordinates are published to 4 decimals (about 11 m), 14 of them Massachusetts towns; the United States point equals Medford | Round to 2 decimals (no visible change on the map); leave                      | Round          |
| 2   | `docs/STATUS.md` in a public repo carried owner-only security to-dos                                                                | Remove the lines; keep                                                         | Remove         |
| 3   | Public docs described a machine-specific package mirror setup                                                                       | Leave; reword without that detail                                              | Josh's call    |
| 4   | 15 unused CDN library entries in `_config.yml` (the block `CLAUDE.md` says to ask about)                                            | Delete; keep                                                                   | Delete         |
| 5   | Upstream leftovers: issue templates, `stale.yml`, `release.yml`, `.pre-commit-config.yaml`, devcontainer                            | Delete all; point the devcontainer at the Dockerfile and delete the rest; keep | Delete all     |
| 6   | Home Assistant stat tiles: the data file is empty and the base styles were removed                                                  | Remove the block, file, and styles; fill in the four values                    | Josh's call    |
| 7   | Footer "Last updated" is the build date, so it moves with every weekly data refresh                                                 | Keep; use the last commit date; remove                                         | Keep           |
| 8   | "View all news" uses a Bootstrap 5 class and so sits left-aligned                                                                   | Leave as it looks now; right-align (a visible change)                          | Leave          |
| 9   | Swiper on the travel page and the hidden GitHub avatar                                                                              | Remove both until needed; keep                                                 | Remove         |

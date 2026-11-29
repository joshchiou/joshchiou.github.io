# Project status

_Last updated: 2026-11-29 · branch `site-review-2026-11` · HEAD `d4b3c7a`_

The one-page handoff: what is true right now, what is waiting on whom, and where the detail
lives. Rewritten in place at the end of each working session; history is in git and in
[`DECISIONS.md`](DECISIONS.md), not here.

## Resume here

Josh's priority: nothing is in progress. The last request was "Z, then commit" for the favicon, and
he pushes to `master` himself ("commit and ill push"); do not push.

- **Next action:** none owed. If Josh asks for more favicon work, the option pages are built by
  `build.py` and `final.py` in the session scratchpad (not kept); the result is
  `assets/img/favicon.svg` and [D-032](DECISIONS.md#d-032-the-favicon-is-a-jc-monogram-with-a-bike-wheel-for-the-c).
- **Running:** the review app on port 4567 and preview servers on 4566, 4568, and 4569, from the
  2026-11-28 review. Stop them and remove the worktree `/home/dnanexus/joshchiou-review-wt`
  (branch `proto/review-app`, never pushed) when Josh says so.
- **Questions waiting on Josh:** whether the manifest `theme_color` should become charcoal to
  match the new icon (it is still the site blue `#1d6aa5`).
- **Branches:** `site-review-2026-11` equals `master` on GitHub at `d4b3c7a`; the local `master`
  is behind (`git pull`). PR #49 is open and Josh's to decide.
- **Uncommitted work:** none.
- **Working files:** `assets/img/favicon.svg`, `assets/img/apple-touch-icon.png`,
  `assets/img/site.webmanifest`, `_includes/head.liquid` (icon links), `.github/workflows/deploy.yml`.

## 1. What this project is

Josh Chiou's personal academic website, an al-folio Jekyll fork deployed to GitHub Pages at
joshchiou.github.io. Start at [`../CLAUDE.md`](../CLAUDE.md), then
[`site-guide.md`](site-guide.md) for what feeds each page.

## 2. Current state

- **What is live** is the `deploy.yml` build from `master`. The build of `3e2fed9` (synthetic-data
  tag at the top left) deployed successfully. `d4b3c7a` (the new favicon) was pushed on 2026-11-29
  and its run was in progress when this was written; check `gh run list --workflow deploy.yml`.
- **The November reader review is built and live:** reader-facing changes
  ([D-028](DECISIONS.md#d-028-november-2026-reader-review)), pixi and one workflow
  ([D-029](DECISIONS.md#d-029-one-pixi-environment-one-workflow-from-build-to-deploy)), styles,
  scripts, and icons
  ([D-030](DECISIONS.md#d-030-site-styles-and-scripts-are-organized-by-page-icons-are-svg-masks)),
  and speed
  ([D-031](DECISIONS.md#d-031-fonts-and-styles-come-from-the-site-badges-and-pages-load-when-needed)).
  The live site was checked after the deploy: no console errors, the CV PDF is present, search
  works.
- **The workflow has run end to end on GitHub** (pixi install, gem cache, Chromium, CV PDF, tests,
  link check, deploy). The build job is pinned to `ubuntu-24.04` because Playwright 1.60 has no
  browser build for the newer `ubuntu-latest`. The Docker image was not built.
- **Favicon** ([D-032](DECISIONS.md#d-032-the-favicon-is-a-jc-monogram-with-a-bike-wheel-for-the-c)):
  a white J and a bike-wheel C on charcoal. Only the two image files changed; no build or test run
  was done locally for that commit.
- **Citations were checked against Crossref (all 40 entries).** Four author lists are complete
  again and three DOIs were corrected.
- **Local builds work on the Lilly instance** through pixi with Artifactory mirrors (see D-029).
  Browser tests run with the Chromium already on the instance, because Playwright's browser in the
  pixi environment lacks a system library here.
- **`update_pixi_lock.py` needs `--pr` to open anything.** A local test without that guard once
  opened and dispatched a pull request (closed, branch deleted, nothing deployed).
- **Scholar stats:** 9,077 citations, h-index 28 (`_data/scholar_stats.json`, 2026-11-25).
- **Cycling data** stops at 2026-09-10 (`check_site.py` warns: 79 days without a ride). The year
  line no longer says "on pace" while the log is more than 30 days old.

## 3. Settled decisions

The full append-only log, D-001 to D-032, is [`DECISIONS.md`](DECISIONS.md). D-001 to D-013 were
settled on 2026-10-03, D-014 to D-021 on 2026-10-04, D-022 on 2026-11-03, D-023 to D-027 on
2026-11-22, and D-028 to D-031 on 2026-11-28.

| #     | Decision                                                                                          | Ref                                                                                                       |
| ----- | ------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| D-001 | Scholar stats come from SerpAPI; Google Scholar blocks Actions runners                            | [D-001](DECISIONS.md#d-001-scholar-stats-come-from-serpapi)                                               |
| D-002 | A failed Scholar fetch exits non-zero and leaves the stats file alone                             | [D-002](DECISIONS.md#d-002-a-failed-scholar-fetch-turns-the-run-red-and-changes-nothing)                  |
| D-003 | Slides go to Zenodo with employer clearance; EASD 2026 not cleared, Festival of Genomics on hold  | [D-003](DECISIONS.md#d-003-talk-slides-go-to-zenodo-and-only-with-employer-clearance)                     |
| D-004 | Homepage theme images are 5:2 two-panel composites of whole figures, with a divider               | [D-004](DECISIONS.md#d-004-homepage-theme-images-are-52-composites-of-whole-figures)                      |
| D-005 | Population proteomics card: pQTL map plus BAFF/TNFRSF13C genotype boxplots, not FSHB              | [D-005](DECISIONS.md#d-005-the-population-proteomics-card-pairs-the-pqtl-map-with-genotype-boxplots)      |
| D-006 | The T1D card uses the Manhattan plot (Fig. 1a)                                                    | [D-006](DECISIONS.md#d-006-the-t1d-card-uses-the-manhattan-plot)                                          |
| D-007 | Work without public figures gets synthetic illustrations that say so                              | [D-007](DECISIONS.md#d-007-work-without-public-figures-gets-synthetic-illustrations)                      |
| D-008 | Lilly card: red `#e0241a` and blue `#2e5a94`; red is the larger decrease and the increase         | [D-008](DECISIONS.md#d-008-the-lilly-illustration-uses-lilly-red-and-blue-with-red-for-the-larger-change) |
| D-009 | American English and no em dashes in site text, docs, and commits                                 | [D-009](DECISIONS.md#d-009-american-english-and-no-em-dashes-everywhere)                                  |
| D-010 | The CV PDF is rendered at deploy time, not committed                                              | [D-010](DECISIONS.md#d-010-the-cv-pdf-is-rendered-at-deploy-time-not-committed)                           |
| D-011 | Data workflows redeploy the site through `workflow_run`                                           | [D-011](DECISIONS.md#d-011-data-workflows-redeploy-the-site-through-workflow_run)                         |
| D-012 | The Preprint badge matches both `10.1101/` and `10.64898/`                                        | [D-012](DECISIONS.md#d-012-newer-medrxiv-and-biorxiv-dois-use-the-1064898-prefix)                         |
| D-013 | The Timeline parser only appends; deleted cities stay deleted                                     | [D-013](DECISIONS.md#d-013-the-timeline-parser-only-appends-to-the-travel-files)                          |
| D-014 | Publication counts come from `papers.bib` at build time; `check_site.py` gates the deploy         | [D-014](DECISIONS.md#d-014-publication-counts-come-from-papersbib-at-build-time)                          |
| D-015 | Journal chips: Nature, Nature Genetics, Nature Medicine, Cell, Nature Immunology                  | [D-015](DECISIONS.md#d-015-the-homepage-journal-chips-are-the-nature-and-cell-flagship-research-journals) |
| D-016 | Inline scripts read `data-theme`; `theme.js` is deferred                                          | [D-016](DECISIONS.md#d-016-inline-scripts-read-the-theme-from-data-theme-because-themejs-is-deferred)     |
| D-017 | Journal chips ordered by 2025 impact factor; re-check each June                                   | [D-017](DECISIONS.md#d-017-journal-chips-are-ordered-by-impact-factor)                                    |
| D-018 | Cycling data from Apple Health (Shortcut plus Health export); Strava frozen at 2026-06-21         | [D-018](DECISIONS.md#d-018-cycling-data-comes-from-apple-health-not-the-strava-api)                       |
| D-019 | Count includes unpublished preprints, not the thesis (39)                                         | [D-019](DECISIONS.md#d-019-the-publication-count-includes-unpublished-preprints-but-not-the-thesis)       |
| D-020 | Journal chips in a fixed order: Nature, Cell, Nature Medicine, Nature Genetics, Nature Immunology | [D-020](DECISIONS.md#d-020-journal-chips-use-a-fixed-order)                                               |
| D-021 | Health fills days the Strava archive missed; rides store am/pm for matching                       | [D-021](DECISIONS.md#d-021-health-fills-the-days-the-strava-archive-missed)                               |
| D-022 | Selected papers are a filter on /publications/, not a second list                                 | [D-022](DECISIONS.md#d-022-selected-papers-are-a-filter-on-the-publications-page-not-a-second-list)       |
| D-023 | Homepage research cards keep the paper figures (diagrams tried and rejected)                      | [D-023](DECISIONS.md#d-023-the-homepage-research-cards-keep-the-paper-figures)                            |
| D-024 | Cycling projection is by day, as of the last ride                                                 | [D-024](DECISIONS.md#d-024-the-cycling-projection-is-by-day-as-of-the-last-ride)                          |
| D-025 | Figures, photos, and the social card stay as designed (dimming and new card reverted)             | [D-025](DECISIONS.md#d-025-figures-photos-and-the-social-card-stay-as-designed)                           |
| D-026 | Code page and homepage news lead with work, not activity counts                                   | [D-026](DECISIONS.md#d-026-the-code-page-and-homepage-lead-with-work-not-activity-counts)                 |
| D-027 | Theme switches are instant (no 750 ms fade)                                                       | [D-027](DECISIONS.md#d-027-theme-switches-are-instant)                                                    |
| D-028 | Reader review: what changed on the pages and what Josh declined                                   | [D-028](DECISIONS.md#d-028-november-2026-reader-review)                                                   |
| D-029 | pixi for all dependencies; one workflow builds, checks, and deploys                               | [D-029](DECISIONS.md#d-029-one-pixi-environment-one-workflow-from-build-to-deploy)                        |
| D-030 | Styles and scripts by page; icons as SVG masks; menu button below 768 px                          | [D-030](DECISIONS.md#d-030-site-styles-and-scripts-are-organized-by-page-icons-are-svg-masks)             |
| D-031 | Fonts and MDB styles served from the site; lazy Altmetric badges; prefetch on hover               | [D-031](DECISIONS.md#d-031-fonts-and-styles-come-from-the-site-badges-and-pages-load-when-needed)         |
| D-032 | Favicon: white J and a bike-wheel C on charcoal                                                   | [D-032](DECISIONS.md#d-032-the-favicon-is-a-jc-monogram-with-a-bike-wheel-for-the-c)                      |
| n/a   | Handoff docs follow the `handoff` skill: this file rewritten in place, `DECISIONS.md` append-only | [`.claude/handoff-inputs.md`](../.claude/handoff-inputs.md)                                               |

## 4. Open items (ranked by impact)

1. **Regenerate the Artifactory identity token** (owner only). It was printed into the 2026-11-28
   session transcript by mistake. Also `chmod 600 ~/.netrc`.
2. **Judgment calls from the backend work, for Josh to overrule if he disagrees:** a deleted or private featured repo now fails the
   GitHub stats run; a drop in Scholar citations is written with a warning; `osx-arm64` added to
   the pixi platforms.
3. **Cocktail page redesign.** Josh wants unique drinks featured instead of the five classics
   (Negroni, Manhattan, Paper Plane, Jungle Bird, Saturn). Ask him for his own or favorite unusual
   drinks with specs and a line each. The Bars cards (`_data/cocktail_bars.yml`) have factual notes
   from press coverage; only Picinin's is in Josh's words, so ask for a line per bar.
4. **Set up the ride Shortcut and its GitHub token** (owner only), following
   [`cycling-data.md`](cycling-data.md). No ride since 2026-09-10 has been imported. The
   `STRAVA_*` repo secrets can be deleted.
5. **Revoke the Zenodo token that was pasted into an earlier chat** (owner only). Create a new
   one with `deposit:write` scope and store it as `ZENODO_TOKEN` in the environment settings,
   never in chat.
6. **PR #49 is waiting on Josh.** It touches data scripts that were reorganized in D-029, so it
   will conflict more than before. Leave it alone unless Josh asks.
7. **When the SURMOUNT-5 proteomics paper is published**, follow the checklist under "Pending" in
   [`site-guide.md`](site-guide.md). The Lilly page's sentence about the dashboard ("open to peer
   reviewers now and will be public after peer review") changes then too.
8. **Talk decks stay offline until cleared**
   ([D-003](DECISIONS.md#d-003-talk-slides-go-to-zenodo-and-only-with-employer-clearance)). The
   EASD 2026 deck is not cleared; the Festival of Genomics 2025 deck is on hold.
9. **Backend leftovers:** the `inspirehep-citations.rb` and `google-scholar-citations.rb` plugins
   and the `classifier-reborn`, `unicode_utils`, and `jemoji` gems look unused; `.devcontainer/`
   still uses the upstream image; `lhci` is unpinned; Dependabot does not update `pixi.lock`;
   `broken-links.yml` still checks external links on every pull request; `.prettierignore` lists
   the removed `_sass/font-awesome`; `_data/cycling_locations.yml` is unused.
10. **Front-end leftovers:** the Mac "⌘ k" label and real screen-reader output were not checked.
    The manifest `theme_color` is the site blue while the icon is charcoal (asked, not answered).
11. **Stale branches on GitHub** (owner to delete, or say the word). Merged:
    `claude/director-easd-update`, `claude/docs-style`, `claude/figure-fetch`,
    `claude/fix-data-refresh`, `claude/lilly-colors`, `claude/project-graphics`,
    `claude/scholar-serpapi`, `claude/vidra-preprint`. Closed PR #54:
    `auto/new-publications-1790979034`. Not checked: `copilot/fix-doi-errors-in-publications`.
    Keep `claude/personal-website-review-g4soy3`; it is PR #49's branch.
12. **Owner checks from the content review:** reuse terms for the T1D and islet card figures
    (non-CC-BY papers), and the Lilly card colors (D-008), which a reader could map to the drugs.
    Josh plans to swap in a sharper headshot; re-run `scripts/render_og_image.py` after he does.

## 5. Known-stale documentation

- `docs/superpowers/` records the April and May 2026 redesigns and is not kept current, by design
  (see "History" in [`site-guide.md`](site-guide.md)). Where it disagrees with the guides or
  `CLAUDE.md`, they win.

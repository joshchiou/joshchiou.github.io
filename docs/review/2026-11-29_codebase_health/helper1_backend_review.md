## Coverage

- **Assigned:** 73 files, 6,369 lines (`assign/1_backend.txt`). I read all 73 in full, 6,369 lines; I checked the line counts against the snapshot. No file was read only in part, and none was left unread.
- **Ledger:** `/tmp/claude-1000/-home-dnanexus-joshchiou-github-io/42052400-cda2-4925-90f6-b6765fdb7872/scratchpad/tidy/h1/ledger.tsv`. 57 of the 73 files carry at least one finding. That makes 118 file citations, because some findings cite more than one file.
- **Files outside my list, read only as far as a finding needed:** `_config.yml`, `_layouts/bib.liquid`, `_layouts/about.liquid`, `_includes/figure.liquid`, `_includes/news.liquid`, `_pages/code.md`, `Gemfile.lock`, `_bibliography/papers.bib`, `_data/cycling_stats.json`, and the docs.
- **How I checked:**
  - A standard-library AST survey of every script for docstrings, type hints, `print` and broad `except` (`h1/style.py`).
  - A grep for every plugin tag, plugin filter and gem.
  - `find` to list which images the deploy step converts.
  - One simulation of a repeated Shortcut ride, run with system python3 on copies of the cycling files in `h1/ride/` (`h1/dup_ride.py`).
  - No pytest runs: the suite log covers all eight test files. No build and no network.

## 1. Documentation, against itself and the code

**SHOULD**

- [SHOULD] scripts/build_cv_pdf.py:10: says print layout comes from `_sass/_custom.scss`. It is in `_sass/site/_print.scss` (CLAUDE.md). Fix: correct the path. Effort S
- [SHOULD] scripts/build_cv_pdf.py:8, scripts/render_og_image.py:8, scripts/render_travel_card.py:11, scripts/prep_images.py:36,186: tell the reader to `pip install`, which CLAUDE.md forbids. render_travel_card's list also leaves out Pillow (imported at :23), so it would not run as written. Fix: name the pixi env (`pixi run -e ci` or `-e figures`). Effort S
- [SHOULD] .github/workflows/update-pixi-lock.yml:1-44: missing from the Automation table in docs/site-guide.md:96-106. docs/STATUS.md:134 still lists "Dependabot does not update pixi.lock" as open, but this workflow handles it. Fix: add the row and drop the STATUS item. Effort S
- [SHOULD] docs/site-guide.md:108-110 says every workflow installs from lockfiles and "Nothing is installed unpinned". That is false:
  - lighthouse.yml:30-31 runs `npm install -g @lhci/cli` with no version, which also breaks CLAUDE.md's "no global npm packages".
  - lint.yml:20-23 and lighthouse.yml:25-28 use setup-node "22" (floating) instead of pixi.
  - Fix: add `@lhci/cli` to package.json and run it through `npm ci` and `npx`. Effort S

**NIT**

- [NIT] Usage lines use bare `python3` or `bundle` with no pixi prefix: check_site.py:9-10, build_cv_pdf.py:4-6, render_og_image.py:4, render_travel_card.py:9, prep_images.py:6-23, parse_location_history.py:464, test_check_site.py:3, test_frontend.py:5, test_interactive.py:9, .github/copilot-instructions.md:15. Fix: add the `pixi run -e …` prefix. Effort S
- [NIT] docs/site-guide.md:105 says the broken-link check runs on pull requests. broken-links.yml:4-7 also runs on pushes to master. Effort S
- [NIT] docs/site-guide.md:117-118 says check_site.py recomputes the "GitHub" numbers. check_site.py:160-168,250-253 only counts repo cards; stars and forks are never compared. Fix: reword, or add the comparison. Effort S
- [NIT] Python style drift. Nine scripts predate the docstring and type-hint style:
  - check_site.py: 10 functions without docstrings (:69, :122, :207, …)
  - cycling_data.py: :96-191
  - parse_location_history.py: 9 functions; :130 has an untyped argument
  - render_project_art.py: :54, :58, :68, :172, :232
  - render_og_image.py: :38-65; render_travel_card.py: :41-54; build_cv_pdf.py: :26-37
  - zenodo_deposit.py:26; prep_images.py:152; check_preprints.py:37
  - sitelib, update_*.py, enrich_bib.py and check_sri.py already comply. Nothing lints Python.
  - Fix: tidy these when next touched; optionally add ruff to the `dev` env. Effort M
- [NIT] scripts/parse_location_history.py:130,164: British identifiers `normalise_timeline` and `normalise_country`. Effort S
- [NIT] tests/test_interactive.py:366,383: comments carry history ("the old 750 ms fade", "the old 300 ms debounce"). Effort S
- [NIT] _plugins/remove-accents.rb:1: credits the cache-busting article, a line copied from cache-bust.rb:2. Effort S

## 2. Reproducibility

**SHOULD**

- [SHOULD] scripts/publish_images.sh:12-15: reads `assets/img/originals/*`. That folder is untracked and not gitignored, so:
  - the script runs only on a machine that has those folders;
  - a `git add .` on that machine would commit original photos, with EXIF data, under the served `assets/` path;
  - it makes 1600 px copies, while the `*-900.webp` release files named in D-031 come from no script.
  - Fix: gitignore `assets/img/originals/`, and script the 900 px pass. Effort S
- [SHOULD] scripts/render_og_image.py:33-51 and scripts/render_project_art.py:48-49,85-100: fetch Inter from Google Fonts at run time, unpinned. render_project_art caches it in the gitignored `scripts/.fonts/`. The site's own copy is in `assets/fonts/` (D-031). The output depends on what Google serves that day, and both scripts fail offline. Fix: render_og_image should inline `assets/fonts/inter-latin.woff2` (diff the PNG first). Effort S
- [SHOULD] .devcontainer/devcontainer.json:5,9-12: matches neither CI (pixi Ruby 3.3) nor the Dockerfile.
  - It uses the upstream `devcontainers/jekyll` image (unpinned) and adds apt `ruby-full`, a second Ruby.
  - It installs an unpinned global prettier from the renamed devcontainers-contrib org.
  - It installs `jupyter-nbconvert`, which the site does not use.
  - Fix: `"build": {"dockerfile": "../Dockerfile"}`, or delete it. Effort S
- [SHOULD] Gemfile:5,16,18: `classifier-reborn` (only needed for `--lsi`), `unicode_utils` (required nowhere) and `jemoji` (no `:shortcode:` in content) do nothing. No other gem depends on them (Gemfile.lock). This confirms STATUS item 9. Fix: remove them, and `jemoji` from `_config.yml:211`; rebuild and diff `_site`. Effort S

**NIT**

- [NIT] package.json:3: caret range on `@shopify/prettier-plugin-liquid`; the other two packages are exact. The lock pins it anyway. Effort S
- [NIT] pixi.toml:17-20,28-29,38-39: the tasks `build`, `serve`, `purge`, `check-site` and `test` are used by no doc or workflow. The `site` env (:65) is never used; everything uses `-e ci`. Fix: use them in CLAUDE.md, or delete them. Effort S
- [NIT] scripts/check_sri.py:81-89: only checks libraries that have an `integrity` key. A library with no hash, such as `polyfill` (`_config.yml:498-501`, which nothing includes), is skipped silently. Fix: report libraries that have no hash. Effort S

## 3. Streamlining: dead code and duplicates

**MUST**

- [MUST] .github/workflows/deploy.yml:78-84, together with the `images` feature in pixi.toml:41-43,70: the "Convert large images that have no WebP copy" step is dead, and a latent trap.
  - Today og-image.png, prof_pic.jpg and projects/og/cycling-acadia.jpg trigger it on every deploy. It then converts the whole `assets/img/` and `assets/img/projects/og/` folders to plain `<name>.webp` files.
  - Nothing references those files. Responsive copies are the `-480/-800/-1400.webp` files from jekyll-imagemagick (`_config.yml:344-358`).
  - The trap: prep_images.py:51 includes `.webp`, and `--keep-names` writes to the same path. If a large JPG lands in a folder that holds committed WebPs, those WebPs are re-encoded at quality 82 and shrunk to 1600x1200 at deploy time.
  - Fix: delete the step and the `images` feature. If a size guard is wanted, add a check that fails. Effort S
- [MUST] _plugins/google-scholar-citations.rb:1-78 and _plugins/inspirehep-citations.rb:1-57: used only in `_layouts/bib.liquid:412-434`, in branches that need a `google_scholar_id` or `inspirehep_id`. No entry in papers.bib has either, and inspirehep is off. If either branch ran, it would fetch at build time and print "N/A" on any error (`rescue Exception`, :63 and :43). Both also define the same `Helpers` module. Fix: delete both, plus the badge branches (front end). Effort S
- [MUST] scripts/prep_images.py:78-85: `strip_metadata` is never called, and it builds an unused buffer. Fix: delete it. Effort S

**SHOULD**

- [SHOULD] _plugins/download-3rd-party.rb:12-167,191-252: the download half runs only when `download: true` (it is false at `_config.yml:393`). Only the `{{version}}` substitution at :169-189 ever runs. Yet the file requires css_parser, nokogiri and open-uri on every build (:1-7), which is the only reason Gemfile:21-23 keeps `css_parser`. Fix: reduce it to the roughly 20-line substitution and drop `css_parser`. Effort S
- [SHOULD] _plugins/file-exists.rb:1-22: its only use, `_layouts/bib.liquid:261`, checks `_includes/hook/bib.liquid`, which does not exist. Also, `file_path.strip!` (:17) returns nil when there is nothing to strip. Fix: delete it together with the hook lines (front end). Effort S
- [SHOULD] scripts/update_github.py:62-79,95-100: `all_repos()` pages through every repo only to compute `total_stars`. `total_stars`, `public_repos`, `followers`, `name` and the per-repo `description` are written but have not been read since D-026: `_pages/code.md` reads only `avatar_url` and each repo's language, stars and forks. Fix: drop them; that means fewer API calls and fewer ways for the run to fail. Effort S
- [SHOULD] .github/ISSUE_TEMPLATE/config.yml:3-8, 1_bug_report.yml:10-13, 2_feature_request.yml:10-13: send anyone opening an issue to al-folio's discussions and FAQ. 1_bug_report.yml:41 says "behaviour". stale.yml:1-18 needs the retired Probot app. release.yml:1-14 categories do not apply to the image releases, which publish_images.sh:27 creates with `--notes`. Fix: delete all three. Effort S

**NIT**

- [NIT] _plugins/hide-custom-bibtex.rb:1-18: runs only inside `{% if entry.bibtex_show %}` (`bib.liquid:454-461`), and no entry sets `bibtex_show`. If Cite were switched on, `tldr`, `contribution` and `altmetric` would show in the BibTeX, because they are not in `filtered_bibtex_keywords`. Fix: add those keys, or drop the feature. Effort S
- [NIT] scripts/sitelib/paths.py:10: `SITE` is unused. build_cv_pdf.py:22, render_og_image.py:22, render_project_art.py:29 and render_travel_card.py:28 each recompute `ROOT` instead of importing it. Effort S
- [NIT] scripts/check_site.py:56-58: its own `load_json` duplicates `sitelib.datafiles.load_json`, and reads without `encoding="utf-8"`. Effort S
- [NIT] scripts/render_project_art.py:32-36 and render_travel_card.py:31-35: the same palette hexes are copied (`#fcfcfb`, `#2a78d6`, `#eb6834`). Effort S
- [NIT] purgecss.config.js:17-18,23: `/^repo-card-grid/` is already covered by `/^repo-card/`. `/^gh-avatar/` matches no Sass rule and no markup. Effort S
- [NIT] .pre-commit-config.yaml:1-18: no doc mentions it, no pixi env has `pre-commit`, and its hook calls a global `npx`. Fix: delete it, or add it to the `dev` env and document it. Effort S

**Navigability:** fine for this slice. `scripts/` is flat, shared code is in `sitelib/`, and check_site.py is sectioned by page. The one soft spot is that browser checks are split across two test files whose scope overlaps (section 5).

## 4. Simplification proposals (none change what a page shows)

- **tests/conftest.py** with session-scoped server and browser fixtures, a shared problem recorder, `PAGES`, the third-party regex, `EXPECTED_MISSING`, and the `sys.path` setup. This removes about 60 copied lines and one browser launch. It concentrates complexity.
- **download-3rd-party.rb** cut to the version substitution, and `css_parser` dropped. Concentrates.
- **The two citation-count plugins and file-exists.rb** deleted, with their `bib.liquid` branches. Concentrates.
- **update_github.py** without `all_repos()` and the unused fields. Concentrates.
- **prep_images.correct_orientation** (:65-75: `except Exception: pass`, and mirrored orientations 2/4/5/7 are missed) replaced by `PIL.ImageOps.exif_transpose`. Concentrates.
- **pixi.toml `[feature.site.activation.env]`** with `LANG/LC_ALL=C.UTF-8`. This replaces deploy.yml:47-49 and the CLAUDE.md caveat; the Dockerfile keeps its own. Concentrates.
- **render_og_image** inlining `assets/fonts/`. Concentrates, and removes a network dependency.
- **One static-server helper** shared by build_cv_pdf.py:25-34 and the tests. Concentrates.
- **Merge** test_update_github.py and test_update_publications.py into test_update_stats.py, and move the check_preprints tests out of test_check_site.py. Only moves code.
- **parse_location_history.py:399-411** to argparse. Only moves code.

## 5. Test health

**From the suite log**

- **Skips:** 2. test_update_github.py:9 and test_update_publications.py:9, "could not import 'requests'"; these came from how the browser run was set up here.
  - Conditional skips that did not fire: test_check_site.py:137 (site not built), test_frontend.py:22-24 and test_interactive.py:29-30 (`importorskip` and site not built), test_interactive.py:238 (no contributions) and :317 (no rides this year).
- **The 10 slowest tests:**

  | Time   | Test                                                                                   |
  | ------ | -------------------------------------------------------------------------------------- |
  | 3.15 s | test_frontend::test_homepage_layout_shift_on_a_phone                                   |
  | 2.88 s | test_interactive::test_filters_keep_only_talks_and_press_of_listed_papers              |
  | 2.77 s | test_interactive::test_publication_filters                                             |
  | 2.62 s | test_interactive::test_cycling_charts_and_bike_carousel                                |
  | 2.58 s | test_interactive::test_homepage_count_up_ends_on_real_numbers                          |
  | 2.06 s | test_interactive::test_cocktail_carousel_arrows_and_dots                               |
  | 1.85 s | test_interactive::test_publication_search_and_toggles                                  |
  | 1.82 s | test_frontend::test_search_palette_loads_on_first_use                                  |
  | 1.24 s | test_frontend::test_search_placeholder_and_group_labels_meet_contrast                  |
  | 1.19 s | test_interactive::test_site_search_opens (tied with test_menu_button_below_768px[390]) |

- **Setups:** none appear in the top 30, so each took under 0.95 s.
- **Setup built more than once:** the HTTP server and Chromium launch once in test_frontend.py:102-117 (module scope) and again in test_interactive.py:49-64. That second fixture is session-scoped but defined inside its module, so the two are not shared.
- **Fixed waits:** 17 pages times 4 per-page browser tests is 68 loads, each with a fixed 300 ms wait (test_frontend.py:144, test_interactive.py:107), plus a 500 ms wait in the CDN test. By my estimate that is about 29 s of the 75 s run.

**SHOULD**

- [SHOULD] tests/test_frontend.py:97-117 and tests/test_interactive.py:44-64: server and browser fixtures copied. Also copied: `PAGES` (:26-30 and :32-36), the third-party regex (:31 and :87-88) and `EXPECTED_MISSING` (:34 and :39-41). test_interactive ignores `SITE_DIR` (:26). Fix: conftest.py. Effort S
- [SHOULD] tests/test_interactive.py:326-334: no `_news` item has `homepage: false`, and none mentions "memory leak": the Home Assistant item was removed under D-028. So the first assertion cannot fail. Fix: drop it, or test the filter on a fixture. Effort S
- [SHOULD] tests/test_frontend.py:22-24 and test_interactive.py:29-30: `importorskip` plus skip-if-not-built. A broken environment or a missing build turns the whole browser suite into skips, and deploy.yml:105 still passes. Fix: when `CI` is set, import directly and fail if `_site` is missing. Effort S
- [SHOULD] tests/test_cycling_data.py:142-146: compares only cycling_rides.json, so it misses the cycling_stats.json churn described under OTHER. Effort S
- [SHOULD] Page-critical code with no test:
  - citation-markers.rb: three cited entries carry the co-first marker (chiou2021single, greenwald2019pancreatic, wang2023integrating), so a regression would show "(Chiou* et al.)" unnoticed.
  - The append-only and seen-list rules of D-013 in parse_location_history.py.
  - The CV PDF (deploy.yml:101-102).
  - Fix: assert no `*` inside `a.citation` on the built project pages, and add unit tests for `new_cities` and `append_yaml`. Effort S/M

**NIT**

- [NIT] Duplicated tests:
  - test_interactive.py:351 is covered by test_frontend.py:192.
  - test_interactive.py:388 is covered by test_frontend.py:167,177.
  - test_interactive.py:399 overlaps test_frontend.py:238.
  - test_interactive.py:131 overlaps test_frontend.py:160 (same pages, same recorder).
  - test_check_site.py:48-70 re-tests sitelib.bib, already covered at test_sitelib.py:28-41.
  - test_sitelib.py:68 and :125 both test `write_json`.
  - Effort S
- [NIT] test_update_github.py:9 and test_update_publications.py:9: `importorskip("requests")`, while test_update_stats.py:9 and test_sitelib.py:8 import it outright. Those two files test the same scripts as test_update_stats.py. Fix: merge them and drop the guard. Effort S
- [NIT] tests/test_update_stats.py:96-101: asserts the file is unchanged after `fetch_serpapi`, which never writes, so it cannot fail. Effort S
- [NIT] tests/test_check_site.py:194-228: the check_preprints tests live in the check_site test file. Effort S
- [NIT] tests/test_frontend.py:265-267 blocks Google Fonts, which the site no longer loads (D-031). :29 and :65 exclude `_site/.pixi`, which never exists. Effort S
- [NIT] tests/test_interactive.py:185-192,210,264-267: feature checks sit behind `if visible` or `if count`, so a hidden bike carousel passes. The bibtex branch never runs because no entry sets `bibtex_show`. Effort S

## 6a. CI scope

**What runs when**

| Workflow            | Runs on                                                                                                                       |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| deploy.yml          | PRs and pushes to master (except docs-only pushes), `workflow_run` after the three data workflows, dispatch (bot PR branches) |
| lint.yml            | PRs only                                                                                                                      |
| broken-links.yml    | PRs and master pushes, with path filters                                                                                      |
| external-checks.yml | Mondays                                                                                                                       |
| lighthouse.yml      | After a successful master deploy; warnings only                                                                               |
| Data workflows      | Their schedules                                                                                                               |

**Findings**

- [SHOULD] .github/workflows/lint.yml:3-8: Prettier runs only on PRs. Josh pushes to master directly (docs/STATUS.md:11-12), and bot PRs only get deploy.yml dispatched (sitelib/gitpr.py:58). So formatting drift reaches master unchecked. Fix: add `push: branches: [master]`, or run `npx prettier --check .` in deploy.yml's build job, which already runs `npm ci`. Effort S
- [SHOULD] .github/workflows/broken-links.yml:3-37,54-61: checks external links on every PR and master push, so an outside site can turn a PR red. That is the reason D-029 moved the SRI and preprint checks to a weekly run. It also carries al-folio leftovers:
  - a `main` branch;
  - six negated paths to deleted workflows (:15-20, :32-37);
  - three `--exclude-path` entries for files that do not exist (:59-61);
  - an `--exclude` regex that repeats `.lycheeignore` (:56).
  - Fix: move it to the external-checks.yml schedule and trim it. Effort S
- [SHOULD] .github/workflows/deploy.yml:34-37: every non-PR run, including dispatches on `auto/*` branches, shares the concurrency group `deploy`. GitHub cancels a pending run when a newer one queues in the same group. So a bot branch's check run can replace a pending master deploy, or a master push can cancel a bot PR's only check. Fix: use `github.ref` as the group for refs other than master. Effort S
- [NIT] Never checked anywhere: actionlint (the pixi `dev` env has it, pixi.toml:59-61), Python lint, shellcheck on `scripts/*.sh`, the Docker image build, the devcontainer. lighthouse.yml:44-47 only warns, so it is never red. A failed scheduled run notifies only the last person who edited the cron line. Effort S
- [NIT] update-scholar.yml:46 adds `[skip ci]` and update-github.yml:45 does not. Neither matters: GITHUB_TOKEN pushes trigger nothing, and the deploy comes from `workflow_run`. Effort S

## 6b. Workflow safety

- [SHOULD] .github/workflows/deploy.yml:89: `JEKYLL_GITHUB_TOKEN: secrets.GITHUB_TOKEN` is passed into the build, but nothing reads it: there is no jekyll-github-metadata gem and no `site.github`. It hands a token to every build, including PR builds that run the PR's own `_plugins/*.rb`. Fix: delete the line. Effort S
- [SHOULD] Third-party actions are pinned by mutable tag, in jobs that hold write tokens:
  - prefix-dev/setup-pixi@v0.11.3 at add-ride.yml:46, update-github.yml:24, update-scholar.yml:24, update-publications.yml:25, enrich-publications.yml:24 and update-pixi-lock.yml:26, all with contents, pull-requests or actions write;
  - lycheeverse/lychee-action@v2.9.0 at deploy.yml:108 and broken-links.yml:49.
  - `pixi-version: v0.84.2` is repeated in 8 workflows, and Dependabot will not bump it.
  - Fix: pin by commit SHA with a version comment; dependabot.yml:3-8 keeps SHA pins current. Effort S
- **Fine:**
  - Top-level `contents: read` with escalation only per job.
  - No `pull_request_target`.
  - deploy.yml's `workflow_run` comes only from the three internal data workflows on master, and lighthouse.yml's only from deploy.
  - The Add Ride payload goes through `env` (add-ride.yml:54-56) and is range-checked (cycling_data.py:166-185).
  - update_scholar.py:59-62 keeps the SerpAPI key out of error messages, and a test covers it.
  - Bot branches never deploy (deploy.yml:124).

## 6c. Fail loudly

- [SHOULD] scripts/prep_images.py:99-149,208-220: any conversion error becomes a result row and the script exits 0. :73-74 is a bare `except Exception: pass`. Fix: exit 1 when there are errors. Effort S
- [SHOULD] scripts/sitelib/gitpr.py:19-21: `run()` captures stderr, and `CalledProcessError` does not print it. A failed `git push` or `gh pr create` in CI shows only "returned non-zero exit status". Fix: pipe only stdout, or log `e.stderr`. Effort S
- [NIT] scripts/parse_location_history.py:168-175: a corrupt `.travel_seen.json` or geocode cache loads silently as empty, so deleted cities come back (D-013). Fix: let the decode error raise. Effort S
- [NIT] scripts/cycling_data.py:144-147: an unknown `HKTimeZone` silently keeps the export's zone, which is the case this function exists to fix. Fix: warn. Effort S
- [NIT] scripts/enrich_bib.py:38-40: strips tags before `html.unescape`, so an entity-encoded tag would enter papers.bib as markup, and `bib.liquid:450` prints abstracts unescaped. The current abstracts are fine. Fix: unescape first. Effort S
- [NIT] papers.bib and data files are read or written without `encoding="utf-8"`: enrich_bib.py:94,103, update_publications.py:42,171, check_site.py:58, render_travel_card.py:55-57. sitelib/bib.py:84 already sets it. Effort S

## 6d. One source of truth

Covered above: `ROOT` in 5 places, the palette in 2 scripts, the server helper in 3 places, the Inter font fetched in 2 scripts while it ships in `assets/fonts/`, the lychee excludes in two places, and `pixi-version` in 8 workflows. No backend file restates a count or a tagline.

## 6e. Hygiene

- [SHOULD] .gitignore: missing `assets/img/originals/` and `.claude/settings.local.json`; `.claude/` is partly tracked and agents work in this repo. `.tweet-cache` (:8) is an upstream leftover. Effort S
- [NIT] .prettierignore:6,8,9,24: `assets/js/distillpub/` is listed twice, and `_posts/2015-10-20-math.md` and `_sass/font-awesome/*.scss` do not exist. Effort S
- [NIT] lint.yml:7 and broken-links.yml:7,24 name a `main` branch that does not exist. Effort S

## 6f. Upstream leftovers

Covered above: the devcontainer, the issue templates, stale.yml, release.yml, the broken-links filters, the two citation plugins, file-exists.rb, most of download-3rd-party.rb, and three gems. bin/entry_point.sh is kept on purpose (CLAUDE.md "Don't touch").

## OTHER

- [MUST] scripts/cycling_data.py:219 with .github/workflows/add-ride.yml:9-10,65-67: `rebuild()` always writes a fresh `updated_at`. So a repeated Shortcut post still changes cycling_stats.json, even though the merge returns "unchanged".
  - The "Ride already recorded; nothing to push" branch never runs, and the comment that "adding a ride twice changes nothing" is false.
  - Each duplicate post makes a `chore: add ride` commit and a redeploy.
  - I confirmed this on scratch copies: rides and calendar unchanged, stats changed.
  - No page reads the cycling `updated_at`.
  - Fix: skip the writes when the merge returns "unchanged", or drop `updated_at`. Effort S
- [NIT] scripts/update_publications.py:178-181: the PR body asks for `selected`, `cv_order`, `altmetric` and `preview`, but not `themes`, which site-guide's "New paper" recipe needs. :166 checks for an open PR only after all the Semantic Scholar lookups. enrich_bib.py:105 has no open-PR guard at all. Effort S

## Fine as is

- check_site.py recounting independently of publication-stats.rb, and test_frontend.py:50-55 re-deriving the cache-bust hash: deliberate independent checks (D-014).
- Stale data is a warning, not a failure (check_site.py:12-13, D-002). A drop in Scholar citations is written with a warning; a deleted featured repo fails the run; `osx-arm64` is in the pixi platforms (STATUS item 2, Josh's calls).
- The deploy build pinned to ubuntu-24.04 (Playwright 1.60). Add Ride has no concurrency group (its comment explains why). The DEPLOY condition is repeated at deploy.yml:40,124, because `env` is not available in a job-level `if`.
- update_scholar.py without `SERPAPI_KEY` fails red in CI because scholarly is not in the `data` env: loud, and per D-001.
- parse_location_history.py continuing after a failed geocode: a local tool, failed places are retried on the next run, and :200 explains it.
- zenodo_deposit.py uses `requests` directly (it needs POST and PUT; sitelib is GET-only) and only creates drafts (D-003).
- The mini_racer gem (the JS runtime in Docker, which has no Node); the observer and benchmark gems (for newer Rubies).
- The Dockerfile as a preview container: Ruby 3.3, gems from the lockfile, ImageMagick from Debian as CLAUDE.md says. Its floating `ruby:3.3-bookworm` tag is acceptable for that use. UNSURE whether the image builds; it has never been built (STATUS).
- `.lycheeignore` excluding doi.org and publisher sites (they block bots). check_sri and check_preprints running off PRs (D-029). Dependabot not covering pixi, because update-pixi-lock.yml does.
- The atomic `write_json`, the sitelib retry policy, the privacy patterns in `.gitignore`, the purgecss safelist as a hedge for runtime classes (apart from the two dead entries), and citation-markers.rb, which does real work.
- Content-specific browser assertions (test_interactive.py:425-436): coupling to real data on purpose.

## Prioritized recommendations

**Immediate fixes (all S)**

1. Delete the deploy image-conversion step and the `images` pixi feature.
2. Delete the `JEKYLL_GITHUB_TOKEN` line in deploy.yml.
3. Stop cycling_data.py rewriting `updated_at` on an unchanged ride, and extend test_cycling_data.py:142 to compare stats.
4. Run Prettier on master pushes, or inside deploy.yml.
5. Pin setup-pixi and lychee-action by SHA.
6. Add `assets/img/originals/` and `.claude/settings.local.json` to `.gitignore`.
7. Make prep_images.py exit non-zero on errors, and delete `strip_metadata`.
8. Doc fixes: `pip install` to the pixi env, the print-layout path in build_cv_pdf, the site-guide automation row and its "unpinned" claim, and pin `lhci` through package.json.

**Worthwhile follow-ups**

1. tests/conftest.py, drop the duplicated tests, fix the Home Assistant news test, and fail instead of skip under CI.
2. Delete the two citation-count plugins and file-exists.rb (with the front-end `bib.liquid` lines). Cut download-3rd-party.rb down. Drop `css_parser`, `classifier-reborn`, `unicode_utils` and `jemoji`.
3. Move broken-links.yml to the weekly external checks and trim its leftovers. Key the deploy concurrency group on ref.
4. update_github.py: drop the unused fields and the pagination. Surface stderr in gitpr.py.
5. Tests for citation-markers.rb and for the D-013 rules in parse_location_history.py.
6. Point the devcontainer at the Dockerfile, or delete it. Delete the issue templates, stale.yml and release.yml.
7. Make render_og_image.py use the local Inter file.

**Optional polish**

1. A style pass on the nine older scripts, and ruff in the `dev` env.
2. LANG in pixi activation. Use or delete the pixi tasks and the `site` env.
3. Clean up `.prettierignore`, the purgecss safelist and `paths.SITE`.

SUMMARY:

- I read all 73 backend files in full (6,369 lines). 57 carry findings; ledger at `h1/ledger.tsv`.
- **MUST:**
  - The deploy step converts folders to WebP files nothing references, and could re-encode committed WebPs.
  - Two Scholar/InspireHEP citation plugins are dead and would fetch at build time.
  - A repeated ride commits and redeploys anyway, because `updated_at` always changes (confirmed on scratch copies).
  - Dead `strip_metadata` in prep_images.py.
- **Safety:** an unused `JEKYLL_GITHUB_TOKEN` reaches every build; third-party actions are pinned by tag in write-token jobs. Permissions are otherwise least-privilege, with no `pull_request_target`.
- **CI gaps:**
  - Lint never sees direct pushes or bot PRs.
  - External link checks can fail PRs.
  - A shared concurrency group lets bot runs cancel pending master deploys.
  - The browser suite skips rather than fails when broken.
- **Tests:**
  - Server and browser setup copied across two files and built twice.
  - Four browser tests duplicated.
  - One test that cannot fail (Home Assistant news).
  - No test for citation-markers.rb or the D-013 travel rules.
- **Docs and code:** `pip install` instructions, a wrong print-layout path, the pixi-lock workflow missing from the guide, and the false "nothing installed unpinned" claim (lhci).
- **Leftovers:** the devcontainer, the issue templates, stale.yml, three unused gems, most of download-3rd-party.rb, file-exists.rb, and stale ignore entries.

ANSWER-END

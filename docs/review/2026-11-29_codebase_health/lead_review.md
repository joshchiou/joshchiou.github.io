## Coverage

- **Assigned:** 63 files, 5,206 lines (`assign/3_docs_content.txt`). **Read in full:** 63 files, 5,206 lines. **Partly:** 0. **Unread:** 0.
- **Ledger:** `/tmp/claude-1000/-home-dnanexus-joshchiou-github-io/42052400-cda2-4925-90f6-b6765fdb7872/scratchpad/tidy/lead/ledger.tsv`
- **Outside my list, read in full for the cross-cutting answers:** `pixi.toml`, `Gemfile`, `package.json`, `Dockerfile`, `docker-compose.yml`, `.gitignore`, `.prettierignore`, `.lycheeignore`, `.pre-commit-config.yaml`, `.devcontainer/devcontainer.json`, `bin/entry_point.sh`, all 11 workflows, `scripts/check_site.py`, `scripts/prep_images.py`, `scripts/build_cv_pdf.py`, `_plugins/publication-stats.rb`, the `cv`, `page`, `default`, `about`, `none` layouts, and the `head`, `metadata`, `footer`, `news`, `scripts`, `figure`, `projects`, `research_themes`, `talks`, `press`, `publication_meta`, `selected_papers` includes.
- **Read only by grep or excerpt:** the rest of `scripts/`, `tests/`, `_layouts/bib.liquid`, `assets/js/`, `_sass/`, `Gemfile.lock`, `papers.bib`, `docs/superpowers/`.
- **Tests run (2 of the 3 allowed), in the `ci` environment:** `tests/test_update_github.py` (3 passed) and `tests/test_update_publications.py` (3 passed). These are the two files the suite log skipped.
- Nothing was edited outside my scratch folder; both checkouts are still clean.

How each whole-snapshot question was checked:

- **Partition:** `git ls-files` (337) against the union of the five lists. They are equal, with no duplicates.
- **Unused pieces:** scripts and `git grep` counted, for every include, layout, `_data` file, top-level `_config.yml` key, icon class and asset basename, where it is referenced (`lead/config_keys.py`, `lead/icons_used.py`).
- **Duplicated facts:** `git grep` for the role title, profile ids, site URL, unit factors, dates and colors.
- **Docs against code:**
  - 80 internal links and anchors resolved by script (`lead/anchors.py`), 0 broken.
  - Every backticked path was checked for existence.
  - Documented commands were checked against argparse options and pixi environments.
  - Workflow triggers were compared with the Automation table.
  - The documented em dash grep was run.
- **Dependencies:** `Gemfile` against plugin `require`s, filter and tag uses and the `Gemfile.lock` tree; `pixi.toml` against imports per script; `package.json` against workflow commands; `third_party_libraries` against `libs:` front matter.

## 1. Documentation

- [MUST] docs/site-guide.md:67: says cards sort by `importance`, lower first, but `_pages/projects.md:22-23` reverses the work section (D-028), so a new work project needs the highest number or it lands last. Fix: state both orders here and at :84. Effort S
- [SHOULD] docs/STATUS.md:3: handoff docs are two commits behind (`d4b3c7a` at :3 and :22; snapshot is `9e35a4f`). Commit `9e77265` rewrote the Pfizer page and contact note, so D-028's Pfizer bullet (docs/DECISIONS.md:486-488) no longer matches `_projects/work_pfizer_targets.md:16-34`, and nothing records why. Fix: append D-033 (Pfizer wording, contact note, talks and press tied to papers) and refresh STATUS. Effort S
- [SHOULD] CLAUDE.md:232: "responsive WebP versions at 480/800/1400px ... automatically" (also docs/design.md:77-78, docs/site-guide.md:168) is not what happens. `scripts/prep_images.py:9-10,89-90` writes one WebP, `_includes/figure.liquid:19-24` gives a `.webp` source no srcset, and jekyll-imagemagick resizes only JPG, PNG and GIF (`_config.yml:352-357`), in practice `prof_pic.jpg` alone. Fix: reword the three places. Effort S
- [SHOULD] CLAUDE.md:91: a fresh clone cannot reach passing browser tests from the docs. Playwright's Chromium is installed only in `.github/workflows/deploy.yml:99`; CLAUDE.md, README.md and site-guide.md:147-151 never give the command. Fix: add `pixi run -e ci python -m playwright install chromium` to the Build block. Effort S
- [SHOULD] CLAUDE.md:228: `python3 scripts/prep_images.py` runs outside the lockfiles (the script then says "pip install Pillow", scripts/prep_images.py:36), against CLAUDE.md:79-80. Fix: write `pixi run -e <env> ...` in each of these places. Effort S
  - Same pattern: `.github/copilot-instructions.md:15` (bare `bundle exec`), `.claude/handoff-inputs.md:23` and docs/site-guide.md:114 (bare `npx`).
  - "Requires: pip install" in scripts/build_cv_pdf.py:8, scripts/render_og_image.py:8, scripts/render_travel_card.py:11.
  - build_cv_pdf.py:10-11 points at `_sass/_custom.scss` for print rules that live in `_sass/site/_print.scss`.
- [SHOULD] docs/site-guide.md:96: the Automation and Scripts tables (:96-106, :161-170) omit the monthly "Update pixi.lock" workflow (`.github/workflows/update-pixi-lock.yml:1-9`) and `scripts/update_pixi_lock.py`; CLAUDE.md does too. docs/STATUS.md:134 still lists "Dependabot does not update pixi.lock" as open. Fix: add a row to each table, drop the STATUS clause. Effort S
- [SHOULD] docs/site-guide.md:108: "Every workflow gets its tools from the lockfiles ... Nothing is installed unpinned" is false for `.github/workflows/lint.yml:20-24` and `lighthouse.yml:25-31` (setup-node; `npm install -g @lhci/cli`, which STATUS.md:134 admits). Fix: pin lhci in `package.json` and run it with `npx`, or narrow the sentence. Effort S
- [SHOULD] docs/writing-style.md:168: the credit text for synthetic illustrations still ends "; it shows no study results.", which D-028 dropped (docs/DECISIONS.md:481-482; `_projects/work_lilly_proteomics.md:6`). docs/design.md:89-90 ("carry no axis labels ... The credit line says so") predates the labeled Lilly figure (DECISIONS.md:483-485). Fix: update both. Effort S
- [SHOULD] docs/site-guide.md:77: the front-matter table lacks keys the pages use. Fix: add rows. Effort S
  - `img_tag`, `figure`, `figure_wide`, `figure_alt`, `disclaimer` (`_projects/work_lilly_proteomics.md:7-11`, read at `_layouts/page.liquid:31-43`).
  - `libs`, `scripts`, `photo_count` (`_projects/fun_travel.md:8-12`).
  - `img_position` takes any CSS position (`_projects/fun_cats.md:6`), not only the three words at :82 and CLAUDE.md:230.
- [SHOULD] docs/site-guide.md:174: the recipes leave out fields that change the page. Fix: one field table. Effort S
  - New paper: `altmetric = {true}` (39 of 40 entries; opt-in at `_layouts/bib.liquid:356-357`), the `*` on co-first names with `cofirst` (bib.liquid:11-18,232-233), `project_url`, `contribution`, `counted`.
  - Talk and press (:185-188): `paper:` (`_data/cv.yml:175`, `_data/press.yml:14`), which decides whether an item survives a filter.
- [SHOULD] CLAUDE.md:223: "Regenerate [the og JPG] when the card image changes", but no script writes `assets/img/projects/og/*.jpg`. The same holds for the `-900.webp` release photos (`_data/bikes.yml:3`, `_data/featured_rides.yml:5`, DECISIONS.md:579-580): `scripts/publish_images.sh:18-22` makes only the 1600 px files. Fix: add both steps to a script and name it in the docs. Effort M
- [SHOULD] docs/site-guide.md:15: the Publications row lists `_data/scholar_stats.json`, but `_includes/publication_meta.liquid:3` shows only the count. The Scholar numbers are on the homepage (`_layouts/about.liquid:45-84`), whose row (:14) omits the file. Fix: move it. Effort S
- [NIT] CLAUDE.md:27: the grep "should come back empty" (also DECISIONS.md:146); it returns `assets/js/bootstrap.bundle.min.js.map:1`. docs/writing-style.md:22-23 has the accurate wording. Fix: delete the unused map files (section 3) or copy that wording. Effort S
- [NIT] docs/site-guide.md:66: three small inaccuracies. Effort S
  - "The filename prefix sets the section"; `category` does (`_pages/projects.md:20`).
  - :70 "Every project page follows the same pattern" holds for work pages only, and Lilly and Pfizer show a figure caption instead of "Card image:" (`_layouts/page.liquid:36-43,54-56`).
  - :105 omits that the link check also runs on push (`.github/workflows/broken-links.yml:4-7`).
- [NIT] CLAUDE.md:70: `_config.yml` description is called "(meta tag)"; its first sentence is also the homepage `<title>` (`_includes/metadata.liquid:33-35`). The checklist (:67-74) omits `worksFor`, the Person `description` and `knowsAbout` (`_includes/head.liquid:105-141`), `keywords` (`_config.yml:14`), and the employer names in `_pages/cv.md:5-7` and `_pages/code.md:8-10`. Effort S
- [NIT] CLAUDE.md:45: the list of customized templates is short (`_includes/news.liquid:5-9`, `_includes/projects.liquid:19-21`, `_layouts/cv.liquid:27-40` also carry site code). The al-folio version the fork tracks is recorded nowhere, so "upstream as released" (:53) cannot be checked. docs/design.md:8 says upstream styles are untouched while CLAUDE.md:194 says two keep edits. Fix: record the base tag. Effort S
- [NIT] CLAUDE.md:95: the `site` and `dev` environments (pixi.toml:65,74) are used by no doc command or workflow, so `actionlint` never runs. The pixi tasks (pixi.toml:17-20,28-29,38-39) duplicate commands the docs spell out. Fix: use them or drop them. Effort S
- [NIT] docs/design.md:110: asks for axe-core runs, which no lockfile provides (package.json:2-6). design.md:91-93 (`validate_palette.js`) and `.claude/handoff-inputs.md:3` (`~/.claude/skills/handoff/`) depend on skills outside the repo. Fix: say where each comes from, or add an axe check to the browser tests. Effort M
- [NIT] README.md:19: Docker serves on port 8080 (Dockerfile:1, docker-compose.yml:6), stated in neither README nor CLAUDE.md:104-109; STATUS.md:50 says the image was never built. UNSURE whether it works after CLAUDE.md:83, because the mounted `.bundle/config` points bundler at the host's `vendor/bundle`. Fix: build once, note the port. Effort S
- [NIT] docs/DECISIONS.md:592: D-032 uses a different entry format (Date, Status, Rejected) from D-001 to D-031 (docs/writing-style.md:102-103). docs/STATUS.md:67-69 dates stop at D-031 and say D-001 to D-013 where DECISIONS.md:14 says D-012. Effort S
- [NIT] docs/cycling-data.md:3: the opening and "Alternatives considered" (:107-113) repeat D-018 (DECISIONS.md:283-301), price included. Fix: link to D-018. Effort S
- [NIT] docs/prompts/multi-agent-reviewer.md:1: referenced by no file. Fix: link it from site-guide.md "History" or delete. Effort S
- [NIT] _data/claire_genetics.yml:2: points to `_sass/_projects.scss`; the classes are in `_sass/site/_claire.scss:9`. `_data/claire.yml:3` omits `img_position`. `_data/icons.yml:5` names a package source specific to one machine. Effort S

## 2. Reproducibility

Answers:

- **Build-time network:** none needed. `third_party_libraries.download` is false (`_config.yml:393`) and the citation-plugin tags are never invoked.
- **Build date on pages:** footer "Last updated" and copyright year on every page (`_includes/footer.liquid:19,27`, `_config.yml:20`), and the search index cache-buster (`_includes/scripts.liquid:48`).
- **Viewer's clock:** the cycling pace line (assets/js/pages/cycling.js:32,59,84), as D-024 and D-028 intend.
- **Run-time inputs:** d3, echarts, medium-zoom and swiper are pinned by version and hash and tested with the CDN blocked (tests/test_frontend.py:167-168). The unpinned inputs are covered in the findings below; the GitHub avatar (`_pages/code.md:143-144`) is one more.

Findings:

- [SHOULD] .github/workflows/deploy.yml:78: the "Convert large images" step matches `assets/img/og-image.png`, `prof_pic.jpg` and `projects/og/cycling-acadia.jpg`. `scripts/prep_images.py:171-174` then converts every image in both folders, adding about 10 unreferenced WebP files to each deploy (og images are JPG or PNG on purpose, CLAUDE.md:223). Errors print and exit 0 (prep_images.py:148-149). The `images` feature exists only for this step (pixi.toml:41-43). Fix: delete the step and the feature. Effort S
- [SHOULD] docs/STATUS.md:132: lists `jemoji` as an unused gem, but removing it alone breaks every build. `_plugins/google-scholar-citations.rb:1` and `_plugins/inspirehep-citations.rb:1` require `active_support/all`, which is in `Gemfile.lock` only through jemoji (Gemfile.lock:86-88,139-142). Fix: delete the two plugins in the same change. Effort S
- [SHOULD] _config.yml:394: 15 of 19 `third_party_libraries` are used by no page (only d3, echarts, medium_zoom, swiper are named: `_includes/scripts.liquid:5`). `check_sri.py` still downloads all of them weekly, and `polyfill` (:498-501) has no hash. Fix: delete bootstrap-table, chartjs, diff2html, highlightjs, imagesloaded, img-comparison-slider, leaflet, mathjax, masonry, mermaid, polyfill, pseudocode, vega, vega-embed, vega-lite. Effort S
- [SHOULD] _data/bikes.yml:3: 21 photo URLs in use (29 in `_data/`) point at GitHub release `images-v1`, which is mutable (`--clobber`, scripts/publish_images.sh:33-36) and checked by nothing. `.github/workflows/broken-links.yml:63` reads only `.md` and `.html`, and deploy.yml:112 is offline. A removed asset shows a broken image with every check green. Fix: add a HEAD check of `_data` URLs to External checks. Effort M
- [SHOULD] scripts/publish_images.sh:12: needs untracked `assets/img/originals/`, which `.gitignore` does not cover, so photo originals can be committed to a public repo by accident. Fix: add the folder to `.gitignore`. Effort S
- [SHOULD] scripts/render_og_image.py:33: Inter is fetched from Google Fonts at run time, unpinned (also scripts/render_project_art.py:48,85-100), while the site serves `assets/fonts/inter-latin.woff2` (D-031). Fix: inline the repo's file in `render_og_image.py`; commit or pin the TTF for matplotlib. Effort S
- [SHOULD] Gemfile:5: six gems do nothing for the built pages. Fix: remove them with `_config.yml:203,210,211`, after the plugin deletions above. Effort S
  - `classifier-reborn` (:5): no `lsi` setting.
  - `unicode_utils` (:18): no reference; `_plugins/remove-accents.rb:6` uses i18n.
  - `jekyll-feed` (:8): no posts, `rss_icon: false`.
  - `jekyll-toc` (:15): `{% toc %}` appears only in `_layouts/post.liquid:67`.
  - `jemoji` (:16): no shortcode in any text.
  - `css_parser` (:22): only the disabled download path (`_plugins/download-3rd-party.rb:2,192`).
- [NIT] pixi.toml:50: `piexif` is imported but never used (scripts/prep_images.py:38-42); `actionlint` and `shellcheck` (:60-61) are never run; `urllib3` is imported directly (scripts/sitelib/http.py:13) but not declared. Effort S
- [NIT] .gitignore:1: no `.env`, `.claude/settings.local.json` or `.lighthouseci/`, though local secrets are expected (STATUS.md:121-123). Effort S
- [NIT] _includes/footer.liquid:27: "Last updated" is the build date in the runner's UTC, so it moves with every weekly data deploy, not with content. Fix: if unwanted, use the last commit date. Effort S
- [NIT] _config.yml:130: the verification meta tag (`_includes/metadata.liquid:3-5`) carries the id of the HTML file that already verifies the site (`google4c76b57158d30499.html:1`). UNSURE that Google accepts a file id as a meta token. Fix: turn the tag off if Search Console shows the file method. Effort S
- [NIT] _includes/head.liquid:179: GoatCounter's `count.js` and Altmetric's embed (assets/js/site.js:222) load unversioned with no integrity hash. Effort S
- [NIT] .github/workflows/deploy.yml:89: `JEKYLL_GITHUB_TOKEN` is passed to the build; no plugin reads it. Effort S

## 3. Streamlining

- [MUST] _data/bike_gallery.yml:1: no template, script or test reads it. The same is true of `_data/cycling_locations.yml:1` (STATUS.md:136 knows the second). docs/site-guide.md:89 lists both as feeding the cycling page. Fix: delete both files and the two names. Effort S
- [MUST] _layouts/cv.liquid:73: 829 lines of template code can never run, although D-029 says unused upstream files were removed. Fix: delete. Effort M
  - The `site.data.resume` branch (:73-143) with 12 `_includes/resume/*.liquid`.
  - `_includes/cv/{list,map,nested_list,list_groups}.liquid`: `_data/cv.yml:2,109,242` uses three other types.
  - `_includes/project_intro.liquid`, `_includes/repository/repo.liquid`, `assets/css/project-intro.css`: `page.project_intro` is never set (`_layouts/page.liquid:14-24`).
  - `_includes/video.liquid` (`_layouts/bib.liquid:463-466`).
  - `_includes/projects_horizontal.liquid` with `_pages/projects.md:25-32,42-66`.
  - `_layouts/none.liquid`.
- [MUST] _config.yml:191: 1.6 MB of tracked files nothing uses. Fix: delete; then drop `_config.yml:191-195` and `.prettierignore:6,8,9,24`, which name paths that no longer exist. Effort S
  - Three `.map` files excluded from the build (:191-193).
  - `assets/css/jupyter*.css`: no page links them.
  - `assets/img/publication_preview/brownian-motion.gif` and `wave-mechanics.gif` (al-folio samples).
  - `assets/img/projects/placeholder-{fun,work}.svg`.
- [SHOULD] _config.yml:31: keys nothing reads. Fix: delete. Effort S
  - `repo_trophies` (:31-34); `repo_theme_*` (:29-30) and `_data/repositories.yml:18` (read only by the dead `repo.liquid`).
  - `pubmed_url` (:98); three analytics ids (:125-127); `announcements.scrollable` (:150); `more_authors_animation_delay` (:322).
  - News `defaults`, `permalink` and the sitemap default (:139-143, :224-230, whose comment contradicts :141-142).
  - `assets/libs/**/*` (:240); about 40 blank social keys (:72-112).
  - Read but never set: `site.strava_userid` (`_includes/metadata.liquid:185`, `_includes/social.liquid:111`).
- [SHOULD] _news/2021-03-15-phd.md:2: `layout: post` and `related_posts: false` (all nine items) have no visible effect. The collection has `output: false` (`_config.yml:142`) and `_includes/news.liquid:22` uses `item.content`. They are the only users of `_layouts/post.liquid`, `_includes/citation.liquid` and jekyll-toc. UNSURE whether Jekyll still renders the layout for unwritten items. Fix: drop both keys and the recipe line at docs/site-guide.md:180, then the layout. Effort S
- [SHOULD] _includes/head.liquid:143: ids are typed where config has them. Fix: fill the config keys and build `head.liquid` from `site.*`. Effort M
  - Scholar and ORCID: `_config.yml:91,97`, `_includes/publication_meta.liquid:5,9`, head.liquid:143-144.
  - GitHub handle: `_pages/code.md:134,141,150`.
  - Site URL: `_config.yml:18,66` and head.liquid:102-103,160,170.
  - The homepage emits two sameAs lists, one from config (`_includes/metadata.liquid:108-262`) and one typed (head.liquid:142-151) with Semantic Scholar, Scopus and ResearchGate ids that `_config.yml:96,99,100` leave blank.
- [SHOULD] scripts/update_github.py:62: pages through every repo to sum stars and writes `name`, `public_repos`, `followers`, `total_stars` (:97-100), which no page shows since D-026. Each extra request is another way for the weekly run to fail. Fix: drop `all_repos()` and the four fields. Effort S
- [SHOULD] _data/icons.yml:107: `fa-clipboard`, `fa-clipboard-check` (:112), `fa-laptop` (:187), `fa-thumbtack` (:282) are used nowhere; `fa-calendar`, `fa-hashtag`, `fa-tag` (:72,172,272) only by the post layout. D-030 says only used icons are included, but `tests/test_frontend.py:80-85` checks one direction. Fix: delete them and assert both directions. Effort S
- [SHOULD] _data/hass_stats.yml:7: all four values are empty, so the stat block at `_projects/fun_home_assistant.md:19-39` never renders (docs/design.md:45 lists it). Fix: fill them or remove the block, file and styles. Effort S
- [NIT] _data/contributions.yml:31: `featured: true` (:31,41,69) and `data-featured` (`_pages/code.md:101`) are read by nothing since D-028. `filtered_bibtex_keywords` (`_config.yml:287-318`) acts only on `bibtex_show` entries (none) and names fields that do not exist. `publication_stats.selected` (`_plugins/publication-stats.rb:26`) has no reader. Effort S
- [NIT] _projects/fun_travel.md:8: Swiper loads for a gallery with `photo_count: 0` (:12), and the placeholder (:65-68) can never show (assets/js/pages/travel.js:487-488). Fix: drop `swiper` and the placeholder until photos exist. Effort S
- [NIT] _data/cv.yml:10: each multi-role job states its titles twice. `previous_title` and `previous_year` (:10-11, 32-33, 64-65) repeat `roles[1]` (:19-20, 41-42, 70-71), and the top `title` repeats `roles[0]`. `_includes/cv/timeline.liquid:60-74` reads one form, `time_table.liquid:74-75` the other. Fix: derive `previous_*` from `roles`. Effort S
- [NIT] _projects/fun_cycling.md:14: other repeated facts. Effort S
  - km to mile factor: :14,78 and assets/js/pages/cycling.js:2.
  - Release base URL: 29 times across four data files.
  - EASD abstract URL: `_news/2026-10-01-easd-surmount5.md:8`, `_projects/work_lilly_proteomics.md:43`, `_data/cv.yml:173`.
  - Dissertation URL: `_news/2021-03-15-phd.md:8`, `_data/cv.yml:97`.
  - Chart palette: scripts/render_project_art.py:32-39, scripts/render_travel_card.py:31-35, assets/js/pages/cycling.js:41.
  - `#18bcf2`: `_projects/fun_home_assistant.md:73-75`, `_sass/site/_home-assistant.scss:80`.
- [NIT] _projects/fun_home_assistant.md:60: data is printed into attributes without `escape` (`data-desc`; also `_projects/fun_cycling.md:75,96`, `_projects/fun_cocktails.md:63`). A double quote in a description would break the tag. `_includes/research_themes.liquid:17` shows the safe form. Effort S
- [NIT] _pages/code.md:146: the `src=""` avatar fallback cannot be reached now that the stats script fails loudly. Effort S

Navigability: yes, in three steps for most elements (site-guide Pages table, then the source file, then the data file). The exceptions are the Scholar row, the undocumented front-matter keys, and the missing workflow row, all listed in section 1.

## 4. Simplification (proposals)

- [SHOULD] _plugins/download-3rd-party.rb:192: with `download: false` only the `{{version}}` substitution (:170-190) runs. The other 230 lines, `css_parser` (Gemfile:22), `.gitignore:9` and `_config.yml:240,393` exist for a switch that is off. Fix: keep the loop only. This concentrates complexity. Effort M
- [SHOULD] _plugins/google-scholar-citations.rb:1: no bib entry has the ids these plugins need. Fix: delete it with `inspirehep-citations.rb`, the badge branches at `_layouts/bib.liquid:412-436`, the Dimensions gate (`_includes/scripts.liquid:53-55`) and `_config.yml:282-284`. This removes two build-time network paths and both `rescue Exception` (:63; inspirehep :43). Effort S
- [NIT] _pages/projects.md:14: 67 lines become about 20 once the dead branches go. Effort S
- [NIT] _config.yml:344: jekyll-imagemagick now serves one image (tests/test_frontend.py:58-60). Committing its three WebPs would let ImageMagick leave pixi.toml:14 and Dockerfile:10. This moves work to a manual step instead of removing it; UNSURE it is worth it. Effort M

## 5. Test health (cross-file; the suite log)

Suite log:

- Totals: 51 passed in 0.73 s, then 130 passed and 2 skipped in 75.2 s.
- Skips: `tests/test_update_github.py:9` and `tests/test_update_publications.py:9`, both `importorskip("requests")`. Both files pass in the `ci` environment (3 and 3).
- Ten slowest, all "call" phase:
  1. `test_homepage_layout_shift_on_a_phone`, 3.15 s
  2. `test_filters_keep_only_talks_and_press_of_listed_papers`, 2.88 s
  3. `test_publication_filters`, 2.77 s
  4. `test_cycling_charts_and_bike_carousel`, 2.62 s
  5. `test_homepage_count_up_ends_on_real_numbers`, 2.58 s
  6. `test_cocktail_carousel_arrows_and_dots`, 2.06 s
  7. `test_publication_search_and_toggles`, 1.85 s
  8. `test_search_palette_loads_on_first_use`, 1.82 s
  9. `test_search_placeholder_and_group_labels_meet_contrast`, 1.24 s
  10. `test_site_search_opens`, 1.19 s
- No setup phase appears among the 30 slowest. The 16 `test_pages_work_with_the_cdn_unreachable` cases take about 1 s each.

Findings:

- [SHOULD] tests/test_frontend.py:102: the static server and Chromium launch are written twice (also tests/test_interactive.py:43-65) and a third time in scripts/build_cv_pdf.py:25-35, so the suite starts two servers and two browsers. `SITE` also differs: test_frontend.py:20 honors `SITE_DIR`, test_interactive.py:26 does not, so docs/site-guide.md:144 tests two different builds. Fix: one `tests/conftest.py`. Effort S
- [SHOULD] tests/test_interactive.py:29: a broken environment turns green instead of red. `importorskip` guards hard dependencies (:29; tests/test_frontend.py:22-23; tests/test_update_github.py:9; tests/test_update_publications.py:9), and `skipif` covers a missing build (test_interactive.py:30, test_frontend.py:24). Fix: plain imports; fail, not skip, when `GITHUB_ACTIONS` is set. Effort S
- [SHOULD] scripts/build_cv_pdf.py:61: nothing checks the CV PDF beyond its existence (the offline link check), so a print-style regression would ship. Fix: a browser test with print media emulation: print header visible, every skill chip shown (D-028). Effort M
- [SHOULD] scripts/check_site.py:207: docs/site-guide.md:117-119 says it recomputes every number, but several are not covered. Fix: add the checks, or count bikes in the template. Effort S
  - The CV page count and Selected list (`_includes/cv/bibliography.liquid:5-6`).
  - Per-journal counts (`_layouts/about.liquid:93`).
  - Repo stars and forks (`_pages/code.md:54-59`).
  - Featured-ride miles (`_projects/fun_cycling.md:78`).
  - "Six bikes ... four LeMond ... two" typed at fun_cycling.md:4,87 against `_data/bikes.yml` (6 entries today).
- [NIT] tests/test_interactive.py:326: asserts "memory leak" is absent from homepage news (:326-334), but no news item contains it since D-028 and none sets `homepage: false`, so `_includes/news.liquid:7` is untested. The gallery branch (:186-190) never runs with zero photos. Effort S
- [NIT] CLAUDE.md:27: nothing runs the em dash grep (not in tests, workflows or `.pre-commit-config.yaml`), though D-009 requires it to be empty. Fix: a three-line test. Effort S

## 6. Extra lines

**a. CI scope**

- `deploy.yml`: pull requests, push to master (not docs), after three data workflows, manual.
- `lint.yml`: pull requests, manual.
- `broken-links.yml`: pull requests and push, path-filtered.
- `external-checks.yml`: Mondays, manual.
- `lighthouse.yml`: after a master deploy, with "warn" assertions only (lighthouse.yml:44-47), so it can never go red.
- Never checked: the em dash rule, workflow syntax, Python lint or types, external links in `_data/*.yml` and `papers.bib`, CV PDF content, the Docker build, the `osx-arm64` half of `pixi.lock`.
- Bot-opened pull requests get only `deploy.yml` (update-publications.yml:3-4).
- A red signal that can be missed: stale data is a warning annotation only (scripts/check_site.py:303-304), for example 79 days without a ride (STATUS.md:62).

**b. Workflow safety**

- Every workflow defaults to `contents: read` with write scoped per job; the ride payload goes through the environment (add-ride.yml:54-56).
- [SHOULD] .github/workflows/update-scholar.yml:24: third-party actions are pinned by tag, not commit (`prefix-dev/setup-pixi@v0.11.3` in jobs holding `contents: write` and `SERPAPI_KEY`, :34; `lycheeverse/lychee-action@v2.9.0`). Fix: pin by SHA. Effort S
- [NIT] .github/workflows/update-scholar.yml:46: `[skip ci]` does nothing here (the redeploy comes through `workflow_run`, D-011) and differs from update-github.yml:45. Effort S

**c. Fail loudly**

- See scripts/prep_images.py:148-149 (section 2), the two `rescue Exception` (section 4) and the silent skips (section 5).

**e. Hygiene**

- [NIT] .github/ISSUE_TEMPLATE/config.yml:4: issue templates send visitors to al-folio's discussions. `.github/stale.yml`, `.github/release.yml`, `.all-contributorsrc:6` and `.pre-commit-config.yaml:1` (pre-commit is in no environment) are upstream leftovers. `.devcontainer/devcontainer.json:5,10` builds from an unpinned upstream image (STATUS.md:133). Fix: delete. Effort S
- [NIT] .github/workflows/broken-links.yml:63: scans `docs/superpowers/` history, so a dead link in a frozen note can fail a pull request; :15-20 and :57-61 name files that no longer exist. Fix: exclude the folder, or retire the workflow as STATUS.md:135 suggests. Effort S

**OTHER**

- [MUST] _includes/head.liquid:170: the WebSite `SearchAction` advertises `/publications/?query={search_term_string}`, but `assets/js/bibsearch.js:34-40,196` reads only `show`, `theme`, `journal` and the URL hash, so that URL searches nothing. `tests/test_frontend.py:44-47` only checks that the JSON parses. Fix: use `/publications/#{search_term_string}` or drop the action. Effort S
- [SHOULD] _data/travel_cities.yml:152: city and country coordinates are the first Timeline visit rounded to 4 decimals, about 11 m (scripts/parse_location_history.py:314-316,323-325). Fix: round to 2 decimals in the parser and both files (no visible change at map scale); owner's call. Effort S
  - 45 of 56 cities keep that precision, 14 of them Massachusetts towns.
  - The United States row (`_data/travel_countries.yml:8-9`) is the same point as Medford.
  - They are published in the page source (`_projects/fun_travel.md:75-76`).
  - UNSURE whether any is a private address, but D-013, D-018 and D-028 each chose to withhold this kind of detail.
- [SHOULD] docs/STATUS.md:109: a public file carried owner-only security to-dos. Fix: remove the lines and keep such to-dos out of the repo. Effort S
- [NIT] docs/DECISIONS.md:537: a machine-specific package mirror setup (also STATUS.md:56-58) sits in a public personal repo. Owner check. Effort S

## Fine as is

- Decisions citing old paths (D-010 and D-027 `_sass/_custom.scss`, D-016 `_includes/scripts/...`, D-024 `assets/js/cycling.js`) and D-029's heading "One pixi environment" with six environments: entries are append-only and anchors must not change (DECISIONS.md:8-12); D-030 records the move.
- `docs/superpowers/` is stale by declaration (STATUS.md:151-153, site-guide.md:219-220).
- The role title in seven places: the Tagline checklist is the settled answer (CLAUDE.md:67-74).
- `scripts/check_site.py` keeps its own copies of unit factors and counting rules; independence is its purpose (check_site.py:4-6).
- Tracked generated files (`cycling_stats.json`, `cycling_calendar.json`, card art, `og-image.png`): the build reads them and they need network or Chromium to remake (D-007, D-018, D-025).
- Paper-figure crops and the 5:2 composites have no script: hand-made from published figures (D-004 to D-006). No finding here proposes changing any figure, photo or graphic (D-023, D-025).
- `_sass/_distill.scss`, `_tabs.scss`, `_typograms.scss` and `html.transition` in `_base.scss`: upstream, untouched by rule (CLAUDE.md:194-195, D-027), and PurgeCSS strips what is unused.
- `.git-blame-ignore-revs`: both hashes exist in this repo's history. `LICENSE` is al-folio's MIT text and must stay.
- Fun pages and `_pages/code.md` are mostly HTML and Liquid inside content files; moving them into includes would only move the lines.
- The `homepage: false` news filter has no current user but is a documented mechanism (D-026, D-028).
- The thesis as `@article` with `counted = {false}` (D-019); year ranges stored as `2021 - 2023` (writing-style.md:104-105).
- `assets/js/search/` vendored with commented fixes (CLAUDE.md:201-203).

## Prioritized recommendations

Immediate fixes (small, clear payoff):

1. Fix the project order sentence in the site guide (site-guide.md:67, :84).
2. Fix or drop the `SearchAction` URL (head.liquid:170).
3. Append D-033 and refresh STATUS for the two commits after `d4b3c7a`.
4. Delete the dead data files, the 1.6 MB of unused assets, and the "Convert large images" deploy step with its `images` feature.
5. Add `assets/img/originals/` and `.env` to `.gitignore`; remove the owner-only notes from the STATUS lines.
6. Add the Chromium install line and the `pixi run` prefixes to the docs and script docstrings.

Worthwhile follow-ups:

1. One cleanup change, in this order: the two citation plugins and their badge branches, then `jemoji`, `jekyll-toc`, `jekyll-feed`, `classifier-reborn`, `unicode_utils`, the dead templates (829 lines), the 15 unused CDN entries, and the unread config keys.
2. Tests: one `conftest.py`; fail instead of skip on CI; a print-layout test for the CV; the missing `check_site.py` numbers; icon and em dash checks.
3. A weekly HEAD check of URLs in `_data/*.yml`; scripts for the og JPGs and the 900 px release photos.
4. Doc gaps: front-matter table, recipe fields, Update pixi.lock rows, image pipeline wording, credit-line wording.
5. Owner calls: round the travel coordinates; fill or remove the Home Assistant stats.

Optional polish:

1. Build `head.liquid` structured data from `site.*` and `cv.yml`.
2. Trim `download-3rd-party.rb` to the version loop.
3. Remove upstream GitHub meta files and the devcontainer.
4. Record the al-folio base version.
5. Derive `previous_*` roles in `cv.yml`.

SUMMARY:
All 63 assigned files (5,206 lines) were read in full; 80 doc links and anchors resolve and every cited bib key exists.
The two test files the suite log skipped pass in the locked environment (3 and 3).
Five MUST items: one site-guide sentence that would misplace a new work project, a search URL in structured data that searches nothing, two data files nothing reads, 829 lines of unreachable template code, and 1.6 MB of unused tracked assets.
The handoff docs are two commits behind, and D-028's Pfizer wording no longer matches the page with no entry saying why.
A deploy step converts about 10 images nobody references on every deploy.
Removing `jemoji` as STATUS suggests would break the build unless two unused plugins go first.
Docs overstate two things: the image pipeline ("responsive" WebP) and the lockfile claim ("nothing unpinned"); a fresh clone also lacks the Chromium install step.
Checks miss the CV PDF content, several displayed numbers, release-hosted photos, and silent test skips.
Two owner items touch privacy and security: 4-decimal travel coordinates in a public file, and token to-dos recorded in STATUS.

ANSWER-END

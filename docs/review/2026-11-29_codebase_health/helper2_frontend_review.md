## Coverage

- **Assigned:** 103 files, 14,432 lines (`assign/2_frontend.txt`). Ledger: `/tmp/claude-1000/-home-dnanexus-joshchiou-github-io/42052400-cda2-4925-90f6-b6765fdb7872/scratchpad/tidy/h2/ledger.tsv` (103 rows; 113 findings counted per file).
- **Read in full:** 98 files, which includes the three 0-line `.gitkeep` files. 13,233 of 14,432 lines were read by eye.
- **Read in part:** 1 file. `assets/img/projects/fun/home-assistant.svg` is a generated matplotlib SVG. I read lines 1-430 and the 70 structural lines after them. I checked the other 1,195 lines with a regex: each holds only path coordinates.
- **Checked with tools, not read by eye:** 4 single-line machine files.
  - `assets/css/bootstrap.min.css.map`, `assets/css/mdb.min.css.map` and `assets/js/bootstrap.bundle.min.js.map` parse as source-map v3 JSON.
  - `assets/json/world-countries.geojson` parses (177 features, `name` only), and I checked its names against `_data/travel_countries.yml`.
- **Unread:** none.
- **How the cross-file questions were checked:**
  - Every `{% include %}` and every `layout:` in tracked files was grepped. This also covered `--template` and `bibliography_template`.
  - Every bib field `bib.liquid` reads was counted in `papers.bib`.
  - A script (`h2/css_classes.py`) matched the classes in each site partial against templates, pages, data and JS.
  - A second script (`h2/icons_check.py`) compared `_data/icons.yml` with icon classes in both directions.
  - Every JS file was matched against `_includes/scripts.liquid`, `libs:`, `scripts:` and module imports.
  - Hex colors and media queries were grepped across partials and scripts.
- No tests were run, no site was built and no browser was used.

## Findings

### 1. Documentation against itself and the code

- [MUST] docs/STATUS.md:132: this line calls `inspirehep-citations.rb` and `google-scholar-citations.rb` unused, but `_layouts/bib.liquid:419-420` and `:431-432` still contain their Liquid tags. Liquid rejects unknown tags at parse time, so deleting only the plugins breaks the build. No bib entry has `google_scholar_id` or `inspirehep_id`, so those badge blocks are dead. Fix: delete the badge blocks and the plugins in one change, and correct STATUS. Effort S
- [SHOULD] CLAUDE.md:45-49: the list of customized template files is incomplete.
  - Edited by the site (per git log) but not listed: `header.liquid`, `footer.liquid`, `news.liquid`, `projects.liquid`, `figure.liquid`, `social.liquid`, `_layouts/cv.liquid`, `cv/time_table.liquid`.
  - Written by the site and not listed: `cv/timeline.liquid`, `cv/skill_chips.liquid`, `breadcrumbs.liquid`, `commas.liquid`, `bib_search.liquid`, `bib_search_item.liquid`.
  - Fix: list them, or say which files are still pure upstream. Effort S
- [SHOULD] assets/js/site.js:32 and :62 point to `_sass/_custom.scss`. The rules are now in `_sass/site/_global.scss:76-98` and `_sass/site/_publications.scss:469-508`. `_data/claire_genetics.yml:2` likewise points to `_sass/_projects.scss` instead of `_sass/site/_claire.scss`. Fix: update the three paths. Effort S
- [SHOULD] _includes/projects.liquid:25: project card titles are `<h2>`, at the same level as the section label `<h2 class="category">` (_pages/projects.md:18). docs/design.md:108-109 says card titles are h3. `_cards.scss:45-51` sets the size, so the look should not change. Fix: use h3. Effort S
- [NIT] assets/js/theme.js:1: the comment "Has to be in the head tag, otherwise a flicker effect will occur" is stale. The file is deferred, and the inline head script prevents the flicker (D-016). Effort S
- [NIT] assets/js/pages/code.js:64: the comment "show only featured items initially" is stale. With no filter, everything shows (D-028), and nothing reads `data-featured` (_pages/code.md:101) any more. Effort S
- [NIT] assets/js/pages/cycling.js:339: the comment says the goal line projects "where 1000 mi lands on the x axis". The code draws a flat line at `GOAL_MILES`. Effort S
- [NIT] _sass/site/_home.scss:232 calls the PDF "a quiet text link". `about.liquid:69-76` renders a third button, per D-028. docs/site-guide.md:26-27 repeats the stale wording. Effort S
- [NIT] assets/img/og-image.svg:2 says to run `python3 scripts/render_og_image.py`. CLAUDE.md's tagline step 5 uses `pixi run -e figures python ...`. Effort S
- [NIT] Comment hygiene:
  - `_sass/site/_tokens.scss:1` repeats the header that follows at `:3-6`.
  - `_sass/site/_print.scss:1` and `:3` are the same comment.
  - `_sass/site/_global.scss:146` and `:231`, and `_sass/site/_cards.scss:91`, carry dated review banners, which is history in code comments.
  - Effort S

### 2. Reproducibility and fetched inputs

- [SHOULD] _config.yml:394-542: 15 of the 19 third-party libraries are loaded by no page. Pages load only d3, echarts, medium_zoom and swiper (`libs:` in `_projects/*.md`, via `scripts.liquid:12-22` and `head.liquid:85-92`). The echarts `dark_theme` file is never loaded either. `check_sri.py:75` downloads every entry each week. `download-3rd-party.rb:170-184` is still needed to fill in `{{version}}`. Fix: drop the unused entries; CLAUDE.md:196 says to ask before touching this block. Effort S
- [SHOULD] _projects/fun_travel.md:8 and :12, with assets/js/pages/travel.js:487-488: the travel page loads Swiper's JS and CSS from the CDN for a gallery that cannot appear while `photo_count` is 0. Fix: drop `swiper` from the page's `libs:` until photos exist. Effort S
- [NIT] _includes/footer.liquid:4, :12, :19, :27: the copyright year and "Last updated" are the build date. Every weekly Scholar or GitHub rebuild moves "Last updated" without any reader-visible change. This answers the build-date question: yes. Fix: ask Josh whether to keep it. Effort S
- [NIT] _includes/head.liquid:179: the GoatCounter script URL is protocol-relative (`//gc.zgo.at`). It, and Altmetric's `embed.js` (site.js:222), run without SRI or a pinned version and are outside `check_sri.py`. Fix: use `https://` and note the two in docs/site-guide.md. Effort S
- [NIT] The three `.map` files total 1.28 MB, are tracked in git, and are excluded from the build (_config.yml:191-193). The vendored minified files still end in `sourceMappingURL`, so devtools gets a 404. Fix: delete the maps and their excludes. Effort S

### 3. Streamlining: dead code, duplicates, navigability

**Dead files**

- [MUST] _includes/resume/*.liquid (12 files, 428 lines) and _layouts/cv.liquid:73-142: these render only when `site.data.resume` exists (cv.liquid:4), and there is no `_data/resume.json`. Fix: delete. Effort S
- [MUST] _includes/cv/list.liquid, cv/map.liquid, cv/nested_list.liquid, cv/list_groups.liquid (101 lines), plus their dispatch at cv.liquid:50-55 and :58-59 and their styles at _sass/_cv.scss:96-162: `_data/cv.yml` uses only `time_table`, `bibliography` and `skill_chips`. Fix: delete. Effort S
- [MUST] _includes/project_intro.liquid, _includes/repository/repo.liquid, assets/css/project-intro.css, _layouts/page.liquid:14-25 and _includes/head.liquid:81-83: no page sets `project_intro`. `repo.liquid` would also call the external github-readme-stats service. Fix: delete. Effort S
- [MUST] _includes/projects_horizontal.liquid: used only when `horizontal` is true (_pages/projects.md:25 and :50), and the only projects page sets it false (:9). Fix: delete. Effort S
- [MUST] _layouts/none.liquid: no file uses `layout: none`. Fix: delete. Effort S
- [MUST] _layouts/post.liquid and _includes/citation.liquid: `post` is the layout only of `_news` items (_config.yml:140), and `_news` has `output: false` (:142), so the layout never reaches a page. `citation.liquid` is included only from post.liquid:77. The `page.inline` noindex branch at metadata.liquid:53 is dead for the same reason. Fix: delete both, and drop `layout: post` from the config default and the nine news items (and from the recipe in site-guide.md:180). Effort S
- [MUST] _includes/video.liquid: included only at bib.liquid:466, behind `enable_video_embedding`, which is off. No bib entry has `video`. Fix: delete. Effort S
- [MUST] assets/img/projects/placeholder-fun.svg and placeholder-work.svg: nothing references them. Fix: delete. Effort S
- [MUST] assets/css/jupyter.css, jupyter-grade3.css and jupyter-monokai.css (7,899 lines, tool-only files): nothing references them. The only related code is theme.js:66-77. Fix: delete. Effort S
- [SHOULD] _sass/_distill.scss, _tabs.scss and _typograms.scss (351 lines, imported at main.scss:22, :24 and :25): no template, page or script uses `d-article`, `.tab` or `.typogram`. They are upstream partials the site no longer needs (CLAUDE.md:194 asks to keep `_sass/*.scss`). PurgeCSS already strips them from the deployed CSS. Fix: delete them and their imports. Effort S

**Dead branches**

- [SHOULD] _layouts/bib.liquid has branches for bib fields that no entry has. Removing them makes five plugins removable, in the same change.
  - Coauthor links (111-120) need `remove-accents.rb`.
  - The hook (261-264) needs `file-exists.rb`.
  - `bibtex_show` (297-299, 454-461) needs `hide-custom-bibtex.rb` and the pygments CSS.
  - The Scholar, Inspire and Dimensions badges (375-438) need the two citation plugins and scripts.liquid:53-55.
  - Also dead: annotation (222-231), award (276-280, 440-445), arxiv (294-296), supp, poster, slides and blog (316-347), `author_others` (153-166), and location and `additional_info` (255-260).
  - `note` (270-272) renders an empty `<div class="periodical">` under every entry.
  - Keep `code` and `website`, which are in the SURMOUNT-5 checklist.
  - Effort M
- [SHOULD] assets/js/theme.js:30, :33-51, :66-77, :99-191: handlers for giscus, mermaid, diff2html, echarts code blocks, vega-lite and Jupyter. No page loads these or has their elements, and the file runs on every page. Fix: delete about 110 lines. Effort S
- [SHOULD] assets/js/site.js has three dead pieces.
  - :14-26 marks tables for bootstrap-table, which is never loaded. The only tables (news and CV) are excluded by the same condition.
  - :144 removes MDB "waves" classes that nothing adds since D-031.
  - :8-12 repeats theme.js:57-64.
  - Fix: delete. Effort S
- [SHOULD] _includes/head.liquid:14-24 and :70-77, with assets/css/jekyll-pygments-themes-{github,native}.css (441 lines): these load only on pages with code blocks, and no page or bib entry produces one. Fix: delete unless code blocks are planned. Effort S
- [SHOULD] _sass/site/_home-assistant.scss:188-204: phone-only rules for `.hass-stats`/`.hass-stat`. The base rules, including `.hass-stat-val` and `.hass-stat-label`, were deleted in 78cdf28. _projects/fun_home_assistant.md:19-39 renders the stat tiles as soon as `_data/hass_stats.yml` gets values, which its header invites, and they would then be unstyled. Fix: restore the four base rules from 78cdf28, or delete the markup and the phone rules. Effort S
- [SHOULD] _sass/site/_icons.scss:49-58: `.fa-lg` and `.fa-fw` match nothing. Four `_data/icons.yml` entries are never used: :107 fa-clipboard, :112 fa-clipboard-check, :187 fa-laptop, :282 fa-thumbtack. In the other direction, every icon class in a rendered branch is defined. Fix: delete. Effort S
- [SHOULD] _pages/code.md:143-147 and _sass/site/_code.scss:85-91: the GitHub avatar is always `display: none`, but the browser still downloads it. Fix: delete the image and the rule. Effort S
- [NIT] Smaller dead pieces:
  - _includes/cv/timeline.liquid:39-41 maps "UC San Diego" to its full name, but the only entry with that institution (cv.yml:47-48) is skipped at :6.
  - The "2 roles" fallback at :67 never fires.
  - _includes/footer.liquid:1-15 is a `footer_fixed` branch that is off (_config.yml:49) and copies :17-30.
  - _includes/scripts.liquid:53-55 loads the Dimensions script, which no entry uses.
  - Effort S
- [NIT] More unused rules and files:
  - _sass/_variables.scss:40-44: the icon-font paths are unused since D-030.
  - _sass/_cv.scss:167-231: upstream TOC styles and a commented-out block.
  - _sass/_cv.scss:351-367: `.timeline-dot*` never renders, because every timeline item has an `icon_label`.
  - The `.gitkeep` files in `fun/cocktails/` and `fun/home-assistant/` mark directories nothing uses (gallery photos come from the release). `work/.gitkeep` sits beside six images.
  - Effort S
- [NIT] _includes/news.liquid:32: `text-end` is a Bootstrap 5 class, and the site ships Bootstrap 4.6.2, so "View all news" is left-aligned. Fix: drop the class, or use `text-right` if Josh wants it right-aligned (a visible change). Effort S

**Duplicated facts and constants**

- [SHOULD] _includes/publication_meta.liquid:5 and :9 hard-code the Scholar id and ORCID from _config.yml:91 and :97. social.liquid and about.liquid:82 already read them from config. Fix: use `site.scholar_userid` and `site.orcid_id`. Effort S
- [SHOULD] _includes/head.liquid:96-175: the homepage JSON-LD repeats facts that live elsewhere.
  - It repeats name, URL and profile links from _config.yml:6-8, :18, :79, :88, :91, :97 and :98.
  - It adds a second `WebSite` object, with a different description from the one at metadata.liquid:249-267.
  - `jobTitle` (:104) is one of the five places in the tagline checklist, while cv.liquid:28-35 already reads the current role from cv.yml.
  - Fix: build these from config and cv.yml, and merge into one WebSite block. Effort S
- [SHOULD] _includes/cv/timeline.liquid hard-codes facts that belong in cv.yml.
  - :6 hard-codes the skipped title "Graduate Student Researcher".
  - :34 detects education by "PhD" or "BS," in the title.
  - :79 hard-codes " · Gaulton Lab", while cv.yml:98 already names the advisor.
  - cv.yml repeats `previous_title`/`previous_year` (:10-11, :32-33, :64-65) as `roles[1]` (:19-20, :41-42, :70-71).
  - Fix: add flags to cv.yml and use the section an item came from. Effort S
- [SHOULD] Travel colors are hand-synced between _sass/site/_travel.scss:137-146 and :307-331 and assets/js/pages/travel.js:19-27: 6 continent colors and 2 city-dot colors. Fix: define them once as CSS custom properties and have the JS read them. Effort S
- [SHOULD] Text on the accent color is a hard-coded `#fff` in about ten places, with a hand-kept dark-mode override list at _tokens.scss:24-31 and _global.scss:222-224.
  - The `#fff` sites: _home.scss:41, :47, :112, :259; _cycling.scss:146, :217, :356; _code.scss:315; _global.scss:211, :218.
  - Any new component with an accent background has to remember to join that list.
  - Fix: add a `--global-on-accent-color` token. Effort S
- [SHOULD] The phone breakpoint is written four ways.
  - `575px`: _claire.scss:34, _cycling.scss:33 and :259, _home-assistant.scss:188.
  - `575.98px`: _publications.scss:425.
  - `576px`: _home.scss:224 and _publications.scss:458. This overlaps Bootstrap's `min-width: 576px` (_base.scss:218).
  - JS: `< 576` at cycling.js:206, :412, :565, and travel.js:534.
  - Fix: one Sass variable and one `matchMedia` call. Effort S
- [SHOULD] Navigability: _sass/_cv.scss:40-54 and :233-546 hold the site's own CV components (skill chips, timeline, icon circles, grouped roles) inside an upstream-named file, while `_sass/site/_cv.scss` has 49 lines. CLAUDE.md:194 allows this. Fix: move them into `site/_cv.scss`. Effort M
- [NIT] Repeated self-author code in bib.liquid:
  - :159 and :209 hard-code "Chiou J".
  - The self-author test runs four times (:14-22, :98-110, :181-186, :198-206).
  - Initials are built three times (:35-40, :92-97, :174-179).
  - Fix: compute once per author. Effort M
- [NIT] Constants repeated across files:
  - The km-to-mile factor is in cycling.js:2, fun_cycling.md:14 and :78, and check_site.py:269.
  - Preprint DOI prefixes are in bib.liquid:281 and check_preprints.py:23.
  - `#1c1c1d` is in _tokens.scss:31, _global.scss:223 and travel.js:26 and :349.
  - `W=960, H=500` in travel.js:91-92 must match _travel.scss:350.
  - Effort S
- [NIT] Repeated numbers inside cycling.js and the CV PDF path:
  - cycling.js repeats `textColor` (:208, :254, :335), `splitColor` (:257, :336) and the chart heights (:413, :566).
  - The bike slide width `+ 16` (:501) must match the `gap: 1rem` in _cycling.scss:17.
  - The up and down colors differ between :276 and _cycling.scss:361-377.
  - about.liquid:70 and :74 hard-code the CV PDF path and file name that cv.liquid:11, :14, :80 and :83 build from `cv_pdf`.
  - Effort S
- [NIT] Selectors repeated in the same file, where the later block overrides the earlier:
  - _cards.scss: 26-28 against 95-103.
  - _home.scss: 14/238, 21/233 and 197/250.
  - `.bibsearch-form-input` is styled three times (_publications.scss:60-87 and :243-252, and _base.scss:1162-1176), with max-width 480 at :50 against 440 at :353.
  - _publications.scss `.badge-preprint`: 218-231 against 255-258.
  - _code.scss: 148 against 324-328.
  - _travel.scss: 53/349, 119/376 and 154/301; 381-384 repeats the global focus rule.
  - _home-assistant.scss: 22/239, 86 and 94 against 226-229, and an h5 rule (:174) where the markup uses h3.
  - _cocktails.scss: 9/76, and an h4 rule (:30) where the markup uses h3.
  - _claire.scss: 297/316.
  - _print.scss: two `@media print` blocks.
  - Overridden site edits in upstream files: _themes.scss:121-125 (by _publications.scss:500-508), _cv.scss:382-384 and :40-54 (by site/_cv.scss).
  - Fix: merge each pair. Effort S

### 4. Simplification (proposals)

- Social profile URL patterns exist three times: social.liquid, metadata.liquid:108-244 and search-data.js:99-524. One data map would remove about 400 lines and concentrate the logic.
- The stat-tile style exists three times: `.about-stat*` (_home.scss:64-88), `.travel-stat*` (_travel.scss:7-32) and the deleted `.hass-stat*`. design.md describes one component.
- The bib.liquid author loop, theme.js handlers and footer branch are covered above.

### 5. Test health (front-end slice)

- [SHOULD] Several interactions have no test: picking a paper in Ctrl+K (see OTHER), the CV roles chip (timeline.liquid:65), "Show all N skills" (site.js:93-100), "N more authors" (site.js:84-90) and medium-zoom on the cats page. The travel-gallery branch at test_interactive.py:185-192 cannot run while `photo_count` is 0. Fix: add tests for the first four. Effort S

### 6c. Fail-loudly in JavaScript

- [SHOULD] assets/js/pages/travel.js:89: if d3 is missing, the code returns silently and "Loading map…" (fun_travel.md:38) stays on screen forever. The fetch-failure path (:143-146) already shows "The map couldn't load." Fix: show the same message here. Effort S
- [SHOULD] _includes/figure.liquid:77: the `onerror` handler calls jQuery `$`, which is loaded with `defer` (scripts.liquid:9). A failed image can therefore throw a ReferenceError, and when it does run it removes every responsive `<source>` on the page. Fix: a plain-JS handler that touches only its own `<source>`. Effort S
- [NIT] More silent failures:
  - cycling.js:408, :422, :433 leave blank chart boxes with no message when echarts is missing.
  - site.js:296-339 keeps a failed palette load as a rejected promise, so search stays broken until reload. Fix: reset `loading` on failure.
  - highlight-search-term.js:83 also searches the text of the per-entry JSON-LD script (bib.liquid:470-482), so searching "doi" matches every entry.
  - Effort S
- [SHOULD] _includes/cv/timeline.liquid:65: an inline `onclick` breaks the rule at CLAUDE.md:58-59 that scripts live in files. Fix: a delegated handler in site.js. Effort S
- [NIT] _layouts/about.liquid:47, :110, :120: inline styles; `clear: both` already exists at _home.scss:9. Effort S

### OTHER

- [MUST] Picking a paper in the Ctrl+K palette lands on an empty list. Found by reading the code; I did not run it in a browser.
  - assets/js/search-data.js:566 sends the visitor to `/publications/#<bibkey>`.
  - bibsearch.js:195-199 treats any hash as a search term.
  - The key appears in none of the searched text (bib.liquid:32-50 and :70), so every entry is hidden and the page says "No publications match these filters."
  - Fix: in `readHash`, clear the search box and scroll when the hash names an element, or add the key to `data-search`. Add a test. Effort S
- [SHOULD] _includes/head.liquid:170: the structured-data SearchAction advertises `/publications/?query=…`. bibsearch.js reads the search term only from the hash (:195-199); the query string carries only show, theme and journal (:33-40). Fix: use `#{search_term_string}`, or drop the SearchAction. Effort S
- [NIT] news.liquid:22 and search-data.js:87 use `emojify`, but no content has emoji shortcodes and design.md:32-33 rules out emoji. STATUS.md:133 lists jemoji as unused. Fix: drop the two filters when the gem goes. Effort S

## Fine as is

- 36 icon classes in social.liquid are undefined. They are all in branches for profile ids that are empty in `_config.yml`, and D-030 includes only icons the site uses.
- The inline theme script in head.liquid:56-69 repeats theme.js logic, as D-016 intends.
- The unused blog, newsletter, pagination and `html.transition` sections in `_base.scss` stay (D-030: "upstream again"; D-027 keeps `html.transition`), and PurgeCSS strips unmatched rules from what ships.
- `download-3rd-party.rb` is still needed to fill in `{{version}}`.
- The `typeof Swiper` and `typeof mediumZoom` guards keep pages clean when the CDN is unreachable, which test_frontend.py:168-174 checks.
- Altmetric and GoatCounter cannot be pinned, because the vendors don't publish versioned files.
- Vatican City is missing from the 110m geojson. It cannot be drawn at that scale, and the bar list still shows it.
- The `split: ''` trick in metadata.liquid produces valid JSON and is tested.
- `window._cyclingData` and `window._travelData` are inline data, not code.
- bibsearch.js loads as a module through its include, because `scripts.liquid` emits only classic scripts.
- The cycling fills use the old blue and the manifest `theme_color` is still the site blue: D-028 and D-025 settle the first, and the second is waiting on Josh.
- home-assistant.svg (30 KB) is generated art; changing it is a visual decision (D-025).
- The unused upstream options in header, default, metadata and social add no cost.

## Prioritized recommendations

**Immediate fixes**

1. Fix the Ctrl+K paper navigation and add a test. Effort S
2. Correct the STATUS.md:132 plugin note, and remove the badge blocks together with the plugins. Effort S
3. Fix or drop the SearchAction URL template. Effort S
4. Add the d3-missing message in travel.js and replace the jQuery `onerror` in figure.liquid. Effort S
5. Read the Scholar and ORCID ids in publication_meta.liquid from config. Effort S

**Worthwhile follow-ups** 6. One deletion PR for dead files: resume/*, the four cv list includes, project_intro/repo/CSS, projects_horizontal, none, post/citation, video, the placeholder SVGs, the jupyter CSS and the source maps. That is about 1,300 template lines plus 7,900 CSS lines and 1.3 MB of maps. Effort S 7. Trim the dead branches in bib.liquid, with the five plugins they need, plus the theme.js handlers and the dead site.js code. Effort M 8. Drop the unused libraries from `_config.yml` (ask Josh first) and Swiper from the travel page. Effort S 9. One source each for the travel colors, the on-accent text color and the phone breakpoint. Effort S 10. Update the customized-files list in CLAUDE.md and the stale comments. Effort S 11. Move the hard-coded CV timeline facts into cv.yml; restore or delete the Home Assistant stat rules. Effort S 12. Tests for the CV roles chip, the skills toggle and "more authors". Effort S

**Optional polish** 13. Merge the repeated selectors; move the site's CV styles into `site/_cv.scss`; share one stat-tile style; compute the bib.liquid author data once; use h3 for project card titles; drop the dead `text-end` class; delete the Distill, Tabs and Typograms partials.

SUMMARY: All 103 assigned files were covered: 98 read in full, home-assistant.svg partly (its coordinate lines checked by pattern), and the four single-line machine files checked with tools; 113 findings. Two problems are live or one step away. Picking a paper in the Ctrl+K palette shows an empty publication list. STATUS.md suggests deleting two plugins whose tags bib.liquid still uses, which would break the build. The homepage SearchAction also points at a URL the publication search ignores. About 1,300 lines of templates, 351 lines of upstream Sass and 7,900 lines of CSS are dead, and five plugins become removable once bib.liquid's dead branches go. 15 of 19 CDN libraries in `_config.yml` are loaded by no page. Colors, breakpoints and profile ids are kept by hand in several files. Fail-silent spots: the travel map stuck on "Loading map…", and an image error handler that calls the deferred jQuery and strips every responsive image source on the page.
ANSWER-END

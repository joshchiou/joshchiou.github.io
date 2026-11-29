# Decisions log

Append-only record of choices that constrain future work on this site. Each entry gives the
context, the decision, and why the alternatives were rejected.

These are things about the site that are **not** derivable from the code, written down so nobody
has to guess, and so nobody "fixes" them back. An entry is not a veto: if you are about to change
something an entry explains, say in your change why the original reason no longer applies. Never
edit an entry except to add `**Superseded by** [D-0NN](#<slug>)`, where `<slug>` is GitHub's
auto-anchor for the newer heading: lowercase, punctuation dropped, spaces to hyphens. So
`## D-001: Scholar stats come from SerpAPI` is `#d-001-scholar-stats-come-from-serpapi`.
Rewording a heading changes its anchor and breaks every link to it, so don't.

Entries D-001 to D-012 were written on 2026-10-03 from the work merged in PRs #52 to #59.

---

## D-001: Scholar stats come from SerpAPI

_Recorded 2026-10-03 (owner's choice of source) · `scripts/update_scholar.py`, PR #58_

**Context.** The citation count on /publications/ sat at 8,196 for weeks while the real number
was 8,655. Google Scholar serves a CAPTCHA to GitHub Actions runners, so the `scholarly` fetch in
the weekly workflow failed every time.

**Decision.** The workflow reads the profile through SerpAPI's Google Scholar Author API, with the
`SERPAPI_KEY` repo secret. The free plan covers one run a week. Without the key, the script falls
back to `scholarly`, which only works from a home connection, not from CI.

**Why not update the numbers by hand.** They go stale between edits; Josh had to supply the
8,655 figure himself to find out the count was behind.

## D-002: A failed Scholar fetch turns the run red and changes nothing

_Recorded 2026-10-03 · `scripts/update_scholar.py`, PR #53_

**Context.** The script used to keep the last-known values on a failed fetch, write them back
with a fresh `updated_at`, and exit 0. The workflow stayed green while the numbers were weeks old,
which is how the 8,196 count went unnoticed.

**Decision.** On a failed fetch the script exits non-zero and leaves `_data/scholar_stats.json`
untouched. A red Update Scholar Stats run means the site is showing stale numbers.

**Why not write "n/a" on failure.** One failed week would blank the metrics on the live site.
Keeping the old numbers and failing loudly is the better trade.

## D-003: Talk slides go to Zenodo, and only with employer clearance

_Recorded 2026-10 (owner's decision) · `scripts/zenodo_deposit.py`, `docs/talks/`_

**Context.** The repo is public, and talk decks contain employer data: the EASD 2026 deck is
© Lilly, and the Festival of Genomics 2025 deck contains Pfizer data.

**Decision.** Slides are archived on Zenodo for a permanent DOI, never committed to this repo.
`zenodo_deposit.py` creates a draft only, and Josh publishes it himself. The EASD 2026 deck is not
cleared and must not be uploaded anywhere. The Festival of Genomics 2025 deck is on hold until
Josh says otherwise ("we probably shouldn't post it publicly yet"); its metadata is ready in
`docs/talks/festival-of-genomics-2025.zenodo.json`.

**Why not commit the PDFs.** Anything pushed to a public repo stays in its history, so a deck
committed by mistake can't be fully withdrawn.

## D-004: Homepage theme images are 5:2 composites of whole figures

_Recorded 2026-10-03 (owner's request) · `assets/img/research_themes/`, PR #56_

**Context.** The homepage research cards reused the 16:10 project card images. On a phone the card
crops them, so the figures looked cut off.

**Decision.** Each theme card has its own 1200x480 (5:2) image with two panels, ideally from two
different papers, each fitted whole into its half, with a 4px `#c4c4c4` vertical divider between
them so they read as separate figures. `img_credit` in `_data/research_themes.yml` names both
sources. Never point a theme card at a 16:10 card image.

**Why not crop one figure tighter.** Any single crop that fits 5:2 loses most of a Manhattan plot
or UMAP, and still crops differently at each screen width.

## D-005: The population proteomics card pairs the pQTL map with genotype boxplots

_Recorded 2026-10-03 (owner's choice) · `assets/img/research_themes/population-proteomics.webp`, PR #56_

**Context.** The right panel first used the FSHB example, then the cis/trans effect-size
scatter (Sun 2023 Fig. 2c).

**Decision.** The right panel is the BAFF (TNFSF13B) and TNFRSF13C genotype boxplots from Sun et
al., _Nature_ 2023, Fig. 3c, next to the pQTL map (Fig. 2a).

**Why not FSHB.** It isn't central to the paper's story (owner's call).

**Why not the cis/trans scatter.** Josh wanted a panel that reads as a QTL. The boxplots show
protein level by genotype, and their blue and orange match the map's color coding.

## D-006: The T1D card uses the Manhattan plot

_Recorded 2026-10-03 (owner's choice) · `assets/img/projects/work/t1d-manhattan.webp`, PR #56_

**Context.** Josh named two candidates from Chiou et al., _Nature_ 2021: the Manhattan plot and
the CFTR figure.

**Decision.** The T1D project card and its publication thumbnail use the Manhattan plot (Fig. 1a),
with the leader lines and annotation text removed so it reads at card size. The diabetes genetics
theme card pairs it with the islet scATAC UMAP.

**Why not the CFTR figure.** It was the other candidate; the reason for preferring the Manhattan
plot wasn't recorded at the time.

## D-007: Work without public figures gets synthetic illustrations

_Recorded 2026-10-03 · `scripts/render_project_art.py`, PR #55_

**Context.** The Lilly, Pfizer, and Home Assistant cards had no public figures to use, and
unpublished trial results can't appear on the site.

**Decision.** Those cards are drawn by `render_project_art.py` from synthetic data, in real chart
forms from the work (trajectories, volcano plots), with no axis labels. The credit line says
"Illustration with synthetic data; it shows no study results." When the SURMOUNT-5 paper is
published, the Lilly card can switch to a real figure (see "Pending" in
[site-guide.md](site-guide.md)).

**Why not stock images or icons.** Josh asked for figures from the work where possible, and generic
art says nothing about the project.

## D-008: The Lilly illustration uses Lilly red and blue, with red for the larger change

_Recorded 2026-10-03 (owner's request) · `lilly()` in `scripts/render_project_art.py`, PR #59_

**Context.** The Lilly card used the generic dataviz blue and orange. Josh asked for Lilly colors,
sampled from the EASD 2026 deck.

**Decision.** Red `#e0241a` (the logo red) and blue `#2e5a94`. Red is the arm with the larger
decrease in the trajectory plot and the increased proteins in the volcano plot (owner's call).
Only the color values come from the deck. This applies only to the Lilly card and its homepage
version; other illustrations keep the dataviz palette.

**Why not the deck navy `#0c376d`.** It fails the dataviz validator's lightness-band check against
the red: it is dark enough to overpower the red as a data color. `#2e5a94` is the darkest step in
that family that passes every check.

## D-009: American English and no em dashes, everywhere

_Recorded 2026-10-03 (owner's rule) · [writing-style.md](writing-style.md), PR #56_

**Context.** The site mixed British and American spellings and used em dashes heavily.

**Decision.** All visible text, the docs, and commit messages use American English and no em
dashes. The grep in [CLAUDE.md](../CLAUDE.md) must come back empty. En dashes appear only in
number ranges.

## D-010: The CV PDF is rendered at deploy time, not committed

_Recorded 2026-10-02 · `scripts/build_cv_pdf.py`, `deploy.yml`, PR #52_

**Context.** A committed `assets/pdf/CV.pdf` has to be re-exported by hand after every edit to
`_data/cv.yml`, or it falls out of step with `/cv/`.

**Decision.** The deploy workflow renders `/cv/` to PDF with Playwright and Chromium, so the PDF
always matches the data. Print layout lives in the `@media print` block of `_sass/_custom.scss`.

## D-011: Data workflows redeploy the site through `workflow_run`

_Recorded 2026-10-03 · `.github/workflows/deploy.yml`, PR #53_

**Context.** The Scholar, GitHub stats, and Strava workflows push with `GITHUB_TOKEN`, and those
pushes don't trigger other workflows. New data was committed but never deployed.

**Decision.** `deploy.yml` also runs on `workflow_run` after each data workflow succeeds. Any new
data workflow that should update the live site must be added to that list.

**Why not push with a personal access token.** A PAT would work, but it is a long-lived secret with
wide scope, kept only to trigger a deploy.

## D-012: Newer medRxiv and bioRxiv DOIs use the 10.64898 prefix

_Recorded 2026-10-03 · `_layouts/bib.liquid`, PR #57_

**Context.** The VIDRA preprint (2026) couldn't be found under `10.1101/`; its DOI is
`10.64898/2026.07.04.26357214`. The Preprint badge only matched `10.1101/`.

**Decision.** The Preprint badge matches both `10.1101/` and `10.64898/`. Look up new medRxiv or
bioRxiv DOIs under both prefixes.

**Why not mark preprints by hand in the bib entry.** The DOI check already works for every older
preprint, and a per-entry flag is easy to forget.

## D-013: The Timeline parser only appends to the travel files

_Recorded 2026-10-03 (owner's request) · `scripts/parse_location_history.py`_

**Context.** The parser regenerated both travel files from scratch. That dropped the hand-added
Milan and Rome entries, the `continent` and `flag` fields on every country, and the `state` field
on US cities, none of which the parser produced. It also brought back every city that had been
pruned as noise. Since Google moved Timeline onto the phone, exports are manual, so partial
exports of recent months are the likely way to add trips.

**Decision.** A re-run appends only countries and cities missing from the files, at the end, and
never rewrites existing lines. New countries get a `flag` from the ISO code and need a `continent`
by hand; new US cities get a `state`. Every city the script has proposed is recorded in
`scripts/.travel_seen.json`, so one deleted from `travel_cities.yml` is not proposed again.

**Why not commit the seen list.** It names every town the script has proposed, including ones
deliberately left off the site, and the repo is public. The cost is that a machine without the file
proposes previously deleted cities once more.

## D-014: Publication counts come from papers.bib at build time

_Recorded 2026-10-04 (owner's request) · `_plugins/publication-stats.rb`, `scripts/check_site.py`_

**Context.** The homepage showed 40 publications and the publications page showed 38. The homepage
number came from `_data/scholar_stats.json`, where the weekly Scholar workflow wrote a count of
`papers.bib`; the publications page had "38 publications" typed into
`_includes/publication_meta.liquid`, which nobody updated when two papers were added in PR #57.
Nothing checked that the two agreed.

**Decision.** A Jekyll plugin counts `papers.bib` on every build and exposes the total, the
Selected count, and the top-journal counts as `site.data.publication_stats`. Every page reads from
it. `scholar_stats.json` holds only what comes from Scholar. `scripts/check_site.py` recounts
everything independently from the source files and compares it with the built pages; it runs on
every PR and gates the deploy.

**Why not keep the count in `scholar_stats.json`.** The file only changes when the Scholar fetch
succeeds (D-002), so a new paper wouldn't be counted until the next good Wednesday run, and never if
SerpAPI is down.

**Why not a Liquid tag such as jekyll-scholar's `bibliography_count`.** It can't take the journal
names from a list, so the top-journal counts would be hand-copied into the template.

## D-015: The homepage journal chips are the Nature and Cell flagship research journals

_Recorded 2026-10-04 (owner's question) · `top_journals` in `_config.yml`_

**Context.** The chips listed only _Nature_, _Nature Genetics_, and _Cell_, a list picked in the
April 2026 overhaul without a stated rule. Josh has papers in _Nature Medicine_ (2) and _Nature
Immunology_ (1) as well.

**Decision.** The chips name the flagship and specialty research journals of the Nature and Cell
families and _Science_: _Nature_, _Nature Genetics_, _Nature Medicine_, _Cell_, _Nature
Immunology_ (12 papers). Order is by paper count, ties in list order.

**Superseded by** [D-017](#d-017-journal-chips-are-ordered-by-impact-factor)

**Why not _Nature Communications_, _Science Advances_, _Cell Genomics_, or _Genome Biology_.** Good
journals, but broad-scope or open-access siblings; listing them would make the line read as every
journal rather than a highlight.

## D-016: Inline scripts read the theme from `data-theme`, because `theme.js` is deferred

_Recorded 2026-10-04 · `_includes/scripts/{search,echarts,vega,mermaid,diff2html}.liquid`_

**Context.** This fork loads `theme.js` with `defer` and sets the theme with a small inline script
in `head.liquid`, to avoid a flash of the wrong theme without blocking rendering. Upstream al-folio
loads `theme.js` normally, and its inline scripts call `determineComputedTheme()` from it. Here
those calls ran before `theme.js` and threw on every page, which stopped the site search setup
(the search button did nothing) and the ECharts code-block setup.

**Decision.** Inline scripts read `document.documentElement.getAttribute('data-theme')`, which the
head snippet has already set, and `test_interactive.py` fails on any JavaScript error.

**Why not stop deferring `theme.js`.** It would block rendering on every page to serve five lines
that only need a value already on the page.

## D-017: Journal chips are ordered by impact factor

_Recorded 2026-10-04 (owner's request) · `top_journals` in `_config.yml`_

**Context.** D-015 chose the five journals and ordered the chips by how many papers Josh has in
each. Josh asked for impact-factor order instead.

**Decision.** Same five journals, in `_config.yml` order, which is by 2025 Journal Impact Factor
(JCR released June 2026): _Nature_ 56.1, _Nature Medicine_ 52.5, _Cell_ 42.5, _Nature
Immunology_ 26.5, _Nature Genetics_ 25.5. The values come from secondary listings of the JCR, not
the publishers' pages. Re-check the order each June; in the 2024 JCR _Nature Medicine_ was above
_Nature_.

**Why not keep paper-count order.** It put _Nature Genetics_ second, which reads as a ranking of
the journals rather than of Josh's output.

**Superseded by** [D-020](#d-020-journal-chips-use-a-fixed-order)

## D-018: Cycling data comes from Apple Health, not the Strava API

_Recorded 2026-10-04 (owner's request) · `scripts/cycling_data.py`, `add-ride.yml`, [cycling-data.md](cycling-data.md)_

**Context.** Strava put its API behind a paid subscription in June 2026. The daily Update Strava
Data workflow has returned 403 Forbidden since early July, and the cycling page stopped at June 21.
Josh records rides with Apple Fitness on the Apple Watch.

**Decision.** Rides through 2026-06-21 are frozen in `_data/cycling_strava_archive.json`, which
reproduces the last Strava numbers exactly. Newer rides come from Apple Health in two ways: an
iPhone Shortcut that fires when a Watch cycling workout ends and posts start, end, and distance to
the Add Ride workflow (`repository_dispatch`), and a periodic Health export imported with
`cycling_data.py import-health`, which adds elevation and fills gaps. Rides are stored as date,
distance, moving time, and elevation only, with no start times or routes, because the repo is
public; duplicates are matched on those fields.

**Why not pay for Strava.** $11.99 a month to keep a hobby page's ride count current.

**Why not Health Auto Export.** It posts richer data automatically, but in its own JSON format,
which GitHub's API doesn't accept, so it would need a relay server. It also needs a subscription.

**Why keep the Strava archive instead of re-importing everything from Health.** Rides recorded in
the Strava app may not be in Health, and the archive is the record the site already showed.

## D-019: The publication count includes unpublished preprints but not the thesis

_Recorded 2026-10-04 (owner's decision) · `counted` field in `papers.bib`, `scripts/check_preprints.py`_

**Context.** The count of 40 included the PhD thesis and three preprints (VIDRA on medRxiv 2026,
INTERFACE on bioRxiv 2024, and the pancreatic enzyme T1D paper on medRxiv 2024). On 2026-10-04
none of the three had a published version on bioRxiv, medRxiv, or PubMed.

**Decision.** The thesis stays on /publications/ but carries `counted = {false}`, so the count is 39. Preprints count until they're published. `check_preprints.py` runs weekly and fails when one
has a journal version, so the entry gets replaced instead of the paper being counted twice.

**Why not drop the thesis from the list.** It is part of the record; only the count was in question.

**Why not use the `@phdthesis` entry type.** `bib.liquid` builds the venue line from the journal
field, so a type change would mean template work for one entry.

## D-020: Journal chips use a fixed order

_Recorded 2026-10-04 (owner's choice) · `top_journals` in `_config.yml`_

**Context.** D-017 ordered the chips by impact factor, which has to be re-checked every June and
flips between _Nature_ and _Nature Medicine_ from year to year.

**Decision.** A fixed order chosen by Josh: _Nature_, _Cell_, _Nature Medicine_, _Nature Genetics_,
_Nature Immunology_. The order in `_config.yml` is the order on the page; nothing re-sorts it.

**Why not impact factor.** It changes yearly and needs maintenance for no gain to the reader.

## D-021: Health fills the days the Strava archive missed

_Recorded 2026-10-04 (owner's question) · `scripts/cycling_data.py import-health`_

**Context.** Health has cycling workouts from 2026-01-13 on. For January through June 2026 it
holds every day Strava logged plus 19 days Strava never received, including all of May (165 km).
Strava alone has the 2024 and 2025 rides. Where both have a day, their distances agree to within
a kilometer or two.

**Decision.** The Strava archive stays the record for every day it has a ride. Health rides on
earlier days the archive has no ride for are added to `cycling_rides.json`, like newer rides.
Rides also store whether they started in the morning or afternoon ("am"/"pm"), because on seven
days the two commutes were within 1% of each other in distance and couldn't be told apart.

**Why not replace Strava with Health from January 2026.** Git keeps only one Strava snapshot, so
the archive's ride count and elevation can't be split at a date; the day-level rule needs no split.

**Why not store start times.** The repo is public; morning or afternoon is enough to match a
Shortcut ride to the same workout in a later export.

## D-022: Selected papers are a filter on the publications page, not a second list

_Recorded 2026-11-03 (owner asked to remove the repetition) · `_pages/publications.md`,
`assets/js/bibsearch.js`_

**Context.** The publications page showed the five selected papers in a Selected list and again in
the full list, and the homepage shows the same five. Visitors also had no way to narrow 40 entries
beyond text search.

**Decision.** The publications page lists every entry once, grouped by year. Two dropdowns on the
search box's line filter it: "show" (all, selected, or first or co-first author) and "theme".
Selected papers keep their thumbnail and TL;DR in the full list. The homepage keeps its selected list and drops the
publication count, Scholar, and ORCID line that repeated the stats above it.

**Why not keep Selected and drop those papers from the year list.** Someone scanning a year would
miss a paper; the year list has to be complete.

**Why dropdowns and no year filter.** Rows of filter buttons took three lines above the list;
the owner wanted one. The year headings already do what a year filter would.

**Why themes are hand-tagged.** Titles don't map reliably to topics by keyword (the atlas papers
and the islet papers share most terms), so each entry names its themes in a `themes` field.

## D-023: The homepage research cards keep the paper figures

_Recorded 2026-11-22 (owner's decision) · `_data/research_themes.yml`, `assets/img/research_themes/`_

**Context.** A site review asked to differentiate the three research cards from the figures under
Selected publications, since the same Manhattan plot, UMAP, and pQTL map appear in both places. A
version with small conceptual SVG diagrams (a dot grid of proteins, a DNA helix with genotype
groups, a chromatin track over cell clusters) was built on `claude/keen-curie-wsfpjj`.

**Decision.** Josh preferred the figures, so the cards keep the 5:2 composites from D-004 and
D-005. In dark mode they get the same slight dimming as the other figures.

**Why not the diagrams.** The owner didn't like them; real figures from the work are the site's
rule (see design.md), and drawn icons read as decoration. Don't propose them again without asking.

## D-024: The cycling projection is by day, as of the last ride

_Recorded 2026-11-22 · `assets/js/cycling.js`_

**Context.** The cycling page showed 1,555 miles ridden and "on pace for about 1,451 mi". The first
number is all-time; the second was this year's miles divided by the number of months with data,
times 12. The last month was September with only 10 days of data, counted as a whole month, so the
projection came out low and looked smaller than the miles already ridden.

**Decision.** The line now reads "2026: 1,088 mi so far, +1,018 mi vs 2025 to date · on pace for
about 1,570 mi this year". Miles so far are divided by the day of the year of the last ride in the
data and scaled to the full year; last year is summed through the same day. The projection is
never below the miles so far, appears only after 30 days of the year, and the year-over-year
percentage is left out above 500% (2025 tracking began in July, so early comparisons are huge).

**Why the last ride and not today.** Rides arrive through the Shortcut and Health exports, so the
data can lag by weeks. Dividing by today's date would read a gap in the import as a gap in riding.

## D-025: Figures, photos, and the social card stay as designed

_Recorded 2026-11-22 (owner's decision) · `_sass/_custom.scss`, `assets/img/og-image.svg`_

**Context.** The 2026-11-22 review dimmed and framed paper figures and thumbnails in dark mode and
redrew the link-preview card without its numbers and with a dot-grid motif.

**Decision.** Josh likes the visuals as they are, so both were reverted: figures, thumbnails,
project images, and the profile photo look the same in both modes, and `og-image.png` is the
original card. The card's `og:image` size and alt tags were kept, since they change nothing visible.

**Why not the dark-mode dimming.** Owner's preference. Don't restyle figures or photos without
asking first.

**Later the same day (owner's choice).** Josh didn't like the original card's decorative circles,
so it was replaced by his headshot (`prof_pic.jpg`, embedded when rendering) with name, title, and
focus on white, and no counts, so nothing on it goes stale. When the headshot changes, re-run
`scripts/render_og_image.py`; it picks up the new photo.

## D-026: The code page and homepage lead with work, not activity counts

_Recorded 2026-11-22 (owner's request) · `_pages/code.md`, `_includes/news.liquid`_

**Context.** The code page opened with GitHub repo, star, and follower tiles, small numbers that say
little about the work and undersell it (most of it is in enterprise organizations). The homepage
news mixed two merged pull requests in with papers, talks, and promotions.

**Decision.** The code page opens with featured repositories, then merged contributions; a small
GitHub card with no counts sits at the bottom. News items with `homepage: false` (Home Assistant
work) are left off the homepage but stay on `/news/`, the code page, and the Home Assistant page.
Scientific software such as the r-mmrm conda-forge package stays on the homepage.
`check_site.py` now checks that the code page lists every featured repository instead of
checking the tiles.

**Why keep the repo-level stars and forks.** On a repo card they describe that repository, and the
cards hide them when they are zero.

## D-027: Theme switches are instant

_Recorded 2026-11-22 (owner's request) · `assets/js/theme.js`, `_sass/_custom.scss`_

**Context.** Upstream al-folio adds `html.transition` on every theme change, which animates every
CSS property for 750 ms. Colors passed through low-contrast mid-grays on each toggle, and because
`applyTheme()` also runs on page load, the /news/ table's text faded in from dark gray in dark mode.

**Decision.** `transTheme()` now adds `html.theme-switching`, which turns transitions off, and
removes it two frames later so hover effects still animate. Dark tables take their text color from
CSS, so they are right before `theme.js` adds `table-dark`. The upstream `html.transition` rule in
`_base.scss` is left in place but no longer used.

**Why not a shorter fade.** Any fade between white and #1c1c1d passes through gray text on a gray
background; an instant switch is what most sites do.

## D-028: November 2026 reader review

_Recorded 2026-11-28 (owner's picks in a mock-up review, two rounds) · content, templates, `_sass/_custom.scss`_

**Context.** Six cold readers (recruiter, executive, Lilly colleague, hiring manager, collaborator,
industry peer) and an accessibility reviewer read the live site. Josh decided each finding on a
mock-up laid over the real pages.

**Decided.**

- Homepage: "Boston, MA" ends the subtitle. The three buttons (Publications, CV, CV (PDF)) sit on
  the row of numbers, and the Scholar line sits close under it. Each journal chip links to
  `/publications/?journal=<name>` (a URL filter with no dropdown).
- The UKB-PPP paper carries a `contribution` field in `papers.bib`, shown under its summary:
  "Consortium paper, second author. My part: pQTL fine-mapping and colocalization with eQTLs."
- Work project cards run newest first; the five personal cards are one row of small cards.
- Lilly project page: Josh's rewrite of the first two paragraphs. Mediation is stated with weight
  loss as the mediator and protein change as the outcome. The Mendelian randomization sentence is
  gone. A note under the title reads "This is a personal page. Views here are my own and do not
  represent those of my employer." (this page only, not the footer). The code is public; the
  dashboard is open to peer reviewers and will be public after peer review.
- Synthetic illustrations are labeled "Illustration with synthetic data", without "it shows no
  study results": a tag at the top left of the Lilly and Pfizer card images on the homepage and on
  `/projects/`, and a caption under the figure on the Lilly and Pfizer pages. The Lilly page shows
  a wider, labeled render (`lilly-proteomics-labeled.webp`: time, change from baseline, log2 fold
  change, −log10(FDR)); the cards keep the unlabeled drawing.
- Pfizer role, in Josh's words: he drove cardiovascular and renal target discovery, prototyped the
  pipelines and handed them to engineers, and co-led the team that built the cloud infrastructure.
  "Led the team" is not used for Pfizer.
- T1D page: "enriched in regulatory elements", with no "some" or "many".
- Talks and presentations lists ten entries, each with its type (invited talk, platform talk, oral
  presentation, poster). Only talks and posters Josh presented are listed; a poster he co-authored
  is listed only if he was the senior author, with the presenter named.
- Technical Skills shows the first four of each area, then "Show all"; the order in `_data/cv.yml`
  sets which four. The print CV shows all.
- The code page's "all" shows every contribution. The Home Assistant pull request is no longer a
  news item (this supersedes that part of D-026). The cycling year line drops "on pace" when the
  last ride is more than 30 days old (this narrows D-024). Claire's page no longer names the town.
- The Lilly press release stays under Press with the note "mentions the SURMOUNT-5 proteomics oral
  presentation".
- Accessibility: the fixes with one obvious remedy, and darker text labels on the cycling chart.
  Chart and map fills and lines are unchanged (D-025).

**Declined.** A line of scope under the bio (team size, number of trials). A first-author count
beside the journal chips. Moving the contact note up. A quieter stats row. Initials in place of the
LLY and PFE badges. A disclaimer in the footer of every page. A results paragraph from the EASD
abstract (the abstract link is labeled instead). Axis labels on the card images. Co-author posters.

**Why record the declined ones.** Several were raised by three or more readers and will be raised
again; they return to Josh only with new evidence.

## D-029: One pixi environment, one workflow from build to deploy

_Recorded 2026-11-28 (owner's picks in the review) · `pixi.toml`, `.github/workflows/`, `scripts/sitelib/`_

**Context.** Python dependencies were in no manifest and were installed unpinned in ten workflow
steps. Three workflows built the site three ways, and the purged CSS that went live was never
browser-tested. Sixteen scripts shared four BibTeX readers and copies of the same ids.

**Decision.**

- `pixi.toml` and `pixi.lock` declare everything: Ruby 3.3 and Node for the build, Python for the
  scripts and tests. Every workflow installs from the lock. Josh asked for pixi instead of a
  `pyproject.toml` with uv.
- `deploy.yml` ("Build, check, and deploy") builds once with strict front matter, runs
  `check_site.py`, PurgeCSS, the CV PDF, and all tests on that output, then deploys the same
  files. Pull requests stop after the checks.
- Checks that call outside services (`check_sri.py`, `check_preprints.py`) run on Mondays and on
  manual dispatch (`external-checks.yml`), not on every pull request.
- `scripts/` stays flat; shared code is in `scripts/sitelib/`. Script paths and options did not
  change.
- Docker builds this repo's `Dockerfile` with Ruby 3.3 instead of pulling the upstream image.
  Unused upstream files and plugins are removed.

**Why failures are louder.** Scripts that skipped a failed request now stop with a non-zero exit
and leave their data file alone, in line with D-002.

**Committed files name only public sources.** A machine that needs package mirrors sets them in
user-level settings, which stay out of the repo; GitHub runners use the public sources.

## D-030: Site styles and scripts are organized by page; icons are SVG masks

_Recorded 2026-11-28 (owner's picks in the review) · `_sass/site/`, `assets/js/`, `_data/icons.yml`_

**Context.** Every page downloaded a 730 kB icon font for four icons, and libraries it never used.
The site's own styles were spread over `_custom.scss` and two files treated as upstream.

**Decision.**

- Icons are SVGs drawn as CSS masks behind the existing class names (`_data/icons.yml`), so
  templates and data files did not change. Only icons the site uses are included; a test fails if
  one is missing.
- The site's styles are partials in `_sass/site/`, one per page or component; `_custom.scss` is the
  import list. `_base.scss` is upstream again.
- Pages name their libraries (`libs:`) and scripts (`scripts:`) in front matter. Shared code is in
  `assets/js/site.js`; page code is in `assets/js/pages/`. The search palette loads on first use.
- The menu button appears below 768 px (it was 576 px).

**Why masks and not inline `<svg>`.** Inline markup would have meant editing every template and
data file that names an icon, with a risk of visible differences Josh did not ask for.

## D-031: Fonts and styles come from the site; badges and pages load when needed

_Recorded 2026-11-28 (owner approved the audit's nine items) · `_includes/head.liquid`, `_sass/site/_fonts.scss`, `assets/js/site.js`_

**Context.** A speed audit on a throttled phone profile found a layout jump when Inter arrived
(layout shift 0.29 on the homepage in the test browser), two outside servers in the way of first
paint, 1.3 MB of Altmetric donuts loaded up front on /publications/, and 4 MB of photos on the
cycling page.

**Decision.**

- Inter is served from `assets/fonts/` (Latin, Latin Extended, and Greek files from Google Fonts)
  and the Latin file is preloaded. MDB's stylesheet is served from the site; MDB's script is no
  longer loaded.
- Altmetric badges start as `.altmetric-lazy` and load as they near the viewport.
- Same-site links are prefetched on hover or touch with speculation rules (Chromium only).
- The cycling page uses 900 px copies of its ten photos (`*-900.webp` in the `images-v1` release;
  the 1600 px originals are still there). The travel card is a WebP, not a 290 kB SVG.
- Abstracts are searched where they sit on the page instead of being copied into each entry's
  search text.

**The trade-off in the preload.** Measured with compression on a slow-4G profile, the preload
removes the jump (layout shift 0) but first paint comes about 0.3 s later than without it, because
the 48 kB font competes with the stylesheets. Without the preload first paint is about 0.1 s
earlier than the old Google Fonts setup, and the jump stays. On an ordinary connection the font
costs a few tens of milliseconds. To switch, remove the preload link in `head.liquid`.

## D-032: The favicon is a JC monogram with a bike wheel for the C

**Date:** 2026-11-29 · **Status:** adopted (Josh picked it from five rounds of options)

`assets/img/favicon.svg` and `assets/img/apple-touch-icon.png` (180 px, square corners) show a
white J in Inter Bold and a C drawn as a wheel: cyan tire, thin white rim, five spokes, a hub, and
two streaks of unequal length in the opening. The ground is the dark-mode background `#1c1c1d`
and the tire is the dark-mode link color `#3fb0d4`.

**Rejected:** the rounded blue JC it replaces (soft at 16 px, not the site typeface); the site
blue as the ground (the most common tab color); a protein-chain C, a ligand dot, a chainring, a
bike with no letters; straight thin spokes and three thin streaks (both fade at 16 px).

## D-033: Talks and press follow the publication filters; the November health review

_Recorded 2026-11-29 (Josh's wording and choices; he approved the review's fix order) · `assets/js/bibsearch.js`, `_data/cv.yml`, `docs/review/2026-11-29_codebase_health.md`_

**Context.** Three changes after the reader review (D-028), then a whole-repo health review by
one lead and two helpers on a frozen snapshot.

**Decision.**

- **Pfizer page and CV.** The page describes a reusable workflow built with colleagues, in Josh's
  words, and neither it nor the CV claims the cloud migration any more. This replaces the Pfizer
  wording recorded in D-028.
- **Contact note.** Josh's wording; the sentence about unpublished work at Lilly is gone.
- **Talks and press are filtered with the papers.** A talk or press item names its paper (`paper:`
  in `cv.yml` and `press.yml`) and stays listed only while a filter keeps that paper. A search
  on its own also matches a talk's own words. `check_site.py` fails on an unknown key.
- **A hash that names an entry or heading on /publications/ is a link, not a search.** The search
  palette links to `#<bib key>`, which used to filter the list down to nothing.
- **Removed as unused:** two citation-count plugins, five gems, the resume, post, and none
  layouts and their includes, 15 CDN library entries, source maps, Jupyter styles, upstream GitHub
  templates, the devcontainer, and the deploy step that converted large images.
- **`nokogiri` is listed in the Gemfile** because `jekyll-link-attributes` requires it without
  declaring it; it used to arrive through `jemoji`.
- **The deploy job runs Prettier**, since Josh pushes to master directly. External links are
  checked weekly, not on pushes. On GitHub the tests fail, not skip, when the build is missing.
- **Travel coordinates are rounded to 2 decimals** (about 1 km) in the data files and the parser;
  4 decimals placed a point within about 11 m, and the map does not need it.
- **Home Assistant tiles** show counts from the generated inventory in the private `hass-backup`
  repo; a tile with no value is hidden.

**Why not the alternatives.**

- Hiding talks and press under every filter was offered and Josh chose to filter them.
- Deleting only the unused plugins, or only `jemoji`, as the status notes once suggested, breaks
  the build: the templates named the plugins' tags, and `jemoji` carried two libraries others used.
- `jekyll-feed` stays although the site has no posts: removing it would delete `/feed.xml`.
- The upstream Sass partials for features the site does not use stay; PurgeCSS strips them from
  what ships (D-030).

**Left for later:** a print-layout test for the CV PDF, more numbers in `check_site.py`, one token
each for the travel colors, text on the accent color, and the phone breakpoint, and the facts
`cv/timeline.liquid` hard-codes.

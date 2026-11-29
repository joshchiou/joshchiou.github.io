# Codebase health review, 2026-11-29: brief

## Context

Repo: joshchiou.github.io, Josh Chiou's personal academic website (an al-folio Jekyll fork deployed
to GitHub Pages). Its "outputs" are the built pages and the CV PDF; there is no paper pipeline and
no sister repo.
Review only the frozen read-only snapshot at `/home/dnanexus/joshchiou-tidy-snapshot` (detached at
`9e35a4f`). Ignore every other checkout.
Read first: `CLAUDE.md`, `README.md`, `docs/STATUS.md`, `docs/DECISIONS.md` (D-001 to D-032 are
settled; cite them, do not reopen them), `docs/site-guide.md`, `docs/design.md`.
There are no earlier reviews in `docs/review/`.
Scope: the whole repo. The audit looks at what spans files (docs against code, copied constants,
dead code, test health, layering, reproducibility from a fresh checkout). Every change already had
its own review, so leave line-level bug hunting alone unless a bug would break the deploy or show
something wrong on a page.

## Coverage (the main rule)

Every tracked file is assigned to exactly one list under
`/tmp/claude-1000/-home-dnanexus-joshchiou-github-io/42052400-cda2-4925-90f6-b6765fdb7872/scratchpad/tidy/assign/`
(one `path<TAB>lines` per line):

- `1_backend.txt` (73 files, 6,369 lines): scripts, tests, workflows, plugins, build config. Helper 1.
- `2_frontend.txt` (103 files, 14,432 lines): layouts, includes, Sass, site JavaScript. Helper 2.
- `3_docs_content.txt` (63 files, 5,206 lines): docs, pages, projects, news, data YAML, `_config.yml`. Lead.
- `tool_only.txt` (60 files): lock files, vendored and minified code, data JSON, `papers.bib`,
  `docs/superpowers/` history. Nobody reads these in full; query them with tools when a finding needs it.
- `binary.txt` (38 files): images and fonts; size and "is it referenced" only.

Coverage is the point: a file read with no findings beats a sample with many. Read every file on
your list in full (large files in consecutive chunks) and answer the questions below as they apply
to those files; follow references out of your list only as far as a finding needs. Keep a ledger
in your scratch folder, `ledger.tsv` (`path, lines_in_file, lines_read, n_findings`), as you go,
and open your report with its totals and every file not read in full, with the reason.

The lead also answers, over the whole snapshot with tools, the questions no single list can:
unused pieces, constants and facts stated in more than one place, docs against code, declared
dependencies against what is used. Say in the review how each was checked.

## Questions (cover all that apply to your files)

1. Documentation, against itself and the code.
   - Can a new reader, human or LLM, get from a fresh clone to a local build, the checks, and each
     common change (new paper, news item, talk, project) from `CLAUDE.md`, `README.md` and
     `docs/site-guide.md` alone?
   - Docs that contradict each other or the code. Commands that would not run as written. File,
     class, workflow or key names in the docs that no longer exist.
   - Python docstrings and comments against the stated style (Google-style docstrings, type hints
     on every signature, comments that say why and carry no history).
2. Reproducibility on a fresh machine.
   - Anything that works only on this machine or only on GitHub: untracked files, `~/` paths,
     caches, fonts fetched at run time, environment variables, secrets.
   - Inputs fetched at build or run time (CDN libraries, release assets, fonts, APIs): pinned by
     version or hash? What happens to the build or the page when one is missing?
   - Declared dependencies against what is used, both directions (`pixi.toml`, `Gemfile`,
     `package.json`, `_config.yml` plugins and third-party libraries).
   - Does a page show anything that depends on the build date or on network access at build time?
3. Streamlining.
   - Organization and layering, naming, module size.
   - Duplicated code, constants and facts (colors, breakpoints, ids, counts, the tagline, role
     titles, URLs), citing both sites.
   - Dead code and unused pieces: includes never included, layouts never used, Sass partials or
     rules that match nothing, icons in `_data/icons.yml` never used, scripts no workflow or doc
     runs, front-matter and `_config.yml` keys nothing reads, data files nothing reads, plugins and
     gems that do nothing.
   - Navigability: can an agent find where a given page element is built, and from which data file,
     in three steps?
4. Simplification (proposals only; nothing that changes what a page shows or a settled decision).
   - Code that could be shorter or plainer with no change in output; hand-rolled code the stack
     already provides. For each, does removing it concentrate complexity or only move it?
5. Test health.
   - Tests that cannot fail, tests of things that no longer exist, tests duplicated across files,
     helper code copied between test files (cite both).
   - The suite log at `.../scratchpad/tidy/suite.log` (same folder as this brief): every skip with
     its reason, the 10 slowest tests and setups, and any setup built more than once. Note: the two
     `requests` skips come from how the orchestrator ran the browser tests on this instance.
   - Page-critical code with no test (what would show a wrong number or a broken page unnoticed?).
6. Extra lines.
   a. CI scope: which events and branches each workflow runs on, what is never checked, and whether
   a red check can be missed.
   b. Workflow safety: `permissions`, use of secrets, `pull_request` versus `workflow_run` and
   `workflow_dispatch` exposure, unpinned actions, scripts that push or open pull requests.
   c. Fail-loudly: broad `except`, silent fallbacks, warnings that should be errors (Python, Ruby
   plugins, JavaScript).
   d. One source of truth for each constant and fact.
   e. Hygiene: tracked generated files, `.gitignore` gaps, stale agent docs.
   f. Unused pieces of the template (see 3); upstream al-folio files that the site no longer needs.
   OTHER: anything else you judge important.

## Rules

- READ-ONLY. Edit, create or delete nothing in any repo or worktree. Scratch scripts and command
  output go only in your scratch folder (named in your prompt); the review is your final message.
- Install nothing: no `pip`, `uvx`, `pixi exec`, `npm install`, `gem install`, and no network
  requests. Use only tools already on the machine (grep, python3 standard library, git).
- Do not read anything under `.pixi/` or any credential file. Do not push, commit, or
  call `gh` for anything but read-only listing.
- Tests: you may run at most three of the script test files, and only as
  `cd /home/dnanexus/joshchiou.github.io && pixi run -e ci python -m pytest tests/<file> -p no:cacheprovider -q`
  (that checkout is at the same commit with a clean tree). No browser tests, no site build.
- Every finding cites a `path:line` you read in the snapshot. Unsure means UNSURE; no speculation.
- Keep a **Fine as is** list: what you considered flagging and kept, with the reason (a settled
  decision, upstream template code kept on purpose, a deliberate duplicate).
- Spawn no subagents and send no messages to other agents; your final message is your report.
- American English, no em dashes.

## Output

Terse lists grouped by question, then severity:
`- [MUST|SHOULD|NIT] path:line: problem. Fix (one line). Effort S/M/L`
MUST = would break the deploy or a fresh build, shows something wrong on a page, is a security
exposure, or is clearly wrong or dead. Open with `## Coverage` (assigned, read in full, partly,
unread, and every file not read in full with the reason). Then the findings, then:

- `## Fine as is`: each item and why it stays.
- `## Prioritized recommendations`: actionable findings ranked by value against effort, grouped
  into immediate fixes, worthwhile follow-ups, and optional polish. Omit low-value suggestions.
- `SUMMARY:` (at most 10 lines), then `ANSWER-END`.

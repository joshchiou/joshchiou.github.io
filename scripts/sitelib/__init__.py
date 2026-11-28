"""Code shared by the scripts in scripts/.

The scripts stay flat files run as ``python scripts/<name>.py``; Python puts scripts/ on the
import path for them, so ``import sitelib`` works without installing anything.

Modules:
    paths: repository locations (root, _data, papers.bib, _config.yml).
    datafiles: reading and writing the JSON and YAML data files, and the profile ids.
    bib: the one BibTeX reader.
    http: HTTP requests with retries on rate limits and server errors.
    gitpr: committing to a new branch, opening a PR, and starting its checks.
"""

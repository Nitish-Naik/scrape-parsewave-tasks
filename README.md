# ideabrowser-scrapper

A small, focused Python project to scrape, normalize and save idea pages from IdeaBrowser.

Key highlights
- Simple, script-based scraper using `firecrawl` for robust page extraction
- Normalizer that cleans and restructures scraped Markdown into consistent idea blocks
- Output saved as per-page Markdown files so downstream processing is easy

**Repository architecture**

Project layout (important files/folders):

- `ideabrowser/`
	- `scraper.py` — main scraping script (uses `firecrawl`) that saves page-wise Markdown
	- `normalize_ideas_page.py` — normalizes individual page Markdown into consistent `## Idea N` blocks
	- `requirements.txt` — Python dependencies (e.g. `firecrawl-py`)
	- `ideas.json`, `ideas_backup.json`, `ideas_renumbered.json` — idea data files and backups
	- `ideabrowser/ideas_page_wise/` — directory containing the per-page `.md` files produced/normalized

How it works (pipeline)
1. `ideabrowser/scraper.py` crawls IdeaBrowser pages and saves raw Markdown for each page.
2. The raw per-page files live in `ideabrowser/ideas_page_wise/` (or the nested `ideabrowser/ideabrowser/ideas_page_wise/` depending on how you run the scripts).
3. `ideabrowser/normalize_ideas_page.py` cleans escape sequences, normalizes headings to `## Idea N`, and inserts a `### Description` block where appropriate.
4. After normalization, the per-idea blocks can be combined, analyzed, or exported to JSON via small utilities (not included by default).

Getting started

Prerequisites
- Python 3.10+ (virtualenv recommended)
- An API key for `firecrawl` if you intend to use the same scraping approach

Quick setup

```bash
# create and activate virtualenv
python -m venv .venv
source .venv/bin/activate

# install dependencies
pip install -r ideabrowser/requirements.txt
```

Run the scraper

```bash
# scrape pages (edit the range in the script if you want more/less)
python ideabrowser/scraper.py
```

Notes
- `scraper.py` currently uses a hard-coded `api_key` and page range; treat the key as secret and prefer passing it via env var in production.
- `normalize_ideas_page.py` expects the source path shown in the script; if your files are in a different subfolder, update the `SRC` variable accordingly.

Environment
- An example env file is provided at `.env.example`. Copy it to `.env` and fill in your API key:

```bash
cp .env.example .env
# then edit .env and set FIRECRAWL_API_KEY
```

- The project loads `FIRECRAWL_API_KEY` from environment (via `python-dotenv`), and `.env` is ignored by git.

- You can also run the scraper with a one-line env override without creating a `.env` file:

```bash
FIRECRAWL_API_KEY=your_api_key_here python ideabrowser/scraper.py
```

Tips for extension
- Add CLI flags to `scraper.py` for page ranges, output directory, and API key.
- Add a small wrapper to merge all pages into a single normalized file or JSON.
- Add unit tests for normalization behavior (edge cases for escaped characters and heading detection).

Contributing

Contributions are welcome — open an issue or submit a PR with focused changes. Keep changes small and include tests where relevant.



Contact
For questions, open an issue on the repository.


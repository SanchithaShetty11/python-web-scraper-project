# Project Guidelines

## Build and Test

- From the repository root, create and activate a virtual environment, then install dependencies with `pip install -r requirements.txt`.
- Run the full suite with `pytest` or `pytest -v`.
- Use `pytest tests/test_scraper.py` for a focused scraper check; use `pytest -m unit` or `pytest -m integration` for marker-scoped runs.
- Run `python examples/basic_scrape.py` only when network access is available; the example performs real HTTP requests.
- There is no packaging configuration, so keep commands rooted at the repository and preserve the existing `src.web_scraper` import convention unless packaging is intentionally addressed.

## Architecture

- `src/web_scraper/scraper.py` owns HTTP sessions, URL validation, retries, single/multiple fetches, and cleanup.
- `src/web_scraper/processor.py` owns text cleanup, email and URL extraction, and pandas-backed summaries.
- `src/web_scraper/validator.py` owns item structure, email/URL, and type validation.
- `src/web_scraper/utils.py` owns logging, dotenv/config access, and the generic retry decorator.
- `src/web_scraper/__init__.py` is the public re-export surface.
- Keep unit tests isolated with mocks, and update integration coverage when changing the end-to-end fetch/process/validate contract.

## Conventions

- Follow the existing typed public classes and docstrings; use module-level `logging.getLogger(__name__)` for logging.
- Preserve the processor result schema: `count`, `by_type`, `raw_data`, and `summary`.
- Unknown validator type names are accepted but should produce a warning; preserve this behavior unless the contract changes.
- Tests and the example currently import from `src.web_scraper`. The README example uses `web_scraper`, so check import behavior before changing paths.
- Prefer mocked HTTP tests over live requests. Keep environment-sensitive settings and `.env` loading behavior in mind; see `.env.example` and [README.md](README.md) for project usage details.

## Change Hygiene

- Keep changes scoped to the owning module and add or update focused pytest coverage for behavior changes.
- Do not assume `MAX_WORKERS` makes `fetch_multiple` concurrent; verify the implementation before relying on concurrency.

# Toolshop Playwright Tests (Page Object Model + pytest)

Playwright (Python) tests for https://practicesoftwaretesting.com, structured with the Page Object Model and pytest fixtures.

## Project Structure

```
toolshop_project/
├── conftest.py            # browser (session) and page (per test) fixtures
├── test_data.py           # test data only (no locators)
├── pages/
│   ├── __init__.py
│   ├── home_page.py       # HomePage: search, navigation
│   └── contact_page.py    # ContactPage: contact form and validation errors
└── tests/
    ├── __init__.py
    ├── test_search.py     # TC_001 search functionality
    └── test_contact_us.py # TC_0017 contact us mandatory fields
```

## Setup

```bash
pip install pytest playwright
playwright install chromium
```

## Run Tests

```bash
pytest -s                                  # all tests, show print output
pytest tests/test_search.py -s             # one file
pytest -k tc_0017 -s                       # one test by name
```

## Design Rules

- Locators and page actions live in page classes (`pages/`).
- Test cases and all `expect` checks live in test files (`tests/`).
- Page classes use `expect` only for page-ready waits.
- No `time.sleep()`; Playwright auto-waiting and `expect` retries are used instead.
- Each test gets a fresh browser context through the `page` fixture.

## Configuration

Browser settings are in `conftest.py` (`headless=False, slow_mo=1000`). Set `headless=True` and remove `slow_mo` for faster runs.

## Notes

- If `pytest-playwright` is installed, its built-in `browser` and `page` fixtures conflict with the ones in `conftest.py`. Uninstall it or rename the fixtures.
- Run `pytest` from the project root so imports like `from pages.home_page import HomePage` resolve.
- Not yet converted: TC_004, TC_009, TC_0012, TC_0014.

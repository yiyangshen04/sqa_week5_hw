# Week5 Demoblaze E2E Tests

- Exercise 1 uses Selenium for happy-path tests.
- Exercise 2 uses Playwright for unhappy-path tests.
- The code uses a simple Page Object Model and AAA comments in each test.

## Project Structure

```text
week5/
├── pages/
│   ├── selenium_pages.py
│   └── playwright_pages.py
├── tests/
│   ├── selenium/test_happy_paths.py
│   └── playwright/test_unhappy_paths.py
├── screenshots/
├── reports/
├── conftest.py
├── pytest.ini
└── requirements.txt
```

## Setup

Run these commands from the `week5` folder:

```bash
uv venv .venv
source .venv/bin/activate
uv pip install -r requirements.txt
playwright install chromium
```

For Safari Selenium tests, enable Safari automation once:

```bash
safaridriver --enable
```

This command may ask for your macOS password. Also open Safari and turn on:

```text
Safari Settings > Developer > Allow remote automation
```

If this is not enabled, Safari tests fail before the page opens.

## Run Tests

Run all tests and create an HTML report:

```bash
.venv/bin/pytest --selenium-browser all --html=reports/latest.html --self-contained-html
```

Run only Exercise 1 across Chrome and Safari:

```bash
.venv/bin/pytest tests/selenium --selenium-browser all --html=reports/exercise1_selenium.html --self-contained-html
```

Run only Exercise 2:

```bash
.venv/bin/pytest tests/playwright
```

Run one Selenium test in Chrome:

```bash
.venv/bin/pytest tests/selenium/test_happy_paths.py::test_valid_login --selenium-browser chrome
```

Switch Selenium browser:

```bash
.venv/bin/pytest tests/selenium --selenium-browser chrome
.venv/bin/pytest tests/selenium --selenium-browser safari
.venv/bin/pytest tests/selenium --selenium-browser all
```

## Exercise 2 Screenshots

The Playwright tests save screenshots here:

```text
screenshots/01_invalid_input.png
screenshots/02_boundary_edge.png
screenshots/03_equivalence_class.png
screenshots/04_exception_handling.png
screenshots/05_business_logic.png
```

## Latest Report

The latest HTML report should be generated at:

```text
reports/latest.html
```

For Exercise 1 only:

```text
reports/exercise1_selenium_24_passed.html
```

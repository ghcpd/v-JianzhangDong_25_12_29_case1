# Test scaffolding and auto-runner

This repository received automated tests and a test-run helper to improve coverage and maintainability.

## What I added ✅

- `tests/test_discount.py` — unit tests for `app/discount.py`
- `tests/test_errors.py` — tests for error classes in `app/errors.py`
- `tests/test_permissions.py` — tests for `app/permissions.py`
- `tests/test_utils.py` — tests for `app/utils.py`
- `auto_test.py` — discovers and runs tests + produces a coverage report scoped to `app/` and writes `logs/test_run.log`
- `report.json` — list of previously-untested modules and the test files added

## How the `auto_test.py` works 🔧

- Runs `pytest` to collect & execute tests under `tests/`.
- Runs `coverage` and limits the report to the `app/` package (explicitly excludes `tests/`).
- Writes a concise log to `logs/test_run.log` that includes:
  - raw pytest output
  - TESTS_COLLECTED count
  - coverage report scoped to `app/`
  - extracted coverage percent

## How to run

1. Install dev tools (if you don't have them):

   pip install -r requirements-dev.txt pytest coverage

2. Run the automated runner:

   python auto_test.py

3. Inspect the log:

   - Open `logs/test_run.log` for pytest output, collection count and coverage summary.

## Example log lines to look for 📋

- `TESTS_COLLECTED: 32` — number of collected test items
- `COVERAGE_PERCENT: 98%` — overall coverage for files under `app/`

If `coverage` is not installed the script will record the failure in the log and still save pytest output.

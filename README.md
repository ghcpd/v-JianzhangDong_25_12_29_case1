# Test Helpers & Generated Files ✅

This project includes generated tests and helper scripts to run the test suite with coverage and to inspect results.

Files added:

- `tests/test_discount.py` — tests for `app/discount.py` (vip/staff/regular behaviour)
- `tests/test_errors.py` — tests for `app/errors.py` (exception hierarchy and raising)
- `tests/test_permissions.py` — tests for `app/permissions.py` (role/action checks)
- `tests/test_utils.py` — tests for `app/utils.py` (ISO timestamp formatting and email normalization)
- `report.json` — lists untested modules and the test file created for each
- `auto_test.py` — convenience script to run pytest and measure coverage, writing results to `logs/test_run.log`

How to run tests with coverage (recommended) 🔧

1. Ensure you have pytest and coverage installed:

   pip install pytest coverage

2. Run the helper script:

   python auto_test.py

What `auto_test.py` does:

- Discovers tests with `pytest` (uses `pytest --collect-only -q` to count collected items)
- Runs tests under `coverage` (`coverage run -m pytest`) while excluding `tests/` from the coverage report
- Writes the combined results to `logs/test_run.log` (created automatically)
- The log contains the timestamp, number of collected items, executed tests, pytest output, and the coverage report

Check coverage logs 📊

Open `logs/test_run.log` after running `python auto_test.py` to see:

- "Collected test items" and "Executed tests" values
- pytest output and coverage report (coverage excludes `tests/` files)

Notes & Tips 💡

- If `coverage` or `pytest` are not installed, install them with `pip install pytest coverage`.
- The coverage report is configured to omit files under `tests/` so that only source code (e.g., `app/`) is measured.
- `report.json` maps untested modules to their new test files; review it if you want to add more assertions.

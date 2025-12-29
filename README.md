# Test artifacts added by automation

## Generated files

- `tests/test_discount.py` — unit tests for `app/discount.py` ✅
- `tests/test_errors.py` — unit tests for `app/errors.py` ✅
- `tests/test_permissions.py` — unit tests for `app/permissions.py` ✅
- `tests/test_utils.py` — unit tests for `app/utils.py` ✅
- `report.json` — JSON report listing untested modules and corresponding test files
- `auto_test.py` — script to run pytest + coverage and write results to `logs/test_run.log`
- `logs/test_run.log` — created when `auto_test.py` is executed


## How it works 💡

- New unit tests follow the existing `unittest` style used in the project.
- `auto_test.py` runs pytest under `coverage.py` with `--source=app` (so only `app/` is measured) and writes a combined log to `logs/test_run.log`.
- The log explicitly records the number of collected and executed test items.


## How to run

1. Install dev dependencies (if not already installed):

   - pytest
   - coverage

   Example:
   ```
   python -m pip install -U pytest coverage
   ```

2. Run the automated test runner:

   ```
   python auto_test.py
   ```

3. Check results and coverage:

   - Log file: `logs/test_run.log` (contains pytest output, coverage report, and a summary with collected/executed counts)


## Notes & tips

- `auto_test.py` will create the `logs/` directory if it does not exist.
- Coverage is explicitly measured only for the `app/` package (the `tests/` directory is excluded).
- If `auto_test.py` exits with a non-zero code the `pytest` run failed — inspect `logs/test_run.log` for details.

# Test Generation Report

This project now includes comprehensive tests for all modules.

## Generated Files

- `tests/test_discount.py`: Unit tests for the discount module.
- `tests/test_errors.py`: Unit tests for custom error classes.
- `tests/test_permissions.py`: Unit tests for permission checking.
- `tests/test_utils.py`: Unit tests for utility functions.
- `report.json`: JSON report listing untested modules and their test files.
- `auto_test.py`: Script to run all tests and generate coverage report.
- `README.md`: This file.

## Running Tests

To run all tests and check coverage:

1. Ensure pytest and coverage are installed: `pip install pytest coverage`
2. Run `python auto_test.py`

This will execute all tests in the `tests/` directory, measure coverage only for the `app/` directory, and write the results to `logs/test_run.log`.

## Checking Coverage Logs

After running `auto_test.py`, view the coverage report in `logs/test_run.log`. It includes the number of tests collected and executed, as well as the coverage percentage for each file in `app/`.
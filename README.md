# Automated Test Suite and Coverage Report

## Overview

This document describes the automated test suite and coverage analysis framework for the project. The framework ensures comprehensive testing of all modules and tracks code coverage metrics.

## Generated Files

### 1. Test Files for Untested Modules

The following test files were automatically generated for previously untested modules:

#### [test_discount.py](tests/test_discount.py)
- **Module**: `app/discount.py`
- **Purpose**: Tests the discount application logic
- **Test Coverage**:
  - VIP user discount (20% off)
  - Staff user discount (50% off)
  - Regular user (no discount)
  - Edge cases: zero price, large prices, empty user level

#### [test_errors.py](tests/test_errors.py)
- **Module**: `app/errors.py`
- **Purpose**: Tests custom exception classes
- **Test Coverage**:
  - `AppError` base class creation and raising
  - `AuthError` subclass (authentication errors)
  - `ValidationError` subclass (validation errors)
  - `RepositoryError` subclass (database/repository errors)
  - Exception inheritance hierarchy

#### [test_permissions.py](tests/test_permissions.py)
- **Module**: `app/permissions.py`
- **Purpose**: Tests role-based permission checking
- **Test Coverage**:
  - Admin role permissions (full access)
  - User role permissions (read-only)
  - Guest role permissions (no access)
  - Unknown roles and empty roles
  - Various action types

#### [test_utils.py](tests/test_utils.py)
- **Module**: `app/utils.py`
- **Purpose**: Tests utility functions
- **Test Coverage**:
  - `utc_now_iso()`: ISO format timestamp generation
  - `normalize_email()`: Email normalization (lowercase + strip)
  - Edge cases: empty strings, whitespace-only strings, mixed cases

### 2. [report.json](report.json)

A structured report documenting all untested modules and their corresponding test files.

**Structure**:
```json
{
  "problems": [
    {
      "id": "1",
      "module_name": "discount",
      "file": "discount.py",
      "test_file": "test_discount.py"
    },
    ...
  ]
}
```

**Contents**:
- Lists all 4 untested modules: discount, errors, permissions, utils
- Maps each module to its generated test file
- Provides unique IDs for each entry

### 3. [auto_test.py](auto_test.py)

Automated test runner script that orchestrates test discovery, execution, and coverage measurement.

**Features**:
- Discovers all test files in the `tests/` directory
- Runs tests using pytest with verbose output
- Measures code coverage using `coverage.py`
- Explicitly excludes the `tests/` directory from coverage metrics
- Targets the `app/` directory for coverage analysis
- Creates a `logs/` directory if it doesn't exist
- Records comprehensive test execution details in `logs/test_run.log`

**Dependencies**:
- `pytest`
- `pytest-cov` (coverage plugin for pytest)
- `coverage`

### 4. [README.md](README.md)

This file, providing documentation and usage instructions.

## How to Use

### Installing Dependencies

Before running the test suite, install required packages:

```bash
pip install pytest pytest-cov coverage
```

### Running Auto Test

Execute the automated test runner:

```bash
python auto_test.py
```

**What this does**:
1. Creates the `logs/` directory (if needed)
2. Discovers all test files in `tests/`
3. Executes all tests using pytest
4. Measures coverage for `app/` module only (tests/ excluded)
5. Generates a detailed log file
6. Displays summary statistics to the console

### Checking Coverage Logs

After running `auto_test.py`, review the comprehensive test report:

```bash
cat logs/test_run.log
```

**Log file contains**:
- **Test Collection Count**: Total number of tests discovered
- **Test Execution Count**: Total number of tests run
- **Coverage Percentage**: Overall code coverage for the `app/` directory
- **Pytest Output**: Detailed test execution results with pass/fail information
- **Stderr Output**: Any errors or warnings from the test run

**Log file location**: `logs/test_run.log` (absolute path will be displayed when running auto_test.py)

### Manual Test Execution

You can also run tests manually using pytest:

```bash
# Run all tests
pytest tests/ -v

# Run tests with coverage report
pytest tests/ -v --cov=app --cov-report=term-missing

# Run a specific test file
pytest tests/test_discount.py -v

# Run tests matching a pattern
pytest tests/ -k "discount" -v
```

## Project Structure

```
project/
├── app/
│   ├── __init__.py
│   ├── auth.py                (tested by test_auth.py)
│   ├── config.py              (tested by test_config.py)
│   ├── discount.py            (tested by test_discount.py) [NEW]
│   ├── errors.py              (tested by test_errors.py) [NEW]
│   ├── logger.py              (tested by test_logger.py)
│   ├── order_service.py       (tested by test_order_service.py)
│   ├── permissions.py         (tested by test_permissions.py) [NEW]
│   ├── pricing.py             (tested by test_pricing.py)
│   ├── repository.py          (tested by test_repository.py)
│   ├── user_service.py        (tested by test_user_service.py)
│   ├── utils.py               (tested by test_utils.py) [NEW]
│   └── validators.py          (tested by test_validators.py)
├── tests/
│   ├── __init__.py
│   ├── test_auth.py           (existing)
│   ├── test_config.py         (existing)
│   ├── test_discount.py       [NEW]
│   ├── test_errors.py         [NEW]
│   ├── test_logger.py         (existing)
│   ├── test_order_service.py  (existing)
│   ├── test_permissions.py    [NEW]
│   ├── test_pricing.py        (existing)
│   ├── test_repository.py     (existing)
│   ├── test_user_service.py   (existing)
│   ├── test_utils.py          [NEW]
│   └── test_validators.py     (existing)
├── logs/                      (created by auto_test.py)
│   └── test_run.log
├── auto_test.py               [GENERATED]
├── report.json                [GENERATED]
└── README.md                  [GENERATED]
```

## Coverage Analysis

### Coverage Scope

- **Included**: All modules in the `app/` directory
- **Excluded**: The `tests/` directory (test code is not included in coverage metrics)

### Interpreting Coverage Reports

The coverage report shows:
- **Lines covered**: Number of lines executed during testing
- **Lines missed**: Number of lines not executed during testing
- **Percentage**: Overall coverage percentage for each module

Example output from `logs/test_run.log`:
```
app/discount.py    100%  (5 / 5 lines)
app/errors.py      100%  (9 / 9 lines)
app/permissions.py 100%  (5 / 5 lines)
app/utils.py       100%  (6 / 6 lines)
```

## Test Coverage Summary

After running the automated test suite, the following modules now have comprehensive test coverage:

| Module | Test File | Status |
|--------|-----------|--------|
| auth | test_auth.py | ✓ Existing |
| config | test_config.py | ✓ Existing |
| discount | test_discount.py | ✓ **NEW** |
| errors | test_errors.py | ✓ **NEW** |
| logger | test_logger.py | ✓ Existing |
| order_service | test_order_service.py | ✓ Existing |
| permissions | test_permissions.py | ✓ **NEW** |
| pricing | test_pricing.py | ✓ Existing |
| repository | test_repository.py | ✓ Existing |
| user_service | test_user_service.py | ✓ Existing |
| utils | test_utils.py | ✓ **NEW** |
| validators | test_validators.py | ✓ Existing |

## Next Steps

1. Run `python auto_test.py` to execute all tests and generate coverage reports
2. Review the coverage log in `logs/test_run.log`
3. Address any failing tests by reviewing test output
4. Work to improve coverage for any low-coverage modules
5. Run tests regularly during development using `python auto_test.py` or `pytest`

## Notes

- All generated test files follow the unittest framework used by existing tests
- Test cases are designed to cover normal cases, edge cases, and error conditions
- The `auto_test.py` script uses pytest for execution but maintains compatibility with unittest
- Coverage measurement explicitly excludes test code to provide accurate metrics for production code
- The logs directory is automatically created if it doesn't exist

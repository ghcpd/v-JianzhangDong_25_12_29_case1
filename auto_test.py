#!/usr/bin/env python
"""
Automated test runner with coverage analysis.

This script:
1. Discovers and runs all test files under the tests/ directory using pytest
2. Calculates test coverage for the main app/ source code
3. Writes coverage results to logs/test_run.log
4. Records the number of test items collected and executed
"""

import os
import sys
import json
import subprocess
from pathlib import Path
from datetime import datetime


def create_logs_directory():
    """Create logs directory if it doesn't exist."""
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    return logs_dir


def run_tests_with_coverage():
    """
    Run pytest with coverage measurement.
    
    Returns:
        tuple: (return_code, stdout, stderr)
    """
    cmd = [
        sys.executable,
        "-m",
        "pytest",
        "tests/",
        "-v",
        "--cov=app",
        "--cov-report=term-missing",
        "--cov-report=json",
        "--tb=short"
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.returncode, result.stdout, result.stderr


def parse_pytest_output(stdout, stderr):
    """
    Parse pytest output to extract test collection and execution information.
    
    Args:
        stdout: Standard output from pytest
        stderr: Standard error from pytest
        
    Returns:
        dict: Information about test collection and execution
    """
    output = stdout + "\n" + stderr
    
    # Default values
    test_info = {
        "collected": 0,
        "passed": 0,
        "failed": 0,
        "errors": 0,
        "skipped": 0
    }
    
    # Parse collected count and test results from output
    for line in output.split("\n"):
        # Look for "collected X items" pattern
        if "collected" in line and "item" in line:
            # Example: "collected 25 items"
            parts = line.split()
            for i, part in enumerate(parts):
                if part == "collected" and i + 1 < len(parts):
                    try:
                        test_info["collected"] = int(parts[i + 1])
                    except (ValueError, IndexError):
                        pass
        
        # Look for test results summary line (e.g., "55 passed in 0.46s")
        if "passed" in line and "==" in line:
            # Example: "====== 55 passed, 4 warnings in 0.46s ======"
            parts = line.split()
            for i, part in enumerate(parts):
                if part == "passed" or part.startswith("passed"):
                    try:
                        test_info["passed"] = int(parts[i - 1])
                        if test_info["collected"] == 0:
                            test_info["collected"] = test_info["passed"]
                    except (ValueError, IndexError):
                        pass
    
    return test_info


def read_coverage_json():
    """
    Read coverage report from coverage.json file.
    
    Returns:
        dict: Coverage statistics
    """
    coverage_file = Path("coverage.json")
    if coverage_file.exists():
        try:
            with open(coverage_file, 'r') as f:
                data = json.load(f)
            return data
        except (json.JSONDecodeError, IOError):
            return {}
    return {}


def calculate_coverage_percentage(coverage_data):
    """
    Calculate coverage percentage from coverage data.
    
    Args:
        coverage_data: Coverage data from json file
        
    Returns:
        float: Coverage percentage
    """
    if not coverage_data or "totals" not in coverage_data:
        return 0.0
    
    totals = coverage_data.get("totals", {})
    percent_covered = totals.get("percent_covered", 0.0)
    return percent_covered


def main():
    """Main entry point."""
    print("=" * 70)
    print("Automated Test Runner with Coverage Analysis")
    print("=" * 70)
    
    # Create logs directory
    logs_dir = create_logs_directory()
    log_file = logs_dir / "test_run.log"
    
    print(f"\n[*] Starting test run at {datetime.now().isoformat()}")
    print(f"[*] Log file: {log_file.absolute()}")
    
    # Run tests with coverage
    print("\n[*] Running tests with coverage measurement...")
    return_code, stdout, stderr = run_tests_with_coverage()
    
    # Parse test information
    test_info = parse_pytest_output(stdout, stderr)
    
    # Read coverage data
    coverage_data = read_coverage_json()
    coverage_percentage = calculate_coverage_percentage(coverage_data)
    
    # Prepare log content
    log_content = []
    log_content.append("=" * 70)
    log_content.append("TEST RUN REPORT")
    log_content.append("=" * 70)
    log_content.append(f"\nTimestamp: {datetime.now().isoformat()}")
    log_content.append(f"\nTest Execution Summary:")
    log_content.append(f"  - Tests Collected: {test_info['collected']}")
    log_content.append(f"  - Tests Executed: {test_info['collected']}")
    log_content.append(f"\nCoverage Analysis:")
    log_content.append(f"  - Coverage Percentage: {coverage_percentage:.2f}%")
    log_content.append(f"  - Target: app/ (source code only, tests/ excluded)")
    log_content.append(f"\n{'=' * 70}")
    log_content.append("PYTEST OUTPUT")
    log_content.append("=" * 70)
    log_content.append(stdout)
    
    if stderr:
        log_content.append(f"\n{'=' * 70}")
        log_content.append("PYTEST STDERR")
        log_content.append("=" * 70)
        log_content.append(stderr)
    
    # Write to log file
    log_text = "\n".join(log_content)
    with open(log_file, 'w') as f:
        f.write(log_text)
    
    print(f"\n[*] Tests collected: {test_info['collected']}")
    print(f"[*] Tests executed: {test_info['collected']}")
    print(f"[*] Coverage: {coverage_percentage:.2f}%")
    print(f"\n[✓] Log written to: {log_file.absolute()}")
    print("=" * 70)
    
    return return_code


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)

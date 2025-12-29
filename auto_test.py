#!/usr/bin/env python3
"""
Discover and run pytest for the `tests/` folder and produce a coverage report for `app/`.
Writes results to `logs/test_run.log` and ensures the `logs/` directory exists.
"""
import os
import re
import subprocess
import sys
from datetime import datetime

ROOT = os.path.dirname(__file__)
LOGS_DIR = os.path.join(ROOT, "logs")
LOG_FILE = os.path.join(LOGS_DIR, "test_run.log")
SOURCE = "app"
TESTS_PATH = "tests"

os.makedirs(LOGS_DIR, exist_ok=True)

def run_cmd(cmd):
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    return proc.returncode, proc.stdout

# 1) Run tests under coverage for the project source only
cov_cmd = [sys.executable, "-m", "coverage", "run", "--source", SOURCE, "-m", "pytest", TESTS_PATH, "-q"]
retcode, cov_output = run_cmd(cov_cmd)

# 2) Run coverage report
rep_cmd = [sys.executable, "-m", "coverage", "report", "-m", "--skip-empty"]
_, cov_report = run_cmd(rep_cmd)

# 3) Determine collected and executed counts
collected = None
executed = None

# run a lightweight collection-only pytest to reliably obtain the number of collected test items
collect_cmd = [sys.executable, "-m", "pytest", TESTS_PATH, "--collect-only", "-q"]
_collect_rc, collect_out = run_cmd(collect_cmd)
collect_match = re.search(r"collected (\d+) items", collect_out)
if not collect_match:
    collect_match = re.search(r"(\d+) tests collected", collect_out)
if collect_match:
    collected = int(collect_match.group(1))

# look for summary numbers in the coverage-run pytest output (passed/failed/skipped/errors)
summary_numbers = re.findall(r"(\d+)\s+(passed|failed|skipped|xfailed|xpassed|errors)", cov_output)
if summary_numbers:
    executed = sum(int(n) for n, _ in summary_numbers)

# fallback: if executed not found but collected present -> assume executed == collected
if executed is None and collected is not None:
    executed = collected

# 4) Write a consolidated log
with open(LOG_FILE, "w", encoding="utf-8") as fh:
    fh.write(f"Test run at: {datetime.utcnow().isoformat()}Z\n")
    fh.write("--- PYTEST OUTPUT ---\n")
    fh.write(cov_output)
    fh.write("\n--- COVERAGE REPORT ---\n")
    fh.write(cov_report)
    fh.write("\n--- SUMMARY ---\n")
    fh.write(f"collected_items: {collected if collected is not None else 'unknown'}\n")
    fh.write(f"executed_items: {executed if executed is not None else 'unknown'}\n")
    fh.write(f"pytest_exit_code: {retcode}\n")

print(f"Wrote test & coverage log to {LOG_FILE}")
if retcode != 0:
    sys.exit(retcode)

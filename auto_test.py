"""Run tests + coverage and write a concise log to logs/test_run.log.

Behavior:
- Discover and run all tests under `tests/` using pytest
- Measure coverage for the `app/` package only and exclude `tests/`
- Write a log with pytest collection/execution counts and coverage summary
- Exit with pytest's return code
"""
from __future__ import annotations
import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).parent
LOGS = ROOT / "logs"
LOG_FILE = LOGS / "test_run.log"
SOURCE = "app"
TESTS_DIR = "tests"


def ensure_logs_dir() -> None:
    LOGS.mkdir(parents=True, exist_ok=True)


def run_pytest() -> tuple[int, str]:
    # Run pytest and capture output
    proc = subprocess.run(["pytest", "-q"], capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    return proc.returncode, out


def parse_pytest_count(output: str) -> int:
    # Look for a summary like '21 passed' or '3 failed, 18 passed'
    m = re.search(r"(\d+)\s+passed", output)
    if m:
        return int(m.group(1))
    # fallback: look for 'collected N items' in verbose output
    m = re.search(r"collected\s+(\d+)\s+items", output)
    if m:
        return int(m.group(1))
    return 0


def run_coverage() -> tuple[int, str]:
    # Run coverage for the SOURCE package and produce a report scoped to SOURCE
    # Exclude tests/ by using --omit and limit output to app/* with --include
    cmd_run = ["coverage", "run", "-m", "pytest"]
    cmd_report = [
        "coverage",
        "report",
        "-m",
        f"--include={SOURCE}/*",
        f"--omit={TESTS_DIR}/*",
    ]

    p1 = subprocess.run(cmd_run, capture_output=True, text=True)
    # even if tests fail, attempt to produce a coverage report from whatever ran
    p2 = subprocess.run(cmd_report, capture_output=True, text=True)
    combined = p1.stdout + p1.stderr + "\n" + p2.stdout + p2.stderr
    return p2.returncode, combined


def extract_coverage_percent(coverage_report: str) -> str | None:
    # Find a total line for the SOURCE package or a percentage on the last line
    # Example line: "app/utils.py      10      0   100%"
    m = re.search(r"TOTAL\s+\d+\s+\d+\s+(\d+%)", coverage_report)
    if m:
        return m.group(1)
    m = re.search(r"(\d+%)\s+\w+\s+\(missed", coverage_report)
    if m:
        return m.group(1)
    # fallback: look for any percentage
    m = re.search(r"(\d+%)", coverage_report)
    return m.group(1) if m else None


def write_log(pytest_out: str, collected: int, coverage_out: str) -> None:
    ensure_logs_dir()
    lines = []
    lines.append("PYTEST OUTPUT:\n")
    lines.append(pytest_out.strip() + "\n")
    lines.append(f"TESTS_COLLECTED: {collected}\n")

    lines.append("\nCOVERAGE OUTPUT (scoped to 'app/'):\n")
    lines.append(coverage_out.strip() + "\n")

    cov_pct = extract_coverage_percent(coverage_out) or "<unknown>"
    lines.append(f"COVERAGE_PERCENT: {cov_pct}\n")

    LOG_FILE.write_text("\n".join(lines))


def main() -> int:
    # Run pytest first to get accurate collection count
    rc_pytest, out_pytest = run_pytest()
    collected = parse_pytest_count(out_pytest)

    # Then run coverage (scoped to app/)
    rc_cov, out_cov = run_coverage()

    write_log(out_pytest, collected, out_cov)

    # Exit with pytest's return code so CI can act on test failures
    return rc_pytest


if __name__ == "__main__":
    raise SystemExit(main())

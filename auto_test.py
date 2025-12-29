"""Run pytest and record coverage output to logs/test_run.log

- Discovers tests under `tests/` using pytest
- Measures coverage for source code and excludes tests/ from coverage
- Writes a log containing number of collected items and executed tests
"""
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent
LOGS_DIR = PROJECT_ROOT / "logs"
LOG_FILE = LOGS_DIR / "test_run.log"


def run_command(cmd):
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
        return proc.returncode, proc.stdout, proc.stderr
    except FileNotFoundError as e:
        return 127, "", str(e)


def parse_collected(stdout: str) -> int:
    m = re.search(r"collected\s+(\d+)\s+items", stdout)
    if m:
        return int(m.group(1))
    m = re.search(r"collected\s+(\d+)", stdout)
    if m:
        return int(m.group(1))
    return 0


def parse_executed(stdout: str) -> int:
    # Look for lines like 'N passed' or 'N failed' or 'N passed, M skipped'
    m = re.search(r"(\d+)\s+passed", stdout)
    if m:
        return int(m.group(1))
    # fallback: try any 'collected N items' in test run output
    m = re.search(r"collected\s+(\d+)\s+items", stdout)
    if m:
        return int(m.group(1))
    m = re.search(r"collected\s+(\d+)", stdout)
    if m:
        return int(m.group(1))
    return 0


def ensure_logs_dir():
    LOGS_DIR.mkdir(parents=True, exist_ok=True)


def main():
    ensure_logs_dir()

    timestamp = datetime.utcnow().isoformat()

    # 1) discover (collect only) to get count
    rc_collect, out_collect, err_collect = run_command(["pytest", "--collect-only", "-q"])
    collected = parse_collected(out_collect + err_collect)

    # 2) run tests under coverage
    rc_cov, out_cov, err_cov = run_command(["coverage", "run", "-m", "pytest", "-q"])
    executed = parse_executed(out_cov + err_cov)
    if executed == 0 and collected > 0 and rc_cov == 0:
        executed = collected

    # 3) coverage report (exclude tests/)
    rc_report, out_report, err_report = run_command([
        "coverage",
        "report",
        "-m",
        "--omit",
        "*/tests/*",
    ])

    # Compose log
    lines = []
    lines.append(f"Timestamp: {timestamp} UTC")
    lines.append(f"Collected test items: {collected}")
    lines.append(f"Executed tests: {executed}")
    lines.append("--- pytest output (stdout) ---")
    lines.append(out_cov.strip())
    if err_cov.strip():
        lines.append("--- pytest output (stderr) ---")
        lines.append(err_cov.strip())
    lines.append("--- coverage report ---")
    lines.append(out_report.strip())
    if err_report.strip():
        lines.append("--- coverage errors ---")
        lines.append(err_report.strip())

    lines.append(f"pytest exit code: {rc_cov}")
    lines.append(f"coverage report exit code: {rc_report}")

    LOG_FILE.write_text("\n".join(lines) + "\n")

    print(f"Wrote test log to {LOG_FILE}")
    # Exit with pytest exit code
    sys.exit(rc_cov)


if __name__ == "__main__":
    main()

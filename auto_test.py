import os
import subprocess
import sys

# Create logs directory if it doesn't exist
os.makedirs('logs', exist_ok=True)

# Run pytest with coverage, excluding tests from coverage
result = subprocess.run([
    sys.executable, '-m', 'coverage', 'run',
    '--source=app',  # Only cover app/ directory
    '--omit=tests/*',  # Explicitly exclude tests
    '-m', 'pytest', 'tests/'
], capture_output=True, text=True)

# Get coverage report
coverage_result = subprocess.run([
    sys.executable, '-m', 'coverage', 'report'
], capture_output=True, text=True)

# Parse pytest output for test counts
pytest_output = result.stdout + result.stderr
collected = 0
passed = 0
for line in pytest_output.split('\n'):
    if 'collected' in line and 'item' in line:
        # Extract number before 'collected'
        words = line.split()
        for word in words:
            if word.isdigit():
                collected = int(word)
                break
    if 'passed' in line and not 'failed' in line.split():
        # Simple check for passed
        words = line.split()
        for word in words:
            if word.isdigit():
                passed = int(word)
                break

# Write to log file
with open('logs/test_run.log', 'w') as f:
    f.write(f"Tests collected: {collected}\n")
    f.write(f"Tests executed: {passed}\n")
    f.write("Coverage report:\n")
    f.write(coverage_result.stdout)
    if coverage_result.stderr:
        f.write("Coverage errors:\n")
        f.write(coverage_result.stderr)
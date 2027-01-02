"""Run committed curated regression suites without external dependencies."""
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TESTS = ("test_curated_security_guidance.py", "test_paid_call_preflight.py", "test_curated_registry.py", "test_curated_mcp.py", "test_curated_preflight.py", "test_curated_assessment.py")

def main():
    failed = False
    deadline = time.monotonic() + 480
    for name in TESTS:
        path = ROOT / "evals" / "tests" / name
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            print('Overall regression deadline exceeded', file=sys.stderr)
            return 1
        try:
            result = subprocess.run([sys.executable, "-I", str(path), "-v"], timeout=min(remaining, 300 if name == "test_curated_preflight.py" else 60))
            failed |= result.returncode != 0
        except (OSError, subprocess.TimeoutExpired):
            failed = True
    return int(failed)

if __name__ == "__main__":
    raise SystemExit(main())

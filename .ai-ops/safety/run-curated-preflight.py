"""Local preflight only; no activation or release authorization."""
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

def main():
    checks = [
        ("mcp", [str(HERE / "check-mcp-policy.py"), str(ROOT / ".mcp.json")], None),
        ("registry", [str(HERE / "check-curated-registry.py"), str(HERE / "curated-tool-registry.json")], None),
        ("budget", [str(HERE / "paid-call-preflight.py")], '{"estimated_cost_minor":0,"external":false}'),
    ]
    results = {}
    for name, args, payload in checks:
        try:
            result = subprocess.run([sys.executable, "-I", *args], input=payload or "", text=True, capture_output=True, timeout=30)
            results[name] = result.returncode == 0
        except (OSError, subprocess.TimeoutExpired):
            results[name] = False
    print(json.dumps({"checks": results, "activation_authorized": False, "release_authorized": False}))
    return 0 if all(results.values()) else 1

if __name__ == "__main__":
    raise SystemExit(main())

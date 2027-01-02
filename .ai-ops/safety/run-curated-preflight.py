"""Local preflight only; no activation or release authorization."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--candidate', type=Path, required=True)
    args = parser.parse_args()
    checks = [
        ('candidate_static_scan', [str(HERE.parent / 'evals/gates/security_guidance.py'), str(args.candidate.resolve()) if not args.candidate.is_symlink() else str(args.candidate.absolute())], None),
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

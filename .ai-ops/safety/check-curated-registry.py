"""Validate inactive candidate registry; never grants activation."""
import json
import sys
from pathlib import Path

def check(data):
    if not isinstance(data, dict) or type(data.get("schema_version")) is not int or data.get("schema_version") != 1 or data.get("default_activation") is not False or type(data.get("additional_budget_zar")) is not int or data["additional_budget_zar"] != 0:
        return False
    entries = data.get("entries")
    if not isinstance(entries, list) or len(entries) != 43:
        return False
    seen = set()
    for entry in entries:
        if not isinstance(entry, dict) or entry.get("activation") is not False or entry.get("status") != "pending_review":
            return False
        if any(key not in entry or entry[key] is not None for key in ("approval_pr", "scan_evidence")):
            return False
        team, name = entry.get("team"), entry.get("name")
        if type(team) is not int or team not in range(3, 12) or not isinstance(name, str) or not name.strip() or (team, name) in seen:
            return False
        seen.add((team, name))
    expected = {3: 5, 4: 5, 5: 5, 6: 5, 7: 5, 8: 5, 9: 4, 10: 4, 11: 5}
    return all(sum(t == team for t, _ in seen) == count for team, count in expected.items())

if __name__ == "__main__":
    try:
        valid = len(sys.argv) == 2 and check(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    except (OSError, ValueError, TypeError):
        valid = False
    print(json.dumps({"inactive_registry_valid": valid, "activation_authorized": False}))
    raise SystemExit(0 if valid else 1)

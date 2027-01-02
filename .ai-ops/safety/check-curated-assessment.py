"""Structural evidence validation only; does not authenticate claims."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

def nonempty(value):
    return isinstance(value, str) and bool(value.strip())

def check(data):
    if not isinstance(data, dict):
        return False
    if type(data.get("schema_version")) is not int or data["schema_version"] != 1:
        return False
    if data.get("state") != "pending_review" or data.get("activation_authorized") is not False or data.get("release_authorized") is not False:
        return False
    c, a, r = (data.get(k) for k in ("candidate", "assessment", "review"))
    if not all(isinstance(x, dict) for x in (c, a, r)):
        return False
    if type(c.get("team")) is not int or c["team"] not in range(3, 12):
        return False
    if not all(nonempty(c.get(k)) for k in ("name", "upstream", "revision", "sha256")):
        return False
    try:
        registry = json.loads(Path(__file__).with_name("curated-tool-registry.json").read_text(encoding="utf-8"))
        matches = [e for e in registry["entries"] if e["team"] == c["team"] and e["name"] == c["name"] and e["activation"] is False and e["status"] == "pending_review"]
        if len(matches) != 1:
            return False
    except (OSError, ValueError, TypeError, KeyError):
        return False
    try:
        u = urlsplit(c["upstream"])
        if u.scheme != "https" or not u.hostname or u.username or u.password or u.query or u.fragment:
            return False
    except ValueError:
        return False
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", c["revision"]) or not re.fullmatch(r"[0-9a-f]{64}", c["sha256"]):
        return False
    if not all(nonempty(a.get(k)) for k in ("license", "dependency_inventory", "security_evidence", "rollback")):
        return False
    if a.get("license_compatible") is not True or type(a.get("estimated_additional_cost_zar")) is not int or a["estimated_additional_cost_zar"] != 0:
        return False
    if not all(isinstance(a.get(k), list) and all(nonempty(v) for v in a[k]) for k in ("network_scope", "data_scope", "limitations")):
        return False
    if a["network_scope"] or a["data_scope"]:
        return False
    if not nonempty(r.get("implementer")) or not nonempty(r.get("independent_reviewer")) or r["implementer"].strip().casefold() == r["independent_reviewer"].strip().casefold():
        return False
    return all(k in r and r[k] is None for k in ("reviewed_pr", "owner_decision", "approved_revision", "approved_scope"))

if __name__ == "__main__":
    try:
        valid = len(sys.argv) == 2 and check(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    except (OSError, ValueError, TypeError):
        valid = False
    print(json.dumps({"assessment_structure_valid": valid, "evidence_authenticated": False, "activation_authorized": False, "release_authorized": False}))
    raise SystemExit(0 if valid else 1)

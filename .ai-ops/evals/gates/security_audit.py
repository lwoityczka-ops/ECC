"""Read-only security assessment stub. Never executes exploits or reconnaissance.
Offline SAST and dependency scan are externally reviewed and must be evidenced.
"""
from pathlib import Path
import re, ipaddress, shutil
from common import report,summarize,owned_regular
from guardrails.preflight import gitleaks_check
def scope_metadata_matches(repo, target):
    # No arbitrary network destinations are allowed by this harness.
    if not target or not owned_regular(repo,"docs/SECURITY_SCOPE.md"): return False
    try:
        p=repo/"docs/SECURITY_SCOPE.md"
        if p.stat().st_size>65536: return False
        text=p.read_text(encoding="utf-8")
        return (ipaddress.ip_address(target).is_loopback and
                bool(re.search(r"(?m)^Status: APPROVED$",text)) and
                f"Target: {target}" in text.splitlines() and
                bool(re.search(r"(?m)^Approver: [A-Za-z][A-Za-z0-9_-]+$",text)))
    except (ValueError,OSError,UnicodeError): return False
def check(repo,*,authorised_target=None):
    repo=Path(repo).resolve()
    rows=[gitleaks_check(repo)]
    for gate,tool in [("sast","semgrep"),("dependency","osv-scanner")]:
        rows.append(report(gate,"WARN","REVIEWED_OFFLINE_EVIDENCE_REQUIRED" if shutil.which(tool) else "TOOL_NOT_INSTALLED"))
    match=authorised_target is not None and scope_metadata_matches(repo,authorised_target)
    rows.append(report("scope","WARN" if authorised_target is None or match else "FAIL","NO_EXPLOIT_EXECUTION_SCOPE_METADATA_NONAUTHORISING" if authorised_target is None or match else "TARGET_NOT_AUTHORISED"))
    return summarize(rows)

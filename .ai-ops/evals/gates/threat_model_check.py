from pathlib import Path
from common import report,owned_regular
def check(repo):
    repo=Path(repo)
    if not owned_regular(repo,"docs/THREAT_MODEL.md"):
        return report("threat-model","FAIL","MISSING")
    try:
        p=repo/"docs/THREAT_MODEL.md"
        if p.stat().st_size>1_048_576: raise ValueError
        s=p.read_text(encoding="utf-8").lower()
        if not all(x in s for x in ("trust boundar","data flow","mitigation")):
            raise ValueError
    except (OSError,ValueError,UnicodeError):
        return report("threat-model","FAIL","INCOMPLETE_STRUCTURE")
    return report("threat-model","PASS","STRUCTURE_PRESENT_NOT_REVIEWED")

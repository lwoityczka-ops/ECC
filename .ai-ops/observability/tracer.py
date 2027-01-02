"""Strict allowlist: do not serialize caller messages, paths, prompts or free text.
Langfuse is intentionally an off-by-default integration contract only."""
import datetime, json, os
from common import project_ok
EVENTS={"preflight","postflight","eval","route","spend","audit"}
STATUSES={"PASS","WARN","FAIL","BLOCKED","PLANNED"}
def trace(path,project,event,status):
    project_ok(project)
    if event not in EVENTS or status not in STATUSES:
        raise ValueError("invalid trace metadata")
    row={"project":project,"event":event,"status":status,
         "utc":datetime.datetime.now(datetime.timezone.utc).isoformat()}
    flags=os.O_WRONLY|os.O_CREAT|os.O_APPEND
    if hasattr(os,"O_NOFOLLOW"): flags |= os.O_NOFOLLOW
    fd=os.open(path,flags,0o600)
    with os.fdopen(fd,"a",encoding="utf-8") as stream:
        # fixed bounded metadata only: never append raw PII
        stream.write(json.dumps(row,separators=(",",":"))+"\n")
    return row

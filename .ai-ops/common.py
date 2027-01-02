from __future__ import annotations
import json, os, re, stat
from pathlib import Path
ROOT = Path(__file__).resolve().parent
def read_json(p):
    def unique(pairs):
        result = {}
        for k, v in pairs:
            if k in result:
                raise ValueError("duplicate key")
            result[k] = v
        return result
    p = Path(p)
    if p.is_symlink() or not p.is_file() or p.stat().st_size > 1_048_576:
        raise ValueError("invalid file")
    return json.loads(p.read_text(encoding="utf-8"), object_pairs_hook=unique)
def config(name="ai-ops.yaml"):
    return read_json(ROOT/name)
def project_ok(project):
    if project not in config()["projects"]:
        raise ValueError("unknown project")
    return project
def owned_regular(repo, rel):
    p = repo / rel
    try:
        return p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(repo.resolve())
    except OSError:
        return False
def report(gate, status, code):
    return {"gate": gate, "status": status, "code": code}
def summarize(rows):
    return {"status": "FAIL" if any(r["status"]=="FAIL" for r in rows) else "WARN" if any(r["status"]=="WARN" for r in rows) else "PASS","gates":rows}
def write_private(path, value):
    path=Path(path)
    if path.is_symlink():
        raise ValueError("symlink output")
    flags=os.O_WRONLY|os.O_CREAT|os.O_EXCL
    if hasattr(os,"O_NOFOLLOW"): flags |= os.O_NOFOLLOW
    fd=os.open(path,flags,0o600)
    with os.fdopen(fd,"w",encoding="utf-8") as stream:
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.write("\n")
def valid_marker(value):
    return isinstance(value,str) and bool(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}",value))

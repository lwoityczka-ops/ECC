#!/usr/bin/env python3
"""Idempotent local scaffolder: create missing policy/scan only, never overwrite.
Default dry-run; no Git write/network. Resolve existing conflicts by reviewed PR.
"""
import argparse, json, os, subprocess, sys
from pathlib import Path

SCAN = """name: Secret Scan
on:
  push:
    branches: [{branch}]
  pull_request:
    branches: [{branch}]
  workflow_dispatch:
permissions:
  contents: read
jobs:
  gitleaks:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683
        with:
          fetch-depth: 0
          persist-credentials: false
      - uses: gitleaks/gitleaks-action@v2
        env:
          GITHUB_TOKEN: ${{{{ secrets.GITHUB_TOKEN }}}}
          GITLEAKS_ENABLE_COMMENTS: "false"
          GITLEAKS_ENABLE_UPLOAD_ARTIFACT: "false"
          GITLEAKS_ENABLE_SUMMARY: "false"
"""
MCP = '{"mcpServers": {}, "deny": ["*"], "approvalRequired": true}\n'

def safe(root: Path, rel: str) -> Path:
    p = root
    for part in Path(rel).parts:
        p = p / part
        if p.is_symlink():
            raise ValueError("symlink path refused")
    if not p.resolve().is_relative_to(root):
        raise ValueError("unsafe path")
    return p

def pairs(values):
    out = {}
    for k, v in values:
        if k in out: raise ValueError("duplicate key")
        out[k] = v
    return out

def review_mcp(path):
    try:
        m = json.loads(path.read_text(), object_pairs_hook=pairs)
        return isinstance(m.get("mcpServers"), dict) and isinstance(m.get("deny"), list) and "*" in m["deny"] and m.get("approvalRequired") is True
    except (OSError, ValueError, TypeError, AttributeError):
        return False

def review_scan(path, branch):
    try:
        t = path.read_text()
        return all(k in t for k in ("gitleaks/gitleaks-action@v2", "fetch-depth: 0", "GITLEAKS_ENABLE_COMMENTS: \"false\"", "GITLEAKS_ENABLE_UPLOAD_ARTIFACT: \"false\"", "contents: read")) and (f"branches: [{branch}]" in t or "workflow_dispatch:" in t)
    except OSError:
        return False

def apply(repo, branch, write=False):
    root = Path(repo).resolve(strict=True)
    if not root.is_dir(): raise ValueError("repository missing")
    if write:
        env={**os.environ,"GIT_OPTIONAL_LOCKS":"0","GIT_CONFIG_NOSYSTEM":"1","GIT_CONFIG_GLOBAL":os.devnull}
        current = subprocess.run(["git","-C",str(root),"symbolic-ref","--short","HEAD"],capture_output=True,text=True,check=True,env=env).stdout.strip()
        if current in {"main","master",branch} or not current:
            raise ValueError("isolated branch required")
    changes=[]
    for rel, content, verify in [
        (".mcp.json", MCP, review_mcp),
        (".github/workflows/secret-scan.yml", SCAN.format(branch=branch), lambda p:review_scan(p,branch)),
    ]:
        p = safe(root,rel)
        if p.exists():
            changes.append({"path":rel,"status":"PRESERVED" if p.is_file() and verify(p) else "REVIEW_REQUIRED"})
        elif write:
            p.parent.mkdir(parents=True,exist_ok=True)
            with p.open("x",encoding="utf-8") as f: f.write(content)
            changes.append({"path":rel,"status":"CREATED"})
        else:
            changes.append({"path":rel,"status":"WOULD_CREATE"})
    return changes

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("repo");p.add_argument("--default-branch", choices=["main","master"],required=True)
    p.add_argument("--apply",action="store_true",help="create missing files only on an isolated branch")
    a=p.parse_args()
    try:
        rows=apply(a.repo,a.default_branch,a.apply)
        print(json.dumps(rows,indent=2))
        return 1 if any(r["status"]=="REVIEW_REQUIRED" for r in rows) else 0
    except (OSError,ValueError,subprocess.SubprocessError):
        print('{"status":"BLOCKED","code":"INVALID_REPO_OR_BRANCH"}')
        return 1
if __name__=="__main__": sys.exit(main())

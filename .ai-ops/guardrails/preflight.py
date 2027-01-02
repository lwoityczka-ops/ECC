"""Conservative release preflight. Missing mandatory assurance is FAIL."""
import hashlib, os, shutil, subprocess, tempfile, re
from pathlib import Path
from common import config, read_json, report, summarize, project_ok, owned_regular
from observability.redactor import detect
from evals.gates.threat_model_check import check as threat_check
def mcp_check(repo):
    if not owned_regular(repo,".mcp.json"):
        return report("mcp","FAIL","MISSING_CONFIG")
    try:
        m=read_json(repo/".mcp.json")
        if (not isinstance(m,dict) or not isinstance(m.get("mcpServers"),dict)
            or m.get("approvalRequired") is not True or not isinstance(m.get("deny"),list)
            or "*" not in m["deny"]):
            raise ValueError
    except (ValueError, OSError, TypeError):
        return report("mcp","FAIL","UNSAFE_CONFIG")
    # Metadata is not permission to connect. Host enforcement still needed.
    return report("mcp","PASS","POLICY_METADATA_ONLY")
def restricted_env():
    env={k:v for k,v in os.environ.items() if k in {"PATH","LANG","LC_ALL","LC_CTYPE","TZ"}}
    env.update({"GIT_CONFIG_NOSYSTEM":"1","GIT_CONFIG_GLOBAL":os.devnull,"GIT_OPTIONAL_LOCKS":"0","GIT_NO_REPLACE_OBJECTS":"1","GIT_TERMINAL_PROMPT":"0","GIT_CONFIG_COUNT":"2","GIT_CONFIG_KEY_0":"core.fsmonitor","GIT_CONFIG_VALUE_0":"false","GIT_CONFIG_KEY_1":"core.hooksPath","GIT_CONFIG_VALUE_1":os.devnull})
    return env
def run_suppressed(args,cwd,timeout=180):
    try:
        return subprocess.run(args,cwd=cwd,env=restricted_env(),stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=timeout).returncode
    except (OSError, subprocess.TimeoutExpired):
        return -1
def gitleaks_check(repo):
    if shutil.which("gitleaks") is None:
        return report("gitleaks","FAIL","SCANNER_MISSING")
    if not (repo/".git").exists():
        return report("gitleaks","FAIL","GIT_HISTORY_MISSING")
    try:
        history=subprocess.run(["git","-C",str(repo),"rev-parse","--is-shallow-repository"],env=restricted_env(),stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,timeout=10,check=False)
        if history.returncode or history.stdout.strip()!=b"false":
            return report("gitleaks","FAIL","SHALLOW_OR_UNVERIFIED_HISTORY")
    except (OSError,subprocess.TimeoutExpired):
        return report("gitleaks","FAIL","HISTORY_CHECK_FAILED")
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)
        cfg=p/"trusted.toml"; cfg.write_text("[extend]\nuseDefault = true\n",encoding="utf-8")
        ignore=p/".gitleaksignore"; ignore.touch()
        for mode,opts in [("git",["--log-opts=--all --reflog --full-history -m HEAD"]),("dir",[])]:
            rc=run_suppressed(["gitleaks",mode,*opts,"--config",str(cfg),"--gitleaks-ignore-path",str(ignore),"--ignore-gitleaks-allow","--redact=100","--exit-code","1",str(repo.resolve())],p)
            if rc:
                return report("gitleaks","FAIL","SCAN_FINDINGS_OR_ERROR")
    return report("gitleaks","PASS","REACHABLE_HISTORY_AND_DIRECTORY")
def payload_check(payload):
    if payload is None:
        return report("pii","WARN","NO_CANDIDATE_PAYLOAD")
    try:
        p=Path(payload)
        if p.is_symlink() or not p.is_file() or p.stat().st_size>1_048_576: raise ValueError
        hits=detect(p.read_text(encoding="utf-8"))
        return report("pii","FAIL" if hits else "PASS","PATTERN_MATCH" if hits else "NO_PATTERN_MATCH")
    except (OSError,UnicodeError,ValueError):
        return report("pii","FAIL","UNREADABLE_OR_OVERSIZE")
def child_check(repo,episode,rights_script_sha):
    if not owned_regular(repo,"scripts/check-rights.sh"):
        return report("child-safety","FAIL","RIGHTS_SCRIPT_MISSING")
    try:
        m=read_json(episode)
        required={"age_band","subtitles_language","parental_consent_verified","rights_reviewed","rights_gate_passed","child_safety_reviewed"}
        if not isinstance(m,dict) or set(m)!=required or m["age_band"] not in "ABCDEF" or len(m["age_band"])!=1 or m["subtitles_language"]!="af" or not all(m[k] is True for k in required-{"age_band","subtitles_language"}):
            raise ValueError
    except (TypeError,OSError,ValueError,KeyError,AttributeError):
        return report("child-safety","FAIL","REVIEW_METADATA_MISSING_OR_INVALID")
    # An explicit digest from independently approved review is required.
    # No target script is executed even if its digest matches: a digest proves
    # identity, not trust. Human-reviewed gate evidence is necessary.
    script=repo/"scripts/check-rights.sh"
    try:
        if not rights_script_sha or not re.fullmatch(r"[a-f0-9]{64}",rights_script_sha) or hashlib.sha256(script.read_bytes()).hexdigest()!=rights_script_sha:
            return report("child-safety","FAIL","RIGHTS_SCRIPT_NOT_APPROVED")
    except OSError:
        return report("child-safety","FAIL","RIGHTS_SCRIPT_UNREADABLE")
    return report("child-safety","WARN","RIGHTS_GATE_INDEPENDENT_EVIDENCE_REQUIRED")
def run(project,repo,payload=None,episode=None,rights_script_sha=None):
    project_ok(project); repo=Path(repo).resolve()
    if not repo.is_dir(): return summarize([report("repo","FAIL","NOT_DIRECTORY")])
    rules=config("guardrails/rules.yaml")
    rows=[mcp_check(repo),gitleaks_check(repo),payload_check(payload)]
    if project in rules["sensitive_projects"]:
        rows.append(threat_check(repo))
        if payload is None: rows.append(report("pii","FAIL","SENSITIVE_PAYLOAD_REVIEW_REQUIRED"))
    if project in rules["child_projects"]:
        rows.append(child_check(repo,episode,rights_script_sha))
    return summarize(rows)

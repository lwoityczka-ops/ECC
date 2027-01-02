#!/usr/bin/env python3
"""Local AI Ops metadata-only command line. No paid API/video calls."""
import argparse, json, sys
from pathlib import Path
from common import ROOT,config,project_ok,report,summarize,read_json,write_private
from guardrails import preflight,postflight
from evals import runner
from evals.gates import security_audit,product_audit
from router import ledger,cache
from observability.tracer import trace
from observability.render_report import render
def parser():
    p=argparse.ArgumentParser(description="Fail-closed, local-first AI Ops; no provider calls")
    sub=p.add_subparsers(dest="command",required=True)
    pre=sub.add_parser("preflight"); pre.add_argument("--project",required=True); pre.add_argument("--repo",required=True); pre.add_argument("--payload"); pre.add_argument("--episode"); pre.add_argument("--approved-rights-script-sha256")
    post=sub.add_parser("postflight"); post.add_argument("--payload",required=True)
    ev=sub.add_parser("eval"); ev.add_argument("--project",required=True); ev.add_argument("--repo",required=True); ev.add_argument("--evidence"); ev.add_argument("--output",default=str(ROOT/"eval-report.json"))
    rt=sub.add_parser("route"); rt.add_argument("--project",required=True); rt.add_argument("--model",required=True); rt.add_argument("--tier",choices=["draft","final"],required=True); rt.add_argument("--mode",choices=["A","B","C"]); rt.add_argument("--establishing-shot",action="store_true"); rt.add_argument("--estimated-usd",default="0"); rt.add_argument("--prompt-file"); rt.add_argument("--approved-non-sensitive-cache",action="store_true"); rt.add_argument("--seed",type=int,default=0); rt.add_argument("--ref-sha256",action="append",default=[])
    tr=sub.add_parser("trace"); tr.add_argument("--file",required=True); tr.add_argument("--project",required=True); tr.add_argument("--event",required=True); tr.add_argument("--status",required=True)
    rp=sub.add_parser("report"); rp.add_argument("--ledger",default=str(ROOT/".ai-ops-spend.sqlite")); rp.add_argument("--eval-report"); rp.add_argument("--output",required=True)
    sp=sub.add_parser("spend"); sp.add_argument("--ledger",default=str(ROOT/".ai-ops-spend.sqlite")); sp.add_argument("--import-source",choices=["ccusage","codeburn"]); sp.add_argument("--project"); sp.add_argument("--import-json")
    sa=sub.add_parser("security-audit"); sa.add_argument("--repo",required=True); sa.add_argument("--authorised-target")
    pa=sub.add_parser("product-audit"); pa.add_argument("--url",action="append",required=True); pa.add_argument("--synthetic-only",action="store_true"); pa.add_argument("--local-sandbox-approved",action="store_true"); pa.add_argument("--axe-file")
    return p
def route(a):
    project_ok(a.project)
    models=config("router/models.yaml")
    local=a.model in models["local"]
    video=a.model in models["video"][a.tier]
    if not (local or video): return {"status":"BLOCKED","code":"UNREGISTERED_MODEL_OR_TIER"}
    cost=ledger.money(a.estimated_usd)
    if video:
        if a.project not in {"bybel-cinema-studio","kinderbybel-studio"} or a.mode!="C" or not a.establishing_shot:
            return {"status":"BLOCKED","code":"VIDEO_MODE_C_ESTABLISHING_ONLY"}
        return {"status":"BLOCKED","code":"PROVIDER_UNVERIFIED_NO_ADAPTER_NO_APPROVED_SPEND"}
    if cost: return {"status":"BLOCKED","code":"NO_APPROVED_SPEND"}
    result={"status":"PLANNED","code":"LOCAL_PLAN_ONLY_NO_EXECUTION"}
    if a.prompt_file:
        if a.project in config("guardrails/rules.yaml")["sensitive_projects"]:
            return {"status":"BLOCKED","code":"SENSITIVE_CACHE_DISABLED"}
        p=Path(a.prompt_file)
        if p.is_symlink() or not p.is_file() or p.stat().st_size>1_048_576:
            return {"status":"BLOCKED","code":"PROMPT_FILE_INVALID"}
        result["cache_key"]=cache.cache_key(p.read_text(encoding="utf-8"),a.seed,a.ref_sha256,approved_non_sensitive=a.approved_non_sensitive_cache)
    return result
def main(argv=None):
    a=parser().parse_args(argv)
    try:
        if a.command=="preflight": r=preflight.run(a.project,a.repo,a.payload,a.episode,a.approved_rights_script_sha256)
        elif a.command=="postflight": r=postflight.run(a.payload)
        elif a.command=="eval":
            r=runner.run(a.project,a.repo,a.evidence); write_private(a.output,r)
        elif a.command=="route": r=route(a)
        elif a.command=="trace": r=trace(a.file,a.project,a.event,a.status)
        elif a.command=="report":
            render(a.output,ledger.totals(a.ledger),read_json(a.eval_report) if a.eval_report else None); r={"status":"PASS","code":"LOCAL_HTML_WRITTEN"}
        elif a.command=="spend":
            if a.import_source:
                if not a.project or not a.import_json: raise ValueError
                ledger.import_usage(a.ledger,a.import_source,a.project,read_json(a.import_json))
            elif a.import_json or a.project: raise ValueError
            r={"status":"PASS","totals":ledger.totals(a.ledger)}
        elif a.command=="product-audit": r=product_audit.run(a.url,synthetic_only=a.synthetic_only,local_sandbox_approved=a.local_sandbox_approved,axe_file=a.axe_file)
        else: r=security_audit.check(a.repo,authorised_target=a.authorised_target)
        print(json.dumps(r,indent=2,sort_keys=True))
        # WARN is a review hold for this harness. No release may infer PASS.
        return 0 if r["status"] in {"PASS","PLANNED"} else (2 if r["status"]=="WARN" else 1)
    except Exception:
        print('{"status":"FAIL","code":"INVALID_INPUT_OR_LOCAL_EXECUTION_ERROR"}')
        return 1
if __name__=="__main__": sys.exit(main())

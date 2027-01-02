"""Produce a static, metadata-only HTML report; never pass raw eval data."""
from html import escape
from common import project_ok
import os
def render(path, totals, evaluation=None):
    rows=[]
    for item in totals:
        project_ok(item["project"])
        rows.append("<tr><td>"+escape(item["project"])+"</td><td>"+escape(str(int(item["records"])))+"</td><td>"+escape(str(item["usd"]))+"</td></tr>")
    ev="<p>Not supplied.</p>"
    if evaluation and isinstance(evaluation,dict) and evaluation.get("status") in {"PASS","WARN","FAIL"}:
        ev="<p>"+escape(evaluation["status"])+"</p>"
    html="<!doctype html><html lang='en'><meta charset='utf-8'><title>Local AI Ops report</title><h1>Spend report</h1><table><thead><tr><th>Project</th><th>Records</th><th>Reserved/imported USD</th></tr></thead><tbody>"+"".join(rows)+"</tbody></table><h2>Evaluation status</h2>"+ev+"<p>Offline metadata only; reservations are not provider receipts.</p></html>"
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,"O_NOFOLLOW",0),0o600)
    with os.fdopen(fd,"w",encoding="utf-8") as f: f.write(html)

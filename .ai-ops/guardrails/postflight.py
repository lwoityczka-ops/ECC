"""Screen exact candidate outputs before external use; never echo matches."""
from common import report, summarize
from guardrails.preflight import payload_check
def run(payload):
    row=payload_check(payload)
    if row["status"]=="WARN":
        row=report("pii","FAIL","OUTPUT_REQUIRED")
    return summarize([row,report("release","WARN","HUMAN_REVIEW_REQUIRED")])

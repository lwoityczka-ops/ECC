from common import config,project_ok,summarize
from evals.gates.deterministic import run as deterministic
from evals.gates.threat_model_check import check as threat_check
from pathlib import Path
def run(project,repo,evidence=None):
    project_ok(project); repo=Path(repo).resolve()
    rows=deterministic(project,repo,evidence)
    if project in config("guardrails/rules.yaml")["sensitive_projects"]: rows.append(threat_check(repo))
    return summarize(rows)

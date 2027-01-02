"""Do not run arbitrary repo scripts: use sanitized independent evidence artifacts."""
from common import report,read_json
from guardrails.preflight import gitleaks_check
from pathlib import Path
GATES=("lighthouse","motion-audit","character-likeness","afrikaans-lint","skill-ci","privacy-regression","revit-ci")
APPLICABLE={
 "website-studio":{"lighthouse","motion-audit","privacy-regression"},
 "bybel-cinema-studio":{"character-likeness","afrikaans-lint","motion-audit","privacy-regression"},
 "kinderbybel-studio":{"character-likeness","afrikaans-lint","motion-audit","privacy-regression"},
 "archi-studio":{"revit-ci","privacy-regression"},
}
def run(project,repo,evidence=None):
    rows=[gitleaks_check(repo)]
    data={}
    if evidence:
        try:
            data=read_json(evidence)
            if not isinstance(data,dict) or not set(data)<=set(GATES) or any(v not in ("PASS","WARN","FAIL") for v in data.values()): raise ValueError
        except (OSError,TypeError,ValueError):
            return rows+[report("evidence","FAIL","INVALID_EVIDENCE")]
    relevant=APPLICABLE.get(project,{"skill-ci","privacy-regression"})
    for gate in GATES:
        if gate not in relevant:
            continue  # omitted, no assurance credit for non-applicable gates
        elif gate not in data:
            rows.append(report(gate,"WARN","INDEPENDENT_EVIDENCE_REQUIRED"))
        else:
            rows.append(report(gate,data[gate],"SUPPLIED_STATUS_NOT_INDEPENDENTLY_VERIFIED"))
    return rows

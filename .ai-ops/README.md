# ECC AI Ops harness — local-first
No dependency installation, model API calls, proxy startup, or external trace
submission is performed. Configuration uses JSON-compatible YAML except the
documentary rubrics and LiteLLM template. Python 3.11+ standard library.
The USD 5/run and USD 15/episode figures are ceilings, not authority. The
effective default spend is USD 0; video names are unverified owner-supplied
identifiers saved for review. Paid video routing is restricted to Mode C
establishing shots and all paid routing is disabled until reviewed adapters,
price evidence, and independent approval exist.

```sh
python3 .ai-ops/cli.py --help
python3 -m unittest discover -s .ai-ops/tests -v
python3 .ai-ops/cli.py route --project website-studio --model local-text --tier draft
python3 .ai-ops/cli.py preflight --project website-studio --repo /local/repo --payload /local/synthetic-review.txt
python3 .ai-ops/cli.py eval --project website-studio --repo /local/repo --output /local/unique-eval-report.json
```

Preflight blocks missing MCP policy (wildcard deny, approval required),
missing/failed trusted Gitleaks scans, PII pattern matches, missing threat model
for sensitive apps, and incomplete child safety/rights evidence. The rights
script must be independently reviewed and its digest supplied explicitly alongside
reviewed gate evidence. The harness checks identity and metadata only; it NEVER
executes target rights scripts. The reusable CI gate deliberately does not accept
a child review digest or episode evidence, so it holds child projects for a
separate trusted review. A metadata flag is not proof of actual consent or rights clearance.
Do not pass real CVs, transcripts or child content. No raw PII is logged.
PII patterns are screening only; false positives/negatives are possible.
The host must actually enforce MCP policy: JSON fields alone do not sandbox MCP.
No security exploitation is implemented. Use only local synthetic targets.

Eval wraps independent evidence status plus actual Gitleaks and threat model
structure checks. Missing applicable checks are WARN; non-applicable checks
are omitted and earn no coverage credit.
Lighthouse, motion, likeness, Afrikaans lint, skill, Revit, and privacy gates
require independently produced evidence; the harness never executes untrusted
project scripts. CLI returns 0 for PASS or dry-run PLANNED, 1 for FAIL/BLOCKED,
2 for WARN (manual review needed). WARN never means release approved.

The ledger uses SQLite and integer micro-USD amounts with transactional
reservations, idempotent IDs, run and episode ceilings, and a global approved
cap. Programmatic paid reservations require explicitly verified approval and
cap; this code does not verify an approver's identity or actually make calls.
Historical ccusage/codeburn exports require review and local normalization to
aggregate-only `{"rows":[{"id":"opaque-id","usd":"0.17","units":3}]}`.
CLI import is idempotent; it does not fund any request.
No raw prompt is persisted. Cache keys are SHA-256 for reviewed non-sensitive
prompts with integer seed and reference hash list. The CLI disables caching
for sensitive projects. Avoid weak/guessable prompt data; a digest is not
an anonymization mechanism. Do not commit traces, ledger or memory.

Product audit is optional, local loopback synthetic fixture only, and requires
`--synthetic-only --local-sandbox-approved`. These flags do not create a sandbox;
a separately reviewed OS/network-isolated disposable environment is mandatory,
and real environments must never be tested with this stub. It counts
control review candidates without clicking/submitting or traversing remote
pages. Browser, axe, screenshots and human interaction verification require
reviewed local tooling; do not infer zero dead controls from heuristics.
Playwright/Browser Use/Harness/Obscura are review-only alternatives.
Browser router never retries 403/auth/CAPTCHA/rate limit through another client.

## Ops team references (disabled)
- claude-mem: local private redacted memory only, under .ai-ops-memory/;
  store only non-personal, allowlisted metadata; no remote sync.
- caveman: optional token compression for boilerplate only, never legal,
  child-safety or career advice or consent records.
- claude-code-router: approved config template concept; credentials in
  environment variables, no installation, API call or daemon startup.
- Langfuse: optional later hook, environment flag plus independent
  privacy/telemetry review. No hook sends data now; JSONL traces use strict
  event/enum allowlists rather than raw message logging.
- LiteLLM configuration is illustrative and disabled; verify actual provider
  names, version, licence, dependency lock, telemetry and spend control.
- All external tools and downloads require a PR with provenance/licence,
  integrity, security, privacy, permission and cost review.

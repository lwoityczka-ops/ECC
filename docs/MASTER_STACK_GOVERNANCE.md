# Master stack governance — adoption checklist

Apply this policy to future work in the explicitly named account inventory. Maintain the AI Learning Loop and Spec Kit lifecycle. Work on an isolated branch, review changes before any merge, preserve application source unless the owner separately authorises changes, and use normal commits (no force push). No repository setting changes.

## Mandatory stages
1. Establish repository, branch, objective, constraints, data classification, and owner approval. Read existing AGENTS and preserve prior instructions.
2. Run privacy-security lifecycle hooks and validate deny-all MCP metadata. Custom fields are not runtime enforcement; clients remain disabled. New MCP servers require a reviewed PR and explicit owner approval. Run Gitleaks with redaction; missing scanner, inadequate history, unresolved findings, or missing sensitive threat model blocks release.
3. Use compliance-gate before publication and independent human consent/privacy, liability, and rights checks. Do not log CVs, transcripts, child data, credentials, or source-device contents. Sensitive projects use local synthetic test fixtures; no external telemetry by default.
4. Use AI Ops preflight, eval, postflight and spend ledger; $5/run and $15/episode are configured ceilings only. The effective authorised spend is **R0 / USD 0** until an owner-approved paid run. Do not start an external proxy or model automatically. Use approved local tooling first. Missing gates hold release.
5. Domain-specific skills: choose motion-stack-router and design-reference gates for visual work; use brand-growth with verified consent, no child-targeted advertising, no deceptive endorsement, no automatic publication; use product-audit with a synthetic loopback URL and manually verify interaction; use security-audit-agent only with a written, approved scope and explicit authorised target. Never bypass an access denial or run unauthorised security tools.
6. Independent review by a different agent/person; verify test outputs rather than claims. Commit exact reviewed files, record sanitized evidence, and stop at approval gates. No automatic merges, settings changes, third-party installations, paid calls, publishing, or exploitation.

External capability names are candidates, not installation/availability endorsements. Validate licences, provenance, dependency integrity, telemetry, permissions, costs, hardware, recovery and security with explicit owner approval before use.

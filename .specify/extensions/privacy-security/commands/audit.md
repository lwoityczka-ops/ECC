---
description: "Run privacy and security governance checks"
---

# Privacy and security audit

Determine the current feature specification and plan paths from the active project context. Never guess paths or print sensitive file contents. Run the applicable checks from the repository root:

- After specification: `bash .specify/extensions/privacy-security/hooks/after_specify.sh "$SPEC_PATH"`
- After planning: `bash .specify/extensions/privacy-security/hooks/after_plan.sh "$PLAN_PATH"`
- Before implementation: `bash .specify/extensions/privacy-security/hooks/before_implement.sh`

For a manual full audit, run all three checks. For a lifecycle invocation, run the corresponding check; if the phase is ambiguous, request clarification and do not proceed. Missing required paths or failed checks block progression. Telemetry warnings require explicit review. Report only sanitized outcomes. Never bypass a failed check or treat custom MCP metadata as runtime enforcement.

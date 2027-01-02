---
name: privacy-security
description: Enforces PII detection, secret scanning, and MCP approval gates in Spec Kit workflows.
---

# Privacy & Security Skill

## When to use
Load this skill whenever a spec, plan, or implementation touches user data, external API endpoints, MCP server configuration, or CI/CD credentials.

## Hard rules
1. Never commit secrets. Run a reviewed Gitleaks scanner with `--redact=100` and suppress raw output; do not log findings or secrets. Block when scanner coverage is missing.
2. .mcp.json must contain an explicit `"deny": ["*"]` and `"approvalRequired": true`. Adding a new MCP server requires manual approval via a PR comment.
3. Any spec referencing telemetry, analytics, or phone-home must include a "Data Flow" section explaining what leaves the machine.
4. Run after_specify.sh after the specify phase, after_plan.sh after the plan phase, and before_implement.sh before implementation begins.
5. Custom MCP metadata is policy, not enforcement: keep clients disabled until independently reviewed approval controls exist. Missing or symlinked MCP config blocks implementation.

# Team 10 — connector governance

Candidate connectors only: official GitHub, optional official Notion, n8n-MCP, optional Zapier only when n8n is not used. Slack is out of scope.

Preserve all existing .mcp.json entries and require deny ["*"] and approvalRequired true. No new server entries or activation before separate owner-approved PR with canonical source, immutable pin, license, security scan evidence, least-privilege data scope, credential storage, retention and revocation plan. No secrets in Git.

Default to read-only. Explicit approval is required for write actions. n8n and Zapier must not automatically publish child, career or compliance content. Do not transfer raw career transcripts or child data. No paid calls without ledger authorization. No automatic merges or settings changes.

Configuration flags are policy metadata, not proof that every MCP client enforces them. Verify actual client behavior with synthetic denied requests before activation. Fail closed if enforcement cannot be demonstrated.

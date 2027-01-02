# Curated agent stack intake — Teams 3–11

Status: implementation in progress; no third-party activation authorized by this document.

- Allow only owner-listed candidates. Resolve canonical upstream, full immutable revision, license, dependency lock and artifact digest before intake.
- Review source and dependencies without executing candidate code. Scan in a disposable environment with no credentials, no private data, and network denied. Use reviewed pinned SkillSpector static analysis with semantic provider disabled and offline vulnerability data; incomplete scans block intake. Record sanitized evidence, independent reviewer and approval PR. A low risk score alone is insufficient.
- No paid API, video, image or ads calls without ECC ledger authorization; default additional budget R0.
- Preserve existing MCP entries, deny ["*"] and approvalRequired true. Connector activation requires separate PR approval and data scope.
- No child-targeted advertising, dark patterns, PII leakage, raw career transcripts or child data in persistent memory. No auto-publishing.
- Preserve Spec Kit and sdd-parallel isolation; no automatic merge or repository settings changes.
- Bybel Cinema local development remains ACTIVE; public distribution remains HOLD. Verify Brothers Good and Bad vertical slice before completion.

Upstream reference: https://github.com/NVIDIA/SkillSpector (Apache-2.0; exact revision and dependency review outstanding). This reference is documentation only, not installation or scan evidence.

---
name: threat-model
description: Model trust boundaries, data flows, abuse risks and verified mitigations before implementing or releasing sensitive projects.
---
# Threat model gate
1. Define assets, actors, trust boundaries and authorised environment. Create a data-flow diagram showing collection, storage, processing, retention/deletion, external transfers and admin access. Mark unconfirmed facts as UNKNOWN.
2. Identify spoofing, tampering, repudiation, information disclosure, denial of service and elevation-of-privilege risks; also consider coercion, child safety, consent, model hallucination, prompt injection, payment abuse and supply-chain risks as applicable.
3. Assign stable risk ID, consequence, likelihood, severity, control, owner, evidence and residual risk. Do not claim mitigations are implemented unless tested. Use synthetic fixtures only; never print client/child data, CVs, transcripts or credentials.
4. Confirm least privilege, deny-all MCP metadata plus runtime enforcement, redacted logs, rights and consent reviews, and R0 spend before release. Preserve explicit local-only scope in docs/SECURITY_SCOPE.md; a template is not authorisation.
5. Write docs/THREAT_MODEL.md with trust boundaries, data flows, mitigations, gaps, validation and release hold. Independent reviewer checks evidence; owner approves acceptance, never the implementer. Missing threat model or unapproved critical residual risk blocks implementation/release.

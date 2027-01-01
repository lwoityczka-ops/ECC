# Privacy and security incident response

Applies to projects adopting the ECC privacy-security extension. This is an operational guide, not a replacement for applicable law or organizational incident procedures.

## 1. Stop and contain
- Stop affected automation, deployment and data transfers. Do not bypass failing security checks.
- Notify the repository owner or authorized incident lead through an approved private channel.
- Treat exposed credentials as compromised. Have the authorized owner revoke or rotate them at the issuer; deleting a file is not sufficient.
- Restrict affected access and isolate affected systems with authorized approval. Do not change repository settings or rewrite history without explicit authorization.

## 2. Assess and preserve evidence
- Record UTC timestamps, affected repositories, commit and run identifiers, exposure categories and actions taken.
- Do not copy credential values, personal data, raw matching lines or unredacted logs into tickets, chats or reports.
- Preserve necessary evidence in approved restricted storage. Review access and audit records for potential misuse.
- Refer potential personal-data incidents to the responsible privacy officer or legal adviser promptly. They determine applicable notification duties, including POPIA where relevant.

## 3. Remediate and verify
- Remove the exposure from active files and configuration; use approved secret storage.
- Check downstream integrations, credential permissions and dependent deployments.
- Run secret scanning and relevant synthetic regression tests. Investigate failures without weakening controls.
- History remediation, if necessary, requires separate authorization and a coordinated recovery plan.

## 4. Recovery gate
Resume only after the authorized owner confirms containment, credential remediation, access review, required notifications and successful applicable verification. Document residual risks and approval. Never claim a scan passed if it is queued, skipped or unavailable.

## 5. Synthetic drill
Use a disposable test directory and fictitious markers only. Run:
```bash
bash .specify/extensions/privacy-security/tests/test_hooks.sh
```
Verify that blocked cases fail, clean cases pass and sensitive markers are absent from output. Simulate notification and recovery approval without contacting real recipients or modifying live credentials.

## 6. Sanitized incident record
- Incident ID / UTC time:
- Repository / commit / run:
- Exposure category (no values):
- Containment and authorized owner:
- Verification evidence:
- Privacy/legal escalation decision:
- Recovery approval and residual risks:
- Follow-up actions and due dates:

Retain records only under the applicable approved retention policy. Do not store sensitive evidence in this repository.

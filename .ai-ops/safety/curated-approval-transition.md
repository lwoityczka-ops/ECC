# Curated candidate approval transitions

The inactive registry remains an immutable inventory baseline for this review phase. This document does not authorize activation or modify runtime permissions.

| Transition | Required evidence |
|---|---|
| pending_review to assessed | Canonical upstream, immutable revision, license compatibility, dependency inventory, integrity digest, data and network scope, cost forecast |
| assessed to isolated_test_approved | Independent source and security review, documented limitations, owner approval for the exact revision and isolated test scope |
| isolated_test_approved to verified | Reproducible synthetic tests, sanitized results, no production credentials or personal data, no unexpected network or spending |
| verified to activation_approved | Independent QA, reviewed PR, explicit owner authorization for exact revision, permissions and cost ceiling |
| activation_approved to active | Separately authorized deployment, runtime deny-by-default verification, rollback evidence |
| any state to suspended | Security incident, revision change, evidence invalidation, unexpected cost or permission drift |

No implementer approves their own work. A scan result, candidate registration, or generic instruction to continue does not grant third-party installation or activation. Keep R0 additional expenditure and existing MCP deny-all metadata until separately approved runtime controls exist. Do not merge or alter repository settings without owner authorization.

Record each transition in a separate reviewed evidence record referencing the candidate identity and revision, reviewer, owner decision, scope, test results and rollback procedure. Never store secrets, raw career transcripts or child data. Re-review changed revisions. Public release remains a separate decision.

This policy is documentation only; transition validation and runtime enforcement are not implemented by this file.

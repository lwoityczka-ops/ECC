# Candidate verification evidence

Date 2027-01-01. ECC baseline e78d4e3d1b420e4969410c74d6da84c9f08b6d18. Upstream Graphisoft public release metadata fetched read-only via GitHub; 16 stable rows; highest observed release 30.3000. The nine per-major maxima all match the reviewed baseline; no binary or SDK material fetched.

- Spec Kit 1.5.1 resolved local feature plan/task scaffolding; existing ECC hooks after_specify, after_plan, before_implement all returned success. No changes to MCP configuration or privacy hooks.
- RED: tests failed before module creation. GREEN: Node 24.24.0 standard-library test runner 4/4 tests, 100% lines/functions and 98.21% branches. Independent reviewer repeated test and hook results; PASS candidate only, no critical or important code issues.
- Existing ECC workflow-security validator: 1 candidate workflow, passed. Bundled workflow auditor: no workflow-specific findings; sparse checkout lacks unrelated repository governance files, so its non-workflow findings are not evidence of repository-wide gaps.
- Workflow source inspection: manual dispatch only, false job guard, read-only content, pinned checkout with no credential persistence. Existing ECC triggers do not include feature/aec-devkit-watch on push. No hosted runs dispatched or SDK downloads/installs; R0.
- Limits: sparse checkout, no full ECC regression, no Node 18 verification, no hosted workflow verification, no full upstream licence legal review or native CAD runtime verification. Unknown fields ignored; skipped draft/pre-release tag not validated; JSON parser uses last duplicate key. No authentication of metadata. No active polling, CI release or automatic baseline update.
- Never merge or enable the workflow without owner approval; actual native compatibility and third-party installation remain gated.

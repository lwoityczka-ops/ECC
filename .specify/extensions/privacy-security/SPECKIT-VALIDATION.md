# Spec Kit runtime acceptance

Status: pending runtime execution. The manifests were aligned with the upstream v1.5.1 author guides; this is not proof of installation or enforcement.

Use an isolated disposable project and an independently reviewed, pinned official Spec Kit v1.5.1 installation. Do not install into a production project or change repository settings. No paid services or live credentials.

1. Record `specify --version` and CLI help for extension and preset commands.
2. Initialize a disposable project with the intended agent integration. Install the extension and preset from separate reviewed local source copies using the documented `--dev` commands.
3. Run `specify extension list`, `specify extension info privacy-security`, `specify preset list`, `specify preset info security-governance`, and `specify preset resolve spec-template`. Verify the checklist appears without removing core template content.
4. Inspect generated agent commands and lifecycle hooks. Invoke each phase with explicit synthetic paths; verify clean inputs pass, blocked inputs stop progression, and telemetry warnings require review. Verify no sensitive marker appears in output.
5. Test missing paths, ambiguous phase, malformed MCP JSON, and an attempted bypass. Agent-mediated hooks are not a hard runtime security boundary; separately verify CI and actual MCP client authorization controls.
6. Run `bash .specify/extensions/privacy-security/tests/test_hooks.sh` against the reviewed source copy. Record sanitized results and exact versions. Remove disposable fixtures after testing.

Acceptance requires actual successful installation, composition, invocation and negative tests. If tooling or network access is unavailable, record BLOCKED rather than PASS. Do not claim compatibility for untested versions or integrations.

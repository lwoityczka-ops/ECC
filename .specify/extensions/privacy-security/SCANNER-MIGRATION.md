# Secret scanner migration

## Verified upstream evidence
- [Gitleaks Action v2 README at reviewed commit](https://github.com/gitleaks/gitleaks-action/blob/ff98106e4c7b2bc287b24eaf42907196329070c7/README.md): commercial license; organization accounts require a license key, personal accounts do not. Free key/trial availability is described but ongoing eligibility is unverified. License validation transmits repository name, owner and license key to a third party according to upstream.
- [Standalone Gitleaks v8.24.3 MIT license](https://github.com/gitleaks/gitleaks/blob/v8.24.3/LICENSE) and [CLI documentation](https://github.com/gitleaks/gitleaks/blob/v8.24.3/README.md): candidate for license-free scanning; version is a reviewed documentation reference, not a production version recommendation.

## Migration gates
1. Confirm account type and current license obligations without reading or transmitting credentials.
2. Select a maintained scanner release after vulnerability review. Verify official release integrity and pin immutable artifact identity. No unverified downloads or paid services.
3. Test in isolation using synthetic clean and leaking Git histories. Require redacted output, nonzero exit for findings and operational errors, and full-history coverage equivalent to the existing workflow. Compare PR behavior and document loss of comment integration if applicable.
4. Verify runner costs and permissions. No external license validation or upload of scan findings in the replacement.
5. Pilot on ECC only after review; retain existing scan until replacement passes. Roll out incrementally with rollback and verification evidence.

Status: licensing documentation reviewed; replacement not installed or executed. No account registration, license purchase or new data transfer authorized.

## Candidate artifact review
Official package listing https://github.com/gitleaks/gitleaks/pkgs/container/gitleaks/versions identifies v8.30.1 as latest tagged image, digest `sha256:c00b6bd0aeb3071cbcb79009cb16a60dd9e0a7c60e2be9ab65d25e6bc8abbb7f`. Candidate reference: `ghcr.io/gitleaks/gitleaks@sha256:c00b6bd0aeb3071cbcb79009cb16a60dd9e0a7c60e2be9ab65d25e6bc8abbb7f`. Upstream SECURITY.md supports latest only; upstream README states future releases are security patches only and maintainer focus has shifted to Betterleaks. Evaluate successor separately before long-term adoption. Digest identification is not a vulnerability audit or proof of provenance. Image pull, platform verification, advisory review and synthetic execution remain pending. Do not deploy until these gates pass.

## Runtime compatibility escalation
Upstream https://github.com/gitleaks/gitleaks-action README warns that v2 uses Node 20 and documents its removal from hosted runners in September 2026. Treat this as an urgent compatibility risk, not proof that a particular historical run failed. Existing successful run evidence remains historical. Recheck current runs before relying on coverage. Official https://gitleaks.io/ advertises free organization keys; no purchase is established as necessary. Standalone scanning remains preferable for avoiding external license validation. Betterleaks adds configurable validation; any evaluation must disable network-based credential validation and use synthetic fixtures only. No production migration or new external transfer performed.

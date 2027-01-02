# SkillSpector preliminary assessment

Date: 2027-01-02
Team: 11
State: pending_review; activation denied.

Sources: https://github.com/NVIDIA/SkillSpector and https://github.com/NVIDIA/SkillSpector/blob/main/pyproject.toml (mutable upstream documentation, not pinned evidence).

Observed Apache-2.0 project license; Python metadata >=3.12,<3.16; upstream recommends 3.12 or 3.13 for native wheel availability. Static analysis supports no-LLM mode and structured reports. OSV dependency lookups may communicate externally even in static mode. Native extensions and transitive dependencies require separate review.

Proposed test scope: disposable offline worker, synthetic inputs, read-only candidate mount, no credentials, no MCP extra, no semantic provider, no network, R0 additional spending. Missing vulnerability data or incomplete inspection must not be treated as clearance.

Outstanding: immutable revision, artifact digest, full dependency and license inventory, source inspection, independent review, explicit owner test approval, runtime evidence. No installation or execution performed. No activation or release authorization.

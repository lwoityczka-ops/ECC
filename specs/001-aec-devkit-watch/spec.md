# Feature Specification: Archicad DevKit version watch
**Feature branch**: feature/aec-devkit-watch
**Date**: 2027-01-01
**Input**: AEC-INT-001 approved offline version tracking layer.

## User scenarios and independent tests
- P1: Given a local JSON release metadata snapshot, report the maximum stable numeric release per major compared with an explicitly reviewed baseline. Compare version numbers rather than publication dates. Test older, newer, unchanged, missing, duplicate and newly observed major releases.
- P1: Reject malformed input with a generic diagnostic; never output arbitrary upstream fields. Limit input bytes and record count. Test wrong types, malformed tags, oversized inputs and unknown fields.
- P2: Prepare a dormant manually dispatched workflow stub; no scheduled runs, release downloads, SDK installs, automatic baseline updates or repository mutations.

## Requirements
- FR-001 Compare stable release major and build numerically; skip drafts and prereleases.
- FR-002 Report newly observed major, newer, unchanged, older or not observed; never infer application compatibility from a release tag.
- FR-003 Only output validated numeric release tags and fixed status strings; no URLs or arbitrary metadata in generated results.
- FR-004 Offline standard library Node CLI; fail closed on invalid input, bounded input, no network and no third-party additions.
- FR-005 Workflow stub remains disabled; any activation or downloads require a separate owner decision. No automatic changes.
- FR-006 Original source is GRAPHISOFT/archicad-api-devkit public release metadata; no SDK material redistributed.

## Success criteria
Fixture-driven unit and CLI integration tests pass with at least 80% coverage of new code. Existing ECC privacy gates pass. Independent review prior to isolated candidate commit. Actual workflow run and desktop compatibility remain unverified.

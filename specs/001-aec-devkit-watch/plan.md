# Implementation plan: Archicad DevKit version watch
**Feature branch**: feature/aec-devkit-watch
**Date**: 2027-01-01
**Spec**: spec.md

## Approach
Use a pure function for release metadata and baseline comparison plus bounded standard-input CLI. Node standard library, no new dependencies. Keep baseline manual and immutable during execution.

## Baseline and compatibility
The 2027-01-01 official public releases API response contained 16 releases, highest stable major/build 30.3000. Compare each observed major from 22 through 30; historical availability is not a supported-version claim. Source: https://github.com/GRAPHISOFT/archicad-api-devkit/releases and https://archicadapi.graphisoft.com/api-reference. Development Kit contents are governed by Graphisoft's own software licence, not the ECC MIT licence. Track metadata only; do not download, redistribute, install or compile native SDKs. Native interface/binary compatibility is not guaranteed across major releases.

## Constitution check
R0, existing Spec Kit privacy hooks, isolated branch, independent review, no automatic merges, no MCP configuration changes. No scheduled cloud work. Workflow is dormant even if manually dispatched.

## Files
- config/aec/archicad-devkit-baseline.json
- scripts/ci/archicad-devkit-watch.js
- tests/ci/archicad-devkit-watch.test.js
- .github/workflows/archicad-devkit-watch.yml (disabled job)
- this specification, tasks, evidence and operator instructions.

## Deferred
Live network poll, workflow activation, baseline updates and SDK compatibility require separate review. No release publishing or desktop testing.

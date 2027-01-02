# Implementation plan: inactive AEC routing registry
## Summary
Two documentation-only route records at the user-proposed locations plus a programme status and validation handoff. Do not create a server, add an MCP registration, alter the deny list or activate workflows.
## Technical context
Populate the existing programme's Spec Kit spec/plan/tasks using exact previously reviewed Spec Kit templates retrieved from OmniBridge candidate. Previous temporary tool environments no longer exist after reset; no additional install. Use the ECC existing governance hooks unchanged and the Python standard library. No app or hook code changed.
## Constitution check
AI Learning Loop V1.0, R0, isolated branch, independent review, existing ECC MCP deny and owner approval rules. Public upstream reference links only; no inbound/external data processing. No installation or executable instructions.
## Project structure
.mcp/servers/archicad/README.md, .mcp/servers/aec/README.md, tests/ci/test_aec_routing_registry.py, this specification and evidence. Base is the existing dormant DevKit feature commit to retain that work without merging.
## Complexity tracking
No duplicate MCP service or skill. Canonical references in skills and ArchiStudio; existing BIM/rendering/QA features stay untouched. Native acceptance requires separately approved licensed host and tooling.

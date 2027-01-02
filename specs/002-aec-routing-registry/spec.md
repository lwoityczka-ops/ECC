# Feature specification: inactive AEC routing registry
**Date**: 2027-01-02
**Branch**: feature/aec-integration-registry
**Base**: 8d676841d8f344e6d352f548e18edc9a955cecd5

## User scenarios and testing
- P1: An operator looking for Archicad MCP or a unified AEC bridge finds pinned canonical candidates, not a second runtime server.
- P1: The registry explicitly describes offline verification, owner approval, native operation status, and safe handling of unsupported capabilities.
- P2: A developer can identify each approved programme layer, candidate evidence, existing BIM/rendering work and outstanding independent acceptance.

## Requirements
- FR-001: Add only Markdown route records under .mcp/servers/archicad and .mcp/servers/aec. No executable or configuration inside either directory. Do not change .mcp.json, existing governance hooks or workflows.
- FR-002: Reference exact verified candidate commits; reuse existing skills and application code. No automatic runtime setup, native operation, installation or merge.
- FR-003: Continue the owner-approved Spec Kit and AI Learning Loop. R0 additional expenditure, independent review and auditable candidate evidence.
- FR-004: Clearly separate synthetic and static checks from native application, build, signing, BIM, GPU and production validation.

## Success criteria
Both registry routes are text-only, pass local policy and static tests, and have been independently reviewed. Existing tracked content unchanged; no runtime changes or release.

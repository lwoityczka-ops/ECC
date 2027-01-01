#!/usr/bin/env bash
set -euo pipefail
echo "[privacy-security] Verifying .mcp.json has an explicit deny list..."
if [ -f ".mcp.json" ]; then
  if ! grep -q '"deny"' ".mcp.json" 2>/dev/null; then
    echo "BLOCKED: .mcp.json exists but has no explicit deny array. Add one before implementing."
    exit 1
  fi
fi
echo "[privacy-security] MCP deny check passed."

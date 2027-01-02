#!/usr/bin/env bash
set -euo pipefail
echo "[privacy-security] Verifying MCP governance configuration..."
if [ ! -f ".mcp.json" ] || [ -L ".mcp.json" ]; then
  echo "BLOCKED: A regular .mcp.json with deny-all and approval is required."
  exit 1
fi
if [ -f ".mcp.json" ]; then
  if ! command -v python3 >/dev/null 2>&1; then
    echo "BLOCKED: Python 3 is required to validate MCP JSON."
    exit 1
  fi
  python3 - <<'PY'
import json
import sys

def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key")
        result[key] = value
    return result

try:
    with open(".mcp.json", encoding="utf-8") as source:
        config = json.load(source, object_pairs_hook=unique_pairs)
    if not isinstance(config, dict):
        raise ValueError("invalid root")
    if not isinstance(config.get("mcpServers"), dict):
        raise ValueError("invalid server map")
    deny = config.get("deny")
    if not isinstance(deny, list) or '*' not in deny or not all(isinstance(item, str) and item.strip() for item in deny):
        raise ValueError("invalid deny list")
    if config.get("approvalRequired") is not True:
        raise ValueError("approval required")
except (OSError, ValueError, RecursionError):
    print("BLOCKED: Invalid MCP governance configuration. Check JSON, server map, deny array containing * and approvalRequired=true.")
    sys.exit(1)
PY
fi
echo "[privacy-security] MCP governance check passed."

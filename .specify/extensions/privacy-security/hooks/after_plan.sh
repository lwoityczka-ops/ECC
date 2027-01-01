#!/usr/bin/env bash
set -euo pipefail
echo "[privacy-security] Checking plan for external data flows..."
if grep -rEIn '(anthropic\.com|telemetry|analytics|sentry|datadog|statsig|growthbook)' "$1" 2>/dev/null; then
  echo "WARNING: Plan references external telemetry endpoints. Confirm they are intentional."
fi
exit 0

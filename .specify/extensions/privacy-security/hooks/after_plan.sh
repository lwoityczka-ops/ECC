#!/usr/bin/env bash
set -euo pipefail
echo "[privacy-security] Checking plan for external data flows..."
if [ "$#" -ne 1 ] || [ ! -e "$1" ] || [ ! -r "$1" ]; then
  echo "BLOCKED: A readable plan path is required."
  exit 1
fi
status=0
grep -rEI '(anthropic\.com|telemetry|analytics|sentry|datadog|statsig|growthbook)' -- "$1" >/dev/null 2>&1 || status=$?
case "$status" in
  0) echo "WARNING: Plan references external telemetry endpoints. Confirm they are intentional." ;;
  1) echo "[privacy-security] No configured telemetry patterns detected." ;;
  *) echo "BLOCKED: Plan scan could not complete."; exit 1 ;;
esac
exit 0

#!/usr/bin/env bash
set -euo pipefail
echo "[privacy-security] Scanning spec for PII patterns..."
if grep -rEIn '(email|phone|ssn|passport|credit.?card|api[_-]?key|secret|token)' "$1" 2>/dev/null; then
  echo "BLOCKED: PII or secret pattern found in spec. Redact before continuing."
  exit 1
fi
echo "[privacy-security] No PII patterns detected."

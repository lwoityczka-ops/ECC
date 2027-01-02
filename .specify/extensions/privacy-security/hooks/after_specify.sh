#!/usr/bin/env bash
set -euo pipefail
echo "[privacy-security] Scanning spec for PII patterns..."
if [ "$#" -ne 1 ] || [ ! -e "$1" ] || [ ! -r "$1" ]; then
  echo "BLOCKED: A readable spec path is required."
  exit 1
fi
status=0
grep -rEI '(email|phone|ssn|passport|credit.?card|api[_-]?key|secret|token|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}|(\+27|0)[1-9][0-9[:space:]-]{8,12}|[0-9]{13,19})' -- "$1" >/dev/null 2>&1 || status=$?
case "$status" in
  0) echo "BLOCKED: PII or secret pattern found in spec. Redact before continuing."; exit 1 ;;
  1) echo "[privacy-security] No PII patterns detected." ;;
  *) echo "BLOCKED: Spec scan could not complete."; exit 1 ;;
esac

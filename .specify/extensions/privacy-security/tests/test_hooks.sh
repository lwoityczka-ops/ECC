#!/usr/bin/env bash
set -euo pipefail
hooks="$(cd "$(dirname "${BASH_SOURCE[0]}")/../hooks" && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
check() {
  local expected="$1" name="$2" actual=0
  shift 2
  "$@" >output.log 2>&1 || actual=$?
  if [ "$actual" -ne "$expected" ]; then
    printf 'FAIL: %s (expected %s, got %s)\n' "$name" "$expected" "$actual"
    exit 1
  fi
  printf 'PASS: %s\n' "$name"
}
printf 'Build a local calculator.\n' > clean.txt
printf 'token SYNTHETIC_TEST_MARKER\n' > synthetic.txt
printf 'telemetry SYNTHETIC_TEST_MARKER\n' > plan.txt
check 0 clean bash "$hooks/after_specify.sh" clean.txt
check 1 synthetic bash "$hooks/after_specify.sh" synthetic.txt
if grep -q SYNTHETIC_TEST_MARKER output.log; then exit 1; fi
check 1 missing-spec bash "$hooks/after_specify.sh" missing.txt
check 0 telemetry-warning bash "$hooks/after_plan.sh" plan.txt
grep -q WARNING output.log
if grep -q SYNTHETIC_TEST_MARKER output.log; then exit 1; fi
check 1 missing-plan bash "$hooks/after_plan.sh" missing.txt
check 1 absent-config bash "$hooks/before_implement.sh"
for fixture in '{"mcpServers":{},"deny":["other"],"approvalRequired":true}' '{"mcpServers":{},"deny":[],"approvalRequired":true}' '{"mcpServers":{},"deny":["*"],"approvalRequired":false}' '{"mcpServers":{},"deny":["*"]}' '{"mcpServers":{},"deny":["*"],"deny":["*"],"approvalRequired":true}' '{broken' '{"mcpServers":[],"deny":["*"],"approvalRequired":true}'; do
  printf '%s\n' "$fixture" > .mcp.json
  check 1 invalid-config bash "$hooks/before_implement.sh"
done
printf '%s\n' '{"mcpServers":{},"deny":["*"],"approvalRequired":true}' > .mcp.json
check 0 valid-config bash "$hooks/before_implement.sh"

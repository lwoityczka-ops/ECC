"""Temporary fail-closed policy until authoritative ECC ledger integration."""
import json
import sys

def check(cost_minor, external):
    return type(cost_minor) is int and cost_minor == 0 and external is False

def main():
    try:
        request = json.load(sys.stdin)
        allowed = check(request["estimated_cost_minor"], request["external"])
    except (ValueError, TypeError, KeyError):
        allowed = False
    print(json.dumps({"local_zero_cost_preflight": allowed, "paid_call_authorized": False, "external_call_authorized": False}))
    return 0 if allowed else 1

if __name__ == "__main__":
    raise SystemExit(main())

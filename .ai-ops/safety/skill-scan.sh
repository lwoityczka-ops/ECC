#!/bin/sh
set -eu
[ "$#" -eq 1 ] || { echo 'Usage: sh skill-scan.sh CANDIDATE_DIRECTORY' >&2; exit 2; }
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
exec python3 -I "$HERE/../evals/gates/security_guidance.py" "$1"

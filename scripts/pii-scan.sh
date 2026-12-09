#!/usr/bin/env bash
# pii-scan.sh - personal-information gate (wrapper for scripts/pii_scan.py).
# Prints file:line and category only, never the matched value. Exit 1 on any finding.
# Usage: scripts/pii-scan.sh [--root DIR] [--history] [--denylist FILE] [--quiet]
set -uo pipefail
exec python3 "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/pii_scan.py" "$@"

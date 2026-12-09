#!/usr/bin/env bash
# secret-scan.sh - wrapper around scripts/secret_scan.py (see its docstring).
# Usage: scripts/secret-scan.sh [--redact]
set -uo pipefail
exec python3 "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/secret_scan.py" "$@"

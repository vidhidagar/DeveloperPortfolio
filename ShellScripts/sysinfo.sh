#!/usr/bin/env bash
set -euo pipefail

echo "=========================================="
echo "Name : Vidhi Dagar | User: $(whoami)"
echo "Date : $(date)"
echo "Dir  : $(pwd)"
echo "=========================================="
echo "Top Processes:"
ps aux | head -n 5

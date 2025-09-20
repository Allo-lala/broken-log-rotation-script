#!/usr/bin/env bash
set -euo pipefail

LOG="sample_logs/app.log"
ROTATED="${LOG}.1"

# If the log exists, rotate it
if [[ -f "$LOG" ]]; then
    cp "$LOG" "$ROTATED"
    chmod --reference="$LOG" "$ROTATED"
    : > "$LOG"        # truncate original
else
    echo "Log file not found: $LOG" >&2
    exit 1
fi
echo "Log rotation completed successfully."
#!/bin/bash

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BOT="$SCRIPT_DIR/telegram_bot.py"
LOG="$SCRIPT_DIR/telegram_bot.log"

echo "$(date) — Keepalive started" >> "$LOG"

while true; do
    echo "$(date) — Starting bot..." >> "$LOG"
    python3 "$BOT" >> "$LOG" 2>&1
    EXIT_CODE=$?
    echo "$(date) — Bot exited (code $EXIT_CODE). Restarting in 10s..." >> "$LOG"
    sleep 10
done

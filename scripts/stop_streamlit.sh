#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
PID_FILE="$ROOT_DIR/.streamlit_pid"

if [ -f "$PID_FILE" ]; then
  PID=$(cat "$PID_FILE")
  echo "Stopping Streamlit (PID $PID)..."
  kill "$PID" || true
  rm -f "$PID_FILE"
  echo "Stopped."
else
  echo "No PID file found at $PID_FILE — nothing to stop."
fi

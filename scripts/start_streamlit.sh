#!/usr/bin/env bash
set -euo pipefail

# Start Streamlit in the background and write PID to .streamlit_pid
ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
PYTHON=${PYTHON:-/usr/local/bin/python3}
PORT=${PORT:-8502}
LOG="$ROOT_DIR/streamlit.log"
APP_PATH="$ROOT_DIR:/app.py"

echo "Starting Streamlit (app: $APP_PATH) on port $PORT..."
nohup "$PYTHON" -m streamlit run "$APP_PATH" --server.headless true --server.port "$PORT" > "$LOG" 2>&1 &
echo $! > "$ROOT_DIR/.streamlit_pid"
echo "Started (PID $(cat "$ROOT_DIR/.streamlit_pid")), logs -> $LOG"

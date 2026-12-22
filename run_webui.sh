#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"

HOST="${1:-${WEBUI_HOST:-127.0.0.1}}"
PORT="${2:-${WEBUI_PORT:-8000}}"

if [[ -x "$ROOT_DIR/venv/bin/python" ]]; then
  PY="$ROOT_DIR/venv/bin/python"
else
  PY="$(command -v python3)"
fi

echo "Starting FL-IoT-IDS Web UI at http://${HOST}:${PORT}"
exec "$PY" scripts/run_webui.py --host "$HOST" --port "$PORT"

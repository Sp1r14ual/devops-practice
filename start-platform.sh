#!/bin/bash
set -euo pipefail

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
PORT="${PORT:-8888}"

echo "Запуск DevOps Bootcamp (Теория + Практика) на http://127.0.0.1:${PORT}"
echo "Нажмите Ctrl+C для остановки."
exec python3 "$BASE_DIR/platform/server.py"

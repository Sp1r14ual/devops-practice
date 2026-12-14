#!/bin/bash
set -euo pipefail
BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$BASE_DIR/data"
rm -f "$BASE_DIR/data/boot.ok"
echo "Подготовка Lab 04b завершена. Запусти: docker compose up -d"

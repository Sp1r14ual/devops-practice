#!/bin/bash
set -euo pipefail
BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
# Имитируем классическую проблему: Docker создал директорию вместо несуществующего файла config/settings.conf
rm -rf "$BASE_DIR/config"
mkdir -p "$BASE_DIR/config/settings.conf"
echo "Стенд Lab 04c готов! Попробуй запустить: docker compose up -d"

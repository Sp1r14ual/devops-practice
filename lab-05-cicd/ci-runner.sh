#!/bin/bash
# Задача 2: сейчас пайплайн НЕ останавливается при падении тестов (нет set -euo pipefail)
# и не проверяет /health после деплоя!

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
IMAGE="lab05-app:latest"
CONTAINER="lab05-prod"

echo "[1/4] Lint..."
python3 -m py_compile "$BASE_DIR/app/main.py" "$BASE_DIR/app/test_main.py"

echo "[2/4] Unit tests..."
python3 -m unittest discover -s "$BASE_DIR/app" -p "test_*.py"

echo "[3/4] Docker build..."
docker build -t "$IMAGE" "$BASE_DIR/app"

echo "[4/4] Deploy..."
docker rm -f "$CONTAINER" >/dev/null 2>&1 || true
docker run -d --name "$CONTAINER" -p 8084:8000 "$IMAGE"

# TODO: добавь smoke-test для http://localhost:8084/health (подожди 1-2 сек и проверь curl)
echo "Deploy finished!"

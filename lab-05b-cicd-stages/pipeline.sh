#!/bin/bash
# Задача 2:
# 1) Добавь set -euo pipefail
# 2) В стадии lint проверь py_compile и отсутствие строки hardcoded-prod-secret в app/main.py
# 3) Прогони юнит-тесты
# 4) Собери образ lab05b-app:$(cat VERSION)
# 5) Запусти контейнер lab05b-prod на порту 8091:8000 с --env-file .env.ci
# 6) Сделай smoke-test http://localhost:8091/health (при ошибке удали контейнер и выйди с кодом 1)

APP_TAG=$(cat VERSION | tr -d ' \r\n')
IMAGE="lab05b-app:${APP_TAG}"
CONTAINER="lab05b-prod"

echo "[1/4] Lint..."
python3 -m py_compile app/main.py app/test_main.py

echo "[2/4] Unit tests..."
python3 -m unittest discover -s app -p "test_*.py"

echo "[3/4] Docker build ($IMAGE)..."
docker build -t "$IMAGE" ./app

echo "[4/4] Deploy..."
docker rm -f "$CONTAINER" >/dev/null 2>&1 || true
docker run -d --name "$CONTAINER" -p 8091:8000 "$IMAGE"

echo "Pipeline finished (TODO: smoke-test)"

#!/bin/bash
set -euo pipefail

# Задача 2: реализуй быстрый откат трафика на противоположный (предыдущий) слот!
BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
UPSTREAM_CONF="$BASE_DIR/nginx/upstream.conf"

# 1. Определи текущий слот из $UPSTREAM_CONF и выбери предыдущий (PREV_SLOT)
# 2. Убедись, что контейнер lab05c-${PREV_SLOT} запущен (docker start lab05c-${PREV_SLOT})
# 3. Переключи $UPSTREAM_CONF на lab05c-${PREV_SLOT}:8000 и выполни nginx -s reload в lab05c-router

echo "TODO: реализуй rollback.sh"
exit 1

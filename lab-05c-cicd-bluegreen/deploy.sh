#!/bin/bash
set -euo pipefail

# Задача 1: реализуй zero-downtime Blue-Green деплой новой версии!
# Использование: ./deploy.sh v2
VERSION="${1:-v2}"
BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
UPSTREAM_CONF="$BASE_DIR/nginx/upstream.conf"

# 1. Определи текущий активный слот по $UPSTREAM_CONF (blue или green)
# 2. Выбери противоположный слот NEXT_SLOT
# 3. Пересоздай контейнер lab05c-${NEXT_SLOT} в сети lab05c-net с APP_VERSION=$VERSION и SLOT=$NEXT_SLOT
# 4. Дождись готовности /health внутри lab05c-${NEXT_SLOT}
# 5. Запиши в $UPSTREAM_CONF новый upstream на lab05c-${NEXT_SLOT}:8000 и выполни nginx -s reload в lab05c-router

echo "TODO: реализуй deploy.sh для версии $VERSION"
exit 1

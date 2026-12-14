#!/bin/bash
set -euo pipefail

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
NET="lab05c-net"

docker rm -f lab05c-router lab05c-blue lab05c-green >/dev/null 2>&1 || true
docker network create "$NET" >/dev/null 2>&1 || true

docker build -t lab05c-app:latest "$BASE_DIR/app"

cat <<'EOF' > "$BASE_DIR/nginx/upstream.conf"
upstream app_active {
    server lab05c-blue:8000;
}
EOF

docker run -d --name lab05c-blue --network "$NET" \
    -e APP_VERSION=v1 -e SLOT=blue lab05c-app:latest >/dev/null

docker run -d --name lab05c-router --network "$NET" \
    -p 8092:80 \
    -v "$BASE_DIR/nginx:/etc/nginx/conf.d" \
    nginx:alpine >/dev/null

echo "Стенд Blue-Green готов! Активен слот blue (v1) на http://localhost:8092/"

#!/bin/bash
set -euo pipefail

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
FAIL=0

echo "=== Комплексная проверка Lab 02d (с хоста) ==="
echo ""

SNAT_RESP=$(docker compose -f "$BASE_DIR/docker-compose.yml" exec -T client curl -s --max-time 3 http://172.30.0.50:8080/whoami || true)
if [[ "$SNAT_RESP" == *'"client_ip": "172.30.0.2"'* ]]; then
    echo "[PASS] E2E SNAT: client (10.10.20.10) дошёл до external (172.30.0.50) под IP роутера 172.30.0.2"
else
    echo "[FAIL] E2E SNAT: запрос из client в external не прошёл через SNAT (получено: '${SNAT_RESP:-таймаут/ошибка}')"
    FAIL=$((FAIL + 1))
fi

DNAT_RESP=$(docker compose -f "$BASE_DIR/docker-compose.yml" exec -T external curl -s --max-time 3 http://172.30.0.2:9090/ || true)
if [[ "$DNAT_RESP" == *"hello-from-private-lan"* ]]; then
    echo "[PASS] E2E DNAT: external достучался до приватного сервиса через 172.30.0.2:9090"
else
    echo "[FAIL] E2E DNAT: запрос с external на 172.30.0.2:9090 не дошёл до 10.10.20.10:8000 (получено: '${DNAT_RESP:-ошибка}')"
    FAIL=$((FAIL + 1))
fi

echo ""
set +e
docker compose -f "$BASE_DIR/docker-compose.yml" exec -T router /opt/verify.sh
RC_ROUTER=$?
set -e

[ "$RC_ROUTER" -eq 0 ] && [ "$FAIL" -eq 0 ]

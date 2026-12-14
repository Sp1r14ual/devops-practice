#!/bin/bash

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 04b: Docker (Multi-stage, non-root, Healthcheck) ==="
echo ""

# Задача 1: образ lab04b-secure:v1 компактный (< 200MB), non-root и без /tmp/build_junk.bin
if ! docker image inspect lab04b-secure:v1 >/dev/null 2>&1; then
    fail "Задача 1: образ lab04b-secure:v1 не найден (docker build -t lab04b-secure:v1 ./task1-multistage)"
else
    SIZE=$(docker image inspect lab04b-secure:v1 --format '{{.Size}}')
    WHO=$(docker run --rm --entrypoint sh lab04b-secure:v1 -c 'whoami' 2>/dev/null | tr -d '\r\n' || true)
    HAS_JUNK=$(docker run --rm --entrypoint sh lab04b-secure:v1 -c 'test -f /tmp/build_junk.bin && echo yes || echo no' 2>/dev/null | tr -d '\r\n' || true)
    HAS_VER=$(docker run --rm --entrypoint sh lab04b-secure:v1 -c 'cat /app/version.txt 2>/dev/null' | tr -d '\r\n' || true)
    if [[ "$SIZE" -lt 209715200 && "$WHO" != "root" && -n "$WHO" && "$HAS_JUNK" == "no" && "$HAS_VER" == "build-1.0.0" ]]; then
        pass "Задача 1: multi-stage образ lab04b-secure:v1 собран ($((SIZE / 1048576))MB, user=$WHO, без мусора)"
    else
        fail "Задача 1: проверь размер ($((SIZE / 1048576))MB < 200MB), non-root USER ($WHO), отсутствие /tmp/build_junk.bin ($HAS_JUNK) и /app/version.txt ($HAS_VER)"
    fi
fi

# Задача 2: api имеет health status healthy, worker запущен
API_HEALTH=$(docker inspect lab04b-api --format '{{.State.Health.Status}}' 2>/dev/null || echo "none")
WORKER_STATUS=$(docker inspect lab04b-worker --format '{{.State.Status}}' 2>/dev/null || echo "missing")
if [[ "$API_HEALTH" == "healthy" && "$WORKER_STATUS" == "running" ]]; then
    pass "Задача 2: api в статусе healthy, worker дождался готовности и работает"
else
    fail "Задача 2: ожидалось api=healthy (сейчас '$API_HEALTH') и worker=running (сейчас '$WORKER_STATUS')"
fi

# Задача 3: /app/data/boot.ok записан в ./data/boot.ok
BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
if [ -f "$BASE_DIR/data/boot.ok" ] && grep -q "api-ready" "$BASE_DIR/data/boot.ok"; then
    pass "Задача 3: bind mount ./data открыт на запись, файл boot.ok создан"
else
    fail "Задача 3: файл ./data/boot.ok не создан (проверь :ro у volume в docker-compose.yml)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

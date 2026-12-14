#!/bin/bash

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 04: Docker & Docker Compose ==="
echo ""

# Задача 1: оптимизированный образ lab04-app:optimized
if docker image inspect lab04-app:optimized >/dev/null 2>&1; then
    SIZE_BYTES=$(docker image inspect lab04-app:optimized --format '{{.Size}}')
    SIZE_MB=$((SIZE_BYTES / 1024 / 1024))
    DUMP_EXISTS=$(docker run --rm lab04-app:optimized sh -c 'ls /app/big_dump.bin /app/.env 2>/dev/null || true')
    RUN_OUT=$(docker run --rm lab04-app:optimized 2>/dev/null || true)
    if [[ "$SIZE_MB" -lt 250 && -z "$DUMP_EXISTS" && "$RUN_OUT" == *"Started lab04 with status=ok"* ]]; then
        pass "Задача 1: образ lab04-app:optimized собран (${SIZE_MB} MB), без мусора и секретов"
    else
        fail "Задача 1: образ=${SIZE_MB}MB (нужно <250MB), лишние файлы='$DUMP_EXISTS', вывод='$RUN_OUT'"
    fi
else
    fail "Задача 1: образ lab04-app:optimized не найден (собери его в task1-dockerfile/)"
fi

# Задача 2a: worker-crash работает
W_RUN=$(docker inspect lab04-worker-crash --format '{{.State.Running}}' 2>/dev/null || echo "false")
if [[ "$W_RUN" == "true" ]]; then
    pass "Задача 2a: lab04-worker-crash запущен и работает"
else
    fail "Задача 2a: lab04-worker-crash не запущен (смотри docker compose logs worker-crash)"
fi

# Задача 2b: mem-hog работает (не падает с OOM 137)
M_RUN=$(docker inspect lab04-mem-hog --format '{{.State.Running}}' 2>/dev/null || echo "false")
if [[ "$M_RUN" == "true" ]]; then
    pass "Задача 2b: lab04-mem-hog работает без OOM (137)"
else
    fail "Задача 2b: lab04-mem-hog не запущен (проверь ExitCode и OOMKilled через docker inspect)"
fi

# Задача 3a: named volume подключён к store:/data
VOL_TYPE=$(docker inspect lab04-store --format '{{range .Mounts}}{{if eq .Destination "/data"}}{{.Type}}{{end}}{{end}}' 2>/dev/null || true)
if [[ "$VOL_TYPE" == "volume" ]]; then
    pass "Задача 3a: к lab04-store подключён named volume на /data"
else
    fail "Задача 3a: у lab04-store не найден named volume для /data (сейчас: '${VOL_TYPE:-нет}')"
fi

# Задача 3b: frontend -> api -> store работает, но frontend изолирован от private_net
API_RESP=$(curl -s --max-time 2 http://localhost:8083/api/ || true)
FE_NETS=$(docker inspect lab04-frontend --format '{{range $k, $v := .NetworkSettings.Networks}}{{$k}} {{end}}' 2>/dev/null || true)
if [[ "$API_RESP" == *'"store_reachable": true'* ]] && [[ "$FE_NETS" != *"private_net"* ]]; then
    pass "Задача 3b: цепочка frontend -> api -> store работает с сетевой изоляцией"
else
    fail "Задача 3b: ответ /api/='$API_RESP', сети frontend='$FE_NETS' (frontend не должен быть в private_net)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

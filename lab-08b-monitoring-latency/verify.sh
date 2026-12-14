#!/bin/bash

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 08b: Мониторинг Latency (Histogram, p95, Dashboard) ==="
echo ""

# Задача 1: target lab08b-app UP
HEALTH=$(curl -s --max-time 2 http://localhost:9091/api/v1/targets | jq -r '.data.activeTargets[] | select(.labels.job=="lab08b-app") | .health' 2>/dev/null || true)
if [[ "$HEALTH" == "up" ]]; then
    pass "Задача 1: target lab08b-app в Prometheus имеет статус UP"
else
    fail "Задача 1: target lab08b-app не UP (сейчас: '${HEALTH:-не найден}')"
fi

# Задача 2: /checkout отвечает быстро (< 0.3s) и SLOW_DB не true
TOOK=$(curl -s -o /dev/null -w "%{time_total}" --max-time 3 http://localhost:8097/checkout || echo "9.9")
IS_FAST=$(python3 -c "print('yes' if float('$TOOK') < 0.3 else 'no')" 2>/dev/null || echo "no")
if [[ "$IS_FAST" == "yes" ]]; then
    pass "Задача 2: деградация latency на /checkout устранена (время ответа ${TOOK}s)"
else
    fail "Задача 2: /checkout всё ещё медленный (${TOOK}s; отключи SLOW_DB=false в docker-compose.yml)"
fi

# Задача 3: правило HighP95Latency загружено и использует histogram_quantile
RULE=$(curl -s --max-time 2 http://localhost:9091/api/v1/rules | jq -r '.data.groups[].rules[] | select(.name=="HighP95Latency") | .query' 2>/dev/null || true)
if [[ "$RULE" == *"histogram_quantile"* && "$RULE" == *"http_request_duration_seconds_bucket"* ]]; then
    pass "Задача 3: алерт HighP95Latency с histogram_quantile загружен в Prometheus"
else
    fail "Задача 3: алерт HighP95Latency не найден или содержит неверный PromQL (query='$RULE')"
fi

# Задача 4: дашборд latency.json исправлен и Grafana отвечает
if grep -q "http_request_duration_seconds_bucket" "$BASE_DIR/grafana/provisioning/dashboards/latency.json" \
   && ! grep -q "wrong_metric" "$BASE_DIR/grafana/provisioning/dashboards/latency.json"; then
    G_CODE=$(curl -s -o /dev/null -w "%{http_code}" --max-time 2 http://localhost:3001/api/health || echo "000")
    if [[ "$G_CODE" == "200" ]]; then
        pass "Задача 4: дашборд latency.json исправлен и Grafana готова на http://localhost:3001"
    else
        fail "Задача 4: latency.json исправлен, но Grafana на :3001 не отвечает (HTTP $G_CODE)"
    fi
else
    fail "Задача 4: в grafana/provisioning/dashboards/latency.json всё ещё указан wrong_metric"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

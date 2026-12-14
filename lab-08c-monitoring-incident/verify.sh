#!/bin/bash

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 08c: Multi-service Incident & Postmortem ==="
echo ""

# Задача 1: оба таргета gateway и orders UP
GW_UP=$(curl -s --max-time 2 http://localhost:9092/api/v1/targets | jq -r '.data.activeTargets[] | select(.labels.job=="gateway") | .health' 2>/dev/null || true)
ORD_UP=$(curl -s --max-time 2 http://localhost:9092/api/v1/targets | jq -r '.data.activeTargets[] | select(.labels.job=="orders") | .health' 2>/dev/null || true)
if [[ "$GW_UP" == "up" && "$ORD_UP" == "up" ]]; then
    pass "Задача 1: оба таргета (gateway и orders) в Prometheus в статусе UP"
else
    fail "Задача 1: проверь таргеты в prometheus.yml (gateway='$GW_UP', orders='$ORD_UP')"
fi

# Задача 2: /order на gateway возвращает 200 и redis-ok
RESP=$(curl -s --max-time 2 http://localhost:8098/order || true)
if [[ "$RESP" == *'"order":"created"'* && "$RESP" == *'"cache":"redis-ok"'* ]]; then
    pass "Задача 2: каскадный сбой устранён, /order отвечает 200 OK ($RESP)"
else
    fail "Задача 2: http://localhost:8098/order всё ещё падает (получено: '${RESP:-пусто}'; проверь логи orders и REDIS_HOST)"
fi

# Задача 3: алерт InstanceDown загружен в Prometheus
RULE_NAME=$(curl -s --max-time 2 http://localhost:9092/api/v1/rules | jq -r '.data.groups[].rules[].name' 2>/dev/null | grep -Fx "InstanceDown" || true)
if [[ "$RULE_NAME" == "InstanceDown" ]]; then
    pass "Задача 3: алерт InstanceDown (up == 0) загружен в Prometheus"
else
    fail "Задача 3: правило InstanceDown не найдено в Prometheus (проверь prometheus/alerts.yml и перезагрузи конфиг)"
fi

# Задача 4: POSTMORTEM.md заполнен (нет TODO)
PM="$BASE_DIR/POSTMORTEM.md"
if [ -f "$PM" ] && ! grep -qi "TODO" "$PM" && grep -qi "redis" "$PM"; then
    pass "Задача 4: POSTMORTEM.md заполнен по итогам расследования"
else
    fail "Задача 4: заполни POSTMORTEM.md (удали все TODO и опиши причину с Redis)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

#!/bin/bash

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 08: Мониторинг (Prometheus + Grafana) ==="
echo ""

# Задача 1: target lab08-app в статусе up
HEALTH=$(curl -s --max-time 2 http://localhost:9090/api/v1/targets | jq -r '.data.activeTargets[] | select(.labels.job=="lab08-app") | .health' 2>/dev/null || true)
if [[ "$HEALTH" == "up" ]]; then
    pass "Задача 1: target lab08-app в Prometheus имеет статус UP"
else
    fail "Задача 1: target lab08-app не UP (текущий статус: '${HEALTH:-не найден}')"
fi

# Задача 2: приложение отвечает 200 OK (инцидент устранён)
CODE=$(curl -s -o /dev/null -w "%{http_code}" --max-time 2 http://localhost:8086/ || echo "000")
if [[ "$CODE" == "200" ]]; then
    pass "Задача 2: инцидент устранён, http://localhost:8086/ отвечает 200 OK"
else
    fail "Задача 2: http://localhost:8086/ всё ещё отвечает HTTP $CODE (проверь логи app и docker-compose.yml)"
fi

# Задача 3: правило алерта HighErrorRate загружено в Prometheus
RULE_NAME=$(curl -s --max-time 2 http://localhost:9090/api/v1/rules | jq -r '.data.groups[].rules[].name' 2>/dev/null | grep -Fx "HighErrorRate" || true)
if [[ "$RULE_NAME" == "HighErrorRate" ]]; then
    pass "Задача 3: алерт HighErrorRate загружен в Prometheus"
else
    fail "Задача 3: правило алерта HighErrorRate не найдено в Prometheus (проверь prometheus/alerts.yml и перезапусти prometheus)"
fi

# Задача 4: Grafana доступна
G_CODE=$(curl -s -o /dev/null -w "%{http_code}" --max-time 2 http://localhost:3000/api/health || echo "000")
if [[ "$G_CODE" == "200" ]]; then
    pass "Задача 4: Grafana запущена и готова на http://localhost:3000 (admin/admin)"
else
    fail "Задача 4: Grafana не отвечает на http://localhost:3000 (HTTP $G_CODE)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

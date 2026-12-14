#!/bin/bash

PASS=0
FAIL=0

pass() {
    echo "[PASS] $1"
    PASS=$((PASS + 1))
}

fail() {
    echo "[FAIL] $1"
    FAIL=$((FAIL + 1))
}

echo "=== Проверка Lab 02: Сети и Nginx ==="
echo ""

# Проверка синтаксиса Nginx
if nginx -t >/dev/null 2>&1; then
    pass "Конфигурация Nginx синтаксически корректна (nginx -t)"
else
    fail "Ошибка синтаксиса в конфиге Nginx (запусти 'nginx -t' для деталей)"
fi

# Задача 1: /api/health -> 200 и {"status": "ok"}
CODE1=$(curl -s -o /tmp/lab02_t1.json -w "%{http_code}" http://localhost/api/health || echo "000")
STATUS1=$(jq -r '.status // empty' /tmp/lab02_t1.json 2>/dev/null || true)
if [[ "$CODE1" == "200" && "$STATUS1" == "ok" ]]; then
    pass "Задача 1: /api/health проксируется на api-backend:9000 и отвечает 200 OK"
else
    fail "Задача 1: /api/health вернул HTTP $CODE1 (тело: $(cat /tmp/lab02_t1.json 2>/dev/null))"
fi

# Задача 2: /v1/users -> 200 и список пользователей
CODE2=$(curl -s -o /tmp/lab02_t2.json -w "%{http_code}" http://localhost/v1/users || echo "000")
USER2=$(jq -r '.users[0] // empty' /tmp/lab02_t2.json 2>/dev/null || true)
if [[ "$CODE2" == "200" && "$USER2" == "alice" ]]; then
    pass "Задача 2: /v1/users корректно перезаписывается в /users на бэкенде"
else
    fail "Задача 2: /v1/users вернул HTTP $CODE2 (тело: $(cat /tmp/lab02_t2.json 2>/dev/null))"
fi

# Задача 3: /whoami передаёт Host, X-Real-IP и X-Forwarded-For
CODE3=$(curl -s -H "Host: my-app.local" -o /tmp/lab02_t3.json -w "%{http_code}" http://localhost/whoami || echo "000")
HOST3=$(jq -r '.host // empty' /tmp/lab02_t3.json 2>/dev/null || true)
REAL_IP3=$(jq -r '.x_real_ip // empty' /tmp/lab02_t3.json 2>/dev/null || true)
XFF3=$(jq -r '.x_forwarded_for // empty' /tmp/lab02_t3.json 2>/dev/null || true)
if [[ "$CODE3" == "200" && "$HOST3" == "my-app.local" && -n "$REAL_IP3" && -n "$XFF3" ]]; then
    pass "Задача 3: заголовки Host, X-Real-IP и X-Forwarded-For передаются на бэкенд"
else
    fail "Задача 3: /whoami не получил нужные заголовки (host='$HOST3', x_real_ip='$REAL_IP3', x_forwarded_for='$XFF3')"
fi

# Задача 4: виртуальный хост status.local
DEFAULT_BODY=$(curl -s http://localhost/ | tr -d '\r\n')
STATUS_BODY=$(curl -s -H "Host: status.local" http://localhost/ | tr -d '\r\n')
if [[ "$DEFAULT_BODY" == "Nginx is up!" && "$STATUS_BODY" == "status-page-ok" ]]; then
    pass "Задача 4: виртуальный хост status.local работает, основной сервер не сломан"
else
    fail "Задача 4: ожидалось 'Nginx is up!' (получено: '$DEFAULT_BODY') и для Host: status.local 'status-page-ok' (получено: '$STATUS_BODY')"
fi

rm -f /tmp/lab02_t1.json /tmp/lab02_t2.json /tmp/lab02_t3.json

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."

if [ "$FAIL" -eq 0 ]; then
    echo "Отличная работа! Lab 02 полностью выполнена."
    exit 0
else
    exit 1
fi

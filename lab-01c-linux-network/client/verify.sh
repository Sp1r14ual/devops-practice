#!/bin/bash

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 01c: Сетевая диагностика в Linux ==="
echo ""

# Задача 1: /etc/hosts не перебивает api-svc на 127.0.0.1
if grep -qE '127\.0\.0\.1[[:space:]]+.*api-svc' /etc/hosts; then
    fail "Задача 1: в /etc/hosts всё ещё есть привязка api-svc -> 127.0.0.1"
else
    IP=$(getent hosts api-svc | awk '{print $1}' | head -n1 || true)
    if [[ -n "$IP" && "$IP" != "127.0.0.1" ]]; then
        pass "Задача 1: DNS-резолвинг api-svc работает корректно ($IP)"
    else
        fail "Задача 1: getent hosts api-svc не вернул IP контейнера (получено: '$IP')"
    fi
fi

# Задача 2: api-svc:8000/health доступен с client
RESP=$(curl -s --max-time 2 http://api-svc:8000/health | tr -d '\r\n' || true)
if [[ "$RESP" == "OK" ]]; then
    pass "Задача 2: API слушает 0.0.0.0:8000 и отвечает OK по сети"
else
    fail "Задача 2: http://api-svc:8000/health недоступен (получено: '${RESP:-ошибка соединения}')"
fi

# Задача 3: check_api.sh использует -L и возвращает OK
CHECK_OUT=$(/opt/scripts/check_api.sh 2>/dev/null | tr -d '\r\n' || true)
if [[ "$CHECK_OUT" == "OK" ]] && grep -qE -- '-[a-zA-Z]*L' /opt/scripts/check_api.sh; then
    pass "Задача 3: /opt/scripts/check_api.sh следует за редиректом (-L) и возвращает OK"
else
    fail "Задача 3: /opt/scripts/check_api.sh должен использовать флаг -L (и -f) и выводить 'OK' (вывод: '$CHECK_OUT')"
fi

# Задача 4: диагностика Connection refused vs Connection timed out
ANS="/root/answers/net_diag.txt"
if [ ! -f "$ANS" ]; then
    fail "Задача 4: файл $ANS не найден"
else
    P9999=$(grep -E "^PORT_9999=" "$ANS" | cut -d= -f2 | tr -d ' \r' | tr '[:upper:]' '[:lower:]')
    BH=$(grep -E "^BLACKHOLE=" "$ANS" | cut -d= -f2 | tr -d ' \r' | tr '[:upper:]' '[:lower:]')
    if [[ "$P9999" == "refused" && "$BH" == "timeout" ]]; then
        pass "Задача 4: диагностика refused vs timeout записана верно"
    else
        fail "Задача 4: в $ANS ожидались PORT_9999=refused и BLACKHOLE=timeout (сейчас: '$P9999', '$BH')"
    fi
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

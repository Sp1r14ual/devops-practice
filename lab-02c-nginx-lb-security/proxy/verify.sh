#!/bin/bash

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 02c: Nginx (Upstream LB, Rate Limit, ACL, Gzip) ==="
echo ""

# Задача 1: балансировка между backend 1 и 2
SEEN_1=false
SEEN_2=false
for _ in $(seq 1 6); do
    R=$(curl -s http://127.0.0.1/api/whoami || true)
    [[ "$R" == *'"backend":"1"'* ]] && SEEN_1=true
    [[ "$R" == *'"backend":"2"'* ]] && SEEN_2=true
done
if $SEEN_1 && $SEEN_2; then
    pass "Задача 1: upstream балансирует запросы между backend-1 и backend-2"
else
    fail "Задача 1: ответы /api/whoami не распределяются между backend-1 и backend-2 (seen1=$SEEN_1, seen2=$SEEN_2)"
fi

# Задача 2: rate limit 429 на /login
GOT_429=false
for _ in $(seq 1 12); do
    CODE=$(curl -s -o /dev/null -w "%{http_code}" http://127.0.0.1/login || echo "000")
    if [[ "$CODE" == "429" ]]; then
        GOT_429=true
        break
    fi
done
if $GOT_429; then
    pass "Задача 2: /login ограничивает частые запросы кодом 429"
else
    fail "Задача 2: при серии из 12 быстрых запросов /login ни разу не вернул 429 (проверь limit_req и limit_req_status 429)"
fi

# Задача 3: /internal/metrics доступен с 127.0.0.1 (200), но запрещён с внешнего IP контейнера (403)
MY_IP=$(hostname -i | awk '{print $1}')
LOCAL_CODE=$(curl -s -o /dev/null -w "%{http_code}" http://127.0.0.1/internal/metrics || echo "000")
EXT_CODE=$(curl -s -o /dev/null -w "%{http_code}" "http://${MY_IP}/internal/metrics" || echo "000")
if [[ "$LOCAL_CODE" == "200" && "$EXT_CODE" == "403" ]]; then
    pass "Задача 3: /internal/metrics открыт для 127.0.0.1 (200) и закрыт извне (403)"
else
    fail "Задача 3: ожидалось 200 с 127.0.0.1 и 403 с $MY_IP (получено: local=$LOCAL_CODE, ext=$EXT_CODE)"
fi

# Задача 4: gzip на /big
GZIP_HDR=$(curl -s -I -H "Accept-Encoding: gzip" http://127.0.0.1/big || true)
if echo "$GZIP_HDR" | grep -qi "Content-Encoding: gzip"; then
    pass "Задача 4: /big сжимается через gzip (Content-Encoding: gzip)"
else
    fail "Задача 4: в ответе /big отсутствует Content-Encoding: gzip (проверь gzip on и gzip_types)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

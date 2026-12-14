#!/bin/bash

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 02b: Nginx (413, 504, TLS, static alias) ==="
echo ""

# Задача 1: загрузка 2MB на /upload
dd if=/dev/zero of=/tmp/test_2mb.bin bs=1M count=2 status=none
UP_CODE=$(curl -s -o /tmp/up.out -w "%{http_code}" --data-binary @/tmp/test_2mb.bin http://localhost/upload || echo "000")
rm -f /tmp/test_2mb.bin /tmp/up.out
if [[ "$UP_CODE" == "200" ]]; then
    pass "Задача 1: загрузка 2MB на /upload прошла (HTTP 200)"
else
    fail "Задача 1: /upload вернул HTTP $UP_CODE вместо 200 (проверь client_max_body_size)"
fi

# Задача 2: /slow отвечает 200 без 504 Gateway Timeout
SLOW_CODE=$(curl -s -o /dev/null -w "%{http_code}" --max-time 8 http://localhost/slow || echo "000")
if [[ "$SLOW_CODE" == "200" ]]; then
    pass "Задача 2: /slow отработал без 504 (HTTP 200)"
else
    fail "Задача 2: /slow вернул HTTP $SLOW_CODE вместо 200 (проверь proxy_read_timeout)"
fi

# Задача 3: HTTP -> HTTPS 301 redirect и HTTPS 200 для secure.local
REDIR_HDR=$(curl -s -I -H "Host: secure.local" http://localhost/health || true)
TLS_RESP=$(curl -s -k --resolve secure.local:443:127.0.0.1 https://secure.local/health || true)
if echo "$REDIR_HDR" | grep -qE "HTTP/.* 301" && echo "$REDIR_HDR" | grep -qi "Location: https://secure.local" && [[ "$TLS_RESP" == *'"status":"ok"'* ]]; then
    pass "Задача 3: TLS на 443 и редирект 301 для secure.local работают"
else
    fail "Задача 3: проверь редирект HTTP->HTTPS и SSL-сервер для secure.local"
fi

# Задача 4: /assets/app.js отдаёт 200 и Cache-Control
ASSET_HDR=$(curl -s -i http://localhost/assets/app.js || true)
if echo "$ASSET_HDR" | grep -q "200 OK" && echo "$ASSET_HDR" | grep -qi "Cache-Control:.*max-age=3600" && echo "$ASSET_HDR" | grep -q "static-ok"; then
    pass "Задача 4: /assets/app.js отдаётся через alias с заголовком Cache-Control"
else
    fail "Задача 4: /assets/app.js не вернул 200 + static-ok + Cache-Control (проверь alias и add_header)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

#!/bin/bash

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 02d: NAT и приватные адреса ==="
echo ""

# Задача 1: классификация IP в /opt/answers/ip_classes.txt
ANS="/opt/answers/ip_classes.txt"
if [ ! -f "$ANS" ]; then
    fail "Задача 1: файл $ANS не найден (внутри router)"
else
    V1=$(grep -E "^10\.10\.20\.10=" "$ANS" | cut -d= -f2 | tr -d ' \r' | tr '[:upper:]' '[:lower:]')
    V2=$(grep -E "^172\.30\.0\.50=" "$ANS" | cut -d= -f2 | tr -d ' \r' | tr '[:upper:]' '[:lower:]')
    V3=$(grep -E "^100\.64\.1\.5=" "$ANS" | cut -d= -f2 | tr -d ' \r' | tr '[:upper:]' '[:lower:]')
    V4=$(grep -E "^8\.8\.8\.8=" "$ANS" | cut -d= -f2 | tr -d ' \r' | tr '[:upper:]' '[:lower:]')
    if [[ "$V1" == "private" && "$V2" == "private" && "$V3" == "cgnat" && "$V4" == "public" ]]; then
        pass "Задача 1: классификация IP-диапазонов (RFC 1918, CGNAT, Public) верна"
    else
        fail "Задача 1: проверь значения в $ANS (10.10.20.10=private, 172.30.0.50=private, 100.64.1.5=cgnat, 8.8.8.8=public)"
    fi
fi

# Задача 2: правило SNAT/MASQUERADE настроено в POSTROUTING
NAT_POST=$(iptables -t nat -S POSTROUTING 2>/dev/null || true)
if echo "$NAT_POST" | grep -qE "MASQUERADE|SNAT"; then
    pass "Задача 2: правило SNAT/MASQUERADE в цепочке POSTROUTING настроено"
else
    fail "Задача 2: в таблице nat (цепочка POSTROUTING) отсутствует правило MASQUERADE или SNAT"
fi

# Задача 3: правило DNAT настроено в PREROUTING на порт 9090 -> 10.10.20.10:8000
NAT_PRE=$(iptables -t nat -S PREROUTING 2>/dev/null || true)
if echo "$NAT_PRE" | grep -q "9090" && echo "$NAT_PRE" | grep -q "10.10.20.10:8000"; then
    pass "Задача 3: правило DNAT (9090 -> 10.10.20.10:8000) в цепочке PREROUTING настроено"
else
    fail "Задача 3: в таблице nat (цепочка PREROUTING) нет DNAT с порта 9090 на 10.10.20.10:8000"
fi

# Задача 4: реальные счётчики пакетов на обоих правилах ненулевые
PKT_POST=$(iptables -t nat -L POSTROUTING -n -v 2>/dev/null | awk '/MASQUERADE|SNAT/ {print $1}' | head -n1 || echo 0)
PKT_PRE=$(iptables -t nat -L PREROUTING -n -v 2>/dev/null | awk '/DNAT/ {print $1}' | head -n1 || echo 0)
if [[ "${PKT_POST:-0}" -gt 0 && "${PKT_PRE:-0}" -gt 0 ]]; then
    pass "Задача 4: через правила SNAT (pkts=$PKT_POST) и DNAT (pkts=$PKT_PRE) прошёл реальный трафик"
else
    fail "Задача 4: выполни тестовые curl через NAT, чтобы счётчики пакетов стали > 0 (POSTROUTING=$PKT_POST, PREROUTING=$PKT_PRE)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

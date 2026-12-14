#!/bin/bash

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 06 Part 1: Ansible ==="
echo ""

# 1. Ping всех хостов
if ansible web -i /ansible/inventory.ini -m ping >/dev/null 2>&1; then
    pass "Задача 1: inventory.ini настроен, web1 и web2 отвечают на ansible ping"
else
    fail "Задача 1: ansible web -i /ansible/inventory.ini -m ping не прошёл"
fi

# 2. Проверка ответа nginx на web1 и web2
R1=$(curl -s --max-time 2 http://web1 || true)
R2=$(curl -s --max-time 2 http://web2 || true)
if [[ "$R1" == *"Hello from Ansible on web1"* && "$R2" == *"Hello from Ansible on web2"* ]]; then
    pass "Задача 2: nginx отдает кастомную страницу с hostname на web1 и web2"
else
    fail "Задача 2: ожидалось 'Hello from Ansible on web1/web2' (web1='$R1', web2='$R2')"
fi

# 3. Проверка идемпотентности (повторный запуск не должен ничего менять: changed=0)
OUT=$(ansible-playbook -i /ansible/inventory.ini /ansible/playbook.yml 2>/dev/null || true)
if echo "$OUT" | grep -q "changed=0" && ! echo "$OUT" | grep -qE "failed=[1-9]|unreachable=[1-9]"; then
    pass "Задача 3: playbook идемпотентен (повторный запуск дал changed=0, failed=0)"
else
    fail "Задача 3: повторный запуск playbook дал изменения или ошибки (проверь идемпотентность)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

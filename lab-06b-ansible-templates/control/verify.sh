#!/bin/bash

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 06b: Ansible (group_vars, Jinja2, handlers, tags) ==="
echo ""

# Задача 1: group_vars/web.yml
GV="/ansible/group_vars/web.yml"
if grep -qE "^app_port:\s*8080" "$GV" && grep -qE "^app_env:\s*production" "$GV" && grep -q "Ansible Templated" "$GV"; then
    pass "Задача 1: переменные в group_vars/web.yml заданы верно"
else
    fail "Задача 1: проверь app_port (8080), app_env (production) и greeting ('Ansible Templated') в group_vars/web.yml"
fi

# Задача 2: ответы nginx на web1:8080 и web2:8080
R1=$(curl -s --max-time 2 http://web1:8080/ || true)
R2=$(curl -s --max-time 2 http://web2:8080/ || true)
if [[ "$R1" == *"Ansible Templated"* && "$R1" == *"web1"* && "$R1" == *"production"* \
   && "$R2" == *"Ansible Templated"* && "$R2" == *"web2"* && "$R2" == *"production"* ]]; then
    pass "Задача 2: Nginx на web1:8080 и web2:8080 отдаёт рендер Jinja2-шаблона"
else
    fail "Задача 2: ожидался ответ с 'Ansible Templated', hostname и 'production' на :8080 (web1='$R1', web2='$R2')"
fi

# Задача 3: handlers + идемпотентность (changed=0)
OUT=$(ansible-playbook -i /ansible/inventory.ini /ansible/playbook.yml 2>/dev/null || true)
if grep -q "handlers:" /ansible/playbook.yml && echo "$OUT" | grep -q "changed=0" && ! echo "$OUT" | grep -qE "failed=[1-9]"; then
    pass "Задача 3: handlers настроены и повторный запуск дал changed=0"
else
    fail "Задача 3: проверь наличие handlers в playbook.yml и идемпотентность (changed=0)"
fi

# Задача 4: тег config
TAG_OUT=$(ansible-playbook -i /ansible/inventory.ini /ansible/playbook.yml --tags config 2>/dev/null || true)
if grep -q "tags:" /ansible/playbook.yml && echo "$TAG_OUT" | grep -q "changed=0" && ! echo "$TAG_OUT" | grep -qE "failed=[1-9]"; then
    pass "Задача 4: запуск с --tags config работает и идемпотентен"
else
    fail "Задача 4: добавь tags: [config] к задаче template в playbook.yml"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

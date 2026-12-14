#!/bin/bash

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$BASE_DIR"

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 06 Part 2: Terraform ==="
echo ""

# 1. Наличие terraform.tfstate
if [ -f "$BASE_DIR/terraform.tfstate" ]; then
    pass "Задача 1: файл состояния terraform.tfstate создан"
else
    fail "Задача 1: terraform.tfstate не найден (выполни ./tf.sh init && ./tf.sh apply)"
fi

# 2. Output server_id
SID=$("$BASE_DIR/tf.sh" output -raw server_id 2>/dev/null || true)
if [[ -n "$SID" && "$SID" != *"Warning"* && "$SID" != *"Error"* ]]; then
    pass "Задача 2: output server_id задан (значение: $SID)"
else
    fail "Задача 2: output 'server_id' не найден или пуст"
fi

# 3. Проверка generated/app.conf и отсутствия дрейфа (plan -detailed-exitcode == 0)
CONF="$BASE_DIR/generated/app.conf"
if [ -f "$CONF" ] && grep -q "^env=prod$" "$CONF" && grep -q "^server_id=$SID$" "$CONF"; then
    "$BASE_DIR/tf.sh" plan -detailed-exitcode >/dev/null 2>&1
    RC=$?
    if [ "$RC" -eq 0 ]; then
        pass "Задача 3: инфраструктура соответствует state (drift отсутствует, plan = no changes)"
    else
        fail "Задача 3: обнаружен drift или несоответствие со state (запусти ./tf.sh plan)"
    fi
else
    fail "Задача 3: файл generated/app.conf отсутствует или не содержит env=prod и server_id=$SID"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

#!/bin/bash

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$BASE_DIR"

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 06c: Terraform (Validation, Locals, Modules, for_each) ==="
echo ""

# Задача 1: validation в variables.tf и locals в main.tf
if grep -q "validation" "$BASE_DIR/variables.tf" && grep -q "locals" "$BASE_DIR/main.tf" && grep -q "name_prefix" "$BASE_DIR/main.tf"; then
    pass "Задача 1: validation в variables.tf и locals.name_prefix в main.tf настроены"
else
    fail "Задача 1: добавь validation в variables.tf и locals { name_prefix = ... } в main.tf"
fi

# Задача 2 и 3: generated/svc-prod-{auth,billing,orders}.conf созданы через module.services
ALL_FILES=true
for svc in auth:8001 billing:8002 orders:8003; do
    NAME="${svc%%:*}"
    PORT="${svc##*:}"
    F="$BASE_DIR/generated/svc-prod-${NAME}.conf"
    if [ ! -f "$F" ] || ! grep -q "service=${NAME}" "$F" || ! grep -q "port=${PORT}" "$F"; then
        ALL_FILES=false
    fi
done
STATE_LIST=$("$BASE_DIR/tf.sh" state list 2>/dev/null || true)
if $ALL_FILES && echo "$STATE_LIST" | grep -q 'module\.services\["auth"\]\.local_file\.config'; then
    pass "Задача 2–3: локальный модуль с for_each создал конфиги для auth, billing и orders"
else
    fail "Задача 2–3: проверь модуль ./modules/service_config, for_each и наличие файлов generated/svc-prod-*.conf"
fi

# Задача 4: output generated_files и чистый plan
OUT_JSON=$("$BASE_DIR/tf.sh" output -json generated_files 2>/dev/null || true)
"$BASE_DIR/tf.sh" plan -detailed-exitcode >/dev/null 2>&1
PLAN_RC=$?
if [[ "$OUT_JSON" == *"svc-prod-auth.conf"* && "$OUT_JSON" == *"svc-prod-orders.conf"* && "$PLAN_RC" -eq 0 ]]; then
    pass "Задача 4: output generated_files работает и состояние соответствует коду (plan = no changes)"
else
    fail "Задача 4: проверь output generated_files и выполни ./tf.sh apply (plan exit=$PLAN_RC)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

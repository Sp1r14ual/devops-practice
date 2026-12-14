#!/bin/bash

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 05c: Blue-Green Deploy & Rollback ==="
echo ""

# Задача 1: активна версия v2 в слоте green
RESP=$(curl -s --max-time 2 http://localhost:8092/ || true)
if [[ "$RESP" == *'"version":"v2"'* && "$RESP" == *'"slot":"green"'* ]]; then
    pass "Задача 1: ./deploy.sh v2 переключил трафик на слот green (v2)"
else
    fail "Задача 1: http://localhost:8092/ должен отвечать version=v2, slot=green (получено: '${RESP:-пусто}')"
fi

# Задача 2: проверяем, что rollback.sh реально откатывает на blue (v1) и возвращает обратно
if [ -x "$BASE_DIR/rollback.sh" ] && "$BASE_DIR/rollback.sh" >/dev/null 2>&1; then
    sleep 1
    RB_RESP=$(curl -s --max-time 2 http://localhost:8092/ || true)
    # Возвращаем обратно на green, если работает
    "$BASE_DIR/rollback.sh" >/dev/null 2>&1 || true
    if [[ "$RB_RESP" == *'"version":"v1"'* && "$RB_RESP" == *'"slot":"blue"'* ]]; then
        pass "Задача 2: ./rollback.sh успешно откатывает трафик на blue (v1)"
    else
        fail "Задача 2: после ./rollback.sh ожидался slot=blue, version=v1 (получено: '${RB_RESP:-пусто}')"
    fi
else
    fail "Задача 2: ./rollback.sh не исполняемый или завершился с ошибкой"
fi

# Задача 3: deploy.yml содержит concurrency, permissions и timeout-minutes
WF="$BASE_DIR/.github/workflows/deploy.yml"
if grep -q "concurrency:" "$WF" && grep -q "permissions:" "$WF" && grep -q "timeout-minutes:" "$WF"; then
    pass "Задача 3: .github/workflows/deploy.yml содержит concurrency, permissions и timeout-minutes"
else
    fail "Задача 3: проверь concurrency, permissions и timeout-minutes в .github/workflows/deploy.yml"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

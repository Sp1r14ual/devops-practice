#!/bin/bash

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 04c: Docker Compose Debugging ==="
echo ""

# Задача 1: env_file указывает на app.env
if grep -q "app.env" "$BASE_DIR/docker-compose.yml" && ! grep -q "wrong.env" "$BASE_DIR/docker-compose.yml"; then
    pass "Задача 1: env_file настроен на ./app.env"
else
    fail "Задача 1: замени ./wrong.env на ./app.env в docker-compose.yml"
fi

# Задача 2: config/settings.conf — обычный файл с MODE=prod
if [ -f "$BASE_DIR/config/settings.conf" ] && [ ! -d "$BASE_DIR/config/settings.conf" ] && grep -q "MODE=prod" "$BASE_DIR/config/settings.conf"; then
    pass "Задача 2: config/settings.conf является файлом и содержит MODE=prod"
else
    fail "Задача 2: config/settings.conf должен быть файлом (не директорией!) с текстом MODE=prod"
fi

# Задача 3: http://localhost:8090/ отвечает status=ok, mode=prod
RESP=$(curl -s --max-time 2 http://localhost:8090/ || true)
if [[ "$RESP" == *'"status":"ok"'* && "$RESP" == *'"mode":"prod"'* ]]; then
    pass "Задача 3: ENTRYPOINT + command исправлены, app отвечает $RESP"
else
    fail "Задача 3: http://localhost:8090/ не вернул ожидаемый JSON (получено: '${RESP:-пусто}')"
fi

# Задача 4: debug-tools в профиле debug и не запущен по умолчанию
DBG_STATUS=$(docker inspect lab04c-debug --format '{{.State.Status}}' 2>/dev/null || echo "absent")
if grep -qE "profiles:\s*\[.*debug.*\]|-\s*debug" "$BASE_DIR/docker-compose.yml" && [[ "$DBG_STATUS" == "absent" || "$DBG_STATUS" == "exited" ]]; then
    pass "Задача 4: debug-tools вынесен в профиль debug и не конфликтует по порту"
else
    fail "Задача 4: добавь profiles: [\"debug\"] для debug-tools и переподними стек (сейчас debug status='$DBG_STATUS')"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

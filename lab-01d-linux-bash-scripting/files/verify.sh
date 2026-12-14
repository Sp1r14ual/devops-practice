#!/bin/bash

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 01d: Автоматизация на Bash ==="
echo ""

# Задача 1: greet.sh падает без аргумента и корректно печатает имя и файл с пробелом
OUT_OK=$(/opt/scripts/greet.sh "Alice" 2>/dev/null || true)
/opt/scripts/greet.sh >/dev/null 2>&1
RC_EMPTY=$?
if [[ "$RC_EMPTY" -ne 0 && "$OUT_OK" == *"Hello, Alice!"* && "$OUT_OK" == *"initial report"* ]]; then
    pass "Задача 1: кавычки, аргумент \$1 и имя файла с пробелом в greet.sh исправлены"
else
    fail "Задача 1: проверь проверку \$1 (rc_empty=$RC_EMPTY), двойные кавычки и кавычки вокруг \$REPORT (вывод: '$OUT_OK')"
fi

# Задача 2: split_streams.sh разделяет stdout и stderr
/opt/scripts/split_streams.sh >/dev/null 2>&1 || true
if grep -q "INFO: processed 42 records" /var/log/job.out 2>/dev/null \
   && ! grep -q "ERROR:" /var/log/job.out 2>/dev/null \
   && grep -q "ERROR: transient timeout" /var/log/job.err 2>/dev/null; then
    pass "Задача 2: потоки stdout и stderr разделены в /var/log/job.out и /var/log/job.err"
else
    fail "Задача 2: проверь перенаправления 1> /var/log/job.out и 2> /var/log/job.err в split_streams.sh"
fi

# Задача 3: check_targets.sh с trap и while read
if /opt/scripts/check_targets.sh >/dev/null 2>&1 \
   && [ ! -f /tmp/check.lock ] \
   && grep -qx "alpha" /var/log/targets_ok.txt 2>/dev/null \
   && grep -qx "gamma" /var/log/targets_ok.txt 2>/dev/null \
   && ! grep -qx "beta" /var/log/targets_ok.txt 2>/dev/null \
   && grep -q "trap" /opt/scripts/check_targets.sh; then
    pass "Задача 3: check_targets.sh использует trap, функцию и цикл while read"
else
    fail "Задача 3: проверь trap cleanup EXIT, отсутствие /tmp/check.lock и содержимое /var/log/targets_ok.txt (alpha, gamma)"
fi

# Задача 4: APP_ENV=staging экспортируется в новой login-оболочке
ENV_VAL=$(bash -lc 'echo "${APP_ENV:-}"' 2>/dev/null || true)
if [[ "$ENV_VAL" == "staging" ]]; then
    pass "Задача 4: переменная окружения APP_ENV=staging доступна в новой login-сессии"
else
    fail "Задача 4: bash -lc 'echo \$APP_ENV' вернул '${ENV_VAL:-пусто}' (настрой /etc/profile.d/app_env.sh)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

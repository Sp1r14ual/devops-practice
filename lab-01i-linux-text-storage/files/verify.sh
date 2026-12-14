#!/bin/bash

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 01i: Текст (sed/awk), xargs/tee, inode и FHS ==="
echo ""

# Задача 1: большие логи (>500k) удалены и перечислены в removed_logs.txt, маленькие остались
BIG_LEFT=$(find /opt/artifacts -name "*.log" -size +500k | wc -l)
SMALL_LEFT=$(find /opt/artifacts -name "keep_*.log" | wc -l)
REM="/root/answers/removed_logs.txt"
if [[ "$BIG_LEFT" -eq 0 && "$SMALL_LEFT" -eq 2 ]] \
   && grep -q "old_api.log" "$REM" 2>/dev/null \
   && grep -q "old_worker.log" "$REM" 2>/dev/null \
   && grep -q "old_cron.log" "$REM" 2>/dev/null; then
    pass "Задача 1: крупные логи найдены, зафиксированы через tee и удалены через xargs"
else
    fail "Задача 1: проверь удаление >500k в /opt/artifacts (осталось больших: $BIG_LEFT, маленьких: $SMALL_LEFT) и $REM"
fi

# Задача 2: sed заменил http:// на https:// и убрал комментарии; awk посчитал сумму 1000
EP="/etc/app/endpoints.conf"
SUM_VAL=$(grep -E "^SUM_MS=" /root/answers/orders_stats.txt 2>/dev/null | cut -d= -f2 | tr -d ' \r' || true)
if ! grep -q "http://" "$EP" && ! grep -q "^#" "$EP" && grep -q "https://auth.internal" "$EP" && [[ "$SUM_VAL" == "1000" ]]; then
    pass "Задача 2: sed обновил endpoints.conf, awk верно посчитал SUM_MS=1000"
else
    fail "Задача 2: проверь /etc/app/endpoints.conf (без http:// и #) и SUM_MS=1000 в /root/answers/orders_stats.txt (сейчас '$SUM_VAL')"
fi

# Задача 3: sess_* удалены из /var/spool/sessions
SESS_LEFT=$(find /var/spool/sessions -name "sess_*" | wc -l)
if [[ "$SESS_LEFT" -eq 0 ]]; then
    pass "Задача 3: 2000 мелких файлов-сессий очищены, inode освобождены"
else
    fail "Задача 3: в /var/spool/sessions всё ещё осталось $SESS_LEFT файлов sess_*"
fi

# Задача 4: fhs.txt
FHS="/root/answers/fhs.txt"
CD_T=$(grep -E "^CD_TYPE=" "$FHS" 2>/dev/null | cut -d= -f2 | tr -d ' \r' | tr '[:upper:]' '[:lower:]' || true)
CFG_D=$(grep -E "^CONFIGS_DIR=" "$FHS" 2>/dev/null | cut -d= -f2 | tr -d ' \r' || true)
LOG_D=$(grep -E "^LOGS_DIR=" "$FHS" 2>/dev/null | cut -d= -f2 | tr -d ' \r' || true)
if [[ "$CD_T" == "builtin" && "$CFG_D" == "/etc" && "$LOG_D" == "/var/log" ]]; then
    pass "Задача 4: тип команды cd (builtin) и каталоги FHS (/etc, /var/log) указаны верно"
else
    fail "Задача 4: проверь /root/answers/fhs.txt (CD_TYPE=builtin, CONFIGS_DIR=/etc, LOGS_DIR=/var/log)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

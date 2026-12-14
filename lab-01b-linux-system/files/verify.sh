#!/bin/bash

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 01b: Linux (Процессы, CRLF, архивы и Cron) ==="
echo ""

# Задача 1: cpu_spinner.py остановлен, worker.py отвечает на :8080/status
if pgrep -f "/opt/app/cpu_spinner.py" >/dev/null 2>&1; then
    fail "Задача 1: процесс cpu_spinner.py всё ещё запущен"
else
    RESP=$(curl -s --max-time 2 http://localhost:8080/status | tr -d '\r\n' || true)
    if [[ "$RESP" == "worker-ok" ]]; then
        pass "Задача 1: паразитный процесс остановлен, worker.py отвечает 'worker-ok'"
    else
        fail "Задача 1: http://localhost:8080/status не вернул 'worker-ok' (получено: '${RESP:-пусто}')"
    fi
fi

# Задача 2: deploy-check работает, без CRLF, симлинк исправлен
OUT=$(deploy-check 2>&1 || true)
if [[ "$OUT" == "DEPLOY_CHECK_OK" ]] && ! grep -q $'\r' /opt/tools/deploy_check.sh; then
    pass "Задача 2: симлинк deploy-check и переводы строк (LF) исправлены"
else
    fail "Задача 2: команда deploy-check не вернула 'DEPLOY_CHECK_OK' (вывод: '$OUT')"
fi

# Задача 3: старые tmp_*.job удалены, active_*.job остались, manifest.json распакован, version.txt = 2.4.1
TMP_CNT=$(find /var/spool/jobs -maxdepth 1 -name "tmp_*.job" | wc -l)
ACT_CNT=$(find /var/spool/jobs -maxdepth 1 -name "active_*.job" | wc -l)
VER=$(cat /root/answers/version.txt 2>/dev/null | tr -d ' \r\n' || true)
if [[ "$TMP_CNT" -eq 0 && "$ACT_CNT" -eq 5 && -f /opt/releases/manifest.json && "$VER" == "2.4.1" ]]; then
    pass "Задача 3: старые файлы очищены, active_*.job сохранены, релиз распакован (version=$VER)"
else
    fail "Задача 3: проверь очистку /var/spool/jobs (tmp=$TMP_CNT, active=$ACT_CNT), /opt/releases/manifest.json и /root/answers/version.txt ('$VER')"
fi

# Задача 4: cron-файл содержит пользователя root, /var/log/reports/health.log создан и содержит worker-ok
CRON_OK=false
if grep -qE '^\*/5 \* \* \* \*[[:space:]]+root[[:space:]]+/opt/scripts/health_report\.sh' /etc/cron.d/health-report; then
    CRON_OK=true
fi
if $CRON_OK && grep -q "status=worker-ok" /var/log/reports/health.log 2>/dev/null; then
    pass "Задача 4: /etc/cron.d/health-report исправлен и отчёт записан в /var/log/reports/health.log"
else
    fail "Задача 4: проверь поле пользователя (root) в /etc/cron.d/health-report и наличие 'status=worker-ok' в /var/log/reports/health.log"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

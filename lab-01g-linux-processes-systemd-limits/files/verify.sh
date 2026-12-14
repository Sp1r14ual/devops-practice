#!/bin/bash

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 01g: Сигналы, зомби, systemd, время и лимиты ==="
echo ""

# Задача 1: config_daemon.py сохранил тот же PID, принял SIGHUP (MODE=reload_ok), а stubborn.py убит
ORIG_PID=$(cat /var/run/config_daemon.pid 2>/dev/null || true)
CURR_PID=$(pgrep -f "/opt/app/config_daemon.py" | head -n1 || true)
MODE_VAL=$(cat /var/run/daemon_mode.txt 2>/dev/null | tr -d ' \r\n' || true)
if [[ -n "$ORIG_PID" && "$ORIG_PID" == "$CURR_PID" && "$MODE_VAL" == "reload_ok" ]] \
   && ! pgrep -f "/opt/app/stubborn.py" >/dev/null 2>&1; then
    pass "Задача 1: config_daemon перечитал конфиг по SIGHUP (PID=$CURR_PID), stubborn.py завершён"
else
    fail "Задача 1: проверь daemon_mode='$MODE_VAL' (ожидалось reload_ok без смены PID $ORIG_PID!=$CURR_PID) и завершение stubborn.py"
fi

# Задача 2: zombie_ppid.txt содержит исходный PPID зомби, а зомби-процессов больше нет
EXP_ZPPID=$(cat /var/run/zombie_maker.pid 2>/dev/null | tr -d ' \r\n' || true)
ANS_ZPPID=$(cat /root/answers/zombie_ppid.txt 2>/dev/null | tr -d ' \r\n' || true)
Z_LEFT=$(ps -eo stat= | grep -c "^Z" || true)
if [[ "$ANS_ZPPID" == "$EXP_ZPPID" && "$Z_LEFT" -eq 0 ]]; then
    pass "Задача 2: родитель зомби-процессов (PPID=$EXP_ZPPID) найден и остановлен, зомби нет"
else
    fail "Задача 2: ожидался PPID=$EXP_ZPPID в /root/answers/zombie_ppid.txt (сейчас '$ANS_ZPPID') и 0 зомби (сейчас $Z_LEFT)"
fi

# Задача 3: myapp.service и limits.d/99-app.conf
UNIT="/etc/systemd/system/myapp.service"
LIM="/etc/security/limits.d/99-app.conf"
if grep -qE "^User=devops$" "$UNIT" \
   && grep -qE "^ExecStart=/usr/bin/python3 /opt/app/myapp\.py$" "$UNIT" \
   && grep -qE "^Restart=on-failure$" "$UNIT" \
   && grep -qE "^LimitNOFILE=65536$" "$UNIT" \
   && grep -qE "devops[[:space:]]+(soft|hard|-)[[:space:]]+nofile[[:space:]]+65536" "$LIM" 2>/dev/null; then
    pass "Задача 3: myapp.service и limits.d/99-app.conf настроены корректно"
else
    fail "Задача 3: проверь User=devops, ExecStart, Restart=on-failure, LimitNOFILE=65536 в $UNIT и nofile 65536 в $LIM"
fi

# Задача 4: TZ=UTC и mem_total.txt
TZ_NOW=$(date +%Z)
EXP_MEM=$(free -m | awk '/^Mem:/ {print $2}')
ANS_MEM=$(cat /root/answers/mem_total.txt 2>/dev/null | tr -d ' \r\n' || true)
if [[ "$TZ_NOW" == "UTC" && "$ANS_MEM" == "$EXP_MEM" ]]; then
    pass "Задача 4: часовой пояс UTC и общий объём RAM (${EXP_MEM} МБ) определены верно"
else
    fail "Задача 4: текущая TZ='$TZ_NOW' (ожидалось UTC) и /root/answers/mem_total.txt='$ANS_MEM' (ожидалось $EXP_MEM)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

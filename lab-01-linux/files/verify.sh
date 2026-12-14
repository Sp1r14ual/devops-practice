#!/bin/bash

PASS=0
FAIL=0

pass() {
    echo "[PASS] $1"
    PASS=$((PASS + 1))
}

fail() {
    echo "[FAIL] $1"
    FAIL=$((FAIL + 1))
}

echo "=== Проверка Lab 01: Linux & Troubleshooting ==="
echo ""

# Задача 1: rogue.py остановлен, server.py запущен и отвечает на localhost:8080
if pgrep -f "/opt/app/rogue.py" >/dev/null 2>&1; then
    fail "Задача 1: процесс rogue.py всё ещё работает"
else
    RESP=$(curl -s --max-time 2 http://localhost:8080 || true)
    if [[ "$RESP" == "App is healthy!" ]]; then
        pass "Задача 1: порт 8080 освобождён, основное приложение отвечает 'App is healthy!'"
    else
        fail "Задача 1: http://localhost:8080 не вернул 'App is healthy!' (получено: '${RESP:-пусто}')"
    fi
fi

# Задача 2: leak.py остановлен (удалённый файл освобождён)
if pgrep -f "/opt/app/leak.py" >/dev/null 2>&1; then
    fail "Задача 2: процесс leak.py всё ещё держит удалённый файл (проверь lsof +L1)"
else
    pass "Задача 2: процесс с утечкой файлового дескриптора завершён"
fi

# Задача 3: права на backup.sh, /var/backups/app, /etc/app/config.conf и наличие бэкапа от devops
if [ ! -x /opt/scripts/backup.sh ]; then
    fail "Задача 3: /opt/scripts/backup.sh не имеет прав на выполнение (+x)"
elif [ ! -f /var/backups/app/config.conf.bak ]; then
    fail "Задача 3: файл бэкапа /var/backups/app/config.conf.bak не найден"
elif ! su - devops -c "/opt/scripts/backup.sh" >/dev/null 2>&1; then
    fail "Задача 3: скрипт не выполняется успешно от пользователя devops (проверь права на /etc/app/config.conf, /var/backups/app и путь в скрипте)"
else
    OWNER=$(stat -c '%U' /var/backups/app/config.conf.bak)
    if [[ "$OWNER" == "devops" ]]; then
        pass "Задача 3: скрипт backup.sh работает от пользователя devops и создаёт бэкап"
    else
        fail "Задача 3: владелец бэкапа должен быть devops (сейчас: $OWNER)"
    fi
fi

# Задача 4: ответы по логам в /root/answers/task4.txt
ANS4="/root/answers/task4.txt"
if [ ! -f "$ANS4" ]; then
    fail "Задача 4: файл $ANS4 не найден"
else
    COUNT_502=$(grep -E "^502_COUNT=" "$ANS4" | cut -d= -f2 | tr -d ' \r')
    TOP_IP=$(grep -E "^TOP_IP=" "$ANS4" | cut -d= -f2 | tr -d ' \r')
    if [[ "$COUNT_502" == "43" && "$TOP_IP" == "10.10.1.50" ]]; then
        pass "Задача 4: разбор access.log выполнен верно (502_COUNT=43, TOP_IP=10.10.1.50)"
    else
        fail "Задача 4: неверные значения в $ANS4 (ожидалось 502_COUNT=43 и TOP_IP=10.10.1.50, сейчас: '${COUNT_502:-?}' и '${TOP_IP:-?}')"
    fi
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."

if [ "$FAIL" -eq 0 ]; then
    echo "Отличная работа! Lab 01 полностью выполнена."
    exit 0
else
    exit 1
fi

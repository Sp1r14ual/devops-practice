#!/bin/bash

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 01f: Пользователи, sudo, спецбиты, ACL и Capabilities ==="
echo ""

# Задача 1: deployer в группе ops + sudo без пароля на /opt/scripts/reload_app.sh
SUDO_OUT=$(su - deployer -c "sudo -n /opt/scripts/reload_app.sh" 2>/dev/null || true)
if id -nG deployer | grep -qw "ops" && visudo -c >/dev/null 2>&1 && [[ "$SUDO_OUT" == "RELOAD_OK" ]]; then
    pass "Задача 1: deployer состоит в ops и выполняет reload_app.sh через sudo без пароля"
else
    fail "Задача 1: проверь группу ops для deployer и /etc/sudoers.d/deployer (права 0440, visudo -c)"
fi

# Задача 2: /var/shared (группа ops, права 3770 — SGID + Sticky bit) и umask 027 для deployer
SHARED_GRP=$(stat -c '%G' /var/shared)
SHARED_MODE=$(stat -c '%a' /var/shared)
UMASK_VAL=$(su - deployer -c "bash -i -c 'umask'" 2>/dev/null | tr -d ' \r\n' || true)
if [[ "$SHARED_GRP" == "ops" && ( "$SHARED_MODE" == "3770" || "$SHARED_MODE" == "3775" || "$SHARED_MODE" == "3777" ) && "$UMASK_VAL" == "0027" ]]; then
    pass "Задача 2: /var/shared (SGID+Sticky, mode=$SHARED_MODE, group=ops) и umask=0027 настроены"
else
    fail "Задача 2: проверь /var/shared (group=$SHARED_GRP, mode=$SHARED_MODE; ожидалось ops и 3770/3775) и umask 027 в ~deployer/.bashrc (сейчас: '$UMASK_VAL')"
fi

# Задача 3: ACL для auditor на чтение /etc/app/secret.db, владелец остаётся root:root
ACL_LINE=$(getfacl -p /etc/app/secret.db 2>/dev/null | grep -E "^user:auditor:r--" || true)
OWNER=$(stat -c '%U:%G' /etc/app/secret.db)
AUD_READ=$(su - auditor -c "cat /etc/app/secret.db" 2>/dev/null || true)
if [[ -n "$ACL_LINE" && "$OWNER" == "root:root" && "$AUD_READ" == *"DB_MASTER_KEY"* ]]; then
    pass "Задача 3: ACL user:auditor:r-- на /etc/app/secret.db настроен (владелец root:root)"
else
    fail "Задача 3: проверь setfacl -m u:auditor:r /etc/app/secret.db (acl='$ACL_LINE', owner='$OWNER')"
fi

# Задача 4: cap_net_bind_service на /opt/bin/py-web и реальный bind на порт 80 от deployer
CAP_OUT=$(getcap /opt/bin/py-web 2>/dev/null || true)
BIND_TEST=$(su - deployer -c '/opt/bin/py-web -c "import socket; s=socket.socket(); s.bind((\"0.0.0.0\", 80)); s.close(); print(\"BIND80_OK\")"' 2>/dev/null || true)
if [[ "$CAP_OUT" == *"cap_net_bind_service=ep"* && "$BIND_TEST" == "BIND80_OK" ]]; then
    pass "Задача 4: /opt/bin/py-web имеет cap_net_bind_service=ep и биндит порт 80 от deployer"
else
    fail "Задача 4: проверь setcap cap_net_bind_service=+ep /opt/bin/py-web (getcap='$CAP_OUT', test='$BIND_TEST')"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

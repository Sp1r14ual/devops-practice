#!/bin/bash

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 01h: SSH, SCP, Hardening и nftables ==="
echo ""

# Задача 1: права 700 на /root/.ssh и 600 на /root/.ssh/id_ed25519
P_DIR=$(stat -c '%a' /root/.ssh)
P_KEY=$(stat -c '%a' /root/.ssh/id_ed25519 2>/dev/null || echo "000")
if [[ "$P_DIR" == "700" && "$P_KEY" == "600" ]]; then
    pass "Задача 1: права на /root/.ssh (700) и приватный ключ (600) исправлены"
else
    fail "Задача 1: ожидались права 700 на /root/.ssh (сейчас $P_DIR) и 600 на id_ed25519 (сейчас $P_KEY)"
fi

# Задача 2: алиас prod-app в ~/.ssh/config работает, release.txt скопирован через scp
HOST_OUT=$(ssh -o BatchMode=yes -o StrictHostKeyChecking=accept-new prod-app hostname 2>/dev/null || true)
REL_OUT=$(ssh -o BatchMode=yes -o StrictHostKeyChecking=accept-new prod-app "cat /home/ops/release.txt" 2>/dev/null || true)
if [[ "$HOST_OUT" == "prod-srv" && "$REL_OUT" == "release=v2.0" ]]; then
    pass "Задача 2: SSH-алиас prod-app работает и /home/ops/release.txt доставлен через scp"
else
    fail "Задача 2: проверь /root/.ssh/config (Host prod-app) и скопируй /opt/deploy/release.txt на prod-app:/home/ops/ (host='$HOST_OUT')"
fi

# Задача 3: sshd_config hardening (PasswordAuthentication no, PermitRootLogin no)
SSHD_CONF=$(ssh -o BatchMode=yes prod-app "cat /etc/ssh/sshd_config" 2>/dev/null || true)
if echo "$SSHD_CONF" | grep -qE "^PermitRootLogin[[:space:]]+no" \
   && echo "$SSHD_CONF" | grep -qE "^PasswordAuthentication[[:space:]]+no"; then
    pass "Задача 3: sshd_config защищён (PermitRootLogin no, PasswordAuthentication no)"
else
    fail "Задача 3: в /etc/ssh/sshd_config на prod-srv должны быть PermitRootLogin no и PasswordAuthentication no"
fi

# Задача 4: порт 8080 доступен, а порт 9999 заблокирован nftables
R8080=$(curl -s --max-time 2 http://prod-srv:8080/ || true)
R9999=$(curl -s --max-time 2 http://prod-srv:9999/ || true)
if [[ "$R8080" == "APP_8080_OK" && -z "$R9999" ]]; then
    pass "Задача 4: nftables разрешает порт 8080 и блокирует порт 9999"
else
    fail "Задача 4: ожидалось 8080='APP_8080_OK' (получено '$R8080') и блокировка 9999 (получено '$R9999')"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

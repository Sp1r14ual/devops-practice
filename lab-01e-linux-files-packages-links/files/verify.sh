#!/bin/bash

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 01e: Пакеты, ссылки, tar и fstab ==="
echo ""

# Задача 1: пакет hello-devops установлен и версия записана
PKG_VER=$(dpkg-query -W -f='${Version}' hello-devops 2>/dev/null || true)
ANS_VER=$(cat /root/answers/pkg_ver.txt 2>/dev/null | tr -d ' \r\n' || true)
if [[ "$PKG_VER" == "1.4.2" && "$ANS_VER" == "1.4.2" ]] && command -v hello-devops >/dev/null 2>&1; then
    pass "Задача 1: пакет hello-devops (1.4.2) установлен через dpkg и версия записана"
else
    fail "Задача 1: установи /opt/packages/hello-devops_1.4.2_all.deb (dpkg -i) и запиши 1.4.2 в /root/answers/pkg_ver.txt"
fi

# Задача 2: жёсткая ссылка hard.txt (тот же inode), мягкая ссылка soft.txt (symlink) и inode.txt
INODE_ORIG=$(stat -c '%i' /opt/data/origin.txt 2>/dev/null || echo "")
INODE_HARD=$(stat -c '%i' /opt/data/hard.txt 2>/dev/null || echo "")
ANS_INODE=$(cat /root/answers/inode.txt 2>/dev/null | tr -d ' \r\n' || true)
if [[ -n "$INODE_ORIG" && "$INODE_ORIG" == "$INODE_HARD" && ! -L /opt/data/hard.txt ]] \
   && [ -L /opt/data/soft.txt ] && [[ "$ANS_INODE" == "$INODE_ORIG" ]]; then
    pass "Задача 2: жёсткая (inode=$INODE_ORIG) и символическая ссылки созданы верно"
else
    fail "Задача 2: проверь /opt/data/hard.txt (hard link), /opt/data/soft.txt (symlink) и /root/answers/inode.txt"
fi

# Задача 3: tar.bz2 архив и его содержимое в archive_list.txt
if [ -f /var/backups/configs.tar.bz2 ] && tar -tjf /var/backups/configs.tar.bz2 >/dev/null 2>&1 \
   && grep -q "app.conf" /root/answers/archive_list.txt 2>/dev/null \
   && grep -q "db.conf" /root/answers/archive_list.txt 2>/dev/null; then
    pass "Задача 3: архив /var/backups/configs.tar.bz2 (bzip2) создан и его список сохранён"
else
    fail "Задача 3: создай /var/backups/configs.tar.bz2 (tar -cjf) и запиши вывод tar -tjf в /root/answers/archive_list.txt"
fi

# Задача 4: /etc/fstab исправлен, /root/answers/fstab_ro.txt == ro
RO_OPT=$(cat /root/answers/fstab_ro.txt 2>/dev/null | tr -d ' \r\n' || true)
if grep -qE "UUID=1111-2222-3333[[:space:]]+/mnt/data[[:space:]]+ext4[[:space:]]+defaults,nofail" /etc/fstab 2>/dev/null \
   && [[ "$RO_OPT" == "ro" ]]; then
    pass "Задача 4: /etc/fstab исправлен (ext4, defaults,nofail) и опция ro указана"
else
    fail "Задача 4: проверь /etc/fstab (ext4, defaults,nofail) и /root/answers/fstab_ro.txt (ожидалось 'ro')"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1

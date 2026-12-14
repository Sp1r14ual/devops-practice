#!/bin/bash
set -e
mkdir -p /root/.ssh
if [ -f /tmp/raw_id_ed25519 ]; then
    cp /tmp/raw_id_ed25519 /root/.ssh/id_ed25519
    # Задача 1: намеренно ломаем права на .ssh и приватный ключ!
    chmod 777 /root/.ssh
    chmod 644 /root/.ssh/id_ed25519
fi
exec sleep infinity

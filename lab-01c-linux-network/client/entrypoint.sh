#!/bin/bash
set -e
# Задача 1: намеренно ломаем резолвинг api-svc через /etc/hosts
if ! grep -q "api-svc" /etc/hosts; then
    echo "127.0.0.1 api-svc" >> /etc/hosts
fi
exec sleep infinity

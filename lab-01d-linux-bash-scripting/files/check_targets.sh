#!/bin/bash
set -euo pipefail

# Задача 3:
# 1) Напиши функцию cleanup() и повесь trap cleanup EXIT, чтобы /tmp/check.lock всегда удалялся при выходе
# 2) Сделай цикл while IFS=: read -r name status по файлу /etc/app/targets.txt:
#    - вызови функцию log_item "$name" "$status"
#    - запиши в /var/log/targets_ok.txt только имена (name), у которых status == "ok"

LOCK="/tmp/check.lock"
touch "$LOCK"
: > /var/log/targets_ok.txt

log_item() {
    local svc="$1"
    local st="$2"
    if [[ "$st" == "ok" ]]; then
        echo "$svc" >> /var/log/targets_ok.txt
    fi
}

echo "TODO: реализуй trap и цикл while read"
exit 1

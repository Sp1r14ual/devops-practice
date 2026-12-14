#!/bin/bash
set -e

# Запускаем процессы-проблемы в фоне, только если они ещё не запущены
if ! pgrep -f "/opt/app/rogue.py" >/dev/null 2>&1; then
    nohup python3 /opt/app/rogue.py >/dev/null 2>&1 &
fi

if ! pgrep -f "/opt/app/leak.py" >/dev/null 2>&1; then
    nohup python3 /opt/app/leak.py >/dev/null 2>&1 &
fi

exec sleep infinity

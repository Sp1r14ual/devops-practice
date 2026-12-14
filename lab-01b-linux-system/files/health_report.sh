#!/bin/bash
set -e
# Ошибка 1: директория /var/log/reports не создана!
# Ошибка 2: используется неполный путь к curl без гарантии PATH в cron, но главное — папка отсутствует
DATE=$(date +%Y-%m-%d)
STATUS=$(/usr/bin/curl -s http://localhost:8080/status || echo "down")
echo "$DATE status=$STATUS" >> /var/log/reports/health.log

#!/bin/bash
# Задача 3: скрипт ходит на /redirect-health, но curl не следует за 302 редиректом и не падает при ошибках!
BODY=$(curl -s http://api-svc:8000/redirect-health)
echo "$BODY"

#!/bin/bash
echo "Генерация 30 запросов на http://localhost:8086/..."
for i in $(seq 1 30); do
    curl -s -o /dev/null -w "req $i -> HTTP %{http_code}\n" http://localhost:8086/
    sleep 0.2
done

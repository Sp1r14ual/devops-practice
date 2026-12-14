#!/bin/bash
echo "Генерация 15 запросов на http://localhost:8097/checkout..."
for i in $(seq 1 15); do
    curl -s -o /dev/null -w "req $i -> HTTP %{http_code}, time=%{time_total}s\n" http://localhost:8097/checkout
done

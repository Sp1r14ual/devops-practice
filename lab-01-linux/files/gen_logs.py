#!/usr/bin/env python3
"""Генератор детерминированного nginx access.log для Задания 4."""

import sys

out_path = sys.argv[1]

lines = []
# 10.10.1.50 сделает больше всего запросов (85)
for i in range(85):
    lines.append(f'10.10.1.50 - - [03/Dec/2026:12:00:{i%60:02d} +0000] "GET /api/items HTTP/1.1" 200 512 "-" "curl/8.5.0"\n')

# 192.168.10.14 даст 37 ошибок 502
for i in range(37):
    lines.append(f'192.168.10.14 - - [03/Dec/2026:12:01:{i%60:02d} +0000] "POST /api/pay HTTP/1.1" 502 157 "-" "Mozilla/5.0"\n')

# 172.16.0.9 даст 20 ошибок 404 и 30 ответов 200 (всего 50)
for i in range(20):
    lines.append(f'172.16.0.9 - - [03/Dec/2026:12:02:{i%60:02d} +0000] "GET /missing HTTP/1.1" 404 162 "-" "Mozilla/5.0"\n')
for i in range(30):
    lines.append(f'172.16.0.9 - - [03/Dec/2026:12:03:{i%60:02d} +0000] "GET /health HTTP/1.1" 200 16 "-" "kube-probe/1.30"\n')

# 10.10.2.7 даст 6 ошибок 502 и 15 ответов 500
for i in range(6):
    lines.append(f'10.10.2.7 - - [03/Dec/2026:12:04:{i%60:02d} +0000] "GET /api/orders HTTP/1.1" 502 157 "-" "axios/1.6"\n')
for i in range(15):
    lines.append(f'10.10.2.7 - - [03/Dec/2026:12:05:{i%60:02d} +0000] "GET /api/orders HTTP/1.1" 500 204 "-" "axios/1.6"\n')

with open(out_path, "w", encoding="utf-8") as f:
    f.writelines(lines)

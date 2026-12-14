#!/usr/bin/env python3
"""Забытый старый процесс, который занял порт 8080 и мешает основному приложению."""

import socket
import time

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(("0.0.0.0", 8080))
sock.listen(5)

while True:
    try:
        conn, _ = sock.accept()
        conn.sendall(b"HTTP/1.1 503 Service Unavailable\r\nContent-Length: 21\r\n\r\nOld rogue process!\n")
        conn.close()
    except Exception:
        time.sleep(1)

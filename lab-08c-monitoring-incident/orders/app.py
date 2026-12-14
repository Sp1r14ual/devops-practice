#!/usr/bin/env python3
"""Сервис orders: проверяет связь с Redis и отдаёт метрики Prometheus."""

import os
import socket
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

LOCK = threading.Lock()
ERR_COUNT = 0
OK_COUNT = 0


def check_redis() -> bool:
    host = os.environ.get("REDIS_HOST", "redis")
    port = int(os.environ.get("REDIS_PORT", "6379"))
    try:
        with socket.create_connection((host, port), timeout=1.5) as s:
            s.sendall(b"*1\r\n$4\r\nPING\r\n")
            resp = s.recv(64)
            return b"+PONG" in resp
    except Exception as exc:
        print(f"ERROR: failed to connect to redis at {host}:{port}: {exc}", flush=True)
        return False


class OrdersHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        global ERR_COUNT, OK_COUNT
        if self.path == "/metrics":
            up = 1 if check_redis() else 0
            with LOCK:
                ok, err = OK_COUNT, ERR_COUNT
            body = (
                "# HELP orders_redis_connected Whether orders service can reach Redis\n"
                "# TYPE orders_redis_connected gauge\n"
                f"orders_redis_connected {up}\n"
                "# HELP orders_requests_total Orders requests\n"
                "# TYPE orders_requests_total counter\n"
                f'orders_requests_total{{status="200"}} {ok}\n'
                f'orders_requests_total{{status="503"}} {err}\n'
            ).encode("utf-8")
            self._send(200, body, "text/plain; version=0.0.4")
            return

        if check_redis():
            with LOCK:
                OK_COUNT += 1
            self._send(200, b'{"order":"created","cache":"redis-ok"}\n')
        else:
            with LOCK:
                ERR_COUNT += 1
            self._send(503, b'{"error":"redis unavailable"}\n')

    def _send(self, code, body, ctype="application/json"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    print("lab08c-orders listening on 0.0.0.0:8001", flush=True)
    HTTPServer(("0.0.0.0", 8001), OrdersHandler).serve_forever()

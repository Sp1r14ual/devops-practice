#!/usr/bin/env python3
"""Тестовый сервис с /metrics для Prometheus и симуляцией инцидента."""

import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

LOCK = threading.Lock()
COUNTERS = {"200": 0, "500": 0}


class MetricsApp(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/metrics":
            with LOCK:
                c200 = COUNTERS["200"]
                c500 = COUNTERS["500"]
            body = (
                "# HELP app_requests_total Total HTTP requests\n"
                "# TYPE app_requests_total counter\n"
                f'app_requests_total{{code="200"}} {c200}\n'
                f'app_requests_total{{code="500"}} {c500}\n'
            ).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; version=0.0.4")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        chaos = os.environ.get("CHAOS_MODE", "false").lower() == "true"
        if chaos:
            with LOCK:
                COUNTERS["500"] += 1
            print("ERROR: db_pool_exhausted — failed to process request!", flush=True)
            body = b'{"error": "internal server error"}\n'
            self.send_response(500)
        else:
            with LOCK:
                COUNTERS["200"] += 1
            body = b'{"status": "ok"}\n'
            self.send_response(200)

        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    print("lab08-app listening on 0.0.0.0:8000", flush=True)
    HTTPServer(("0.0.0.0", 8000), MetricsApp).serve_forever()

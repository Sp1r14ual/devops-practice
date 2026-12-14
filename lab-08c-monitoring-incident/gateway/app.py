#!/usr/bin/env python3
"""API Gateway: проксирует /order в сервис orders и отдаёт метрики."""

import os
import threading
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

LOCK = threading.Lock()
COUNTERS = {"200": 0, "502": 0}


class GatewayHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/metrics":
            with LOCK:
                c200, c502 = COUNTERS["200"], COUNTERS["502"]
            body = (
                "# HELP gateway_requests_total Gateway HTTP requests\n"
                "# TYPE gateway_requests_total counter\n"
                f'gateway_requests_total{{status="200"}} {c200}\n'
                f'gateway_requests_total{{status="502"}} {c502}\n'
            ).encode("utf-8")
            self._send(200, body, "text/plain; version=0.0.4")
            return

        orders_url = os.environ.get("ORDERS_URL", "http://orders:8001")
        try:
            with urllib.request.urlopen(f"{orders_url}/order", timeout=2) as resp:
                data = resp.read()
                with LOCK:
                    COUNTERS["200"] += 1
                self._send(200, data)
        except Exception as exc:
            print(f"ERROR: upstream orders failed: {exc}", flush=True)
            with LOCK:
                COUNTERS["502"] += 1
            self._send(502, b'{"error":"upstream orders failure"}\n')

    def _send(self, code, body, ctype="application/json"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    print("lab08c-gateway listening on 0.0.0.0:8000", flush=True)
    HTTPServer(("0.0.0.0", 8000), GatewayHandler).serve_forever()

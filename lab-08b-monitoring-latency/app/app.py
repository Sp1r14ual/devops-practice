#!/usr/bin/env python3
"""Сервис с Prometheus Histogram метрикой http_request_duration_seconds."""

import os
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

LOCK = threading.Lock()
BUCKETS = [0.05, 0.1, 0.25, 0.5, 1.0, 2.5]
BUCKET_COUNTS = {b: 0 for b in BUCKETS}
INF_COUNT = 0
DURATION_SUM = 0.0
DURATION_COUNT = 0


def observe_duration(dur: float):
    global INF_COUNT, DURATION_SUM, DURATION_COUNT
    with LOCK:
        for b in BUCKETS:
            if dur <= b:
                BUCKET_COUNTS[b] += 1
        INF_COUNT += 1
        DURATION_SUM += dur
        DURATION_COUNT += 1


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/metrics":
            with LOCK:
                lines = [
                    "# HELP http_request_duration_seconds Request latency histogram",
                    "# TYPE http_request_duration_seconds histogram",
                ]
                for b in BUCKETS:
                    lines.append(f'http_request_duration_seconds_bucket{{le="{b}"}} {BUCKET_COUNTS[b]}')
                lines.append(f'http_request_duration_seconds_bucket{{le="+Inf"}} {INF_COUNT}')
                lines.append(f"http_request_duration_seconds_sum {DURATION_SUM:.4f}")
                lines.append(f"http_request_duration_seconds_count {DURATION_COUNT}")
                body = ("\n".join(lines) + "\n").encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; version=0.0.4")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        start = time.monotonic()
        slow = os.environ.get("SLOW_DB", "false").lower() == "true"
        if self.path == "/checkout" and slow:
            time.sleep(0.8)
            print("WARN: slow db query on /checkout (~800ms)", flush=True)
        else:
            time.sleep(0.02)
        observe_duration(time.monotonic() - start)

        body = b'{"status":"ok"}\n'
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    print("lab08b-app listening on 0.0.0.0:8000", flush=True)
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
